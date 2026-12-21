"""Open findings of checks this business is not checked against any more (Discovery 2.0).

A pack can change without its owner changing it: a release takes a check out of a family, or an
overlay starts to skip one. No check-up looks at such a finding again, so it would stay open, with
its asks, for good. Each check-up sets it aside, and changing the pack does the same at once: one
function, one reason (`finding_skipped`), so Proof shows the same receipt ("Set aside on ...").
Only `open` findings: one the owner marked done, or one already closed, keeps its own state."""

from collections.abc import Iterable

import asyncpg

from alyr.modules.discovery import proposals


async def left_out(conn: asyncpg.Connection, rule_ids: Iterable[str]) -> int:
    """Set aside every open finding of a rule that is not among `rule_ids` (what the business is
    checked against), closing its waiting changes and their asks. How many were set aside."""
    rows = await conn.fetch(
        "update discovery_findings set status = 'skipped', updated_at = now() "
        "where status = 'open' and rule_id <> all($1::text[]) returning id",
        list(rule_ids),
    )
    for row in rows:
        await proposals.expire_for_finding(conn, row["id"], "finding_skipped")
    return len(rows)
