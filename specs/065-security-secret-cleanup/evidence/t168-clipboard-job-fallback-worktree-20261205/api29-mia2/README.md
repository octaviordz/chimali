# T168 clipboard cleanup after process termination — worktree probe

**Result:** `Unverified` for the required cleanup claim; the synthetic password marker remained present after the 30-second deadline. The system job did start, but Android 10/API 29 denied its background clipboard metadata read because the app was not in focus. The independent foreground observer then cleared the marker only after confirming ownership and verified it absent.

## Run identity and scope

- Device: physical Xiaomi Mi A2, Android 10 / API 29.
- Run ID: `t168jobdeathapi29`.
- Case: ordinary process termination (`am kill`), then observation after the scheduled deadline.
- The target published a synthetic clip with `EXTRA_IS_SENSITIVE=true`. No user credential or clipboard text was recorded.
- The observer read metadata only. Its final ownership-checked cleanup returned `clear-request-submitted`; its follow-up observation was `absent`.
- This was a dirty-worktree experiment based on `9907fc5686822e90f9402772f24ff01fd621b2a0`, not a candidate-bound or independently reviewed result. The temporary JobScheduler implementation has been removed because the runtime check showed Android would not allow the background job to perform the ownership check.

## Findings

The target process was absent at the observation checkpoint. The observer ran at elapsed time `1,140,169,300 ms`, approximately 34.6 seconds after publication and 4.6 seconds after the scheduled deadline. It reported `marker-match`, with `sensitiveFlag=true`.

Logcat confirms that Android started `ClipboardCleanupJobService` in a newly created target process. ClipboardService then logged: `Denying clipboard access to com.chimali.clipboardaudit, application is not in focus neither is a system service for user 0`. The job therefore could not read ownership metadata and correctly did not clear blindly. This demonstrates why a background JobScheduler callback cannot safely complete this cleanup on this API 29 device.

## Artifacts and provenance

- `clipboard-observation-t168jobdeathapi29.json` contains the sanitized controller receipt and observer record.
- `clipboard-access-denial.txt` records the relevant platform log event and service identity without clipboard content.
- Target APK SHA-256: `e4a431b39a45a71543a271930e1602708091c4e67b67bb8a12396dbe6166f582`.
- Observer APK SHA-256: `d3a257e03234045518bbcefb4b72355ca81629208fef7f2bee2c3d3891932af3`.
- Host controller SHA-256: `b64a7644f82818c8b09d1e4d9afc1e3b386a4310026d5c5fa523ce174d18eab4`.
- Source snapshot was not committed; source and manifest digests are retained in `clipboard-access-denial.txt`.

The first controller invocation failed preflight because the connected-test task had removed both audit APKs. It had no target-ready receipt and did not run the clipboard scenario. The successful run followed manual installation of the two isolated APKs and is the JSON receipt included here.

This result is limited to the Mi A2/API 29 debug audit build. It does not make a claim about API 35, force-stop, other OEMs, or production signing/R8. Automatic cleanup remains best-effort and can be interrupted by process death or platform clipboard restrictions.
