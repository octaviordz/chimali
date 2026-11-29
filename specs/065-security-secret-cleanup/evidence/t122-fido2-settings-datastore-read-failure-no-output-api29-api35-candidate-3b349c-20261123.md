# FIDO2 settings DataStore read failure — candidate 3b

- Frozen candidate commit/tree: 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt; SHA-256 FB2672C1A31D3C980FECB2E049F4C9A279D8210FCDF5273D7487BA5DA25BFBE7.
- Temporary instrumentation source SHA-256: BF54AAFAD2F9EB090A83F3B1E99DCCDF97DB418DA81A90EE358375C386D9BF5.
- Instrumentation APK SHA-256: 69BC15A96A4C469B8E282E3D6CE7F095E11F773705A96AEA7037FD721B83B5AC.

## Procedure and result

A DataStore flow threw a synthetic IOException before repository execution could open legacy encrypted preferences. The test asserted that the same exception and message propagated, and that the synthetic marker and legacy-open fallback diagnostic were absent from both the configured private crash file and process Logcat. It passed on both cohorts:

| Cohort | Result | JUnit XML SHA-256 | Sanitized process Logcat SHA-256 | Device facts SHA-256 |
|---|---|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed; zero failures/errors/skips | 3C84243316C3AF2C5C2E052DC8CDABDF199739C706CE9D16F196538C36ECCDB6 | 54074B7B0A940B52FDBA29E0D6EB6E8AC248D0B2D5DE18BBFC3274CFDEC447E0 | 317FE0B74BB1DE26AC934E9327D583461C4257921599AE8491E23F6AEA417FEB |
| API 35 AOSP Android ATD x86_64 emulator | 1/1 passed; zero failures/errors/skips | A487289B3AC4B138AD38923C71C7A9DBBC6D47C9E6A35247C9A423F2BF7A045D | 5A54EE1C6B2529F77BC3E554B8563AB051360C941C950DE169F932BA1FA7793A | 20DB4F44E95F92201B370F9E30C64B36CAECFDDE4019EB6777EBB473F3F3B612 |

The retained Logcat files contain only the test runner start/finish lines. The test itself inspected process-scoped output before and after the operation. No product source was changed.

## Scope limits

This establishes only that the DataStore initial-read IOException propagates without a diagnostic from this repository method on the two tested cohorts. It does not cover downstream callers that may log the propagated exception, other DataStore failure types, release routing, rotation/fallback, or provider/native retention. This result is not a blanket T122 pass.

Supporting artifacts are in candidate-3b-t122-fido2-datastore-read-failure-api29-api35-20261123. The temporary test source was removed from the product source tree after the runs.