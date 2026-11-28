# S1A-REQ-010 — narrow PHP class identity repair

FIX_RETEST for S1B-E003-009-F01 only.11-member manifest SHA256 58aef833c9740bc7ffebb71e52dd3b6fad642c5109a049c512ef98bdf736fd96. This is a two-application-file overlay on immutable REQ-009 (manifest d37b50773cfd5777e8947bcb558a7fe8e18fa01de53f21cc431f72d5d32f69e1), not a standalone whole app. Unchanged policy is included for convenience; reconstruct the rest from that exact base. All prior requests remain unchanged.

ArchitectureScanner normalizes only the registered PHP class identity comparison to lowercase. SecretAccessPathTest covers canonical/lower/upper aliases for the3 stores and allowed resolver/unrelated-reader controls. Actual architecture suite243/1792 and production scan pass; raw evidence/JUnit and A08 status reconciliation are included. No reference/plane/namespace/path normalization, encryption or runtime behavior changed.

Please retest your exact three casing repros, canonical controls and legitimate resolver/unrelated-reader cases; affected scanner coverage suffices. No combined-pipeline bypass was claimed; PHPStan's existing case check remains. B's final305 encryption evidence is now appended to the handoffs. Source candidate, qualified reviews and SUP-G004-A/B/C remain separate/open, no operational credential/key issuance or full E0 acceptance.
