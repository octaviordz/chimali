# T181 and T188 independent review of supplemental evidence | 2026-12-16 | r2

T. A. | Independent security reviewer. I did not author the original T188 response, the T189 implementation or the reviewed remediations. I reviewed the later 94 rows. The user explicitly confirmed session and cross-session independence from the remediation authors on 2026-12-16 in addition to the earlier independence confirmation. Reviewer eligibility is satisfied on that basis.

12 bounded acceptances with limitations and two unresolved rows across 12 distinct candidates. Reviewer independence is confirmed. T181 and T188 remain open. No production, release, integration, promotion or publication approval.

Request t181-t188-review-round-v7-20261216.zip SHA-256 9c19d072c7b6d0cd4e62e08d77c028ab0d51026bc7098d69052676071f0f08cb. Outer verifier passed. I checked all nested ZIP hashes against README, candidate metadata, Git trees and source bindings. Eleven nested verifiers passed. The UV verifier needed a deeper unchanged extraction because ROOT.parents[3] is evaluated even with --repository. Credential ID failed as detailed below. No sealed input edited.

I reran integrity checks only. Runtime evidence comes from retained JVM reports except Logcat on emulator-5554 API 35 x86_64. No independent workloads, heap or physical-device tests. The source and report references below are relative to each nested packet root. Each CSV applies exclusively to the commit and tree shown for it.

## 1fc87f4e-response.csv

t181-t188-truncated-snapshot-review-1fc87f4e-20261216.zip SHA-256 058ed5608c777e6468fc02be0301ddcec37ce028cbbb7362473693d9a3af4af1

Commit 1fc87f4e4a42633b95bc5bb07470953f42e4d61c / tree aac8530c79d872fbc8c861e7adf04d22580c6609

Verifier passed. See candidate-and-run.txt, source-bindings.csv and reports/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml, source/feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyEventStorageOwnershipTest.kt, source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/PasskeySnapshotRepositoryImpl.kt, source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/SensitiveJsonFields.kt

### USAGE-U-FIDO-PASSKEY-SNAPSHOT-DECODE-OWNER-001 | Accepted with limitations

An observation hook retains the original rpId array and a pre-failure copy. The copy contains synthetic-rp, the later truncated field prevents decoder entry and the original is zero after failure. SensitiveJsonFields finally clears untransferred owners. The test exercises this boundary directly.

Other malformed inputs, cancellation and serializer copies remain untested.

## 57308f4c-response.csv

t181-t188-storage-result-review-57308f4-20261216.zip SHA-256 f32029af0c6c17f7b8512758563e4919abec6c51f2f4c5452c87a4a2424972fa

Commit 57308f4c229816319331024a5219579c8333cbba / tree 84fcea215cafa19e072b4eb8e8abec5ae42f3e2e

Verifier passed. See candidate-and-run.txt, source-bindings.csv and reports/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml, source/feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyEventStorageOwnershipTest.kt, source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyEventStoreRepositoryImpl.kt, source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/PasskeySnapshotRepositoryImpl.kt, source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/StorageResult.kt

### USAGE-U-FIDO-PASSKEY-STORAGE-ERROR-001 | Accepted with limitations

The helper returns a fixed failure without retaining the marker and propagates cancellation. Event append checks the generic message, null cause, marker exclusion and zero key and plaintext. Snapshot uses the same wrapper. No extra test needed for the helper verdict.

For snapshot-specific assurance inject failure in save and read, check cause, message, marker and cleanup independently.

## 03a8d834-response.csv

t181-t188-ctap-result-owner-review-03a8d834-20261216.zip SHA-256 42d6af2b1e3342ac4b0b92d73c0198ca607434e880492e54f8b3e6ff47c3612c

Commit 03a8d8342b087506d47b873794450949cd0ad536 / tree f4af19e8d7fbf83152f0c26397953272f0abffd1

Verifier passed. See candidate-and-run.txt, source-bindings.csv and reports/TEST-com.chimali.fido2.ctap2.Ctap2ResetAuthenticatorHandlerTest.xml, reports/TEST-com.chimali.fido2.domain.model.MakeCredentialResultOwnershipTest.xml, source/feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2ResetAuthenticatorHandlerTest.kt, source/feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/MakeCredentialResultOwnershipTest.kt, source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2ResetAuthenticatorHandler.kt, source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/MakeCredentialResult.kt

### USAGE-U-FIDO-RESET-HANDLER-OWNER-001 | Accepted with limitations

Handler maps success to 0x00 and repository failure to 0x17. Cancellation escapes as the same exception. This supports dispatch and failure semantics.

No persistent reset, transport exchange or physical deletion inference.

### USAGE-U-FIDO-MAKE-CREDENTIAL-RESULT-OWNER-001 | Accepted with limitations

Both erase entry points are exercised against mutable attestation buffers and origin characters. The test checks credential ID and character owners after cleanup, supporting the local release contract.

Caller timing, independent UI copies and heap retention remain open.

## cea88b7d-response.csv

t181-t188-vault-command-owner-review-cea88b7-20261216.zip SHA-256 7a7eb74a65da79889289a752babe0a856301ad247a98ef87dee0a6eb56ca3b5e

Commit cea88b7d12bcecf3305f7016bfdaa9ca1c898416 / tree 05fadc996b164cef847470a95ad4f97dc38693ae

Verifier passed. See candidate-and-run.txt, source-bindings.csv and candidate-source/TEST-VaultCommandOwnershipTest.xml, candidate-source/VaultCommand.kt, candidate-source/VaultCommandOwnershipTest.kt

### USAGE-U-VAULT-COMMAND-OWNER-001 | Accepted with limitations

Three cases check Create title and payload, populated and null Update, and buffer-free Delete. The implementation fills owned arrays directly and tolerates absent buffers.

No proof every caller invokes cleanup on cancellation or backgrounding.

## 6403a138-response.csv

t181-t188-hdk-manager-api-review-6403a138-20261216.zip SHA-256 73a5feb73ca7ee2073a003743c54d3e63c665e093daf1c78a8b194a23f9a3aa5

Commit 6403a138063a5a04fbca7669ffdf636f7934b7f0 / tree fff22d9e3b332d70c9526197674e4318db9350a1

Verifier passed. See candidate-and-run.txt, source-bindings.csv and candidate-source/HdkManager.kt, candidate-source/HdkP256.kt, candidate-source/HdkTypes.kt, candidate-source/P256Group.kt, candidate-source/SecurityApiOwnershipContractTest.kt, candidate-source/TEST-SecurityApiOwnershipContractTest.xml

### USAGE-U-SEC-HDK-MANAGER-API-001 | Accepted with limitations

The HDK case checks preserved borrowed inputs and distinct child public key, factor and scalar buffers. The rejected zero factor and parent remain unchanged. Caller clearing is observable. This resolves the tested source API boundary.

Only one of four suite cases is HDK evidence. No provider or native copy claim.

## e743a14c-response.csv

t181-t188-direct-fido-logcat-privacy-review-e743a14-20261216.zip SHA-256 4b374472dc42aae6579a924010f440629f81b7435ce5ca57b6bd6555aafd5243

Commit e743a14cced05a8b972a1dde0c333789e35841a7 / tree 6bd75d0e86b52b65f3ac5065d08e8872ba8e31ac

Verifier passed. See candidate-and-run.txt, source-bindings.csv and inputs/app-build.gradle.kts, inputs/BaselineMeasurements.kt, inputs/DirectFidoPerformanceLogcatPrivacyTest-diagnosticDebug.kt, inputs/DirectFidoPerformanceLogcatPrivacyTest-diagnosticRelease.kt, runs/device-facts.txt, runs/diagnosticDebug-instrumentation.txt, runs/diagnosticRelease-instrumentation.txt, runs/installed-apk-hashes.txt

### USAGE-U-APP-DIAG-DIRECT-SINK-DEBUG-001 | Accepted with limitations

Debug emits MakeCredential and numeric total_ns and user_ns between ordered markers. Synthetic raw and encoded markers are excluded. This supports the observed sink fields, without exhaustively allowlisting all output.

Debug signing, synthetic input and one emulator only.

### USAGE-U-APP-DIAG-DIRECT-SINK-TEST-001 | Accepted with limitations

Both transcripts end OK (1 test). Four APK pairs match. Release checks non-debuggable state, false debug branch and suppression of operation and timing signatures within the marked interval. Positive debug emission and negative release checks support this harness only.

Development signing and reachability seam. Other writers, OEMs and production R8 remain untested.

## d1c02b82-response.csv

t181-t188-simulated-assessment-dispose-review-d1c02b8-20261216.zip SHA-256 0ba97d74ea328a28a5074514d7783087c21e0257dd7c3ecbc4d246497d872e95

Commit d1c02b823467f96264eb1c9da26f28bee2ffc221 / tree e5bfc4ff8750f6b8d7494a87f2811f22730b640e

Verifier passed. See candidate-and-run.txt, source-bindings.csv and inputs/SimulatedAssessmentFixture.kt, inputs/SimulatedAssessmentFixtureDisposeOwnershipTest.kt, runs/TEST-com.chimali.fido2.performance.SimulatedAssessmentFixtureDisposeOwnershipTest.xml

### USAGE-U-FIDO-SIMULATED-ASSESSMENT-CREDENTIAL-OWNER-001 | Unresolved

Source fills three buffers in place. Reflection establishes nonzero preconditions but the test re-fetches arrays after dispose. Equal lengths and zero contents cannot exclude replacement. Assert zero on summaryKeyBefore, rpCredentialIdBefore and generatedBefore directly before final cleanup. Check identity where stable.

runCatching ignores private.destroy outcome. Test success and failure with an observable synthetic key before claiming destruction. No provider guarantee.

## a39d8801-response.csv

t181-t188-credential-id-privacy-review-a39d8801-20261216.zip SHA-256 6997593f85162b02a1868c800ff3f810282833459390df64434136340ba2a065

Commit a39d8801a4a947277fe72111ef246bc8e339125e / tree 45e3ce4f56309c2d034d994d079192893c095051

Verifier FAILED. See candidate-and-run.txt, source-bindings.csv and inputs/CredentialId.kt, inputs/CredentialIdRepresentationPrivacyTest.kt, inputs/PublicKeyCredentialDescriptor.kt, runs/TEST-com.chimali.fido2.domain.model.CredentialIdRepresentationPrivacyTest.xml

### USAGE-U-CORE-CREDENTIAL-ID-HEX-001 | Unresolved

The supplied verifier fails because SHA256SUMS.txt uses literal backslash-n separators. All ten hashes match only after diagnostic splitting in memory. Provisional only. Constant redaction and descriptor checks support tested diagnostic paths. The intentional getIdBase64Url accessor exposes an immutable protocol value whose lifetime is separate.

Reissue a correctly delimited manifest and rerun the verifier before acceptance. No blanket hex or downstream logging guarantee.

## 36a1b0d9-response.csv

t181-t188-captured-diagnostics-disposal-review-36a1b0d-20261216.zip SHA-256 353897c32da7db53c1e5f623302b5ce85ef914b538fd0f957fa408370fc7c40d

Commit 36a1b0d982ac9a4ea958d18eed86c4aab01f38d6 / tree c7f46eaea16a2a22b836789ffea62ecf5f18008a

Verifier passed. See candidate-and-run.txt, source-bindings.csv and inputs/CapturedDiagnostics.kt, inputs/CapturedDiagnosticsOwnershipTest.kt, runs/TEST-com.chimali.fido2.testing.CapturedDiagnosticsOwnershipTest.xml

### USAGE-U-FIDO-CAPTURED-DIAGNOSTICS-HELPER-001 | Accepted with limitations

The helper captures both message and throwable markers before close. Both disappear and record count drops to zero. The test also checks restoration of previous writers and minimum severity.

Reference removal only. Immutable string bytes, external copies and application logging are outside scope.

## f2bb17b0-response.csv

t181-t188-paired-device-row-deletion-review-f2bb17b-20261216.zip SHA-256 948a012cbdf9de8301de58024561fcd3d7fd96418469b2051e76360d3c8a0ce2

Commit f2bb17b099f603c6a5a8fc397987d9468d126e23 / tree 6b575197d4c204cb83fe2717e2c388a4bf719e5b

Verifier passed. See candidate-and-run.txt, source-bindings.csv and inputs/PairedDevice.sq, inputs/PairedDeviceRepositoryImpl.kt, inputs/PairedDeviceSchemaCleanupTest.kt, runs/TEST-com.chimali.fido2.data.database.PairedDeviceSchemaCleanupTest.xml

### U-PAIRED-DEVICE-SCHEMA-001 | Accepted with limitations

Repository deletion starts with two rows and returns success. Target lookup becomes null while the other address remains. The repository flow also returns only the surviving address. Accept targeted logical deletion.

No migration, durable media, WAL or physical SQLite erasure claim.

## 9bb77de8-response.csv

t181-t188-test-credential-buffer-review-9bb77de8-20261216.zip SHA-256 7aae26fd668008f7416835e4f87bd23bd083c5a5e1c26803e763eae4156f144a

Commit 9bb77de82545fdb78b6f07453a3d01601bc2aa79 / tree ef879141c65453da4748afb007e3d6baa175a8d7

Verifier passed. See candidate-and-run.txt, source-bindings.csv and inputs/TestCredentialIds.kt, inputs/TestCredentialIdsOwnershipTest.kt, runs/TEST-com.chimali.fido2.testing.TestCredentialIdsOwnershipTest.xml

### U-FIDO-TEST-CREDENTIAL-ID-BUFFER-CLEANUP-001 | Accepted with limitations

The helper fills both original scratch arrays in finally before invoking the callback. The test observes zero bytes and verifies usable returned content. This covers normal construction through that cleanup path. The callback runs inside finally after the fills.

Input label and returned Base64URL identifier survive by design. No exceptional allocation evidence.

## 92f9d8df-response.csv

t181-t188-user-verification-types-review-92f9d8df-20261216.zip SHA-256 2c39759d48aee34ff674a1f67c4f50c2f52aaeb4227726809f36c6fbeb4a885b

Commit 92f9d8df4f5c03f897b49ebc2700eb2fa1c6bdc8 / tree 64cd845eeb8be2bf5222dd4f0a76b78cc1fef7e2

Verifier passed. See candidate-and-run.txt, source-bindings.csv and inputs/UserVerificationTypes.kt, inputs/UserVerificationTypesOwnershipTest.kt, runs/TEST-com.chimali.fido2.domain.service.UserVerificationTypesOwnershipTest.xml

### USAGE-U-FIDO-UV-TYPES-OWNER-001 | Accepted with limitations

PinConfiguration stores rules including allowedSpecialChars. validatePin reads a method argument without assigning it to a field. Availability stores capabilities and limits. Enrollment stores state, type identifiers, strength and timestamp. The test compares three declared field-name sets excluding synthetic and dollar-prefixed fields and checks absence of pin. Source inspection supplies the semantics. Classify as policy and status metadata, potentially privacy-sensitive, with no retained PIN or biometric template identified.

Name checks cannot detect repurposed fields or external retention. No immutable-string erasure, stack or heap clearance, physical zeroization, provider or OS behavior, lifecycle or complete ceremony proof.

## Revision record

Revision 2 supersedes the eligibility hold in the original ZIP (SHA-256 bc867184024a0fb12908e8709e263bbdb4adeaabe65b742ea06120b4fbf509ba). This confirmation applies to all 14 rows, including templates without identity fields. All technical dispositions, bindings and limitations remain unchanged. No workload was rerun for this revision.
