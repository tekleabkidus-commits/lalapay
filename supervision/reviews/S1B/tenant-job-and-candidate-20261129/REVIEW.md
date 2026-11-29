# Independent engineering review, 29 November 2026

Both Foundation changes pass independent review within the scopes below. The shared starting commit was c934f59f0dcd4f836004452b83708b5c98b4faa9. Review ran on separate worktrees on the same development host, using a shared PHP runtime, locked package download cache and Python wheelhouse. The reviewer installed the locked dependencies in a fresh application vendor tree.

## E0.05 Laravel terminal failure handling

Reviewed code 5cf8180195d8545a97be83c8bc663cd79c5c6ece and handoff 3e3a78f75bf5645eb944cf77c8c6abdc23c2f056. Backend/05 §5.1 and backend/07 §§3,6 govern the payload and tenant binding, including cleanup on failure. The source requirement packet hash was verified against the handoff. Laravel v13.44.1 Job::fail deletes the job and passes the original optional exception to CallQueuedHandler::failed. The latter reconstructs its command and invokes the callback outside the handle middleware. Each failure-aware command now requires its own context when invoked this way.

On PHP 8.4.27, the full PHPUnit suite passed 432 tests with 4,371 assertions. PHPStan, architecture and source standards reported no issues. The separate IndependentFailureBoundaryTest.php ran via PHPUnit with the application configuration and passed one test with four assertions. It drove two successive SyncJob failures for different tenants, verified both callback observations and established that the context was empty for each subsequent Laravel JobFailed event. Inspected overlap protection and the null and throwing callback paths. Calling fail synchronously inside an already bound handler still causes a framework deletion before overlap rejection. Owners cannot rely on that path for recovery. Queue transport, worker activation, production identity, financial activity and database qualification remain open.

## E0.06 backend scan evidence

Reviewed code fd4e6f30adcdc108eb3933b6a4e14e57d5352a74 and handoff 0ac7f62ca21be4623f51d0ccc07001d0ffe0b288. Security/12 §§2–4, security/09 §1 and E0.06-AC05 govern artifact coverage and accurate reporting. The source requirement packet hash matches the handoff.

On bff73cc88981e3517d97dee91a4829efaa76844a a failed final git-revision command accompanied by the expected stdout still permitted local scan success in read_scan_result. After repair, inserting that failed command into the positive fixture independently produced the expected rejection. The original positive fixture retained the local unsigned status and release blocker. Inspected scanner, build and Git command receipt producers, checked that contradictory scanner outcomes, absent receipts, unexpected artifact bytes and Git input mismatches are rejected. The 18 Foundation CI tests and 41 scanner tooling tests passed. The nested receipts and archive fixtures used here establish parser behavior. The actual release, native scanner run, signatures and qualification require separate evidence.

## Workflow replay

All 41 mandatory local workflow commands exited successfully on each handoff revision. Documentary baseline retained PASS_WITH_SKIPS for the unavailable prior archive. The reviewer verified the command-log manifests for the following local runs. Hosted PR checks, runtime staging and stage acceptance remain separate.

| Handoff | Local replay manifest SHA-256 |
| --- | --- |
| 3e3a78f75bf5645eb944cf77c8c6abdc23c2f056 | 2d0895561be03bc37a68352013f7433e1fe76dd104e3d328f00aedd29fdf0619 |
| 0ac7f62ca21be4623f51d0ccc07001d0ffe0b288 | 0689735b52554ca02040e28fe0ca4a8e4297545e7b18bd42eb7eccd670ba412a |
