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

`LedgerReplayRepository::inspectAccount()` replays the posted ledger and inspects the account's recorded exposures and holds on one read-only primary snapshot. On a complete observation, it returns exact ledger, active exposure, active hold and available amounts. Its reservation budget counts exposure and hold rows together. Missing accounts, unavailable storage or source readers, incomplete scans and inconsistent data have distinct outcomes and publish no balance. An invalid transaction environment or changed tenant binding fails closed. [Account tests](../../../tests/Feature/AccountReservationIntegrityTest.php)

The reader checks each reservation against its tenant-bound assigned deposit or manual deposit, checks the downward conversion split, and reconciles converted holds and deposit debits in both directions. The deposit and manual deposit modules own the parent reads. The same snapshot enumerates assigned routed deposits and post-draft manual deposits for the tenant and account agent. V1 has one operating currency per tenant. The inventory includes sources with missing or incorrect currency, and each reservation must match the source currency exactly. The routed inventory starts from the assignment so a missing parent cannot disappear from the check. Both owner readers are required even for a zero balance. An unassigned provider-only transaction has no account assignment. Provider finality, age-alert scheduling and PostgreSQL concurrency qualification remain with their respective owners. Sources include `database/03` §§3–5, `database/04` §§3–4 and `backend/04` Flows 1–5.

## Offline operation projections

`StaffFloatMovement` applies a staff-supplied magnitude to a balance with its active commitments intact. Top-up, deduction, manual commission and both adjustment directions have separate ledger types. Each requires a reason. An adjustment needs an evidence reference and a commission needs its calculation-period reference. `TransferProjection` computes both sides for distinct same-tenant accounts. Its recipient balance is the gross credit before recovery.

`StoredOriginalReversalReader` supplies the scoped signed original for a ledger lineage observed as `NoReversal`. `ReversibleOriginal::directBalanceAfter()` computes its opposite in full. A null projection means the required debit exceeds AVAILABLE. Agent risk state, evidence, staff authority, pending obligations and provider-reversal case transitions require their transaction owners.

`RecoveryProjection::evaluate()` takes an account balance and its complete outstanding obligation set. The credit-triggered path supplies the already-credited balance of a risk-frozen agent. The explicit staff path uses existing AVAILABLE. Both select affordable whole obligations by creation instant and ascending ID, stopping at the first shortfall. The resulting objects describe arithmetic in the supplied snapshot. A writer would have to establish authoritative completeness, authorization, locks, permanent identity, receipts and audit/outbox in one commit.

Sources are `backend/04` Flows 17–23 and 25, `domains/05` §§6.4–6.8, `domains/06` §§4–6 and errata items 1, 16, 17 and 19. [Operation tests](../../../tests/Unit/FloatOperationProjectionTest.php)
