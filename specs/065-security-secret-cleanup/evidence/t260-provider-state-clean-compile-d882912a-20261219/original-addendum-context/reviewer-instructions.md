# Reviewer instructions — T260 clean compile provenance addendum

Please review the compile-provenance correction for the already-reviewed T260 provider-state candidate. This is an additive supplement; the revision-3 packet, T. A.'s response and all earlier evidence remain preserved.

## Exact candidate

- Commit: `d882912acb6f17c1087a077d70295b99257259bc`.
- Tree: `f11f6c41f553c0c8b466cca0477d0a065eac9ad8`.
- Test source blob: `854501bc6cd513473623a7c116e4781c689eeedd`.

## Review request

1. Verify the addendum ZIP SHA-256 sidecar, ZIP CRC and every entry in its SHA-256 manifest.
2. Review `compile-provenance-correction.md`. The original revision-3 compile was run from a dirty worktree: `Fido2DatabaseCleanup.kt` had the working-tree blob `6e7fea821740b9603b189d95a1ab44eb06cba108` while candidate `d882912a` contains `be6c947bfd4456892e6868fe4c52f8af66a1c0dd`. The changed lines are documentation comments, but the original build recompiled `:feature:fido2:compileAndroidMain`; treat that earlier compile log as non-clean candidate evidence.
3. Verify the clean offline compile transcript and run `verify_clean_compile.py` against a repository containing the candidate commit. The fresh compile used Gradle 9.6.0 and JetBrains JBR 21.0.10; the focused Android test-source compile succeeded with 156 tasks executed.
4. Confirm whether this clean compile evidence resolves the compile-provenance issue in your prior response. Preserve its disposition **Unresolved pending production-equivalent instrumentation** unless the separately required four-case device execution is accepted.

## Limits and response

The addendum is compile-only. It contains no instrumentation results, installed APK, signing proof, device identity, DEX analysis or telemetry attribution. The required runtime evidence remains four tests executed in a dedicated controlled process on an authorized production-equivalent target, with exact candidate/artifact binding, device/API identity, JUnit results, provider branch marker, provider-origin/classloader evidence where claimed, logs, hashes and exit status.

Return a short candidate-bound addendum stating whether the compile correction is accepted, any remaining concern, reviewer identity/eligibility and prior participation, and a SHA-256 manifest. Do not close T260 or infer production, release, integration, publication or promotion acceptance.
