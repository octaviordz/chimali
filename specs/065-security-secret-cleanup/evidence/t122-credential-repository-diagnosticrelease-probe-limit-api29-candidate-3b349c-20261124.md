# T122 CredentialRepository diagnosticRelease probe limitation — API 29 — 2026-11-24

## Candidate and scope

- Candidate commit: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source under investigation: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt`; candidate SHA-256 `789b70cb0e5a6573bdf6cf5fdb14d2af9a76b0b7836502f6b3a4a102fe4a627c`.
- Device: physical Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`.
- This is a failed instrumentation attempt. It produced **no release diagnostic-output result** and does not demonstrate a product defect.

## Attempts and result

The same isolated aggregate-failure probe that passed in `diagnosticDebug` was tried with `diagnosticRelease` to check the non-debuggable, minified destination path. The APK builds completed, but the instrumentation could not link the separately compiled test against the optimized app classes:

1. Without extra test rules, the test failed before assertions with `NoClassDefFoundError` for SQLDelight's `AndroidSqliteDriver`, which was absent from the minified target APK.
2. A temporary targeted R8 keep set retained the SQLDelight Android driver and referenced repository, database, DAO and domain classes. The probe then failed before assertions with `NoSuchMethodError` for `Fido2Database.getSchema()`.
3. Retaining the generated database package as well moved the failure to a `NoSuchMethodError` for `Outcome.getError()` between the separately R8-processed target and instrumentation APK.

No application output, Logcat, or SQLite assertions from this release probe can be used. The temporary R8 rules and instrumentation source were removed from the candidate worktree after the attempts; the candidate product sources and original probe ProGuard file are restored to their prior state. The isolated `com.chimali.diagnosticrelease` and test packages were removed and verified absent.

## Evidence and limitation

The final JUnit XML, exact probe source, temporary keep-rule text, device/attempt facts, and final temporary APK hashes are retained in `candidate-3b-t122-credential-repo-diagnosticrelease-probe-api29-20261124/`. The final app APK SHA-256 was `a465732e7cb0fc31cbebda6eda292d0595234b717b87d1129c9b8a389c16a5d7`; the instrumentation APK SHA-256 was `5549352174c03c19132eac95354f78d6d5919e1e04cb134a46ed52d33b4c671b`. These binaries include test-only R8 keep rules and are not the frozen candidate APKs.

This limitation leaves `CredentialRepositoryImpl` release-destination behavior UnVerified. A different release probe harness is needed to avoid cross-APK R8 linkage assumptions, or the release behavior must remain explicitly unresolved. The existing API 29/API 35 debug/test configured-writer and platform SQLite results retain their narrower scopes; T122 remains open.

## Follow-up

A later broad test-only keep-seam probe passed for named aggregate and selected SQL failure branches on API 29; it observed the private writer and Fido2 Logcat with fixed messages and marker exclusion, plus generic platform SQLiteLog output. This narrows but does not remove the limitation: ordinary production-like shrink behavior remains UnVerified. See `t122-credential-repository-diagnosticrelease-api29-limited-pass-candidate-3b349c-20261124.md`.
