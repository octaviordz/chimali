# T168 clipboard process-termination observation — 4e902fa

## Candidate and build binding

- Candidate source commit: `4e902fa7e168c87d4f01d97676a8c1945df53cc4`
- Candidate source tree: `a25fff5b1122a3a607828ce9516a097e4ea65c10`
- Device: Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`, fingerprint `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`.
- Build command: `gradlew.bat -PchimaliClipboardAudit=true :app:assembleClipboardAudit :app:assembleClipboardAuditAndroidTest --no-configuration-cache`.
- The `clipboardAuditAndroidTest` variant was built from `app/src/androidTestClipboardAudit/AndroidManifest.xml`. Its merged test manifest omits `LeakCanaryFileProvider`; the test APK was freshly built after the committed source change. Target APK, observer APK, merged manifest, source files and controller are hash-bound in `evidence-manifest.json`. APK binaries are not included.

## Observation

The synthetic target published a sensitive clipboard entry and scheduled clearing for 30 seconds after publication. After confirming the target was backgrounded, the operator issued ordinary `am kill` and waited until after the deadline. The independent observer found the synthetic marker still present with `sensitiveFlag=true`. The result is `Observed`; there was no target terminal cleanup outcome. The observer then performed ownership-checked cleanup and verified the marker absent (`verified-absent-after-clear-request`). Both audit-only packages were uninstalled, and package absence was verified after the run.

The receipt contains no clipboard text or real credential. The initial exploratory run against stale APK outputs is excluded; only the fresh post-commit run is retained here.

## Scope and limits

This is one synthetic `clipboardAudit` run on one physical API 29 Xiaomi device. It confirms that this in-process scheduled cleanup did not run after ordinary process termination in this cohort. It does not establish production signing/R8 behavior, other Android versions or OEMs, force-stop behavior, clipboard history/provider semantics, behavior for real credentials, or secure erasure.

## Verification

From the repository root run:

```powershell
python specs/065-security-secret-cleanup/evidence/t168-clipboard-process-term-4e902fa-20261208/verify-clipboard-followup.py
```

The verifier checks the candidate commit/tree, source and receipt hashes, observation classification, 30-second timing, owned-marker cleanup, package cleanup receipt, and the supplement checksum manifest. This evidence requests independent reassessment; it changes no reviewer disposition and does not close T168.
