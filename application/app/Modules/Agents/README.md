# Agents

`TenantAgentStatusReader` reads one current lifecycle status from a committed, read-only tenant snapshot. Missing, duplicate, unknown or inaccessible records produce no observation. The caller must provide the current credential-derived tenant binding and a separately resolved agent identity.

`AgentCapabilityGate` applies the status column of the domains/02 §3 matrix and V4.4 erratum 21. Its dispositions describe actor restrictions, outstanding work and system obligations. Authoritative workflows still need grants, feature policy, ownership, state, locks, limits and the financial owner’s guards at execution.

For a future Tenant Backoffice projection, map the observed status to the selected agent’s lifecycle field. `AgentCapabilityObservation` maps the eight named actions in `frontend/apps/backoffice/src/agent-capabilities.ts` to their lifecycle cases. A permitted lifecycle condition contributes at most a conditional assessment. Staff/system-only dispositions restrict the agent action. Missing observations, scope metadata or a current permission decision leave the card unavailable. Agent Portal self-reads require their own bound agent principal. Both clients still use fixtures.
