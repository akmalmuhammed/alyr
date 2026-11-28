-- Discovery 2.0, the new screens by default (agent P5): an ask that proposed a change to the owner's
-- own website closes as the owner's step.
--
-- ALYR writes nothing to a website (DECISIONS #8, since v0.3.29); asks made before that are closed
-- by the hourly sweep and by the next check-up with `expire_reason = 'owner_step'`. The check only
-- gains a value; no row changes here, and row-level security on the table is unchanged (0121).

alter table discovery_proposals drop constraint discovery_proposals_expire_reason_check;
alter table discovery_proposals add constraint discovery_proposals_expire_reason_check
    check (expire_reason in (
        'time', 'finding_gone', 'finding_done', 'finding_skipped', 'superseded', 'edited',
        'owner_step'));
