# T181/T188 legacy FIDO API ownership supplement

This focused, device-free packet is bound to candidate commit `d5d14e01e6dea89223c7bcee47aeb805390de182`, tree `4738091d370d58a63f7a6f2a014c84c76d5efc5d`, on branch `codex/t189-consent-registration-fix`.

It requests independent dispositions for three legacy FIDO ownership rows that remain open in the T181/T188 records:

- `USAGE-U-FIDO-LEGACY-REPOSITORY-API-OWNER-001`
- `USAGE-U-FIDO-LEGACY-SERVICE-API-OWNER-001`
- `USAGE-U-FIDO-LEGACY-SERVICE-IMPL-OWNER-001`
- `USAGE-U-FIDO-LOG-WRITER-002`

## Evidence

The packet includes the exact committed source for the repository/service API, adapter implementation, and focused tests. `Fido2ServiceImplCredentialFlowOwnershipTest` composes the actual `Fido2RepositoryImpl` and `Fido2ServiceImpl` with a synthetic credential flow. It observes that the collector receives the same mutable credential owner, erases it, then throws cancellation; the test confirms the sensitive text buffers are zero and cancellation propagates. This supports a narrow flow-transfer and collector-cleanup claim. It does not show that every consumer erases emitted owners, that the producer can erase an owner after a successful transfer, or that all UI, device, or production paths are safe.

`Fido2RepositoryImplRegistrationTest` verifies the legacy registration adapter fails closed instead of fabricating a credential identifier. It is separate from the flow ownership behavior and should only be used for that narrow legacy endpoint claim.

The logging evidence includes a direct capturing-delegate assertion for `PrivacyScrubbingLogWriter`, plus exact-candidate host suites for `LocalCrashReportingLogWriter` and `PrivacyLogScrubber`. The assertions verify synthetic markers do not reach the captured writer or local test log, throwable message/cause/stack details are omitted, and untrusted tags are not persisted. This is host-level output evidence; it does not prove Android logcat/system destinations, production configuration, R8 behavior or device-specific filesystem behavior.

All five JUnit XML reports were emitted by the repository's successful full local pre-commit pipeline on the staged source contents that became the bound commit. The ownership test reports `1/1` passed; the legacy registration test reports `1/1` passed; the two local log-writer suites report `12/12` and `4/4` passed; and the scrubber suite reports `8/8` passed. Total: `26` tests, `0` failures, `0` errors, `0` skips. The Git tree and source blob bindings let the reviewer verify those exact sources. The standard wrapper rerun was unavailable afterward because its Gradle distribution lock reported access denied; invoking the installed Gradle directly failed to load `native-platform.dll`. No post-commit rerun is claimed.

## Limits

These are host/JVM synthetic-data results. They do not establish physical BLE/HID behavior, Android device behavior, iOS behavior, production R8/signing, provider/OS retention, heap reachability, hosted integration, canonical coverage, release readiness, or task closure. T181 and T188 remain open pending eligible independent review and their broader criteria. No publication or promotion decision is included.

Verify packet integrity with `python verify_packet.py`. If the candidate checkout is available, also run `python verify_packet.py --repository <checkout>` to verify the exact commit tree and committed source blobs.
