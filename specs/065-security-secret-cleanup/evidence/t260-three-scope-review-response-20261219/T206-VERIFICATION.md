# T206 response verification — T260 three-scope review

**Reviewer:** T. A., AI security reviewer  
**Review date:** 2026-12-19  
**Response ZIP SHA-256:** `74b9cb6f94aabe07486c20f007786eaf1169d195aa78f06ccace4d83ee061154`  
**Reviewer manifest SHA-256:** `a4192bd2b433740a8602c144ab84c09b6f9abe550721c8757518707e16375029`

## Integrity and candidate verification

`verify_response.py --repository <Feature-065-checkout> --candidate-repository <provider-candidate-checkout>` exits 0. It checks the response ZIP digest, CRC, exact members, response manifest digest and both payload hashes; the CSV's exact ordered schema and three scope/candidate/disposition bindings; all three reviewed packet digests, CRCs and embedded manifests; both nested ZIPs in packet A and their manifests; the DEX input archive/member hashes; the raw four-case runner output and runtime JSON; and the retained local APK hashes.

Verified results:

- Response archive: SHA-256 matches; ZIP CRC passes; exactly `review-note.md`, `review-response.csv` and `SHA256SUMS.txt` are present. The two response payloads match the embedded manifest and archive copies.
- Response table: three distinct expected scopes, with exact candidate commit/tree pairs and dispositions; reviewer fields identify T. A. and state non-authorship of the relevant implementation, tests and parser while disclosing prior T260 reviews.
- Packet A: `t260-provider-state-isolation-followup-47361726-20261219-r2.zip`, SHA-256 `b2c7300eb8d279b897840e443168334f8a00719625d80d71eace1475863d7866`; CRC and 14/14 payload hashes pass. Its nested prior-runtime and superseded-r1 ZIPs also pass CRC and their embedded manifests.
- Packet B: `t260-provider-state-runtime-47361726-20261219-review.zip`, SHA-256 `3921c1ad9ee014816ab323cb7a9bfb7d6dd6effd17255186555537fdab476f99`; CRC and 19/19 payload hashes pass. Candidate `47361726af5c5f3a8b5e62345230e51420bfe098` resolves to tree `57ba68760cbef5b95a8e397f9f53db5f11d2ff02`, parent `cdddfe926577fe0027f9d8242f6049f04d7947cb`; `ProductionProviderRegistrationTest.kt` is Git blob `3e091f89c1146db1f7d517bf872f66067294280e`.
- Runtime result: archived JSON and raw runner stream agree on four named tests passed, zero failures/skips and host exit 0. The two retained local release APKs match the recorded SHA-256 values. Reviewer did not personally read the device-installed bytes; the packet retains the install read-back record. The run used a local self-signed test key; R8 was reported `UP-TO-DATE`; the observed branch was `synthetic-sentinel:target-provider-preinstalled`.
- Packet C: `t260-dex-offline-verification-followup-20261219.zip`, SHA-256 `e1a61c5200e3a09a1ab09b954b301604b8d6b373d6ae40fc3cf6cb325c006d55`; CRC and 10/10 payload hashes pass. Candidate `6bc58586fa92ef65ca798495268f2421deab24a5` resolves to tree `eee83212ac76b1727cfa003a169216c8b679cfe0`, parent `04afa4ca0975e0b218744989d800b4b2d386498a`. The three DEX SHA-256 values recorded by the supplemental report match the three DEX members in the referenced original R8 evidence ZIP.

The candidate objects for A/B were not present in the evidence worktree's Git object database; they were verified in the separate local `t260-run-d882` checkout. This is disclosed rather than treating missing objects in the evidence checkout as a candidate mismatch.

## Reviewer eligibility

T. A. states that they did not author the reviewed implementations, tests or parser and discloses prior T260 review participation. The project owner's explicit decision removed prior assessment participation alone as an exclusion; non-authorship of the implementation/tests and disclosure of actual conflicts remain required. The owner also confirmed cross-session independence. No implementation/test authorship conflict was found in the supplied declaration or candidate bindings. Intake therefore accepts the response as eligible under the revised owner rule, subject to that recorded attestation; it does not treat prior participation as hidden or undisclosed.

## Candidate-specific dispositions

| Scope | Candidate | Verified disposition | Effect |
|---|---|---|---|
| A — Provider-state source, isolation and compile | `47361726` / `57ba6876` | **Accepted with limitations** | Review criterion complete for shared-monitor source design and exact compile. Unrelated registry writers remain outside the monitor; no runtime conclusion follows from A. |
| B — Local-key release-variant runtime | `47361726` / `57ba6876` | **Accepted with limitations** | Review criterion complete for the recorded Nokia 5.4/API 31 4/4 direct-runner result. This is not publisher signing, production-equivalent acceptance, nor evidence of a real platform-provider branch. |
| C — DEX reconciliation and telemetry | `6bc58586` / `eee83212` | **Unresolved** | Review received and verified. The original zero and supplemental 26 all-DEX counts remain unreconciled; the provider/service subset and owner mappings remain provisional; telemetry sender/payload remain Unverified. No DEX tool or parser was run for this review. |

## Register/task reconciliation

- T261 is complete as a reviewer-intake task: A was accepted with limitations. This does not close T260.
- T262 is complete as a reviewer-intake task: B was accepted with limitations for the local-key release-variant run only. Publisher/production signing and platform-provider origin remain open.
- T263 is complete as a reviewer-intake task: C was reviewed and remains Unresolved. Do not run DEX tools until applicable approval and demonstrated network denial are both recorded.
- Existing T260 remains open. Its separate T181/T207 technical and evidence-mapping decisions for `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001`, candidate `6bc58586`, are not supplied by these A/B/C response rows. DEX reconciliation, telemetry attribution, production-equivalent runtime, T181/T207 closure, release, hosted integration, publication and promotion remain separate gates.

## Preserved response artifacts

`incoming-TA-response.zip`, `review-note.md`, `review-response.csv`, `incoming-SHA256SUMS.txt` and the supplied reviewer message are retained alongside this verification. Original review packets and earlier responses were not modified.
