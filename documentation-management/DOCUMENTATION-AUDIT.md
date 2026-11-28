# Documentation audit — protection-layer baseline

Observed 2026-11-28 against pinned GitHub main commit 4f81d01162603e74ca0539a8b640160d91cc809d. The repository had 12,612 tracked files, including 7,333 Markdown files. The canonical library manifest lists 160 documents. The adopted planning register reports 2,700 source sections, 12,418 source units, 227 work packages and 1,244 acceptance scenarios. These are inventory counts, not semantic requirement completion.

Existing canonical documentation, the active 1.0.1 playbook/kit, previous versions, candidate documents, delivery records and review history are retained. The source remains 2.1.0; no candidate adoption is authorized. The original stage-kit continuity history and supervisor records must not be rewritten by this layer.

## Observed risks
- Giant append-only execution documents and repeated package versions cause context bloat. Remedy: navigate with small current summaries and source IDs; do not shorten originals.
- Existing source mappings include unreviewed document-level fallbacks. Remedy: preserve every unit, make applicability review explicit, add dependencies discovered from source.
- Historical records may contain stale local Git/environment state. Remedy: reconcile compact current records against actual Git, while preserving historical evidence.
- The repository is public. No comprehensive secret-exposure scan has been performed; owner review is still required.

## Verification boundaries
The tools are proposed automated structural checks and read-only retrieval. The full source-unit CSV was too large for the connected file-read interface; its schema was inspected in the existing authoring generator and its Git identity was observed. Actual full-register execution must be run in a Git checkout. Independent semantic audit, CI qualification, stage acceptance and production verification are not established by this change.
