---
doc_id: frontend/10
doc_version: 1.1.1
status: NORMATIVE
changed_on: 2026-09-06
change_ref: CHG-0008
supersedes: 1.1.0
---

# FRONTEND 10 — ACCESSIBILITY & RESPONSIVENESS
## Baseline a11y and responsive rules baked into the design system

**Classification:** NORMATIVE for all four apps; implemented at the design-system layer (`frontend/01 §5`) so compliance is the default, not per-feature effort. Target: WCAG 2.1 AA on staff apps and iframe-checkout; agent portal AA with the mobile-operational patterns below.
**Source requirements:** master prompt §7.13; `frontend/01 §4.6`.

---

## 1. Purpose

Make every surface operable by keyboard and assistive tech, legible under real-world conditions (sunlight, cheap screens, shaky networks), and honest in its responsive behavior — with the rules living in the component layer where they can't be forgotten.

## 2. Keyboard & focus (normative)

Full keyboard operability: every interactive element reachable/actionable (Tab order = visual order; roving tabindex in composite widgets); visible focus indicators always (never `outline: none` without replacement — lint); dialogs/drawers trap focus, restore to invoker on close, Esc closes (except severe-tier DangerousDialog where Esc = cancel explicitly announced); skip-to-content links on staff apps; keyboard shortcuts (if any) discoverable + remappable-later architecture, never overriding AT keys.

## 3. Semantics & ARIA

Native elements first (button/a/input/select) — ARIA only where composites require (tables with sort state, tabs, comboboxes per APG patterns from the design system); landmark structure per app shell (header/nav/main); status badges carry text, never color-only meaning; live regions: realtime list updates announce politely (debounced summaries — "2 new assignments", not per-event chatter), Manual Refresh outcome announced, form errors `role=alert`; icons decorative-by-default with labeled exceptions.

## 4. Forms & errors

Every input labeled (visible label; placeholder never a label); required/format hints programmatically associated (`aria-describedby`); error messaging inline + summary block on submit-fail with links to fields; catalog-code error copy (`api/09`) written in plain language per code; the consequence lines in financial dialogs (`frontend/02 §4–5`) are part of the accessible name/description of the confirm control (screen-reader users hear what they're confirming).

## 5. Contrast, color, motion

AA contrast enforced in design tokens (automated token audit); state colors paired with icons/text; dark-mode tokens same rules; `prefers-reduced-motion` respected globally (spinners→progress text, no essential-info-in-animation — countdowns render numerically); no flashing content.

## 6. Touch & mobile ergonomics

Touch targets ≥ 44×44px with spacing (token-enforced on interactive primitives); destructive actions never edge-adjacent to primary ones on mobile layouts; swipe gestures always have button equivalents; long lists: virtualized with correct AT row semantics; pull-to-refresh mirrors the Refresh button (same reconciliation, `frontend/06 §4`).

## 7. Responsive strategy (normative)

Token breakpoints (mobile <640 / tablet <1024 / desktop); **content-parity rule:** no capability exists only at one breakpoint — mobile collapses layout (tables→cards, sidebars→tabs/sheets), never removes actions; dialogs→full-screen sheets on mobile; density toggle on staff tables (desktop); iframe fluid within embed constraints (`frontend/05 §6`); orientation tolerated everywhere (no portrait-locking of function).

## 8. Localization interplay

Layouts tolerate 1.5–2× string expansion; numerals/dates via shared-utils locale formatting (money stays decimal-string sourced); RTL readiness deferred but not precluded (logical CSS properties from day one — cheap now, painful later).

## 9. Tests / acceptance criteria

Design-system: axe-class automation + keyboard-walk tests per component + token contrast audit — release-gating at the package level. Apps: E2E keyboard journeys for the golden paths (deposit confirm, claim, frozen exit dual-flow, checkout deposit) — completable keyboard-only; screen-reader smoke scripts (NVDA/VoiceOver) per release on the financial dialogs; reduced-motion snapshot suite; breakpoint content-parity audit (generated: action inventory per screen equal across breakpoints); touch-target automated audit. Acceptance: zero serious/critical axe findings; parity audit green; the four golden keyboard journeys pass.

## 10. Dependencies

`frontend/01` (design system home), `frontend/02–06`, `qa/10`.

## 11. New financial surfaces (CHG-0007)

Transfer confirmations announce the permitted recipient identity, parent debit and own resulting availability, gross recipient credit, and safe recovery warning as one understandable consequence. Accessible labels must obey the same privacy boundary as visible text: exact child debt, recovery and resulting child balances are available only to the recipient and authorized staff (`frontend/02 §6B`). Write-off confirmation explicitly announces that access and float do not change. OPEN/CLOSING/FINAL, written-off/recovered and NOT_CONFIGURED/zero/stale use words, not color alone. Revision notices are keyboard reachable and link both saved versions. Test these dialogs and notices with keyboard and screen reader, including mobile full-screen sheets; technical preview tokens and lock names never appear in user copy.
