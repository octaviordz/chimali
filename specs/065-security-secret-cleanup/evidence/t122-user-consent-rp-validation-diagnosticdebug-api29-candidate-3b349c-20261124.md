# T122 user consent RP validation diagnosis — diagnosticDebug/API 29 — 2026-11-24

## Scope

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Product source: `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/UserConsentRecord.kt`, Git blob `98a8a28c2f05f37f060fe5b3b1e6e7d4a1a27aa8`; `SensitiveText.kt` is unchanged candidate source.
- Device: physical Xiaomi Mi A2, Android 10/API 29, serial `2ac6876`.
- Build: isolated, debuggable `diagnosticDebug` package `com.chimali.diagnosticdebug`; no temporary provider and no minification. Normal app data was not touched.
- APK SHA-256: target `A49805A6BBEE62FA89C86C169D017C711DC57B55E98A8D80BCDED4CC6BCE7E63`; instrumentation `539CACD9598FE9FF99837521CAF8E0B67AF5821A3F39D60B329B295F199E5078`.

## Result

The focused diagnostic instrumentation test passed 1/1 with zero failures, errors, or skips. It confirmed that the same RP pattern accepts the literal `String` and rejects an equivalent `SensitiveText`; `UserConsentRecord.fromText` throws the fixed `RP ID must be a valid domain or HTTPS origin` validation error. The test intentionally asserts this mismatch to distinguish runtime behavior from R8 optimization. It is a diagnostic observation, not a regression acceptance test.

Together with the prior minified `diagnosticRelease` result, this shows that the mismatch reproduces in both unminified and release-derived builds on API 29. The evidence therefore rules out R8 as a necessary cause. Since `SensitiveText.toString()` returns a redacted placeholder and the model passes its `CharSequence` directly to `Regex.matches`, the result is consistent with Android's regex path matching that redacted representation. That explanation is an inference from the observed contrast and source; framework internals were not inspected.

The consent record was rejected before `CredentialRepositoryImpl.saveUserConsent` could execute. This adds no consent-save destination coverage; that branch remains Unverified. The next code change and probe would need a refreshed candidate. No production source was changed in this run.

## Cleanup and limits

The isolated diagnostic package was absent after the instrumentation task, and its temporary test source was removed. The APKs are test-only. This proves only the matcher/model behavior on one physical API 29 device and does not establish production APK reachability, release signing, other API/OEM behavior, persistence/provider/native retention, or iOS behavior. T122 remains unchecked.

## Retained artifacts

- `candidate-3b-t122-credential-consent-diagnosticdebug-api29-20261124/SensitiveTextRpValidationDiagnosticTest.kt` — SHA-256 `65F9F3595A5708A26596F4AE8363B1A1CFCBFDA7D063F899CBE614DDDFD86FDC`.
- `candidate-3b-t122-credential-consent-diagnosticdebug-api29-20261124/TEST-Mi-A2-10.xml` — SHA-256 `847387DE9680F7EFCE78AA0A13CAF5BBFE0D86BB9910FF93AF67784978028312`.
- `candidate-3b-t122-credential-consent-diagnosticdebug-api29-20261124/build-test-facts.txt` and `device-facts.txt` record the commands, outcomes, cohort and cleanup state.
