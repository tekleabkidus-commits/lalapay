# Source guide — docs-external/integration/fixtures/five-withdrawals-final-v2

Baseline version: **1.0.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/integration/fixtures/five-withdrawals-final-v2.json](../baseline-2.1.0/docs-external/integration/fixtures/five-withdrawals-final-v2.json). SHA-256: `c3dd1b13d3fe5384ebff92c148fc70b3047c670c74713af177d3fc04d56ed6b9`.

Primary planning allocation: [E14](../../engineering/E14/README.md). Consuming work packages: [E14.03](../../engineering/E14/E14.03/README.md), [U17.03](../../ui/U17/U17.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC151-S001: Complete schema or fixture](#src151-s001)

<a id="src151-s001"></a>

## SRC151-S001 — Complete schema or fixture

Original source lines 1–126. Mapping: document-level fallback. Review queue: E14.03, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

```json
{
  "schema_version": 2,
  "canonicalization": "RFC8785",
  "day": "2026-09-04",
  "timezone": "Africa/Addis_Ababa",
  "window": {
    "from": "2026-09-03T21:00:00.000000Z",
    "to": "2026-09-04T21:00:00.000000Z"
  },
  "currency": "ETB",
  "state": "FINAL",
  "closed": true,
  "revision": 1,
  "supersedes_revision": null,
  "row_count": 5,
  "totals": {
    "deposits": {
      "count": 0,
      "requested_amount": "0.00",
      "confirmed_count": 0,
      "confirmed_amount": "0.00",
      "not_confirmed_count": 0
    },
    "withdrawals": {
      "count": 5,
      "requested_amount": "10000.00",
      "confirmed_count": 4,
      "confirmed_amount": "8000.00",
      "confirmed_provider_finalized_count": 4,
      "confirmed_provider_finalized_amount": "8000.00",
      "confirmed_provider_unfinalized_count": 0,
      "confirmed_provider_unfinalized_amount": "0.00",
      "cancelled_count": 1,
      "cancelled_amount": "2000.00",
      "failed_count": 0,
      "failed_amount": "0.00"
    }
  },
  "rows": [
    {
      "public_ref": "WD-FIX-001",
      "direction": "WITHDRAWAL",
      "status": "CONFIRMED",
      "requested_amount": {
        "amount": "2000.00",
        "currency": "ETB"
      },
      "method": "CBE",
      "created_at": "2026-09-03T20:00:00.000000Z",
      "updated_at": "2026-09-04T10:01:00.000000Z",
      "finalized_at": "2026-09-04T10:01:00.000000Z",
      "resource_version": 4,
      "provider_finality": "FINALIZED"
    },
    {
      "public_ref": "WD-FIX-002",
      "direction": "WITHDRAWAL",
      "status": "CONFIRMED",
      "requested_amount": {
        "amount": "2000.00",
        "currency": "ETB"
      },
      "method": "CBE",
      "created_at": "2026-09-03T20:00:00.000000Z",
      "updated_at": "2026-09-04T10:02:00.000000Z",
      "finalized_at": "2026-09-04T10:02:00.000000Z",
      "resource_version": 4,
      "provider_finality": "FINALIZED"
    },
    {
      "public_ref": "WD-FIX-003",
      "direction": "WITHDRAWAL",
      "status": "CONFIRMED",
      "requested_amount": {
        "amount": "2000.00",
        "currency": "ETB"
      },
      "method": "CBE",
      "created_at": "2026-09-03T20:00:00.000000Z",
      "updated_at": "2026-09-04T10:03:00.000000Z",
      "finalized_at": "2026-09-04T10:03:00.000000Z",
      "resource_version": 4,
      "provider_finality": "FINALIZED"
    },
    {
      "public_ref": "WD-FIX-004",
      "direction": "WITHDRAWAL",
      "status": "CONFIRMED",
      "requested_amount": {
        "amount": "2000.00",
        "currency": "ETB"
      },
      "method": "CBE",
      "created_at": "2026-09-03T20:00:00.000000Z",
      "updated_at": "2026-09-04T10:04:00.000000Z",
      "finalized_at": "2026-09-04T10:04:00.000000Z",
      "resource_version": 4,
      "provider_finality": "FINALIZED"
    },
    {
      "public_ref": "WD-FIX-005",
      "direction": "WITHDRAWAL",
      "status": "CANCELLED",
      "requested_amount": {
        "amount": "2000.00",
        "currency": "ETB"
      },
      "method": "CBE",
      "created_at": "2026-09-03T20:00:00.000000Z",
      "updated_at": "2026-09-04T10:05:00.000000Z",
      "finalized_at": "2026-09-04T10:05:00.000000Z",
      "resource_version": 4,
      "provider_finality": "NONE",
      "cancel_origin": "PLAYER"
    }
  ],
  "generated_at": "2026-09-04T21:00:10.000000Z",
  "preview_available": true,
  "correction_notice": null,
  "meta": {
    "next_cursor": null,
    "has_more": false,
    "snapshot_id": "11111111-1111-4111-8111-111111111111"
  },
  "digest": "sha256:1e0911a32b32de4f64efbb7b6b1346e7ae76e0eb9e44752637cc05ee3b09d52f"
}
```
