# T168 passkey heap remediation — modified-worktree API 35 observation

Date: 2026-12-01

## Result

The candidate API 35 heap review had one synthetic passkey identity marker rooted at the terminal checkpoint through `sun.misc.Cleaner` / `com.android.icu.charset.CharsetEncoderICU.allocatedInput`. In the modified worktree, `PasskeyCredential.utf8Size` now counts UTF-8 bytes directly from validated UTF-16 code units, without constructing a `CharsetEncoder` or its internal input buffer; malformed surrogate sequences remain rejected.

The synthetic `credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners` instrumentation case passed **1/1** on the API 35 ATD emulator. Three checkpoints were captured and analyzed with the exact marker inspector:

| Checkpoint | Five synthetic passkey markers rooted | Positive control rooted |
|---|---:|---:|
| Baseline | 0/5 | 2 objects |
| Active | 5/5 | 2 objects |
| Terminal | 0/5 | 2 objects |

Terminal HPROFs still contain unrooted matches for the synthetic markers. Their origin and lifetime are unknown; this result does not prove zeroization or physical erasure. The rooted positive control was detected at every checkpoint, exercising the inspector’s positive path.

## Identity and reproducibility

- Base HEAD: candidate commit `0fef38a219f01d17fe438899b45caf523c5b033f`, tree `eef13cad10e47524ed318f00be5c1036ead71a09`. The implementation worktree was dirty, so this is not candidate-bound evidence.
- Device: API 35 ATD emulator `emulator-5554`, fingerprint `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`.
- Variant: isolated `heapAudit` build; debug-enabled and not production signing/R8 evidence.
- Run ID: `worktree-api35-passkey-20261201`.
- Test method: `com.chimali.LeakCanaryMnemonicOwnerTest#credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners`.
- Capture command: `tools/security/run-heap-capture.ps1 -Serial emulator-5554 -RunId worktree-api35-passkey-20261201 -TestMethod 'com.chimali.LeakCanaryMnemonicOwnerTest#credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners' -Destination 'D:\SEC065-heap-t168-worktree-api35-20261201'`.
- Restricted raw folder: `D:\SEC065-heap-t168-worktree-api35-20261201`, outside the repository. ACL inheritance is disabled; recursive ACL audit found only the current operator and SYSTEM. Its 17-file checksum manifest has SHA-256 `c53f60ce089a1f2330a2948c0c15fbf29aa457e368a9e7dab6136a416bb288`; all 17 entries verify.
- The restricted folder retains the three HPROFs, marker dictionary, capture summary, instrumentation output, analyzer outputs, exact target/test APKs, and inspector source snapshot. The target session directory and app-private HPROF files were absent after capture cleanup.
- `PasskeyCredential.kt` SHA-256: `6f2839f0b87401d2a0ae2b04c263d5d66ca15fd94a22235771b4bed4bb3c6d04`.
- Heap test source SHA-256: `b8ba270b3278823b96d1592b7af74a06ec8dda5ed2638fb9cc6d2e7474745ace`.
- Heap capture script SHA-256: `534e1a4f73c0555e63a548415fa5ab3f0ec6fb8c39445285fb1a81cf2515abc2`.
- Inspector source SHA-256: `d5f4ba6dc3b1798a3d1b9345cfc1ede50de23c4b0301d98266c36d896ab10036`.
- Target APK SHA-256: `eb0645d6c6c136f036f2599ea484ae2d401740cf88d0317bdf9c97ac074f386c`.
- Instrumentation APK SHA-256: `607c79ae09a184ebaa09b91bd1d07088144b82d9906e2a21435a795a2b79f37e`.

## Limits and next review

This is one synthetic, modified-worktree heap observation on an API 35 emulator. It is not evidence for candidate `0fef38a`, production signing/R8, physical-device/OEM behavior, native/provider/database retention, or every passkey lifecycle. Unrooted marker matches remain. The original candidate review and its 347-row dispositions are unchanged. After a refreshed candidate is frozen, an independent reviewer should reassess the candidate-specific passkey identity heap finding against that candidate’s capture. T168 remains open.
