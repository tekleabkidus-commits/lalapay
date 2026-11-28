from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "documentation"
p = ROOT / "docs-external/integration/01-lalapay-openapi.yaml"
s = p.read_text(encoding="utf-8")
s = s.replace(
    "        finalized days.\n      parameters:",
    "        finalized days. Complete capture limits apply to the whole normalized query, independently of page\n"
    "        size. A known oversized query returns VALIDATION_FAILED with safe range-narrowing guidance; transient\n"
    "        capture contention or deadline failure returns SERVICE_UNAVAILABLE with Retry-After. Results are never\n"
    "        silently truncated. A tenant horizon alone does not prove coverage for another lineage or older query.\n"
    "      parameters:",
    1,
)
s = s.replace(
    "        have null totals.\n      parameters:",
    "        have null totals. Daily capture covers the complete historical lineage/day including eligible source\n"
    "        corrections. Oversize or failed capture leaves CLOSING; during correction the prior FINAL revision\n"
    "        remains retrievable. A day is never silently truncated or split into independently final fragments.\n"
    "      parameters:",
    1,
)
p.write_text(s, encoding="utf-8")

p = ROOT / "docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md"
s = p.read_text(encoding="utf-8")
s += """

## 13. Bounded daily capture and period assembly (CHG-0008; RW-001)

Each primary capture is one complete tenant-control/day under `domains/20 §2.9.4` and the qualified `infrastructure/12 §11` policy. Include period-end state-history evidence and mutable memo inputs in the scoped captured contents. A tenant horizon, current balance sum or latest ledger ID alone does not prove this day's coverage.

Monthly reports assemble outside the admission gate from complete retained daily captures/revisions with a pinned constituent list. Sum period movement columns; take opening liability from the first boundary and closing liability/stock memo lines from the final boundary rather than adding daily balances or outstanding-debt stocks. Verify historical day-window continuity and currency, preserve the constituent capture/revision IDs and content digests, and require every day (including proven zero days) before claiming the month complete. A changed constituent revision produces a traced new period artifact; existing issued contents remain fixed. Missing history or an unqualified day leaves the period incomplete. This does not authorize a whole-month or whole-history mutable source copy under one exclusive gate.
"""
p.write_text(s, encoding="utf-8")
print("Updated public contract descriptions and period assembly.")
