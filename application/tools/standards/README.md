# E0.02 standards supplement

Integrated from the isolated proposal at Temp/lalapay-standards-6f6b04b35ef0452c8169c13abdb2e84f. Original proposal, test output and hashes remain there. Application integration is independently retested in evidence/e0/resumed/commands; this checker does not change frozen source documents.

Files:
- StandardsScanner.php: AST-only production standards checker, namespace LalaPay\Standards.
- check.php: standalone CLI taking the application root as its first argument.
- ../../tests/Architecture/StandardsScannerTest.php: named source-rule positive/negative fixtures using Composer autoload.

Source scope:
- implementation/03 DS-B24: initial strict_types=1 across production PHP.
- DS-B3 and backend/02 sections 3–4: explicit guarded=['*'] locally/in an indexed application base, no nonempty fillable, known guard weakening, raw request->all() into model construction or mass-assignment sinks.
- DS-B9 and backend/11 section 4: no native float, nullable float or float unions in Money/Rate/Percent signatures; includes native properties/promoted properties.
- DS-B17 and backend/02 section 7: recognized raw SQL calls live in module Infrastructure/Repositories or Kernel/Financial. SQL arguments are literal strings or locally resolved literal aliases/class constants. Concatenated/interpolated/unknown SQL is rejected. Named SQL arguments are supported.

Production scan scope is app/config/routes/bootstrap/public plus artisan. It excludes vendor, tests, symlinks and the exact generated bootstrap/cache tree. Source files are parsed and never executed. DatabaseManager service registration, connection configuration and transaction callback dispatch alone are not raw SQL. The checker adds no financial transaction callback/module whitelist.

Limits:
- This supplements the existing architecture checker and PHPStan; it is not whole-program proof or the complete standards suite.
- Native types, indexed class inheritance and bounded local variable tracking are supported. Dynamic dispatch, PHPDoc-only receivers, reflection, trait-defined guard posture, user-defined forwarding and interprocedural effects require review.
- Nullable/single-reference union receiver types are handled; ambiguous unions of distinct receiver classes require review.
- Literal SQL is a conservative safe syntax gate. This is not a full SQL parser, placeholder/binding count validator, permissions check or complete injection proof.
- Flow tracking is conservative and bounded; it does not solve arbitrary loops, aliasing, closure mutation or exception-sensitive data flow.
- Compound assignments and increment/decrement of recognized locals or this-properties invalidate earlier SQL literal state. A subsequent explicit safe literal assignment may restore it. This closes S1B-E002-SEM-003-F03 without claiming nonlocal dataflow analysis.
- Explicit DTO-to-attribute assignment is allowed. forceFill/forceCreate are model input sinks for detecting raw request data; their names alone are not blanket-banned. Global unguarding is rejected; unguard(false) is allowed.
- The source-defined protected schema, financial closure purity, table ownership and transaction module rules remain with their existing owners/checkers.

Run `composer standards` and `composer test` from application/. CI integration is owned by E0.06 and remains pending the actual pipeline checkpoint. The checker and fixtures provide bounded standards enforcement; repository conventions and tests do not prove actual PostgreSQL permissions or isolation.
