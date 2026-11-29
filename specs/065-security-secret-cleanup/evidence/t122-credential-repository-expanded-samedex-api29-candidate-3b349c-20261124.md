# T122 CredentialRepository expanded diagnosticRelease same-DEX probe — API 29 — 2026-11-24

## Candidate and build scope

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Product source observed: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt`, candidate SHA-256 `789B70CB0E5A6573BDF6CF5FDB14D2AF9A76B0B7836502F6B3A4A102FE4A627C`.
- Device: physical Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`.
- Target package `com.chimali.diagnosticrelease`; instrumentation package `com.chimali.diagnosticrelease.test`.
- Build command: `./gradlew.bat :app:assembleDiagnosticRelease :app:assembleDiagnosticReleaseAndroidTest -PchimaliTestBuildType=diagnosticRelease`.
- The target was non-debuggable, minified and resource-shrunk. No broad keep rules were added; the only diagnostic probe rule retains `BaselineMeasurements` for the existing direct-sink probe.
- The temporary, non-exported provider runs the probes in the target DEX. This makes the selected branches reachable in this test APK and does not prove that the exact product APK has the same reachability graph.

## Probe and observations

Instrumentation `T122DiagnosticReleaseSameDexProbeTest.aggregateFailureDiagnosticsSurviveDiagnosticReleaseR8` passed 1/1. This expanded the earlier same-DEX probe with synthetic Android SQLite failure during `saveCredential`, metadata-projection failure during `saveCredential`, and missing-table failure while `getCredentialStatistics` reads credentials.

The app-private diagnostic file contained the fixed messages `CredentialRepository: Failed to save credential`, `CredentialRepository: Failed to project credential`, and `CredentialRepository: Failed to get all credentials`. The missing-table read is logged by the read-flow owner; the statistics method then returns its empty fallback, so the observed message is not `Failed to calculate credential statistics`. Existing selected event, credential, and relying-party diagnostics also remained present. The synthetic marker was absent from the private output.

The non-debuggable target emitted none of the selected fixed repository messages under the `Fido2` Logcat tag; its process Logcat capture omitted the marker. PID-scoped Android `SQLiteLog` contained eight generic schema/SQL lines and omitted both the synthetic marker and its uppercase-hex form. Those platform messages are not attributed to the app's Kermit writer.

The consent probe did not reach `CredentialRepositoryImpl.saveUserConsent`. Constructing the synthetic `UserConsentRecord` with `RpId("https://example.com")` was rejected by `UserConsentRecord.validate()` with `IllegalArgumentException: RP ID must be a valid domain or HTTPS origin` in the minified target. The provider records `consent_fixture_constructed=false` and skips only that branch. The failure's root cause is unresolved; no save-consent diagnostic claim is made.

R8 mapping confirms `CredentialRepositoryImpl -> df0` and `Fido2Database -> vz0`. App APK SHA-256 is `2CC77268EBFF555BCAEF5EF9936218F37D3FA5BF0C21BA55F0397F90EBBE8E0B`; instrumentation APK SHA-256 is `A3D26BD5A61B231764DF1313C2AEB5DA1761245E51D9ABD6C7017287DD4FCB43`.

## Limits and conclusion

This supports the named failure paths on this API 29 device under diagnosticRelease minification without a broad keep seam. It does not establish ordinary product APK reachability, production signing, every repository branch or destination, crash rotation/fallback for these paths, other OEM behavior, provider/native retention, or iOS behavior. Consent-save remains unverified because its fixture was rejected before the repository call. The temporary provider and test sources are test-only. T122 remains open and unchecked.

## Retained artifacts

Artifacts are in `evidence/candidate-3b-t122-credential-repository-expanded-samedex-api29-20261124/`:

- `instrumentation-output.txt` SHA-256 `BE17D5BCC93DFD1C0C1D65134AF670F4C81B689E40CF1DEC549BF0A1260F24DF`.
- `same-dex-capture-logcat.txt` SHA-256 `A514DB1F5FB6C954A5409870E0393F731610E17D3488D070A1B3FAB223CB9182`.
- `device-build-facts.txt` SHA-256 `B9BFF9879C963C2DFB377C6642CD855CAC6EF3B5B3C76E30BBAFD791DDCE8636`.
- `gradle-build.txt` SHA-256 `59C87E4E4F0F3114FB3B95AF0D72801E8B407C7ED75BFF0EC62024B6E16ACFB3`.
- `sha256-build-artifacts.txt` SHA-256 `406206EA0A394364FC137826C957E2FE308B045F7C56FE76C6C591B9AD0A5FB9`.
- `r8-mapping-confirmation.txt` SHA-256 `FC9D5EBE4F4A318C8D39253709669EDED0B64D8E4EE797E75D9293919E2890CD`.
- `diagnostic-probe-r8-rules.txt` SHA-256 `A9C65913A980F263CEB835DA89563402C0DDBA85675BCBDC5A2C660D171D2721`.
- `probe-source-provider.kt` SHA-256 `5C518DDD293008B18B55A962BC5F115CC37C646CAB21858899ADF70AD3EE3D82`.
- `probe-source-instrumentation.kt` SHA-256 `84C49885531A80BE36DD78ACAD70866F103541D2A2EEA511F48EC1AF721B3828`.
- `manifest-overlay.xml` SHA-256 `738FCE633A7AC42560F788844FAC7CFCE220AC1C96DD810FBB2062ECA41DA160`.

These are test artifacts, not candidate product APKs. Temporary app and instrumentation source files were removed from the candidate worktree after capture.

## Follow-up: consent fixture diagnosis

The subsequent API 29 follow-up isolated why the expanded probe could not construct its synthetic `UserConsentRecord`: the exact RP regex returned true for the literal `String` and false for a `SensitiveText` containing the same characters. The test intentionally failed before `CredentialRepositoryImpl.saveUserConsent`; this does not provide consent-save diagnostic coverage. See `t122-user-consent-rp-validation-api29-diagnosticrelease-candidate-3b349c-20261124.md` for the candidate source identity, APK hashes, diagnostic test result and limits. A candidate implementation correction and refreshed candidate are needed before this branch can be probed; T122 remains open.
