-- The stock ledger underneath (D-201, spec 071), step one: the tables. Nothing reads them yet.
-- `item_variants.on_hand` and `stock_movements` stay exactly as they are and are still the truth
-- every screen shows. From now on each change to a running stock is also written here, and a
-- check compares the two until they have agreed for long enough to switch the reads over.
--
-- The one difference in meaning: `item_variants.on_hand` is what can still be sold (an order takes
-- its units off when it is placed). The ledger keeps what is physically there (`on_hand`) and how
-- much of it is promised to orders not yet handed over (`reserved`), so
--     stock_balances.on_hand - stock_balances.reserved = item_variants.on_hand
--
-- Daily limits are an allowance, not goods: they stay in `variant_day_stock` and are not here.
--
--   stock_locations  where goods are. 'site' is the shop's own shelf (one per shop for now); the
--                    others are the places outside it that the other side of a movement names.
--   stock_postings   one thing that happened, with who and why. Added and read, never changed.
--   stock_entries    its legs: for each posting and size they add up to zero. Added and read.
--   stock_balances   per size and shelf: what the entries add up to, and what is promised.
--                    Deliberately no check that either is positive or that on_hand covers reserved:
--                    the ledger records facts, and must never be the reason an order fails.

alter table item_variants add constraint item_variants_tenant_id_id unique (tenant_id, id);

create table stock_locations (
    id uuid primary key default gen_random_uuid(),
    tenant_id uuid not null default nullif(current_setting('app.tenant_id', true), '')::uuid
        references tenants(id),
    kind text not null check (kind in (
        'site', 'opening', 'supplier', 'customer', 'adjustment', 'waste')),
    name text not null default '',
    created_at timestamptz not null default clock_timestamp(),
    unique (tenant_id, id)
);
-- One of each per shop. Several shelves, bins and branches come later (this index goes then).
create unique index stock_locations_one_each on stock_locations (tenant_id, kind);

create table stock_postings (
    id uuid primary key default gen_random_uuid(),
    tenant_id uuid not null default nullif(current_setting('app.tenant_id', true), '')::uuid
        references tenants(id),
    kind text not null check (kind in (
        'opening', 'receive', 'reserve', 'unreserve', 'hand_over', 'return', 'waste', 'count',
        'adjust', 'resync')),
    variant_id uuid not null,
    -- How this changes what is promised to orders: a reservation has no entries, only this.
    reserved_delta numeric(18, 6) not null default 0,
    actor_id uuid,
    actor_name text not null,
    via text not null default '',
    reason text not null default '',
    -- No foreign keys: the history outlives the order and the person.
    order_id uuid,
    -- The row of the old stock log this posting mirrors, where there is one.
    movement_id uuid,
    created_at timestamptz not null default clock_timestamp(),
    unique (tenant_id, id),
    foreign key (tenant_id, variant_id) references item_variants (tenant_id, id)
        on delete cascade
);
create index stock_postings_variant on stock_postings (tenant_id, variant_id, created_at);
create index stock_postings_order on stock_postings (tenant_id, order_id)
    where order_id is not null;
create unique index stock_postings_movement on stock_postings (tenant_id, movement_id)
    where movement_id is not null;

create table stock_entries (
    id uuid primary key default gen_random_uuid(),
    tenant_id uuid not null default nullif(current_setting('app.tenant_id', true), '')::uuid
        references tenants(id),
    posting_id uuid not null,
    variant_id uuid not null,
    location_id uuid not null,
    quantity numeric(18, 6) not null check (quantity <> 0),
    foreign key (tenant_id, posting_id) references stock_postings (tenant_id, id)
        on delete cascade,
    foreign key (tenant_id, variant_id) references item_variants (tenant_id, id)
        on delete cascade,
    foreign key (tenant_id, location_id) references stock_locations (tenant_id, id)
);
create index stock_entries_variant on stock_entries (tenant_id, variant_id, location_id);
create index stock_entries_posting on stock_entries (tenant_id, posting_id);

create table stock_balances (
    tenant_id uuid not null default nullif(current_setting('app.tenant_id', true), '')::uuid
        references tenants(id),
    variant_id uuid not null,
    location_id uuid not null,
    on_hand numeric(18, 6) not null default 0,
    reserved numeric(18, 6) not null default 0,
    opened_at timestamptz not null default clock_timestamp(),
    updated_at timestamptz not null default clock_timestamp(),
    primary key (tenant_id, variant_id, location_id),
    foreign key (tenant_id, variant_id) references item_variants (tenant_id, id)
        on delete cascade,
    foreign key (tenant_id, location_id) references stock_locations (tenant_id, id)
);

-- When the goods an order held left the shelf (it was handed over, or cancelled without putting
-- them back). Until then they are on the shelf and promised. Set by the ledger only.
alter table stock_holds add column handed_over_at timestamptz;

-- Entries add up to zero for each posting and size. Checked as each statement adds them, so a
-- fault is raised where it happens and not at commit.
create function stock_entries_balance_guard() returns trigger language plpgsql as $$
begin
    if exists (
        select 1 from stock_entries e
        where (e.tenant_id, e.posting_id) in (select tenant_id, posting_id from added)
        group by e.posting_id, e.variant_id
        having sum(e.quantity) <> 0
    ) then
        raise exception 'the entries of a stock posting must add up to zero'
            using errcode = '23514';
    end if;
    return null;
end $$;
create trigger stock_entries_balanced after insert on stock_entries
    referencing new table as added
    for each statement execute function stock_entries_balance_guard();

-- History is not rewritten, by the app or by anyone else. (Rows go only with their size or their
-- business: the app role has no delete.)
create function stock_history_no_update() returns trigger language plpgsql as $$
begin
    raise exception 'stock history cannot be changed' using errcode = '42501';
end $$;
create trigger stock_postings_append_only before update on stock_postings
    for each row execute function stock_history_no_update();
create trigger stock_entries_append_only before update on stock_entries
    for each row execute function stock_history_no_update();

do $$
declare t text;
begin
    foreach t in array array[
        'stock_locations', 'stock_postings', 'stock_entries', 'stock_balances'
    ] loop
        execute format('alter table %I enable row level security', t);
        execute format('alter table %I force row level security', t);
        execute format(
            'create policy tenant_isolation on %I
               using (tenant_id = nullif(current_setting(''app.tenant_id'', true), '''')::uuid)
               with check (tenant_id = nullif(current_setting(''app.tenant_id'', true), '''')::uuid)',
            t);
    end loop;
end $$;

grant select, insert on stock_locations, stock_postings, stock_entries to alyr_app;
grant select, insert, update on stock_balances to alyr_app;
