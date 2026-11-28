# SUP-G004-A optional application profile release candidate

The proposed package applies the owner and contract delta from `97544af82fa5b16d4d9ec8a2fe97c8891f74f178` to the sealed r3 candidate. Both active 2.1.0 and the earlier candidates retain their original bytes. The release label is `application-profile-review-delta`, within unreleased library 3.0.0, security/09 2.0.0 and CHG-0009. Qualified architecture, security, database and source decisions, operational implementation, FX01–13 and PG01–18 remain open. [Decision scope and signers](SUP-G004-A-QUALIFICATION-DECISION-DRAFT.md)

| Artifact | SHA-256 |
|---|---|
| Active 2.1.0 ZIP, 172 members | `5b7430e6c7599673643349d0431d8e63a09deaf36301935d10d16afe0fedf552` |
| Original r3 ZIP, 182 members | `796fbc4107d51d48add2505294234b494e97bad93b5ef215293ecea931dddc75` |
| Release delta, 85,029 bytes | `10f23e9fa8d08316af84ebc3a40d4a97bb8c40792eb54d9bf98fc16a3b9a4de3` |
| Reconstructed release ZIP, 184 members, 1,137,902 bytes | `04ab654025db9c064aaca417b236271efcf206974ab8f949dce2a509f032f0d9` |
| Proposed security/09 owner | `f67a5232e960767f2ce089f282329a1cad34fb17a6aadad9af32949b45123ac7` |
| Proposed fixture projection | `75e06c58a42c732e39e6152844f1f030f00454659b5a8f18dbab2e31fdd38964` |

## Results on the extracted archive

The focused verifier used the actual 2.1.0 baseline and passed 21 checks with zero skips. The frozen regressions passed 23 tests, the adapted literal suite passed 3, the base contract passed 18 and the optional matrix passed 4. The optional suite exercised 42 invalid single-field tuple substitutions as well as omitted, duplicate and ambiguous grants. The base has 9 socket and 3 native grants. Ordinary and trigger application variants have 14 and 16 socket grants respectively and retain the 3 native grants. These checks cover the documentary projection. Enforcement requires signed scope and live tests.

The section inventory contains 26 mappings. Six of 160 live documents differ from active 2.1.0. All 154 others matched byte for byte. Both live-file diffs applied forward and in reverse to exact copies of the 160 live documents. The first private candidate (`c080b752963ca6740d2296fcebed3691f547e04e459adfab513cd46ce7367ef6`) failed independent application of its baseline diff because the packaging code normalized CRLF. The updated owner diff preserves the original line endings. An initial test environment lacked jsonschema, and a first install attempted to require hashes from a version-only lock. Both failures remain in the private record. The final run used the repository's pinned versions with verified offline wheel hashes. Its six commands all exited zero. The raw captures are private. Author command receipt SHA-256 `4d294fd2509b688737ecdee87395f625181c2f7218f1919939f8fe862684d773`. Forward/reverse command receipt SHA-256 `9791e176a7a7c7b54d3c99893dc6e030222e18f0526df11bcc0a9140a1df6454`.

The repository-pinned Gitleaks 8.30.1 returned exit 0 with zero findings on the delivery patch. **The expanded candidate scan failed with 14 findings and exit 20.** The sealed r3 scan independently returned 14 findings and exit 20. The findings matched by relative path, rule and affected line bytes. Scanning just the 17 changed package members returned two of the inherited findings. No security exception or qualified disposition has been issued. The full scan remains failed.

## Reconstruct the exact release bytes

From the repository root at the review revision, run the block with CPython 3.14.3, zlib 1.3.1 and Git. Use a fresh, private output path. The compact delta carries the changed package members. The recipe regenerates the byte-exact active-to-candidate owner diff from both pinned archives, including their differing line endings. This avoids redistributing the archived owner contents in another patch.

```sh
python3 - "$PWD" "${TMPDIR:-/tmp}/LalaPay-3.0.0-Candidate-Application-Profile.zip" <<'PY'
import difflib, hashlib, json, pathlib, subprocess, sys, tempfile, zipfile, zlib

repo, output = map(lambda value: pathlib.Path(value).resolve(), sys.argv[1:])
source = repo / 'outputs/LalaPay-3.0.0-Candidate-r3-Documentation.zip'
patch = repo / 'supervision/source-amendments/SUP-G004-A-APPLICATION-PACKAGE.patch'
name = 'LalaPay-3.0.0-Candidate-Application-Profile'
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
assert sha(source) == '796fbc4107d51d48add2505294234b494e97bad93b5ef215293ecea931dddc75'
assert sha(patch) == '10f23e9fa8d08316af84ebc3a40d4a97bb8c40792eb54d9bf98fc16a3b9a4de3'
with tempfile.TemporaryDirectory() as temp:
    with zipfile.ZipFile(source) as original:
        assert original.testzip() is None and len(original.infolist()) == 182
        original.extractall(temp)
    root = pathlib.Path(temp) / 'LalaPay-3.0.0-Candidate-r3-Documentation'
    for flags in (['--check'], []):
        subprocess.run(['git', '-c', 'core.autocrlf=false', 'apply', '--no-index',
                        '--whitespace=nowarn', '-p2', *flags, str(patch)], cwd=root, check=True)
    active_zip = repo / 'outputs/LalaPay-2.1.0-Updated-Documentation.zip'
    assert sha(active_zip) == '5b7430e6c7599673643349d0431d8e63a09deaf36301935d10d16afe0fedf552'
    paths = [row['path'] for row in json.loads((root / 'docs-manifest.json').read_bytes())['documents']]
    with zipfile.ZipFile(active_zip) as active, (root / 'OWNER-DIFF.patch').open('wb') as owner_diff:
        for rel in paths:
            old, new = active.read(rel), (root / rel).read_bytes()
            if old != new:
                lines = difflib.diff_bytes(difflib.unified_diff, old.splitlines(True), new.splitlines(True),
                                           fromfile=('2.1.0/' + rel).encode(),
                                           tofile=('application-profile-review-delta/' + rel).encode())
                owner_diff.writelines(lines)
    assert sha(root / 'OWNER-DIFF.patch') == '43a2adbe10508e46049de2d7866c26fcc5c076e1b6a8099a72862be48d660895'
    files = sorted(p for p in root.rglob('*') if p.is_file())
    assert len(files) == 184
    with zipfile.ZipFile(output, 'x') as archive:
        for path in files:
            entry = zipfile.ZipInfo(name + '/' + path.relative_to(root).as_posix(), (2026, 11, 28, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
actual = sha(output)
print(actual, output.name, 'zlib', zlib.ZLIB_RUNTIME_VERSION)
assert actual == '04ab654025db9c064aaca417b236271efcf206974ab8f949dce2a509f032f0d9'
PY
```

For independent reproduction, extract the candidate and the pinned 2.1.0 archive to separate directories. Set `LALAPAY_DOCS_ROOT` to the candidate root and `LALAPAY_E0_EVIDENCE_DIR` and `LALAPAY_VERIFY_WORKDIR` to new external private directories. Run these commands from the extracted candidate with its locked documentation dependencies. Set `ACTIVE` to the active extraction and `PROOF` to a separate existing evidence directory. Use the embedded `PACKAGE-CONTENTS-SHA256.csv` to confirm byte and length bindings, and compare each applied live-file diff against all 160 documents in the destination archive. Record native exits, counts, durations, package and interpreter identities and evidence hashes.

```sh
python -B scripts/verify_documentation.py --root . --baseline "$ACTIVE" --json "$PROOF/focused.json"
python -B -m unittest discover -s scripts -p test_verify_documentation.py -v
python -B -m unittest discover -s scripts -p test_candidate_literal_acceptance.py -v
python -B scripts/test_candidate_contract.py
python -B scripts/verify_candidate_contract.py --root . --baseline "$ACTIVE" --json "$PROOF/mechanical.json"
python -B scripts/test_application_projection.py
```
