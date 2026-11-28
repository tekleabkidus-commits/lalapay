from pathlib import Path
import datetime,hashlib,json,re,subprocess
root=Path(__file__).resolve().parents[4]
front=root/"frontend"
out=root/"delivery/ui/U00/consolidation-p3"
out.mkdir(parents=True,exist_ok=True)
components=[
("Button","primitives.tsx","control","local caller action","enabled,disabled","none","agent-portal/App.tsx"),
("Field","primitives.tsx","field","local caller draft","ready,error,required","none","agent-portal/App.tsx"),
("AmountField","primitives.tsx","field","local caller decimal text","empty,invalid,valid","none","agent-portal/DepositExamples.tsx"),
("ChoiceField","primitives.tsx","field","local caller selection","selected,disabled","none","agent-portal/FoundationInputs.tsx"),
("StatusBadge","primitives.tsx","status","caller-supplied status","neutral,positive,warning,danger","none","agent-portal/App.tsx"),
("Notice","primitives.tsx","feedback","caller-supplied explanation","neutral,warning,danger","none","saas-admin/App.tsx"),
("Skeleton","primitives.tsx","loading","caller loading projection","loading","none","iframe-checkout/App.tsx"),
("Metric","primitives.tsx","projection","caller value and availability","AVAILABLE,STALE,NOT_CONFIGURED,UNAVAILABLE","none","saas-admin/App.tsx"),
("ErrorSummary","primitives.tsx","feedback","caller field/error mapping","alert,linked-field","none","agent-portal/LifecyclePanel.tsx"),
("Tabs","primitives.tsx","navigation","caller local tab IDs","selected,empty,keyboard-wrap","none","agent-portal/App.tsx"),
("Timeline","primitives.tsx","status","caller ordered entries","ordered,empty","none","backoffice/App.tsx"),
("ResponsiveTable","primitives.tsx","collection","caller rows and columns","table,card-label","none","backoffice/App.tsx"),
("Drawer","primitives.tsx","dialog","caller local review","closed,open,focus-return","standard","agent-portal/ProofExample.tsx"),
("DangerousDialog","primitives.tsx","dialog","caller reviewed identity and authority","cancel-first,affirmation,busy,severe","standard/severe","backoffice/FrozenReviewExamples.tsx"),
("MaskedValue","primitives.tsx","protected-display","caller masked/revealed value","masked,revealed,disabled","none","agent-portal/RevealExample.tsx"),
("UploadRow","primitives.tsx","file-state","caller file state only","UPLOADING,SCAN_PENDING,CLEAN,REJECTED","none","agent-portal/ProofExample.tsx"),
("RevisionNotice","primitives.tsx","revision","caller immutable revision choice","current,newer,explicit-select","none","agent-portal/App.tsx"),
("AppFrame","primitives.tsx","shell","app-owned realm presentation","nav,environment,skip-link","none","all app App.tsx"),
("SearchableCombobox","SearchableCombobox.tsx","restricted-choice","caller supplied options","loading,no-results,disabled,keyboard","none","agent-portal/FoundationInputs.tsx"),
("VirtualizedTable","VirtualizedTable.tsx","collection","caller retained window","ready,loading,error,stale,paged,scrolling","none","agent-portal/CollectionExample.tsx"),
("TypedConfirmationDialog","TypedConfirmationDialog.tsx","dialog","caller exact challenge and gates","typed-mismatch,affirmed,severe","typed/severe","backoffice/ConfirmationExamples.tsx")]
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for name,src,cat,auth,states,tier,example in components:
 p=front/"packages/design-system/src"/src
 body=p.read_text(encoding="utf-8")
 rows.append({"name":name,"source":"frontend/packages/design-system/src/"+src,"exportPresent":bool(re.search(r"export function "+name+r"\b",body)),"sourceSha256":digest(p),"category":cat,"callerAuthority":auth,"states":states.split(","),"dangerousTier":tier,"verifiedExample":example})
css=(front/"packages/design-system/src/styles.css").read_text(encoding="utf-8")
prim=(front/"packages/design-system/src/primitives.tsx").read_text(encoding="utf-8")
combo=(front/"packages/design-system/src/SearchableCombobox.tsx").read_text(encoding="utf-8")
virt=(front/"packages/design-system/src/VirtualizedTable.tsx").read_text(encoding="utf-8")
life=(front/"apps/agent-portal/src/LifecyclePanel.tsx").read_text(encoding="utf-8")
coll=(front/"apps/agent-portal/src/CollectionExample.tsx").read_text(encoding="utf-8")
checks={
"all21Exports":all(x["exportPresent"] for x in rows),
"target44Token":"--target:44px" in css and "min-block-size:var(--target)" in css,
"focusVisible":":focus-visible" in css,
"reducedMotion":"prefers-reduced-motion:reduce" in css,
"responsiveBreakpoints":"max-width:639px" in css and "max-width:1023px" in css and "min-width:1024px" in css,
"errorSummaryLinkedAlert":'role="alert"' in prim and "href={" in prim and "getElementById(e.id)?.focus()" in prim,
"refreshAnnouncement":"refreshAnnouncement" in life and 'aria-live="polite"' in life,
"submitErrorLinkedSummary":"submitError" in life and "<ErrorSummary" in life,
"expandedTwoXCopy":"expanded?" in coll and "value}" in coll,
"keyboardTabs":"ArrowRight" in prim and "ArrowLeft" in prim and "event.key==='Home'" in prim and "event.key==='End'" in prim,
"keyboardDialogs":"e.key==='Tab'" in prim and "e.key==='Enter'" in prim and "severe" in prim,
"keyboardCombobox":"event.key==='Escape'" in combo and "event.key==='ArrowDown'" in combo and "event.key==='Enter'" in combo,
"keyboardCollection":"jumpFailed" in virt and "onRetry" in virt,
"noSensitiveBoundaryTokens":not any(re.search(r"(?:localStorage|sessionStorage|indexedDB|fetch\s*\(|XMLHttpRequest|WebSocket|EventSource|serviceWorker)",p.read_text(encoding="utf-8")) for p in (front/"packages/design-system/src").rglob("*") if p.is_file() and p.suffix in (".ts",".tsx"))
}
cmd=[str(front/"node_modules/.bin/vitest.cmd"),"run","tests/tokens.test.ts","tests/lifecycle-fixture.test.ts","tests/document-title.test.ts"]
run=subprocess.run(cmd,cwd=front,capture_output=True)
(out/"targeted-tests-stdout.log").write_bytes(run.stdout)
(out/"targeted-tests-stderr.log").write_bytes(run.stderr)
result={"status":"PASS_SCOPED" if run.returncode==0 and all(checks.values()) else "FAIL_SCOPED","createdAt":datetime.datetime.now(datetime.timezone.utc).isoformat(),"scope":"Local U0.02 component/tier/qualification matrix and targeted checks only; no real AT/device/language-owner/backend/Auth/Files/MFA/provider/deployed or production qualification.","componentCount":len(components),"components":rows,"checks":checks,"targetedCommand":cmd,"targetedExitCode":run.returncode,"stdoutSha256":digest(out/"targeted-tests-stdout.log"),"stderrSha256":digest(out/"targeted-tests-stderr.log")}
(out/"P3-RESULT.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
lines=["# U0.02 component, tier and qualification matrix","","Generated "+result["createdAt"]+". Bounded local index; no owner or production acceptance.","","| Component | Category | Caller authority | Local states/evidence | Dangerous tier |","| --- | --- | --- | --- | --- |"]
for x in rows: lines.append("| "+x["name"]+" | "+x["category"]+" | "+x["callerAuthority"]+" | "+", ".join(x["states"])+"; example: "+x["verifiedExample"]+" | "+x["dangerousTier"]+" |")
lines += ["","","## Targeted qualification checks","","| Check | Result |","| --- | --- |"]
for k,v in checks.items(): lines.append("| "+k+" | "+("PASS" if v else "FAIL")+" |")
lines += ["","Manual screen-reader, physical-device, language-owner, backend/Auth/Files/MFA/provider, deployed and production release qualification remain open. Dangerous tiers are presentation fixtures only; caller authority and real server authorization remain external contracts."]
(out/"COMPONENT-TIER-MATRIX.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(json.dumps({"status":result["status"],"componentCount":len(components),"checks":checks,"targetedExitCode":run.returncode},indent=2))
raise SystemExit(0 if result["status"].startswith("PASS") else 1)

