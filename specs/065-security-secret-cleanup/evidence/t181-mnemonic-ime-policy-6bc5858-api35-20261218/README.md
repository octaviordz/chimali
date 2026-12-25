# T181/T207 mnemonic IME policy review packet

This packet requests two separate candidate-specific decisions for `USAGE-U-FIDO-MNEMONIC-IME-POLICY-001`: one in the T181 technical register and one in the T207 evidence crosswalk. The two decisions must not be combined or counted as one.

## Candidate

- Commit: `6bc58586fa92ef65ca798495268f2421deab24a5`
- Tree: `eee83212ac76b1727cfa003a169216c8b679cfe0`
- Parent: `04afa4ca0975e0b218744989d800b4b2d386498a`
- Branch at creation: `codex/r5-fido-cleanup-followup`
- Prior register status: T181 and T207 R11 both list the row as `Unresolved`.
- Implementation and test edits in this session were authored by Codex. Git author metadata reflects the repository-configured identity and is not an authorship attestation.

The commit extracts the already-applied IME option/input-type policy into internal pure helpers and adds focused host and Android device tests. It does not change the policy applied by the production Compose wrapper. `candidate-change.patch` and the three candidate source snapshots show the complete commit scope.

## Evidence and execution

- Clean checkout at the candidate commit; clean Git status before and after the Gradle build.
- Gradle 9.6.0, Kotlin 2.3.21; launcher JVM Microsoft JDK 25.0.5.1 and Gradle daemon JDK JetBrains JDK 21.0.10.
- Focused host test report: 2 passed, 0 failures, 0 errors, 0 skips.
- Android device test APK SHA-256: `8a09763769939b95881638f2c2f55efd9e0946e328e8815ce53b5c6f12bdb73c` (163,369,164 bytes). The APK is not embedded in this packet to avoid a 163 MB archive; the checksum and clean-build instructions are provided for reproduction.
- API 35 AOSP ATD emulator, `x86_64`, serial `emulator-5556` on isolated ADB server port 5038. Device fingerprint and preflight are in `results/device-preflight.txt`.
- The class-filtered instrumentation run passed 1/1. It checks that IME learning/extract/fullscreen flags are set, text suggestions/autocorrect/autocomplete are disabled, initial surrounding text is empty before and after the cursor, autofill descendants are excluded while the policy is composed, and the prior autofill setting is restored after disposal. It uses only synthetic text and clears it before disposal.
- The test APK was uninstalled after the run; `results/package-cleanup.txt` records success.

The Gradle connected-device task did not start the test when invoked with `--serial`: AGP failed in `DeviceProviderInstrumentTestTask.getFilteredDevices()` with `UnsupportedOperationException` while removing an item from an immutable collection. This was a runner/task failure, not a test result. The same candidate-built APK was installed on the isolated API 35 emulator and the single test was run through AndroidJUnitRunner with the class filter. The exact instrumentation output is retained.

## Limits for disposition

The evidence establishes the requested editor metadata and autofill lifecycle behavior for this wrapper in a synthetic Compose host on one API 35 AOSP ATD emulator. It does not establish that third-party IMEs, autofill services, or OS components honor those flags; it does not exercise a complete user recovery ceremony, physical devices, other OEMs, heap or native/provider/OS copies, production R8/signing, release readiness, hosted integration, or overall T181/T207 closure. The test also does not prove physical memory erasure.

## Files

- `review-instructions.md` — requested independent assessment.
- `review-response-template.csv` — separate T181 and T207 response rows.
- `t181-row-context.csv`, `t207-row-context.csv` — exact R11 row snapshots.
- `source/` — candidate source snapshots.
- `candidate-change.patch` — candidate commit diff for the three scoped files.
- `results/` — host JUnit XML, API/device preflight, instrumentation output, package cleanup and Gradle transcript.
- `provenance.json` — candidate, toolchain, APK and source blob identifiers.
- `verify_packet.py` — integrity, binding and result-shape verifier.
- `SHA256SUMS.txt` — packet member checksums.

This packet requests review only. It grants no task closure, production or release acceptance, hosted integration, publication, or promotion.
