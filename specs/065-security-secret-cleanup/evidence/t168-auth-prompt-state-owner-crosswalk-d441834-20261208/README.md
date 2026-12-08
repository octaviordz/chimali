# T168 authentication chooser state owner crosswalk

Date: 2026-12-08

## Finding

The d441834 reviewer response leaves `U-FIDO-AUTH-PROMPT-STATE-OWNER-001` unresolved with `matching_suite_count=0`. The exact candidate capture includes `AuthenticationConsentStateOwnershipTest` (5/5 passed). Its `selectingCredentialStateErasesItsCredentialOwners` case constructs a synthetic `AuthenticationState.SelectingCredential`, calls `eraseSensitiveText()`, and verifies zeroization of the RP owner, credential text owners, and credential-ID bytes.

This is exact-candidate host evidence for the state object's explicit erase operation. It does **not** prove the dormant chooser branch is created by production flow: source inspection found no production constructor for `SelectingCredential`. It also does not test ViewModel state replacement or `onCleared()` with this state, Compose/semantics copies, runtime heap behavior, Android renderer retention, or production R8/signing. The row may remain `Unresolved` for those gaps, but its rationale should acknowledge the direct host assertion.

## Bindings

- Candidate commit/tree: `d44183459dc63d8c4cd18a3cccf344f592f0bcea` / `0b677241f27a84057192422cd27ea73495840807`
- Capture: `d2175280-e3fd-4a37-af7d-72d67084169b`
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/AuthenticationPromptViewModel.kt`, SHA-256 `caca42b81dbf662cc570095d24d9e4622af7e7cff54eac5842d39bbc5f7d3d7a`
- Test source: `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/integration/AuthenticationConsentStateOwnershipTest.kt`, SHA-256 `5d78a41767bb0643cf8853186e33ed46c68ed31c6079126621f4033e68c40490`
- Report: `t168-candidate-d441834-20261208/candidate-run/reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.integration.AuthenticationConsentStateOwnershipTest.xml`
- Report SHA-256: `f06014b5a1b30526588c143b4e3148cf632cc5ae0b3f731f4a97e59b94902f7c`
- Exact case: `selectingCredentialStateErasesItsCredentialOwners()`

`verify-crosswalk.py` checks the candidate/tree/run, source hashes from the exact candidate commit, sealed manifest and checksum-index report binding, JUnit counters and case name, and unchanged reviewer disposition. It does not assign a disposition.
