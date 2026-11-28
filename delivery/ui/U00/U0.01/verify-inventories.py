#!/usr/bin/env python3
"""Read-only U0 inventory/source verifier. Citation overlap is never semantic PASS."""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
PLAYBOOK = ROOT / "implementation-playbook-1.0.1"
BASELINE = PLAYBOOK / "reference/baseline-2.1.0"
OUTPUT = pathlib.Path(__file__).resolve().parent
DEFAULT_INPUTS = ("inventory-agent-backoffice.json", "inventory-admin-checkout.json")
PROPOSALS = {
    "frontend/01": "U0.03; cross-cutting UI clauses also U0.02/U0.04",
    "frontend/02": "U0.01",
    "frontend/03": "U0.01",
    "frontend/04": "U0.01",
    "frontend/05": "U0.01",
    "frontend/08": "U0.04",
    "frontend/09": "U0.03/U0.04; dangerous-dialog clauses U0.02",
    "frontend/10": "U0.02; full-screen inventory acceptance U0.01",
    "api/08": "U0.04",
    "api/09": "U0.04",
    "security/03": "U0.01/U0.04",
    "implementation/03": "U0.03; applicable coding/evidence duties all U0 children",
    "implementation/05": "U0.01/U0.02/U0.03/U0.04 acceptance reconciliation",
    "infrastructure/02": "U0.03; E0/E2 environment joins remain open",
    "infrastructure/11": "U0.03; E0/deployment owner joins remain open",
}

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def relative(path):
    return path.resolve().relative_to(ROOT).as_posix()

def csv_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))

def parts(value):
    return [x.strip() for x in value.split(";") if x.strip()]

def markup_lines(lines):
    """Only syntactic metadata/markup is reference-only; prose remains reviewable."""
    result = {}
    front = bool(lines and lines[0].strip() == "---")
    for index, line in enumerate(lines, 1):
        text = line.strip()
        if front:
            result[index] = "FRONT_MATTER_METADATA"
            if index > 1 and text == "---":
                front = False
        elif not text:
            result[index] = "BLANK_LINE"
        elif line.startswith("#"):
            result[index] = "SECTION_HEADING_REFERENCE"
        elif text in ("---", "***", "___") or re.fullmatch(r"\|[\s:|\-]+\|", text):
            result[index] = "SEPARATOR_REFERENCE"
        elif text.startswith("~~~") or text.startswith(chr(96) * 3):
            result[index] = "CODE_FENCE_REFERENCE"
        elif text.startswith("|") and index < len(lines) and re.fullmatch(r"\|[\s:|\-]+\|", lines[index].strip()):
            result[index] = "TABLE_COLUMN_HEADER_REFERENCE"
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", action="append", help="Workspace-relative inventory path; repeat for both inputs")
    parser.add_argument("--allow-incomplete", action="store_true", help="Save honest incomplete report and return zero for absent partner input")
    args = parser.parse_args()
    previous_report = OUTPUT / "inventory-validation.json"
    run_history = []
    if previous_report.is_file():
        previous = json.loads(previous_report.read_text(encoding="utf-8-sig"))
        run_history = previous.get("runHistory", []) + [{
            "generatedAt": previous.get("generatedAt"), "command": previous.get("command"),
            "structuralStatus": previous.get("structuralStatus"),
            "frontendContentAllocation": previous.get("frontendContentAllocation"),
            "counts": previous.get("counts"), "unitDispositionCounts": previous.get("unitDispositionCounts"),
            "missingInputs": previous.get("missingInputs"), "issues": previous.get("issues"),
            "inventoryInputs": [x for x in previous.get("inputManifest", []) if x.get("kind") == "inventory"],
            "previousReportSha256": digest(previous_report),
        }]
    inputs = [ROOT / p for p in args.inventory] if args.inventory else [OUTPUT / p for p in DEFAULT_INPUTS]
    input_names = [relative(p) for p in inputs]
    manifest = {}
    issues = []
    checks = []
    cache = {}

    def read_lines(path):
        if path not in cache:
            cache[path] = path.read_text(encoding="utf-8-sig").splitlines()
        return cache[path]

    def remember(path, kind):
        key = relative(path)
        current = {"path": key, "sha256": digest(path), "bytes": path.stat().st_size, "kind": kind}
        if key in manifest and manifest[key]["sha256"] != current["sha256"]:
            problem("INPUT_CHANGED_DURING_VERIFICATION", {"path": key, "before": manifest[key]["sha256"], "after": current["sha256"]})
        elif key not in manifest:
            manifest[key] = current

    def problem(code, detail, severity="ERROR"):
        issues.append({"code": code, "detail": detail, "severity": severity})

    resolved_sources = {}
    def resolve_source(raw):
        if not isinstance(raw, str) or not raw:
            raise ValueError("source path must be a nonempty string")
        p = pathlib.Path(raw)
        p = (p if p.is_absolute() else ROOT / p).resolve()
        p.relative_to(ROOT)
        if "interactive-demo" in p.parts:
            raise ValueError("unapproved source path rejected")
        if not p.is_file():
            raise FileNotFoundError(raw)
        if p in resolved_sources:
            return resolved_sources[p]
        old_prefix = ROOT / 'implementation-playbook-1.0.0/reference/baseline-2.1.0'
        if p.is_relative_to(old_prefix):
            current = BASELINE / p.relative_to(old_prefix)
            if not current.is_file() or digest(current) != digest(p):
                raise ValueError('SUP-007 source transition requires identical frozen bytes')
            remember(p, 'historical_identical_source')
            resolved_sources[p] = current.resolve()
            return current.resolve()
        return p

    registers = {
        "documents": PLAYBOOK / "registers/SOURCE-DOCUMENTS.csv",
        "sections": PLAYBOOK / "registers/SOURCE-SECTIONS.csv",
        "units": PLAYBOOK / "registers/SOURCE-UNITS.csv",
        "screens": PLAYBOOK / "registers/SCREEN-INVENTORY.csv",
        "reading": PLAYBOOK / "ui/U00/SOURCE-READING-LIST.md",
    }
    for p in registers.values():
        remember(p, "accepted_planning_input")
    remember(pathlib.Path(__file__).resolve(), "verifier")
    docs = {r["doc_id"]: r for r in csv_rows(registers["documents"])}
    sections = {r["section_id"]: r for r in csv_rows(registers["sections"])}
    units = csv_rows(registers["units"])
    accepted_screens = {r["screen_id"]: r for r in csv_rows(registers["screens"])}
    reading_sections = set(re.findall(r"SRC\d+-S\d+", registers["reading"].read_text(encoding="utf-8-sig")))
    missing_reading_sections = reading_sections - sections.keys()
    if missing_reading_sections:
        problem("READING_SECTION_NOT_IN_REGISTER", sorted(missing_reading_sections))
    by_reading = {u["unit_id"] for u in units if u["section_id"] in reading_sections}
    by_work = {u["unit_id"] for u in units if u["primary_stage"] == "U0" or any(x.startswith("U0.") for x in parts(u["candidate_work_packages"]))}
    assigned_ids = by_reading | by_work
    assigned = [u for u in units if u["unit_id"] in assigned_ids]
    if by_reading != by_work:
        problem("READING_VS_WORK_ALLOCATION_DIFFERENCE", {"onlyReading": sorted(by_reading-by_work), "onlyWork": sorted(by_work-by_reading)}, "ALLOCATION_GAP")
    assigned_docs = sorted({u["doc_id"] for u in assigned})
    doc_paths = {}
    for doc_id in assigned_docs:
        entry = docs[doc_id]
        path = BASELINE / entry["source_path"]
        doc_paths[doc_id] = path.resolve()
        remember(path, "U0_assigned_frozen_source")
        if digest(path).lower() != entry["sha256"].lower():
            problem("SOURCE_DOCUMENT_REGISTER_HASH_MISMATCH", doc_id)

    loaded = []
    missing_inputs = []
    refs = []
    seen_screen_ids = set()
    seen_obligation_ids = set()
    all_gap_ids = set()
    all_screens = []
    all_gaps = []
    matched_derived = set()
    declared_by_inventory = {}

    def cite(raw, inventory_name, record_id, screen_id, kind, disposition=""):
        if not isinstance(raw, dict):
            problem("MALFORMED_CITATION", {"input": inventory_name, "id": record_id, "value": repr(raw)})
            return
        try:
            path = resolve_source(raw.get("path"))
            a, b = raw.get("lineStart"), raw.get("lineEnd")
            if not isinstance(a, int) or not isinstance(b, int) or isinstance(a, bool) or isinstance(b, bool):
                raise ValueError("lineStart/lineEnd must be integers")
            if not 1 <= a <= b <= len(read_lines(path)):
                raise ValueError("source range out of bounds")
            if not raw.get("section"):
                raise ValueError("section citation missing")
            if path not in declared_by_inventory.get(inventory_name, set()):
                problem("CITED_SOURCE_WITHOUT_DECLARED_SNAPSHOT_HASH", {"input": inventory_name, "id": record_id, "path": relative(path)})
            remember(path, "inventory_cited_source")
            refs.append({"path": path, "start": a, "end": b, "inventory": inventory_name, "recordId": record_id,
                         "screenId": screen_id, "kind": kind, "disposition": disposition})
        except (ValueError, FileNotFoundError, OSError) as exc:
            problem("INVALID_CITATION", {"input": inventory_name, "id": record_id, "citation": raw, "error": str(exc)})

    for path in inputs:
        name = relative(path)
        if not path.is_file():
            missing_inputs.append(name)
            continue
        remember(path, "inventory")
        try:
            inventory = json.loads(path.read_text(encoding="utf-8-sig"))
        except (ValueError, OSError) as exc:
            problem("INVALID_INVENTORY_JSON", {"input": name, "error": str(exc)})
            continue
        for key in ("sources", "screens", "obligations", "gaps"):
            if not isinstance(inventory.get(key), list):
                problem("INVALID_INVENTORY_SCHEMA", {"input": name, "missingList": key})
        if any(not isinstance(inventory.get(k), list) for k in ("sources", "screens", "obligations", "gaps")):
            continue
        declared_by_inventory[name] = set()
        for source in inventory["sources"]:
            try:
                p = resolve_source(source.get("path"))
                declared_by_inventory[name].add(p)
                remember(p, "inventory_declared_source")
                if digest(p).lower() != str(source.get("sha256", "")).lower():
                    problem("INVENTORY_SOURCE_HASH_MISMATCH", {"input": name, "source": source})
            except (ValueError, FileNotFoundError, OSError) as exc:
                problem("INVALID_DECLARED_SOURCE", {"input": name, "source": source, "error": str(exc)})
        for screen in inventory["screens"]:
            sid = screen.get("id")
            if not isinstance(sid, str) or not re.fullmatch(r"UIINV-(AG|BO|SA|CO)-\d{3}", sid):
                problem("INVALID_SCREEN_ID", {"input": name, "id": sid})
            if sid in seen_screen_ids:
                problem("DUPLICATE_SCREEN_ID", sid)
            seen_screen_ids.add(sid)
            all_screens.append(screen)
            required = ("sourceRefs", "surface", "title", "kind", "roles", "fields", "actions", "states", "journeys", "derivedScreenIds", "implementationStatus", "gaps")
            for field in required:
                if field not in screen:
                    problem("MISSING_SCREEN_FIELD", {"id": sid, "field": field})
            for raw in screen.get("sourceRefs", []):
                cite(raw, name, sid, sid, "screen")
            for field in screen.get("fields", []):
                if not field.get("name") or "projectionStatus" not in field:
                    problem("INVALID_FIELD_RECORD", {"id": sid, "field": field})
                cite(field.get("sourceRef"), name, sid + ":field:" + str(field.get("name")), sid, "field")
            for action in screen.get("actions", []):
                for key in ("name", "sourceRef", "route", "permission", "contractStatus"):
                    if key not in action:
                        problem("INVALID_ACTION_RECORD", {"id": sid, "missing": key})
                cite(action.get("sourceRef"), name, sid + ":action:" + str(action.get("name")), sid, "action")
            for derived in screen.get("derivedScreenIds", []):
                if derived not in accepted_screens:
                    problem("UNKNOWN_DERIVED_SCREEN_ID", {"id": sid, "derived": derived})
                else:
                    matched_derived.add(derived)
        for obligation in inventory["obligations"]:
            oid = obligation.get("id")
            if oid in seen_obligation_ids:
                problem("DUPLICATE_OBLIGATION_ID", oid)
            seen_obligation_ids.add(oid)
            cite(obligation.get("sourceRef"), name, str(oid), None, "obligation", str(obligation.get("disposition", "")))
            if not obligation.get("owner") or not obligation.get("disposition"):
                problem("OBLIGATION_OWNER_OR_DISPOSITION_MISSING", oid)
        for gap in inventory["gaps"]:
            gid = gap.get("id")
            if gid in all_gap_ids:
                problem("DUPLICATE_GAP_ID", gid)
            all_gap_ids.add(gid)
            all_gaps.append(gap)
            for key in ("owner", "affectedScreens", "missing", "closureEvidence", "disabledBehavior"):
                if key not in gap or not gap[key]:
                    problem("GAP_DETAIL_MISSING", {"gap": gid, "field": key})
        loaded.append({"path": name, "screens": len(inventory["screens"]), "fields": sum(len(s.get("fields", [])) for s in inventory["screens"]),
                       "actions": sum(len(s.get("actions", [])) for s in inventory["screens"]), "obligations": len(inventory["obligations"]), "gaps": len(inventory["gaps"])})
    for screen in all_screens:
        for gap in screen.get("gaps", []):
            if gap not in all_gap_ids:
                problem("UNKNOWN_SCREEN_GAP_LINK", {"id": screen.get("id"), "gap": gap})
    for gap in all_gaps:
        for screen_id in gap.get("affectedScreens", []):
            if screen_id not in seen_screen_ids:
                problem("UNKNOWN_GAP_SCREEN_LINK", {"gap": gap.get("id"), "screen": screen_id})

    indexed_refs = collections.defaultdict(list)
    for record in refs:
        indexed_refs[record["path"]].append(record)
    frontend_coverage = []
    frontend_rows = []
    for doc_id in ("frontend/02", "frontend/03", "frontend/04", "frontend/05"):
        path = (BASELINE / docs[doc_id]["source_path"]).resolve()
        remember(path, "frontend_catalog")
        lines = read_lines(path)
        marks = markup_lines(lines)
        functional = []
        missing = []
        only_broad = []
        for n, text in enumerate(lines, 1):
            if not text.strip():
                continue
            matched = [r for r in indexed_refs[path] if r["start"] <= n <= r["end"]]
            narrow = [r for r in matched if r["end"] - r["start"] <= 2]
            if n in marks:
                state = "NONFUNCTIONAL_MARKUP_REFERENCE_ONLY"
            elif not matched:
                state = "UNALLOCATED_CONTENT_GAP"
                functional.append(n)
                missing.append(n)
            else:
                state = "CITATION_ALLOCATION_ONLY_PENDING_SEMANTIC_REVIEW" if narrow else "BROAD_RANGE_OVERLAP_ONLY_PENDING_SEMANTIC_REVIEW"
                functional.append(n)
                if not narrow:
                    only_broad.append(n)
            frontend_rows.append({"docId": doc_id, "path": relative(path), "line": n, "sourceText": text,
                                  "structuralDisposition": state, "markupKind": marks.get(n),
                                  "inventoryIds": sorted({r["screenId"] for r in matched if r["screenId"]}),
                                  "obligationIds": sorted({r["recordId"] for r in matched if r["kind"] == "obligation"}),
                                  "semanticStatus": "NOT_ASSESSED; no code/test coverage inferred"})
        frontend_coverage.append({"docId": doc_id, "contentRows": len(functional), "allocatedContentRows": len(functional) - len(missing),
                                  "unallocatedLines": missing, "broadRangeOnlyLines": only_broad,
                                  "nonfunctionalMarkupRows": sum(1 for n, line in enumerate(lines, 1) if line.strip() and n in marks),
                                  "semanticStatus": "PENDING_INDEPENDENT_REVIEW"})
        if missing:
            problem("FRONTEND_CONTENT_ROWS_UNALLOCATED", {"docId": doc_id, "lines": missing}, "ALLOCATION_GAP")

    rows = []
    unit_integrity_errors = []
    for unit in assigned:
        path = doc_paths[unit["doc_id"]]
        a, b = int(unit["start_line"]), int(unit["end_line"])
        source_lines = read_lines(path)
        if not 1 <= a <= b <= len(source_lines):
            unit_integrity_errors.append({"unit": unit["unit_id"], "reason": "range"})
            continue
        normalized = "\n".join(source_lines[a-1:b]).strip()
        text_ok = normalized == unit["text"]
        text_hash_ok = hashlib.sha256(unit["text"].encode("utf-8")).hexdigest() == unit["text_sha256"]
        if not text_ok or not text_hash_ok:
            unit_integrity_errors.append({"unit": unit["unit_id"], "textMatches": text_ok, "hashMatches": text_hash_ok})
        marks = markup_lines(source_lines)
        meaningful_lines = {n for n in range(a, b+1) if source_lines[n-1].strip() and n not in marks}
        overlapping = [r for r in indexed_refs[path] if r["start"] <= b and r["end"] >= a]
        full = [r for r in overlapping if r["start"] <= a and r["end"] >= b]
        narrow_members = [r for r in overlapping if r["kind"] in ("field", "action") and r["end"] - r["start"] <= 2]
        covered_lines = {n for r in overlapping for n in range(max(a,r["start"]), min(b,r["end"])+1)}
        missing_lines = sorted(meaningful_lines - covered_lines)
        if not meaningful_lines:
            status = "REFERENCE_ONLY_STRUCTURAL_MARKUP"
            gap_id = ""
            reason = "Syntactic metadata/heading/separator/fence only; not a product implementation obligation."
        elif not overlapping:
            status = "UNALLOCATED_SEMANTIC_GAP"
            gap_id = "U0ALLOC-" + unit["unit_id"]
            reason = "No inventory source-range link. Proposed owner must classify requirement and attach actual field/action/implementation/evidence or justified reference-only disposition."
        elif missing_lines:
            status = "PARTIAL_CITATION_ALLOCATION_SEMANTIC_GAP"
            gap_id = "U0ALLOC-" + unit["unit_id"]
            reason = "Some meaningful source lines lack citation allocation; overlap does not prove semantic coverage."
        else:
            status = "CITATION_LINKED_SEMANTIC_REVIEW_REQUIRED"
            gap_id = "U0SEM-" + unit["unit_id"]
            reason = "Source range is cited; fields/actions/states/role and implementation evidence require independent semantic review."
        section = sections[unit["section_id"]]
        fallback = "document-source" in section.get("mapping_basis", "").lower() or unit["requirement_classification"] == "UNCLASSIFIED_SOURCE_UNIT"
        rows.append({
            "unit_id": unit["unit_id"], "section_id": unit["section_id"], "doc_id": unit["doc_id"],
            "section_title": section.get("title", ""), "source_text_excerpt": unit["text"][:220],
            "source_path": relative(path), "start_line": a, "end_line": b, "text_sha256": unit["text_sha256"],
            "source_content_hash_status": "MATCH" if text_ok and text_hash_ok else "MISMATCH",
            "original_primary_stage": unit["primary_stage"], "original_candidate_work_packages": unit["candidate_work_packages"],
            "original_requirement_classification": unit["requirement_classification"], "original_review_status": unit["review_status"],
            "original_implemented_by": unit["implemented_by"], "original_verified_by": unit["verified_by"],
            "original_disposition_reason": unit["disposition_reason"],
            "section_mapping_basis": section.get("mapping_basis", ""),
            "fallback_allocation_preserved": str(fallback).lower(),
            "proposed_owning_substage": PROPOSALS.get(unit["doc_id"], "U0.01 allocation review; actual owner unresolved"),
            "proposal_status": "PROPOSED_NOT_ACCEPTED; preserve original allocation",
            "citation_overlap_inventory_ids": ";".join(sorted({r["screenId"] for r in overlapping if r["screenId"]})),
            "full_unit_range_inventory_ids": ";".join(sorted({r["screenId"] for r in full if r["screenId"]})),
            "narrow_field_action_inventory_ids": ";".join(sorted({r["screenId"] for r in narrow_members if r["screenId"]})),
            "linked_obligation_ids": ";".join(sorted({r["recordId"] for r in overlapping if r["kind"] == "obligation"})),
            "unallocated_content_lines": ";".join(map(str,missing_lines)),
            "structural_disposition": status, "semantic_gap_id": gap_id,
            "semantic_status": "NOT_ASSESSED" if meaningful_lines else "REFERENCE_ONLY_MARKUP_CLASSIFICATION",
            "implementation_status": "NOT_EVIDENCED_BY_THIS_VERIFIER",
            "verification_status": "STRUCTURAL_SOURCE_CHECK_ONLY; PRODUCT_TESTS_NOT_RUN",
            "disposition_reason": reason,
            "next_evidence": "S2A owning substage field/action/evidence mapping and S2B semantic review; no automatic acceptance",
        })
    for error in unit_integrity_errors:
        problem("SOURCE_UNIT_INTEGRITY_MISMATCH", error)
    if len(rows) != len(assigned):
        problem("SOURCE_COVERAGE_ROW_COUNT_MISMATCH", {"expected": len(assigned), "actual": len(rows)})
    source_path_to_doc = {(BASELINE / entry["source_path"]).resolve(): doc_id for doc_id, entry in docs.items()}
    supplemental = []
    for path, records in indexed_refs.items():
        doc_id = source_path_to_doc.get(path)
        if doc_id and doc_id not in assigned_docs:
            supplemental.append({"docId": doc_id, "path": relative(path), "inventoryIds": sorted({r["screenId"] for r in records if r["screenId"]}),
                                 "proposal": "U0.01 source-consumer allocation review; detailed owner work remains at original stage",
                                 "originalPrimaryStage": docs[doc_id]["primary_stage"],
                                 "originalCandidateWorkPackages": docs[doc_id]["candidate_work_packages"],
                                 "status": "SUPPLEMENTAL_OWNER_CITATION; NOT_AN_AUTOMATIC_U0_ALLOCATION_OR_SEMANTIC_PASS"})
    for item in list(manifest.values()):
        path = ROOT / item["path"]
        if not path.is_file() or digest(path) != item["sha256"]:
            problem("INPUT_CHANGED_BEFORE_REPORT_WRITE", {"path": item["path"], "expectedSha256": item["sha256"]})
    errors = [x for x in issues if x["severity"] == "ERROR"]
    allocation_gaps = [x for x in issues if x["severity"] == "ALLOCATION_GAP"]
    present_groups = {sid.split("-")[1] for sid in seen_screen_ids if isinstance(sid, str) and re.fullmatch(r"UIINV-(AG|BO|SA|CO)-\d{3}", sid)}
    missing_groups = sorted({"AG", "BO", "SA", "CO"} - present_groups)
    structural = "FAIL" if errors else "INPUT_INCOMPLETE" if missing_inputs or missing_groups else "PASS"
    content_allocation = "INCOMPLETE" if any(x["unallocatedLines"] for x in frontend_coverage) else "ALL_CONTENT_ROWS_HAVE_CITATIONS; SEMANTIC_REVIEW_PENDING"
    command = "python " + relative(pathlib.Path(__file__).resolve()) + "".join(" --inventory " + p for p in (args.inventory or [])) + (" --allow-incomplete" if args.allow_incomplete else "")
    checks.extend([
        {"check":"input JSON/schema, identifiers, gap links, known SC references, declared source hashes and source citation bounds","result":structural},
        {"check":"U0 reading-list versus candidate-work-package unit set","result":"MATCH" if by_reading == by_work else "DIFFERENT_ALLOCATION_REVIEW_REQUIRED"},
        {"check":"U0 source document and all assigned unit text/hash identity","result":"PASS" if not unit_integrity_errors and not any(x["code"]=="SOURCE_DOCUMENT_REGISTER_HASH_MISMATCH" for x in issues) else "FAIL"},
        {"check":"frontend/02-05 content-row citation allocation","result":content_allocation},
        {"check":"semantic field/action/role/state completeness","result":"NOT_ASSESSED"},
        {"check":"browser/keyboard/screen-reader/backend/provider integration","result":"NOT_RUN"},
    ])
    result = {
        "schemaVersion": 1, "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
        "scope": "U0 inventory structural identity, source-range allocation and explicit semantic gaps",
        "command": command, "pythonVersion": sys.version.split()[0], "workingDirectory": str(ROOT),
        "structuralStatus": structural, "frontendContentAllocation": content_allocation,
        "semanticReviewStatus": "PENDING_INDEPENDENT_S2B_REVIEW", "stageAcceptance": "NOT_GRANTED",
        "missingInputs": missing_inputs, "missingSurfaceGroups": missing_groups, "inventories": loaded,
        "runHistory": run_history,
        "counts": {"screens":len(all_screens), "fields":sum(len(s.get("fields",[])) for s in all_screens),
                   "actions":sum(len(s.get("actions",[])) for s in all_screens), "gaps":len(all_gaps),
                   "obligations":len(seen_obligation_ids), "acceptedDerivedCatalog":len(accepted_screens),
                   "distinctMatchedDerivedIds":len(matched_derived), "assignedSourceSections":len(reading_sections),
                   "assignedSourceUnits":len(assigned), "coverageCsvRows":len(rows), "assignedSourceDocuments":len(assigned_docs),
                   "fallbackAllocationRows":sum(r["fallback_allocation_preserved"]=="true" for r in rows)},
        "unitDispositionCounts": dict(collections.Counter(r["structural_disposition"] for r in rows)),
        "frontendCatalogs":frontend_coverage, "frontendContentRows":frontend_rows,
        "sourceUnitsSelection":{"rule":"union of U0 stage reading-list sections, primary_stage U0 and candidate_work_packages U0.*", "readingListUnits":len(by_reading), "candidateUnits":len(by_work)},
        "supplementalOwnerAllocations": sorted(supplemental,key=lambda x:x["docId"]),
        "checks":checks, "issues":issues, "inputManifest":sorted(manifest.values(),key=lambda x:x["path"]),
        "limits":["Citation overlap is not semantic coverage, implementation or acceptance.","All unclassified/fallback allocations are preserved; proposed owners are not accepted changes.",
                  "The two source inventories are never rewritten by this script.","No provider/authentication/upload/financial/browser behavior is exercised."],
    }
    csv_path = OUTPUT / "source-coverage.csv"
    with csv_path.open("w",encoding="utf-8",newline="") as handle:
        writer=csv.DictWriter(handle,fieldnames=list(rows[0]) if rows else ["unit_id"])
        writer.writeheader()
        writer.writerows(rows)
    result["sourceCoverageCsv"]={"path":relative(csv_path),"sha256":digest(csv_path)}
    json_path=OUTPUT/"inventory-validation.json"
    json_path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    md=[
        "# U0 source coverage and inventory verification",
        "",
        "This is a structural source/identity report. It is not a semantic approval, application test result or stage acceptance.",
        "",
        "Generated UTC: "+result["generatedAt"]+". Python "+result["pythonVersion"]+".",
        "",
        "Executed command: "+chr(96)+command+chr(96)+". Working directory: "+chr(96)+str(ROOT)+chr(96)+".",
        "",
        "Structural result: **"+structural+"**. Frontend content allocation: **"+content_allocation+"**. Independent semantic review: **PENDING**. Product/browser/integration tests: **NOT_RUN**.",
        "",
        "## Exact inputs and outputs",
        "",
        "The input manifest in inventory-validation.json hashes this verifier, each loaded inventory, accepted register/reading-list inputs and all source files inspected. source-coverage.csv has one row per assigned U0 source unit. Its SHA256 is "+chr(96)+digest(csv_path)+chr(96)+".",
        "",
        "| Inventory | Screens | Fields | Actions | Obligations | Gaps |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for item in loaded:
        md.append("| "+item["path"]+" | "+" | ".join(str(item[k]) for k in ("screens","fields","actions","obligations","gaps"))+" |")
    if missing_inputs:
        md += ["", "Missing partner inputs: "+", ".join(missing_inputs)+". This run does not assert combined coverage; rerun after the exact partner snapshot is saved."]
    if missing_groups:
        md += ["", "Missing surface ID groups: "+", ".join(missing_groups)+". Four-surface structural coverage is incomplete."]
    if run_history:
        md += ["", "Prior runs are preserved in the JSON with their exact command, inventory hashes, missing inputs, issues and prior-report digest:",
               "", "| UTC | Command | Structural / frontend allocation |", "|---|---|---|"]
        for old in run_history:
            md.append("| "+str(old["generatedAt"])+" | "+str(old["command"])+" | "+str(old["structuralStatus"])+" / "+str(old["frontendContentAllocation"])+" |")
    md += [
        "", "## Assigned source-unit disposition", "",
        str(len(assigned))+" units are selected from "+str(len(reading_sections))+" reading-list sections across "+str(len(assigned_docs))+" documents. The reading-list selection and U0 candidate/primary-stage selection "+("match." if by_reading==by_work else "differ; see explicit allocation issues."),
        "",
        "All original primary stages, work-package candidates, unclassified status, section mapping basis and evidence columns are preserved. Proposed U0 owners only route future review; they do not amend accepted planning records.",
        "",
        "| Structural disposition | Units |",
        "|---|---:|",
    ]
    for name,count in result["unitDispositionCounts"].items():
        md.append("| "+name+" | "+str(count)+" |")
    md += [
        "", "A full source-range link only identifies an inventory citation. The CSV separately shows overlap, full-unit range links and narrow field/action references, plus missing content lines. None becomes a semantic PASS. Nonfunctional markup is narrowly classified as front matter, headings, separators, code fences and table column headers; prose, catalog rows and flow content still require allocation and review.",
        "",
        "## Frontend row and release-addendum check", "",
        "| Source | Content rows | With a citation | Unallocated lines | Broad-range-only lines |",
        "|---|---:|---:|---|---|",
    ]
    for item in frontend_coverage:
        md.append("| "+item["docId"]+" | "+str(item["contentRows"])+" | "+str(item["allocatedContentRows"])+" | "+(", ".join(map(str,item["unallocatedLines"])) or "none")+" | "+(", ".join(map(str,item["broadRangeOnlyLines"])) or "none")+" |")
    md += [
        "", "inventory-validation.json preserves every nonblank frontend row, including exact source text and classification. Release addenda are part of this same denominator; no heading-based whitelist drops them. Broad range overlap is identified explicitly and still needs S2B semantic review.",
        "",
        "## Remaining ownership and evidence", "",
        "SOURCE-UNITS document-source allocations are fallback review queues. Fields/actions/states, exact permissions/DTOs and actual implementation/test evidence must be linked by the proposed owning substage before acceptance. Missing allocations have U0ALLOC-<unit_id>; citation-linked but unreviewed obligations have U0SEM-<unit_id>.",
        "",
        "Supplemental owner documents cited by the inventories but absent from U0's assigned source-document set are listed in the JSON with their original owner and a proposed consumer-allocation review. These remain explicit gaps; no source-document fallback is silently promoted to verified coverage.",
        "",
        "| Supplemental source owner | Proposed next disposition |",
        "|---|---|",
    ]
    for item in result["supplementalOwnerAllocations"]:
        md.append("| "+item["docId"]+" | "+item["proposal"]+"; original "+item["originalPrimaryStage"]+" |")
    md += ["", "## Check results and issues", "", "| Check | Result |", "|---|---|"]
    for c in checks:
        md.append("| "+c["check"]+" | "+c["result"]+" |")
    if issues:
        md += ["", "Open issues:"]
        for issue in issues:
            md.append("- "+issue["severity"]+" "+issue["code"]+": "+json.dumps(issue["detail"],ensure_ascii=False))
    else:
        md += ["", "No structural issues found. This does not resolve the explicit semantic/implementation gaps."]
    md += [
        "", "Next action: freeze both input inventory hashes and these outputs in S2A's stable request; S2B reviews exact field/action/role/state semantics and fallback allocations. Rerun this verifier after any accepted inventory repair. Keep U0.01-AC01 semantic acceptance and AC02–05 functional/browser evidence open until actually reviewed/executed.",
        "",
    ]
    (OUTPUT/"SOURCE-COVERAGE.md").write_text("\n".join(md),encoding="utf-8")
    print(json.dumps({"structuralStatus":structural,"frontendContentAllocation":content_allocation,
                      "counts":result["counts"],"unitDispositions":result["unitDispositionCounts"],
                      "missingInputs":missing_inputs,"missingSurfaceGroups":missing_groups,"errors":len(errors),"allocationIssues":len(allocation_gaps),
                      "outputs":[relative(csv_path),relative(json_path),relative(OUTPUT/"SOURCE-COVERAGE.md")]},indent=2))
    return 1 if errors else 2 if (missing_inputs or missing_groups) and not args.allow_incomplete else 3 if content_allocation == "INCOMPLETE" and not args.allow_incomplete else 0

if __name__ == "__main__":
    raise SystemExit(main())
