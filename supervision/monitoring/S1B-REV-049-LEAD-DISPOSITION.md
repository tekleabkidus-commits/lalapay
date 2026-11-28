# Lead disposition: S1B-REV-049

10 September 2026. REPAIR REQUIRED. SCN049-F01 and SCN049-F02 remain OPEN, priority P2. The lead accepts the independent findings and provenance review; checkpoint049 itself is not accepted. Accepted048 and DBP047-F01 CLOSED_SCOPED_048 remain unchanged.

The lead read the full report and verified all354 evidence entries plus the exact report. Report SHA256: 8239fe3d8287a043982c70c8d9f571ef36b5636006b3919cb867d5dea86cc8b4. Evidence seal SHA256: 930773c9859013e053ada907402517b93ffd5ae5c780e6242693a2640c26de85. Verification: [S1B-REV-049-identity.json](S1B-REV-049-identity.json).

F01: the pinned scanner can load target-local native ignore files despite the explicit controlled ignore flag. B reproduced suppressed findings in directory, Git-history and stdin-diff scans. Repair the native-ignore boundary and prove actual detection with the pinned executable, without deleting project files or weakening rules.

F02: valid stdin findings have an empty File field; preserve their truthful stream location using caller-known context while retaining strict file-source checks. Negative controls must require the expected native detection and actual safe finding evidence. A parser or infrastructure failure cannot stand in for successful detection. The existing gate's fail-closed behavior does not make the lost evidence or false control claim correct.

Preserve original049, the three independent defect failures, all four author nonzero captures, preparation-race history and the distinction between the earlier integrated823-input run and five later changed paths. The integrated six available lanes and373/3917 configured tests do not supply the missing gates or final-byte acceptance. All source/qualified/PG/security/remote/artifact/health/deployment requirements remain open.

A has acknowledged both findings and is preparing one immutable repair package. Reconcile the complete B report and this disposition once in the next substantive all15 append; no acknowledgment-only package or unchanged broad suite. Independent retest and lead verification are required before either finding closes.
