# T168 independent security review — candidate `703dc5e1`

## Exact candidate and capture

- Candidate commit/tree: `703dc5e15aa780c0badae3d9ca947f819b348b07` / `d0b8bf74853fafe0738914872dfbd56e637161af`.
- Capture run: `72820c5a-475c-4810-9cb7-56cc9161613a`; API 35 Android Test ATD; trusted harness `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / `324b3a72d6701e425d8b827b458e393de64abfd4`.
- Capture: 312 suite entries; 1978 test cases recorded, 1973 passed, 5 skipped, 0 failures, 0 errors. Repository instruction coverage: 68.736%.
- Accepted target: original `main` commit/tree `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`; tested tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`; run `5826020c-430c-4dc2-82cd-3bee8014a5ae`; AGP 9.5.1 transformed-target provenance. Read-back is in `../t168-candidate-review-candidate-04d8da8-20261209/accepted-target`.
- Comparison: `TransformedTargetComparisonOnly`; comparison result `Passed`; collection `Complete`, tests `Passed`, floors `Passed`, compatibility `Compatible`, regression `Passed`. Promotion eligible `False`; publication `Pending`; integration `Unverified`.
- `:core:bluetooth` is proof-bound as `RemovedFromCandidate`; target baseline module counts are retained and the candidate aggregate uses its remaining code.
- Collector emitted a post-workload cleanup warning: `run-as: unknown package: com.chimali.fido2.test`; the capture otherwise completed and tests passed. Do not treat this warning as confirmed cleanup.

## Reviewer response requested

Review all 348 owner rows in `review-response-template.csv` and all 6 removed-path rows in `removed-row-response-template.csv`. Complete the five reviewer columns for every row. For each predecessor disposition, explicitly accept or reject carry-forward after checking the cited evidence against this exact candidate. The predecessor review files under `prior-review-3e971cb/` are context only; no outcome transfers automatically.

Focus the source changes listed in `candidate-source-delta.patch`, including the dead authentication chooser removal and clipboard observer test hardening. Assess whether prior focused runtime/heap supplements still apply to the exact current source. Identify any row needing new exact-candidate evidence as Unresolved; do not infer runtime, heap or production R8 behavior from host tests or source changes.

## Limits to retain

This result is a comparison-only result against a transformed AGP 9.5.1 target. It is not ordinary integration or release acceptance. Hosted integration, production signing/R8, live Bluetooth HID ceremony, untested OEM/runtime destinations, remaining sensitive-data runtime/heap applicability, and the collector cleanup warning remain separately reviewable/unverified. Raw HPROFs remain in the previously disclosed restricted location and are not included here.

## Integrity

Run `python -B verify-packet.py --repository <candidate-checkout>` from this directory. The candidate bundle and assessment are included; the accepted target and trusted harness are referenced from the prior exact-candidate packet to avoid duplicating large evidence files. `SHA256SUMS.txt` covers every file in this packet except itself.
