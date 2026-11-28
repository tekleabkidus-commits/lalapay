# S1A-REQ-013 — narrow E0.04 linter repair retest

FIX_RETEST for S1B-E004-012-F01/F02/F03.12-member manifest SHA256 a8a8c53ad970a300fd0e3e3f01e30fbf5a7206cb40b6709d06df0fdb23cb5b0b. Three-file application overlay on exact REQ-012 base manifest5e7d35127e5eb520edc4f99b0a5476941634577b9bf9c4f939c1d046aa63b055; all other application members use that immutable base.

Complete ADD COLUMN grammar rejects implicit serial/identity/generated/inline constraint semantics. Existing CHECK policy now conservatively rejects every predicate except exact staged column IS NOT NULL; this includes the former non-status numeric control, intentionally disclosed as unsupported pending semantic review. Source-permitted widening remains a source rule, not accepted by this subset. Missing/non-directory roots now produce structured FAIL/MIG000 and JSON.30 tests and positiveCLI pass; actual raw evidence and A12 coverage/history are included. PHP wrapper unchanged.

Please rerun your exact repros with supported nullable/constant literal/staged-NOT-NULL controls and missing-root output. No PostgreSQL/encryption/full-app run is needed for this narrow static repair. Source2.1.0 and all G004 phases remain unchanged/open; candidate3.0.0-r2 is separate and not yet packaged. No credentials/keys/services/migrations executed or full E0 acceptance requested.
