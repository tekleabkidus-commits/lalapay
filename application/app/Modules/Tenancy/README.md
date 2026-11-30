# Tenancy

The read repositories resolve the current tenant through the Kernel execution binding. The profile exposes its registered operating currency. Wire-money parsing also checks the enabled catalog row and delegates exact parsing to the shared Money type.

Transaction settings bind to an explicit instant and carry their immutable version, timezone and effective interval. Stored day-window observations validate local labels, contiguous bounds and half-open membership. Lifecycle predicates describe the four persisted states. Activation and offboarding reviews enumerate outstanding checks from owner-supplied observations.

The module has no operational entry point for tenant provisioning, settings changes or lifecycle commands. The [SQLite read tests](../../../tests/Feature/TenancyDomainReadTest.php) and [lifecycle tests](../../../tests/Feature/TenantLifecycleReadinessTest.php) exercise the offline contracts.
