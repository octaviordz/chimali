# T260 owner decisions and prerequisites

Status at 2026-12-19: owner decisions requested; no signing secret or device was supplied. Do not paste passwords or keystore contents into this document or chat.

## 1. Test-source binding

Choose one:

- [ ] **Separate test artifact against unchanged candidate 6bc58586** (recommended for preserving product candidate identity). Build the app-under-test from exact commit `6bc58586fa92ef65ca798495268f2421deab24a5`; separately identify and hash the instrumentation source/test APK. Candidate-specific compatibility evidence is in `TEST-ARTIFACT-COMPATIBILITY.md`. The d882 compile is not an exact-6bc test APK or runtime.
- [ ] **Successor candidate** with the provider registration test committed. Bind all build, test, review, and runtime evidence to that successor commit/tree. Do not transfer the earlier 6bc DEX results to the successor without confirming production DEX equivalence.

## 2. Production-equivalent acceptance definition

Please confirm or supply the following project criteria:

- Expected release build type and effective R8 configuration: ____________________
- Approved signing identity/owner and certificate SHA-256 fingerprint (public certificate only): ____________________
- Approved secret manager/path and authorized operator to provide the signing inputs (do not put secret values here): ____________________
- Policy for the instrumentation test APK signer and package identity: ____________________
- Required authorized device model and Android/API version: ____________________
- Must the run exercise the real platform BC provider branch, or is a synthetic sentinel sufficient for a separately limited claim? ____________________
- Required behaviors: production loader registration/replacement, identity/classloader, provider priority, name-based/reflective crypto operations, state restoration, and any additional cases: ____________________
- Must the test source be in the candidate commit, or is a separately hash-bound test artifact accepted? ____________________

The existing `6bc58586` `CredentialCryptoProviderTest.kt` source covers three synthetic service operations but constructs `BouncyCastleProvider` directly; it does not test production global registration, priority, or restoration. The separately reviewed `ProductionProviderRegistrationTest.kt` is absent at 6bc and present at d882. Exact compatibility facts and limits are in `TEST-ARTIFACT-COMPATIBILITY.md`.

## 3. Signing/device preflight

The release Gradle configuration requires all four environment variables `CHIMALI_RELEASE_STORE_FILE`, `CHIMALI_RELEASE_STORE_PASSWORD`, `CHIMALI_RELEASE_KEY_ALIAS`, and `CHIMALI_RELEASE_KEY_PASSWORD`; it does not fall back to the public debug key. At the last check, all four were absent (presence only was checked). No production identity was created or substituted.

ADB enumeration on both default port and port 5038 timed out. No device is currently verified as attached/authorized. Once the signing and test policy are set, connect the authorized device and confirm `adb devices -l` returns its identity and API level.

## 4. DEX approval request

`DEX-APPROVAL-REQUEST.md` contains the exact proposed tool hash, input DEX hashes, command set, required outputs, prior approval-review stop, and a request for a policy-isolated runner with demonstrated egress denial. It is a prepared request, not an approval. Do not run DEX tools, packet DEX verifiers, or parsers until the approval authority records approval and the environment owner supplies verifiable network-denial evidence.

## 5. Current dispositions

- T260 all-DEX count and 17-class subset: Unresolved; `0` and `26` remain disputed/report-only.
- T260 telemetry sender and payload: Unverified.
- T260 production-equivalent runtime: Unresolved; no exact-candidate signed artifact or run.
- T181 `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001`: Unresolved.
- T207 `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001`: Unresolved.

These decisions do not authorize production/release acceptance, hosted integration, publication, promotion, or task closure.
