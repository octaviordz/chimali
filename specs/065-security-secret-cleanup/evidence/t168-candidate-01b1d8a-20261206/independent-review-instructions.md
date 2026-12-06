# Independent reviewer instructions — 01b1d8a

1. Verify `SHA256SUMS.txt` and run `python verify-packet.py` from this directory. Run `python verify-candidate-source-inventory.py` in a checkout containing candidate commit `01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca`.
2. Confirm the candidate commit/tree, capture run, trusted harness, original target, transformed target, accepted baseline, and candidate-bound Bluetooth removal proof match the packet.
3. Read `independent-review-packet.md`, `candidate-source-delta.md`, the exact candidate sources/tests, the capture manifest and reports, the corrected canonical comparison decision, and the candidate-bound clipboard and heap supplements with their manifests.
4. Reassess all 348 rows in `t168-independent-review-response-template.csv`. Record evidence path/hash and scope. Do not carry forward another candidate's reviewer disposition. Rows without direct evidence or adequate inapplicability rationale should remain `Unresolved`.
5. Explicitly disposition the earlier concern areas listed in the packet. Assess the clipboard scheduled, process-termination, and force-stop results separately; retain their stated outcome limits. Assess the synthetic heap results only for their listed owners and checkpoints. Record the capture's unconfirmed test-filter cleanup and all other limitations.
6. Save the completed CSV, overall disposition, and findings in a separate sibling folder named `t168-independent-review-response-01b1d8a-YYYYMMDD/`. Keep this packet and its blank template unchanged. Include SHA-256 values for each return artifact and a final manifest.

The corrected coverage decision is comparison-only. It is not approval for integration, publication, or release. Keep T168 open unless every required task and evidence gate is independently satisfied.
