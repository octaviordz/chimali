# T192/T193 — clipboardAudit observer manifest + minified scheduled-attempt (c90dcff6, emulator-5554 API 35)

## T192 — USAGE-U-CLIP-OBSERVER-TEST-MANIFEST-001 (observer provider removal)

- `instrument-observer-isolation-clipboardAudit.txt` — `ClipboardObserverIsolationTest`
  **OK (1 test)** on `com.chimali.clipboardaudit` / `.test` (debuggable audit variant).
- `merged-manifest-clipboardAuditAndroidTest.xml` — merged androidTest manifest for the
  clipboardAudit variant: `LeakCanaryFileProvider` is ABSENT (the
  `androidTestClipboardAudit` source-set manifest applies `tools:node="remove"`).
- `dumpsys-clipboardaudit-test-package.txt` — runtime `dumpsys package
  com.chimali.clipboardaudit.test`: zero registered content providers.

## T193 — USAGE-U-CLIP-TARGET-AUDIT-MINIFIED-ACTIVITY-001 (minified scheduled-attempt)

- `clipboard-observation-c90_emu_min_sched01.json` — `run-clipboard-observation.ps1`
  `scheduled-attempt` against `com.chimali.clipboardaudit.minified`: **Unverified
  (synthetic cleanup failed)**, `failureCode=ControlledPackageAccessUnavailable`,
  `failedAt=device-preflight`. Structural cause: the harness contract requires
  `run-as` controlled file handoff (`run-clipboard-observation.ps1` ~line 258);
  the minified package is non-debuggable (`run-as-minified-preflight.txt`:
  "package not debuggable"). This is the harness correctly refusing, not a product defect.
- `instrument-observer-isolation-clipboardAuditMinified.txt` — same isolation test on the
  minified pair **fails** at `launchAndRead` ("Observer did not emit a result record"):
  the test reads the observer result via `run-as <testPackage>`, also impossible on the
  non-debuggable minified test package. Same structural limitation.
- `merged-manifest-clipboardAuditMinifiedAndroidTest.xml` +
  `dumpsys-clipboardaudit-minified-test-package.txt` — **finding**: the minified
  androidTest merged manifest RETAINS `leakcanary.internal.LeakCanaryFileProvider`
  (registered at runtime in `com.chimali.clipboardaudit.minified.test`). The
  `tools:node="remove"` override lives in `src/androidTestClipboardAudit/`, which only
  applies to the `clipboardAudit` build type's androidTest — there is no
  `androidTestClipboardAuditMinified` source set. Whether this contributed to the
  observer-process behavior is unproven; logcat shows `ClipboardObserverActivity`
  did reach visibility on the minified pair.

## Post-fix verification (2026-12-13, second pass)

The missing `app/src/androidTestClipboardAuditMinified/AndroidManifest.xml` override was added
(mirrors `androidTestClipboardAudit`: `tools:node="remove"` on
`leakcanary.internal.LeakCanaryFileProvider`). Rebuilt via
`:app:assembleClipboardAuditMinifiedAndroidTest -PchimaliTestBuildType=clipboardAuditMinified`.

- `merged-manifest-clipboardAuditMinifiedAndroidTest-postfix.xml` — provider now ABSENT;
  LeakCanary activities retained.
- `dumpsys-clipboardaudit-minified-test-package-postfix.txt` — `grep -c Provider` = 0 at runtime.
- `instrument-observer-isolation-clipboardAuditMinified-postfix.txt` — isolation test still fails
  at `launchAndRead` with the identical run-as boundary error, confirming the provider was NOT
  the blocker; `run-as` on the non-debuggable package is the definitive limitation.
- Test APK SHA-256 (post-fix): `e9f84d55469224355e3f0b9ac84da4df2aa9e9630f0173c86230f8b3c635e17f`.
