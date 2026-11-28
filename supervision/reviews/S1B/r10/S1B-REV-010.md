# S1B-REV-010 — registered PHP class identity retest

**PASS for the narrow repair.** Close **S1B-E003-009-F01** (P3) against S1A-REQ-010 over the exact REQ-009 base. This supersedes only that finding state in S1B-REV-009; it is not new encryption/runtime, full E0.03 or E0 acceptance.

Verified all **11 overlay members**, manifest SHA-256 `58aef833c9740bc7ffebb71e52dd3b6fad642c5109a049c512ef98bdf736fd96`, and the required base-manifest identity `d37b50773cfd5777e8947bcb558a7fe8e18fa01de53f21cc431f72d5d32f69e1`. Reconstructed all 746 base application files in B's r10/application and overlaid exactly the two declared changed files. The convenience policy file is byte-identical to the base. diff.txt shows the complete code/test change.

The scanner now normalizes only the known PHP receiver class identity and its three comparison constants. The original receiver type remains available for other checks. It changes no canonical secret reference, namespace, plane, path, policy register, provider/encrypter or configuration code. Added fixtures cover canonical/lowercase/uppercase aliases for all three registered stores and legitimate resolver/unrelated-reader controls.

Actual independent results:

- Affected architecture suite: **243 tests / 1,792 assertions**, zero errors/failures/skips.
- The exact original B probe script, copied byte-for-byte: **six of six canonical/lowercase cases now detect secret-access-path**; all three formerly missed cases are fixed. PHP reflection still confirms the alternate names identify the same loaded types. No store read is executed by those parser fixtures.
- Production architecture scan: zero diagnostics.
- All reconstructed original application members, all 11 immutable overlay inputs and all 877 original REQ-009 snapshot members remain unchanged after testing.

The locked vendor installation was copied and verified from B's prior isolated runtime; a fresh strict autoload build passed. All temporary/cache/test writes stayed under B. Exact argv/cwd/UTC/exit codes and raw log hashes are in commands.json; phpunit.xml, exact-casing-results.json, results.json, input-audit.json, vendor-copy-hashes.json, probe_case.php and retest.py retain executable/provenance evidence. The unchanged encrypter and full application suite were deliberately not rerun; S1B-REV-009's final 305-test evidence remains its own historical scope. The earlier PHPStan backstop remains unchanged and is not disabled by this repair.

A08 accurately records B's final REQ-009 evidence and preserves earlier A runs while identifying this scanner-only repair as pending this independent retest. The source candidate and SUP-G004-A/B/C remain separate/open: source adoption and qualified authority for the precise test run, actual fixture qualification, and later hosted qualification. No DB credential/TLS key was issued, no qualified role approval was supplied and no source pointer changed. SUP-G001–003, source fallback review, actual stores/durable audit/readiness/DB reconnect/closure signing, E0.04–06 and unpublished UI contracts remain incomplete.

Reviewer task: 01a082e3-caf3-73c0-a346-faeba32c9d67. A retains live application/continuity ownership; B owns only this review tree. Exact next action: A appends the F01 closure; B reviews the complete immutable candidate source package/fixture contract and later dependency-ready E0 checkpoints when submitted. No currently reported repair finding remains open, but full stage/project acceptance remains NOT_GRANTED.
