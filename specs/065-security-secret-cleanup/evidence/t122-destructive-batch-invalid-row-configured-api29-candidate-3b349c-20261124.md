# T122 destructive credential invalid-row configured Logcat probe — API 29 — 2026-11-24

## Candidate and source identity

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/DestructiveCredentialBatchReader.kt`; SHA-256 `1660784396BC9433B5E3A0F47D5F96FB164B10FE6CC521EBFE1262A14D15964B`, matching the candidate disposition identity.
- Device: physical Xiaomi Mi A2, Android 10 / API 29, MIUI build `QKQ1.190910.002 V11.0.28.0.QDIMIXM`.
- Build: KMP Android device-test debug/test APK; this is not release or product-signed evidence. Instrumentation APK SHA-256: `751358C7DB7B288080DFF3029D7FFA4971D4C582D9AA83D8660FEA702A5A138B`.

## Procedure and result

Ran the retained candidate 3b `DestructiveCredentialBatchReaderInvalidRowT122ProbeTest` on the physical API 29 device with `Fido2Initializer` configuring the diagnostic writers. The invocation completed successfully: one test, zero failures, zero errors and zero skips.

The test passed a synthetic malformed credential row containing marker-bearing RP and user text through the production reader. It verified a `DomainError.ValidationError` with a cause-free fixed message; the configured Fido2 Logcat contained the fixed `CredentialRepository: Invalid record in destructive credential batch` warning and omitted both synthetic markers. It also verified the row's RP and user-ID arrays were zeroed.

## Scope limits

This is one physical API 29 debug/test configured-Logcat invalid-row branch. The other enumeration, lookup-key, hydration and SQL branches retain their separately documented coverage; this run does not establish release/private-file routing, all logger destinations, other OEM behavior or broader T122 completion.

The temporary instrumentation source copy was removed after capture. The retained probe source remains at `evidence/t122-probe-sources-candidate-3b349c-20261123/DestructiveCredentialBatchReaderInvalidRowT122ProbeTest.kt`. Gradle removed the instrumentation packages after the run. No candidate production source was changed.

## Retained artifacts

All paths below are relative to `evidence/candidate-3b-t122-destructive-batch-invalid-row-api29-20261124/` unless otherwise stated.

| Artifact | SHA-256 |
|---|---|
| `device-facts.txt` | `B74D6CE8134A0A8D81BE602C194A83F4350A4DA99DF33094AFBEE18ED8B71E92` |
| `run-facts.txt` | `94DDFD2CD523902528638CCA399E78368B67B1AF3AF0445A683D14A1E006D72D` |
| `logcat-sanitized.txt` | `5B827791F3109FD0595083C6D29F5EED071C1B4B8CA74A1CFEFB0D2DFC9FDBF2` |
| `TEST-DestructiveCredentialBatchReaderInvalidRowT122ProbeTest.xml` | `3783031F0BE1123F09BFC34E6508E16C7DB74956AC9F2B2EA3514E39D0DBBC8A` |
| Retained probe source `t122-probe-sources-candidate-3b349c-20261123/DestructiveCredentialBatchReaderInvalidRowT122ProbeTest.kt` | `B33FECE9C2C9FC42173B5A078B9719381CBF851A66A69767856F24433116CDFA` |
