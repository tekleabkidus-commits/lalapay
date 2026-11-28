#!/usr/bin/env python3
"""Verify LalaPay documentation artifacts. This does not test the application."""
from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.metadata
import json
import re
import sys
from datetime import date, datetime, timezone
from decimal import Decimal, localcontext
from pathlib import Path, PurePosixPath

sys.dont_write_bytecode = True
try:
    import yaml
    import jsonschema
    import rfc8785
except ImportError as exc:
    raise SystemExit(
        "Missing documentation dependency: " + str(exc)
        + "\nInstall scripts/requirements-docs.txt in your chosen Python environment."
    ) from exc

MANIFEST = "docs-manifest.json"
PACKAGE = "PACKAGE-CONTENTS-SHA256.csv"
INDEX = "docs-engineering/00-README-DOCUMENTATION-INDEX.md"
API = "docs-external/integration/01-lalapay-openapi.yaml"
API_OWNER = "docs-engineering/api/02-PROVIDER-PUBLIC-API.md"
DDL = "docs-engineering/database/02-FULL-DATABASE-SCHEMA.md"
FIXTURES = "docs-external/integration/fixtures"
APPROVAL_STATES = ("PENDING", "APPROVED", "REJECTED", "EXPIRED", "EXECUTED")
DIGEST_FIELDS = (
    "schema_version", "day", "timezone", "window", "currency", "revision",
    "supersedes_revision", "row_count", "totals", "rows",
)
ROW_FIELDS = {
    "public_ref", "direction", "status", "requested_amount", "confirmed_amount",
    "method", "created_at", "updated_at", "finalized_at", "resource_version",
    "provider_intent_reference", "return_context", "provider_finality", "cancel_origin",
}
METADATA_FIELDS = ("doc_id", "doc_version", "status", "changed_on", "change_ref")
STATUSES = {"NORMATIVE", "EXPLANATORY", "OPERATIONAL", "EXTERNAL", "AUDIT", "SPEC", "ERRATA"}


def fail(message: str) -> None:
    raise ValueError(message)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def no_duplicate_json_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            fail(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(path: Path):
    return json.loads(read_text(path), object_pairs_hook=no_duplicate_json_keys)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def safe_path(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or "\\" in relative:
        fail(f"Path must use canonical forward slashes: {relative!r}")
    posix = PurePosixPath(relative)
    if posix.is_absolute() or ".." in posix.parts or str(posix) != relative:
        fail(f"Unsafe/noncanonical inventory path: {relative!r}")
    path = root.joinpath(*posix.parts)
    if not path.resolve().is_relative_to(root.resolve()):
        fail(f"Inventory path escapes documentation root: {relative}")
    return path


def canonical_inventory(root: Path) -> set[str]:
    """Live documentation only; the root manifest and packaging/tools are not documents."""
    files = {"CHANGELOG.md"} if (root / "CHANGELOG.md").is_file() else set()
    for directory in ("docs-engineering", "docs-external"):
        for path in (root / directory).rglob("*"):
            if path.is_file():
                relative = path.relative_to(root).as_posix()
                if not relative.startswith("docs-engineering/archive/"):
                    safe_path(root, relative)
                    files.add(relative)
    return files


def split_metadata(text: str) -> tuple[dict, str]:
    """Separate a leading Markdown block or OpenAPI comment block from the body."""
    lines = text.splitlines(keepends=True)
    if not lines:
        fail("Empty document")
    comment = lines[0].strip() == "# ---"
    if lines[0].strip() not in ("---", "# ---"):
        fail("Missing leading metadata block")
    metadata_lines = []
    for i, line in enumerate(lines[1:], 1):
        value = re.sub(r"^# ?", "", line) if comment else line
        if value.strip() == "---":
            metadata = yaml.load("".join(metadata_lines), Loader=yaml.BaseLoader)
            if not isinstance(metadata, dict):
                fail("Metadata is not a mapping")
            return metadata, "".join(lines[i + 1:])
        if comment and not line.startswith("#"):
            fail("Unclosed OpenAPI metadata comment block")
        metadata_lines.append(value)
    fail("Unclosed metadata block")


def version(value: str) -> tuple[int, int, int]:
    if not isinstance(value, str) or not re.fullmatch(r"\d+\.\d+\.\d+", value):
        fail(f"Invalid document semantic version: {value!r}")
    return tuple(map(int, value.split(".")))


def validate_metadata(meta: dict, label: str, changelog: str) -> None:
    for field in METADATA_FIELDS:
        if not isinstance(meta.get(field), str) or not meta[field].strip():
            fail(f"{label}: missing/string-invalid {field}")
    version(meta["doc_version"])
    if meta["status"] not in STATUSES:
        fail(f"{label}: unknown classification {meta['status']!r}")
    date.fromisoformat(meta["changed_on"])
    match = re.match(r"CHG-\d+\b", meta["change_ref"])
    if not match or match.group() not in changelog:
        fail(f"{label}: change_ref is absent from CHANGELOG")
    if "supersedes" in meta and version(meta["supersedes"]) >= version(meta["doc_version"]):
        fail(f"{label}: supersedes must precede doc_version")


def manifest_checks(root: Path, skip_hashes: bool = False) -> dict:
    manifest = read_json(root / MANIFEST)
    documents = manifest.get("documents")
    if not isinstance(documents, list):
        fail("Root manifest lacks canonical documents[] inventory")
    if type(manifest.get("count")) is not int or manifest["count"] != len(documents):
        fail("Root manifest count differs from documents[] length")
    version(manifest.get("library_release"))
    paths = [entry.get("path") for entry in documents]
    ids = [entry.get("doc_id") for entry in documents]
    if len(set(paths)) != len(paths) or len(set(ids)) != len(ids):
        fail("Duplicate path or doc_id in root manifest")
    expected = canonical_inventory(root)
    if set(paths) != expected:
        fail(f"Root manifest inventory mismatch; missing={sorted(expected - set(paths))}; "
             f"non-live={sorted(set(paths) - expected)}")
    changelog = read_text(root / "CHANGELOG.md")
    for entry in documents:
        path = safe_path(root, entry["path"])
        validate_metadata(entry, entry["path"], changelog)
        if not re.fullmatch(r"[0-9a-f]{64}", entry.get("sha256", "")):
            fail(f"{entry['path']}: malformed manifest SHA-256")
        if not skip_hashes and sha256(path) != entry["sha256"]:
            fail(f"{entry['path']}: manifest SHA-256 mismatch")
        if path.suffix.lower() == ".json":
            if not entry["path"].startswith(FIXTURES + "/"):
                fail(f"Unrecognized live JSON metadata convention: {entry['path']}")
            if entry.get("metadata_location") != "manifest (exact JSON contract fixture)":
                fail(f"{entry['path']}: missing exact-fixture manifest metadata marker")
            if entry.get("normative_owner") != "api/02":
                fail(f"{entry['path']}: unexpected fixture owner")
            continue
        metadata, body = split_metadata(read_text(path))
        for field in (*METADATA_FIELDS, "supersedes"):
            if metadata.get(field) != entry.get(field):
                fail(f"{entry['path']}: {field} differs between file and root manifest")
        classification = re.search(r"\*\*Classification:\*\*\s*(\w+)", body)
        if classification and classification.group(1) in STATUSES:
            if metadata["status"] != classification.group(1):
                fail(f"{entry['path']}: header classification differs from metadata")
    index = read_text(root / INDEX)
    count = re.search(r"Library inventory:\s*(\d+)\s+live files", index)
    release = re.search(r"Library release:\s*(\d+\.\d+\.\d+)", index)
    if not count or int(count.group(1)) != len(documents):
        fail("README live-file inventory count differs from root manifest")
    if not release or release.group(1) != manifest["library_release"]:
        fail("README library release differs from root manifest")
    return {"live_documents": len(documents), "unique_doc_ids": len(ids),
            "library_release": manifest["library_release"],
            "hashes": "SKIPPED" if skip_hashes else "verified"}


def package_checks(root: Path, skip_hashes: bool = False) -> dict:
    with (root / PACKAGE).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["path", "bytes", "sha256"]:
            fail("Package CSV must have exactly path,bytes,sha256 columns")
        entries = list(reader)
    paths = [entry["path"] for entry in entries]
    if len(set(paths)) != len(paths):
        fail("Duplicate path in package inventory")
    actual = {p.relative_to(root).as_posix() for p in root.rglob("*")
              if p.is_file() and p.relative_to(root).as_posix() != PACKAGE}
    if set(paths) != actual:
        fail(f"Package inventory mismatch; missing={sorted(actual - set(paths))}; "
             f"extra={sorted(set(paths) - actual)}")
    for entry in entries:
        path = safe_path(root, entry["path"])
        if not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"]):
            fail(f"{entry['path']}: malformed package SHA-256")
        if not skip_hashes:
            if int(entry["bytes"]) != path.stat().st_size or entry["sha256"] != sha256(path):
                fail(f"{entry['path']}: package byte count/SHA-256 mismatch")
    return {"package_files_excluding_inventory_self": len(entries),
            "bytes_and_hashes": "SKIPPED" if skip_hashes else "verified"}


def body_bytes(path: Path) -> bytes:
    if path.suffix.lower() in (".md", ".yaml", ".yml"):
        return split_metadata(read_text(path))[1].replace("\r\n", "\n").encode("utf-8")
    return path.read_bytes()


def metadata_rationale(changelog: str, doc_id: str, change_ref: str) -> bool:
    """Require a reviewable per-document explanation within its actual change entry."""
    ref = re.match(r"CHG-\d+", change_ref).group()
    sections = re.split(r"(?m)(?=^#{1,3} .*CHG-\d+)", changelog)
    for section in sections:
        first_line = section.splitlines()[0] if section.splitlines() else ""
        if not re.search(rf"\b{re.escape(ref)}\b", first_line):
            continue
        for paragraph in re.split(r"\n\s*\n", section):
            if (re.search(rf"(?<![\w/]){re.escape(doc_id)}(?![\w/])", paragraph)
                    and "metadata-only" in paragraph.lower()
                    and re.search(r"rationale:\s*\S.{9,}", paragraph, re.I | re.S)):
                return True
    return False


def baseline_checks(root: Path, baseline: Path) -> dict:
    old_manifest = read_json(baseline / MANIFEST)
    new_manifest = read_json(root / MANIFEST)
    old = {row["path"]: row for row in old_manifest["documents"]}
    new = {row["path"]: row for row in new_manifest["documents"]}
    if old_manifest.get("count") != len(old):
        fail("Baseline root manifest count/unique inventory is inconsistent")
    if set(old) != canonical_inventory(baseline):
        fail("Baseline root manifest does not describe the supplied baseline directory")
    changelog = read_text(root / "CHANGELOG.md")
    content_changes, metadata_only, unchanged = [], [], []
    for relative, previous in old.items():
        old_path = safe_path(baseline, relative)
        if sha256(old_path) != previous.get("sha256"):
            fail(f"Baseline bytes do not match its supplied manifest: {relative}")
        if relative not in new:
            fail(f"Baseline live document removed; retention/rename review required: {relative}")
        current = new[relative]
        new_path = safe_path(root, relative)
        if sha256(old_path) == sha256(new_path):
            unchanged.append(relative)
            continue
        if version(current["doc_version"]) <= version(previous["doc_version"]):
            fail(f"Changed bytes without a higher doc_version: {relative}")
        if current.get("supersedes") != previous["doc_version"]:
            fail(f"Changed document does not supersede actual baseline version: {relative}")
        if body_bytes(old_path) == body_bytes(new_path):
            if not metadata_rationale(changelog, current["doc_id"], current["change_ref"]):
                fail(f"Unexplained metadata-only version bump: {relative}")
            metadata_only.append(relative)
        else:
            content_changes.append(relative)
    return {"baseline_release": old_manifest.get("library_release"),
            "baseline_directory": str(baseline.resolve()),
            "comparison_scope": "Only the explicitly supplied baseline bytes; no earlier release inferred",
            "body_changes": content_changes, "explained_metadata_only_changes": metadata_only,
            "unchanged_count": len(unchanged), "new_live_files": sorted(set(new) - set(old))}


def local_pointer(document, reference: str):
    if not reference.startswith("#/"):
        fail(f"External/nonlocal OpenAPI $ref is not verified: {reference}")
    result = document
    for token in reference[2:].split("/"):
        key = token.replace("~1", "/").replace("~0", "~")
        try:
            result = result[int(key)] if isinstance(result, list) else result[key]
        except (KeyError, IndexError, TypeError, ValueError):
            fail(f"Unresolved OpenAPI reference: {reference}")
    return result


def walk(value):
    yield value
    if isinstance(value, dict):
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def load_openapi(root: Path) -> dict:
    document = yaml.safe_load(read_text(root / API))
    if not isinstance(document, dict) or not str(document.get("openapi", "")).startswith("3."):
        fail("OpenAPI is not a parsed 3.x document")
    for item in walk(document):
        if isinstance(item, dict) and "$ref" in item:
            local_pointer(document, item["$ref"])
    for name, schema in document["components"]["schemas"].items():
        try:
            jsonschema.Draft202012Validator.check_schema(schema)
        except jsonschema.SchemaError as exc:
            fail(f"OpenAPI component JSON Schema {name}: {exc.message}")
    return document


def statement_content(document: dict) -> dict:
    return document["paths"]["/v2/statements/{day}"]["get"]["responses"]["200"]["content"]["application/json"]


def statement_validator(document: dict):
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "allOf": [statement_content(document)["schema"]],
        "components": document["components"],
    }
    jsonschema.Draft202012Validator.check_schema(schema)
    return jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())


def schema_errors(fixture: dict, validator) -> list[str]:
    return [f"{list(error.absolute_path)}: {error.message}"
            for error in sorted(validator.iter_errors(fixture), key=lambda x: str(x.absolute_path))]


def parse_timestamp(value: str) -> datetime:
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        fail(f"Timestamp lacks UTC offset: {value}")
    return result


def derive_totals(fixture: dict) -> dict:
    # Keep even future larger fixtures exact; Decimal's default 28-digit context
    # must not silently round a sum before the comparison.
    amounts = [value.get("amount", "") for row in fixture["rows"]
               for key in ("requested_amount", "confirmed_amount")
               if isinstance(value := row.get(key), dict)]
    with localcontext() as context:
        context.prec = max(28, max((len(str(value)) for value in amounts), default=1)
                           + len(str(len(fixture["rows"]))) + 2)
        return _derive_totals(fixture)


def _derive_totals(fixture: dict) -> dict:
    """Rebuild the api/02 finality-based aggregates from rows, using Decimal only."""
    rows = fixture["rows"]
    currency = fixture["currency"]
    start = parse_timestamp(fixture["window"]["from"])
    end = parse_timestamp(fixture["window"]["to"])
    if start >= end:
        fail("Statement finality window is empty/reversed")
    seen = set()
    scales = set()

    def money(value):
        if not isinstance(value, dict) or value.get("currency") != currency:
            fail("Row currency differs from statement currency")
        amount = value.get("amount")
        if not isinstance(amount, str) or not re.fullmatch(r"(?:0|[1-9]\d*)(?:\.\d+)?", amount):
            fail("Row money must be a nonnegative exact-scale decimal string")
        scales.add(len(amount.partition(".")[2]))
        result = Decimal(amount)
        if result <= 0:
            fail("Transaction row amount must be positive")
        return result

    deposits = {"count": 0, "requested_amount": Decimal(0), "confirmed_count": 0,
                "confirmed_amount": Decimal(0), "not_confirmed_count": 0}
    withdrawals = {"count": 0, "requested_amount": Decimal(0), "confirmed_count": 0,
                   "confirmed_amount": Decimal(0), "confirmed_provider_finalized_count": 0,
                   "confirmed_provider_finalized_amount": Decimal(0),
                   "confirmed_provider_unfinalized_count": 0,
                   "confirmed_provider_unfinalized_amount": Decimal(0), "cancelled_count": 0,
                   "cancelled_amount": Decimal(0), "failed_count": 0, "failed_amount": Decimal(0)}
    for row in rows:
        if set(row) - ROW_FIELDS:
            fail(f"Forbidden canonical row field(s): {sorted(set(row) - ROW_FIELDS)}")
        if row["public_ref"] in seen:
            fail("Duplicate public_ref in complete fixture artifact")
        seen.add(row["public_ref"])
        if not start <= parse_timestamp(row["finalized_at"]) < end:
            fail(f"Row finality is outside statement window: {row['public_ref']}")
        amount = money(row["requested_amount"])
        status = row["status"]
        if row["direction"] == "DEPOSIT":
            deposits["count"] += 1
            deposits["requested_amount"] += amount
            if "provider_finality" in row or "cancel_origin" in row:
                fail("Withdrawal-only field present in deposit row")
            if status == "CONFIRMED":
                deposits["confirmed_count"] += 1
                deposits["confirmed_amount"] += money(row["confirmed_amount"])
            elif status in ("PAYMENT_NOT_FOUND", "EXPIRED", "FAILED"):
                deposits["not_confirmed_count"] += 1
                if "confirmed_amount" in row:
                    fail("Unconfirmed deposit carries confirmed_amount")
            else:
                fail(f"Nonterminal/unknown deposit status: {status}")
        elif row["direction"] == "WITHDRAWAL":
            withdrawals["count"] += 1
            withdrawals["requested_amount"] += amount
            if "confirmed_amount" in row:
                fail("Withdrawal carries deposit-only confirmed_amount")
            if row.get("provider_finality") not in ("FINALIZED", "NONE"):
                fail("Withdrawal lacks recognized provider_finality")
            if "cancel_origin" in row and status != "CANCELLED":
                fail("cancel_origin exists on noncancelled withdrawal")
            if status == "CONFIRMED":
                withdrawals["confirmed_count"] += 1
                withdrawals["confirmed_amount"] += amount
                subset = "finalized" if row["provider_finality"] == "FINALIZED" else "unfinalized"
                withdrawals[f"confirmed_provider_{subset}_count"] += 1
                withdrawals[f"confirmed_provider_{subset}_amount"] += amount
            elif status in ("CANCELLED", "FAILED"):
                withdrawals[status.lower() + "_count"] += 1
                withdrawals[status.lower() + "_amount"] += amount
            else:
                fail(f"Nonterminal/unknown withdrawal status: {status}")
        else:
            fail(f"Unknown row direction: {row['direction']}")
    if len(scales) > 1:
        fail("Inconsistent exact currency scale across row amounts")
    # These published fixtures are ETB (scale 2). Other currencies need an explicit
    # verifier currency-scale contract; infer nothing from already-asserted totals.
    if currency != "ETB":
        fail(f"Fixture currency {currency} needs an explicitly configured scale")
    if scales and scales != {2}:
        fail("ETB rows must use scale 2")
    return {direction: {key: format(value, ".2f") if isinstance(value, Decimal) else value
                        for key, value in totals.items()}
            for direction, totals in (("deposits", deposits), ("withdrawals", withdrawals))}


def validate_totals(fixture: dict) -> dict:
    if fixture.get("meta", {}).get("has_more") or fixture.get("meta", {}).get("next_cursor") is not None:
        fail("Fixture must contain all artifact rows; paged fragments cannot prove whole totals")
    if type(fixture.get("row_count")) is not int or fixture["row_count"] != len(fixture["rows"]):
        fail("Whole-artifact row_count differs from complete fixture row length")
    totals = derive_totals(fixture)
    order = [(parse_timestamp(row["finalized_at"]), 0 if row["direction"] == "DEPOSIT" else 1)
             for row in fixture["rows"]]
    if order != sorted(order):
        fail("Canonical rows are not in ascending finality/direction order")
    # Same-time same-direction hidden source-ID order cannot be independently
    # established from this public response; do not substitute public_ref order.
    if fixture.get("state") == "FINAL":
        revision = fixture.get("revision")
        if type(revision) is not int or revision < 1:
            fail("FINAL requires a positive integer revision")
        notice = fixture.get("correction_notice")
        if revision == 1:
            if fixture.get("supersedes_revision") is not None or notice is not None:
                fail("Initial revision must have no predecessor or correction notice")
        else:
            if fixture.get("supersedes_revision") != revision - 1 or not isinstance(notice, dict):
                fail("Replacement revision requires its predecessor and correction notice")
            for key in ("day", "revision", "supersedes_revision", "digest"):
                if notice.get(key) != fixture.get(key):
                    fail(f"Replacement correction notice {key} differs from its statement")
    if fixture.get("totals") != totals:
        fail(f"Independent row-derived totals mismatch: expected {json.dumps(totals, sort_keys=True)}")
    return totals


def canonical_digest(fixture: dict) -> str:
    payload = {field: fixture[field] for field in DIGEST_FIELDS}
    return "sha256:" + hashlib.sha256(rfc8785.dumps(payload)).hexdigest()


def validate_digest(fixture: dict) -> str:
    expected = canonical_digest(fixture)
    if fixture.get("digest") != expected:
        fail(f"RFC8785 digest mismatch: expected {expected}")
    return expected


def approval_enum(ddl: str) -> tuple[str, ...]:
    block = re.search(r"CREATE\s+TABLE\s+dual_approval_requests\s*\((.*?)\n\);", ddl, re.S | re.I)
    if not block:
        fail("RW005: dual_approval_requests CREATE TABLE block not found")
    match = re.search(r"CHECK\s*\(\s*status\s+IN\s*\((.*?)\)\s*\)", block.group(1), re.S | re.I)
    if not match:
        fail("RW005: dual approval status CHECK not found")
    return tuple(re.findall(r"'([^']+)'", match.group(1)))


def approval_context_issues(text: str) -> list[str]:
    """Target explicit linked-approval assignments, not nearby subject state tables."""
    issues = []
    # Each sentence has its own subject; no paragraph/global CANCELLED ban.
    sentences = re.split(r"(?<=[.!?])\s+|\n", text)
    for sentence in sentences:
        anchor = re.search(
            r"dual_approval_requests|(?:linked|unexecuted)\s+(?:dual[- ]?)?approval(?:\s+row)?"
            r"|approval[- ]table|approval\s+(?:row|table|status|states?)",
            sentence, re.I)
        if not anchor:
            continue
        context = sentence[anchor.start():]
        # Explicit negative vocabulary declarations are allowed, but a sentence
        # mixing a denial and a positive assignment is still tested per clause.
        for clause in re.split(r";|\bbut\b", context):
            if re.search(r"\b(?:no|never|not|forbid(?:den)?|invalid|rejects?)\b", clause, re.I):
                continue
            for state in ("CANCELLED", "CANCELED", "PENDING_APPROVAL", "APPROVAL_PENDING", "WITHDRAWN"):
                if not re.search(rf"(?<![A-Z_]){state}(?![A-Z_])", clause):
                    continue
                assignment = re.search(
                    rf"(?:→|->|\bto\b|\b(?:status|state)\s*(?:=|:|is|becomes|IN)?\s*)"
                    rf"[\s`'\"(]*{state}\b", clause, re.I)
                enumeration = re.search(
                    rf"(?:states?|enum|vocabulary|status\s+IN)[^.;]*\b{state}\b", clause, re.I)
                if assignment or enumeration:
                    issues.append(f"RW005: unsupported linked approval state {state}: {clause.strip()}")
    return issues


def validate_approval_enum(ddl: str) -> tuple[str, ...]:
    actual = approval_enum(ddl)
    if len(actual) != len(APPROVAL_STATES) or set(actual) != set(APPROVAL_STATES):
        fail(f"RW005: actual dual_approval_requests status set {actual}; expected {APPROVAL_STATES}")
    return actual


def approval_checks(root: Path) -> dict:
    actual = validate_approval_enum(read_text(root / DDL))
    issues = []
    scanned = 0
    for relative in sorted(canonical_inventory(root)):
        # Frozen spec/historical audit findings describe earlier text, not live consumers.
        if not relative.endswith(".md") or "/spec/" in relative:
            continue
        text = read_text(root / relative)
        meta, _ = split_metadata(text)
        if meta.get("status") == "AUDIT":
            continue
        scanned += 1
        issues.extend(f"{relative}: {issue}" for issue in approval_context_issues(text))
    if issues:
        fail("\n".join(issues))
    return {"ddl_status_values": list(actual), "active_consumer_documents_scanned": scanned,
            "scope": "Explicit approval-row/status contexts; subject CANCELLED and account PENDING_APPROVAL are allowed"}


class Checks:
    def __init__(self):
        self.results = []

    def run(self, name, function):
        try:
            details = function()
            self.results.append({"check": name, "status": "PASS", "details": details})
            return details
        except Exception as exc:
            self.results.append({"check": name, "status": "FAIL", "error": str(exc)})
            return None

    def skip(self, name, reason):
        self.results.append({"check": name, "status": "SKIPPED", "reason": reason})


def verify(root: Path, baseline: Path | None = None, skip_hashes=False, skip_package=False) -> dict:
    checks = Checks()
    checks.run("canonical_manifest_metadata_inventory", lambda: manifest_checks(root, skip_hashes))
    if skip_package:
        checks.skip("package_inventory", "Explicit --skip-package-inventory editing mode")
    else:
        checks.run("package_inventory", lambda: package_checks(root, skip_hashes))
    if baseline:
        checks.run("explicit_baseline_hash_version_body_comparison", lambda: baseline_checks(root, baseline))
    else:
        checks.skip("explicit_baseline_hash_version_body_comparison", "No --baseline supplied; historical bump correctness not asserted")
    document = checks.run("openapi_parse_local_references_component_schemas", lambda: load_openapi(root))
    # Avoid reproducing the full API in a verification report.
    if document:
        checks.results[-1]["details"] = {"openapi": document["openapi"],
                                          "component_schemas": len(document["components"]["schemas"])}
        validator = statement_validator(document)
        owner = read_text(root / API_OWNER)
        checks.run("canonical_digest_allowlist_owner_parity", lambda: digest_owner_check(owner))
        examples = statement_content(document).get("examples", {})
        fixture_paths = sorted((root / FIXTURES).glob("*.json"))
        if not fixture_paths:
            checks.run("fixture_inventory", lambda: fail("No JSON response fixtures found"))
        for path in fixture_paths:
            prefix = "fixture:" + path.name
            fixture = checks.run(prefix + ":json_parse", lambda p=path: read_json(p))
            if fixture is None:
                continue
            checks.run(prefix + ":response_json_schema", lambda f=fixture: assert_schema(f, validator))
            checks.run(prefix + ":independent_rows_totals", lambda f=fixture: validate_totals(f))
            checks.run(prefix + ":rfc8785_digest", lambda f=fixture: {"digest": validate_digest(f)})
            checks.run(prefix + ":embedded_example_parity", lambda f=fixture: example_parity(f, examples))
    checks.run("RW005_approval_enum_and_active_consumers", lambda: approval_checks(root))
    failed = sum(row["status"] == "FAIL" for row in checks.results)
    skipped = sum(row["status"] == "SKIPPED" for row in checks.results)
    return {"scope": "Documentation artifacts and verifier checks only; no application/runtime verification",
            "generated_at": datetime.now(timezone.utc).isoformat(), "root": str(root.resolve()),
            "dependencies": {name: importlib.metadata.version(name) for name in ("PyYAML", "jsonschema", "rfc8785")},
            "result": "FAIL" if failed else "PASS_WITH_SKIPS" if skipped or skip_hashes else "PASS",
            "failed_checks": failed, "skipped_checks": skipped, "skip_hashes": bool(skip_hashes),
            "checks": checks.results,
            "not_performed": ["Application implementation or runtime tests", "Executable database/migration validation",
                              "Concurrency/failover/load tests", "Provider/bank integration certification",
                              "Browser E2E or security certification", "Human architecture/security/business sign-off"]}


def digest_owner_check(owner: str) -> dict:
    objects = re.findall(r"`\{(schema_version,[a-z_,]+)\}`", owner)
    if ",".join(DIGEST_FIELDS) not in objects:
        fail("api/02 exact canonical digest allowlist differs from verifier contract")
    return {"included_fields": list(DIGEST_FIELDS), "algorithm": "RFC8785 then SHA-256"}


def assert_schema(fixture: dict, validator) -> dict:
    errors = schema_errors(fixture, validator)
    if errors:
        fail("\n".join(errors))
    return {"dialect": "JSON Schema 2020-12", "response": "GET /v2/statements/{day} 200 application/json"}


def example_parity(fixture: dict, examples: dict) -> dict:
    matches = [name for name, example in examples.items() if example.get("value") == fixture]
    if len(matches) != 1:
        fail(f"Fixture must exactly match one embedded OpenAPI response example; matches={matches}")
    return {"example": matches[0]}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--baseline", type=Path, help="Explicit prior documentation directory with root manifest and original bytes")
    parser.add_argument("--skip-hashes", action="store_true", help="Editing only: skip current manifest/package byte/hash comparisons")
    parser.add_argument("--skip-package-inventory", action="store_true", help="Editing only: skip a stale package CSV until final packaging")
    parser.add_argument("--json", type=Path, metavar="REPORT", help="Write report outside documentation root to avoid self-inventory changes")
    args = parser.parse_args(argv)
    if not args.root.is_dir():
        parser.error("--root must be an existing documentation directory")
    if args.baseline and not args.baseline.is_dir():
        parser.error("--baseline must be an existing documentation directory")
    if args.json and args.json.resolve().is_relative_to(args.root.resolve()):
        parser.error("--json report must be outside documentation root (package inventories must remain stable)")
    report = verify(args.root, args.baseline, args.skip_hashes, args.skip_package_inventory)
    for row in report["checks"]:
        print(f"{row['status']:7} {row['check']}")
        if row["status"] == "FAIL":
            print("        " + row["error"].replace("\n", "\n        "))
    print(f"{report['result']}: {report['failed_checks']} failed; {report['skipped_checks']} explicitly skipped. Documentation only.")
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 1 if report["failed_checks"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
