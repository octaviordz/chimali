# T260 independent review dispatch — revision 2

Please independently review the three packets below. Start with each packet's own `reviewer-instructions.md`; verify its ZIP SHA-256, CRC and embedded manifest before relying on its evidence. Keep the candidate and scope of each decision separate. State reviewer identity/role, independence from the relevant implementation and test authors, prior participation/conflicts, disposition, rationale, accepted limitations, additional checks and response artifact hashes.

## A. Provider-test source isolation and compile

- Candidate: `47361726af5c5f3a8b5e62345230e51420bfe098`, tree `57ba68760cbef5b95a8e397f9f53db5f11d2ff02`.
- Packet: `t260-provider-state-isolation-followup-47361726-20261219-r2.zip`.
- SHA-256: `b2c7300eb8d279b897840e443168334f8a00719625d80d71eace1475863d7866`.
- Payload manifest SHA-256: `e4f8fa415fae4eebca111aed59193e80d42e635d0949ebfd8dcf4e3e12d7b00e` (14 payloads).
- Review the shared `Security::class.java` monitor against asynchronous Chimali provider warm-up, the remaining risk from unrelated registry mutators, and the exact-candidate release instrumentation-source compile. Four runtime cases are now available in the separate runtime packet below; do not infer their outcome from this compile packet.

## B. Provider-state runtime evidence

- Candidate: `47361726af5c5f3a8b5e62345230e51420bfe098`, tree `57ba68760cbef5b95a8e397f9f53db5f11d2ff02`.
- Packet: `t260-provider-state-runtime-47361726-20261219-review.zip`.
- SHA-256: `3921c1ad9ee014816ab323cb7a9bfb7d6dd6effd17255186555537fdab476f99`.
- Payload manifest SHA-256: `7c1ba49b0ddcb10405e5180ffb526ddd21d2dc4d46989b69920e2a7b4acf695d` (19 payloads).
- Four focused `AndroidJUnitRunner` cases passed on Nokia 5.4/API 31 with target/test APKs whose installed read-backs match the built hashes. The result is release-variant evidence with a temporary local self-signed key, not publisher/production signing. The marker reports a synthetic sentinel; platform provider origin/classloader is unverified. A Gradle connected-test attempt failed at configuration-cache storage and emitted no candidate JUnit XML; the raw direct runner stream is retained. Decide whether it supports the narrow runtime claim and whether additional runtime evidence is needed for the production-equivalent gate.

## C. DEX-count reconciliation, offline method and telemetry attribution

- Candidate: `6bc58586fa92ef65ca798495268f2421deab24a5`, tree `eee83212ac76b1727cfa003a169216c8b679cfe0`.
- Packet: `t260-dex-offline-verification-followup-20261219.zip`.
- SHA-256: `e1a61c5200e3a09a1ab09b954b301604b8d6b373d6ae40fc3cf6cb325c006d55`.
- Payload manifest SHA-256: `4fcf1e7afc08dbbdb8aeeb4fa6479c7eacffc52bb188b3167648ccf35df1dbc3` (10 payloads).
- Reconcile the original `dexdump` all-DEX count of zero with the supplemental offline parser's 26 decoded invokes; assess the narrower zero count in 17 provider/service classes and the 26 owner mappings. Review whether the proposed hash-pinned, offline, network-denied method meets the applicable approval mechanism before any further DEX execution. The reported Visual Studio telemetry sender and payload remain Unverified without event-specific records.

## Required boundaries

Keep the three reviews independent and candidate-bound. Do not transfer source/compile, runtime, or DEX dispositions between candidates or scopes. Do not infer T260, T181 or T207 closure; production signing, release readiness, hosted integration, publication, promotion and DEX execution approval remain separate decisions. Preserve all source packets and prior responses unchanged.
