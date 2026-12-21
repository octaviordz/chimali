# T260 provider successor review — R13 intake and register update

This additive R13 folder verifies T. A.'s six-scope review of the historical `6bc58586` candidate and active `0083f39d` successor, records exact candidate-specific T181/T207 outcomes, and prepares a focused T207 mapping reassessment.

## Verified source evidence

- Reviewer response archive: `TA-t260-provider-successor-review-20261219.zip`, SHA-256 `58c842d1ee92307ab9ba5a8ffbfe9642da03e3ca3fe1e163ec2328f9cb3bd7f3`.
- 0083 runtime/candidate packet: `specs/065-security-secret-cleanup/evidence/t260-provider-sync-successors-6201817c-0083f39d-20261220.zip`, SHA-256 `c7858bc027d76669570364a821dbe07ffd46553c51f415efbf33d74736ce89c8`.
- The prior 6bc packet remains sealed inside the successor packet and is separately hash/CRC verified by its verifier.

## R13 files

- `review-response.csv`, `rationale.md`, `reviewer-SHA256SUMS.txt`: copied reviewer artifacts, unchanged.
- `candidate-specific-review-overlay-r13.csv`: six exact reviewer decisions.
- `t181-candidate-specific-overlay-r13.csv`: separate T181 decisions for 6bc and 0083.
- `t207-candidate-specific-overlay-r13.csv`: separate T207 decisions for 6bc and 0083.
- `t207-mapping-crosswalk-r13.csv`: exact artifact-to-claim mapping for both candidates, with disputed/absent evidence and T207 status.
- `verification-and-reconciliation-r13.md`: integrity, supported-platform assessment, DEX approval blocker and current status.
- `reviewer-instructions-t207-r13.md`, `review-response-template-t207-r13.csv`: focused independent reassessment request.
- `verify_r13.py`: reproducible intake and packet checks. It remains in the parent R13 evidence directory and is not duplicated in the compact T207 ZIP.
- `SHA256SUMS.txt`: R13 payload manifest; its own digest is recorded by the packet sidecar.

The owner selected 0083 as the active T260 candidate. The failed 6bc run stays historical. T260, T181 and T207 remain open; no DEX tool was run.

The compact T207 review ZIP does not contain the 94 MB runtime evidence archive. That immutable archive remains at `specs/065-security-secret-cleanup/evidence/t260-provider-sync-successors-6201817c-0083f39d-20261220.zip` (SHA-256 `c7858bc027d76669570364a821dbe07ffd46553c51f415efbf33d74736ce89c8`) and must be available to the reviewer as a separate file.
