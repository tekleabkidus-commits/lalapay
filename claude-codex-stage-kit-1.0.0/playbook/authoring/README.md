# Planning library authoring

The JSON catalogs define stage/substage objectives, sources, dependencies, deliverables, procedures, acceptance scenarios and UI screen contracts. build_library.py renders separate descriptions/prompts plus source review/navigation registers. governance_content.py contains authored shared project controls. validate_library.py checks structure and preserved evidence; it does not implement or test LalaPay.

These scripts use Python's standard library. Rebuild from this directory's parent with `python authoring/build_library.py`, then `python authoring/validate_library.py`. The frozen baseline is included. Do not use source-zip replacement unless intentionally creating a reviewed new baseline identity; the initial renderer verifies the supplied 2.1.0 checksum.

Register generation resets the delivered planning registers to their initial states. Keep actual project assignments/progress/approvals and executed test evidence separately and merge them deliberately by stable task/source/test IDs. Review generated documents before distribution.
