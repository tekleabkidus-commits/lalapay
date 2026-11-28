# Retained repair-run display failure

The 20:05:10 repaired-static command actually ran PHPStan and found seven errors: event dispatcher array access was unavailable on the Application contract, and several one-line multi-tag PHPDocs failed to describe iterable/generic values. `runs/20260909T200510-repaired-static-b40c05/command.log` retains raw subprocess bytes, and command.json records exit1 and the exact application inputs.

After saving both files, the original capture helper failed while displaying the log through Windows cp1252 stdout. The tool returned `UnicodeEncodeError: 'charmap' codec can't encode character '\U0001faaa' in position 1469: character maps to <undefined>` from capture_run.py line26's print. This separate wrapper-display failure does not replace or hide the real PHPStan failure. No application test failed in this invocation because this was static analysis.

`capture_run_original.py` preserves the exact original helper. The repaired helper explicitly configures UTF8 display, continues saving raw subprocess bytes, and additionally snapshots itself and external PHP probe inputs. The seven actual type errors were fixed with the typed dispatcher container API and correctly separated PHPDoc tags. Later runs must establish their result independently; no old exit/status/log is rewritten.
