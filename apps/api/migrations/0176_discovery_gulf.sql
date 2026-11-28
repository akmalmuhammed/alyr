-- Discovery 2.0, Gulf seasons and delivery-app hours (agent L, plan item 1.5).
--
-- 1. `discovery_app_hours`: the opening hours an owner saw on a delivery app and typed into ALYR,
--    for one place, with the day they looked. ALYR never opens those apps. Append-only: the app
--    role may select and insert and nothing else. A correction, or a new look, is a new row; a row
--    whose `hours` is null says the place no longer uses that app. The last row of each app stands.
--
-- 2. `discovery_season_hours`: the hours an owner confirmed for one place in one season (Ramadan,
--    an Eid, Qatar National Day), or that they stay the same. Append-only too; the last row of a
--    place and season stands. `asked_at_stage` is what the date was when they confirmed: expected,
--    announced, or fixed (National Day), so Ramadan can be asked again when it is announced.
--    `last_day` is the owner's own last day of those hours (Eid only). Both tables are a shop's
--    own: forced row-level security and a tenant-first index like every `discovery_*` table. A
--    place that is removed takes its rows with it by the foreign key.
--
-- 3. `season_dates`: what ALYR staff recorded about when a season starts: a date published in
--    advance (`expected`), the official announcement (`announced`), or `withdrawn` (what was
--    recorded for that season and year was wrong: nothing is on record again). Each row has where
--    it was published and the day it was. ALYR never computes a date. No business is in it, so it
--    has no tenant_id: every shop may read it, only the back office adds to it, and nobody changes
--    or deletes a row (append-only, a correction is a new row). Who recorded it is in
--    `platform_audit`, not here. The name does not start with `discovery_` on purpose: every
--    `discovery_*` table is a shop's own (tests/test_discovery_tables.py).

create table discovery_app_hours (
    id bigint generated always as identity primary key,
    tenant_id uuid not null default nullif(current_setting('app.tenant_id', true), '')::uuid
        references tenants(id),
    location_id uuid not null references discovery_locations(id) on delete cascade,
    app text not null check (app in ('talabat', 'snoonu', 'keeta', 'other')),
    -- {"sat": ["10:00", "23:00"], ..., "fri": null}: all seven days; null: no longer used.
    hours jsonb check (hours is null or jsonb_typeof(hours) = 'object'),
    -- The day the owner looked at the app (not the day they typed it).
    looked_on date not null,
    recorded_by uuid references users(id) on delete set null,
    recorded_name text not null check (btrim(recorded_name) <> '' and length(recorded_name) <= 160),
    recorded_at timestamptz not null default now(),
    -- A day that has not happened cannot have been looked at (a day of slack for the zone).
    check (looked_on <= (recorded_at at time zone 'UTC')::date + 1)
);
create index discovery_app_hours_place
    on discovery_app_hours (tenant_id, location_id, app, id desc);

create table discovery_season_hours (
    id bigint generated always as identity primary key,
    tenant_id uuid not null default nullif(current_setting('app.tenant_id', true), '')::uuid
        references tenants(id),
    location_id uuid not null references discovery_locations(id) on delete cascade,
    season text not null check (season in ('ramadan', 'eid_al_fitr', 'eid_al_adha', 'national_day')),
    -- The Hijri year of the season (the calendar year for National Day).
    year integer not null check (year between 1400 and 2200),
    -- null: the hours stay the same.
    hours jsonb check (hours is null or jsonb_typeof(hours) = 'object'),
    first_day date not null,
    last_day date check (last_day is null or last_day between first_day and first_day + 30),
    asked_at_stage text not null check (asked_at_stage in ('expected', 'announced', 'fixed')),
    confirmed_by uuid references users(id) on delete set null,
    confirmed_name text not null
        check (btrim(confirmed_name) <> '' and length(confirmed_name) <= 160),
    confirmed_at timestamptz not null default now()
);
create index discovery_season_hours_place
    on discovery_season_hours (tenant_id, location_id, season, year, id desc);

do $$
declare t text;
begin
    foreach t in array array['discovery_app_hours', 'discovery_season_hours'] loop
        execute format('alter table %I enable row level security', t);
        execute format('alter table %I force row level security', t);
        execute format(
            'create policy tenant_isolation on %I
               using (tenant_id = nullif(current_setting(''app.tenant_id'', true), '''')::uuid)
               with check (tenant_id = nullif(current_setting(''app.tenant_id'', true), '''')::uuid)',
            t);
        execute format('grant select, insert on %I to alyr_app', t);
    end loop;
end $$;

create table season_dates (
    id bigint generated always as identity primary key,
    season text not null check (season in ('ramadan', 'eid_al_fitr', 'eid_al_adha')),
    hijri_year integer not null check (hijri_year between 1440 and 1600),
    state text not null check (state in ('expected', 'announced', 'withdrawn')),
    first_day date,
    -- Where it was published, in staff's words: "Qatar News Agency, Ministry of Awqaf statement".
    source text not null check (btrim(source) <> '' and length(source) <= 300),
    -- The day it was published or announced (or withdrawn).
    announced_on date not null,
    recorded_at timestamptz not null default now(),
    check ((state = 'withdrawn') = (first_day is null)),
    -- An announcement is never after the day it announces.
    check (state <> 'announced' or announced_on <= first_day),
    check (announced_on <= (recorded_at at time zone 'UTC')::date + 1)
);
create index season_dates_by_season on season_dates (season, hijri_year, id);

alter table season_dates enable row level security;
alter table season_dates force row level security;
create policy season_dates_read on season_dates for select using (true);
create policy season_dates_add on season_dates for insert with check (is_back_office());
grant select, insert on season_dates to alyr_app;
