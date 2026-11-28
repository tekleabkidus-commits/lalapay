#!/usr/bin/env python3
"""Build the P4 source-bound inventory and journey handoff.

This package is deliberately a projection of frozen/local source records.  Missing
route, DTO, permission, owner, or runtime facts stay explicitly unresolved.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent

INPUTS = [
    Path("delivery/ui/U00/U0.01/inventory-agent-backoffice.json"),
    Path("delivery/ui/U00/U0.01/inventory-admin-checkout.json"),
    Path("delivery/ui/U00/preparation-044/DOWNSTREAM-OWNERS.json"),
    Path("delivery/ui/U00/preparation-037/CURRENT-JOURNEYS.json"),
    Path("delivery/ui/U00/preparation-037/JOURNEY-SUPPLEMENT.json"),
    Path("delivery/ui/U00/preparation-037/COVERAGE-DELTA.json"),
    Path("delivery/ui/U00/U0-EXIT-ASSESSMENT.md"),
]


def sha(path: Path) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def load_json(path: Path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def ref(screen: dict) -> dict:
    refs = screen.get("sourceRefs") or []
    return refs[0] if refs else {"path": None, "section": None, "lineStart": None, "lineEnd": None}


def action_projection(screen: dict) -> list[dict]:
    out = []
    for a in screen.get("actions") or []:
        out.append({
            "name": a.get("name"),
            "bindingKey": a.get("bindingKey"),
            "sourceReference": a.get("sourceRef"),
            "route": a.get("route"),
            "permission": a.get("permission"),
            "contractStatus": a.get("contractStatus"),
            "disabledBehavior": a.get("disabledBehavior"),
            "expectedOutcome": "SOURCE_CONCEPT_ONLY; authoritative outcome requires owning contract",
        })
    return out


def screen_row(screen: dict, owner: dict | None) -> dict:
    implementation = screen.get("implementationStatus") or {}
    owner = owner or {}
    return {
        "identity": screen.get("id"),
        "surface": screen.get("surface"),
        "screenOrJourney": screen.get("title"),
        "screenKind": screen.get("kind"),
        "sourceReference": ref(screen),
        "sourceReferences": screen.get("sourceRefs") or [],
        "requiredRole": screen.get("roles") or [],
        "allowedState": screen.get("states") or [],
        "userAction": action_projection(screen),
        "expectedOutcome": {
            "journey": screen.get("journeys") or [],
            "implementationStatus": implementation,
            "sourceOnlyDisposition": "No runtime or semantic acceptance is asserted by this handoff.",
        },
        "errorEmptyLoadingTreatment": screen.get("states") or [],
        "owner": {
            "derivedOwningTasks": owner.get("derivedOwningTasks") or [],
            "ownerRegisterStatus": owner.get("originalMappingStatus"),
            "ownerObligations": owner.get("obligations"),
        },
        "unresolvedDependency": {
            "screenGapIds": screen.get("gaps") or [],
            "ownerRegisterUnresolved": owner.get("unresolved"),
            "routeDtoPermission": "OPEN_OWNER_CONTRACT_REQUIRED",
            "runtimeIntegration": implementation.get("integration"),
        },
        "status": "PROVISIONAL_SOURCE_MAP",
        "preservedSourceRecord": screen,
    }


def journey_row(journey: dict, label: str) -> dict:
    return {
        "identity": journey.get("id"),
        "identityKey": f"{journey.get('id')}@{label}",
        "sourceOccurrence": label,
        "surface": "journey-handoff",
        "screenOrJourney": journey.get("title"),
        "sourceReference": {
            "path": f"delivery/ui/U00/preparation-037/{label}",
            "section": "records",
            "lineStart": None,
            "lineEnd": None,
        },
        "requiredRole": [journey.get("actor")],
        "allowedState": [journey.get("coverage"), journey.get("implementation"), journey.get("integration"), journey.get("verification"), journey.get("enablement")],
        "userAction": journey.get("steps") or [],
        "expectedOutcome": {
            "refusal": journey.get("refusal"),
            "ambiguousResult": journey.get("ambiguousResult"),
            "finality": journey.get("finality"),
            "returnNavigation": journey.get("returnNavigation"),
        },
        "errorEmptyLoadingTreatment": [journey.get("refusal"), journey.get("ambiguousResult")],
        "owner": {"sourceUnitIds": journey.get("sourceUnitIds") or [], "matrixFamilyNeedles": journey.get("matrixFamilyNeedles") or []},
        "unresolvedDependency": {
            "inventoryIds": journey.get("inventoryIds") or [],
            "remainingJourneyBranches": journey.get("remainingJourneyBranches") or [],
            "routeAndDtoBinding": journey.get("routeAndDtoBinding"),
        },
        "status": "REPRESENTATIVE_SOURCE_JOURNEY; NOT_EXHAUSTIVE",
        "preservedSourceRecord": journey,
    }


def main() -> None:
    agent = load_json(INPUTS[0])
    admin = load_json(INPUTS[1])
    owners = {x.get("originalId"): x for x in load_json(INPUTS[2]).get("screens", [])}
    rows = [screen_row(s, owners.get(s.get("id"))) for s in (agent.get("screens", []) + admin.get("screens", []))]
    journeys = [journey_row(j, "CURRENT-JOURNEYS.json") for j in load_json(INPUTS[3]).get("records", [])]
    journeys += [journey_row(j, "JOURNEY-SUPPLEMENT.json") for j in load_json(INPUTS[4]).get("records", [])]
    gaps = (agent.get("gaps", []) + admin.get("gaps", []))
    obligations = (agent.get("obligations", []) + admin.get("obligations", []))
    payload = {
        "schemaVersion": 1,
        "package": "U0.P4 consolidated inventory/role/state handoff",
        "createdAt": datetime.now(timezone.utc).isoformat(),
        "scope": "Local source projection for covered identities and representative journeys; no semantic acceptance or completion claim.",
        "records": rows,
        "journeys": journeys,
        "openDependencies": {
            "screenGaps": gaps,
            "crossCuttingObligations": obligations,
            "journeyStageAcceptance": {
                "current": load_json(INPUTS[3]).get("stageAcceptance"),
                "supplement": load_json(INPUTS[4]).get("stageAcceptance"),
            },
        },
        "inputManifest": [{"path": str(p), "sha256": sha(p)} for p in INPUTS],
        "limitations": [
            "Source records are preserved verbatim under preservedSourceRecord; null or contract-required values remain unresolved.",
            "Roles and states are source statements, not effective authorization or runtime state.",
            "Representative journeys are expanded for dependency handoff only and remain non-exhaustive.",
            "No backend, Auth, Files, MFA, provider, financial, AT, device, locale, deployment, or production behavior is asserted.",
        ],
    }
    (OUT / "CONSOLIDATED-INVENTORY.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md = [
        "# P4 consolidated inventory / role / state handoff",
        "",
        "This is a source-bound dependency handoff. It preserves every covered screen identity and representative journey identity from the cited local inputs; unresolved contract and runtime facts remain open.",
        "",
        f"- Screen identity records: {len(rows)}",
        f"- Representative journey records: {len(journeys)}",
        f"- Screen gap records carried forward: {len(gaps)}",
        f"- Cross-cutting obligations carried forward: {len(obligations)}",
        "- Status: `PROVISIONAL_SOURCE_MAP`; semantic acceptance, implementation, integration, enablement, and completion remain open.",
        "",
        "## Required handoff fields",
        "",
        "Each JSON record contains source reference, required role, allowed state, user action, expected outcome, error/empty/loading treatment, owner, unresolved dependency, and the preserved source record.",
        "",
        "## Limitations and gates",
        "",
        *[f"- {x}" for x in payload["limitations"]],
        "",
        "See `CONSOLIDATED-INVENTORY.json` for the complete identity and journey projection plus input hashes.",
    ]
    (OUT / "CONSOLIDATED-INVENTORY.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    result = {
        "package": "P4",
        "status": "PASS_STRUCTURAL_SOURCE_HANDOFF",
        "screenRecords": len(rows),
        "journeyRecords": len(journeys),
        "screenIdentityUnique": len({r["identity"] for r in rows}) == len(rows),
        "journeyIdentityUnique": len({r["identityKey"] for r in journeys}) == len(journeys),
        "requiredFieldsPresent": all(all(k in r for k in ["identity", "sourceReference", "requiredRole", "allowedState", "userAction", "expectedOutcome", "errorEmptyLoadingTreatment", "owner", "unresolvedDependency"]) for r in rows + journeys),
        "semanticAcceptance": "OPEN",
        "runtimeEvidence": "NOT_RUN",
        "generated": [str(OUT / "CONSOLIDATED-INVENTORY.json"), str(OUT / "CONSOLIDATED-INVENTORY.md")],
    }
    (OUT / "P4-RESULT.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
