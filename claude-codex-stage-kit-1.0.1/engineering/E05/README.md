# E5 — Provider abstraction, FakeProvider, idempotency and durable messaging

- [Claude stage review and repair prompt](CLAUDE-REVIEW-PROMPT.md)
- [Codex stage implementation and repair prompt](CODEX-IMPLEMENTATION-PROMPT.md)
- [Live stage handoff](SESSION-HANDOFF.md)
- [Required context](CONTEXT-CHECKLIST.md)

## Substages

| Scope | Claude | Codex | Live handoff |
| --- | --- | --- | --- |
| E5.01 — Implement integration configuration and explicit capability gates | [Prompt](E5.01/CLAUDE-REVIEW-PROMPT.md) | [Prompt](E5.01/CODEX-IMPLEMENTATION-PROMPT.md) | [Handoff](E5.01/SESSION-HANDOFF.md) |
| E5.02 — Implement claim-first response idempotency and permanent intent identity | [Prompt](E5.02/CLAUDE-REVIEW-PROMPT.md) | [Prompt](E5.02/CODEX-IMPLEMENTATION-PROMPT.md) | [Handoff](E5.02/SESSION-HANDOFF.md) |
| E5.03 — Implement durable ProviderOperation journal and separated execution phases | [Prompt](E5.03/CLAUDE-REVIEW-PROMPT.md) | [Prompt](E5.03/CODEX-IMPLEMENTATION-PROMPT.md) | [Handoff](E5.03/SESSION-HANDOFF.md) |
| E5.04 — Implement signed callback inbox, acknowledgement and webhook transport | [Prompt](E5.04/CLAUDE-REVIEW-PROMPT.md) | [Prompt](E5.04/CODEX-IMPLEMENTATION-PROMPT.md) | [Handoff](E5.04/SESSION-HANDOFF.md) |
| E5.05 — Implement ambiguity recovery, stale attempts and circuit breakers | [Prompt](E5.05/CLAUDE-REVIEW-PROMPT.md) | [Prompt](E5.05/CODEX-IMPLEMENTATION-PROMPT.md) | [Handoff](E5.05/SESSION-HANDOFF.md) |
| E5.06 — Run durable outbox publishers, isolated queues and scheduler infrastructure | [Prompt](E5.06/CLAUDE-REVIEW-PROMPT.md) | [Prompt](E5.06/CODEX-IMPLEMENTATION-PROMPT.md) | [Handoff](E5.06/SESSION-HANDOFF.md) |
| E5.07 — Certify FakeProvider and publish the payment integration harness | [Prompt](E5.07/CLAUDE-REVIEW-PROMPT.md) | [Prompt](E5.07/CODEX-IMPLEMENTATION-PROMPT.md) | [Handoff](E5.07/SESSION-HANDOFF.md) |
