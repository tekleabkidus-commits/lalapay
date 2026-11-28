# Disabled fixture preparation

This separate candidate code prepares G004-A review under the supervisor's assignment. It is not part of adopted application policy. Active source remains2.1.0; the exact3.0.0-r3/security09 2.0.0 proposal is NOT ADOPTED and all qualified/runtime gates remain open.

`precheck.py` verifies the exact candidate contract/owner byte identities, then by default runs only Docker `info` and `image inspect` for the already-observed image ID. It does not pull an image, create/start/exec a container, mount a volume, create a network, open a broker/database socket, generate a password/verifier/key/certificate, or perform cryptography. Reports have raw subprocess log hashes, local code identity and explicit unresolved controls. The Python/Docker CLI processes are actual read-only discovery executions; no fixture process or service is launched.

```text
python -B candidate-fixture/precheck.py --candidate-root candidate-documentation-3.0.0-r3 --evidence-root evidence/fixture-preparation
python -B candidate-fixture/test_precheck.py
```

For the selected PostgreSQL 17.12 image, add `--probe-pg17-host-controls` to the same command on Linux. The probe first checks the exact locally staged image digest, ID and platform. It then runs a time-limited shell inspection in a disposable container using an isolated client configuration, no network, a read-only root filesystem, unprivileged IDs and two private tmpfs mounts. The image entrypoint, database server and fixture launcher stay disabled. The report retains the requested limits, effective process observations, exit codes and output digests. A nonzero or unlimited cgroup swap maximum is a mismatch even if the kernel currently lists no swap devices. A matching cgroup limit describes this inspection only. Host swap, dump, hibernation and tracing guarantees still require qualified host evidence.

Successful metadata discovery still returns exit2 / NOT_READY_ISSUANCE_DISABLED. Missing Docker or image remains unavailable metadata, never readiness. Invalid candidate bytes or report I/O return exit1 / FAIL. The exact source hashes must be reviewed before any candidate revision is accepted by this tool. There is no `--approved`, material-generation, fixture-run or enable flag; `issue_material` always raises FixtureExecutionDisabled, regardless of arguments.

Observed available base image is identified by immutable local image ID, not a floating tag selection. This is not image-signature verification, a qualified fixture image, or proof of its installed PostgreSQL/libpq/OpenSSL/provider behavior. Linux daemon/kernel/cgroup/security-option strings do not prove workload namespaces, UID/capability/pidfd/FD custody, no swap/core/hibernation, durable audit or watchdog cleanup. Those controls are deliberately NOT_VERIFIED. Exact launcher/harness/native profiles and material-bearing store/TLS/database code remain unimplemented. Candidate static models remain documentary fault models; this precheck is the first executable non-material preparation, not a complete fixture implementation.

No approval is requested from a placeholder. The next qualified request must contain actual people/roles, complete implementation and runtime identities, host guarantees, bounded test variants and explicit authority. This preparation supplies only the current code and observed metadata for independent review.
