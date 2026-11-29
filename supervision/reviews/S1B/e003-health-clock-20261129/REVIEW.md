# E0.03 health observation timestamp review

Code 55d5fba71f7528f9a3b51d9a40557c13c2a3093d passed scoped review from 58a843f1c00ff0b4a0c30070ed32a3f50e8575a8. The E0.03 handoff is ac8e85aad6430928e56628394f6558bd2b36e67e.

API/01 §4 requires ISO-8601 timestamps in UTC. SystemClock already returns UTC. Clock's interface permits another DateTimeImmutable timezone. The change converts the one sampled instant to UTC in HealthQueryHandler and keeps the existing seconds precision and +00:00 wire representation. The boot observation carries its existing correlation and status fields.

The reviewer reproduced the incorrect offset on the baseline with a fractional-second clock in Asia/Kathmandu just after midnight on March 1 of a leap year. On the corrected revision, the same instant appeared on February 29 UTC and the immutable clock retained its original local date, offset and microseconds. A second test exercised the actual controller on a test-only authorized route with the normal configured SystemClock. The public operational route retained its existing access denial. Two independent tests passed with 12 assertions. All 478 tests with 4,716 assertions passed on PHP 8.3.30, as did PHPStan, architecture and source standards. Database, Redis readiness, staging health and deployment were outside the run.

All 41 local workflow commands passed on the E0.03 handoff. The historical comparison retained its skip. Verified command-log manifest SHA-256 46db4f1f0582444c5cafc790abcbb4e4263d6d3f75770f8543cab5904634b5c0.
