# Disabled fixture preparation

This separate candidate code prepares G004-A review under the supervisor's assignment. It is not part of adopted application policy. Active source remains2.1.0; the exact3.0.0-r3/security09 2.0.0 proposal is NOT ADOPTED and all qualified/runtime gates remain open.

`precheck.py` verifies the exact candidate contract/owner byte identities, then runs only Docker `info` and `image inspect` for the already-observed image ID. It does not pull an image, create/start/exec a container, mount a volume, create a network, open a broker/database socket, generate a password/verifier/key/certificate, or perform cryptography. Reports have raw subprocess log hashes, local code identity and explicit unresolved controls. The Python/Docker CLI processes are actual read-only discovery executions; no fixture process or service is launched.

```text
python -B candidate-fixture/precheck.py --candidate-root candidate-documentation-3.0.0-r3 --evidence-root evidence/fixture-preparation
python -B candidate-fixture/test_precheck.py
```

Successful metadata discovery still returns exit2 / NOT_READY_ISSUANCE_DISABLED. Missing Docker or image remains unavailable metadata, never readiness. Invalid candidate bytes or report I/O return exit1 / FAIL. The exact source hashes must be reviewed before any candidate revision is accepted by this tool. There is no `--approved`, material-generation, fixture-run or enable flag; `issue_material` always raises FixtureExecutionDisabled, regardless of arguments.

Observed available base image is identified by immutable local image ID, not a floating tag selection. This is not image-signature verification, a qualified fixture image, or proof of its installed PostgreSQL/libpq/OpenSSL/provider behavior. Linux daemon/kernel/cgroup/security-option strings do not prove workload namespaces, UID/capability/pidfd/FD custody, no swap/core/hibernation, durable audit or watchdog cleanup. Those controls are deliberately NOT_VERIFIED. Exact launcher/harness/native profiles and material-bearing store/TLS/database code remain unimplemented. Candidate static models remain documentary fault models; this precheck is the first executable non-material preparation, not a complete fixture implementation.

No approval is requested from a placeholder. The next qualified request must contain actual people/roles, complete implementation and runtime identities, host guarantees, bounded test variants and explicit authority. This preparation supplies only the current code and observed metadata for independent review.

## PostgreSQL 17.12 authentication profile preparation

`postgres_profile.prepare_postgres_profile` renders a proposed server configuration, complete HBA file and public libpq parameters from a validated native plan. It performs no I/O. This profile assumes one private network namespace shared by the fixture principals, using IPv4 loopback on port 5432. Only the run-specific admin may target the maintenance database. The isolated application database is named `lp_<run_id>`. The proposed HBA permits four run-specific login tuples there over TLS with SCRAM. The public client parameters require certificate and hostname verification. Explicit rules reject physical replication, Unix-domain and plaintext clients. The active r3 socket binding table controls credential-consumer phases, including bootstrap teardown. Global catalog, tenant loader and temporary trigger-test identities still need an approved binding.

The launcher must independently bind the actual binaries and public arguments, seal these exact config files and protect paths and mount ownership through teardown. It must establish the closed namespace, empty client environment/home, per-run certificate and pinned trust, a sanitized audit path, resolver-only credential delivery and separate grants before any connection. A credential-free TLS probe and verified live connections are separate gates. The settings select UTC, READ COMMITTED, zero prepared transactions and the r3 financial timeout defaults. The qualified execution plan still needs effective session checks, a separate batch timeout and a whole-transaction budget. Suppressing statement and parameter logging in configuration alone does not qualify SQL-error privacy. PostgreSQL roles, trust and configuration take effect only in an authorized future run.

Run `python -B candidate-fixture/test_postgres_profile.py` for inert tests of the configuration bytes, TLS endpoints, admitted tuples, phase restrictions and invalid inputs.
