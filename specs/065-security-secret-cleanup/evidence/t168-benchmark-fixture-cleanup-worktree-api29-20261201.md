# T168 benchmark fixture cleanup — modified-worktree API 29 run

Date: 2026-12-01

## Result

The credential-list macrobenchmark now clears app data in an `@After` teardown. It refuses to run that clear unless the configured target package is exactly `com.chimali.benchmark`, the isolated benchmark application ID. The benchmark test passed **1/1** on the physical Xiaomi Mi A2 / API 29 device, completing five measured iterations. A passing test also confirms the teardown received `Success` from `pm clear`. The synthetic fixture uses twelve `Benchmark Credential` titles and `SyntheticOnly-` password values.

The benchmark target package is dedicated to this run and isolated from the regular `com.chimali` package. The teardown clears all data in that isolated package, including the synthetic fixture. The target package was absent after Gradle completed the connected test task.

## Identity and retained results

- Base HEAD: `0fef38a219f01d17fe438899b45caf523c5b033f` / tree `eef13cad10e47524ed318f00be5c1036ead71a09`; source tree was modified, so this is not candidate-bound evidence.
- Device: Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`, fingerprint `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`.
- Command: `ANDROID_SERIAL=2ac6876 .\gradlew.bat :macrobenchmark:connectedBenchmarkAndroidTest --no-configuration-cache --console=plain`.
- Compile/style command: `:macrobenchmark:compileBenchmarkKotlin :macrobenchmark:ktlintCheck --no-configuration-cache --console=plain` (passed).
- Test XML: `macrobenchmark/build/outputs/androidTest-results/connected/benchmark/TEST-Mi A2 - 10.xml`, SHA-256 `AF3F326BE6F44FB54D9AF39EFC6D3D93D7A8C721F93152BA656DAEA2298AC6FB`.
- Modified benchmark source SHA-256: `B7BE8CB1FC9F1750A17EA08E5CE1A53EAB26428EAD0957062E9EC7C83C25F36F`.
- App benchmark APK SHA-256: `9579641955E1C2C3E1E6A07C033BC62904AB16FF334B456609A3066319EEA89E`.
- Macrobenchmark instrumentation APK SHA-256: `CF05CA43E9F34972FF2322A7B2AB89709CC4D8340EE2F199A60BD730582F5583`.

## Limits

This is one synthetic run on one API 29 device and a modified worktree. It verifies the benchmark fixture teardown path, not production vault deletion, production signing, all database cleanup paths, or physical/native/provider erasure. The historical `0fef38a` candidate does not contain this teardown change. The original reviewer disposition is unchanged; the refreshed candidate and supplemental independent review remain necessary. T168 remains open.
