"""Build a disposable SQLite FTS5 index and read cited passages from Git."""
import argparse
from contextlib import closing
import hashlib
import json
import re
from pathlib import Path
import sqlite3
import sys
import tempfile

from guard import (ROOT, POLICY, read_json, coverage, csv_rows, dependency_scope, git, git_tree,
                   integrity, load_registers, read_commit, required_documents, split_ids)

SCHEMA = """
CREATE TABLE meta(head TEXT);
CREATE TABLE record(kind TEXT, id TEXT, register_path TEXT, ordinal INTEGER, data TEXT,
                    PRIMARY KEY(kind,id));
CREATE VIRTUAL TABLE search USING fts5(body);
CREATE TABLE unit(id TEXT PRIMARY KEY, section TEXT, doc TEXT, start INTEGER, end INTEGER);
CREATE INDEX by_section ON unit(section);
CREATE INDEX by_document ON unit(doc);
CREATE TABLE reference(label TEXT, unit TEXT, PRIMARY KEY(label,unit)) WITHOUT ROWID;
CREATE TABLE allocation(task TEXT, unit TEXT, PRIMARY KEY(task,unit)) WITHOUT ROWID;
CREATE TABLE scope(node TEXT PRIMARY KEY, data TEXT);
CREATE TABLE scope_task(node TEXT, task TEXT, PRIMARY KEY(node,task)) WITHOUT ROWID;
CREATE TABLE scope_doc(node TEXT, doc TEXT, PRIMARY KEY(node,doc)) WITHOUT ROWID;
"""
KEYS = {"source_documents": "doc_id", "source_sections": "section_id",
        "source_units": "unit_id", "work_packages": "task_id", "acceptance_scenarios": "test_id",
        "financial_flows": "flow_id", "named_races": "race_id", "module_ownership": "module",
        "screen_inventory": "screen_id"}


def head():
    return git("rev-parse", "HEAD").decode().strip()


def fresh_inputs():
    # Both views matter when staged and unstaged edits cancel each other.
    inputs = ["documentation/", "implementation-playbook-1.0.1/", "documentation-management/",
              "context/", "supervision/", "evidence/", "delivery/", "reviews/", "outputs/", "work/"]
    inputs.extend(read_json(POLICY / "DOCUMENT-INVENTORY.json")["immutable_prefixes"])
    for args in (("diff", "--cached", "--name-only", "HEAD"), ("diff", "--name-only"),
                 ("ls-files", "--others", "--exclude-standard", "--exclude=documentation-management/tools/__pycache__/*.pyc")):
        if git(*args, "--", *inputs):
            raise ValueError("index inputs have local changes; use a clean checkout")


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def add_record(db, kind, identity, path, ordinal, row, body):
    result = db.execute("INSERT INTO record VALUES(?,?,?,?,?)",
                        (kind, identity, path, ordinal, json.dumps(row, ensure_ascii=False)))
    db.execute("INSERT INTO search(rowid,body) VALUES(?,?)", (result.lastrowid, body))


def populate(db, revision):
    errors, _ = integrity()
    if errors:
        raise ValueError(errors[:5])
    data = load_registers()
    errors, stats = coverage(data)
    if errors:
        raise ValueError(errors[:5])
    db.executescript(SCHEMA)
    db.execute("INSERT INTO meta VALUES(?)", (revision,))
    cfg = data["cfg"]
    root = cfg["register_root"] + "/"
    docs = {r["doc_id"] for r in data["source_documents"]}
    tasks = {r["task_id"]: r for r in data["work_packages"]}
    stages = {r["stage_id"] for r in tasks.values()}
    for kind, key in KEYS.items():
        path = root + cfg[kind]
        rows = data[kind] if kind in data else csv_rows(path)
        for n, row in enumerate(rows, 1):
            if split_ids(row.get("normative_owner")) - docs:
                raise ValueError(f"unresolved owner in {kind} {row[key]}")
            if row.get("qualification_task") and row["qualification_task"] not in tasks:
                raise ValueError(f"unknown qualification task for {row[key]}")
            if kind == "named_races":
                line = int(row["source_line"])
                lines = data["source_lines"][row["source_doc"]]
                if not 1 <= line <= len(lines) or lines[line-1].split("|")[1:2] != [" " + row[key] + " "]:
                    raise ValueError(f"invalid race citation {row[key]}")
            if kind == "source_units":
                db.execute("INSERT INTO unit VALUES(?,?,?,?,?)", (row[key], row["section_id"],
                           row["doc_id"], int(row["start_line"]), int(row["end_line"])))
                labels = set(re.findall(r"\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+(?:\.[0-9]+)*\b", row["text"]))
                db.executemany("INSERT INTO reference VALUES(?,?)", [(label, row[key]) for label in labels])
                db.executemany("INSERT INTO allocation VALUES(?,?)",
                               [(task, row[key]) for task in split_ids(row["candidate_work_packages"])])
            add_record(db, kind, row[key], path, n, row, row.get("text") or " ".join(row.values()))

    edge_path = data["graph"]["register_root"] + "/" + data["graph"]["edge_register"]
    for n, row in enumerate(data["edges"], 1):
        add_record(db, "dependencies", row["node"] + " -> " + row["depends_on"], edge_path, n,
                   row, " ".join(row.values()))
    for node in sorted(tasks.keys() | stages):
        scope = dependency_scope(data, node)
        selected = set(scope["direct"] + scope["prerequisites"] + scope["additional_parent_stage_prerequisites"])
        db.execute("INSERT INTO scope VALUES(?,?)", (node, json.dumps(scope)))
        db.executemany("INSERT INTO scope_task VALUES(?,?)", [(node, t) for t in selected & tasks.keys()])
        db.executemany("INSERT INTO scope_doc VALUES(?,?)",
                       [(node, d) for d in required_documents(data, selected, tasks, docs)])
    for path, (_, _, blob) in git_tree(revision).items():
        if path.startswith(("evidence/", "delivery/", "reviews/", "supervision/", "work/", "outputs/")):
            add_record(db, "evidence", path, path, None, {"path": path, "blob": blob}, path)
    db.commit()
    return stats


def build(target):
    revision = head()
    fresh_inputs()
    if target.exists() or target.is_relative_to(ROOT):
        raise ValueError("choose a new index directory outside the checkout")
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        folder = Path(tmp) / "ready"
        folder.mkdir()
        file = folder / "index.sqlite"
        with closing(sqlite3.connect(file)) as db:
            stats = populate(db, revision)
        (folder / "sha256").write_text(digest(file))
        fresh_inputs()
        if head() != revision:
            raise ValueError("HEAD changed during build")
        folder.rename(target)
    return stats


def record(db, kind, identity):
    row = db.execute("SELECT data FROM record WHERE kind=? AND id=?", (kind, identity)).fetchone()
    if not row:
        raise ValueError(f"unknown {kind} identity {identity}")
    return json.loads(row[0])


def query(db, args, revision):
    clauses, params = ["r.kind=?"], [args.kind]
    scope = None
    node = args.task or args.dependency
    owners = []
    if args.module:
        module = record(db, "module_ownership", args.module)
        node = module["primary_stage"]
        owners = sorted(split_ids(module["normative_owner"]))
    if node:
        item = db.execute("SELECT data FROM scope WHERE node=?", (node,)).fetchone()
        if not item:
            raise ValueError(f"unknown stage or substage {node}")
        scope = json.loads(item[0])
        if args.kind == "dependencies":
            field = "depends_on" if args.dependency else "node"
            clauses.append("json_extract(r.data, ?) = ?")
            params.extend(["$." + field, node])
        elif args.kind == "acceptance_scenarios":
            clauses.append("json_extract(r.data, '$.task_id') IN (SELECT task FROM scope_task WHERE node=?)")
            params.append(node)
        elif args.kind != "source_units":
            raise ValueError("scope applies to passages, dependencies and acceptance scenarios")
    if node and args.kind == "source_units":
        condition = """u.doc IN (SELECT doc FROM scope_doc WHERE node=?) OR
            u.id IN (SELECT a.unit FROM scope_task s JOIN allocation a ON a.task=s.task WHERE s.node=?)"""
        params.extend([node, node])
        if owners:
            condition += " OR u.doc IN (" + ",".join("?" for _ in owners) + ")"
            params.extend(owners)
        clauses.append("(" + condition + ")")
    if args.id:
        clauses.append("r.id=?")
        params.append(args.id)
    if args.source or args.section:
        if args.kind != "source_units":
            raise ValueError("source and section selectors apply to passages")
        for name, value in (("doc", args.source), ("section", args.section)):
            if value:
                clauses.append("u." + name + "=?")
                params.append(value)
    if args.reference:
        if args.kind != "source_units":
            raise ValueError("exact references apply to passages")
        clauses.append("r.id IN (SELECT unit FROM reference WHERE label=?)")
        params.append(args.reference)
    if args.text:
        clauses.append("r.rowid IN (SELECT rowid FROM search WHERE search MATCH ?)")
        params.append(args.text)
    tables = "record r"
    if args.kind == "source_units":
        tables += " JOIN unit u ON u.id=r.id"
    where = " FROM " + tables + " WHERE " + " AND ".join(clauses)
    total = db.execute("SELECT count(*)" + where, params).fetchone()[0]
    if args.require_hit and not total:
        raise ValueError("required passage or register identity absent from selection")
    rows = db.execute("SELECT r.id,r.data,r.register_path,r.ordinal" + where +
                      " ORDER BY r.id LIMIT ? OFFSET ?", [*params, args.limit, args.offset])
    results = []
    for identity, payload, register, ordinal in rows:
        row = json.loads(payload)
        if args.kind == "source_units":
            row = passage(db, row, args, revision)
        results.append({"id": identity, "register": register, "record_number": ordinal, "value": row})
    companions = []
    for identity in dict.fromkeys(args.companion):
        row = record(db, "source_units", identity)
        companions.append({"id": identity, "value": passage(db, row, args, revision)})
    return {"commit": revision, "reviewer_selected_companions": companions, "total_candidates": total, "offset": args.offset,
            "applicability": "UNRESOLVED; review source, exceptions, errata and cross-module owners",
            "authority": ["documentation/" + record(db, "source_documents", doc)["source_path"]
                          for doc in ("spec/agent_payment_platform_authoritative_v4_4_Final", "spec/ERRATA-V4.4")],
            "dependency_scope": scope if args.show_scope else None, "results": results}


def passage(db, unit, args, revision):
    doc = record(db, "source_documents", unit["doc_id"])
    path = "documentation/" + doc["source_path"]
    raw = read_commit(path, revision)
    if hashlib.sha256(raw).hexdigest() != doc["sha256"]:
        raise ValueError("source identity mismatch")
    lines = raw.decode("utf-8-sig").splitlines()
    start, end = int(unit["start_line"]), int(unit["end_line"])
    if hashlib.sha256("\n".join(lines[start-1:end]).encode()).hexdigest() != unit["text_sha256"]:
        raise ValueError("incorrect unit citation")
    section = record(db, "source_sections", unit["section_id"])
    left, right = max(1, start-args.around), min(len(lines), end+args.around)
    if args.whole_section:
        left, right = int(section["start_line"]), int(section["end_line"])
    return {"doc_id": unit["doc_id"], "path": path, "lines": [start, end],
            "section": unit["section_id"], "section_title": section["title"],
            "displayed_lines": [left, right], "text": "\n".join(lines[left-1:right]),
            "review_status": unit["review_status"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["build", "query"])
    parser.add_argument("directory", type=Path)
    parser.add_argument("--kind", choices=[*KEYS, "dependencies", "evidence"], default="source_units")
    parser.add_argument("--id")
    parser.add_argument("--source")
    parser.add_argument("--section")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--task", help="stage or substage with prerequisites")
    group.add_argument("--dependency", help="select the named prerequisite and its own dependency scope")
    group.add_argument("--module")
    parser.add_argument("--show-scope", action="store_true")
    parser.add_argument("--reference", help="exact source label, for example INV-014")
    parser.add_argument("--require-hit", action="store_true", help="exit nonzero for an empty selection")
    parser.add_argument("--text", help="SQLite FTS5 query")
    parser.add_argument("--companion", action="append", default=[], metavar="UNIT_ID",
                        help="also return this reviewer-selected exception or cross-reference regardless of page or scope")
    parser.add_argument("--whole-section", action="store_true")
    parser.add_argument("--around", type=int, default=1)
    parser.add_argument("--limit", type=int, default=3)
    parser.add_argument("--offset", type=int, default=0)
    args = parser.parse_args()
    target = args.directory.resolve()
    if args.action == "build":
        return build(target)
    if min(args.offset, args.around) < 0 or args.limit < 1:
        raise ValueError("invalid page size, offset or context range")
    fresh_inputs()
    file = target / "index.sqlite"
    if digest(file) != (target / "sha256").read_text():
        raise ValueError("index digest mismatch; rebuild")
    with closing(sqlite3.connect(file.as_uri()+"?mode=ro&immutable=1", uri=True)) as db:
        revision = head()
        if db.execute("SELECT head FROM meta").fetchone() != (revision,):
            raise ValueError("stale index; rebuild for current HEAD")
        return query(db, args, revision)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=False))
    except (ValueError, OSError, sqlite3.Error, KeyError) as error:
        sys.exit("BLOCKED: " + str(error))
