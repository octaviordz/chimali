# Exact build, install, and probe commands

```powershell
.\gradlew.bat :app:assembleDiagnosticDebug :app:assembleDiagnosticDebugAndroidTest -PchimaliTestBuildType=diagnosticDebug --console=plain --no-daemon
adb -s 2ac6876 install -r app/build/outputs/apk/diagnosticDebug/app-diagnosticDebug.apk
adb -s 2ac6876 install -r app/build/outputs/apk/androidTest/diagnosticDebug/app-diagnosticDebug-androidTest.apk
adb -s 2ac6876 shell am instrument -w -e class com.chimali.security.BleNotificationWriterConfiguredOutputT122Test com.chimali.diagnosticdebug.test/androidx.test.runner.AndroidJUnitRunner
```

After capture, the isolated packages were removed:

```powershell
adb -s 2ac6876 uninstall com.chimali.diagnosticdebug.test
adb -s 2ac6876 uninstall com.chimali.diagnosticdebug
```

The retained Logcat excerpt was filtered to the test PID and run sentinels. The private-file excerpt contains only fixed `BleNotificationWriter` warning/error lines.
