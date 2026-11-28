# Source guide — docs-external/integration/fixtures/customization-exception-final-v2

Baseline version: **1.0.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/integration/fixtures/customization-exception-final-v2.json](../baseline-2.1.0/docs-external/integration/fixtures/customization-exception-final-v2.json). SHA-256: `8bd25aff04351ac8a1f93ef8bc08b7cb0bb245fb0575825cd1e33ef0014c4dd2`.

Primary planning allocation: [E14](../../engineering/E14/README.md). Consuming work packages: [E14.03](../../engineering/E14/E14.03/README.md), [U17.03](../../ui/U17/U17.03/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC150-S001: Complete schema or fixture](#src150-s001)

<a id="src150-s001"></a>

## SRC150-S001 — Complete schema or fixture

Original source lines 1–83. Mapping: document-level fallback. Review queue: E14.03, U17.03. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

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
  "row_count": 2,
  "totals": {
    "deposits": {
      "count": 1,
      "requested_amount": "2000.00",
      "confirmed_count": 1,
      "confirmed_amount": "2500.00",
      "not_confirmed_count": 0
    },
    "withdrawals": {
      "count": 1,
      "requested_amount": "2000.00",
      "confirmed_count": 1,
      "confirmed_amount": "2000.00",
      "confirmed_provider_finalized_count": 0,
      "confirmed_provider_finalized_amount": "0.00",
      "confirmed_provider_unfinalized_count": 1,
      "confirmed_provider_unfinalized_amount": "2000.00",
      "cancelled_count": 0,
      "cancelled_amount": "0.00",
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
      "provider_finality": "NONE"
    },
    {
      "public_ref": "DP-FIX-001",
      "direction": "DEPOSIT",
      "status": "CONFIRMED",
      "requested_amount": {
        "amount": "2000.00",
        "currency": "ETB"
      },
      "confirmed_amount": {
        "amount": "2500.00",
        "currency": "ETB"
      },
      "method": "CBE",
      "created_at": "2026-09-03T20:58:00.000000Z",
      "updated_at": "2026-09-04T10:06:00.000000Z",
      "finalized_at": "2026-09-04T10:06:00.000000Z",
      "resource_version": 5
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
  "digest": "sha256:53fd9c2b4873a78842a1f4537eb2898a39136203bea67448d5522d78eba0d3c0"
}
```
