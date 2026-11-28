#!/usr/bin/env python3
"""Check compact context navigation and committed evidence identity; not product QA."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CAPS = {
    "AGENTS.md": 8000, "README.md": 6000, "context/START-HERE.md": 4000,
    "context/CURRENT-STATE.md": 8000, "context/ACTIVE-TASKS.md": 6000,
    "context/NEXT-ACTIONS.md": 4000, "context/BLOCKERS.md": 4000,
    "context/CONTEXT-LOADING-RULES.md": 4000, "context/MODULE-INDEX.md": 8000,
    "context/HANDOFF-TEMPLATE.md": 4000, "context/CI-PLAN.md": 5000,
    "context/SOURCE-OF-TRUTH.json": 12000,
}
MANIFEST = "context/SOURCE-OF-TRUTH.json"
errors = []

def fail(message):
    errors.append(message)

def resolve(relative):
    candidate = (ROOT / relative).resolve()
    if not candidate.is_relative_to(ROOT):
        raise ValueError(f"path escapes repository: {relative}")
    return candidate

def load(relative):
    return json.loads(resolve(relative).read_text(encoding="utf-8-sig"))

def git(*args):
    return subprocess.check_output(
        ["git", "-C", str(ROOT), *args], text=True, stderr=subprocess.PIPE
    ).strip()

def exists(relative):
    if not isinstance(relative, str) or not resolve(relative).exists():
        fail(f"missing pointer: {relative}")

def check():
    for relative, cap in CAPS.items():
        path = resolve(relative)
        if not path.is_file():
            fail(f"missing compact file: {relative}")
            continue
        content = path.read_text(encoding="utf-8-sig")
        if len(content) > cap:
            fail(f"{relative}: {len(content)} characters exceeds {cap}")
        if path.suffix == ".md":
            for link in re.findall(r"\]\(([^)]+)\)", content):
                target = link.split("#", 1)[0]
                if not target or "://" in target or target.startswith("mailto:"):
                    continue
                dest = (path.parent / target).resolve()
                if not dest.is_relative_to(ROOT) or not dest.exists():
                    fail(f"{relative}: unresolved local link {target}")

    m = load(MANIFEST)
    if m["schema_version"] != 1:
        fail("unknown manifest schema")
    recorded_on = date.fromisoformat(m["recorded_on"]).isoformat()
    current = resolve("context/CURRENT-STATE.md").read_text(encoding="utf-8-sig")
    if not current.startswith(f"# Current observed state\n\nIndex prepared {recorded_on} "):
        fail("current-state snapshot date differs from the manifest")
    observed = m["observed_git_commit"]
    if not isinstance(observed, str) or not re.fullmatch(r"[0-9a-f]{40,64}", observed):
        fail("invalid observed commit identity")
    elif subprocess.run(
        ["git", "-C", str(ROOT), "merge-base", "--is-ancestor", observed, "HEAD"],
        check=False, stderr=subprocess.PIPE,
    ).returncode:
        fail("observed commit is unavailable or is not an ancestor of HEAD")
    c = load(m["supervision"]["control"])
    if str(c["source_release"]) != m["source"]["release"]:
        fail("active source release changed; reconcile compact index")
    for key in ("index", "specification", "errata", "manifest"):
        exists(m["source"][key])
    source_manifest = load(m["source"]["manifest"])
    if source_manifest["library_release"] != m["source"]["release"]:
        fail("source manifest release differs from the compact index")
    source_paths = {doc["doc_id"]: f"documentation/{doc['path']}" for doc in source_manifest["documents"]}
    source_ids = {
        "index": "00-README",
        "specification": "spec/agent_payment_platform_authoritative_v4_4_Final",
        "errata": "spec/ERRATA-V4.4",
    }
    for field, doc_id in source_ids.items():
        if source_paths.get(doc_id) != m["source"][field]:
            fail(f"{field} pointer differs from the canonical source manifest")
    for key in ("playbook", "stage_kit"):
        exists(m["planning"][key])
    for key, value in m["supervision"].items():
        exists(value)
    planning = c["planning_reference"]
    for field, key in (("current_baseline", "playbook"), ("current_live_kit", "stage_kit")):
        actual = str(planning[field]).replace("\\", "/").rstrip("/").split("/")[-1]
        if actual != m["planning"][key]:
            fail(f"active {key} changed; reconcile compact index")
    actual_pairs = {p["stage_id"]: p for p in c["pairs"] if p["status"] == "IN_PROGRESS"}
    expected_pairs = {s["stage"]: s for s in m["workstreams"] if s["status"] == "IN_PROGRESS"}
    if set(actual_pairs) != set(expected_pairs):
        fail("active workstream set changed; reconcile compact index")
    for s in m["workstreams"]:
        for key in ("execution", "assessment", "review", "code_root"):
            exists(s[key])
        p = actual_pairs.get(s["stage"])
        if p and (p["implementation"]["label"] != s["implementer"] or p["review"]["label"] != s["reviewer"]):
            fail(f"{s['stage']}: owner labels changed")
    for relative, expected in m["anchors"].items():
        exists(relative)
        if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{40,64}", expected):
            fail(f"{relative}: invalid blob identity")
            continue
        try:
            actual = git("rev-parse", f"HEAD:{relative}")
        except subprocess.CalledProcessError:
            fail(f"{relative}: missing committed blob")
            continue
        if actual != expected:
            fail(f"{relative}: anchor changed; reconcile summary and manifest")
        result = subprocess.run(
            ["git", "-C", str(ROOT), "diff", "--quiet", "HEAD", "--", relative],
            check=False,
        )
        if result.returncode != 0:
            fail(f"{relative}: working/staged evidence differs from HEAD or diff failed")
    required_anchors = {m["supervision"]["control"], m["source"]["manifest"]}
    required_anchors.update(s[key] for s in m["workstreams"] for key in ("execution", "assessment", "review"))
    for path in sorted(required_anchors - m["anchors"].keys()):
        fail(f"missing required evidence anchor: {path}")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show-anchors", action="store_true", help="print current committed identities, without modifying files")
    args = parser.parse_args()
    try:
        if args.show_anchors:
            m = load(MANIFEST)
            print(json.dumps({p: git("rev-parse", f"HEAD:{p}") for p in m["anchors"]}, indent=2))
            return 0
        check()
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        fail(f"unable to complete context check: {exc}")
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("PASS: compact context navigation and evidence anchors; no product acceptance implied")
    return 0

if __name__ == "__main__":
    sys.exit(main())
