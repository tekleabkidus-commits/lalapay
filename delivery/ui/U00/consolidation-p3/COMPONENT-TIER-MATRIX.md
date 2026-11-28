# U0.02 component, tier and qualification matrix

Generated 2026-09-11T22:56:48.251283+00:00. Bounded local index; no owner or production acceptance.

| Component | Category | Caller authority | Local states/evidence | Dangerous tier |
| --- | --- | --- | --- | --- |
| Button | control | local caller action | enabled, disabled; example: agent-portal/App.tsx | none |
| Field | field | local caller draft | ready, error, required; example: agent-portal/App.tsx | none |
| AmountField | field | local caller decimal text | empty, invalid, valid; example: agent-portal/DepositExamples.tsx | none |
| ChoiceField | field | local caller selection | selected, disabled; example: agent-portal/FoundationInputs.tsx | none |
| StatusBadge | status | caller-supplied status | neutral, positive, warning, danger; example: agent-portal/App.tsx | none |
| Notice | feedback | caller-supplied explanation | neutral, warning, danger; example: saas-admin/App.tsx | none |
| Skeleton | loading | caller loading projection | loading; example: iframe-checkout/App.tsx | none |
| Metric | projection | caller value and availability | AVAILABLE, STALE, NOT_CONFIGURED, UNAVAILABLE; example: saas-admin/App.tsx | none |
| ErrorSummary | feedback | caller field/error mapping | alert, linked-field; example: agent-portal/LifecyclePanel.tsx | none |
| Tabs | navigation | caller local tab IDs | selected, empty, keyboard-wrap; example: agent-portal/App.tsx | none |
| Timeline | status | caller ordered entries | ordered, empty; example: backoffice/App.tsx | none |
| ResponsiveTable | collection | caller rows and columns | table, card-label; example: backoffice/App.tsx | none |
| Drawer | dialog | caller local review | closed, open, focus-return; example: agent-portal/ProofExample.tsx | standard |
| DangerousDialog | dialog | caller reviewed identity and authority | cancel-first, affirmation, busy, severe; example: backoffice/FrozenReviewExamples.tsx | standard/severe |
| MaskedValue | protected-display | caller masked/revealed value | masked, revealed, disabled; example: agent-portal/RevealExample.tsx | none |
| UploadRow | file-state | caller file state only | UPLOADING, SCAN_PENDING, CLEAN, REJECTED; example: agent-portal/ProofExample.tsx | none |
| RevisionNotice | revision | caller immutable revision choice | current, newer, explicit-select; example: agent-portal/App.tsx | none |
| AppFrame | shell | app-owned realm presentation | nav, environment, skip-link; example: all app App.tsx | none |
| SearchableCombobox | restricted-choice | caller supplied options | loading, no-results, disabled, keyboard; example: agent-portal/FoundationInputs.tsx | none |
| VirtualizedTable | collection | caller retained window | ready, loading, error, stale, paged, scrolling; example: agent-portal/CollectionExample.tsx | none |
| TypedConfirmationDialog | dialog | caller exact challenge and gates | typed-mismatch, affirmed, severe; example: backoffice/ConfirmationExamples.tsx | typed/severe |


## Targeted qualification checks

| Check | Result |
| --- | --- |
| all21Exports | PASS |
| target44Token | PASS |
| focusVisible | PASS |
| reducedMotion | PASS |
| responsiveBreakpoints | PASS |
| errorSummaryLinkedAlert | PASS |
| refreshAnnouncement | PASS |
| submitErrorLinkedSummary | PASS |
| expandedTwoXCopy | PASS |
| keyboardTabs | PASS |
| keyboardDialogs | PASS |
| keyboardCombobox | PASS |
| keyboardCollection | PASS |
| noSensitiveBoundaryTokens | PASS |

Manual screen-reader, physical-device, language-owner, backend/Auth/Files/MFA/provider, deployed and production release qualification remain open. Dangerous tiers are presentation fixtures only; caller authority and real server authorization remain external contracts.
