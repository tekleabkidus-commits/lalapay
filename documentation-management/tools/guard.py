"""Read-only documentation integrity and candidate retrieval. No semantic acceptance."""
import csv
import hashlib
import io
import json
from collections import Counter, defaultdict, deque
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
POLICY = ROOT / "documentation-management"

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))

def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], stderr=subprocess.PIPE)

def git_tree(ref):
    result = {}
    for entry in git("ls-tree", "-r", "-z", ref).split(b"\0"):
        if not entry:
            continue
        meta, name = entry.split(b"\t", 1)
        mode, kind, sha = meta.decode("ascii").split()
        result[name.decode("utf-8", "surrogateescape")] = (mode, kind, sha)
    return result

def read_commit(path, ref="HEAD"):
    return git("show", f"{ref}:{path}")

def csv_rows(path):
    return list(csv.DictReader(io.StringIO(read_commit(path).decode("utf-8-sig"), newline="")))

def split_ids(value):
    return {x.strip() for x in (value or "").split(";") if x.strip()}

def under(path, prefixes):
    return any(path.startswith(prefix) for prefix in prefixes)

def preservation_errors(old, new, policy):
    errors = []
    immutable = policy["immutable_prefixes"]
    retained = policy["retained_prefixes"]
    for p, identity in old.items():
        if under(p, immutable):
            if new.get(p) != identity:
                errors.append(f"frozen source identity changed or missing: {p}")
        elif under(p, retained) or (policy["retain_other_markdown"] and p.lower().endswith(".md")):
            if p not in new:
                errors.append(f"retained path missing: {p}")
    for p in new.keys() - old.keys():
        if under(p, immutable):
            errors.append(f"unapproved addition to frozen prefix: {p}")
    return errors

def changed_paths(*args):
    return {p.decode("utf-8", "surrogateescape") for p in git(*args).split(b"\0") if p}


def integrity():
    policy = read_json(POLICY / "DOCUMENT-INVENTORY.json")
    baseline = policy["baseline_commit"]
    errors = []
    actual_tree = git("rev-parse", baseline + "^{tree}").decode().strip()
    if actual_tree != policy["baseline_tree"]:
        errors.append("baseline tree identity mismatch")
    if subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", baseline, "HEAD"], check=False).returncode:
        errors.append("baseline commit is not an ancestor of HEAD")
    old, new = git_tree(baseline), git_tree("HEAD")
    if len(old) != policy["baseline_counts"]["tracked_files"]:
        errors.append("baseline tracked-file count mismatch")
    if sum(p.lower().endswith(".md") for p in old) != policy["baseline_counts"]["markdown_files"]:
        errors.append("baseline Markdown count mismatch")
    for field in ("frozen_file_counts", "retained_file_counts"):
        for prefix, count in policy[field].items():
            if sum(p.startswith(prefix) for p in old) != count:
                errors.append(f"baseline prefix count mismatch: {prefix}")
    errors.extend(preservation_errors(old, new, policy))
    staged = changed_paths("diff", "--cached", "--no-renames", "--name-only", "-z", "HEAD")
    unstaged = changed_paths("diff", "--no-renames", "--name-only", "-z")
    untracked = changed_paths("ls-files", "--others", "-z", "--", *policy["immutable_prefixes"])
    for path in sorted(staged | unstaged | untracked):
        if under(path, policy["immutable_prefixes"]):
            errors.append(f"frozen source differs in index or worktree: {path}")
    deleted = changed_paths("diff", "--no-renames", "--diff-filter=D", "--name-only", "-z")
    deleted |= changed_paths("diff", "--cached", "--no-renames", "--diff-filter=D", "--name-only", "-z", "HEAD")
    errors.extend(preservation_errors(
        {p: old[p] for p in deleted & old.keys() if not under(p, policy["immutable_prefixes"])},
        {}, policy,
    ))
    manifest = json.loads(read_commit(policy["source_manifest"]).decode("utf-8-sig"))
    docs = manifest["documents"]
    if manifest["library_release"] != policy["source_release"] or len(docs) != manifest["count"] or len(docs) != policy["baseline_counts"]["canonical_documents"]:
        errors.append("canonical source release/count mismatch")
    for d in docs:
        path = "documentation/" + d["path"]
        if path not in new:
            errors.append(f"canonical document missing: {path}")
        elif hashlib.sha256(read_commit(path)).hexdigest() != d["sha256"]:
            errors.append(f"canonical SHA-256 mismatch: {path}")
    return errors, {"original_paths": len(old), "canonical_documents_checked": len(docs), "scope": "committed HEAD and local frozen files; live record changes require separate review"}

def load_registers():
    cfg = read_json(POLICY / "REQUIREMENT-REGISTRY.json")
    graph = read_json(POLICY / "DEPENDENCY-GRAPH.json")
    root = cfg["register_root"]
    keys = ("source_documents", "source_sections", "source_units", "work_packages", "acceptance_scenarios")
    data = {k: csv_rows(root + "/" + cfg[k]) for k in keys}
    data["stage_catalog"] = json.loads(read_commit(root + "/CATALOG.json"))["stages"]
    data["edges"] = csv_rows(graph["register_root"] + "/" + graph["edge_register"])
    data["manifest"] = json.loads(read_commit(cfg["source_manifest"]).decode("utf-8-sig"))
    data["source_lines"] = {
        d["doc_id"]: read_commit("documentation/" + d["path"]).decode("utf-8-sig").splitlines()
        for d in data["manifest"]["documents"]
    }
    data["supporting_registers"] = {
        key: f"{root}/{cfg[key]}"
        for key in ("financial_flows", "named_races", "module_ownership", "screen_inventory")
    }
    for path in data["supporting_registers"].values():
        git("cat-file", "-e", f"HEAD:{path}")
    data["cfg"] = cfg
    data["graph"] = graph
    return data

def unique(rows, key, errors):
    out = {}
    for row in rows:
        value = row.get(key)
        if not value or value in out:
            errors.append(f"missing or duplicate {key}: {value}")
        else:
            out[value] = row
    return out

def indices(data):
    errors = []
    docs = unique(data["source_documents"], "doc_id", errors)
    sections = unique(data["source_sections"], "section_id", errors)
    units = unique(data["source_units"], "unit_id", errors)
    tasks = unique(data["work_packages"], "task_id", errors)
    tests = unique(data["acceptance_scenarios"], "test_id", errors)
    return docs, sections, units, tasks, tests, errors

def reach(graph, seeds):
    seen = set(seeds)
    queue = deque(sorted(seen))
    while queue:
        for node in sorted(graph.get(queue.popleft(), ())):
            if node not in seen:
                seen.add(node)
                queue.append(node)
    return seen

def graphs(edges):
    forward, reverse = defaultdict(set), defaultdict(set)
    for edge in edges:
        a, b = edge["node"], edge["depends_on"]
        forward[a].add(b)
        reverse[b].add(a)
    return forward, reverse

def coverage(data):
    docs, sections, units, tasks, tests, errors = indices(data)
    for key, expected in data["cfg"]["expected_counts"].items():
        if len(data[key]) != expected:
            errors.append(f"{key}: expected {expected}, got {len(data[key])}")
    canonical = unique(data["manifest"]["documents"], "doc_id", errors)
    if set(canonical) != set(docs):
        errors.append("source document IDs differ from canonical manifest")
    for did in docs.keys() & canonical.keys():
        a, b = docs[did], canonical[did]
        if a["source_path"] != b["path"] or a["sha256"] != b["sha256"]:
            errors.append(f"source document path/hash mismatch: {did}")
    section_counts, unit_counts = Counter(), Counter()
    source_lines = data["source_lines"]
    covered_lines = defaultdict(set)
    stage_sources = data["graph"].get("stage_review_sources", {})
    configured_sources = set(data["graph"]["mandatory_source_ids"])
    task_sources = data["graph"].get("work_package_review_sources", {})
    if task_sources.keys() - tasks.keys():
        errors.append("review configuration references unknown work packages")
    for source_ids in task_sources.values():
        configured_sources.update(source_ids)
    for source_ids in stage_sources.values():
        configured_sources.update(source_ids)
    if configured_sources - docs.keys():
        errors.append("review configuration references unknown source IDs")
    if stage_sources.keys() - {t["stage_id"] for t in tasks.values()}:
        errors.append("review configuration references unknown stages")
    stages = {t["stage_id"] for t in tasks.values()}
    nodes = stages | set(tasks)
    for sid, s in sections.items():
        did = s["doc_id"]
        section_counts[did] += 1
        if did not in docs or s["source_path"] != docs[did]["source_path"]:
            errors.append(f"section source mismatch: {sid}")
        if not 1 <= int(s["start_line"]) <= int(s["end_line"]) <= len(source_lines.get(did, ())):
            errors.append(f"invalid section range: {sid}")
        if split_ids(s["candidate_work_packages"]) - set(tasks):
            errors.append(f"unknown section work package: {sid}")
    for uid, u in units.items():
        sid, did = u["section_id"], u["doc_id"]
        unit_counts[sid] += 1
        if sid not in sections or did != sections[sid]["doc_id"] or did not in docs:
            errors.append(f"unit source join mismatch: {uid}")
        start, end = int(u["start_line"]), int(u["end_line"])
        lines = source_lines.get(did, ())
        if not 1 <= start <= end <= len(lines):
            errors.append(f"invalid unit range: {uid}")
        else:
            covered_lines[did].update(range(start, end + 1))
            if "\n".join(lines[start - 1:end]) != u["text"]:
                errors.append(f"unit differs from canonical source lines: {uid}")
        if sid in sections and not int(sections[sid]["start_line"]) <= start <= end <= int(sections[sid]["end_line"]):
            errors.append(f"unit outside section range: {uid}")
        if not split_ids(u["candidate_work_packages"]):
            errors.append(f"unit has no candidate mapping: {uid}")
        if hashlib.sha256(u["text"].encode("utf-8")).hexdigest() != u["text_sha256"]:
            errors.append(f"unit text SHA-256 mismatch: {uid}")
        if split_ids(u["candidate_work_packages"]) - set(tasks):
            errors.append(f"unknown unit work package: {uid}")
    for did, d in docs.items():
        if section_counts[did] != int(d["sections"]):
            errors.append(f"section inventory mismatch: {did}")
        if split_ids(d["candidate_work_packages"]) - set(tasks):
            errors.append(f"unknown document work package: {did}")
    for tid, task in tasks.items():
        if split_ids(task["source_ids"]) - set(docs):
            errors.append(f"task references unknown source: {tid}")
        if split_ids(task["dependencies"]) - nodes:
            errors.append(f"task references unknown prerequisite: {tid}")
    for testid, test in tests.items():
        if test["task_id"] not in tasks:
            errors.append(f"acceptance scenario has unknown task: {testid}")
    forward, _ = graphs(data["edges"])
    catalog = {s["id"]: set(s["dependencies"]) for s in data["stage_catalog"]}
    if set(catalog) != stages:
        errors.append("stage catalog and work packages disagree on stage identities")
    for stage, dependencies in catalog.items():
        if dependencies != forward.get(stage, set()):
            errors.append(f"stage catalog/edge prerequisite mismatch: {stage}")
    for tid, task in tasks.items():
        if forward.get(tid, set()) != split_ids(task["dependencies"]):
            errors.append(f"work package/edge prerequisite mismatch: {tid}")
    for edge in data["edges"]:
        if edge["node"] not in nodes or edge["depends_on"] not in nodes:
            errors.append(f"unknown dependency endpoint: {edge['node']} -> {edge['depends_on']}")
    for node in forward:
        if node in reach(forward, forward[node]):
            errors.append(f"dependency cycle: {node}")
    uncovered_lines = 0
    for did, lines in source_lines.items():
        missing = [n for n, line in enumerate(lines, 1) if line.strip() and n not in covered_lines[did]]
        if missing:
            uncovered_lines += len(missing)
            errors.append(f"{did}: {len(missing)} uncovered nonblank source lines, starting at {missing[0]}")
    for sid in sections.keys() - unit_counts.keys():
        errors.append(f"section has no source units: {sid}")
    stats = {"documents": len(docs), "sections": len(sections), "units": len(units), "work_packages": len(tasks), "acceptance_scenarios": len(tests),
             "unclassified_units": sum(u["requirement_classification"] == "UNCLASSIFIED_SOURCE_UNIT" for u in units.values()),
             "source_review_required": sum(u["review_status"] == "SOURCE_REVIEW_REQUIRED" for u in units.values()),
             "units_without_candidate_task": sum(not split_ids(u["candidate_work_packages"]) for u in units.values()),
             "sections_without_units": sum(not unit_counts[s] for s in sections),
             "uncovered_nonblank_lines": uncovered_lines,
             "scope": "structural joins and text hashes only; semantic completeness and applicability not verified"}
    return errors, stats

def dependency_scope(data, task_id, affected=()):
    tasks = {t["task_id"]: t for t in data["work_packages"]}
    stages = {t["stage_id"] for t in tasks.values()}
    valid = set(tasks) | stages
    seeds = {task_id, *affected}
    if not seeds <= valid:
        raise ValueError("unknown work package or stage: " + ", ".join(sorted(seeds - valid)))
    forward, reverse = graphs(data["edges"])
    # Stage prerequisites cover their child tasks; include all, then recurse.
    def expand(nodes, include_parent_gates=False):
        expanded = set(nodes)
        while True:
            starts = expanded.copy()
            if include_parent_gates:
                for node in expanded & tasks.keys():
                    starts.update(forward.get(tasks[node]["stage_id"], ()))
            nxt = reach(forward, starts)
            nxt |= {t for t, row in tasks.items() if row["stage_id"] in nxt}
            if nxt == expanded:
                return nxt
            expanded = nxt
    direct = seeds | {t for t, row in tasks.items() if row["stage_id"] in seeds}
    closure = expand(direct)
    context_nodes = expand(direct, include_parent_gates=True)
    # Include stage-level consumers even for a substage; this is impact review only.
    impact_seeds = context_nodes | {tasks[t]["stage_id"] for t in context_nodes if t in tasks}
    impact = reach(reverse, impact_seeds) - context_nodes
    return {"direct": sorted(direct), "prerequisites": sorted(closure - direct),
            "additional_parent_stage_prerequisites": sorted(context_nodes - closure),
            "reverse_impact_candidates": sorted(impact)}

def required_documents(data, selected, tasks, doc_ids, extra_sources=()):
    selected_tasks = selected & tasks.keys()
    required = set(data["graph"]["mandatory_source_ids"]) | set(extra_sources)
    unknown = required - doc_ids
    if unknown:
        raise ValueError("unknown source IDs: " + ", ".join(sorted(unknown)))
    for tid in selected_tasks:
        required |= split_ids(tasks[tid]["source_ids"])
        required.update(data["graph"].get("work_package_review_sources", {}).get(tid, []))
    review_sources = data["graph"].get("stage_review_sources", {})
    selected_stages = (selected - tasks.keys()) | {tasks[tid]["stage_id"] for tid in selected_tasks}
    for stage in selected_stages:
        required.update(review_sources.get(stage, ()))
    if required - doc_ids:
        raise ValueError("task source pointers unresolved: " + ", ".join(sorted(required - doc_ids)))
    return required

def build_packet(data, task_id, affected=(), extra_sources=()):
    docs, sections, units, tasks, tests, errors = indices(data)
    if errors:
        raise ValueError("; ".join(errors))
    scope = dependency_scope(data, task_id, affected)
    selected = set(scope["direct"] + scope["prerequisites"] + scope["additional_parent_stage_prerequisites"])
    selected_tasks = selected & tasks.keys()
    direct_tasks = set(scope["direct"]) & tasks.keys()
    required = required_documents(data, selected, tasks, docs.keys(), extra_sources)
    # Include every unit for required documents, plus all units allocated to selected tasks.
    # No truncation or ranking; document-only fallback and unresolved mappings remain visible.
    candidates = []
    for uid, u in units.items():
        mapped = split_ids(u["candidate_work_packages"])
        if u["doc_id"] not in required and not (mapped & selected_tasks):
            continue
        d = docs[u["doc_id"]]
        candidates.append({"unit_id": uid, "section_id": u["section_id"], "doc_id": u["doc_id"],
            "source_path": "documentation/" + d["source_path"], "start_line": int(u["start_line"]), "end_line": int(u["end_line"]),
            "text_sha256": u["text_sha256"], "mapping_basis": u["mapping_basis"], "review_status": u["review_status"],
            "classification": u["requirement_classification"], "candidate_work_packages": sorted(mapped),
            "scope": "direct" if mapped & direct_tasks else "candidate",
            "applicability": "REVIEW_REQUIRED"})
    included_docs = required | {u["doc_id"] for u in candidates}
    return {"task": task_id, "scope": scope, "source_documents": [{"doc_id": d, "path": "documentation/" + docs[d]["source_path"], "sha256": docs[d]["sha256"]} for d in sorted(included_docs)],
            "units": candidates, "acceptance_scenarios": [{"test_id": t, "task_id": row["task_id"], "register_status": row["status"]} for t, row in tests.items() if row["task_id"] in selected_tasks],
            "unallocated_unit_ids": sorted(uid for uid, u in units.items() if not split_ids(u["candidate_work_packages"])),
            "supporting_registers": data.get("supporting_registers", {}),
            "review_required": True, "warning": "Candidate retrieval only: review source authority, unclassified/fallback and omitted dependencies, reverse effects, relevant races/flows/screens and all open gates. No acceptance or completeness assertion."}
