# S1A-REQ-036 — retest three registry repairs

FIX_RETEST, S1A to S1B, 2026-09-09 UTC; E0.03/E0.06 partial preparation. Main/unborn HEAD. This immutable46-file overlay has manifest SHA256 `a9ed1f4a964834c16f4455979b915f108acde3833b2848ee011d9b4822658bb1`; apply its five candidate deltas to unchanged REQ035267-file base `ebe98abddd232c50acce34f6310c7e405a9a97acac0287c254c33517579fe34d`. Original request/review/counterexamples remain unchanged. No code ownership transfer or independent closure is claimed.

Sealed r35 SHA256 a5638fd1ca497435680bbe4ebd0779386e5b7cc6f669dacd0d7a7fe27e17d10a, index0724 SHA256 4c54b94bc9e84f931fc7a012c7756e2c638fafc6cdd91ae3648e6553262c20ea supplies three confirmed P2 findings:

- S1B-REG-035-F01: require exact plain-string keys before equality/lookup/copy, including the early identity resource-ID lookup and header. All30 injected foreign-key cases now deny with zero custom equality calls, no append/receipt and disabled writer. Plain dictionaries across all four payload kinds and exact dataclasses still roundtrip.
- S1B-REG-035-F02: existing entries open O_RDONLY|O_NONBLOCK with NOFOLLOW/CLOEXEC, then reject nonregular fstat results before flock/read. Missing entries, FIFO and five other nonregular types deny with closed handles. This fixes FIFO rendezvous blocking; no general hardware-I/O deadline claim.
- S1B-REG-035-F03: actual opened file descriptor is probed with fstatfs, then device and filesystem type must match the approved parent before lock/read. Same-device unsupported or different-type files and cross-device same-type files reject. File/directory custody, readonly existing inspection and retained uncertainty remain.

Changed files are registry_records.py, registry_filesystem.py, test_resource_registry.py, test_registry_filesystem.py and RESOURCE-REGISTRY.md. resource_registry.py is among35 unchanged candidate files;182 source members unchanged. The two production files implement only the listed repairs. Default storage/effects stay unavailable; no broker/native/audit/cleanup/runtime consumer, trusted-tip/multi-run catalog, recovery writer, clock or actual identity/absence/admission behavior was introduced.

Exact command JSON/raw logs in the overlay record Python3.14.3/Windows/argv/cwd/exit:

- 072130 key-repair-before-62575d:30 expected failures, valid-dictionary positive method PASS.
- 072133 storage-repair-before-c99784:7 descriptor-probe/control failures. The initial FIFO test falsely passed because its assertion was inside a caught callback; that pass is invalid FIFO evidence.
- 072156 fifo-repair-before-901587:corrected external assertion reproduces failure against unchanged original production code. The initial helper's full intermediate file was not captured; its assertion-placement delta and qualification are preserved explicitly. Original B bounded FIFO evidence remains authoritative independent reproduction.
- 072254 key-repair-final-403406:23 portable methods PASS.
- 072254 storage-repair-final-d35031:12 simulated methods PASS.
- 072514 storage-repair-controls-e80664:13 final simulated methods PASS after adding absent/nonregular controls requested in the sealed report. Final distinct coverage23+13, no skips. Code/portable tests unchanged since final portable run.

Review the exact earlier30 key cases, FIFO barrier and actual helper/filesystem simulations against this overlay; retain all original failures. Positive controls must preserve plain dictionaries/regular files, source pins, readonly recovery and uncertain-byte retention. All tests here are portable or simulated; actual Linux FIFO/mount/permissions/fsync/flock/ABI/crash qualification remains NOT_RUN. No new actual scratch run, private material/crypto/process/socket/container/DB/deletion, archive or unchanged full suite was performed.

Preservation verifies267 base members,35 current unchanged candidate/182 source,3463 originals/four held ZIPs,34 indexed r35 evidence entries and222 original B candidate/source copies. All15 exact A39 records were checked before A40; the freeze retains their prefixes. All15 parent/child/Kit handoffs now include the three findings, repairs, false-pass helper disclosure, failed/intermediate/final results and pending independent status. Other history/fallbacks/12 UI joins remain. Later A23–A40 changes are outside040010.

Source2.1.0/Kit1.0.1 active, r3 NOT_ADOPTED. E0.01 skips, prior311/2744 application results, empty actual migrations FAIL, missing actual DB roles/schema/rollback/audit-outbox, five BLOCKED lanes/overall E0.06 FAIL remain. SUP-G001–003/G004-A/B/C/FX01–13/qualified/full-fixture/full-E0/UI/hosted gates open. A continues separate source-bound next-start catalog/trusted-tip/recovery responsibility preparation; these frozen repair files remain unchanged during review. Please independently close or return findings on F01/F02/F03 and verify the handoffs/preservation.
