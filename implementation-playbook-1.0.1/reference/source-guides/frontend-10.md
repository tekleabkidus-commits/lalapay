# Source guide — frontend/10

Baseline version: **1.1.1**. Classification: **NORMATIVE**.

Unmodified source: [docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md](../baseline-2.1.0/docs-engineering/frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md). SHA-256: `69e0317322e786cf836d838fdd48f6d4a8a690c4f589a5300b4aae54b2d773af`.

Primary planning allocation: [U0](../../ui/U00/README.md). Consuming work packages: [E9.06](../../engineering/E09/E9.06/README.md), [E16.06](../../engineering/E16/E16.06/README.md), [U0.01](../../ui/U00/U0.01/README.md), [U0.02](../../ui/U00/U0.02/README.md), [U0.03](../../ui/U00/U0.03/README.md), [U0.04](../../ui/U00/U0.04/README.md), [U1.02](../../ui/U01/U1.02/README.md), [U8.05](../../ui/U08/U8.05/README.md), [U9.01](../../ui/U09/U9.01/README.md), [U9.02](../../ui/U09/U9.02/README.md), [U9.03](../../ui/U09/U9.03/README.md), [U9.04](../../ui/U09/U9.04/README.md), [U9.05](../../ui/U09/U9.05/README.md), [U9.06](../../ui/U09/U9.06/README.md), [U9.07](../../ui/U09/U9.07/README.md), [U16.01](../../ui/U16/U16.01/README.md), [U16.02](../../ui/U16/U16.02/README.md), [U16.03](../../ui/U16/U16.03/README.md), [U16.04](../../ui/U16/U16.04/README.md), [U16.05](../../ui/U16/U16.05/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC079-S001: Document preamble and metadata](#src079-s001)
- [SRC079-S002: FRONTEND 10 — ACCESSIBILITY & RESPONSIVENESS](#src079-s002)
- [SRC079-S003: Baseline a11y and responsive rules baked into the design system](#src079-s003)
- [SRC079-S004: 1. Purpose](#src079-s004)
- [SRC079-S005: 2. Keyboard & focus (normative)](#src079-s005)
- [SRC079-S006: 3. Semantics & ARIA](#src079-s006)
- [SRC079-S007: 4. Forms & errors](#src079-s007)
- [SRC079-S008: 5. Contrast, color, motion](#src079-s008)
- [SRC079-S009: 6. Touch & mobile ergonomics](#src079-s009)
- [SRC079-S010: 7. Responsive strategy (normative)](#src079-s010)
- [SRC079-S011: 8. Localization interplay](#src079-s011)
- [SRC079-S012: 9. Tests / acceptance criteria](#src079-s012)
- [SRC079-S013: 10. Dependencies](#src079-s013)
- [SRC079-S014: 11. New financial surfaces (CHG-0007)](#src079-s014)

<a id="src079-s001"></a>

## SRC079-S001 — Document preamble and metadata

Original source lines 1–9. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

---
doc_id: frontend/10
doc_version: 1.1.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.1.0
---


---

<a id="src079-s002"></a>

## SRC079-S002 — FRONTEND 10 — ACCESSIBILITY & RESPONSIVENESS

Original source lines 10–10. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

# FRONTEND 10 — ACCESSIBILITY & RESPONSIVENESS

---

<a id="src079-s003"></a>

## SRC079-S003 — Baseline a11y and responsive rules baked into the design system

Original source lines 11–17. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## Baseline a11y and responsive rules baked into the design system

**Classification:** NORMATIVE for all four apps; implemented at the design-system layer (`frontend/01 §5`) so compliance is the default, not per-feature effort. Target: WCAG 2.1 AA on staff apps and iframe-checkout; agent portal AA with the mobile-operational patterns below.
**Source requirements:** master prompt §7.13; `frontend/01 §4.6`.

---


---

<a id="src079-s004"></a>

## SRC079-S004 — 1. Purpose

Original source lines 18–21. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 1. Purpose

Make every surface operable by keyboard and assistive tech, legible under real-world conditions (sunlight, cheap screens, shaky networks), and honest in its responsive behavior — with the rules living in the component layer where they can't be forgotten.


---

<a id="src079-s005"></a>

## SRC079-S005 — 2. Keyboard & focus (normative)

Original source lines 22–25. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 2. Keyboard & focus (normative)

Full keyboard operability: every interactive element reachable/actionable (Tab order = visual order; roving tabindex in composite widgets); visible focus indicators always (never `outline: none` without replacement — lint); dialogs/drawers trap focus, restore to invoker on close, Esc closes (except severe-tier DangerousDialog where Esc = cancel explicitly announced); skip-to-content links on staff apps; keyboard shortcuts (if any) discoverable + remappable-later architecture, never overriding AT keys.


---

<a id="src079-s006"></a>

## SRC079-S006 — 3. Semantics & ARIA

Original source lines 26–29. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 3. Semantics & ARIA

Native elements first (button/a/input/select) — ARIA only where composites require (tables with sort state, tabs, comboboxes per APG patterns from the design system); landmark structure per app shell (header/nav/main); status badges carry text, never color-only meaning; live regions: realtime list updates announce politely (debounced summaries — "2 new assignments", not per-event chatter), Manual Refresh outcome announced, form errors `role=alert`; icons decorative-by-default with labeled exceptions.


---

<a id="src079-s007"></a>

## SRC079-S007 — 4. Forms & errors

Original source lines 30–33. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 4. Forms & errors

Every input labeled (visible label; placeholder never a label); required/format hints programmatically associated (`aria-describedby`); error messaging inline + summary block on submit-fail with links to fields; catalog-code error copy (`api/09`) written in plain language per code; the consequence lines in financial dialogs (`frontend/02 §4–5`) are part of the accessible name/description of the confirm control (screen-reader users hear what they're confirming).


---

<a id="src079-s008"></a>

## SRC079-S008 — 5. Contrast, color, motion

Original source lines 34–37. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 5. Contrast, color, motion

AA contrast enforced in design tokens (automated token audit); state colors paired with icons/text; dark-mode tokens same rules; `prefers-reduced-motion` respected globally (spinners→progress text, no essential-info-in-animation — countdowns render numerically); no flashing content.


---

<a id="src079-s009"></a>

## SRC079-S009 — 6. Touch & mobile ergonomics

Original source lines 38–41. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 6. Touch & mobile ergonomics

Touch targets ≥ 44×44px with spacing (token-enforced on interactive primitives); destructive actions never edge-adjacent to primary ones on mobile layouts; swipe gestures always have button equivalents; long lists: virtualized with correct AT row semantics; pull-to-refresh mirrors the Refresh button (same reconciliation, `frontend/06 §4`).


---

<a id="src079-s010"></a>

## SRC079-S010 — 7. Responsive strategy (normative)

Original source lines 42–45. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 7. Responsive strategy (normative)

Token breakpoints (mobile <640 / tablet <1024 / desktop); **content-parity rule:** no capability exists only at one breakpoint — mobile collapses layout (tables→cards, sidebars→tabs/sheets), never removes actions; dialogs→full-screen sheets on mobile; density toggle on staff tables (desktop); iframe fluid within embed constraints (`frontend/05 §6`); orientation tolerated everywhere (no portrait-locking of function).


---

<a id="src079-s011"></a>

## SRC079-S011 — 8. Localization interplay

Original source lines 46–49. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 8. Localization interplay

Layouts tolerate 1.5–2× string expansion; numerals/dates via shared-utils locale formatting (money stays decimal-string sourced); RTL readiness deferred but not precluded (logical CSS properties from day one — cheap now, painful later).


---

<a id="src079-s012"></a>

## SRC079-S012 — 9. Tests / acceptance criteria

Original source lines 50–53. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 9. Tests / acceptance criteria

Design-system: axe-class automation + keyboard-walk tests per component + token contrast audit — release-gating at the package level. Apps: E2E keyboard journeys for the golden paths (deposit confirm, claim, frozen exit dual-flow, checkout deposit) — completable keyboard-only; screen-reader smoke scripts (NVDA/VoiceOver) per release on the financial dialogs; reduced-motion snapshot suite; breakpoint content-parity audit (generated: action inventory per screen equal across breakpoints); touch-target automated audit. Acceptance: zero serious/critical axe findings; parity audit green; the four golden keyboard journeys pass.


---

<a id="src079-s013"></a>

## SRC079-S013 — 10. Dependencies

Original source lines 54–57. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 10. Dependencies

`frontend/01` (design system home), `frontend/02–06`, `qa/10`.


---

<a id="src079-s014"></a>

## SRC079-S014 — 11. New financial surfaces (CHG-0007)

Original source lines 58–60. Mapping: document-level fallback. Review queue: E9.06, E16.06, U0.01, U0.02, U0.03, U0.04, U1.02, U8.05, U9.01, U9.02, U9.03, U9.04, U9.05, U9.06, U9.07, U16.01, U16.02, U16.03, U16.04, U16.05. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

## 11. New financial surfaces (CHG-0007)

Transfer confirmations announce the permitted recipient identity, parent debit and own resulting availability, gross recipient credit, and safe recovery warning as one understandable consequence. Accessible labels must obey the same privacy boundary as visible text: exact child debt, recovery and resulting child balances are available only to the recipient and authorized staff (`frontend/02 §6B`). Write-off confirmation explicitly announces that access and float do not change. OPEN/CLOSING/FINAL, written-off/recovered and NOT_CONFIGURED/zero/stale use words, not color alone. Revision notices are keyboard reachable and link both saved versions. Test these dialogs and notices with keyboard and screen reader, including mobile full-screen sheets; technical preview tokens and lock names never appear in user copy.
