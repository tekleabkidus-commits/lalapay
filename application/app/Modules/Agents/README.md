# Agents

`TenantAgentStatusReader` reads one current lifecycle status from a committed, read-only tenant snapshot. Missing, duplicate, unknown or inaccessible records produce no observation. The caller must provide the current credential-derived tenant binding and a separately resolved agent identity.

`AgentCapabilityGate` applies the status column of the domains/02 §3 matrix and V4.4 erratum 21. Its dispositions describe actor restrictions, outstanding work and system obligations. Authoritative workflows still need grants, feature policy, ownership, state, locks, limits and the financial owner’s guards at execution.

For a future Tenant Backoffice projection, map the observed status to the selected agent’s lifecycle field. `AgentCapabilityObservation` maps the eight named actions in `frontend/apps/backoffice/src/agent-capabilities.ts` to their lifecycle cases. A permitted lifecycle condition contributes at most a conditional assessment. Staff/system-only dispositions restrict the agent action. Missing observations, scope metadata or a current permission decision leave the card unavailable. Agent Portal self-reads require their own bound agent principal. Both clients still use fixtures.

## Offline staff view

From the frontend directory, run `npm run test:backend-observations` with the locked Composer and npm dependencies installed and PHP with PDO SQLite on the path. `npm run --silent render:backend-observation -- east > east.html` renders the observation to a standalone local HTML file. Use `west` for the second tenant. Each invocation creates its own synthetic in-memory database and reads it through the application owner repositories.

The two tenants share an agent identifier and public reference. Their persisted lifecycle, relationships, account approval and settings differ. The typed local transport binds each read to its exact offline viewer scope and contains no grant evidence. The generated output uses the existing tenant settings, agent lifecycle and agent capability components. It also shows the observed direct reporting parent and the current manually approved version number where available. The presenter withholds the unobserved funding-review SLA, operational audit history, emergency state and private account fields. Production IAM, public read contracts and assignment/routing authorization remain separate owner joins.

The fixture also feeds the existing staff float view from verified ledger and reservation observations. The transfer check covers the bound tenant's pairs. The provider field reports only the recorded journal marker for the selected synthetic intent. A journal outcome supplies no evidence of a ledger posting. The local viewer checks balance, transfer and integration-log display grants independently. The West fixture contains an intentionally inconsistent account projection to exercise withholding.

For the separate SaaS company profile, run `npm run --silent render:backend-observation -- east company > company.html`. The SaaS operator's scoped list/get policy is an independent test input. The PHP transport returns only company name, lifecycle, operating currency and timezone under public company/observation scope. The component withholds unverified first activation. Synthetic public references and viewer labels are local fixtures.
