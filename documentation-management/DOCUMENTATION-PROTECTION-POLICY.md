# Documentation protection policy

**Quality, financial integrity, security and completeness outrank token efficiency.** This layer protects, indexes and retrieves existing knowledge; it never replaces normative text with summaries. The frozen V4.4 specification plus errata and normative owner hierarchy remain binding. The existing supervisor, implementer/reviewer and documentation policies remain in force.

## Protected inventory
[DOCUMENT-INVENTORY.json](DOCUMENT-INVENTORY.json) pins the original Git commit/tree and immutable document/playbook prefixes. The original library, versions, stage kits, candidate packages, evidence and historical records remain in Git. No document may be deleted, relocated, weakened, silently deduplicated, renumbered or superseded to save context. Live records retain their paths and history; follow existing append-only and ownership rules. A rejected demo is never a requirements source.

Change a frozen rule only through explicit owner approval, documented impact, a separately versioned source release, independent review and a reviewed update to the baseline/source pointers. Never simply refresh a digest to make a failing check pass. Keep the previous release and evidence retrievable. Preserve all stable IDs or explicitly map any approved replacement. A missing source, unknown applicability or contradictory authoritative rule blocks the affected change; it does not authorize guessing.

## Guardrails
Run the read-only checks before a documentation change and before acceptance. Git tree identity protects exact committed bytes; the canonical source SHA-256 manifest is independently checked. Reference checks detect structural errors, not semantic correctness. A qualified independent reviewer must assess actual requirements, dependency effects, design, code, tests and remaining gates. Do not silently reclassify unreviewed source units or accept a stage through a generated report.

Do not publish credentials, secret-bearing evidence or personal data. Preservation is not a reason to keep exposed secrets public: escalate suspected exposure for authorized containment, rotation and secure evidence retention. This layer does not change visibility or deployment permissions.
