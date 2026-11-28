# Bounded semantic reconciliation: confirmation, privacy and state

This manual proposal reconciles 37 source units. It is not complete coverage of those units or the four source files until independent semantic review. Original selections, source text, versions/hashes, context authority and fact-specific owned gaps are in FACT-LEDGER.json. The 171 other units (including structural/reference units) remain explicitly unreviewed in this checkpoint. No queue, inventory or frozen source is rewritten.

The only implementation references below are eight fact-specific static examples. They remain partial: no authenticated financial workflow, live SaaS metric or checkout session adapter is implied. All facts have an open local/integration closure obligation.

## SRC071-U0033 — frontend/02:53

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:53); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U6 / U6.01;U6.02;U6.03;U8.02.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0033-F01 | field | Show the deposit reference. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0033-F02 | field | Show a timeline sourced from state events. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0033-F03 | field | Show the requested amount separately from confirmed outcomes. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0033-F04 | field | Show the payment method. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0033-F05 | privacy | Show the player reference masked. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0033-F06 | state | Show the payment window countdown only in the indicated waiting context, not as terminal truth. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0033-F07 | field | The submission block includes the external reference. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0033-F08 | field | The submission block can show an optional proof thumbnail under the owning Files/reveal rules. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0033-F09 | field | The submission block includes the submitted-at time. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0033-F10 | field | The submission block includes the SLA timer. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0033-F11 | state | Explain that payment details are the assignment snapshot. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0033-F12 | state | Confirmed outcomes show the actual confirmed amount and customization presentation. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0033-F13 | state | Resolution presentation distinguishes the named non-confirmed outcomes. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC071-U0034 — frontend/02:55

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:55); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U6 / U6.01;U6.02;U6.03;U8.02.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0034-F01 | action | Render only the action set supplied by the owning constants map; do not derive new actions from this inventory. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0034-F02 | authority | The server's compare-and-swap check remains authoritative when an action races a state change. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC071-U0035 — frontend/02:56

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:56); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U6 / U6.01;U6.02;U6.03;U8.02.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0035-F01 | action | PAYMENT_SUBMITTED permits the exact-confirmation entry. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0035-F02 | action | PAYMENT_SUBMITTED permits the different-amount confirmation entry. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0035-F03 | action | PAYMENT_SUBMITTED permits the payment-not-found entry. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC071-U0036 — frontend/02:57

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:57); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U6 / U6.01;U6.02;U6.03;U8.02.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0036-F01 | state | Outside the permitted submitted state, deposit details remain a read-only timeline. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC071-U0037 — frontend/02:59

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:59); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U6 / U6.01;U6.02;U6.03;U8.02.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0037-F01 | field | The exact-confirmation dialog restates the amount being confirmed. | PARTIAL_STATIC_EXAMPLE |
| UISEM-004-SRC071-U0037-F02 | field | The exact-confirmation dialog restates the permitted player reference. | PARTIAL_STATIC_EXAMPLE |
| UISEM-004-SRC071-U0037-F03 | field | The exact-confirmation dialog restates the method. | PARTIAL_STATIC_EXAMPLE |
| UISEM-004-SRC071-U0037-F04 | action | Require explicit affirmation that this exact amount arrived in the agent account. | PARTIAL_STATIC_EXAMPLE |
| UISEM-004-SRC071-U0037-F05 | state | Submitting enters the frontend/08 mutation state discipline; a clicked button is not payment success. | OWNED_IMPLEMENTATION_GAP |

The fixed 1000.00 ETB/player-mask/method/affirmation dialog demonstrates this display or interaction only. No PAYMENT_SUBMITTED gate, assignee projection, current preview or financial submission is bound. Existing keyboard tests do not prove the business workflow.

## SRC071-U0038 — frontend/02:61

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:61); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U6 / U6.01;U6.02;U6.03;U8.02.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0038-F01 | field | The different-amount input is decimal text; no binary floating point or fabricated financial calculation. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0038-F02 | consequence | The downward review explains credit and released reservation using owner-authoritative consequences. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0038-F03 | consequence | The upward review explains credit, additional hold and current own availability using owner-authoritative consequences. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0038-F04 | error | Render insufficient availability inline while preserving retry, exact, downward and PNF choices where still allowed. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0038-F05 | error | A cap refusal leaves the deposit actionable and its original reservation unchanged. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0038-F06 | field | Show supplied limit and reset facts, rather than computing them in the UI. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0038-F07 | action | Do not substitute a smaller confirmation after a refused increase. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0038-F08 | action | If the higher amount was actually received, direct evidence to support instead of encouraging a false confirmation. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC071-U0039 — frontend/02:63

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:63); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U6 / U6.01;U6.02;U6.03;U8.02.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0039-F01 | consequence | The PNF confirmation explains notification and preservation of the reference. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0039-F02 | field | The PNF note is optional. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0039-F03 | action | Require confirmation of the PNF action. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0039-F04 | action | After a terminal late-payment case, offer the source-authorized related manual-deposit entry; its grant/eligibility gates still apply. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC071-U0040 — frontend/02:65

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:65); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U6 / U6.01;U6.02;U6.03;U8.02.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0040-F01 | error | A conflict refetches current deposit truth; this is not permission to resubmit automatically. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0040-F02 | state | If expiry occurs while open, show the current expired state and retire stale available actions. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC071-U0042 — frontend/02:69

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:69); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U7 / U7.01;U7.02;U7.06.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0042-F01 | field | Show the withdrawal reference. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0042-F02 | field | Show its status timeline. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0042-F03 | field | Show the authoritative withdrawal amount. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0042-F04 | field | Show its payment method. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0042-F05 | privacy | Only the current assignee receives the unmasked payout destination through audited reveal. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0042-F06 | field | Show holder name and the applicable matching guidance where tenant policy enforces it. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0042-F07 | internal | Carry assignment version for action correctness without exposing it as product copy. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0042-F08 | field | Show redirection context under the tenant handover policy. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0042-F09 | field | Use current live reasons in the reason picker. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0042-F10 | field | Retain each reason's supplied version for action correctness. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0042-F11 | field | Show the resulting action supplied for each reason. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC071-U0044 — frontend/02:72

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:72); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U7 / U7.01;U7.02;U7.06.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0044-F01 | action | AGENT_ASSIGNED exposes Start processing according to the owner state map. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0044-F02 | action | AGENT_ASSIGNED exposes Report issue through the reason picker. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0044-F03 | consequence | Show whether the selected reason cancels or redirects before submission. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC071-U0045 — frontend/02:73

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:73); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U7 / U7.01;U7.02;U7.06.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0045-F01 | action | PROCESSING exposes claim entry through the payout reference. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0045-F02 | action | PROCESSING also offers the mapped issue-report entry. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0045-F03 | consequence | Before a destructive PROCESSING choice, ask whether money was already sent and direct a sent-money case to the payout reference. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0045-F04 | action | Require explicit no-money-sent affirmation to continue with cancellation or redirection. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC071-U0046 — frontend/02:74

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:74); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U7 / U7.01;U7.02;U7.06.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0046-F01 | state | Claimed-and-later views are read-only with finalization language as provided by the owner map. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0046-F02 | state | Frozen agent detail is a generic locked card. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0046-F03 | privacy | The agent must not receive investigation detail beyond locked status. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC071-U0047 — frontend/02:76

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:76); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U7 / U7.01;U7.02;U7.06.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0047-F01 | field | Claim requires a payout reference and the method's format hint. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0047-F02 | field | Claim proof is optional under this source contract; the owning Files API still controls upload handling. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0047-F03 | consequence | Tell the agent to use the real transaction ID and warn that duplicates are rejected. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0047-F04 | error | A duplicate is a hard inline error with support guidance. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC071-U0048 — frontend/02:78

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/02-AGENT-PORTAL-UX.md:78); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U7 / U7.01;U7.02;U7.06.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC071-U0048-F01 | field | Group reasons by their supplied category. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0048-F02 | field | Each reason shows its label and resulting action. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0048-F03 | error | On this 409, refetch reason configuration and rerender it. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC071-U0048-F04 | action | Require fresh review of the changed reason facts; never auto-resubmit. | OWNED_IMPLEMENTATION_GAP |

No status-driven deposit/withdrawal detail, issue-reason picker or claim workflow exists. The static exact-confirmation example is narrower than an authenticated financial screen.

## SRC072-U0035 — frontend/03:76

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md:76); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U7 / U7.05;U2.04.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC072-U0035-F01 | field | The shared frozen-case header contains its reference. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0035-F02 | field | The shared frozen-case header contains its amount. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0035-F03 | field | The shared frozen-case header contains its agent projection. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0035-F04 | field | The shared frozen-case header contains its frozen age. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0035-F05 | field | The frozen-exit evidence checklist requires attachments and notes. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0035-F06 | field | A reason is mandatory for the exit request. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0035-F07 | action | Require the owning current MFA step-up before the maker submits. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0035-F08 | state | Show the pending approval card with its payload summary after submission. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0035-F09 | role | A different authorized holder reviews the same case; the initiating holder cannot self-approve. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0035-F10 | field | The checker reviews the exact bound payload; the private hash is not product copy. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0035-F11 | action | The checker can approve or reject with reason under the source permission gates. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0035-F12 | authority | The visible self-approval block supplements the authoritative server check. | OWNED_IMPLEMENTATION_GAP |

No frozen-case exit trio, bound approval payload/inbox or resolve-on-behalf workflow exists. The debt-writeoff example does not implement these distinct actions.

## SRC072-U0036 — frontend/03:77

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md:77); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U7 / U7.05;U2.04.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC072-U0036-F01 | action | Verified PAID is a separate permission-gated exit. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0036-F02 | field | Collect the staff-entered payout reference. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0036-F03 | error | Warn that duplicate payout references are rejected. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0036-F04 | consequence | Explain that agent float is credited at provider finality, not at approval click. | OWNED_IMPLEMENTATION_GAP |

No frozen-case exit trio, bound approval payload/inbox or resolve-on-behalf workflow exists. The debt-writeoff example does not implement these distinct actions.

## SRC072-U0037 — frontend/03:78

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md:78); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U7 / U7.05;U2.04.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC072-U0037-F01 | action | Verified UNPAID to Redirect is a separate source-defined exit; the abbreviated permission name is not expanded here. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0037-F02 | consequence | Explain that redirection selects a new agent and excludes all prior assignees. | OWNED_IMPLEMENTATION_GAP |

No frozen-case exit trio, bound approval payload/inbox or resolve-on-behalf workflow exists. The debt-writeoff example does not implement these distinct actions.

## SRC072-U0038 — frontend/03:79

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md:79); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U7 / U7.05;U2.04.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC072-U0038-F01 | action | Verified UNPAID to Cancel is the third separate source-defined exit; the abbreviated permission name is not expanded here. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0038-F02 | consequence | Explain that the return occurs after provider release. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0038-F03 | action | The frozen case has exactly the three owner-defined exit flows, with no additional case action invented. | OWNED_IMPLEMENTATION_GAP |

No frozen-case exit trio, bound approval payload/inbox or resolve-on-behalf workflow exists. The debt-writeoff example does not implement these distinct actions.

## SRC072-U0040 — frontend/03:84

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/03-TENANT-BACKOFFICE-UX.md:84); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U6 / U6.04;U2.04.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC072-U0040-F01 | state | Resolve-on-behalf is entered from Deposit Detail in the submitted state. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0040-F02 | field | Explain unavailable-agent context at entry. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0040-F03 | field | On-behalf confirmation/customization requires evidence. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0040-F04 | consequence | Explain the debit and the requirement for evidence that the agent actually received the money. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0040-F05 | role | Confirmation/customization uses the shared distinct-holder maker/checker flow. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0040-F06 | role | PNF on behalf uses one approver under its exact permission. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0040-F07 | field | PNF evidence is encouraged; do not silently turn this source wording into a mandatory field. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC072-U0040-F08 | consequence | PNF on behalf carries the ordinary payment-not-found consequences. | OWNED_IMPLEMENTATION_GAP |

No frozen-case exit trio, bound approval payload/inbox or resolve-on-behalf workflow exists. The debt-writeoff example does not implement these distinct actions.

## SRC073-U0029 — frontend/04:64

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md:64); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U14 / U14.12;U14.13.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC073-U0029-F01 | scope | Operational and commercial performance extend the existing dashboard; they do not create tenant operations or a billing implementation. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0029-F02 | authority | Definitions belong to reporting domains/20, not frontend-created formulas. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0029-F03 | field | Each card or drill-down shows the metric definition. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0029-F04 | field | Each card or drill-down identifies its source. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0029-F05 | field | Show the interval or as-of basis explicitly. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0029-F06 | field | Show currency without silently mixing currencies. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0029-F07 | field | Show the metric's filters. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0029-F08 | field | Show the last successful source timestamp. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0029-F09 | authority | Values are supplied by the server; the UI performs no revenue arithmetic. | OWNED_IMPLEMENTATION_GAP |

Only generic availability examples exist. No real operational/commercial metric-card catalog, source reconciliation, cross-tenant projection or production-history filter is implemented.

## SRC073-U0032 — frontend/04:68

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md:68); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U14 / U14.12;U14.13.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC073-U0032-F01 | field | Count production tenants whose recorded first-ever ACTIVE transition is at or before as-of, including later inactive tenants; do not infer this from current ACTIVE status. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0032-F02 | field | Activity means at least one created player request during the interval. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0032-F03 | field | Requested metrics use creation time and remain separate from finality metrics. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0032-F04 | field | Finalized metrics use finality time and exclude provider-unfinalized exceptions from that total. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0032-F05 | field | Present the exceptional unfinalized amounts separately. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0032-F06 | field | Show supplied last-activity and trend data. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0032-F07 | state | Keep manual deposits separate from ordinary request metrics. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0032-F08 | scope | Do not relabel volume as revenue. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0032-F09 | scope | Do not sum currencies without an explicit owner-sourced FX policy. | OWNED_IMPLEMENTATION_GAP |

Only generic availability examples exist. No real operational/commercial metric-card catalog, source reconciliation, cross-tenant projection or production-history filter is implemented.

## SRC073-U0033 — frontend/04:69

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md:69); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U14 / U14.12;U14.13.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC073-U0033-F01 | field | Show supplied last-activity changes as attention cues. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0033-F02 | field | Health indicators come from the existing Health Center. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0033-F03 | field | Use owner thresholds for anomalies rather than a frontend risk score. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0033-F04 | privacy | Attention links must remain within permitted aggregate health access. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0033-F05 | state | Inactivity is a review cue, not evidence of lost subscription. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0033-F06 | action | The dashboard must not automatically suspend or message a tenant. | OWNED_IMPLEMENTATION_GAP |

Only generic availability examples exist. No real operational/commercial metric-card catalog, source reconciliation, cross-tenant projection or production-history filter is implemented.

## SRC073-U0034 — frontend/04:70

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md:70); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U14 / U14.12;U14.13.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC073-U0034-F01 | field | Billed fees are tied to invoice issuance. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0034-F02 | field | Collections are tied to posted receipts, not invoices. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0034-F03 | field | Outstanding and overdue amounts have an as-of basis. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0034-F04 | field | MRR comes from normalized recurring contract revenue. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0034-F05 | dependency | Commercial data requires the approved policy and trusted sources. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0034-F06 | scope | Exclude nonrecurring and usage charges from MRR. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0034-F07 | scope | Keep billed amounts and collected cash distinct. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0034-F08 | scope | Never treat float or transaction volume as revenue. | OWNED_IMPLEMENTATION_GAP |

Only generic availability examples exist. No real operational/commercial metric-card catalog, source reconciliation, cross-tenant projection or production-history filter is implemented.

## SRC073-U0035 — frontend/04:72

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md:72); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U14 / U14.12;U14.13.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC073-U0035-F01 | state | Show Not configured, no numeric value, and the missing-dependency explanation. | PARTIAL_STATIC_EXAMPLE |
| UISEM-004-SRC073-U0035-F02 | state | Show unavailable with diagnostic correlation when the source is unavailable. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0035-F03 | state | Show the last known value visibly stale with its source timestamp. | PARTIAL_STATIC_EXAMPLE |
| UISEM-004-SRC073-U0035-F04 | state | Render a supplied true zero as zero; do not confuse it with missing data. | PARTIAL_STATIC_EXAMPLE |
| UISEM-004-SRC073-U0035-F05 | scope | Do not invent estimates or infer commercial fees from payment volume. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0035-F06 | action | Configuration points to the policy owner; this dashboard is not a pricing editor. | OWNED_IMPLEMENTATION_GAP |

Generic metric examples supply these availability modes. They do not reconcile a real metric, full envelope, exact timestamp, capability or trusted source. UNAVAILABLE diagnostic correlation has no matching card example.

## SRC073-U0038 — frontend/04:78

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/04-SAAS-ADMIN-UX.md:78); reading-list=False; U0-candidate=False; original 967-unit queue=False. Original primary/candidates remain U14 / U14.12;U14.13.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC073-U0038-F01 | scope | Exclude SANDBOX integrations even when a tenant also has production integrations. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0038-F02 | state | Missing proof of classification yields Unavailable with coverage rather than an assumed production count. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC073-U0038-F03 | scope | Current ACTIVE lifecycle status alone is neither onboarding history nor current activity. | OWNED_IMPLEMENTATION_GAP |

Only generic availability examples exist. No real operational/commercial metric-card catalog, source reconciliation, cross-tenant projection or production-history filter is implemented.

## SRC074-U0016 — frontend/05:38

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md:38); reading-list=True; U0-candidate=True; original 967-unit queue=True. Original primary/candidates remain E9 / E9.03;E9.04;E9.05;U0.01;U9.01;U9.02;U9.03;U9.04;U9.05;U9.06;U9.07;U17.01;U17.02;U17.03.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC074-U0016-F01 | field | The payment snapshot card shows the method. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0016-F02 | field | The card shows the account holder. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0016-F03 | privacy | Show the full account identifier from this deposit's authorized snapshot so the player can pay it. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0016-F04 | field | Show the authoritative amount. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0016-F05 | field | Keep the payment-window countdown prominent; it does not finalize a payment. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0016-F06 | state | Explain that these snapshot details stay fixed for this payment. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0016-F07 | action | Provide copy actions for the snapshot identifier and amount under the owning safety rules. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0016-F08 | action | This CTA proceeds to transaction-ID entry; it is not financial confirmation. | OWNED_IMPLEMENTATION_GAP |

The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.

## SRC074-U0017 — frontend/05:39

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md:39); reading-list=True; U0-candidate=True; original 967-unit queue=True. Original primary/candidates remain E9 / E9.03;E9.04;E9.05;U0.01;U9.01;U9.02;U9.03;U9.04;U9.05;U9.06;U9.07;U17.01;U17.02;U17.03.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC074-U0017-F01 | field | Require the external transaction reference. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0017-F02 | field | Show the method's reference format hints. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0017-F03 | field | Proof is optional for this player submission; this does not imply staff/funding proof rules are identical. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0017-F04 | validation | Client checks cover size/type while the server remains authoritative. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0017-F05 | error | An optional proof failure does not by itself invalidate payment-reference submission. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0017-F06 | error | Show duplicate reference guidance inline and stay on entry until expiry. | OWNED_IMPLEMENTATION_GAP |

The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.

## SRC074-U0018 — frontend/05:40

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md:40); reading-list=True; U0-candidate=True; original 967-unit queue=True. Original primary/candidates remain E9 / E9.03;E9.04;E9.05;U0.01;U9.01;U9.02;U9.03;U9.04;U9.05;U9.06;U9.07;U17.01;U17.02;U17.03.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC074-U0018-F01 | state | Payment Submitted is a waiting state with this meaning. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0018-F02 | field | Show elapsed waiting time. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0018-F03 | state | After submission stops expiry, replace the expiry countdown with the elapsed waiting presentation. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0018-F04 | integration | Use the owning active-wait polling guidance; do not invent an interval here. | OWNED_IMPLEMENTATION_GAP |

The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.

## SRC074-U0019 — frontend/05:41

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md:41); reading-list=True; U0-candidate=True; original 967-unit queue=True. Original primary/candidates remain E9 / E9.03;E9.04;E9.05;U0.01;U9.01;U9.02;U9.03;U9.04;U9.05;U9.06;U9.07;U17.01;U17.02;U17.03.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC074-U0019-F01 | field | Confirmed displays the credited amount from the terminal projection. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0019-F02 | field | Customized confirmation shows both requested and credited amounts. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0019-F03 | field | Include the method note associated with customization. | OWNED_IMPLEMENTATION_GAP |

The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.

## SRC074-U0025 — frontend/05:54

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md:54); reading-list=True; U0-candidate=True; original 967-unit queue=True. Original primary/candidates remain E9 / E9.03;E9.04;E9.05;U0.01;U9.01;U9.02;U9.03;U9.04;U9.05;U9.06;U9.07;U17.01;U17.02;U17.03.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC074-U0025-F01 | field | Collect a destination with method-specific format validation. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0025-F02 | field | Collect holder name. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0025-F03 | validation | Show matching guidance when enforced by tenant policy, without inventing a policy default. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0025-F04 | field | Only use provider-supplied prefill through the named owner hook; no fabricated provider data. | OWNED_IMPLEMENTATION_GAP |

The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.

## SRC074-U0026 — frontend/05:55

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md:55); reading-list=True; U0-candidate=True; original 967-unit queue=True. Original primary/candidates remain E9 / E9.03;E9.04;E9.05;U0.01;U9.01;U9.02;U9.03;U9.04;U9.05;U9.06;U9.07;U17.01;U17.02;U17.03.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC074-U0026-F01 | field | Restate the full destination before confirmation. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0026-F02 | consequence | Explain destination immutability and the consequence of wrong details. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0026-F03 | action | Require explicit destination confirmation before proceeding. | OWNED_IMPLEMENTATION_GAP |

The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.

## SRC074-U0027 — frontend/05:56

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md:56); reading-list=True; U0-candidate=True; original 967-unit queue=True. Original primary/candidates remain E9 / E9.03;E9.04;E9.05;U0.01;U9.01;U9.02;U9.03;U9.04;U9.05;U9.06;U9.07;U17.01;U17.02;U17.03.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC074-U0027-F01 | state | Provider Hold has a waiting presentation. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0027-F02 | error | A failed hold leads to a dedicated balance/provider message class. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0027-F03 | action | Retry is a new business request, governed by a new session under domains/18; it is not replay of the consumed session. | OWNED_IMPLEMENTATION_GAP |

The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.

## SRC074-U0028 — frontend/05:57

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md:57); reading-list=True; U0-candidate=True; original 967-unit queue=True. Original primary/candidates remain E9 / E9.03;E9.04;E9.05;U0.01;U9.01;U9.02;U9.03;U9.04;U9.05;U9.06;U9.07;U17.01;U17.02;U17.03.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC074-U0028-F01 | state | Waiting Assignment uses calm agent-finding language. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0028-F02 | state | Processing uses generic processing language. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0028-F03 | field | Show elapsed time in this progressive screen family. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0028-F04 | privacy | Both internal states must look like the same generic Processing state to the player. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0028-F05 | privacy | Do not expose investigation details through visible or accessible player copy. | OWNED_IMPLEMENTATION_GAP |

The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.

## SRC074-U0029 — frontend/05:58

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md:58); reading-list=True; U0-candidate=True; original 967-unit queue=True. Original primary/candidates remain E9 / E9.03;E9.04;E9.05;U0.01;U9.01;U9.02;U9.03;U9.04;U9.05;U9.06;U9.07;U17.01;U17.02;U17.03.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC074-U0029-F01 | state | Only the authoritative confirmed projection produces paid confirmation. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0029-F02 | privacy | The terminal destination echo is masked. | OWNED_IMPLEMENTATION_GAP |

The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.

## SRC074-U0030 — frontend/05:59

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md:59); reading-list=True; U0-candidate=True; original 967-unit queue=True. Original primary/candidates remain E9 / E9.03;E9.04;E9.05;U0.01;U9.01;U9.02;U9.03;U9.04;U9.05;U9.06;U9.07;U17.01;U17.02;U17.03.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC074-U0030-F01 | authority | Render Cancel only from the explicit cancellable projection, never inferred from status. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0030-F02 | consequence | The cancellation confirmation describes the intended balance release, not a completed release. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0030-F03 | error | If processing wins the race, show the processing explanation. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0030-F04 | error | A cancellation limit refusal shows the supplied reset time from window_ends_at. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0030-F05 | error | Remove Cancel and refetch the projection when its feature is disabled. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0030-F06 | state | Preserve the pending-to-cancelled sequence until authoritative completion. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0030-F07 | field | Use the player-cancellation copy key for player-initiated cancellation. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0030-F08 | field | Use the provider-cancellation copy key for provider-initiated cancellation. | OWNED_IMPLEMENTATION_GAP |

The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.

## SRC074-U0031 — frontend/05:60

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md:60); reading-list=True; U0-candidate=True; original 967-unit queue=True. Original primary/candidates remain E9 / E9.03;E9.04;E9.05;U0.01;U9.01;U9.02;U9.03;U9.04;U9.05;U9.06;U9.07;U17.01;U17.02;U17.03.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC074-U0031-F01 | privacy | Cancellation reason copy must be player-safe and category-level. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0031-F02 | consequence | A destination issue directs the player to a new withdrawal with corrected details. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0031-F03 | consequence | System/agent-side cancellation uses neutral could-not-complete language. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0031-F04 | state | Only after provider release finality may the UI assure that funds were returned. | OWNED_IMPLEMENTATION_GAP |

The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.

## SRC074-U0033 — frontend/05:64

[Exact owner source](C:/Users/Kidus/Documents/ChatGPT/Lapay/implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/05-IFRAME-CHECKOUT-UX.md:64); reading-list=True; U0-candidate=True; original 967-unit queue=True. Original primary/candidates remain E9 / E9.03;E9.04;E9.05;U0.01;U9.01;U9.02;U9.03;U9.04;U9.05;U9.06;U9.07;U17.01;U17.02;U17.03.

| Fact | Facet | Required behavior | Actual disposition |
|---|---|---|---|
| UISEM-004-SRC074-U0033-F01 | state | Reload and navigation/app-switch return look up current session state and render it directly. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0033-F02 | field | Restore in-progress inputs only from an owner-persisted server draft; otherwise restart the step cleanly. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0033-F03 | privacy | Do not restore sensitive iframe inputs from persistent browser storage. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0033-F04 | state | The iframe back action must preserve terminal finality. | OWNED_IMPLEMENTATION_GAP |
| UISEM-004-SRC074-U0033-F05 | authority | This paragraph's reference-lookup wording is overridden by its named trust owner domains/18: expired session status needs a fresh session or the tenant UI, never ref-only public polling. | OWNER_PRECEDENCE_RECONCILED_PARTIAL_EXAMPLE |

The checkout app is only a loading/session-ended/offline/unavailable shell. Deposit/withdrawal steps, cancel/claim APIs, resume and postMessage adapters do not exist.

