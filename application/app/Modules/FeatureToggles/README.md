# FeatureToggles

The FeatureGate read contract resolves the eleven catalog keys for a bound tenant or agent. The repository combines the platform boundary, persisted tenant setting and applicable agent allowance in one primary-connection query. A caller-supplied dependency adapter provides current facts for the operation. Catalog defaults apply at provisioning.

Production dependency adapters, protected configuration changes, authenticated bootstrap projections and persistence qualification are open. The [feature gate tests](../../../tests/Feature/FeatureGateReadTest.php) exercise all eleven keys against SQLite.
