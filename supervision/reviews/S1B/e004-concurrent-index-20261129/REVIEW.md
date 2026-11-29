# E0.04 concurrent index migration review

The offline linter at 6d32c52ce8b2040276732636d7febb286262bd1c passed scoped review. Handoff 8d661af5cdaced2f9d0cd45c418b56a14e89bc84 differs only in E0.04 execution evidence.

Database/11 §4 requires a nontransactional, retry-safe migration for a concurrent PostgreSQL index. The committed Laravel migration wrapper passes the entire SQL companion once to DB::unprepared. The locked framework's Connection::unprepared calls PDO::exec. The PHP 8.3.30 pdo_pgsql driver passes that string to PQexec. PostgreSQL 17's simple-query protocol places multiple nonempty statements in one implicit transaction unless explicit transaction control applies. The supported companion grammar excludes explicit transaction control. Setting the Laravel wrapper's withinTransaction flag to false cannot repair such a compound message.

All 35 migration tests passed. The migration CLI reported zero errors for the four actual Foundation migration files. Three additional parser cases used a UNIQUE concurrent partial index with an escaped quote and semicolon inside the predicate's text literal, nested comments, and empty statements. The standalone index passed. An ordinary second SQL statement before or after it produced MIG004. The reviewer inspected the pinned PostgreSQL REL_17_12 protocol source and PHP php-8.3.30 pgsql_handle_doer alongside the installed Laravel source. All tests ran offline with synthetic SQL text. No database connection, migration, recovery exercise or deployment ran.

All 41 local workflow commands completed on the handoff. The original historical comparison retained its skip. The reviewer verified the receipt manifest with SHA-256 3fd882f3836d1b90f1f9188d21c4f9a23b90d2c8d9d95821d90be69e05ecfb53.
