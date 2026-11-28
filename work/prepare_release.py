from pathlib import Path
import hashlib
import json
import re
import zipfile

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE / "documentation"
PREVIOUS = Path("C:/Users/Kidus/Documents/Codex/2026-09-06/un/work/lalapay-docs")
RELEASE = "2.1.0"
CHANGE = "CHG-0008"
DATE = "2026-09-06"
baseline = json.loads((PREVIOUS / "docs-manifest.json").read_text(encoding="utf-8"))


def write(path, content):
    (ROOT / path).write_text(content, encoding="utf-8")


def edit(path, before, after):
    s = (ROOT / path).read_text(encoding="utf-8-sig")
    if s.count(before) != 1:
        raise ValueError((path, before[:100], s.count(before)))
    write(path, s.replace(before, after))


def metadata(text):
    match = re.match(r"(?:# )?---\n((?:(?:# )?.*\n)*?)(?:# )?---\n", text)
    if not match:
        raise ValueError("No metadata")
    result = {}
    for line in match.group(1).splitlines():
        if line.startswith("# "):
            line = line[2:]
        key, value = line.split(":", 1)
        result[key] = value.strip()
    return result


def bump(text, old):
    a, b, _ = map(int, old.split("."))
    version = f"{a}.{b+1}.0"
    prefix = "# " if text.startswith("# ---") else ""
    previous_meta = metadata(text)
    for key, value in {"doc_version": version, "changed_on": DATE,
                       "change_ref": CHANGE, "supersedes": old}.items():
        pattern = rf"^{re.escape(prefix)}{key}:.*$"
        if re.search(pattern, text, re.M):
            text = re.sub(pattern, f"{prefix}{key}: {value}", text, count=1, flags=re.M)
        else:
            marker = prefix + "change_ref: " + CHANGE
            text = text.replace(marker, marker + "\n" + prefix + key + ": " + value, 1)
    return text, version


# Check the actual supplied baseline, not just its claimed validation.
for doc in baseline["documents"]:
    assert hashlib.sha256((PREVIOUS / doc["path"]).read_bytes()).hexdigest() == doc["sha256"], doc["path"]
with zipfile.ZipFile("D:/LalaPay/fINAL/LalaPay-2.0.0-Updated-Documentation.zip") as supplied:
    for doc in baseline["documents"]:
        assert hashlib.sha256(supplied.read(doc["path"])).hexdigest() == doc["sha256"], doc["path"]

edit("docs-engineering/infrastructure/12-SCALE-TARGETS.md",
     "Minimum interval between attempt start times for the same tenant, including retries, automated closure, feeds and backfill; failed attempts consume the slot.",
     "Minimum cooldown after the previous attempt has ended and its gate release is confirmed, before the same tenant starts another attempt. Failed/no-lock attempts also complete the cooldown; retries, automated closure, feeds and backfill share it.")
edit("docs-engineering/spec/ERRATA-V4.4.md",
     "Release 2.1 clarification of amendment 15", "Release 2.1 clarification of amendment 14")

edit("docs-engineering/00-README-DOCUMENTATION-INDEX.md",
     "**Library release: 2.0.0** (CHG-0007, 2026-09-06; integrated six-item documentation update, current review `99 §12`; root `CHANGELOG.md` and `docs-manifest.json`).",
     "**Library release: 2.1.0** (CHG-0008, 2026-09-06; independent-review follow-up, current review `99 §13`; canonical root `CHANGELOG.md` and `docs-manifest.json`).")
edit("docs-engineering/00-README-DOCUMENTATION-INDEX.md",
     "| 18 | Release 2.0.0:",
     "| 19 | Release 2.1.0: bounded complete captures and availability qualification; canonical manifest and version hygiene; repeatable verifier in `scripts/`; current review `99 §13` | Authored; actual documentation checks in VERIFICATION-RESULTS.json; runtime gates pending |\n| 18 | Release 2.0.0:")
edit("docs-engineering/00-README-DOCUMENTATION-INDEX.md",
     "Release 2.0.0 is a documentation deliverable,",
     "Release 2.1.0 keeps the same 160 live-file inventory; `scripts/` and root packaging companions are excluded from that live count but covered by package hashes. It is a documentation deliverable,")

# Record the new review separately; never rewrite earlier audit verdicts.
audit = ROOT / "docs-engineering/99-DOCUMENTATION-CONSISTENCY-AUDIT.md"
audit.write_text(audit.read_text(encoding="utf-8").rstrip() + """

## 13. Release 2.1 independent-review follow-up (CHG-0008)

**Scope.** Review findings RW-001–RW-005 from the user-supplied independent review were checked against the supplied 2.0.0 package. RW-001 is resolved by complete bounded scopes and availability/size/cancellation qualification rather than timestamp-only deltas. RW-002 aligns the manifest owner with the root already identified by START-HERE and this audit. RW-003 preserves the four historical infrastructure versions with an explicit historical annotation; no original author rationale is invented. RW-004 adds a repeatable verifier and negative regression suite. RW-005 adds contextual vocabulary checks without renaming legitimate withdrawal or case states.

**Source evidence.** The current authoring run rehashed all 160 entries of the supplied 2.0.0 manifest and checked those same bytes against the supplied ZIP. The original 1.5.1 complete package was not supplied to this run; its prior full-tree comparison is not re-certified here. The archived 1.5.1 manifest and frozen historical files are retained byte-for-byte.

**Verification record.** VERIFICATION-RESULTS.json names the actual focused checks, regression results, interpreter/dependencies and remaining limits. scripts/verify_documentation.py reads the canonical root manifest, validates fixture schemas, independently derives row totals and RFC8785 digests, and checks linked approval vocabulary. It does not implement every historical docs-lint obligation or prove executable migrations, gate cancellation, load capacity, financial concurrency, provider certification or browser/security behavior.

**Review and enablement.** Automated document review is recorded as such. Proposed infrastructure/12 §11 timing defaults and required per-tier sizing remain to be implemented, measured and signed off for a deployment. No human architecture/security/business approval, corrected application, enabled transfer/write-off policy or production release is asserted. Reconciliation keeps v2, checkout/callbacks keep v1, the 25 financial flows and 12 ledger types remain unchanged.
""", encoding="utf-8")

write("START-HERE.md", """# LalaPay 2.1.0 — Reviewed documentation update

This package updates the supplied 2.0.0 documentation after independent review. Start with **RELEASE-REVIEW.md**, then use **docs-engineering/00-README-DOCUMENTATION-INDEX.md** and **CHANGELOG.md**.

The canonical current inventory is the root **docs-manifest.json**: 160 live files. The manifest under docs-engineering/archive/ is the unchanged historical 1.5.1 inventory. Verification scripts, historical files and root packaging companions are excluded from the live-document count but covered by PACKAGE-CONTENTS-SHA256.csv.

Reporting retains complete immutable scoped captures, now with explicit workload, waiting, cancellation and scale-qualification requirements. It does not adopt timestamp-only deltas. Proposed timing targets are not measured production guarantees.

Install the isolated documentation-check dependencies and run the verifier as described in **scripts/README.md**. **VERIFICATION-RESULTS.json** records checks actually run and their limits.

This is a documentation and verification-tooling deliverable. Application implementation, runtime/concurrency/load tests, provider certification and production deployment remain outstanding.
""")

write("RELEASE-REVIEW.md", """# LalaPay 2.1.0 — Independent-review follow-up

The supplied 2.0.0 design remains the starting point. This update resolves the confirmed documentation gaps and adds repeatable verification tooling.

| Finding | Resolution |
|---|---|
| RW-001 — capture scope and financial-write contention | Define complete bounded lineage/day, tenant-control/day and normalized feed captures; separate tenant horizon from scope coverage; preserve old-day source corrections and correct cutoff boundaries. Add required per-tier size ceilings, proposed timing/cooldown targets, watchdog/uncertain-outcome behavior, alerts, load qualification and R54–R58. |
| RW-002 — manifest convention | Name the root docs-manifest.json explicitly in the versioning owner and consumers. Preserve the historical 1.5.1 manifest at its existing path; it is excluded from current inventory. |
| RW-003 — four metadata-only version bumps | Add an honest historical note for infrastructure/01, /02, /05 and /06 in CHANGELOG. Retain those original version records, record unknown original rationale, and require explicit reasons for future metadata-only bumps. The original full 1.5.1 comparison was not rerun. |
| RW-004 — repeatable fixture proof | Add scripts/verify_documentation.py, dependency requirements and negative regression tests for schema, row-derived Decimal totals, RFC8785 digests, inventory, metadata and contextual approval names. |
| RW-005 — approval vocabulary | Targeted reads found the canonical five approval states consistent; automate that check without banning legitimate withdrawal CANCELLED or independent case states. No application-state rename is introduced. |

## Why bounded complete captures

A timestamp-only delta can omit later changes to transactions finalized on an older day, other lineages not previously captured, and control facts that cannot be reconstructed from ledger events alone. The existing proof closes times strictly before H; an append-only incremental window would be [previous_safe_through,H), not (previous_safe_through,H]. This release preserves full scoped evidence rather than inventing an unverified change-journal design.

Captured rows/control inputs are persisted before releasing the gate; hashing, serialization and downloads occur afterward. A daily statement that cannot fit the qualified plan stays CLOSING, and an existing FINAL revision remains available during a pending correction. Known oversized investigative feed queries receive range-narrowing guidance. Monthly control artifacts assemble from pinned complete daily evidence outside the gate.

## Versions and evidence

The library version is **2.1.0**, rather than the review's suggested 2.0.1, because this batch adds normative operational and verification requirements under implementation/08. It does not change public wire schemas: reconciliation remains v2 and checkout/callbacks remain v1.

The live inventory stays at 160 documents/fixtures. Scripts are separately packaged companions. CHANGELOG lists every changed live file and version. VERIFICATION-RESULTS.json records the executed focused checks and negative regressions; the package hash inventory and ZIP are independently checked at packaging.

The supplied 2.0.0 manifest and ZIP were rechecked during this run. The original full 1.5.1 baseline comparison was not rerun. Runtime financial/concurrency/load tests, executable migration validation, provider certification, human release reviews and production deployment remain outstanding. Timing defaults are proposed engineering targets; per-tier row/byte limits require actual qualification.
""")

# Preserve all unchanged file bytes, especially exact fixture payloads and archives.
changes = []
for doc in baseline["documents"]:
    path = doc["path"]
    if path == "CHANGELOG.md":
        continue
    if (ROOT / path).read_bytes() == (PREVIOUS / path).read_bytes():
        continue
    assert not path.endswith(".json"), "Fixture changes are outside this follow-up"
    text, new_version = bump((ROOT / path).read_text(encoding="utf-8"), doc["doc_version"])
    write(path, text)
    changes.append({"path": path, "doc_id": doc["doc_id"], "old_version": doc["doc_version"], "new_version": new_version})

old_log = (PREVIOUS / "CHANGELOG.md").read_text(encoding="utf-8")
log_body = old_log[old_log.index("# CHANGELOG"): ]
entry = """## 2.1.0 — 2026-09-06 — CHG-0008 — Independent-review follow-up

Add complete scoped capture bounds, historical correction and horizon/coverage rules, proposed admission/cancellation targets and mandatory measured per-tier ceilings; propagate to database/backend/API, operating procedures, load/concurrency scenarios and release gates. Add repeatable schema/totals/RFC8785/manifest/approval checks and negative regressions. Clarify the canonical root inventory; preserve historical archives.

The MINOR library bump reflects additive normative implementation/verification constraints. No wire-schema or financial-state-machine change is introduced: reconciliation v2 and checkout/callbacks v1 remain, and all 25 money flows and 12 ledger types are retained. Timing defaults are proposals, not benchmarks. All touched financial/security-adjacent text is spec-conformant; the existing closure amendment 14 receives a clarification in ERRATA, not a new frozen-spec rewrite.

### RW-003 historical annotation

The independent review reports that CHG-0007 bumped four infrastructure headers while their bodies matched 1.5.1. The supplied 2.0.0 package confirms those recorded version changes; the original full 1.5.1 package was not available for a fresh body comparison. Original author rationale: unknown. Preserve the delivered records and identify this limitation; do not silently roll back versions or claim these labels represent verified functional changes. This annotation satisfies the review's alternative of recording the metadata issue, while future unexplained metadata-only changes fail comparative lint.

| Historical document | Recorded CHG-0007 change | Classification clarification |
|---|---|---|
| infrastructure/01 | 1.0.0 → 2.0.0 | Reported metadata-only; original rationale unknown; unchanged in this release |
| infrastructure/02 | 1.0.0 → 2.0.0 | Reported metadata-only; original rationale unknown; unchanged in this release |
| infrastructure/05 | 1.1.0 → 2.0.0 | Reported metadata-only; original rationale unknown; unchanged in this release |
| infrastructure/06 | 1.0.0 → 2.0.0 | Reported metadata-only; original rationale unknown; unchanged in this release |

### Changed live files

| Document | Version | Class |
|---|---|---|
| `CHANGELOG.md` | 2.0.0 → 2.1.0 | MINOR (release record) |
"""
for item in changes:
    entry += f"| `{item['path']}` | {item['old_version']} → {item['new_version']} | MINOR |\n"
entry += f"""

**Changed live files: {len(changes) + 1}.** No new live document or fixture; root inventory remains160. Added package companions: scripts/verify_documentation.py, scripts/test_verify_documentation.py, scripts/requirements-docs.txt and scripts/README.md. Packaging companions START-HERE, RELEASE-REVIEW and VERIFICATION-RESULTS are current release records. Exact fixtures, frozen spec and archive bytes remain unchanged.

The focused verifier's actual results and omissions are in VERIFICATION-RESULTS.json. Its coverage is narrower than the complete historical docs-lint program. Human architecture/security/business reviews and all application/runtime/provider/deployment evidence remain pending.

---

"""
log_body = log_body.replace("## 2.0.0 —", entry + "## 2.0.0 —", 1)
write("CHANGELOG.md", f"""---
doc_id: CHANGELOG
doc_version: {RELEASE}
status: AUDIT
changed_on: {DATE}
change_ref: {CHANGE}
supersedes: 2.0.0
---

""" + log_body)

manifest = {k: v for k, v in baseline.items() if k != "documents"}
manifest.update(library_release=RELEASE, change_ref=CHANGE, generated_on=DATE)
manifest["excluded"] = ["docs-engineering/archive/*", "scripts/*",
                        "root packaging companions (START-HERE.md, RELEASE-REVIEW.md, VERIFICATION-RESULTS.json, PACKAGE-CONTENTS-SHA256.csv)",
                        "docs-manifest.json (self)"]
manifest["documents"] = []
for old in baseline["documents"]:
    item = dict(old)
    path = ROOT / item["path"]
    if path.suffix != ".json":
        item.update(metadata(path.read_text(encoding="utf-8")))
    item["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest["documents"].append(item)
write("docs-manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
(BASE / "work/changed-live-files.json").write_text(json.dumps(changes, indent=2), encoding="utf-8")
print(json.dumps({"release": RELEASE, "live_count": len(manifest["documents"]), "changed_live_files": len(changes)+1, "baseline_live_hashes_verified": len(baseline["documents"])}, indent=2))
