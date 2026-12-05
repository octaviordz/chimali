# Candidate 9321715 clipboard attempt — API 35 (incomplete)

## Identity

- Candidate: `93217150a2639b59cfc425922eb9e28996c28bf0` / tree `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Device: Android 15 / API 35 AOSP ATD (`emulator-5554`, `sdk_slim_x86_64`)
- Variant: disposable `clipboardAudit` target and metadata-only observer test APKs
- Target APK SHA-256: `497ba11ae747f6fed09f5558193f26942f6dfd99c1a4093d99183e1bfe4f536b`
- Observer test APK SHA-256: `a3396edd5cec9e683c2c4de0bec2b9f894457e20c8fa93d21e2b0099679ffa1d`

## Result

The target and observer APKs installed. A synthetic ownership token was staged in the audit target's private files. The target activity launch returned `Status: ok`, but no valid target publication receipt was produced. Android recorded an input-dispatch ANR for `ClipboardTargetCopyActivity`; the run therefore does not establish whether the target copy completed before becoming unresponsive.

The isolated observer instrumentation ended with `Process crashed`. A direct observer `clear-if-owned` launch returned `Status: ok` but did not produce a matching result receipt. The latest persisted metadata-only observation before that unreceipted retry reported `classification=absent`, `sensitiveFlag=null`, `windowFocused=true`, and `deviceLocked=false`. This observation is not a verified cleanup outcome, and the clipboard state after the final unreceipted request is Unverified. Both audit packages were subsequently uninstalled; uninstall is not treated as proof of clipboard clearing.

No clip text or synthetic ownership token is included in this record. Do not count this as a passing API 35 clipboard cohort or infer candidate behavior from it. Preserve the API 35 clipboard disposition as Unverified.
