# T122 user consent RP validation diagnosis — diagnosticRelease/API 29 — 2026-11-24

## Scope

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Product source: `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/UserConsentRecord.kt`, candidate Git blob `98a8a28c2f05f37f060fe5b3b1e6e7d4a1a27aa8` (working-file SHA-256 `373C094B1C13134687BB9FC26D15EC7C05185137F4136B9B4279AA65A40E7F8A`); `SensitiveText.kt` SHA-256 `1866FC402119E6CDCEEC600CB35AB3906F04EFA733DB69C43F3F7D95B8B8739F`.
- Device: physical Xiaomi Mi A2, Android 10/API 29, serial `2ac6876`.
- Build: minified, resource-shrunk, non-debuggable `diagnosticRelease`; same-DEX temporary provider and same-APK instrumentation. Development signing; provider changes reachability, so this is not the exact product APK.
- APK SHA-256: target `E6E71D96B76337E8DE7BFB51D1D0D14B184F9F7DACA382B0DB88E7101723CC69`; instrumentation `2A38CF2A481039C8DD6A1792EA4407BBCF6231DB2FAECF0DF9C52226FB33DFD2`.

## Result

The probe attempted to construct a synthetic `UserConsentRecord` with the public `fromText` factory, current default timestamp, a nonblank synthetic ID, and `https://example.com`. Instrumentation classified the constructor rejection using fixed validation categories; it did not include synthetic values in the result. The category was `rp_id_validation`.

A direct runtime comparison using the same RP regular expression found:

- `Regex(pattern).matches("https://example.com")` returned `true`.
- `Regex(pattern).matches(SensitiveText.copyOf("https://example.com"))` returned `false`.
- The temporary `SensitiveText` owner was erased in `finally`.

The candidate's `SensitiveText.toString()` intentionally returns a redacted placeholder. The observed comparison is consistent with the regex implementation consuming that redacted representation instead of the borrowed characters. This is an inference from the comparison and source implementation; the run did not inspect framework internals.

The instrumentation assertion deliberately failed before `CredentialRepositoryImpl.saveUserConsent` could be reached. Therefore this run is diagnostic evidence for a fixture-construction defect and **does not cover** the consent-save diagnostic branch. No branch result is promoted to Passed. The evidence supports a candidate implementation issue in RP validation for `SensitiveText`; a remediation and candidate refresh would be required before that runtime branch can be tested. This report leaves that work open.

## Cleanup and limits

The synthetic diagnostic package was absent after the run; temporary provider, manifest, and instrumentation sources were removed from the app source sets. Normal app data was not touched. The test APKs are test-only artifacts. This API 29 diagnostic does not establish production APK reachability, release signing, other destinations, other Android/OEM behavior, native retention, or iOS behavior. T122 remains unchecked.

## Retained artifacts

- `candidate-3b-t122-credential-consent-diagnosis-samedex-api29-20261124/rp-diagnostic-test-result.xml` — one test, one intentional diagnostic assertion failure; SHA-256 `AD18EA07BDCBF4B02123934D0CC471D10652E7BC78FDCDF821CB93467A093192`.
- `candidate-3b-t122-credential-consent-diagnosis-samedex-api29-20261124/probe-source-provider.kt` — SHA-256 `9664BC81B3136061C458ED689D06AE2B7A9213832C1BF7D2967033614A6DF072`.
- `candidate-3b-t122-credential-consent-diagnosis-samedex-api29-20261124/probe-source-instrumentation.kt` — SHA-256 `33AB476F26300AEF31B3AF3F6EFFCB835C407CC5A6AE014838887D52ACCBFBF8`.
- `candidate-3b-t122-credential-consent-diagnosis-samedex-api29-20261124/device-facts.txt` records the device and post-run cleanup state.
- Build and instrumentation logs are retained in `candidate-3b-t122-credential-consent-diagnosis-samedex-api29-20261124/`.
