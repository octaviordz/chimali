# Clipboard process termination and scheduled-deadline observation — 2026-12-02

## Provenance

Dirty worktree `D:\temp\chimali-sec065-remediation-ebbfcd`, branch `codex/sec065-t168-remediation`, based at `ebbfcd4c97d9f8803ec6a81aed750ec44bd4c47` / tree `3e6f40f7deaaab2ef1630c6b4a3202e7c0839b9a`. This used the isolated synthetic `clipboardAudit` target APK (`com.chimali.clipboardaudit`) and instrumentation APK (`com.chimali.clipboardaudit.test`) on the physical Xiaomi Mi A2, Android 10/API 29. No real credential or clipboard text was used.

## Controller correction

The first run, `api29-mi-a2/clipboard-observation-t168remediatekill29.json`, observed `marker-match` only about 3.7 seconds after publication, before the 30-second schedule. The earlier controller nevertheless labeled an ordinary `am kill` observer case `Passed`; that status did not mean scheduled cleanup succeeded. The controller now reports an independent observation as `Observed`, adds the opt-in `-WaitPastScheduledDeadline` path, records the deadline comparison, and labels early observations `Unverified`. The wait option is rejected for other cases.

The controller's synthetic regression script passed **22/22 fixtures**, including retained-marker-after-deadline, observation-before-deadline, and invalid wait-option cases. Transcript: `synthetic-controller-fixtures.txt`.

## Post-deadline physical observation

Run ID: `t168deadline29`. The target copy activity confirmed synthetic clipboard publication and a 30-second scheduled deadline. The target was backgrounded; `am kill` was requested; the target PID disappeared. The runner then waited 31 seconds after confirmed termination before launching the independent observer.

- Publication elapsed time: `881022688` ms.
- Scheduled deadline: `881052688` ms.
- Observer elapsed time: `881057581` ms, or **4,893 ms after the scheduled deadline**.
- Observer result: `classification=marker-match`, `sensitiveFlag=true`, `deviceLocked=false`.
- The observer then used its ownership check; it submitted a clear request and independently reported `classification=absent`. `syntheticMarkerCleanupStatus=verified-absent-after-clear-request`.
- Controller status: `Observed (ordinary process terminated; clipboard independently observed as marker-match after scheduled deadline)`; timing verification `Verified`.

The observation shows that on this API 29 device, the synthetic clip remained available after the scheduled deadline when ordinary process termination stopped the app process. The app's in-process scheduled cleanup did not run after termination. This is an observed interruption/platform-lifecycle limitation, not evidence of deletion failure during a live process and not a claim about other Android versions or OEMs.

## Safe cleanup and digests

The device's screen timeout was temporarily raised from 30,000 ms to 120,000 ms to keep the screen awake during the 31-second wait, then restored to 30,000 ms. Both temporary audit packages were uninstalled. The ownership-check record confirmed the synthetic clip absent before removal.

- Observation JSON: `api29-mi-a2-after-deadline/clipboard-observation-t168deadline29.json`, SHA-256 `93C15EACEFFEDA43F4071C9971D83C0989D2A184CD9F942B5BF511963B77A538`.
- Target APK SHA-256: `249979459A547401589E761BD622CB30FEF8F0B7739C6F9F3BBFF55B8E4EF2B9`.
- Observer/test APK SHA-256: `B82C4E6508EF72ACFDA10B9654EEFA5ED15E7F9A22EF616FE6A20FF09D93CF4F`.
- `run-clipboard-observation.ps1` SHA-256: `5E5BE53AE7B30AF14DEEB4DB05F47BB93E1497871BD787DDA12C9CA341D091B1`.
- `test-clipboard-controller-synthetic.ps1` SHA-256: `856128E14FF30C21D7667D529721E391194832220B2C27EE141FB3A72103670D`.
- `ClipboardTargetCopyActivity.kt` SHA-256: `069D80CABE960D3D7C5DB795BFD74E4138291169EB0231899C562DDB25D0EE66`.
- `AndroidClipboardManagerService.kt` SHA-256: `FA906B44607BD28319D8E13D695B2F857171D340F57B19ED36B4B8F0CCA410A1`.

## Limits

This is one physical API 29 run against a debug audit target in a dirty worktree. It does not establish production R8/signing, real-password behavior, all Android/OEM lifecycle paths, or clipboard behavior across other APIs. The marker was explicitly cleared only after the observer verified ownership; the read-back showed it absent. This evidence is not candidate-bound or independently reviewed. T168 remains open.
