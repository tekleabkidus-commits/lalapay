# E0.05 independent review of early HTTP correlation

**PASS_SCOPED** for implementation `e26a3a844f3c037ad5eaf6ee845fc9553bd2404a` on base `2eb66f819d3c58ececb44e68c770413c2a627190`. The base allowed an early request copy and the eventual HTTP response to acquire separate minted tracking IDs within one kernel execution. This split a single request across two diagnostic histories.

The HTTP contract accepts or mints one edge ID and echoes it (api/01 §4, SRC007-U0013). Backend/01 (SRC017-U0057) and infrastructure/08 §§1–2 (SRC095-U0007 and SRC095-U0009) require propagation through the execution context and structured logging. The independently generated base E0.05 candidate packet identified 38 documents, 6,623 candidate units, 25 acceptance IDs and four prerequisite nodes. The implementation revision had the same source owners. Its SQLite index was rebuilt at the reviewed revision.

The registered HTTP kernel enters RequestCorrelationScope before Laravel publishes the request in the container. The repair assigns the typed ID at that boundary, using the existing header policy. Subsequent calls to the middleware, problem mapper and logger obtain the same value. Symfony's ordinary request copies retain the typed value. The existing release path still finishes the shared scope, and a new kernel execution clears the old tracking attributes.

The [independent probe](EarlyCorrelationReviewTest.php) prepends native Laravel middleware, duplicates the request twice before the application middleware runs, logs through the registered logger with the copy bound, restores the original binding and compares the event with the resulting problem response header. Three cases failed on the base, with the missing, short and multi-value header each producing different IDs. A valid single header passed. All four cases passed on the repaired revision with 21 assertions, including retained-copy termination, a fresh edge on re-entry and absence of the old binding afterward.

From `application/`, the reviewer ran the following on PHP 8.4.27 with Composer 2.11.3 and the existing lock. GitHub codeload supplied archives at the locked commit references.

- `php vendor/bin/phpunit ../supervision/reviews/S1B/e005-early-http-correlation/EarlyCorrelationReviewTest.php` passed four cases and 21 assertions.
- `php vendor/bin/phpunit` passed 574 tests and 5,286 assertions.
- `php vendor/bin/phpstan analyse --memory-limit=1G --no-progress` reported zero errors.
- `php tools/architecture/check.php` and `php tools/standards/check.php .` reported zero violations.

This disposition covers local HTTP request correlation and lifecycle regression. Job and scheduled-run propagation, hosted telemetry delivery, infrastructure qualification, database execution and stage acceptance retain their existing gates.
