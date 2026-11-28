# LalaPay3.0.0 candidate revision r2 — NOT ADOPTED

Read RELEASE-REVIEW.md and security/09 §§1–2/7–13. This complete candidate package is derived from the supplied2.1.0 source, which remains unchanged and active. Playbook and Stage Kit1.0.1 are unaffected. No credential/key issuance or test-execution approval is granted by this package.

Root docs-manifest.json is the160-live-file candidate inventory. PACKAGE-CONTENTS-SHA256.csv independently covers every package member except itself. Archive files retain exact historical bytes. OWNER-DIFF.patch, PREDECESSOR-SHA256.json, SECTION-MAP-REVIEW.json and FIXTURE-CONTRACT.json are review companions, excluded from the live count. VERIFICATION-RESULTS.json names actual checks and pending gates; the external final report binds final package hashes. Qualified review/adoption, actual fixture tests and hosted qualification remain separately pending.


## Candidate r3 review checkpoint

Revision r2 is retained unchanged. This revision repairs S1B-SRC-014-F01: one persistent channel supports repeated independently authorized exchanges, while three native lease consumers use sealed internal launch grants and separate compatible process profiles. See security/09 §9.3, the updated contract projection and CANDIDATE-R3-DIFF.patch. The complete baseline-to-r3 owner diff remains OWNER-DIFF.patch. All source adoption, qualified review and actual runtime gates remain OPEN. Earlier revision notes describe preserved history; current identities are in this package inventory.
