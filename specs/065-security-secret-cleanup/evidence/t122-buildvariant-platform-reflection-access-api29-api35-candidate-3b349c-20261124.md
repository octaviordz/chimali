# T122 BuildVariant platform reflection access — API 29/API 35 — 2026-11-24

## Candidate and source identity

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `core/common/src/androidMain/kotlin/com/chimali/core/common/BuildVariant.kt`, candidate SHA-256 `1fce595afb70d1c765f916db5a296d3c3c79624304a0c2de952777f2bfdb0371`.
- Temporary probe source: `candidate-3b-t122-buildvariant-real-path-api29-api35-20261124/probe-source.kt`, SHA-256 `0CF3CF06D00F99BFE8D34C79D477364FDBA50B1DE0CB1CF43A19DAD77117FD83`.

## Procedure and result

The device test used the platform's real `android.app.ActivityThread` class and `currentApplication()` method. It asserted the class and method are public, the method is static, invocation returns the current `Application`, and candidate `determineAndroidDebugFlag()` matches the application's actual `FLAG_DEBUGGABLE` value.

- Physical Xiaomi Mi A2, Android 10/API 29, build `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`: 1/1 passed; XML SHA-256 `1F0E7F866C6A68EF98882F5645FB3108B293AA3C6766FCA6EC3D2655FBFD3546`.
- API 35 AOSP emulator, Android 15, build `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`: 1/1 passed; XML SHA-256 `3A9B783671B473C8BC2E34FEAA58FA673F87958558296BE4255C1EF71E70F06E`.
- The test emitted no failure diagnostic because platform access succeeded; the test is not evidence that the `IllegalAccessException` catch executed.

## Limits

This confirms ordinary public reflection access and the production result on these two cohorts. The platform did not trigger `IllegalAccessException`; that catch remains covered only by injected-exception probes, and actual platform-triggered access denial remains UnVerified. The test makes no release/R8 or wider OEM claim. T122 remains open.
