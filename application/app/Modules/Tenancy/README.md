# Tenancy

The read repositories resolve the current tenant through the Kernel execution binding. The profile exposes its registered operating currency. Wire-money parsing also checks the enabled catalog row and delegates exact parsing to the shared Money type.

Transaction settings bind to an explicit instant and carry their immutable version, timezone and effective interval. Stored day-window observations validate local labels, contiguous bounds and half-open membership. Lifecycle predicates describe the four persisted states. Activation and offboarding reviews enumerate outstanding checks from owner-supplied observations.

The module has no operational entry point for tenant provisioning, settings changes or lifecycle commands. The [SQLite read tests](../../../tests/Feature/TenancyDomainReadTest.php) and [lifecycle tests](../../../tests/Feature/TenantLifecycleReadinessTest.php) exercise the offline contracts.

`TenantSeedVerificationReader` inspects all seven domains/01 §3 groups on the same primary read-only snapshot. Register the offline onboarding service provider and optionally supply the accepted `TenantSeedIntent` for the current execution binding. The snapshot verifies the tenant exists before inspecting children. Database failures leave affected owners unavailable. A missing owner check leaves its group unverified.

The WithdrawalReasons owner verifies eight protected codes and compares the three editable seed templates when the original SaaS template choices are available. Tenancy checks the persisted method skeleton against selected catalog codes, structured branding against the full accepted defaults, and the initial settings history against the accepted configuration. The frozen sources prescribe standard defaults including 1,200 seconds for deposit expiry, two reassignments, three daily player cancellations, a 14,400-second funding review SLA and disabled full-cashout-only behavior. The seed comparison uses the original tenant-specific values, preserving valid later edits. An empty method selection alone supplies no durable seed receipt.

Reporting distinguishes the unproven bootstrap sentinel from a later finite checkpoint tied to the same tenant's capture. GrantBoundary stays unverified under database/07 §4 and security/03 §2. `missingForRetry` identifies only wholly absent ordinary seed groups for the original intent. A provisioner must recheck in its own transaction. Missing reporting checkpoints need a separate pre-writer or migration decision. Seed verification provides one activation prerequisite. [Owner integration tests](../../../tests/Feature/OnboardingOwnerIntegrationTest.php)

`AdoptedPaymentMethodReader` reads current direction and maintenance flags for an adopted method and its stable global catalog code. V4.4 §7 and database/02 §6 govern its storage. Historical transaction consumers retain their original snapshots.
