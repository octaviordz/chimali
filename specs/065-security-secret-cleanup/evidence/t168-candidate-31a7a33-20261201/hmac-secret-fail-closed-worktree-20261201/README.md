# T168 unsupported hmac-secret assertion regression

Date: 2026-12-01

This is a new host regression in the modified worktree based on candidate `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e` / tree `b0318380cb0466f59bf8ece7be91c73a81570a03`. Production FIDO sources and the existing provider/GetInfo tests below are unchanged from that candidate; the added test itself is uncommitted and therefore this is not candidate-bound evidence.

## Regression behavior

`GetAssertionSignedAuthenticatorDataTest.unsupported hmac-secret request signs an assertion without extension output` supplies a synthetic hmac-secret request to a real `AssertionExtensionOutputProvider`. The resulting ordinary assertion:

- has exactly the 37-byte base authenticator data and no extension-data flag;
- retains the expected incremented sign counter;
- verifies against a generated P-256 public key using `authenticatorData || clientDataHash`;
- fails verification if the extension-data flag is changed after signing.

The test clears the synthetic salt, client-data hash, assertion data, signature and signing input in `finally`.

## Validation and source identity

Command: `gradlew :feature:fido2:testAndroidHostTest --tests com.chimali.fido2.domain.usecase.GetAssertionSignedAuthenticatorDataTest --no-daemon --console=plain`

Result: **3 tests, 0 failures, 0 errors, 0 skipped**. XML is retained as `TEST-com.chimali.fido2.domain.usecase.GetAssertionSignedAuthenticatorDataTest.xml`.

Formatting command: `gradlew :feature:fido2:runKtlintCheckOverAndroidHostTestSourceSet --no-daemon --console=plain`; passed with exit code 0 from the C: worktree containing the same new test source.

| Artifact | SHA-256 |
| --- | --- |
| Modified `GetAssertionSignedAuthenticatorDataTest.kt` | `400C730F49E5843C2ECAFFDD1901E91A71577869E088A79D96D7F9C8A73476B7` |
| Existing `AssertionExtensionOutputProvider.kt` | `B704B66842D767C1A1CB48D3F0A1A62DA849D0DE86D206374927F9AC411B6E57` |
| Existing `GetAssertionUseCase.kt` | `F7FA49E78DBBDE5FF65534427F26DD10174B3C0C0CB40EA5288D7581EE3B53D7` |
| Existing `AssertionExtensionOutputProviderTest.kt` | `65A5F36D3238B1D2591828C61DEA351EC437F346064B8AB8A85564C9E53CDC0B` |
| Existing `Ctap2Fido21FlagsTest.kt` | `983060758AC4179F327F45F7F661BB2E92F4F0DA7265C7D9F72A7F666C17C422` |
| Test XML | `C3057BE2FE5A439829E83CA56A73BAF948FEBDE3C9D62651B7AA0C469659C4DE` |

The four existing FIDO production/test files above match candidate HEAD. The added regression strengthens coverage of the candidate's fail-closed behavior; it does not implement hmac-secret, prove Bluetooth HID interoperability, or close the 347-row independent review. T168 remains open.
