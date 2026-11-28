# Preserved reviewer-script failure

Record S2B-EVIDENCE-FAILED-001. Command `python supervision/reviews/S2B/verify_review_evidence.py`, first attempt during 2026-09-09 local source review, returned exit 1:

```text
File "supervision/reviews/S2B/verify_review_evidence.py", line 27
KeyError: 'RELEASE-REVIEW.md'
```

The input source-coverage manifest includes the release packaging companion `RELEASE-REVIEW.md`, which the root canonical live-document manifest explicitly excludes. The reviewer script incorrectly assumed every path under the frozen source root was one of its live document entries. This failure occurred before supplemental copies or final verification-result output. It tested the review script, not application behavior or source conformance.

Saved failing script: `verify_review_evidence.attempt-1.py.txt`. Correction: still verify the file against the source-coverage recorded hash, but compare with canonical live-document SHA256 only when that document is in the canonical manifest. Count only actually compared canonical documents. The corrected rerun writes a separate `EVIDENCE-VERIFICATION-001.json`; this failure remains preserved.
