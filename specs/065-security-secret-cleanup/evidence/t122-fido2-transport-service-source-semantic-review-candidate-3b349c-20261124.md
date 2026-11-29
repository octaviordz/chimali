# Fido2TransportService diagnostic source semantic review — candidate 3b

## Scope and identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt`.
- Candidate SHA-256: `49b53662bd1eb2af38236e1c6ce3ea68970e93172819bf4ebe4c6009a4481006`.
- Source diff against candidate: empty.
- Method: inspected the six Logger sites, the failure helper and nearby notification surfaces, then compared with the retained candidate-bound service output probes. Implementer source inspection, not independent acceptance.

## Diagnostic findings

- Four `Result<Unit>` failure branches map a closed `TransportLifecycleFailure` enum to fixed connect/disconnect/retry labels. The helper checks only `isSuccess`; it does not read or stringify the failure cause.
- The foreground-permission rejection and active-service INFO messages are fixed literals. None logs the incoming action, `Intent` extras, transport result, transport exception, UI event, peer address/name, RP/user identity, credential, or packet data.
- The source-specific API 29/API 35 service tests observe selected lifecycle failure labels and successful active-service output through the configured private writer and Logcat. Release-derived tests use a diagnostic package and same-DEX synthetic provider, so they do not establish ordinary product-APK reachability/signing. The permission-rejection probe is API 35-only because its runtime permission is API 31+.

## Adjacent notification surface

This source also builds two distinct notification types, which are not Kermit diagnostics:

- The foreground transport notification uses fixed title/text/action content.
- The private authentication-request notification shows fixed registration text or, for authentication, the RP ID via `rpIdForTextBoundary()`. It sets `VISIBILITY_PRIVATE` and supplies a fixed generic public version instructing the user to unlock Chimali. This is an intentional UI/platform text boundary and can reveal the RP to a user viewing the unlocked device; it must not be mischaracterized as a log-output claim. Its full notification/lock-screen privacy acceptance is outside the direct writer probes and should be evaluated under the applicable UI boundary and notification requirements.

## Limits

This source review supports that the service's six Logger calls use fixed labels and do not forward operation causes or request/identity values. Runtime branch probes remain synthetic and selected; production signing/mapping, normal product reachability, physical API 35 OEM, sticky restart, all lifecycle branches, notification retention/lock-screen behavior, service-path rotation/fallback, iOS/native, and independent review remain open. T122 remains open.

## Cross references

- `evidence/t122-fido2-transport-service-diagnosticrelease-failure-branches-api29-api35-candidate-3b349c-20261124.md`
- `evidence/t122-fido2-transport-service-permission-rejection-diagnosticrelease-api35-candidate-3b349c-20261124.md`
- `evidence/t122-fido2-transport-lifecycle-failures-configured-api29-api35-candidate-3b349c-20261123.md`
