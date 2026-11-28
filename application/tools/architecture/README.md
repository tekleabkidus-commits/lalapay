# E0.02 architecture checker

Integrated application gate, independently reviewed in immutable checkpoints. Test and scan success is not application deployment or full E0 acceptance.

Intended application paths:

- tools/architecture/ArchitectureScanner.php
- tools/architecture/policy.php
- tools/architecture/check.php
- tests/Architecture/ArchitectureScannerTest.php

Dependencies: PHP 8.3, nikic/php-parser 5, PHPUnit 12. The checker uses ParserFactory and NameResolver; it never evaluates source files. It needs Composer dev dependencies when run in CI.

Run from the application root after importing:

```text
php vendor/phpunit/phpunit/phpunit --no-configuration --do-not-cache-result --bootstrap vendor/autoload.php tests/Architecture/ArchitectureScannerTest.php
php tools/architecture/check.php .
```

The CLI emits JSON and exits 0 for no diagnostics, 1 for violations, and 2 when it could not complete. The optional second CLI argument is an explicit Composer autoload path. inspectRoot(root) reads only PHP in app, config and routes, skips symlinks, and excludes tests/vendor/storage. inspectSource(relativePath, source) checks individual negative fixtures without writing them into production code. It returns rule/file/line/message records, sorted and deduplicated.

## Policy provenance

policy.php pins ten frozen 2.1.0 source files by SHA256. Pins identify the reviewed inputs; this scanner does not replace the baseline-manifest validator. The 36 canonical modules combine backend/01 section 4 with backend/02's additions. implementation/02 section 3 governs strict lower layers and the three same-layer edges. Audit uses that source's explicit universal write-only API exception. Cross-module references use Application/Contracts. Application-level app/Providers composition wiring may reference module policy/implementation classes; this structural exception does not apply to module callers or Kernel/Support. Same-module Http/Domain infrastructure coupling remains prohibited.

Money placement follows backend/11 section 4 and the recorded source-gap decision: app/Kernel/Shared/Money. SupportLookup is not invented. ProviderReversals-to-Deposits/Withdrawals/Fraud remains denied pending owner reconciliation.

Exact financial table spellings include routing_exposures, float_holds, float_funding_requests. Feature ownership covers feature_catalog, platform_feature_boundaries, tenant_features, tenant_features_history and agent_feature_allowances. FloatControl's source-defined projection is rpt_tenant_float_control_daily. The external_transaction_refs physical owner is clear in database/03, but backend/01 does not establish one unambiguous module API owner; its direct module access has a @contract_required entry instead of inventing that owner.

The table ownership register is a reviewed starter register, not the full future database implementation. Unregistered direct table access now fails closed; each owning migration must extend/check the register against source requirements. No blanket foreign financial-source read exception is enabled for Reporting/Reconciliation: their source exception is for explicit owner-published read-model/view bindings. The illustrative rpt_deposit_summary and rpt_withdrawal_summary names have explicit test-only owner bindings; they do not establish product tables or production permissions.

## Enforced direct rule families

Unknown/mismatched module identities; upward and unapproved same-layer edges; non-contract cross-module imports/references; Http/Domain-to-Infrastructure and Domain-to-Http coupling; controller database/provider/network calls; read-side financial source writes; non-FloatLedger ledger writes; observer and queued-listener writes; env() outside config; BCMath outside the Money kernel; network/Redis/queue/dispatch/event calls within recognized transaction callbacks; direct feature evaluation outside FeatureToggles; foreign table access; Eloquent placement; malformed PHP.

Name resolution covers aliases, grouped imports, fully qualified classes and imported functions. Local receiver inference covers parameter/property types, promoted properties, constructor assignments, simple variable assignments, query-builder chains, declared Eloquent table properties, inline/arrow transaction callbacks and callbacks assigned to local variables. Purity enforcement does not copy the older literal module whitelist: pure Limits, eligibility, approval and provider-inbox DB guard APIs remain allowed subject to normal module edges. Provider execution methods and actual HTTP clients remain forbidden inside recognized callbacks. Static SQL is lexically normalized before keyword/ownership inspection, including leading/line/nested comments and quoted/dollar literals. Literal string contents do not become table/write tokens. Table-bearing ordinary/where/left/right/cross joins and inspectable subquery/lateral variants receive the same ownership checks, including named arguments. Dynamic/unregistered tables or uninspectable standalone/subquery SQL fail closed. Complex SQL/CTE/macro forms may require explicit checker support and reviewed ownership bindings; this remains a conservative lexical gate, not a complete SQL parser.

## Limits and integration gates

This is a syntax-level gate, not a whole-program dataflow or financial-correctness proof. It does not prove behavior behind arbitrary service methods, dynamic container lookup, reflection/eval, runtime macros, union-typed/untyped receivers, dynamically assembled callables, or nonlocal callback variables. Architecture review, runtime boundary tests and restricted database identities remain required. Parser findings must not be described as complete closure-purity or financial correctness evidence.

It does not implement directory/scaffold completeness, route-to-guard registration parity, strict-types coverage, DTO immutability, mass-assignment configuration, SQL-binding analysis, SecretResolver single-path checks, database grants or migration safety. Those are separate foundation checks owned by the application implementation. It does not require all 36 empty module directories merely to scan an isolated fixture.

Current E0.03 adds a bounded secret-access-path rule for the three registered SecretStore types: only SecretResolver may invoke read in application code. This supersedes the absence of that narrow rule in the previous paragraph. It is not complete SDK/dynamic-dispatch coverage; every new store/SDK adapter requires extension and independent tests before use.

The root task authorized a read-only scan of C:/Users/Kidus/Documents/ChatGPT/Lapay/application. It initially exposed a composition-root false positive for AppServiceProvider policy wiring. After adding a structural composition rule with positive/negative fixtures, the application scan returned zero diagnostics. No application files changed. No external service call, deployment, provider integration or financial test was executed. PHPUnit evidence describes the scanner fixture suite only. Root owns integration, re-scanning its final revision, any resulting repairs, revision binding and overall gate status.
