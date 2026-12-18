"""Report totals by category.

NOTE: this module has no tests yet. See issue #1 — totals look wrong
when a refund is involved.
"""
from collections import defaultdict

from ledger.money import from_cents
from ledger.store import Entry


def totals_by_category(entries: list[Entry]) -> dict[str, int]:
    """Sum entries into per-category totals, in cents."""
    totals: dict[str, int] = defaultdict(int)
    for entry in entries:
        # BUG (issue #1): refunds should reduce the total, but every kind
        # of entry is added with the same sign.
        totals[entry.category] += entry.cents
    return dict(totals)


def render(totals: dict[str, int]) -> str:
    lines = ["category        total", "-" * 21]
    for category in sorted(totals):
        lines.append(f"{category:<15} {from_cents(totals[category]):>6}")
    grand = sum(totals.values())
    lines.append("-" * 21)
    lines.append(f"{'TOTAL':<15} {from_cents(grand):>6}")
    return "\n".join(lines)
