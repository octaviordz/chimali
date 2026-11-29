# Credential deletion sequence check — candidate 6ca153ca

## Candidate and production source

- Candidate commit: `6ca153ca3531c3336c007eec15ed63df2d21285f`.
- Candidate tree: `93d837dcb5244afc3714b30745d7e13efdd2ab2e`.
- The candidate worktree was clean before and after the run; the temporary test source and temporary R8 keep rules were removed/restored.
- `CredentialManagementViewModel.kt` SHA-256: `819A8B68650BA10773DDC452FC654B9F693B7208091DD013F36561105A61AA4D`.
- Temporary probe source was based on the prior sequence-retry probe; SHA-256 `1ADB7485442253116D82205F078D6799D4BC00808CEE0D694D6CBB98813B48B1`. It used synthetic repository failures and a fixed synthetic marker.

## Build and procedure

The isolated `diagnosticRelease` target was non-debuggable, R8-minified and resource-shrunk, signed with the development key, and installed under `com.chimali.diagnosticrelease`. To preserve the reflection-driven test seam for this probe, temporary R8 keep rules preserved the `CredentialManagementViewModel`, its deletion use cases, repository interface, `CredentialId`, and result types. They were added only for the diagnostic build and the tracked candidate configuration was restored after the run. These rules alter optimization for the exercised classes and do not establish production R8 behavior.

Command (with the temporary probe source in `app/src/androidTest/kotlin/com/chimali/security/`):

```powershell
.\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest `
  '-PchimaliTestBuildType=diagnosticRelease' `
  '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.CredentialManagementViewModelDeleteFailureReleaseT122ProbeTest' `
  '-Pandroid.testInstrumentationRunnerArguments.syntheticMarker=SEC065_T122_6CA_REPEAT_20261126' `
  --no-configuration-cache --max-workers=1
```

The connected run passed 1/1 on physical Mi A2/API 29 and 1/1 on API 35 AOSP emulator. After that run, direct API 29 repeats using the first test APK had 1 single-delete state timeout (`error == null`) followed by 4 passes. The failing invocation did not capture repository-call or private-log state; `am instrument` returned shell exit code 0 even though JUnit reported failure. A diagnostic version of the probe changed only the failure assertion text to include repository calls, final state, and appended private-log text if the assertion failed. With the same target APK and a different test APK, one fresh-install run plus ten further runs passed (11/11); no additional diagnostics were emitted because the failure did not recur. These passes do not explain or erase the earlier failure, which occurred at the single-delete stage rather than the previously reported delete-all stage.

## Artifacts and hashes

- API 29 connected JUnit XML: `TEST-Mi-A2-API29.xml`, SHA-256 `A36824C979B4B767E849E67469D116BC9D1459E766A6F3706342F19D40962457` (1 passed, 0 failed).
- API 35 connected JUnit XML: `TEST-API35-emulator.xml`, SHA-256 `4145EA69FB69A12744C14628BDD7F8FB053ADE9B1CC2C4484E28F6D9AB63E58C` (1 passed, 0 failed).
- Five direct API 29 runs: `api29-five-direct-repeats.txt`, SHA-256 `031FAB2400C7CA131F4E01F1C71E358C62B5D9FA90A5D760015F0847E4B59A2F` (1 failed state assertion, then 4 passed).
- First diagnostic instrumentation APK SHA-256 `87B148C3DBF2486FF117D4818205B96ABCD34DA63C381D919CBE68E9090CD8BF`; enhanced diagnostic instrumentation APK SHA-256 `4B2A1DB8BB3FE89205B990A91636D7AFA63F701776DDED132C2D8D6C4D2B13BE`. Both used target APK SHA-256 `8B8A0DDAB7D2D21258005B00F350F95185C53A7913D4638C4870431F12BC4493`.
- Enhanced diagnostic API 29 single run: `api29-enhanced-single-run.txt`, SHA-256 `8409C97B645887A02D02476704ECFC34E1606BD26D8953FE8A3EE0B7CBCB066A` (1/1 passed). Ten enhanced diagnostic repeats: `api29-enhanced-ten-repeats.txt`, SHA-256 `475D4B57666ADE03882494900F9C3DF355474E1ADCBE3D3FC92B1E2387BDD6B4` (10/10 passed). No probe failures occurred in these 11 invocations.

The isolated diagnostic packages were uninstalled after the direct repeats; no normal Chimali package was modified.

## Disposition

This adds candidate-6ca evidence but does **not** explain the earlier API 29 composite deletion stall. A connected run passed, while one of the first five direct repeats failed at the single-delete step; the enhanced diagnostic probe then passed 11/11 attempts without reproducing the failure. Preserve the first failure as an unresolved intermittent ViewModel/test observation; do not classify it as a harness issue. Row 54 remains open. The temporary keep seam and development signing also leave production R8/signing behavior unverified.


