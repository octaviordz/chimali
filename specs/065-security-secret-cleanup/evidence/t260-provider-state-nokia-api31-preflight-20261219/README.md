# T260 provider-state Nokia device preflight

**Observed:** 2026-12-19 15:31 UTC

This is an additive preflight observation for the exact R3 candidate `d882912acb6f17c1087a077d70295b99257259bc` / tree `f11f6c41f553c0c8b466cca0477d0a065eac9ad8`. It does not supersede or modify the R3 packet, response, clean-compile addendum, or prior ADB recheck.

## Host ADB reachability and device identity

The restricted shell did not share the owner-visible ADB/USB transport. A host-access ADB query of `C:\Users\octav\AppData\Local\Android\Sdk\platform-tools\adb.exe devices -l` succeeded and listed serial `GZQL1849BAL52500036` as `device` (product `DoctorDoom_00WW`, model `Nokia_5_4`, device `DRD_sprout`, transport ID `1`). Read-only `getprop` queries returned:

- Model: Nokia 5.4
- Android: 12 / API 31
- ABI: `arm64-v8a`
- Build fingerprint: `Nokia/DoctorDoom_00WW/DRD_sprout:12/SKQ1.220119.001/00WW_3_46F:user/release-keys`

`pm path com.chimali` returned no package path (exit status 1), so no Chimali package was found for the shell's current user. No APK was installed, no app data was cleared, and no other user profile was inspected. The phone is a production `user/release-keys` build; this alone does not establish the exact app signing identity or approve an installation.

## Production signing preflight

Presence-only checks found each required `CHIMALI_RELEASE_*` variable absent from process, user, and machine environments: `CHIMALI_RELEASE_STORE_FILE`, `CHIMALI_RELEASE_STORE_PASSWORD`, `CHIMALI_RELEASE_KEY_ALIAS`, and `CHIMALI_RELEASE_KEY_PASSWORD`. No secret values were read. The reviewed instrumentation run requires the production-signed `release` target; a debug-signed, diagnostic, unsigned, or synthetic-key build is not an acceptable substitute.

## Result and limits

The Nokia is now reachable to host-level ADB and supplies a usable physical Android 12/API 31 target identity for further preflight. This did not satisfy the T260 run: production signing is unavailable, so no release APK or test APK was built or installed and none of the four reviewed cases was executed. There is no runner output, JUnit XML, provider-branch marker, or post-test device cleanup receipt. T260 remains unresolved pending the four cases on the candidate source under approved production signing, followed by independent review. T181, T207, DEX reconciliation, telemetry attribution, production acceptance and release readiness remain separate.
