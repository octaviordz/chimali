# Candidate 3b configured-writer Android instrumentation disposition — 2026-11-23

- Candidate commit/tree: 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Inventory usage: U-DIAG-CONFIGURED-FIDO-TEST-001 — app/src/androidTest/kotlin/com/chimali/security/ConfiguredFidoDiagnosticPrivacyTest.kt; candidate source SHA-256 7e4704c37e2173a861613f8ffbd1de2d37c87ce803aafdfc54f90e857f94bf67.
- Test method: ConfiguredFidoDiagnosticPrivacyTest.configuredWritersRedactSyntheticValuesAndOmitThrowableDetails.
- Candidate diagnosticRelease APK pair and test APK identities are detailed in diagnostic-output-candidate-3b349c-20261122.md; the four cohorts used that exact candidate-derived APK pair.

| Cohort | Suite result | Retained XML |
|---|---|---|
| isolated API 35 AVD | 2/2 passed | `specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/TEST-candidate3b-isolated-api35.xml` (SHA-256 `914CCAC2BCA998182CE0732E3BC3B29655539A07F188521EADF6C0A304919A81`) |
| existing API 35 AVD | 2/2 passed | `specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/TEST-existing-emulator-api35.xml` (SHA-256 `06F40BFA5B882F46D217AC107A6D9D9FEFF239C55DD5010F27A0DEA30F5EBCC2`) |
| Mi A2/API 29 | 2/2 passed | `specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/TEST-mi-a2-api29.xml` (SHA-256 `A5C6E061A8081A49123F2ED99882C3C5E7A5B7D7C2E1E5DB300FF297A1C04040`) |
| Moto G Stylus/API 33 | 1 passed, 1 failed | `specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/TEST-moto-g-stylus-api33.xml` (SHA-256 `A840644A82BCBC6F48CA458FCF19E57F6ED26003F78B797ECFD34F7E09DB3000`) |
Scope is limited to the configured Android writer test on these four cohorts. This does not establish every diagnostic emitter/destination or iOS/native behavior; T122 remains open.
# Candidate 3b configured-writer Android instrumentation disposition — 2026-11-23

- Candidate commit/tree: 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Inventory usage: U-DIAG-CONFIGURED-FIDO-TEST-001 — app/src/androidTest/kotlin/com/chimali/security/ConfiguredFidoDiagnosticPrivacyTest.kt; candidate source SHA-256 7e4704c37e2173a861613f8ffbd1de2d37c87ce803aafdfc54f90e857f94bf67.
- Test method: ConfiguredFidoDiagnosticPrivacyTest.configuredWritersRedactSyntheticValuesAndOmitThrowableDetails.
- Candidate diagnosticRelease APK pair and test APK identities are detailed in diagnostic-output-candidate-3b349c-20261122.md; the four cohorts used that exact candidate-derived APK pair.

| Cohort | Suite result | Retained XML |
|---|---|---|
|  | 2/2 passed | `specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/TEST-candidate3b-isolated-api35.xml` (SHA-256 `914CCAC2BCA998182CE0732E3BC3B29655539A07F188521EADF6C0A304919A81`) |
|  | 2/2 passed | `specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/TEST-existing-emulator-api35.xml` (SHA-256 `06F40BFA5B882F46D217AC107A6D9D9FEFF239C55DD5010F27A0DEA30F5EBCC2`) |
|  | 2/2 passed | `specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/TEST-mi-a2-api29.xml` (SHA-256 `A5C6E061A8081A49123F2ED99882C3C5E7A5B7D7C2E1E5DB300FF297A1C04040`) |
|  | 1 passed, 1 failed | `specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/TEST-moto-g-stylus-api33.xml` (SHA-256 `A840644A82BCBC6F48CA458FCF19E57F6ED26003F78B797ECFD34F7E09DB3000`) |

The configured writer method and the rotation/fallback method passed on the isolated API 35 AVD, existing API 35 AVD and Mi A2/API 29. On Moto/API 33, the rotation/fallback case passed, but configuredWritersRedactSyntheticValuesAndOmitThrowableDetails failed its broad Logcat assertion after app-private INFO/WARN redaction and throwable-omission checks had passed. The UID-scoped follow-up found no app or instrumentation UID marker/run-ID hit; the full-buffer run-ID hit was the adbd instrumentation command line. The broad JUnit result remains Failed/Unverified for that cohort and is not promoted to a pass.

Scope is limited to the configured Android writer test on these four cohorts. This does not establish every diagnostic emitter/destination or iOS/native behavior; T122 remains open.
