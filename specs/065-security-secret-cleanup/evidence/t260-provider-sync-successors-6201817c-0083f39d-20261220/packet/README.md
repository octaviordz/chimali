# T260 provider runtime successor review packet

This packet asks for separate independent dispositions on the original reviewed app candidate `6bc58586` and the successor app candidate `0083f39d`. It records a failed exact-6bc runtime attempt and a successful release-configured, test-signed run on 0083. The results are not interchangeable.

## Candidate identities

- Original app candidate: `6bc58586fa92ef65ca798495268f2421deab24a5`, tree `eee83212ac76b1727cfa003a169216c8b679cfe0`, parent `04afa4ca0975e0b218744989d800b4b2d386498a`.
- Successor app candidate: `0083f39dbed8e97ce46216a518c3b9829a1fa10d`, tree `8c2c7f96c1785a25970fbe778199ecb56476cfd0`, parent `6201817c2950f59df38e83a050bf1ce14d77731a`.
- Intermediate remediation candidate: `6201817c2950f59df38e83a050bf1ce14d77731a`, tree `100ec722d5c52853fb9d61728f44b331892c9bcf`.

The original 6bc packet is preserved byte-for-byte at `prior-inputs/t260-runtime-review-packet-6bc58586-20261220.zip`, SHA-256 `bc75d2e6897e71e1aa8af5363c45b90141ab540fc1a360195bd06292110abae9`. Its prior reviewer request and 3/4 failure remain applicable only to 6bc.

## Findings in brief

- Exact 6bc runtime: the final v4 attempt executed four tests, three passed and one failed at provider-instance identity; the ML-DSA operation did not run. The full prior packet contains command/output, artifact bindings, overlays and failure evidence.
- 620 intermediate: an instrumentation harness error invoked the newly instance-synchronized R8 method with a null receiver; this is preserved as an intermediate failed attempt and is not treated as product evidence.
- 0083 successor: the app and separately identified test APK were built from the exact successor, both release-configured and R8-minified, both signed with a temporary local review-test certificate, installed and read back byte-identically. The test APK targets `com.chimali`. On Nokia 5.4 / Android API 31, the focused instrumentation class completed `OK (5 tests)`, including concurrent provider registration and synthetic ML-DSA sign/verify. The observed provider branch was `synthetic-sentinel:bc-absent`; no platform-provider origin is claimed.

## Owner signing decision

The project owner states that Chimali has no production signing identity or process and that creating one is not a prerequisite for this review. The authorized bounded method is a temporary local test certificate used for both the release-configured app and the instrumentation APK, with the intended release variant and R8 configuration. This packet calls the result **release-configured, test-signed runtime evidence**. It does not claim production signing, publisher signing, or verification of any future release-signing process. Passwords and private keys are excluded.

## Review limits

Single Nokia 5.4 / API 31 run, test-signed artifacts, and synthetic sentinel branch only. Provider origin beyond the recorded sentinel branch, other device/API/OEM behavior, release distribution signing, DEX-call reconciliation, and telemetry attribution are not established. T260 remains open. T181 and T207 are separate row decisions and remain open/unresolved pending exact-candidate review. No release, production, hosted-integration, publication, promotion or task-closure acceptance is requested or implied.

See `reviewer-instructions.md`, `candidate-and-artifact-binding.md`, and `runtime-attempts.md` for requested decisions and evidence detail. `approval-status.md` records the separate DEX approval blocker.
