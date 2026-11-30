# FloatLedger

`LedgerReplayRepository::inspect($accountId, $maximumEntries)` checks a committed account projection against its ledger in one read scoped to the bound tenant and account. Run it outside a transaction on a PDO connection in exception mode. Storage failures propagate to the caller. [Replay repository](Infrastructure/Repositories/LedgerReplayRepository.php)

| Result | Meaning |
| --- | --- |
| `MissingAccount` | The bound tenant has no account with that ID. |
| `Empty` | The account has no entries, a zero balance and sequence zero. |
| `Verified` | Every row reconciles in account currency and entry-type sign. Sequences run from one without gaps, each running balance matches, and the final sequence and balance match the projection. |
| `Incomplete` | The row budget ended before the entire ledger could be checked. |
| `Inconsistent` | An inspected value is invalid or the observed arithmetic, sequence or projection disagrees. |

Verification covers arithmetic only. Authorization, reversal provenance and paired transfer evidence require separate checks. AVAILABLE also requires active exposures and holds. The domain calculates AVAILABLE and the amount released or additionally required when converting an exposure to a hold. Financial posting remains disabled. [Balance calculation](Domain/ValueObjects/FloatBalance.php) · [Exposure conversion](Domain/ValueObjects/ExposureConversion.php)

The governing sources are `domains/05` §§3, 6–7, `database/03` §§3–5, `backend/04` §§5–6 and `backend/11` §§3–6. SQLite tests use exact decimal text and exercise tenant isolation, corrupt histories and row budgets. PostgreSQL numeric transport, grants and concurrent snapshot behavior await qualification. [Replay tests](../../../tests/Feature/LedgerReplayRepositoryTest.php) · [Arithmetic tests](../../../tests/Unit/FloatLedgerArithmeticTest.php)
