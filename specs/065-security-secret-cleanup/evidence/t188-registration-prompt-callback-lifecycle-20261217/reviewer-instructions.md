# Independent reviewer instructions — T241 registration prompt callback ownership

Please review this exact candidate and return a row-specific disposition for `USAGE-U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001`.

## Reviewer eligibility

State your name and role, review date, and whether you authored or materially edited either the implementation in this candidate or the prior T188 review response. The requested reviewer must be independent of the implementation author. If independence cannot be established, label the response supplemental.

## Verify first

1. Verify `SHA256SUMS.txt` for all packet files.
2. Run `verify_packet.py --repository <candidate-checkout> --archive <packet.zip>` from a checkout containing candidate commit `28333ff9f72fa0e5cb839a1de6109ad767693555`.
3. Confirm tree `95b9fc11ba797cc69f66d5317f2ec7223230533f`, parent `437352f6b99408f3aed3d9c5258127a096e7502a`, and all three source snapshots against the exact Git blobs.
4. Inspect `RegistrationPromptScreen.kt`, `RegistrationPromptLauncher.kt`, and `RegistrationPromptSystemCallbackDeviceTest.kt` in the packet and candidate checkout.

## Review questions

- Does the production launcher preserve the existing FIDO biometric authenticator configuration, title/subtitle, main-thread callback executor, error/cancel mapping, and prompt-ID delivery?
- Does the active-session ownership logic prevent a callback from prompt 11 from clearing or cancelling replacement prompt 12 after prompt 11 was cancelled?
- Does disposal cancel the currently active prompt session? Does cancellation of a prompt affect only the session with the matching ID?
- Is the internal `LocalRegistrationPromptLauncher` test seam and its narrow Detekt suppression justified, with production defaulting to `AndroidRegistrationPromptLauncher`?
- Is the fake-launcher test structurally adequate for the source lifecycle claim? The prior f5 reviewer specifically requested replacement followed by delivery of the old callback. The current test source does that and compiles.
- Given that the exact-candidate device test could not be run, should the row remain Unresolved pending runtime execution, or is any narrower source-only disposition justified? Do not describe compilation as runtime evidence.

## Required response

Fill the single row in `review-response-template.csv` (or return an equivalent signed response) with:

- reviewer identity, role, date, and independence statement;
- exact candidate commit/tree;
- disposition (`Accepted with limitations`, `Unresolved`, or `Rejected`);
- rationale and exact source/test references;
- runtime applicability and explicit note that no device test ran;
- accepted limitations and required follow-up.

Return the completed response and its own SHA-256 manifest. Keep the scope limited to this row and candidate. Do not infer T181/T188 closure, release readiness, production R8/signing, hosted integration, or platform biometric success.
