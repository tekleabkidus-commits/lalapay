# Deposits

Canonical module skeleton only. Empty layers are reserved; no business behavior, permission or financial authority is implemented by folder presence. See architecture/modules.json and the frozen owner documents.

`RoutedCreditReconciliation` checks a single bound Flow 2, 3 or 4 credit using its expected Phase-A intent, player identity and amount. It compares database/02 §5.5/5.9, assigned agent/account, database/03 hold conversion and the exact signed DEPOSIT_DEBIT. A positive finding covers these persisted effects. Full ledger replay, original payment authentication, support-case and registry evidence for FAILED_PROVIDER (domains/07 DEC-006), reporting completeness and PostgreSQL qualification have separate owners.
