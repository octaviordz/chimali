# T122 CTAP GetAssertion configured Logcat probe — API 29 — 2026-11-24

## Candidate and source identity

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandler.kt`; SHA-256 `380D96C0F38BF60375B5C34BB0A88D6D9627B479B32016610540A66786C5EBD9`, matching candidate source identity.
- Device: physical Xiaomi Mi A2, Android 10 / API 29, MIUI build `QKQ1.190910.002 V11.0.28.0.QDIMIXM`.
- Build: KMP Android device-test debug/test APK; this is not release or product-signed evidence. Instrumentation APK SHA-256: `5A0BF65D3E97A5D3CC7844AF28E2B817F0FE616CF112B2A87E045F4C9BCF58BC`.

## Procedure and result

Repeated the two retained candidate 3b instrumentation probes on the physical API 29 device, serially, with the production `Fido2Initializer` configuring the diagnostic writers. Each Gradle invocation completed successfully with one test, zero failures, zero errors and zero skips.

1. `Ctap2GetAssertionConfiguredT122ProbeTest.noCredentialDiagnosticUsesConfiguredLogcatWithoutRpAssociation` encoded a synthetic RP request and returned no candidate credentials. The fixed `NO_CREDENTIALS` diagnostic appeared in process Logcat, and the test asserted that the synthetic RP marker was absent.
2. `Ctap2GetAssertionMoreBranchesT122ProbeTest.busyAndIoFailureDiagnosticsUseConfiguredLogcatWithoutDetails` checked the `CHANNEL_BUSY` response and injected an `IOException` containing a synthetic marker during candidate lookup. The fixed busy and generic I/O diagnostics appeared in process Logcat, the generic error response was checked, and the test asserted that the RP and exception markers were absent.

Both runs therefore reproduce the three selected handler paths on API 29 that were previously observed on API 35. The sanitized excerpts contain only the fixed Fido2 diagnostic lines. The retained JUnit XML and test sources preserve the assertions, including marker absence.

## Scope limits

This adds one physical API 29 configured-Logcat cohort for the named no-credential, busy-lock and credential-lookup I/O branches. It does not verify private-file routing, release/minified behavior, other handler branches, other physical devices or OEM Logcat retention. It does not establish broader T122 completion.

The temporary test-source copies were removed after capture; the retained probe sources remain under `evidence/t122-probe-sources-candidate-3b349c-20261123/`. The instrumentation packages were absent from the Mi A2 package list after Gradle completed. No candidate production source was changed.

## Retained artifacts

All paths below are relative to `evidence/candidate-3b-t122-ctap-get-assertion-api29-20261124/` unless otherwise stated.

| Artifact | SHA-256 |
|---|---|
| `device-facts.txt` | `BAE69B56703CF2E00C1D89BDABD96B47B3CFC63B8DC217BD35094E4188E2188A` |
| `configured-run-facts.txt` | `14B68D892E77A06F1E0847F473CCF479C9006AA3C95ACCB255C05119A40EFF13` |
| `configured-logcat-sanitized.txt` | `613F009B9372207C0656257C5B7472AE6E3056AB5EC9FCE829AE3E803D49A5D3` |
| `TEST-Ctap2GetAssertionConfiguredT122ProbeTest.xml` | `0B409A0F8DDB7A1CE0415A624E6516BEF4EE7C8B5B41184F53F6CEFF6C7937C5` |
| `busy-io-run-facts.txt` | `2881A79EFBC907CFF3BED23CE3AC72F93B15ABE965935E0E8E4DC69C30930F13` |
| `busy-io-logcat-sanitized.txt` | `7E86757DF221BCDA41384A7EB990823D8CA8437C639B6E64858AC5686ECF2BE5` |
| `TEST-Ctap2GetAssertionMoreBranchesT122ProbeTest.xml` | `644DD69F1C2B890CF94A84F05F9F2816757A58103E338C6FC58FF1F640A7AA8C` |
| Retained probe source `t122-probe-sources-candidate-3b349c-20261123/Ctap2GetAssertionConfiguredT122ProbeTest.kt` | `6855F7516C4467F361DA2133A94FF9E57950468131BC4C4A45D57101ADE09899` |
| Retained probe source `t122-probe-sources-candidate-3b349c-20261123/Ctap2GetAssertionMoreBranchesT122ProbeTest.kt` | `0969FC7A1E63291FD6C2866DCC9AE4B8328760630DBC8562237C89FE768BFFC1` |
