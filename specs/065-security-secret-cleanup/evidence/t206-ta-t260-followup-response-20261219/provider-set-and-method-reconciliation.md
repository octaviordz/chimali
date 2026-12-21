# T260 static evidence reconciliation — provider set and original verifier

## Scope and identities

This read-only reconciliation concerns the T260 row `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001` on candidate `6bc58586fa92ef65ca798495268f2421deab24a5`, tree `eee83212ac76b1727cfa003a169216c8b679cfe0`. It uses the preserved original R8 packet (`t181-production-r8-evidence-6bc58586-r2-20261219.zip`, SHA-256 `ba75ca7335c8c13ae4b338a38fdcdfc84a18c0566eb8b9938628f0a37aab4c7a`) and the supplemental offline report (`t260-dex-offline-verification-followup-20261219.zip`, SHA-256 `e1a61c5200e3a09a1ab09b954b301604b8d6b373d6ae40fc3cf6cb325c006d55`). The T206 verification script passed before this document was added.

## Exact provider/service descriptor set

I extracted the 17 selected descriptors from the original packet's `r8-dex-observations.txt` and compared them byte-for-byte as normalized descriptor strings with the parser report's `target_provider_class_descriptors` across all three DEX records. The original report places all 17 in `classes3.dex`; the supplemental JSON likewise reports 0, 0 and 17 by DEX. The two sets contain 17 unique entries each, with no missing and no extra names.

This establishes agreement between the two retained reports on the exact descriptor inventory. It is not an independent parse of DEX bytes: the original list is the retained dexdump output, while the supplemental list is the custom parser output. The names and equality result are recorded in `provider-descriptor-set-reconciliation.json`.

The supplemental scan reports 0 direct `android.util.Log` invoke instructions within those 17 descriptors. This does not prove absence of indirect/reflected logging, call reachability, successful provider registration, or crypto behavior.

## Original verifier behavior and what can be concluded

The sealed `verify-r8-packet.ps1` invokes `dexdump -f` and `dexdump -d` for each DEX, redirects stderr to `$null`, searches the disassembly text for the literal `Landroid/util/Log;->`, and rejects only when the number of matching lines is nonzero. It does not inspect `$LASTEXITCODE`, preserve stdout/stderr, record the actual arguments/tool hash, or distinguish a successful empty scan from a failed or differently formatted invocation. The packet's `r8-dex-observations.txt` records version `37.0.0` and zero calls but contains no raw output or process receipt.

This is a verified weakness in the original verification procedure, not proof that it caused the discrepancy. The records presently do not establish whether output formatting, command failure, pipeline behavior, or another factor produced the original zero. The supplemental parser reports 26 decoded invoke instructions (3 in `classes.dex`, 23 in `classes2.dex`, 0 in `classes3.dex`); those observations remain disputed and neither count is promoted to an accepted result.

## Independent implementation candidate

The machine has Android SDK `dexdump.exe` versions 36.0.0, 36.1.0 and 37.0.0. Version 37.0.0 is the implementation used by the original packet, so rerunning it would diagnose reproducibility but would not constitute an independent implementation. The SDK also contains smali/dexlib2 and baksmali 3.0.9 JARs, which are a separate DEX implementation candidate. No baksmali command has been run. A controlled execution still requires explicit approval through the applicable automatic approval mechanism; no indirect invocation or profile-driven workaround is authorized.

After approval, the planned check is to disassemble only the three hash-verified DEX members with the pinned local baksmali/dexlib2 3.0.9 JARs, then count decoded invoke instructions whose resolved method owner is exactly `android.util.Log`, retaining the sanitized disassembly lines, byte offsets, tool/JAR hashes, command line, exit code, and stdout/stderr hashes. It must be executed with network access denied by the approved mechanism, or the result must explicitly state that network isolation was not established. Compare the independent per-DEX call sites with the custom parser's offsets and the original dexdump scan. Do not infer telemetry attribution from this new offline run.

## Separate runtime gate

The checked candidate has no signed production-equivalent release APK or reflective provider/crypto runtime result in the retained packet. Production signing prerequisites (`CHIMALI_RELEASE_STORE_FILE`, `CHIMALI_RELEASE_STORE_PASSWORD`, `CHIMALI_RELEASE_KEY_ALIAS`, `CHIMALI_RELEASE_KEY_PASSWORD`) are absent in the current environment, and no authorized Android target was available in the latest check. Debug-key `diagnosticRelease` or `devRelease` output is not a substitute. T181/T207 retain their separate requirement for production-equivalent release evidence covering provider registration and representative reflective cryptographic entry points. T260, T181 and T207 remain unresolved.

