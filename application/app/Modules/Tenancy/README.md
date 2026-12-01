# Tenancy

The read repositories resolve the current tenant through the Kernel execution binding. The profile exposes its registered operating currency. Wire-money parsing also checks the enabled catalog row and delegates exact parsing to the shared Money type.

Transaction settings bind to an explicit instant and carry their immutable version, timezone and effective interval. Stored day-window observations validate local labels, contiguous bounds and half-open membership. Lifecycle predicates describe the four persisted states. Activation and offboarding reviews enumerate outstanding checks from owner-supplied observations.

The module has no operational entry point for tenant provisioning, settings changes or lifecycle commands. The [SQLite read tests](../../../tests/Feature/TenancyDomainReadTest.php) and [lifecycle tests](../../../tests/Feature/TenantLifecycleReadinessTest.php) exercise the offline contracts.

`TenantSeedVerificationReader` calls the available seed owners on one tenant-bound, read-only primary snapshot. Its seven groups follow domains/01 §3. An absent owner check leaves its group unverified. Only an explicit absence observation identifies missing work for a later provisioning retry. A verified seed report supplies one input to activation readiness. The offline composition in `App\Providers\OfflineTenantOnboardingServiceProvider` supplies the WithdrawalReasons owner for domains/11 §7 and both addenda. The six other owners remain unverified until supplied, including the reporting bootstrap contract in domains/20 §2.9.

`AdoptedPaymentMethodReader` reads the current tenant method and its stable global catalog code as defined in V4.4 §7 and database/02 §6. The flags describe current tenant configuration. Historical transaction consumers retain their original snapshots. [Onboarding and method tests](../../../tests/Feature/OfflineTenantOnboardingTest.php)
