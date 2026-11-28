# U0.02 source preparation — components and review surfaces

Record S2A-U002-DESIGN-001, 2026-09-08 UTC. Planning 1.0.0, source 2.1.0. The first implementation replaces an absent frontend directory with a local component system. This is a review surface, not an authenticated product deployment.

## Governing requirements and design choices

frontend/01 §2/4/5, frontend/02 §4/6A/6B/6C, frontend/03 §6B, frontend/08 §10, frontend/09 §2/6/7 and frontend/10 §2–11 govern behavior. See the checkpoint source manifest for exact bytes. S2B's [source checklist](../../../../supervision/reviews/S2B/S2B-SRC-001.md) is advice pending implementation review.

S2A-DESIGN-001: light-only navy/teal palette, neutral canvas, text status labels, 8px spacing basis, 12px cards, system font stack and no remote fonts. These are reversible visual choices, not business rules. Dark mode is not shipped. Logical CSS and the owning 640/1024 breakpoints are used. Buttons, fields and checkboxes have 44px minimum targets; mobile dialogs fill the viewport. Tables preserve their values/actions as labeled cards. Staff density changes spacing only on desktop.

S2A-DESIGN-002: native input/select/dialog semantics are the foundation. The select is a native single-choice control; a searchable combobox remains unimplemented. Tabs use roving focus, dialogs use explicit Tab/Shift+Tab containment plus native modal semantics, and severe dialogs announce Escape as cancellation and block Enter. The initial browser experiment exposed missing wrap-to-first focus; S2A-FIX-003 added explicit wrapping without weakening the test.

## Field, action and projection contract

| Component / screen | Actual fields and provenance | Actions / authority | State and evidence disposition |
|---|---|---|---|
| U0.02-SC01 component library, agent local entry | Token values are S2A-DESIGN-001; amount is decimal text; method is labeled fixture; file row has name/upload/scan state | Format check is local syntax only; no financial scale/eligibility calculation; select changes local review mode | Implemented synthetic form, hints, inline error and linked summary; exact production requiredness/DTO remains api/04 + E2 gap |
| AmountField / money formatter | Source decimal string + explicit currency, frontend/01 §4 and spec §30.10 | No amount arithmetic, rounding, conversion or parsed-back value | Long exact integer/fraction, negative, zero and null unit tests; source currency-scale validation remains API contract |
| StatusBadge / Timeline | Explicit strings for owner publication, funding and debt dispositions | Display only; no invented combined state machine | Open/Closing/Final, Written off/Recovered, Submitted/Under review shown separately |
| Metric | label, decimal-or-null, currency, availability, basis, optional as-of | Supplied projection only; unknown never zero | Available zero, Stale and Not configured/Unavailable fixtures; no real operational/commercial source |
| MaskedValue | Server-masked input only; no hidden full secret | Reveal disabled until server permission and audit contract | No live reveal, clipboard, PII or secure download |
| UploadRow | Synthetic name plus UPLOADING/SCAN_PENDING/CLEAN/REJECTED view state | No file picker, upload or preview request | Funding upload-complete/scan-pending distinction visible; live workflow-specific Files gate remains E2 |
| RevisionNotice | Current/new revision labels supplied by fixture | Separate keyboard buttons select saved view; no automatic replacement | Old displayed revision remains until explicit selection; domain artifact pagination is pure fixture standard only |
| ResponsiveTable / Tabs / Drawer | Supplied captions/columns/cell text; labeled tab groups and drawer description | Local navigation and close only | Table-card parity, tab arrows, modal containment and restoration; large-list virtualization/server pagination not implemented |
| U0.02-SC02 financial dialog gallery, agent local entry | Source exact-confirm consequence, sample 1000.00 ETB, masked player and bank method; checkbox | Acknowledgment closes a local review, never sends a payment | Cancel-first focus, disabled-until-affirmed, confirm description, no financial success claim |
| Severe gallery, backoffice local entry | frontend/03 §6B write-off effect: no recovered money, no float, no automatic unblock | Review affirmation only; no permission code inferred and no approval produced | Explicit affirmation; no Enter submit; policy/MFA/maker-checker integration remains disabled |

All sample financial values are synthetic developer fixtures. They are not fetched account values. Correlation detail is confined to the interaction gallery's support disclosure. No tokens, keys, private impact hashes or lock names appear in product consequence copy.

## State/action/error coverage and remaining work

The component review includes loading, real empty fixture, format error, safe unavailable record, permission-removed explanation, stale/API-loss explanation and restoration to ready. Financial actions in these modes remain disabled. The data-state selector itself does not establish authenticated cache behavior; separate AuthorityStore tests cover actual in-memory purge and old-reply rejection. Every production screen in U0.01 remains a planning record rather than an implemented route.

U0.02-AC01 token and axe checks, AC02 dialog semantics, and AC03/05 narrow/expanded/reduced-motion evidence are linked from the parent execution record. Manual screen-reader observation, all owner-specific dangerous dialog tiers, custom searchable combobox, virtualization, full translation packs, print/reveal runtime and the full supported browser/PWA matrix remain NOT_RUN or incomplete. The keyed translator utility exists; much of the provisional gallery copy is still literal and must migrate to keys before integration. No claim of complete localization is made.

Next action: S2B reviews the exact immutable snapshot. Repair confirmed issues; then complete remaining primitive/translation/coverage work without inventing permissions, source projections or live APIs.


## REQ003 reusable confirmation and target contract — 2026-09-09T01:53:51.787065+00:00

S2B-UI-001 F01/F02 were confirmed and locally repaired. ErrorSummary links are flex targets with token min width/height; native summary retains its disclosure semantics with token minimum dimensions. The audit now includes anchors/disclosures and validation states.

DangerousDialog requires a stable `reviewedContextId`. Callers must replace it whenever the reviewed intent, preview, amount, recipient, authority or material consequences change, including a worse consequence. They must retain it for an ordinary render of identical facts. The component keys its reviewed instance by this ID, so replaced context synchronously discards checkbox state and reopens with Cancel focused. Closing also clears consent. Do not use a freshly allocated ReactNode, put secrets in this identity, or treat the local identity as authorization. Production intent/preview/version mapping remains with the owning adapter contract. Current two app examples have fixed synthetic facts and fixed fixture IDs; the isolated test harness exercises changing facts. See repair-003/EXECUTION.md for exact failing and passing evidence; B retest remains pending.


## REQ005 searchable choice

Shared SearchableCombobox adds a nineteenth primitive/composite export (including AppFrame as counted previously). It is a caller-localized restricted-choice search with keyboard/pointer/accessibility fixtures; see preparation-005/COMPONENT-CONTRACT.md. The native ChoiceField remains for small select controls. Full option rendering is not large-list virtualization. All legacy text/key migration and manual device/AT gates remain open. S2B F01/F02 are independently closed at003; the new005component review is pending.


## REQ007 large collection

VirtualizedTable adds the twentieth counted export including AppFrame. Caller-owned contiguous retained windows, measured table/card rows, known/unknown totals, focused-row retention, paging and keyboard jump have local45browser/26unit plus build/audit evidence. See preparation-007/COMPONENT-CONTRACT.md and SOURCE-CONTRACT.json. Backend filtering/sorting/pagination/cache and AT/device qualification remain open. S2B-UI-005-F01 is independently closed at006;007 review is pending. Full legacy key migration and remaining dialog/state examples remain incomplete.

## REQ030 shared review copy identity

The current shared interactive count is21 including TypedConfirmationDialog; DocumentTitle is a nonvisual helper. Earlier missing-combobox/virtualization/literal-copy statements above retain their checkpoint-time meaning. Later execution records carry their changes and independent dispositions.

DangerousDialog now also keys its own resolved title, audit notice, cancel/confirm labels, severe tier and applicable severe keyboard guidance. Changes and default restoration clear checkbox consent and focus Cancel; equal values, unused outside copy and busy/disabled changes alone preserve the unchanged review. Parent-owned form drafts survive. Callers still supply stable reviewedContextId for domain facts/authority/consequences and editableContextId for local input; ReactNode identity and edited consequence strings must not force editor remounts. Typed matching text remains parent-owned and can stay intact when only the title changes, but fresh checkbox affirmation is required.

Eight local regressions failed on original first-change consent retention, then passed with corrected local shared-package resolution. The first nominal fixed run accidentally resolved the unchanged live package, so its8failures are preserved as a tooling limitation, not evidence that the patch was exercised. Full canonical checks and independent030review remain separate outcomes in preparation-030 and execution records. No new visual direction, primitive, financial policy, permission or production API is introduced.
