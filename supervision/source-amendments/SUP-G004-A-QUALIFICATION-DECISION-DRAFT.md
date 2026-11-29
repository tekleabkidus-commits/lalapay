# SUP-G004-A decision for qualified review

**Decision requested: authorize design completion for a disposable local fixture. Hold source adoption and material-bearing execution.** There is no signed phase A decision, confirmed endpoint or qualified signatory on record. Source 2.1.0 and bounded planning 1.0.1 govern. This draft accompanies the existing change record. Publish the eventual signed decision separately so this history remains intact.

## Review inputs

| Input | Identity or disposition |
|---|---|
| Original decisions | SUP-008 (no registered DB credential class), SUP-009 (separate server and issuer private keys), SUP-010 (encrypted store and internal root). See the existing DB-CREDENTIAL-REGISTRY-PROPOSAL.md in this directory. |
| Normative candidate | CHG-0009, library 3.0.0-r3, security/09 2.0.0 §§7–13. Candidate archive SHA-256 796fbc4107d51d48add2505294234b494e97bad93b5ef215293ecea931dddc75. Contract projection SHA-256 f14adfb6c3a0786f3c52ff77ba4d30f885254b4ec8cc93384d7bfa29cdc878b5. Active source and candidate remain separately versioned. |
| Reviews | S1B-REV-015 closed the sender/channel finding within documentary scope. S1B-REV-017 covers disabled preflight. S1B-REV-051 covers the bounded E0 exit assessment. Qualified architecture/security sign-off and actual enforcement are outstanding. |
| Implementation | Candidate-fixture Git tree 6cf5de388cb18bf934d43a7fb47db9e2552e7336. Its composition, audit, watchdog and lifecycle models and denied issuance stub are preparation. The exact operational broker, launcher, resolver, OpenSSL provider, native executable policies and cleanup implementation must be delivered and reviewed before a run. |
| Application evidence | Foundation fixture loader candidate 7719b269bec0a3162309a211acbd3e6cbd6927d8. Four ordinary EXPAND migrations, separate test installer, fixture loader, typed proof/audit/outbox writers. Required PG01–18 run sheet SHA-256 ab9b9f69ce2ceefffcc3bb64519046d2628556e95b0c9f2f94fd55eed54ac034. |

## Proposed fixture and outstanding engineering decisions

1. Use a new, isolated synthetic local plane for every run. Candidate binary observed on linux/amd64 is PostgreSQL 17.12, official postgres:17-bookworm manifest sha256:1eff563f6c868b9b433566e9f3cf6e5c79fbd3b95bf70ec7277d376cdbfc50d7, local image ID sha256:850a2f036953dbe09006295666ee46737e4a15f9ede370bf3bf5718ec0a9e087. A stopped container demonstrates staging with no published ports, network disabled, read-only root, tmpfs and dropped capabilities. It contains no initialized database. The historical disabled precheck pins a different image ID (18cfe3ef…). Select and verify the actual final image, OS/kernel, launcher, database/PHP/libpq/OpenSSL builds and process policies. Reconcile those identities through qualified review. The stock image user, default entrypoint and socket configuration are unsuitable for the candidate protocol as staged.
2. Use private network, PID and mount namespaces, no host port, egress, daemon socket, external service or production data. Isolate PGDATA, leases and WAL in ephemeral storage. Use candidate UIDs 1100–1106 with pinned executables and child lineages. Verify effective capabilities, same-host trust, tracing/FD isolation, no swap/core/hibernation, teardown permissions and a durable separate audit sink. Unknown host guarantees block material generation. Each run has one new 32-hex ID, a monotonic lifetime of at most 1,800 seconds, no renewal and no restart.
3. Follow the exact closed permission/phase table in r3. Broker uses the reviewed persistent local channel, per-request kernel credentials, launch-held pidfd, run/phase/lineage and sequencing checks. Only the three specified native consumers receive protected tmpfs leases. Use CSPRNG role-specific passwords, SCRAM verifiers, separate per-run issuer and server keys, and the internal AES-256-GCM encryption key. The root stays in broker memory, with no external read or lease. Review nonce reservation, authenticated metadata, expiry, audit-before-release, bounded plaintext lifetime and failure behavior against the contract. The planned connectors accept only canonical references. Today application/config/database.php defaults to app_rw with an empty connections array. Its production resolver and authenticated connectors still require implementation and review. Establish PRECHECK and AUDIT_READY before generating or releasing any material. Fsync the root-generation authorization, generate the root once, then fsync completion before enabling object creation. Failure at either audit boundary stops the run and requires cleanup.
4. Use only per-run CA trust, RSA-3072/SHA-256, the fixed pg-<run_id>.fixture.invalid SAN and server minimum TLS 1.2. Reject local socket and non-TLS authentication. Permit only exact client/role/database tuples under hostssl/SCRAM. After CERTIFICATE_ISSUE, grant only the protected native INITDB password lease to the pinned initdb process, seal its grant and delete that lease before server startup. After TLS_START, probe expected name, address, trust chain and validity without credentials before releasing PROVISION or TEST connection credentials. Require verify-full and gssencmode=disable again on every client connection. Record negotiated identity, TLS version, cipher and rejection evidence.
5. Separate admin/bootstrap, migrator, runtime writer and read-only observer rights. Check current_user, session_user, membership, ownership, PUBLIC/default privileges, TEMP/CREATE, functions and sequences. Propose run-specific LOGIN roles with only reviewed role-specific grants. Migrations currently target literal app_rw/app_ro. Database owner must approve the exact mapping (e.g. isolated NOLOGIN grant groups) and prove no privilege escalation or unexpected inheritance. Use distinct, narrowly authorized tenant loader, global ETB/2 catalog provisioning and trigger-test identities. The candidate currently supplies no explicit loader or trigger-test secret binding. Resolve their mapping through source change control before use. Never reuse a bootstrap, migrating or runtime credential for those functions.
6. Capture A/B fixture provenance, actual rights before and after revocation, and committed creation audits. Bind context once and clear it on each execution. Verify same-transaction record/audit/PENDING-outbox and independent-reader reconciliation, rollback at each failure point, uncertain commit, no automatic retry and no side effects outside the transaction. Verify foreign tenant and forged ownership denials, exact tenant FKs, append-only protections and constrained future delivery metadata. Require an approved N−1 artifact and real read/write compatibility path for PG17. Keep E1 credential-derived routes, E2 integrations, financial capability and provider traffic outside this fixture.
7. Supervisor/independent observer records commit, image digests, tool versions, policy hashes, sanitized commands, job exit codes, SQLSTATE, row counts/opaque correlations and hashed evidence. Audit each release before returning material. Limit artifacts to an explicit safe field set. No credentials, private keys, verifiers, raw lease bytes, global catalog dumps, WAL or application data enter retained evidence. Fail closed on audit failure. On expiry, error, crash or successful completion close sessions, terminate all process trees, destroy leases, cluster, trust and encrypted objects/root, verify namespace teardown, and record a durable cleanup receipt. Cleanup pending prevents another run.

## Decisions and release of authority

| Responsible party | Required recorded decision |
|---|---|
| Project owner/supervisor | Select the isolated r3 path for development and nominate actual architecture, qualified security, affected database and infrastructure owners. Select a synthetic host and evidence custodian. Record formal E0/E1/E2 scope, N−1 artifact owner and separate deployment/rollback authority. |
| Architecture owner and qualified security engineer | Under implementation/08, obtain at least two distinct actual reviewers collectively covering the required roles. Sign the exact MAJOR source revision, review its conformity with the frozen spec and errata, identify any necessary same-batch errata, and verify all bindings, cryptography, host guarantees and abort paths. Record objections and disposition. |
| Database and infrastructure owners | Attest isolation/TLS endpoint, role/loader mapping, qualified image/runtime, config, trusted host, audit retention, custody and cleanup; select or withhold N−1 and fixture artifacts. Provide identities and approval references only. |
| Source owner and bounded-run authority | Adopt only an exact fully reviewed revision through change control. Before any FX run, sign the immutable executable set, environment evidence, run variants, maximum duration, operators, custody/teardown and acceptance criteria. Record signer names, roles, artifact hashes, scope, timestamps and independent reviewer. Missing evidence means defer. |

**Phase B** starts only with that signed A decision and the operational fixture implementation. Execute FX01–13 as specified in candidate security/09 §12 and retain each independent result, including permitted error/cleanup variants. An interrupted, unexecuted or failed variant keeps B open. After B qualification and authorization for the application slice, execute PG01–18 under the existing run sheet using the real application connectors. Separate observer sessions must establish outcomes. Record each result independently; retain all failures. Hosted parity, deployed health and N−1 release rehearsal remain separate C/release decisions.

Current disposition: G004-A OPEN; B and C OPEN; FX01–13 and PG01–18 NOT_RUN. This decision draft authorizes no credential, TLS key, source adoption, database connection, stage advancement or merge.

## Owner selection and evidence for qualified review, 2026-11-28

The owner selected the isolated PostgreSQL 17.12 fixture for development. The explicit merge of the documentation-management PR applies to documentation integration only. Source 2.1.0 is still active. The eligible historical predecessor archive remains an evidence gap. No qualified person, adopted amendment or material-bearing run authorization has been recorded.

The [registry proposal](DB-CREDENTIAL-REGISTRY-PROPOSAL.md) supplies a concrete optional application profile for the three missing distinct consumers. Qualified review must decide whether to adopt those bindings or revise them. The existing four-principal r3 contract and its frozen archive retain their original identities.

A read-only probe of the selected image ran as UID/GID 1102 with loopback only, no effective/bounding capabilities, no-new-privileges, a seccomp filter and a zero core-dump limit. The root was read-only and both private mounts reported noexec/nosuid/nodev. PostgreSQL was 17.12, libpq was 19.0 and the OpenSSL default provider was 3.0.22. Executable and library hashes, exact invocation, exit and stdout are retained. Compatibility, all seven eventual process profiles, per-operation channel restrictions and use of the reviewed crypto provider still require proof. The container reported memory.swap.max = max despite explicit equal memory and memory-swap limits. The visible swap table had no entries. Hibernation policy and cross-process tracing policy could not be attested from this environment. The infrastructure owner must supply an enforceable no-swap/non-hibernation host and evidence of tracing/FD and namespace isolation before generating material.

| Actual reviewer or authority needed | What to verify and record before the applicable gate |
|---|---|
| Architecture owner | Verify the frozen V4.4/errata hierarchy, the proposed source delta, seven bindings and two phase transitions, transaction and reconnect boundaries, absence of new production powers, and E0/E1/E2 ownership. Record exact release/contract hashes, objections and disposition under implementation/08. |
| Qualified security engineer, a distinct reviewer | Verify the complete UID/channel/FD and TLS model, object encryption/nonce/root lifecycle, durable audit-before-release, denial/abort matrix, expiry and cleanup. Review the operational code and exact executable policy. Sign the same source revision. |
| Database owner | Inspect individual SQL grants, membership, ownership, sequence and column rights, default and PUBLIC ACLs, HBA order, setup-session revocation and independently observable denial/rollback results. Supply approved global provisioning provenance and a prior-version artifact owner for PG17. |
| Infrastructure owner and evidence custodian | Identify the synthetic host, image and executable digests and enforceable host controls, including swap/hibernation, tracing, namespace separation, private trust, durable audit filesystem, recovery and verified teardown. Approve retention, redaction and access. |
| Source owner, then bounded-run authority | Version/adopt only the exact qualified revision through change control. After operational implementation and review, record variants, host/data limits, monotonic lifetime, test cases, named operators and independent reviewers. Sign FX scope first. Proceed to PG only after the applicable FX results and explicit application-run authorization. |
| Deployment authority | Supply the selected prior-version artifact and separately authorize the real nonproduction deployment, health and rollback rehearsal. No release or deployment permission flows from fixture qualification. |

Agent reviews establish software preparation only. Qualified signatures, the final operational broker/launcher and custody evidence, an approved endpoint, all live database tests and deployment qualification remain open. No database initialization, TLS certificate, credential, encrypted child object or global registry adoption was performed by these preparations.

The [unapplied owner and contract delta](SUP-G004-A-APPLICATION-PROFILE.patch) gives source reviewers exact bytes for the proposed optional profile. On a disposable copy of the pinned r3 owner and projection, `git apply --check` and `git apply` both succeeded. The resulting security/09 SHA-256 is `f67a5232e960767f2ce089f282329a1cad34fb17a6aadad9af32949b45123ac7` and the projection SHA-256 is `75e06c58a42c732e39e6152844f1f030f00454659b5a8f18dbab2e31fdd38964`. The projection binds the new owner digest. At this two-file checkpoint, complete release construction and package-wide verification were pending. The exact release and independent results appear below. Operational enforcement and qualified adoption remain outstanding. The r3 archive, source 2.1.0 and all original candidate files remain byte-identical. The PostgreSQL binary probe stdout SHA-256 is `9fbc713ef7bb1fc4d7c27523a6c3dc50cdcf09a46b9971368b5821af66614c12`.

## Exact package available for the qualified decision

The [release receipt and reconstruction instructions](SUP-G004-A-APPLICATION-PACKAGE.md) now supply the complete review candidate. Its 184-member ZIP SHA-256 is `04ab654025db9c064aaca417b236271efcf206974ab8f949dce2a509f032f0d9`. Independent review reproduced the ZIP and applied and reversed the inner source changes against the original bytes. The earlier package failed that test because of line-ending normalization and was superseded. The active 2.1.0 and archived r3 files are untouched.

The scoped host precheck and a second inspection found 21 of 24 observed controls as requested. The process saw a 16 GiB memory limit, unlimited swap and unlimited PIDs against a requested 256 MiB, zero swap and 32 PIDs. The nonmaterial precheck exited 2 and confirmed the inspection container was absent after cleanup. These are observations of this runner. The infrastructure owner must verify actual kernel enforcement and trusted host guarantees on the proposed execution host.

Security adjudication is outstanding. Full scans of both r3 and the expanded candidate returned 14 findings apiece, with matching paths, rules and affected line bytes. The scan over all changed full files reported two findings. The delivery delta reported zero. No ignore rule or threshold changed. Signatories must inspect the private findings and disposition them under the existing policy. Passing structural and comparative source checks grants no scan or operational acceptance.

### Individual security findings for qualified review

Engineering traced all 14 `generic-api-key` occurrences on the sealed r3 ZIP (`796fbc4107d51d48add2505294234b494e97bad93b5ef215293ecea931dddc75`) and the expanded application-profile ZIP (`04ab654025db9c064aaca417b236271efcf206974ab8f949dce2a509f032f0d9`). Both fresh scans with repository-pinned Gitleaks 8.30.1 returned **FAIL, exit 20, 14 findings**. Each row identifies one occurrence in both archives. The row numbers also identify the private evidence records.

| # | Package member | r3 line | Expanded line | Engineering disposition and original source |
|---|---|---:|---:|---|
| 1 | `CANDIDATE-R2-DIFF.patch` | 106 | 106 | Noncredential. This added line in the r2 owner diff records three required ancillary-message rejection cases. |
| 2 | `CANDIDATE-R3-DIFF.patch` | 53 | 53 | Noncredential. The r3 patch retains the same three-case owner sentence as context from r2. |
| 3 | `OWNER-DIFF.patch` | 306 | 2592 | Noncredential. The regenerated owner diff adds the same three-case sentence. Its line number changed during reconstruction. |
| 4 | `PREDECESSOR-SHA256.json` | 23 | 23 | Noncredential. SHA-256 recomputed over the exact 2.1.0 ZIP member `docs-external/integration/01-lalapay-openapi.yaml`. |
| 5 | `PREDECESSOR-SHA256.json` | 41 | 41 | Noncredential. SHA-256 recomputed over the exact 2.1.0 ZIP member `docs-engineering/api/01-API-ARCHITECTURE.md`. |
| 6 | `PREDECESSOR-SHA256.json` | 42 | 42 | Noncredential. SHA-256 recomputed over the exact 2.1.0 ZIP member `docs-engineering/api/02-PROVIDER-PUBLIC-API.md`. |
| 7 | `PREDECESSOR-SHA256.json` | 43 | 43 | Noncredential. SHA-256 recomputed over the exact 2.1.0 ZIP member `docs-engineering/api/03-INTERNAL-API.md`. |
| 8 | `PREDECESSOR-SHA256.json` | 44 | 44 | Noncredential. SHA-256 recomputed over the exact 2.1.0 ZIP member `docs-engineering/api/04-AGENT-PORTAL-API.md`. |
| 9 | `PREDECESSOR-SHA256.json` | 45 | 45 | Noncredential. SHA-256 recomputed over the exact 2.1.0 ZIP member `docs-engineering/api/05-BACKOFFICE-API.md`. |
| 10 | `PREDECESSOR-SHA256.json` | 46 | 46 | Noncredential. SHA-256 recomputed over the exact 2.1.0 ZIP member `docs-engineering/api/06-IFRAME-API.md`. |
| 11 | `PREDECESSOR-SHA256.json` | 165 | 165 | Noncredential. SHA-256 recomputed over the exact 2.1.0 ZIP member `docs-engineering/security/06-API-WEBHOOK-SECURITY.md`. |
| 12 | `PREDECESSOR-SHA256.json` | 168 | 168 | Noncredential. SHA-256 recomputed over the exact 2.1.0 ZIP member `docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md`. |
| 13 | `docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md` | 99 | 99 | Noncredential. The security owner specifies three negative ancillary-message test cases. Its line is byte-identical to r2. |
| 14 | `docs-external/00-EXTERNAL-DOCS-INDEX.md` | 22 | 22 | Noncredential. The integration-guide summary names two financial operations. The same line appears in the active 2.1.0 index. |

For rows 4–12, the entire captured value equals the named predecessor member’s digest. The manifest first appears in the original 3.0.0 candidate. For rows 1–3 and 13, the entire capture consists of the same three rejection-case labels. Row 14 captures two operation names in index prose. The engineering review identified no credential or rotation target in these 14 occurrences. Existing checksum, history and owner bytes remain necessary to reproduce the evidence.

Private occurrence receipt SHA-256 `3f1168ad414a3b43b9ed5c348a5a424d55906a934930e9f4bff52b4f58e502e4` binds both scans’ redacted coordinates, whole-line digests, member digests, predecessor relationships and comparisons. The independent engineering reviewer reconstructed the expanded ZIP, verified each occurrence and recorded receipt SHA-256 `93a736bd789f63d4b2d3ffcbee33e28a3f7fbd3ed174175567fb768f92712857`. Seeded secret detection and unauthorized-ignore rejection both enforced the existing policy. The raw full-package scanner gate remains failed. The named security authority must record a disposition on this exact revision under the project’s existing policy. Source adoption, release qualification and material-bearing activity remain open.

## Dedicated Linux host and consolidated review packet

**Decision requested.** Use one already-owned, dedicated physical x86-64 computer with Debian 13 (trixie) amd64 minimal, local console administration, cgroup v2 and a local rootful Docker Engine. This removes a hypervisor administrator and memory snapshots from the trust boundary. The machine may be powered off between qualification windows after verified cleanup. The separately retained audit record must outlive it. This is a disposable development fixture. Hosted verification, production hosting, deployment and disaster recovery have separate availability and approval requirements.

| Choice | Recommendation and evidence needed |
|---|---|
| Capacity | Start with 4 physical/logical CPU threads, 16 GiB RAM, 80 GiB of dedicated OS/image space and 10 GiB of separate durable audit storage. These are proposed sizing allowances. Check actual free RAM/disk and evidence growth before each run. The inspection process has a separate exact 256 MiB/32 PID limit. Size the operational PG and broker cgroups from the reviewed workload, including bounded tmpfs, concurrency and timeouts. |
| VM alternative | A single-tenant, full Debian amd64 VM on a self-controlled KVM host is acceptable for consideration only if its owner also enforces and attests hypervisor swap, ballooning, hibernation, snapshot/suspend-to-disk, crash dumps, live migration and administrative access. Supply guest and hypervisor evidence. A managed container or a VM without that control stays blocked. |
| Access | Name the infrastructure operator, a separate reviewer and the evidence custodian. Use the existing trusted local administrator. Limit root and the Docker Unix socket to authorized infrastructure operators. Docker socket access is root-equivalent. Separate trusted host services from fixture processes. Keep production credentials, corporate proxy settings, customer/vendor data and development workloads off this host. Use an approved offline source bundle if the account requires authentication. |

### Installation on a fresh, designated host

1. The owner selects an empty dedicated disk and confirms the separate audit volume and retention owner. Select Debian 13.8.0 amd64 netinst (`debian-13.8.0-amd64-netinst.iso`) from the official Debian media channel. On a trusted staging machine, verify the signed `SHA512SUMS` with `gpgv --keyring "$DEBIAN_CD_KEYRING" SHA512SUMS.sign SHA512SUMS` using an independently authenticated Debian CD signing keyring. Require the selected ISO filename and SHA-512 to match the signed entry. Record the ISO URL, digest, signing fingerprint, actual point release and architecture. Select **standard system utilities**, local console, no desktop, remote-access server, database packages or swap. Use the signed Debian stable and security repositories. An existing shared host or occupied disk requires a separate owner decision. [Debian media verification](https://www.debian.org/CD/verify)
2. In a maintenance window on that dedicated system, stage the packages and pinned container while network access is available. The following commands require the authorized local administrator. The signed repository package set is captured below. Retain the selected signed package versions, repository snapshot/release identities and installation media in the private reproducibility record. An unavailable package or digest blocks this profile until reviewed. A distro CLI sometimes lives in `docker-cli`, separately from `docker.io`.

```sh
set -eu
umask 077
test "$(id -u)" = 0
apt-get update
apt-get install --no-install-recommends linux-image-amd64 systemd docker.io docker-cli apparmor acl ca-certificates git jq python3 util-linux
staging=$(mktemp -d /var/tmp/lalapay-daemon-config.XXXXXXXX)
printf '%s\n' '{"exec-opts":["native.cgroupdriver=systemd"],"default-cgroupns-mode":"private"}' > "$staging/daemon.json"
/usr/sbin/dockerd --validate --config-file "$staging/daemon.json"
printf '%s\n' '[Service]' 'Delegate=yes' 'LimitCORE=0' > "$staging/fixture.conf"
# Use only the fresh designated host. Existing files require owner reconciliation.
test ! -e /etc/docker/daemon.json
for service in docker containerd; do
    test ! -e "/etc/systemd/system/$service.service.d/40-lalapay-fixture.conf"
done
install -d -m 0755 /etc/docker
install -m 0644 "$staging/daemon.json" /etc/docker/daemon.json
for service in docker containerd; do
    install -d -m 0755 "/etc/systemd/system/$service.service.d"
    install -m 0644 "$staging/fixture.conf" "/etc/systemd/system/$service.service.d/40-lalapay-fixture.conf"
done
systemctl daemon-reload
systemctl enable docker.service containerd.service
systemctl restart containerd.service docker.service
image='postgres@sha256:1eff563f6c868b9b433566e9f3cf6e5c79fbd3b95bf70ec7277d376cdbfc50d7'
docker --host=unix:///var/run/docker.sock pull --platform=linux/amd64 "$image"
docker --host=unix:///var/run/docker.sock image inspect "$image" --format '{{.Os}}/{{.Architecture}} {{.Id}} {{json .RepoDigests}}'
```

   An isolated APT solver with empty package status and Debian-signed trixie main and security indexes resolved this exact package list. It selected `linux-image-amd64` 6.12.118-1 (6.12.118+deb13-amd64), `docker.io` and `docker-cli` 26.1.5+dfsg1-9+deb13u1+b1, containerd 1.7.24~ds1-6+deb13u1 and runc 1.1.15+ds1-2+deb13u1. This was a simulation. The authenticated Debian `docker.io` package includes a socket-activated local service with `Delegate=yes` and a default `LimitCORE=infinity`. Its extracted daemon validated the JSON above offline with exit 0. The dedicated service drop-ins set the core limits explicitly. Before installation, verify the currently approved signed snapshot and record any version drift for review. The media server returned HTTP 403 to this workspace, so the actual ISO digest verification and installation belong to host setup.

   Require `linux/amd64`, the selected repo digest and config ID `sha256:850a2f036953dbe09006295666ee46737e4a15f9ede370bf3bf5718ec0a9e087`. The digest check establishes artifact identity. Supply image publisher/signature, software inventory, vulnerability findings and qualified disposition separately. Do not start the image's normal entrypoint. Configure the daemon for the local Unix socket only, the systemd cgroup driver, private cgroup namespace and seccomp. Make sure no general user, fixture UID or fixture container can reach the socket or host admin APIs. Verify effective service and socket ACLs and listeners. Disconnect external networking under the host owner's control after staging. Future trusted audit export is an offline custodian operation; fixture clients receive only the private loopback namespace.

3. Boot the Debian-supported security-updated `linux-image-amd64` kernel with unified cgroup v2, memory/swap accounting, PIDs controller, namespaces, seccomp, tmpfs, pidfds and Yama. Record the **exact** kernel build/config and boot, Docker client/daemon, containerd/runc, LSM profile and package versions. Configure `/etc/default/grub` to preserve site-required arguments and add `nohibernate`, remove resume and crash-dump boot configuration, run `sudo update-grub`, and reboot at the operator's console. Create no swap partition, swapfile, encrypted swap or zram swap; remove automatic swap activation from the approved build. Mask `sleep.target`, `suspend.target`, `hibernate.target`, `hybrid-sleep.target` and `suspend-then-hibernate.target` with `systemctl mask` on this dedicated machine. Enforce `kernel.yama.ptrace_scope=3`, `fs.suid_dumpable=0` and a non-piped `kernel.core_pattern=/dev/null` in a reviewed `/etc/sysctl.d/` file. Load it with `sysctl -p <that-file>`. Scope 3 prevents ptrace attachment until reboot. Apply zero hard/soft core limits to every fixture unit and process. Disable kernel/firmware/remote crash dumps and untrusted BPF/perf/debug or privileged observers. Verify effective controls after the reboot. Sleeping targets or empty guest swap alone do not establish physical-host guarantees.
4. Mount a separately administered local durable ext4 filesystem at `/srv/lalapay-audit` for the proposed host profile, with `nodev,nosuid,noexec` and working flush/barrier semantics. Verify actual persistence, capacity/quota, failure reporting and recovery with its custodian. Set the root directory to root ownership/mode 0700 for this preflight; keep it outside every container mount. Later give only the trusted audit writer the reviewed append path and an independent custodian controlled read access. Consumers never read or modify the journal. Protect durable records against truncation/overwrite, and test file/directory fsync, rotation, restart and disk-full behavior with sentinel metadata before approval. Retain sanitized evidence and its checksum in a separate custodian-controlled store. PGDATA, WAL, protected leases, broker object store and run trust belong to the disposable namespace and private volatile storage. No operational data belongs on the durable audit mount.
5. Copy the full repository via a trusted checkout or offline bundle into a root-controlled directory before running any code with Docker access. The submission identifies its precheck code baseline as `fa6dca343b1abc84e0a26edfedd393442a51dc52`. For example, `sudo git clone --no-checkout /media/qualification/lalapay.bundle /opt/lalapay-fixture` followed by `sudo git -C /opt/lalapay-fixture checkout --detach fa6dca343b1abc84e0a26edfedd393442a51dc52`. Verify the signed/approved transfer manifest, Git object, clean tree, owner, parent traversal permissions and absence of untrusted writable files or ACLs. Use a new identity set and repeat checks after any change. The repository's Python precheck uses only the standard library. Source-release reconstruction separately uses its documented Python and zlib versions. [Exact release inputs and reproduction](SUP-G004-A-APPLICATION-PACKAGE.md)

### Pre-material preflight and evidence

Run the following as the trusted host administrator on the selected physical machine. The initial block reads host controls and writes only its private evidence under `/var/tmp`. Transfer that sealed record to the custodian after verifying the audit mount. An unavailable field or an unexpected exit stops the procedure. Use the actual delegated unit/scope paths to inspect controller propagation throughout the workload hierarchy. The Docker daemon can delegate OCI workloads into sibling systemd scopes. The process-level test below is necessary even when daemon configuration appears correct.

```sh
set -eu
umask 077
capture=$(mktemp -d /var/tmp/lalapay-host-checks.XXXXXXXX)
printf 'Host-check receipt %s\n' "$capture"
exec > "$capture/checks.log" 2>&1
finish_host_checks() {
    rc=$?
    trap - 0
    set +x
    printf '%s\n' "$rc" > "$capture/exit"
    (cd "$capture" && sha256sum checks.log exit > SHA256SUMS)
    exit "$rc"
}
trap finish_host_checks 0
set -x
test "$(id -u)" = 0
test "$(dpkg --print-architecture)" = amd64
virt_rc=0
virt=$(systemd-detect-virt) || virt_rc=$?
test "$virt_rc" = 1
test "$virt" = none
test "$(stat -fc %T /sys/fs/cgroup)" = cgroup2fs
for controller in memory pids; do grep -qw "$controller" /sys/fs/cgroup/cgroup.controllers; done
test "$(docker --host=unix:///var/run/docker.sock info --format '{{.CgroupDriver}} {{.CgroupVersion}}')" = 'systemd 2'
awk 'NR==1 && $1=="Filename" {header=1} END {exit !(header && NR==1)}' /proc/swaps
awk '{for (i=1;i<=NF;i++) if ($i=="nohibernate") found=1} END {exit !found}' /proc/cmdline
test "$(cat /proc/sys/kernel/yama/ptrace_scope)" = 3
test "$(cat /proc/sys/fs/suid_dumpable)" = 0
test "$(cat /proc/sys/kernel/core_pattern)" = /dev/null
test -c /dev/null
if [ -r /sys/kernel/kexec_crash_loaded ]; then
    test "$(cat /sys/kernel/kexec_crash_loaded)" = 0
else
    grep -Fxq '# CONFIG_CRASH_DUMP is not set' "/boot/config-$(uname -r)"
fi
for target in sleep suspend hibernate hybrid-sleep suspend-then-hibernate; do
    test "$(systemctl is-enabled "$target.target" || :)" = masked
done
mountpoint -q /srv/lalapay-audit
test "$(findmnt -n -T /srv/lalapay-audit -o FSTYPE)" = ext4
test "$(stat -c '%u:%g:%a' /srv/lalapay-audit)" = 0:0:700
for opt in rw nodev nosuid noexec; do findmnt -n -T /srv/lalapay-audit -o OPTIONS | tr ',' '\n' | grep -Fxq "$opt"; done
for service in docker containerd; do
    test "$(systemctl show "$service.service" -p Delegate --value)" = yes
    test "$(systemctl show "$service.service" -p LimitCORE --value)" = 0
    test "$(systemctl show "$service.service" -p LimitCORESoft --value)" = 0
    systemctl show "$service.service" -p ControlGroup
done
```

Keep current boot and policy records private. Confirm physical custody, firmware behavior and no RAM snapshots, resume configuration, kdump or host agents capable of memory extraction. Inspect Docker and audit directory ACLs, authorized groups, systemd scope delegation, ancestor controllers and cgroup files. Confirm all fixture UIDs/GIDs 1100–1106 and proposed 1107–1109 are isolated from trusted host users, with reviewed numeric mappings, no inherited admin groups and no conflicting identities. Use independent operator observation for namespace, process/FD inheritance and denial cases. The shell block cannot attest these points.

In the same root-controlled shell, capture the inert precheck with its **r3** owner/contract pins. The optional application release has separate hashes. Supplying its directory to the r3 precheck must fail. No fallback to a floating tag or changing the pins is permitted.

```sh
set -eu
umask 077
repo=/opt/lalapay-fixture
rev=fa6dca343b1abc84e0a26edfedd393442a51dc52
test "$(git -C "$repo" rev-parse HEAD)" = "$rev"
working_state=$(git -C "$repo" status --porcelain=v1 --untracked-files=all)
test -z "$working_state"
proof=$(mktemp -d /srv/lalapay-audit/preflight.XXXXXXXX)
mkdir -m 700 "$proof/client"
seal_capture() {
    status=$?
    trap - 0
    printf '%s\n' "$status" > "$proof/assessment.exit"
    (cd "$proof" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 -r sha256sum > SHA256SUMS)
    exit "$status"
}
trap seal_capture 0
cd "$repo"
printf '%s\n' "$rev" > "$proof/commit.txt"
uname -srvmo > "$proof/kernel.txt"
dpkg-query -W -f='${binary:Package}\t${Version}\n' > "$proof/packages.tsv"
docker --host=unix:///var/run/docker.sock version > "$proof/docker-version.txt"
sha256sum candidate-fixture/precheck.py candidate-fixture/pg_host_probe.py > "$proof/code.sha256"
rc=0
env -i PATH=/usr/sbin:/usr/bin:/sbin:/bin LANG=C TZ=UTC DOCKER_CONFIG="$proof/client" DOCKER_HOST=unix:///var/run/docker.sock /usr/bin/python3 -B candidate-fixture/precheck.py --candidate-root candidate-documentation-3.0.0-r3 --evidence-root "$proof/run" --probe-pg17-host-controls > "$proof/stdout" 2> "$proof/stderr" || rc=$?
printf '%s\n' "$rc" > "$proof/precheck.exit"
test "$rc" = 2
report=$(jq -er '.report' "$proof/stdout")
jq -e '.status=="NOT_READY_ISSUANCE_DISABLED" and .fixture_execution=="DISABLED" and .operational_material_generated==false and .pg17_host_probe.status=="OBSERVED_CONTROLS_MATCH" and .pg17_host_probe.probe_command.exit_code==0 and .pg17_host_probe.cleanup.status=="ABSENT_AT_CHECK" and (.pg17_host_probe.controls|length)==24 and all(.pg17_host_probe.controls[]; .status=="OBSERVED_MATCH")' "$report" > "$proof/control-assessment.json"
```

The code always returns **2** after successful metadata collection. Exit 1 indicates a source identity or I/O failure. Exit 2 by itself says nothing about control matches. The separate JSON assertion requires all 24 checks and verified absence of the exact inspection container. The outer discovery can report an unrelated legacy image unavailable. The selected PG17 probe separately matches its platform, repo digest and local image ID. The fixed digest includes the PostgreSQL server executable `5a497342435d67f84119f5de3ea7d5efe97a07ebca766505abebe6caa008be36`, `initdb` `2780202faeca9f951757646adac62aec4f7ff1f8714adc816e10e7c10907ff33`, libpq `12d63e40f6e1637ef3567125043e7b026c8a2be1a909ca529f32f59cc9eaa699` and libcrypto `aa01e614af634bc7c8b678c9250b5c4f613c61989bacf0a5d6aed6570e7dcabd`. Inspect the selected image hashes for PostgreSQL 17.12, image libpq 19.0, OpenSSL default provider 3.0.22 and the executable/library digests against the existing runtime receipt. The probe uses a read-only root, no capabilities, private cgroup/IPC and isolated network with only loopback, UID/GID 1102, seccomp, memory, swap, PID and core limits, and restricted tmpfs. It runs a bounded inspection process. There is no PostgreSQL entrypoint, authentication, fixture grant or database initialization.

At `fa6dca3` the managed runner again returned 2 and `CONTROLS_UNSATISFIED`. The observed `memory.max` was `17179869184` instead of `268435456`, `memory.swap.max` was `max` instead of `0`, and `pids.max` was `max` instead of `32`. The other 21 checks matched and the labeled inspection container was absent at cleanup. Nine probe tests passed. A dedicated-host installation, power/hibernation guarantee, durable audit acceptance, trusted host attestation and material-bearing FX/PG run remain unexecuted. On an unsatisfied or missing field, preserve evidence, correct the host or delegation under its owner and repeat in a new evidence directory. On ambiguous cleanup, isolate the host and assign the exact resource to the custodian. No broad prune, restart of old state or new run is allowed while cleanup is pending.

### Decisions to record together

| Decision and authority | Recommended choice | Other disposition and evidence required |
|---|---|---|
| Architecture and source control | Review optional-profile ZIP `04ab654025db9c064aaca417b236271efcf206974ab8f949dce2a509f032f0d9` against active 2.1.0, frozen V4.4 and errata. Keep base FX and application phases separate. Record 9 base socket bindings and 14 or 16 application bindings, 3 native leases, setup/revocation windows and independent transaction observation. | Return exact source corrections, require errata or withhold adoption. Record the release, owner, contract, affected E0/E1/E2 scope, code identities, objections and decision. Qualified architecture and security reviews must come from at least two distinct actual people. |
| Qualified security | Disposition each original scan finding under existing policy using the sealed private evidence, then review actual process/FD custody, crypto, TLS-before-credential, audit, expiry and interruption controls on the named host. The 14 expanded findings match original r3 by rule/path/line bytes. Both scans exited 20, changed full members had 2 findings and the delivery delta had zero. | Require source remediation or keep the existing failed scan. Provenance and clean delivery delta alone do not satisfy security acceptance. Record exact private evidence references, individual finding disposition, signer, date and residual risk. |
| Database owner | Freeze the least-privilege SQL, membership/default/PUBLIC grants, role ownership, HBA, revocation, sequence/column use, trigger variant and session boundaries. Bind qualified global-catalog provenance, tenant setup rollback/denial expectations and an N−1 artifact owner. | Narrow or reject the case matrix when evidence, global actor authority or artifacts are missing. Require the actual connectors and 18 PostgreSQL observations, including concurrent transactions and tenant-negative cases, before database acceptance. |
| Infrastructure owner and independent custodian | Nominate a physical Debian 13 host and operators with authority to enforce the policies above. Attach exact install/boot/package, host and image receipt, short-lived role/process inventory, namespace/FD/ACL proofs, fsync, interruption and teardown evidence. Set retention, review access, capacity, expiry and custody. | Accept a self-controlled VM only with host-and-guest proof, or defer. Unknown hardware/administrator custody, swap/hibernation, dump/trace exposure, unenforced limits or missing durability blocks use. |
| Source owner and run authority | After the qualified dispositions, adopt only the signed exact source through change control. Progress separately to operational implementation review and a signed bounded FX01–13 request for the approved run, maximum 1,800 seconds, no renewal. Require cleanup and independent results before considering a separately authorized application PG01–18 slice. | Defer one or both run phases and continue independent engineering. Record named operators and reviewers, time, scopes, identities, abort criteria and decision. Source adoption alone cannot release material. Deployment, hosted parity, production provider capability and real rollback each retain their separate authority. |

The decision log must contain an actual identity, qualification, role, scoped decision, signature/reference and timestamp for each responsible party, with unresolved items and closure evidence. No qualified signatures or host allocations are inferred by the preparation. When eventually authorized, register exact run-owned immutable IDs and private mounts before use. A watchdog outside the run terminates its process trees and connections, destroys volatile cluster/lease/key material, removes public trust and verifies absence by exact identities at expiry, interruption or completion. Preserve only sanitized private evidence and its hash chain. Exercise recovery independently before signing off cleanup.

## Laravel Cloud staging and the dedicated fixture

**Operator decision for 29 November 2026.** Use the existing Laravel Cloud organization as the first choice for a synthetic staging plane. Reserve the dedicated Linux machine above for the approved PG17 fixture and its host-control tests. Public provider documentation establishes candidate capabilities. No organization settings, plan entitlements, regional availability for this account, provisioned services, credentials or live deployment were inspected. No production change is requested. Application observations below refer to the PR #3 software at `07e578cfb882a171fdbf11cb0cb66e76bd8f3a76`.

### Resource order for the infrastructure owner

| When authorized | Quantity and proposed configuration | Acceptance before use |
|---|---|---|
| Staging entry | One backend Cloud application using this repository, project root `application`, environment `staging`, one fixed Flex web replica. Budget for 1 GB web RAM as a starting allowance and validate the actual size in the selected region. No autoscaling or hibernation during controlled tests. Restrict traffic to authorized testers. Disable push-to-deploy. | Choose one approved residency region shared by database and compute, a cost ceiling, named operator and reviewer. Set an independent staging access policy and protected manual release branch before deployment. A default public domain with TLS alone is insufficient. |
| Managed SQL | One staging-only **Laravel Serverless Postgres** cluster and database, explicitly major **17**, same region as app. Start at 0.25–1 CU (1–4 GB RAM) for functional tests only. Disable database scale-to-zero during deterministic qualification; test cold starts separately. Use the direct writer for role/session, migration and concurrency baselines. Test the actual pooling mode separately. Propose seven days' PITR for a synthetic rehearsal, subject to the retention owner; zero disables it. | Verify allowed grants with least-privilege SQL identities, exact server patch, extension versions, TLS verification and effective settings. Separate runtime/writer, migration and reporting roles and testing identities. Never run the app as the managed administrative role. Plan for one **temporary separate restore cluster** with owner and cleanup, charged only when authorized for rehearsal. |
| Managed cache | One staging-only **Laravel Valkey** cache, start at 250 MB, choose `noeviction`, disable scale-to-zero and automatic upsizing during fixed-size tests. Use TLS/SNI, isolated prefixes and memory/latency alarms. | Prove loss/flush and reconnect behavior in an exclusive synthetic window, permission fallback, forced session re-login and zero financial deltas. Financial truth and idempotency claims stay in PostgreSQL. Do not run a flush against a shared service. |
| Private files | One staging bucket, separate jurisdiction decision at creation, private visibility, content versioning off, required encryption and public-access block. Choose **one provider**. Managed Laravel Object Storage is the first candidate only if the full access matrix can be enforced. | Cloud documents bucket-wide read-only or read/write keys. Require runtime signed GET/PUT with no LIST/DELETE, a prefix-bounded LIST/DELETE hygiene principal, and a scan principal limited to pending reads and authorized derivative writes. Validate actual denials, digest sealing, URL TTL, quarantine, class retention, CORS and audit. If Cloud cannot enforce this, use the existing source-approved external private S3-compatible option with scoped IAM; do not buy both. |
| Security and evidence | One staging-only, approved use-time secret-resolver/store binding and one restricted, durable audit/log destination with a custodian. Reuse suitable existing services. Give the Cloud operator, runtime and evidence reviewer distinct privileges. | Staging must have no production secret, data, service identity, callback, or network path. Approve identity federation or another reviewed bootstrap mechanism; demonstrate private use-time resolution, rotation, redaction, access auditing and revocation. Log export and control-plane access require separate verification. |
| Conditional capacity | Add independently sized workers for the source-defined queue classes and recovery, one outbox process and one scheduler leader after SUP-G001 and the associated software are ready. A separate UI deployment target is required only for an independently hosted frontend; preserve the four exact builds and different channel boundaries. | Confirm stop/retry/timeout, single-leader behavior, backpressure, scheduler failover, per-role access and immutable asset retention. Use approved existing asset delivery if available. The managed file bucket deletes HTML/HTM by default, so it is unsuitable for serving the four UI entry points. Defer replicas, WebSockets, production services and any paid plan upgrade until their funded work packages need them. |
| Mandatory fixture | Borrow one dedicated physical Debian 13 amd64 host with the separate audit disk described above, **or** one fully controlled KVM guest plus its qualified hypervisor owner and evidence. An on-demand isolated test window is sufficient. | The host is for FX/PG qualification only. Running a second production-like web stack, Redis service or file service there is unnecessary. Reuse an approved separate audit destination where its storage, mount and custody requirements can be satisfied. |

The proposed sizes and retention period are engineering starting points. Financial workload sizing, connection limits, HA, backup schedule, regional recovery and jurisdiction require actual measurements and owner decisions. The working source targets of RPO ≤5 minutes and RTO ≤4 hours require business confirmation and restore evidence. A provider setting alone does not demonstrate either target. [Cloud compute](https://laravel.com/cloud/docs/compute) · [Postgres sizing and PITR](https://laravel.com/cloud/docs/resources/databases/postgres) · [Valkey policies](https://laravel.com/cloud/docs/resources/caches/valkey) · [Storage access model](https://laravel.com/cloud/docs/resources/object-storage)

### Test placement

| Location | Tests to run and evidence to collect |
|---|---|
| Isolated development and signed CI | Builds, unit/static/architecture checks, package audits, repository/diff/artifact scans, Playwright and packaged HTTP tests can continue without Cloud or fixture material. Keep exact SHA, locks, artifacts and both operators' receipts. |
| Cloud staging after green entry, authorized material and verified application bindings | Actual application-to-managed-service TLS connections; restricted role and tenant denials; rollback, independent-connection contention and idempotency; primary reads and real pooler behavior; cache prefix/eviction/fallback and authorized flush; signed file transfer, isolation, quarantine and lifecycle; ingress/edge denial; scheduler, outbox and worker behavior; redacted telemetry, rolling deploy, N−1 compatibility and isolated restore. Record each case separately. Re-run on actual Cloud patch, service identities and delivered artifact. Cloud's PostgreSQL service offers majors 17 and 18; it does not promise the fixture's exact 17.12 binary and library digests. Provider-side HA, replicas, extensions and cross-region recovery need account-specific evidence. |
| Root-controlled dedicated host | Verify the pinned 17.12 server, client/crypto binaries, application roles and immutable fixture source; control process, FD and credential custody, private namespaces, PGDATA/WAL and HBA, loopback-only transport, role-separated broker, cgroup/swap/PID limits, memory capture protection, durable audit, bounded grants and teardown. Run FX01–13 first. The exact-contract PG01–18 application cases require their own authorization and independent observation. Their SQL behavior can also be exercised on managed staging, but generic managed results cannot replace this source-defined qualification. |
| Qualified owners and reviewers | Confirm role/tenant grants, PostgreSQL 17 patch and pooler/lock semantics; account-side network isolation and ingress; service and file permissions; secret handling; image and artifact signing, restoration/cost/residency, access and cleanup. A Private Cloud RDS offering still does not establish the fixture's host-level evidence. |

The case sheet in `work/dbp/POSTGRESQL-CASES.md` separates PG01 host/driver/TLS verification, PG02–05 DDL/catalog proof, PG06–07 scoped setup, PG08–14 tenant/atomicity behavior, PG15–16 scoped trigger denial, PG17 N−1 compatibility and PG18 logging/tenant lifetime. Platform-level checks can be repeated on Cloud under approved test roles and controlled faults. PG01 also requires fixture-only identity and custody proof. PG17 requires an accepted older application artifact. Verify availability and versions of `pgcrypto` and `pg_stat_statements`, runtime DDL denial, read-only write denial, transaction-scoped tenant context, effective timeout profiles and clean state on connection reuse. [Provider extension matrix](https://neon.com/docs/extensions/pg-extensions)

Sources include active infrastructure/01 §§2–5, /02 §§1–5, /04 §§1–6 and 9, /05 §§1–6, /07 §§1–6, /09 §§1–5 and 9, /11, database/01 and security/09. PostgreSQL session settings and transaction-level advisory locks require tests with the actual pooler. Use a separate observer and test actual transaction isolation and cross-tenant denials. [Cloud Postgres](https://laravel.com/cloud/docs/resources/databases/postgres) · [Neon compatibility](https://neon.com/docs/reference/compatibility) · [Neon role model](https://neon.com/docs/manage/roles) · [Neon pooling](https://neon.com/docs/connect/connection-pooling)

### Staging procedure once authorized

1. In the existing organization, create or select the **staging-only** application and environment. Select the repository and `application` root. Cloud also creates a default environment. Before any repository push or release, verify that environment’s selected branch, automatic deployment and lifecycle alongside staging; use neither environment for production attachments. Disconnect production resources, restrict administrative roles and ingress, set push-to-deploy off, and leave automatic worker, queue, scheduler and migration activation off. Pin the reviewed release branch and full commit. Source infrastructure/02 requires a green entry pipeline; PR #3 currently fails it. [Applications](https://laravel.com/cloud/docs/applications) · [Monorepo root](https://laravel.com/cloud/docs/monorepos) · [Deployment settings](https://laravel.com/cloud/docs/deployments)
2. In the environment canvas select the approved region, fixed app replica and manual deployment. In organization resources select the Postgres 17 cluster and Valkey profile above. Use the private file provider accepted by security. **Resource attachment injects configuration and takes effect on deployment.** Review the credential and runtime path before linking any service. Use staging-generated synthetic fixtures exclusively. Never replicate an environment with linked production secrets. [Environment settings](https://laravel.com/cloud/docs/environments) · [Cloud secret injection](https://laravel.com/cloud/docs/secrets)
3. Current application inputs are `APP_ENV=staging` and `APP_URL=https://<approved-staging-host>`. Debug is hard-disabled in the application. `APP_KEY_REFERENCE` accepts the staging framework namespace, for example the nonsecret identifier `secret://staging/framework/app-key`; leave it unset until a reviewed binding exists. `APP_PREVIOUS_KEY_REFERENCES` is empty until a reviewed rotation. Source defaults are `app_rw` with no connections, empty Redis config, array cache/session, a local private filesystem, disabled queues and a denied internal health route. The current lock lacks the S3 Flysystem adapter. Source-owned connectors and scoped role/profile configuration must be implemented and independently tested before managed integration. An offline synthetic test of the actual packaged Laravel 13.44.1 build confirmed that Cloud mode with disk metadata let artisan config:cache write a synthetic credential marker to the generated cache. Choosing a local default disk still retained the injected disk. Additional supplied metadata registered a queue, read-replica and exception configuration. The effective queue default stayed disabled. No actual secret, account, external transfer or live Cloud behavior was tested. Treat this as an implementation blocker. Verify the repaired runtime through both CLI and HTTP, prior to any attachment.
4. Cloud documents `DB_CONNECTION`, `DB_HOST`, `DB_PORT`, `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD`, `REDIS_HOST`, `REDIS_PASSWORD`, `CACHE_STORE` and managed filesystem disk configuration. These are **provider behaviors for review**, not an instruction to paste material into dotenv, logs, build arguments or application config. Cloud Secrets also delivers values as deployment-time environment variables. Direct connection passwords, blanket disk keys or a globally injected APP_KEY do not implement LalaPay's required use-time, audited resolver. Obtain security approval for an enforceable binding, including isolation of built-in Cloud configuration. If provider-native controls cannot enforce it, use an approved managed store with workload identity; any plan change requires a separate decision. [Secrets](https://laravel.com/cloud/docs/secrets) · [Private Cloud workload IAM](https://laravel.com/cloud/docs/private-cloud/iam-roles) · [Storage disk configuration](https://laravel.com/cloud/docs/resources/object-storage)
5. Select the qualified PHP runtime and verify its actual minor/patch, extensions and dependency tool versions against the release. For the current locked build the required baseline is PHP 8.3.30, Composer 2.9.5 and the extensions in `application/composer.json`. The normal release build uses `composer --no-plugins --no-scripts --no-interaction install --no-dev --prefer-dist --optimize-autoloader --no-progress` followed by `composer --no-plugins --no-scripts --no-interaction check-platform-reqs --no-dev`. Supply verified distributions and compare output to the signed release identity; the reproducible local builder selects distributions from the sealed cache. The Cloud Git build produces its own image, so matching Git or lockfile alone cannot prove unchanged promotion. The four frontend apps build separately in `frontend` with the reviewed lock and tool versions. Never serve the source tree or place test galleries/fixtures on a production endpoint. Keep deploy commands empty until a specific migration phase and migration identity are reviewed. [Build settings](https://laravel.com/cloud/docs/environments) · [Laravel deployment](https://laravel.com/cloud/docs/deploy-guides/laravel)
6. Configure actual approved readiness/liveness under D1–D3 and verify the app and reverse proxy. The current `/internal/health` correctly returns 403. A TCP probe, the default platform health result, public exception, forced HTTP 200 or unauthenticated sensitive endpoint cannot qualify application readiness. Cloud accepts HTTP redirects as passing health responses, so explicitly check the exact expected success response and deny login redirects. Monitor independent worker/outbox heartbeats. Require the intended runtime identity, pre-merge gates and release authority before enabling the manual staging release path. [Cloud health checks](https://laravel.com/cloud/docs/health-checks)
7. The hook builds and activates the new image. Before enabling it, establish a verifiable pre-activation artifact identity check or approved immutable import/promotion path. Comparing hashes after cutover is too late. If the platform cannot enforce this, leave staging promotion blocked and obtain a release-owner decision; a separately authorized disposable build observation only measures the candidate. For a future approved and enforceable release use a staging-only deploy hook with its exact-commit parameter. The following is a **post-authorization operator procedure**. `APPROVED_SHA` is the independently approved 40-character commit. `STAGING_BRANCH` is the provisioned environment's configured branch. The approved control-plane secret mechanism supplies the URL for this environment alone. Execute with tracing off, a private mode-0700 evidence directory, a fresh trusted full checkout containing the current verified remote branch ref, no retries, and no hook value in history or process arguments. Verify the private hook origin and environment identity with the release custodian before calling it. A successful HTTP response acknowledges the request only.

```sh
set -eu
set +x
umask 077
test -n "${STAGING_BRANCH:?}"
test -n "${STAGING_DEPLOY_HOOK:?}"
test -n "${RELEASE_EVIDENCE:?}"
test "$(git rev-parse --verify "${APPROVED_SHA}^{commit}")" = "$APPROVED_SHA"
git merge-base --is-ancestor "$APPROVED_SHA" "refs/remotes/origin/$STAGING_BRANCH"
receipt=$(mktemp -d "$RELEASE_EVIDENCE/staging-deploy.XXXXXXXX")
transport=0
printf 'url = "%s?commit_hash=%s"\n' "$STAGING_DEPLOY_HOOK" "$APPROVED_SHA" |
    curl --disable --proto '=https' --silent --show-error --request POST \
        --config - --output "$receipt/response" --write-out '%{http_code}\n' \
        > "$receipt/http-status" 2> "$receipt/transport-error" || transport=$?
printf '%s\n' "$transport" > "$receipt/transport-exit"
test "$transport" = 0
grep -Eq '^2[0-9]{2}$' "$receipt/http-status"
```

   In the Cloud deployment record verify environment, deployment ID, full commit, built artifact/provenance, runtime, terminal status and observed probes. Preserve redacted receipts, hashes, test results and cleanup. Retain any ambiguous or failed attempt, check the deployment ledger, and avoid transmitting a second request. Laravel's normal CLI deployment targets an environment. The documented hook specifically accepts the commit hash. No deploy request has been sent. [Commit-specific deploy hooks](https://laravel.com/cloud/docs/deployments) · [Cloud CLI](https://laravel.com/cloud/docs/api/cli)

**Decisions to record together.** The infrastructure owner supplies region, budget, account entitlements, ingress policy, audit custodian, staging resource isolation and a fixture-host custodian. Architecture and security independently approve the use-time identity design and distinct Cloud/fixture boundaries. Security approves storage least privilege or the external S3 fallback, network isolation, log/config handling and each scanner disposition. The database owner approves actual role/grant matrix, direct/pooler tests, restore controls and phase ordering. The source owner adopts any exact approved amendment before the run authority grants a bounded execution. Release authority approves the signed release, candidate/N−1 pair and one staging execution only after entry gates pass. No new long-lived environment or production purchase is needed to make the present decisions.

### Personally controlled Windows PC and Hyper-V candidate

**First collect the PC inventory.** On the physical Windows PC, use ordinary-user Windows PowerShell 5.1 or PowerShell 7 in a local Codex session. Obtain [windows-host-inventory.ps1](../../candidate-fixture/windows-host-inventory.ps1) from the exact reviewed commit. Compare its SHA-256 with the handoff receipt, then run the following from the repository root. A copied standalone script also works when its path is supplied to both commands. The collector prints JSON to the console. Keep the receipt private and return only the fields needed for this decision.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\candidate-fixture\windows-host-inventory.ps1
powershell.exe -NoLogo -NoProfile -NonInteractive -File .\candidate-fixture\windows-host-inventory.ps1
```

The inventory queries the local OS, physical-memory estimates, processor/firmware indicators, aggregate fixed-volume capacity, feature installation and service status. It counts WSL 1/2 registrations visible to the current user and reports local version metadata where available. Docker client context inspection classifies the configured transport. A local pipe or loopback address can proxy elsewhere. No Docker server or WSL distribution is started or queried. Unavailable fields and nulls mean unknown. Free space on several volumes proves neither independently durable audit storage nor space for a single guest. A running hypervisor can mask processor capability flags. An ordinary-user inventory cannot establish bare-metal ownership, exclusive administration, physical access, backup policy, peer observation, guest isolation or material authority. Record inaccessible fields; preserve workstation protections and ordinary execution policy. [Microsoft Hyper-V requirements](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/host-hardware-requirements) · [Docker contexts](https://docs.docker.com/engine/manage-resources/contexts/)

**Choice for infrastructure and security review.** Prefer the dedicated physical Debian host above. A single full Generation 2 Debian 13 amd64 VM on a personally controlled Windows Hyper-V physical host is a *proposed* alternative. The r3 security owner, section 7, explicitly requires independently verified equivalent Linux isolation on Windows. Native Windows, a WSL2 distribution, Docker Desktop's internal VM and Windows Sandbox do not satisfy this proposed guest profile. Host availability, suitable Windows edition, single tenancy, enough spare host resources after reserving the guest allowance, an independently administered audit destination and actual custody all remain to be evidenced. No purchase or VM creation is required for the inventory.

| Decision or observation | Evidence required before considering the Hyper-V alternative |
|---|---|
| Physical host and right to govern it | Infrastructure owner and independent reviewer attest the physical Windows host, Hyper-V administrator and backup/operator groups, console and physical access, time window and competing privileged workloads. Match the specific approved VM and boot to the local hypervisor configuration and the run record using private identifiers. Personal ownership alone cannot establish corporate policy, backup restrictions or absence of other privileged operators. |
| Guest memory and lifecycle | Fixed guest RAM with full reservation. Require positive host and guest evidence excluding paging of fixture material, dynamic memory/ballooning, smart-paging files, suspend/saved-state, automatic or manual checkpoints, hibernation/fast startup that preserves guest memory, replication, live migration, host/guest dumps, tracing and backup capture of fixture material throughout the window. Review host power-loss/shutdown behavior and observation of cleanup. A current registry value or a zero pagefile count alone cannot establish these controls. Retain normal PC protections. If the PC cannot provide equivalent controls, select the physical Linux host or an independently controlled, attested hypervisor. |
| Guest and runtime | In an approved future qualification window, attach signed host-to-guest identity and boot evidence. In the guest the exact detection result expected from `systemd-detect-virt` is status 0 and `microsoft`. That observation alone also matches unrelated Microsoft guests. The physical-only command block above deliberately requires status 1 and `none`; keep its physical profile intact. The qualified reviewers must approve a distinct profile with the bound host/guest evidence **before** substituting only these two selector assertions for the VM. Every other guest, package, pinned image, local rootful Docker, private namespace, FD, cgroup, swap/PID, core/trace, ACL, role, audit and teardown check still applies. Require the actual 24/24 process checks plus verified cleanup on this named guest. |
| Audit and authority | Demonstrate a separately durable, access-controlled, independently held audit destination and interrupted-run recovery. Keep detailed operator/VM metadata private. Architecture, security, database, infrastructure/custodian, source adoption and bounded execution remain separate decisions in the matrix above. Inventory, a matching hypervisor string and a local Linux precheck confer no credential, DB setup, fixture or deployment authority. |

The proposed guest selector after the signed profile and private host-to-guest binding are examined uses `virt_rc=0; virt=$(systemd-detect-virt) || virt_rc=$?`, followed by `test "$virt_rc" = 0` and `test "$virt" = microsoft` in the existing fail-closed transcript. The physical-host selector remains the default. The Debian procedure above is pending on every personally controlled host until there is measured evidence from that host. [systemd virtualization identifiers](https://www.freedesktop.org/software/systemd/man/latest/systemd-detect-virt.html) · [Microsoft Hyper-V checkpoints](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/checkpoints)
