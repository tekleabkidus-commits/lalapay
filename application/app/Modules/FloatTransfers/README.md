# FloatTransfers

The offline integrity reader inspects one committed tenant snapshot. It follows transfer-to-entry and entry-to-transfer links, compares both party accounts and agents, verifies the permanent operation references, and compares gross movements using exact Money. For a correction it checks the original posted normal transfer, reversed parties and full amount, the original's other correction cases, and the stored approval subject, digest and lifecycle. The caller supplies the approval owner's expected resource-type discriminator. The reader compares persisted evidence and does not authenticate staff or consume approvals.

The row budget applies to each source family with one row of lookahead. A truncated family returns `Incomplete`. `Empty` indicates a completed observation without transfers or transfer legs, and database errors propagate. `Verified` concerns the gross pairs and their financial links. Current account projection replay, recipient reversal and obligation reconciliation, MFA, canonical intent reconstruction, historical eligibility and PostgreSQL constraints have their own owners. No transfer command or route is bound.

[Transfer pair verification](Infrastructure/Repositories/TransferPairIntegrityRepository.php) · [Stored-row tests](../../../tests/Feature/TransferPairIntegrityTest.php)
