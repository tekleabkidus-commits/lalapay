"""Replay the reviewed LalaPay workflow shell steps on a trusted commit."""
import argparse
import hashlib
import json
import os
import platform
import re
import signal
import time
import shutil
import sqlite3
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml


# Review checkout, setup, artifact retention and shell semantics on workflow drift.
PINS = {
    "documentation-baseline.yml": {
        "77dd6236d5f660d7437766d7b5f0379af44f0303db87f9ea6a052abd12749c7f",
        "a5d29ff199486b507a75ec8f49f052b94abd19da5ba0cc7f39d2b7f41c0a50e3",
    },
    "context-integrity.yml": {"f21e9823fd1c5bdaa7665ba62b4ef43569cb38105c1317bf15202d2c8c3e4aaf"},
    "documentation-protection.yml": {"f3e4ef8b8c418d0ead4b0d79e402413f305e2dec20f090705d20d9f3d0bdd2d4"},
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(args):
    out = args.output.resolve()
    out.mkdir(mode=0o700, parents=True, exist_ok=False)
    repo = args.repo.resolve()
    wheels = args.wheels.resolve()
    report = dict(commit=args.commit, origin="local", status="INCOMPLETE", commands=[],
                  runner_sha256=digest(Path(__file__)), os=platform.platform(),
                  os_release=platform.freedesktop_os_release(), python=sys.version,
                  sqlite=sqlite3.sqlite_version, pyyaml=yaml.__version__,
                  python_sha256=digest(Path(sys.executable)),
                  wheels={p.name: digest(p) for p in sorted(wheels.glob("*.whl"))})

    def save():
        tmp = out / "report.tmp"
        tmp.write_text(json.dumps(report, indent=2) + "\n")
        tmp.replace(out / "report.json")

    def command(argv, cwd, env):
        entry = dict(argv=list(map(str, argv)), cwd=str(cwd),
                     started=datetime.now(timezone.utc).isoformat())
        report["commands"].append(entry)
        log = out / f"command-{len(report['commands']):02}.log"
        entry["log"] = log.name
        save()
        with log.open("wb") as stream:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                entry.update(timed_out=True, started_process=False)
                code = 124
            else:
                with subprocess.Popen(argv, cwd=cwd, env=env, stdout=stream,
                                      stderr=subprocess.STDOUT, start_new_session=True) as child:
                    try:
                        code = child.wait(timeout=remaining)
                    except subprocess.TimeoutExpired:
                        os.killpg(child.pid, signal.SIGKILL)
                        entry.update(timed_out=True, child_returncode=child.wait())
                        code = 124
        entry.update(exit_code=code, sha256=digest(log))
        save()
        return code

    save()
    if sys.version_info[:3] != (3, 14, 3) or not re.fullmatch("[a-f0-9]{40}", args.commit):
        raise ValueError("Use Python 3.14.3 and a full commit ID")
    if subprocess.check_output(["git", "-C", repo, "rev-parse", "--is-shallow-repository"],
                               text=True).strip() != "false":
        raise ValueError("Full repository history is required")
    workflows = Path(".github/workflows")
    names = subprocess.check_output(["git", "-C", repo, "ls-tree", "--name-only",
                                     args.commit + ":.github/workflows"], text=True).splitlines()
    if set(names) not in (set(PINS), {"documentation-baseline.yml"}):
        raise ValueError("Unreviewed workflow inventory")
    # The review branch introduced two additional mandatory workflows.
    if set(names) != set(PINS):
        intro = subprocess.check_output(["git", "-C", repo, "log", "-1", "--format=%H",
                                         args.commit, "--", str(workflows / "context-integrity.yml")])
        if intro.strip():
            raise ValueError("Mandatory review workflow removed")
    passed = True
    for name in sorted(names):
        blob = subprocess.check_output(["git", "-C", repo, "show", f"{args.commit}:{workflows}/{name}"])
        workflow_hash = hashlib.sha256(blob).hexdigest()
        if workflow_hash not in PINS[name]:
            raise ValueError(f"Unreviewed workflow bytes: {name}")
        job_spec, = yaml.safe_load(blob)["jobs"].values()
        deadline = time.monotonic() + job_spec["timeout-minutes"] * 60
        job = out / Path(name).stem
        job.mkdir()
        home, tmp, src, venv = (job / n for n in ("home", "temp", "src", "venv"))
        home.mkdir()
        tmp.mkdir()
        env = dict(PATH=os.defpath, HOME=str(home), TMPDIR=str(tmp), RUNNER_TEMP=str(tmp),
                   LANG="C.UTF-8", TZ="UTC", PIP_NO_INDEX="1", PIP_FIND_LINKS=str(wheels),
                   GIT_CONFIG_NOSYSTEM="1", PIP_CONFIG_FILE=os.devnull, PYTHONNOUSERSITE="1")
        if command(["git", "clone", "--no-local", "--no-checkout", repo, src], job, env):
            raise RuntimeError("Full local clone failed")
        if command(["git", "fetch", "--no-tags", "origin", args.commit], src, env):
            raise RuntimeError("Fetching exact object failed")
        if command(["git", "checkout", "--detach", args.commit], src, env):
            raise RuntimeError("Checkout failed")
        if subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=src, env=env,
                                   text=True).strip() != args.commit:
            raise RuntimeError("Checkout identity mismatch")
        workflow = src / workflows / name
        if digest(workflow) != workflow_hash:
            raise ValueError(f"Unreviewed workflow bytes: {name}")
        if command([sys.executable, "-m", "venv", venv], job, env):
            raise RuntimeError("venv setup failed")
        env["PATH"] = str(venv / "bin") + ":" + os.defpath
        (job / "environment.json").write_text(json.dumps(env, indent=2))
        report.setdefault("workflows", {})[name] = workflow_hash
        for argv in (["git", "show", "-s", "--format=%H %T %P", "HEAD"], ["git", "--version"],
                     ["bash", "--version"], ["python", "-VV"], ["python", "-m", "pip", "--version"]):
            if command(argv, src, env):
                raise RuntimeError("Environment capture failed")
        for step in job_spec["steps"]:
            if "run" in step:
                overrides = step.get("env", {})
                report["commands_env_next"] = overrides
                status = command(["bash", "-e", "-o", "pipefail", "-c", step["run"]], src, env | overrides)
                report["commands"][-1]["step_env"] = report.pop("commands_env_next")
                passed &= status == 0
        if command(["python", "-m", "pip", "freeze", "--all"], src, env):
            raise RuntimeError("Dependency capture failed")
        if name == "documentation-baseline.yml":
            for relative in ("evidence/ci/E0.01", "evidence/ci/E0.01-wrapper"):
                retained = src / relative
                if retained.is_dir() and any(p.is_file() for p in retained.rglob("*")):
                    shutil.copytree(retained, job / Path(relative).name)
                else:
                    report.setdefault("missing_artifacts", []).append(relative)
                    passed = False
        shutil.rmtree(src)
        shutil.rmtree(venv)
        shutil.rmtree(home)
    report["status"] = "LOCAL_COMMANDS_PASSED" if passed else "LOCAL_FAILED"
    save()
    with (out / "SHA256SUMS").open("x") as manifest:
        for path in sorted(out.rglob("*")):
            if path.is_file() and path != Path(manifest.name):
                print(digest(path), path.relative_to(out), sep="  ", file=manifest)
    return 0 if passed else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("repo", "wheels", "output"):
        parser.add_argument("--" + key, required=True, type=Path)
    parser.add_argument("--commit", required=True)
    sys.exit(run(parser.parse_args()))
