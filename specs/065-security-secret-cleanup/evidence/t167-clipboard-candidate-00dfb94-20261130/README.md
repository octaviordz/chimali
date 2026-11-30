# T167 Physical Clipboard Follow-up — Candidate 00dfb94

**Date:** 2026-11-30 (local)  
**Candidate:** `00dfb94b8cbf41214b93302b99f5924e2cc34a38` / tree `1ff8840a2709104eae2eb42a68e91d25304881c3`  
**Device:** Xiaomi Mi A2, Android 10 / API 29, build `QKQ1.190910.002`, MIUI `V11.0.28.0.QDIMIXM`, ADB serial `2ac6876`  
**Scope:** Isolated synthetic clipboard audit packages only (`com.chimali.clipboardaudit` and `.test`). No real credentials were copied. The owner-waived API 28 cohort is not claimed as tested.

## Build and procedure identity

The audit target and observer were built from this candidate's application source tree. Candidate `app/`, `core/`, and `feature/` had no worktree changes during capture. Target APK SHA-256: `2e655a036d0be3eec415621b4dbd3dac1a25f9dea3d10b5b24dd38414ffc8bdd`; observer APK SHA-256: `cf0417a1e16f54b0aa86f39f05b472306d8b6dbc162a8dad937ce54d0a4629e2`. Physical captures used controller source SHA-256 `2f072f1b312956ca85963e9d84ef32839fda1e351564e731d23b0b34d8fdbfd7`. The current controller, including later synthetic regression seams, has SHA-256 `1e446d4469d9d012cd46de8c4ef3ee395e6e08741d73e7d1cda1e1570bf304a2`.

## Results

| Case | Run | Result | What the evidence establishes |
|---|---|---|---|
| Ordinary background process termination | `t167-mia2-processkill-r2-20261130` | Passed | HOME and background state were confirmed; `am kill` was requested; the target PID was absent before observation; force-stop was not used. The separate observer still matched the synthetic marker. A test-only ownership check/cleanup then observed it absent. This differs from force-stop evidence. |
| Foreground 30-second scheduled cleanup | `t167-mia2-scheduled-20261130` | Passed | The target submitted the scheduled clear request and the independent observer found the synthetic clip absent. |
| Locked/sleep lifecycle | `t167-mia2-lockwake-r2-20261130` | Partial / Unverified | While asleep, the app reported `SkippedOwnershipUnavailable`, as designed. After wake, secure keyguard remained; no independent clipboard observation was made. The controller correctly leaves removal Unverified. |
| Post-lock test cleanup recovery | `t167-mia2-cleanup-recovery-20261130` | Passed for this later run | After the owner unlocked, a fresh synthetic copy replaced the previous audit marker, then its own 30-second cleanup was independently observed as absent. This does not retroactively prove the locked run's clipboard state at wake. |
| Clipboard preview | `t167-mia2-preview-r2-20261130` | Bounded non-exposure only | Twelve focused screen samples, approximately 1.1–1.3 seconds apart, were captured with per-frame window metadata. `AssistPreviewPanel` was present in every window sample; `ClipboardOverlay` was not reported. No synthetic text was visible in the reviewed frames. This does not establish whether the platform masked or omitted preview content. The scheduled clear was independently observed afterward. |
| TalkBack / accessibility speech | Not run | Unverified | At capture, `enabled_accessibility_services=null` and `accessibility_enabled=0`. No global accessibility settings were changed. Speech, navigation, and accessibility-node exposure therefore remain unverified. |

Run JSON artifacts, screen samples, per-frame metadata, and their SHA-256 values are in this directory. The screenshots contain synthetic-only test screens. The observer classified clipboard state without reading or exporting clipboard text.

The controller's synthetic regression suite passed all 19 cases, including a confirmed ordinary kill and a negative case where the PID remains present. PowerShell parsing and `git diff --check` also passed for the modified controller/test files.

## Disposition

The T167 evidence-collection task is complete with limitations recorded. The secure-keyguard post-wake removal observation and TalkBack behavior remain Unverified; API 28 remains waived, and other OEM/runtime cohorts were not tested. This does not close overall release readiness.
