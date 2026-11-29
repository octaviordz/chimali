# T122 API 29 delete-sequence follow-up

## Candidate and device

- Candidate: `6ca153ca3531c3336c007eec15ed63df2d21285f`
- Candidate tree: `93d837dcb5244afc3714b30745d7e13efdd2ab2e`
- `CredentialManagementViewModel.kt` SHA-256: `819A8B68650BA10773DDC452FC654B9F693B7208091DD013F36561105A61AA4D` (matches the prior candidate-bound sequence evidence)
- Device: physical Xiaomi Mi A2, API 29 / Android 10
- Synthetic marker: `SEC065_T122_6CA_FOLLOWUP_20261126`

## Procedure

Built the candidate's `diagnosticRelease` target and instrumentation APK in the isolated checkout `D:\temp\chimali-sec065-target-6ca`. The probe uses a synthetic `CredentialRepository` that returns fixed synthetic errors. Temporary keep rules preserve the ViewModel and its test seam for this diagnostic test; they do not establish production R8 behavior. A unique temporary application ID suffix (`.diagnosticrelease.t122probe`) isolated the probe from the already-installed `com.chimali.diagnosticrelease` package.

The test was run once after installation and then repeated ten additional times, scoped to the Mi A2 serial. Each invocation passed. No failure diagnostics were emitted. This follow-up did not modify the app's normal installation or use real credentials.

Build command:

```powershell
.\gradlew.bat :app:assembleDiagnosticRelease :app:assembleDiagnosticReleaseAndroidTest -PchimaliTestBuildType=diagnosticRelease --no-configuration-cache --max-workers=1
```

Test command (run 11 times):

```powershell
adb -s 2ac6876 shell am instrument -w -e class com.chimali.security.CredentialManagementViewModelDeleteFailureReleaseT122ProbeTest -e syntheticMarker SEC065_T122_6CA_FOLLOWUP_20261126 com.chimali.diagnosticrelease.t122probe.test/androidx.test.runner.AndroidJUnitRunner
```

## Results and artifact hashes

- Result: **11/11 passed**; the earlier single-delete timeout was not reproduced.
- Target APK SHA-256: `7C5495E55D653710A732A92DF1A810E869A5E74C54E996586A3EE4E083681425`
- Instrumentation APK SHA-256: `477C66FBAAA531E28FBCCECE1858277C30C69BADCC78CFC69C712286F6B21D8A`
- Repeated output JSON: `api29-repeated-probe-results.json`
- JSON SHA-256: `1D1427271F5EA01375D68FF8324D6800FD65B345957CA5948AAB8E1E6F660F71`
- Exact enhanced test source: `probe-source.kt` (SHA-256 `9285C2DC407F79237EA5789EF6DC7A25B6A1C180F925FF3283801E8BCAF265EE`). It is derived from the retained T122 sequence probe (`1ADB7485442253116D82205F078D6799D4BC00808CEE0D694D6CBB98813B48B1`) and adds repository-call/state context to the first single-delete assertion. Temporary build/proguard changes were restored after the run.
- Restored build file SHA-256: `4F15DEEAA78C299F0031E4E458EF9F7413D4549B188043A84B909469DFAB017F`
- Restored diagnostic proguard file SHA-256: `A9C65913A980F263CEB835DA89563402C0DDBA85675BCBDC5A2C660D171D2721`

## Limits and disposition

The existing anomalous timeout remains unexplained. This 11-run sequence did not reproduce it and provides no explanation for the prior state timeout. Treat the observation as intermittent and keep T122 open. The isolated R8 keep seam, development signing, and production-signed runtime remain unverified. This evidence covers only the synthetic single-delete/delete-all/pending-removal failure sequence on this API 29 device.
