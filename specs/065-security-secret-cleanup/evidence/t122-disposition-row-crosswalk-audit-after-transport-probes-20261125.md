# T122 disposition-row crosswalk audit after transport probes — candidate 3b

## Scope

- Candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Inputs: `diagnostic-source-census-candidate-3b349c-20261123.md`, `diagnostic-emitter-dispositions-candidate-3b349c-20261123.md`, `source-inventory.json`, and `assessment.md`.
- Current disposition register SHA-256 at this rerun: `A8B9C6E583F557D8DD010862B633CB89EF44828D6D628AACC115FBB065BF7CC4`.
- Method: rerun `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit.ps1` against the current files after the 2026-11-25 Bluetooth HID evidence/disposition updates.

## Result

```text
Candidate 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774
Disposition rows: 56; census rows: 56; unique paths: 56
Source SHA-256 values, usage IDs, and finding IDs match the census and candidate source inventory: 56/56
All usage IDs resolve to the corresponding inventory file; mismatches: 0
Distinct disposition finding IDs present in assessment: 71/71
```

This confirms candidate identity and crosswalk consistency after the latest transport edits. It does not verify semantic accuracy, branch/destination evidence sufficiency, or T122 completion. Independent review remains required.
