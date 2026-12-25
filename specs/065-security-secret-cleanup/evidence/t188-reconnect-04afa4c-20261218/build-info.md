# Build and test environment

- Gradle: 9.6.0 (`gradle-version.txt`), Kotlin Gradle plugin 2.3.21.
- Java: Microsoft OpenJDK 25.0.5.1 LTS (`java-version.txt`).
- Host: Windows 11 x64.
- Clean detached build checkout: `D:\temp\t188-reconnect-run-04afa4c`, exact candidate commit/tree in `candidate.json`.
- Build command: `:feature:fido2:assembleAndroidDeviceTest --no-daemon --console=plain --rerun-tasks`.
- APK SHA-256: `bc895b6997c82cafa656dd7ccebeb6ddda310353c5ecb04dda934e9ff04f7549`; size 163,352,780 bytes.
- The APK binary is omitted from this packet; `apk-provenance.txt` records the local and installed hashes.
- Harmless build output warnings are retained in `gradle-assemble.txt`: the existing `shrunkDebug` configuration warning, manifest permission merge warning, duplicate MockK namespace warning, inability to strip selected native libraries, and Gradle 10 deprecation notice.
