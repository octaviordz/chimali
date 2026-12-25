# Build and device execution record

The APK was built from a clean worktree at candidate `0b139441ec979d312f070d50bc5c48bc1b2038aa` / tree `99852c63a4aacb6b9f6d125a8f028a2142a23471`, parent `04afa4ca0975e0b218744989d800b4b2d386498a`.

Build command:

```text
./gradlew :feature:fido2:assembleAndroidDeviceTest --no-daemon --console=plain --rerun-tasks
```

The successful output is in `gradle-assemble.txt`; the earlier `classes.jar` lock failure and resolution are preserved in `failed-assemble-classesjar-lock.txt`. Toolchain version transcripts are `gradle-version.txt` and `java-version.txt`. The APK SHA-256 is `6f2333c69e5c015a8bae829746d82adc1e2abc972ef1ab6b0b00634d2a48e064`, size 163,352,780 bytes. Before execution, the same hash was independently retrieved from the installed package on both devices.

The Motorola peer instrumentation started before the Nokia client invocation. The peer remained in its 240-second advertising window; Nokia completed its 50-cycle test in 40.765 seconds. The peer later exited successfully. Its filtered terminal log records only one accepted connection, one disconnect callback, and zero failed status callbacks. No unsanitized device logs are included.

Cleanup restored Nokia Bluetooth to its original off state, left Motorola Bluetooth on, and removed `com.chimali.fido2.test` from both devices. `device-postflight.txt` confirms no installed package path remains.
