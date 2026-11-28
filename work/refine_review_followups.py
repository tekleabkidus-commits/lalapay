from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "documentation"

def add_before(path, marker, addition):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    assert s.count(marker) == 1, path
    p.write_text(s.replace(marker, addition + "\n\n" + marker), encoding="utf-8")

add_before("docs-engineering/infrastructure/12-SCALE-TARGETS.md",
    "No configured row/byte ceilings,",
    """**Byte-accounting basis.** Pin `report_capture_byte_accounting_version = pg-jsonb-utf8-v1` with the tier policy. The logical payload size is the sum of `octet_length(convert_to(canonical_row::text,'UTF8'))` over every captured row, plus the same PostgreSQL JSONB-text UTF-8 byte count for captured `totals` and `control_inputs` (SQL NULL contributes zero). Count the values persisted by the transaction; page size, compressed transfer bytes, estimated row widths and character counts are not substitutes. This accounting serialization is distinct from final RFC8785 canonicalization outside the gate.

The limit covers logical JSON payload; fixed relational metadata, heap/index/TOAST/WAL, work memory and final canonical artifacts have separate measured storage/working-set budgets. Record actual logical count and accounting version with each capture's audit/policy evidence. Any accounting-version or schema change that changes this basis requires tier requalification; do not silently compare a new basis with an old ceiling.""")
add_before("docs-engineering/domains/26-TENANT-FLOAT-CONTROL-TOTALS-AND-CLOSING.md",
    "Monthly reports assemble outside the admission gate",
    "Monthly output uses the existing governed report/export artifact pipeline (domains/20 §5), with an embedded immutable constituent manifest, retained content digest, issued revision and replacement link in its reporting-owned export metadata. It does not insert a month into statement_day_windows or reuse the daily statement_publications/statement_artifacts schema with a fabricated day/capture. Access, retention and issued-revision preservation cover the monthly output and every referenced daily capture; an unretained constituent prevents issuance.")
add_before("CHANGELOG.md",
    "## 2.0.0 —",
    """### Historical CHG-0000 baseline

`CHG-0000` identifies the original 1.0.0 documentation baseline (2026-08-26), including front-matter values written as `CHG-0000 (original library 1.0.0)`. These references are retained on unchanged files. This is a traceability note for pre-existing metadata, not a new claim that the entire original release was tested.

---""")
print("Closed byte-accounting and monthly artifact storage clarifications; documented original baseline change reference.")
