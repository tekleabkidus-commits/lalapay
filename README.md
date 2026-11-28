# LalaPay

LalaPay is a multi-tenant agent payment platform under staged engineering and UI development. This repository includes the frozen source documentation, modular Laravel application, separate React/TypeScript frontend applications, delivery plans, review records and historical evidence.

**New developers and AI sessions:** begin with [AGENTS.md](AGENTS.md) and [context/START-HERE.md](context/START-HERE.md). Do not read the entire repository. The compact status is an index, not a replacement for the authoritative specification or independent review.

| Area | Entry point |
| --- | --- |
| Current state | [context/CURRENT-STATE.md](context/CURRENT-STATE.md) |
| Next work | [context/NEXT-ACTIONS.md](context/NEXT-ACTIONS.md) |
| Source authority | [documentation/START-HERE.md](documentation/START-HERE.md) |
| Delivery governance | [supervision/README.md](supervision/README.md) |
| Engineering | [application/README.md](application/README.md) |
| Frontend | [frontend/package.json](frontend/package.json) |
| Roadmap | [implementation-playbook-1.0.1/MASTER-ROADMAP.md](implementation-playbook-1.0.1/MASTER-ROADMAP.md) |

Foundation engineering E0 and UI U0 are still open in the observed records. Nothing in this README authorizes live payment processing or deployment. Use the existing source-defined setup and review gates. The repository has been observed as public; the owner should review visibility and sensitive-history exposure before any operational use.

Context integrity: `python3 context/check_context.py` (Python 3, Git; no external dependencies). See [context/CI-PLAN.md](context/CI-PLAN.md) for what this does and does not verify.

Documentation preservation and dependency-aware retrieval: [documentation-management/README.md](documentation-management/README.md). Financial integrity, security and requirement completeness outrank token savings; all original source and historical records remain protected.
