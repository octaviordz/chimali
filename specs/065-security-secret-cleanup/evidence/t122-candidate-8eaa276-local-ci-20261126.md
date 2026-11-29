# Local CI result — candidate `8eaa276d`

## Candidate identity

- Commit: `8eaa276dfe282c937e4d499af3b4bbce47e63dc2`
- Tree: `44f7346825f2450688b14039a75eb3af0ec42baa`
- Branch: `codex/065-t122-bluetooth-hid-reviewed-fixes`

## Procedure and result

The repository pre-commit hook ran `tools/local-ci.ps1 -SkipClean` during creation of commit `8eaa276d`. The run completed with exit code 0 and printed `Pre-commit checks passed`.

Passed gates: KtLint, Detekt with auto-fix, Release lint, Compile All, Unit Tests, and KMP Android Host Tests. The final host-test invocation completed successfully; no connected-device suite was run by this hook. Hosted integration remains Unverified.

Environment: Windows PowerShell; Gradle 9.6.0; JDK 25 launcher. The commit was created only after the hook completed successfully.

## Limits

This records local build/static-analysis/host-test gates only. It does not establish live HID host behavior, production signing, production runtime destinations, rotated/fallback destinations, complete emitter/branch coverage, independent review, hosted integration, or overall Feature 065 acceptance. The result is specific to the commit and tree listed above.
