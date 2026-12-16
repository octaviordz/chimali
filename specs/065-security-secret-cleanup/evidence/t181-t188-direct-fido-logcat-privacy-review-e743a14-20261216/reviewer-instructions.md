# Reviewer instructions

Review packet: `t181-t188-direct-fido-logcat-privacy-review-dfb74e9-20261216.zip`

1. Verify the packet's `SHA256SUMS.txt` before opening or relying on its files. Confirm all listed files are present and match.
2. Confirm the candidate commit/tree in `README.md` and `candidate-and-run.txt`. If repository access is available, confirm both identities and compare the included source copies to the candidate files.
3. Inspect the exact test assertions and variant configuration in `inputs/`. Decide what the direct Logcat assertions establish and whether their limitations are accurately stated.
4. Verify both instrumentation transcripts end in `OK (1 test)`. Check that all four local APK hashes match their corresponding device-installed APK hashes in `runs/installed-apk-hashes.txt`; verify the API 35 emulator identity in `runs/device-facts.txt`.
5. Record separate dispositions and rationale for:
   - `USAGE-U-APP-DIAG-DIRECT-SINK-DEBUG-001`
   - `USAGE-U-APP-DIAG-DIRECT-SINK-TEST-001`
6. State whether the results are adequate for their narrow diagnostic-source claims. Preserve limitations for synthetic data, a single AOSP API 35 emulator, debug signing, the development-signed diagnosticRelease seam, and untested writers/platforms.
7. Do not infer production/release, hosted-integration, broad security, or T181/T188 closure from these results. Return the completed response plus a SHA-256 manifest. Keep any response separate from this packet.

The implementation author must not serve as the independent reviewer. If authorship independence across sessions cannot be confirmed, mark the formal independent-review gate pending.
