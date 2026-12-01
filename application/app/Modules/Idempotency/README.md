# Idempotency

`TenantProviderReplayReader` observes a credential-scoped claim and permanent integration-scoped intent binding together in a read-only tenant snapshot. An unexpired matching request hash can show an in-flight claim or a stored response status. A different hash records a mismatch. Expiry and credential rotation can remove the response-cache match while the resource binding persists. Returning a cached body, taking a new claim and executing a financial operation require their respective owners.

For resource creation, `reviewResourceCreation` checks the requested resource type/identity against the permanent binding before classifying cache evidence. A successful cached status without its permanent resource requires investigation. A resource already bound after response loss supports recovery of that resource, including after cache expiry or credential rotation.
