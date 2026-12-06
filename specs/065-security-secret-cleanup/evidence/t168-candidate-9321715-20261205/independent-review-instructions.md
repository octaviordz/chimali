# Independent review instructions — candidate 9321715

## Verify exact identities and packet

Review candidate commit `93217150a2639b59cfc425922eb9e28996c28bf0` / tree `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`, capture `1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d`, and the exact transformed-target comparison decision. Run these from the repository root:

```powershell
python specs/065-security-secret-cleanup/evidence/t168-candidate-9321715-20261205/verify-packet.py
python specs/065-security-secret-cleanup/evidence/t168-candidate-9321715-20261205/verify-candidate-source-inventory.py
```

Both must exit successfully. Check the row response template remains blank in all five reviewer-owned columns and all packet hashes validate. Inspect candidate source using the exact commit in the packet; verify evidence paths/hashes directly.

## Complete the row review

Copy `t168-independent-review-response-template.csv` into a separate sibling response folder. Fill every row’s reviewer-owned fields:

- `reviewer_assertion_adequacy`
- `reviewer_runtime_applicability_and_evidence`
- `reviewer_heap_applicability_and_evidence`
- `reviewer_disposition`
- `reviewer_rationale`

Use `Unresolved` if direct evidence is absent or too weak. Use `Accepted with limitations` only for the narrow behavior that candidate-bound evidence demonstrates, with unsupported scope stated. Reassess all 348 rows; prior candidate `2cf0a99` dispositions do not carry forward.

Explicitly reassess clipboard process termination, exceptional/cancellation cleanup, Bluetooth exception handling and module removal, report attribution, inventory descriptions, credential HMAC/signing, vault deletion, and the full `MasterSeedProvider` contract. For the vault mutable-owner row, read `t168-vault-owner-evidence-navigation-9321715.md` and verify its source/report references at the exact candidate commit. The API 35 heap cohort obtains `VaultService` from the production Koin binding but manually calls `VaultItem.clearMemory()` after deletion; it does not prove service-side cleanup of caller-owned references. The new host regression verifies ViewModel removal/zeroing when reload fails and uses a mocked service. `VaultItem.clearMemory()` exists as a model method; `VaultService.clearMemory()` does not exist on the interface. For the provider interface row, read `t168-master-seed-provider-evidence-navigation-9321715.md`; it maps 17 passing host tests against the concrete production implementation and partial API 29 mnemonic heap evidence, but explicitly notes zero mapped suites, incomplete API 35 mnemonic evidence, and no broad provider/native/OS claim. Keep each conclusion within its evidence scope.

Review the candidate-specific supplements under heap-api29-20261205, heap-api35-20261205, clipboard-api29-20261205, clipboard-api35-attempt-20261205, clipboard-api35-retry-20261205, clipboard-api35-retry2-20261205, clipboard-api35-retry3-20261205, clipboard-api35-process-termination-20261205, clipboard-api35-process-death-20261205, clipboard-api35-app-switch-20261205, clipboard-api35-app-switch-retry2-20261205, and all three clipboard-api35-clipboard-replaced-* folders. The API 35 heap supplement includes four passing synthetic cohorts on one AOSP ATD: vault repository deletion, passkey identity disposal, vault-detail disposal, and password/card payload disposal. The passkey cohort passed on retry 3 after two startup crashes; the API 35 mnemonic-disposal attempts remain incomplete (initial and retry 3 crashed; retries 1 and 2 timed out after partial checkpoints) and must be Unresolved. None of the heap supplements establishes byte-level zeroization, unrooted-object absence, physical erasure, or native/provider/OS/storage cleanup. API 35 clipboard results: scheduled cleanup Passed with an independent absent observation; ordinary process termination was Observed with the marker still present after deadline; force-stop remains Unverified because no terminal target cleanup outcome was observable; the first app-switch attempt remains Unverified; app-switch retry 2 Passed the safe-skip path (`SkippedOwnershipUnavailable`) with the marker observed while backgrounded and subsequently removed by ownership-checked observer cleanup. For replacement, the first two old-controller receipts were labeled Failed because the terminal target receipt was missing; this does not prove product failure. The corrected third attempt is Unverified because no terminal outcome or complete timing was observed; inspect the synthetic regression test and recorded per-run controller/classifier hashes before disposition. These are single-emulator synthetic observations and do not establish other OEM or production behavior. The JSON `executionMode=physical-device` value is generic; fingerprints identify an emulator. Candidate-2cf0a99 observations and dispositions do not transfer. These supplements do not establish production R8/signing, hosted integration, live HID, additional OEMs, or native/provider/storage erasure.

API 29 clipboard results are in `clipboard-api29-20261205/`: scheduled cleanup Passed, ordinary process termination was Observed with the marker still present after deadline, force-stop remains Unverified, and the replacement case Passed only the safe-skip behavior (`SkippedOwnershipUnavailable`). In that replacement case, the observer found the synthetic replacement before clearing its own marker and verifying absence. Review the receipt and per-run controller/classifier hashes; do not infer automatic clearing of replacement content.

For the API 35 clipboard cohort, use `clipboard-api35-evidence-manifest.json` to locate all eight sanitized receipts, confirm their SHA-256 values, distinguish `Passed`, `Observed`, `Unverified`, and the historical misclassified `Failed` labels, and verify the per-run controller/classifier provenance and scope limits. The manifest does not supply a reviewer disposition; reassess affected rows yourself.

## Return artifacts

In a separate folder, provide:

1. A completed 348-row CSV with all reviewer fields filled.
2. Reviewer disposition with reviewer identity/role, independence attestation, date, row totals, exact candidate/run identities, rationale, and limitations.
3. Concise independent security findings, including unresolved release blockers.
4. A SHA-256 manifest for the three reviewer artifacts.

Keep all packet-owned fields and the original blank template unchanged. An overall Pending / Not approved disposition is appropriate while material rows or release gates remain unresolved. Do not mark T168 complete or this candidate approved for release from the comparison result alone.
