# Reproduction commands

The test source and test-only ProGuard file in this bundle are copied into an isolated checkout of the frozen candidate. No product source is changed.

Build the diagnostic target and instrumentation APK:

```powershell
.\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest '-PchimaliTestBuildType=diagnosticRelease' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.CredentialManagementViewModelDeleteFailureReleaseT122ProbeTest' '-Pandroid.testInstrumentationRunnerArguments.syntheticMarker=SEC065_T122_SEQUENCE_REPRO_20261124' --no-configuration-cache
```

The connected Gradle task ran the class on the attached API 29 Mi A2 and API 35 AOSP emulator. The final five-run API 29 repeat used the built APKs and explicit serial scoping:

```powershell
adb -s 2ac6876 push app-diagnosticRelease.apk /data/local/tmp/sec065-t122-sequence-target.apk
adb -s 2ac6876 push app-diagnosticRelease-androidTest.apk /data/local/tmp/sec065-t122-sequence-test.apk
adb -s 2ac6876 shell pm install -r -t /data/local/tmp/sec065-t122-sequence-target.apk
adb -s 2ac6876 shell pm install -r -t /data/local/tmp/sec065-t122-sequence-test.apk
adb -s 2ac6876 shell am instrument -w -e class com.chimali.security.CredentialManagementViewModelDeleteFailureReleaseT122ProbeTest -e syntheticMarker SEC065_T122_SEQUENCE_REPRO_20261124 com.chimali.diagnosticrelease.test/androidx.test.runner.AndroidJUnitRunner
```

The final `am instrument` command was repeated five times. Afterward, only the two diagnostic package IDs and the uploaded temporary APK paths were removed.
