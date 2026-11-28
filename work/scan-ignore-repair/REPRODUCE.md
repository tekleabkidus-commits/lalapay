# Focused repair reproduction

Verify the immutable repair with `python -B work/scan-ignore-repair/verify_package.py <frozen-root> <zip>`. This checks every member and the15 preserved A61 prefixes plus one A62. Read REPORT.md, APPLICATION-DELTA.json, COMMANDS.json, PROOF-DISPOSITIONS.json, AUDIT.json and the complete preserved B049 report. Original049 is REPAIR REQUIRED; original control PASS strings must be interpreted with B's findings and the explicit dispositions.

Use the pinned Windows x64 Gitleaks8.30.1 executable and Python3.14.3. The package includes the same executable, checksums/provenance and156 frozen039 frontend inputs needed by the fixed source profile. No advisory lookup, dependency installation or database is needed for these focused controls. Run from a disposable review copy; every helper creates a new evidence directory, except the stdin helper which requires a fresh output label.

```text
python -B -m unittest discover -s application/tooling/security -p test_scan_policy.py -v
python -B work/scan-ignore-repair/stdin_control.py fresh-review-label
python -B work/scan-ignore-repair/git_controls.py
python -B work/scan-ignore-repair/run_secret_lane.py
```

For the directory counterexample/retest, use the preserved original B probe and inspect its one-line location adaptation in probes/ignore_bypass.py. That probe takes a fresh output label and uses the actual current wrapper; its pre-repair failed run is retained. The unchanged B Git/stdin probes and all three B failing raw logs are included within the354-entry review seal. The final repaired behavior uses explicit stdin context, so calling the strict file parser without that context must still reject an empty File field.

The final Git control requires native exit20 and actual expected finding evidence for both negative modes. It also intentionally invokes unwrapped native commands after adding synthetic native ignores to prove the original scanner behavior; their COMMAND_PASSED results are counterexamples. The repaired wrapper must return FAIL without starting the scanner and must preserve synthetic inputs. Raw native values/fingerprints are held privately except for the isolated never-issued input files, which are retained locally and hash-bound but not exported.

The final secret-lane helper executes only the real fixed secret lane. Its parent PASS means the expected scoped BLOCKED/exit2 result and failure propagation were verified; it is not a passing complete Foundation run. Other lane statuses used for aggregate controls are explicitly synthetic. The current frontend/backend release artifacts and actual repository/diff are still missing. No original application commit, remote, credentials or database should be fabricated to satisfy them.

Pinned upstream implementation references are [Detector](https://github.com/gitleaks/gitleaks/blob/v8.30.1/cmd/root.go#L279-L299) and [stdin](https://github.com/gitleaks/gitleaks/blob/v8.30.1/cmd/stdin.go#L26-L33). Complete retrieved source/license identities are in upstream/PROVENANCE.json. Governing original2.1.0 clauses remain security/12 sections1–4 and security/09 section1, with the unchanged six approved-source joins in SOURCE-IDENTITIES.json.
