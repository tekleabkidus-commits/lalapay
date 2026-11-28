#!/usr/bin/env python3
"""Verify pinned source bytes and documentary acceptance; never application readiness."""
from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path, PurePosixPath
import platform
import re
import subprocess
import tempfile
import sys
from datetime import datetime, timezone
import uuid
import zipfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, data) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def tree_hashes(root: Path) -> dict[str, str]:
    return {p.relative_to(root).as_posix(): sha(p) for p in sorted(root.rglob("*")) if p.is_file()}


def safe_path(root: Path, relative: str) -> Path:
    posix = PurePosixPath(relative)
    if "\\" in relative or posix.is_absolute() or ".." in posix.parts or str(posix) != relative:
        raise ValueError(f"Noncanonical source path: {relative!r}")
    result = root.joinpath(*posix.parts).resolve()
    if not result.is_relative_to(root.resolve()):
        raise ValueError(f"Source path escapes root: {relative!r}")
    return result


def pin_checks(workspace: Path, pin: dict, before: dict) -> dict:
    docs = safe_path(workspace, pin["documentation_root"])
    for key in ("root_manifest", "package_inventory"):
        target = safe_path(docs, pin[key]["path"])
        if sha(target) != pin[key]["sha256"]:
            raise ValueError(f"Pinned {key} differs: {target}")
    manifest = json.loads((docs / pin["root_manifest"]["path"]).read_text(encoding="utf-8-sig"))
    live = manifest["documents"]
    if (manifest["library_release"], manifest["count"], len(live)) != (
        pin["release"], pin["live_document_count"], pin["live_document_count"]
    ):
        raise ValueError("Pinned live release/count differs")
    if len({row["path"] for row in live}) != len(live) or len({row["doc_id"] for row in live}) != len(live):
        raise ValueError("Duplicate live source paths or IDs")
    for row in live:
        if sha(safe_path(docs, row["path"])) != row["sha256"]:
            raise ValueError(f"Live source hash differs: {row['path']}")
    with (docs / pin["package_inventory"]["path"]).open(encoding="utf-8-sig", newline="") as stream:
        package = list(csv.DictReader(stream))
    if len(package) != pin["package_inventory_rows"] or len({r["path"] for r in package}) != len(package):
        raise ValueError("Package row count differs or paths repeat")
    expected_paths = {row["path"] for row in package} | {pin["package_inventory"]["path"]}
    if set(before) != expected_paths or len(before) != pin["package_file_count_including_inventory"]:
        raise ValueError("Package inventory does not cover the exact source tree")
    for row in package:
        path = safe_path(docs, row["path"])
        if path.stat().st_size != int(row["bytes"]) or sha(path) != row["sha256"]:
            raise ValueError(f"Package bytes/hash differ: {row['path']}")
    archive = safe_path(workspace, pin["source_archive"]["path"])
    if sha(archive) != pin["source_archive"]["sha256"]:
        raise ValueError("Pinned source archive SHA256 differs")
    with zipfile.ZipFile(archive) as source:
        entries = [entry for entry in source.infolist() if not entry.is_dir()]
        names = [entry.filename for entry in entries]
        if len(names) != len(set(names)) or set(names) != set(before):
            raise ValueError("Source archive inventory differs or paths repeat")
        for entry in entries:
            safe_path(docs, entry.filename)
            if hashlib.sha256(source.read(entry)).hexdigest() != before[entry.filename]:
                raise ValueError(f"Archive/source byte mismatch: {entry.filename}")
    return {"status": "PASS", "live_documents": len(live), "package_inventory_rows": len(package),
            "package_files_including_inventory": len(before), "source_archive_files": len(entries),
            "source_archive_sha256": sha(archive)}


def git_identity(workspace: Path) -> dict:
    commands = (("branch", ["branch", "--show-current"]), ("head", ["rev-parse", "--verify", "HEAD"]),
                ("dirty_status", ["status", "--short", "--untracked-files=normal", "--", "application", ".github"]))
    result = {}
    for key, args in commands:
        try:
            run = subprocess.run(["git", *args], cwd=workspace, capture_output=True, text=True, check=False)
        except OSError as error:
            # Git availability is independent of source integrity. Preserve an explicit
            # unavailable identity and continue the evidence lifecycle without inventing a revision.
            for missing, _ in commands:
                result.setdefault(missing, "UNAVAILABLE")
                result.setdefault(missing + "_exit_code", None)
            result.update({"status": "UNAVAILABLE", "error_type": type(error).__name__, "reason": str(error)})
            return result
        result[key] = run.stdout.strip() if run.returncode == 0 else "UNAVAILABLE"
        result[key + "_exit_code"] = run.returncode
    available = sum(result[key + "_exit_code"] == 0 for key, _ in commands)
    result["status"] = "AVAILABLE" if available == len(commands) else "PARTIAL" if available else "UNAVAILABLE"
    return result


def acceptance_probes(additional: list[Path] | None) -> list[tuple[Path, bool]]:
    """The sibling suite is mandatory; command-line probes only add coverage."""
    mandatory = (HERE / "test_e001_literal_acceptance.py").resolve(strict=True)
    probes = [(mandatory, True)]
    seen = {os.path.normcase(str(mandatory))}
    for supplied in additional or []:
        probe = supplied.resolve(strict=True)
        identity = os.path.normcase(str(probe))
        if identity not in seen:
            probes.append((probe, False))
            seen.add(identity)
    return probes


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace-root", type=Path, default=HERE.parents[2])
    parser.add_argument("--evidence-root", type=Path, help="Fresh timestamp/UUID child created here; default workspace/evidence/e0/E0.01")
    parser.add_argument("--previous-baseline", type=Path, help="Actual previous package bytes; omission is explicitly NOT_RUN")
    parser.add_argument("--acceptance-probe", type=Path, action="append", help="Additional documentary unittest module; the sibling three-test literal-acceptance suite always runs first")
    args = parser.parse_args(argv)
    workspace = args.workspace_root.resolve(strict=True)
    pin = json.loads((HERE / "baseline-2.1.0.json").read_text(encoding="utf-8"))
    docs = safe_path(workspace, pin["documentation_root"])
    evidence_root = (args.evidence_root or workspace / "evidence/e0/E0.01").resolve()
    if evidence_root.is_relative_to(docs):
        parser.error("Evidence must be outside the frozen documentation tree")
    if args.previous_baseline and evidence_root.is_relative_to(args.previous_baseline.resolve()):
        parser.error("Evidence must be outside the previous baseline")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex
    evidence = evidence_root / stamp
    evidence.mkdir(parents=True, exist_ok=False)
    before = tree_hashes(docs)
    report = {"scope": "E0.01 source identity and documentary acceptance only", "started_at": datetime.now(timezone.utc).isoformat(),
              "workspace": str(workspace), "evidence_directory": str(evidence), "baseline_pin": pin,
              "python": {"version": sys.version, "executable": sys.executable, "platform": platform.platform()},
              "git": {"status": "NOT_RUN"}, "commands": [], "failures": [],
              "historical_comparison": {"status": "RUN_REQUESTED" if args.previous_baseline else "NOT_RUN",
                                        "path": str(args.previous_baseline.resolve()) if args.previous_baseline else None,
                                        "reason": None if args.previous_baseline else "No actual previous-package directory supplied"},
              "not_performed": ["Application/runtime verification", "Financial/database/concurrency testing", "Full docs-lint beyond existing verifier", "Remote CI execution", "Human acceptance", "Provider certification", "Deployment"]}
    write_json(evidence / "source-tree-before.json", before)
    report["tool_hashes"] = tree_hashes(HERE)
    app = workspace / "application"
    report["application_manifest_hashes"] = {name: sha(app / name) for name in
        ("composer.json", "composer.lock", "package.json", "package-lock.json", "pnpm-lock.yaml") if (app / name).is_file()}
    report["application_hash_scope"] = "Present dependency manifests only; no claim of application code verification"
    env = os.environ.copy()
    # Keep isolated mutation copies short on Windows; durable reports stay in evidence.
    temporary = Path(tempfile.mkdtemp(prefix='e0-')).resolve()
    report['temporary_fixture_root'] = str(temporary)
    env.update({"PYTHONDONTWRITEBYTECODE": "1", "LALAPAY_DOCS_ROOT": str(docs),
                "LALAPAY_VERIFY_WORKDIR": str(temporary / "regressions")})
    # Record only explicitly selected non-secret variables; never dump the inherited environment.
    report["selected_environment"] = {key: env[key] for key in ("PYTHONDONTWRITEBYTECODE", "LALAPAY_DOCS_ROOT", "LALAPAY_VERIFY_WORKDIR")}

    def command(label, cmd, cwd, child_env=None, expected_tests=None):
        started = datetime.now(timezone.utc).isoformat()
        done = subprocess.run(cmd, cwd=cwd, env=child_env or env, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
        (evidence / (label + ".stdout.txt")).write_text(done.stdout, encoding="utf-8")
        (evidence / (label + ".stderr.txt")).write_text(done.stderr, encoding="utf-8")
        tests = re.search(r"Ran (\d+) tests? in", done.stdout + done.stderr)
        record = {"label": label, "argv": list(map(str, cmd)), "cwd": str(cwd), "started_at": started,
                  "finished_at": datetime.now(timezone.utc).isoformat(), "exit_code": done.returncode,
                  "tests_run": int(tests[1]) if tests else None, "status": "PASS" if done.returncode == 0 else "FAIL"}
        if expected_tests is not None and record["tests_run"] != expected_tests:
            record["status"] = "FAIL"
            record["error"] = f"Expected {expected_tests} executed regression tests"
        report["commands"].append(record)
        if record["status"] == "FAIL":
            report["failures"].append(label)
        return record

    try:
        report["git"] = git_identity(workspace)
        versions = {}
        for line in (HERE / "requirements.lock.txt").read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            name, expected = line.split("==", 1)
            versions[name] = importlib.metadata.version(name)
            if versions[name] != expected:
                raise ValueError(f"Dependency {name} is {versions[name]}, expected locked {expected}")
        report["dependencies"] = versions
        report["pin_checks"] = pin_checks(workspace, pin, before)
        cmd = [sys.executable, "-B", str(docs / "scripts/verify_documentation.py"), "--root", str(docs), "--json", str(evidence / "frozen-verifier.json")]
        if args.previous_baseline:
            cmd += ["--baseline", str(args.previous_baseline.resolve(strict=True))]
        command("frozen-verifier", cmd, docs)
        frozen = json.loads((evidence / "frozen-verifier.json").read_text(encoding="utf-8"))
        report["frozen_verifier_result"] = frozen["result"]
        if args.previous_baseline:
            report["historical_comparison"]["status"] = next((row["status"] for row in frozen["checks"] if "baseline" in row["check"].lower()), "UNVERIFIED")
        command("frozen-regressions", [sys.executable, "-B", "-m", "unittest", "discover", "-s", str(docs / "scripts"), "-p", "test_verify_documentation.py", "-v"], docs,
                expected_tests=pin["frozen_regression_test_count"])
        probes = acceptance_probes(args.acceptance_probe)
        for index, (probe, mandatory) in enumerate(probes, 1):
            probe_env = env.copy()
            probe_env["LALAPAY_E0_EVIDENCE_DIR"] = str(evidence / f"acceptance-{index:02d}")
            probe_env["LALAPAY_E0_FIXTURE_DIR"] = str(temporary / f"a{index}")
            record = command(f"acceptance-{index:02d}", [sys.executable, "-B", str(probe), "-v"], workspace, probe_env,
                             expected_tests=3 if mandatory else None)
            record["mandatory"] = mandatory
            record["expected_tests"] = 3 if mandatory else None
            record["script_sha256"] = sha(probe)
            record["evidence_directory"] = probe_env["LALAPAY_E0_EVIDENCE_DIR"]
            if not record["tests_run"]:
                record["status"] = "FAIL"
                report["failures"].append(f"acceptance-{index:02d}-no-tests")
    except Exception as error:
        report["failures"].append(type(error).__name__ + ": " + str(error))
    finally:
        after = tree_hashes(docs)
        changed = sorted(name for name in set(before) | set(after) if before.get(name) != after.get(name))
        report["source_preservation"] = {"status": "FAIL" if changed else "PASS", "changed_files": changed, "files_before": len(before), "files_after": len(after)}
        if changed:
            report["failures"].append("Frozen source tree changed during verification")
        report["finished_at"] = datetime.now(timezone.utc).isoformat()
        report["result"] = "FAIL" if report["failures"] else "PASS_WITH_SKIPS" if report.get("frozen_verifier_result") == "PASS_WITH_SKIPS" or report["historical_comparison"]["status"] == "NOT_RUN" or report["git"]["status"] != "AVAILABLE" else "PASS"
        write_json(evidence / "run.json", report)
    print(json.dumps({"result": report["result"], "evidence": str(evidence / "run.json"), "failures": report["failures"]}))
    return 1 if report["failures"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
