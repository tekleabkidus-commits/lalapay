# Dynamic Tabs and player-journey correction

The shared Tabs implementation keeps one selected keyboard entry when caller-supplied items change. Removing the selected item chooses the first surviving item and commits that choice, so restoring the old item does not resurrect selection. Starting empty and later receiving items chooses the first item. Reordering or equivalent renders preserve the selected item, mounted draft and focused node.

| Field or action | Local behavior | Owner and remaining gap |
| --- | --- | --- |
| label | Caller-provided tablist label; labels the empty fallback group | Caller localization and actual AT qualification |
| items[].id | Unique, stable caller identity; determines retained panels and local selection | Not a permission, session identity or financial state; owning app must remount on identity change |
| items[].label/content | Native button and linked tabpanel; remaining hidden panels stay mounted | Caller supplies only permitted contents; full authorization/cache/purge remains outside Tabs |
| Removed active item | First surviving item becomes selected, old selection is discarded | Local list reconciliation, not a server permission decision |
| Removed focused tab/panel child | Return to current surviving tab only if removed focus fell to body | Existing outside focus is retained; actual device/AT behavior remains unqualified |
| Empty items | No empty tablist; localized status and programmatically focusable fallback | New English tabsEmpty key, not a full language pack; unavailable data is not asserted to be empty |
| Empty then populated | Focused fallback moves to new selected tab; outside focus stays outside | Fallback retains tabindex -1 so browser does not drop focus during reconciliation |
| Arrow/Home/End | Current DOM-order navigation; roving entry and selection move together | Alt/Ctrl/Meta-modified keys are not intercepted; browser/AT retains handling |

No additional shared primitive is counted; there are still21. No dependency, endpoint, role, financial arithmetic, upload operation or application trust boundary changes. Unmounting a removed panel clears that React instance; it is not forensic erasure and does not clear copies retained by the parent. Hidden still-permitted panels intentionally remain mounted.

U0.02-SC01 and AC01/03/04/05 receive local component evidence only; AC02 financial dialogs are unchanged and covered only by the existing regression suite. Four bounded aspects and seven exact source contexts are in SOURCE-CONTRACT/SOURCE-READS. Real auth/permission revocation, all screen states, AT/device/locale/PWA/backend/provider/deployed qualification and whole U0 acceptance remain OPEN.

The separate role-repair directory corrects B033's player-journey source finding without rewriting033: after accepted submission, payment-window expiry no longer applies; pre-submission expiry and a lost submission/expiry race use a fresh expired result without first claiming submission. Session end-of-life separately requires fresh session/tenant UI. The executed corrected author and generated JSON change only PLAYER steps[3]; eleven other journeys and every other player field are identical. Three exact existing owner contexts support the repair. It changes no software behavior or semantic-fact count, and it requires independent source re-review. Future role mapping should consume these corrected authored/generated journey files with the unchanged033 roster/matrix/coverage gaps; do not regenerate from the superseded033 author text.
