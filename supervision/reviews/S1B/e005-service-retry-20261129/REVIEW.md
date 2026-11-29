# E0.05 service-unavailable response review

Scoped implementation PASS at cb9a13eb46ee368419eb45b995e495bb5bb974d6. Handoff 870428e691d8673b9b1f1e2b77e61eb9c5570b7d changes only the E0.05 execution record. The shared base was 5cc8c2d76ed5a2e57a5a1d9a2a78730765f170eb.

API/02 §7.2 and domains/20 §2.9 require Retry-After on specified transient failures. Those clauses leave the duration to the owning operation. The existing safe error envelope and the separately established 429 profile continue to govern their respective paths. The locked Symfony ServiceUnavailableHttpException accepts a delay or an HTTP date. The 503 projection emits a single supplied nonnegative decimal delay or a calendar-valid canonical IMF-fixdate. Invalid and ambiguous fields are omitted without adding a default or a polling interval. Legacy noncanonical date spellings are outside the admitted header forms.

The reviewer inspected the actual maintenance middleware, thrown HTTP exceptions, normalized raw responses and Laravel's native kernel. All 477 PHP tests passed on PHP 8.3.30 with 4,715 assertions. PHPStan, architecture and source standards passed. Two independent native tests passed 23 assertions. An in-memory maintenance store supplied a numeric retry hint, private template and refresh value. Both JSON and HTML callers received the same safe 503 envelope and retry delay without the refresh value. Removing the hint left the header absent. A framework exception with a valid leap-day HTTP-date preserved its value. The raw response with two competing dates omitted both and withheld unrelated metadata.

The package transports existing response metadata. Reporting admission, financial commands, database execution, provider behavior, production maintenance and service scheduling remain with their respective owners.

All 41 local workflow commands completed on the handoff, with the historical comparison retaining its skip. Verified command-log manifest SHA-256 15d902af9bee48cb4b66b58ea1618866e906ae6f374d467da9689dbf42beca47.

Combined backend bb221adef0c5947b445bc45f1b733018acc537ee retained the exact reviewed E0.05 app directory and exact E0.04 migration tooling directory. Its complete application tree was de4ad8bab100f3ee9f248943dc906f0d93547f16. In an independent checkout, the full PHP suite passed 477 tests with 4,715 assertions and the reviewer cases passed two tests with 23 assertions. All 35 migration tests, four actual migration files and three additional statement-boundary fixtures passed. No database or service deployment was exercised.
