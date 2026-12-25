# T260 release-provider run — initial failed attempt

This is an additive record of the first instrumentation attempt before the test-only follow-up. The sealed R3 packet and its evidence remain unchanged.

- Candidate: `d882912acb6f17c1087a077d70295b99257259bc`
- Tree: `f11f6c41f553c0c8b466cca0477d0a065eac9ad8`
- Device: Nokia 5.4, serial `[device serial redacted]`, Android 12 / API 31, `arm64-v8a`
- Variant: non-debuggable `release`; R8 minification and resource shrinking enabled
- Signing: local release certificate SHA-256 recorded in `apk-provenance.txt`; this is not an established Play/publisher identity
- Tests: 4 total; 3 passed, 1 failed, 0 errors, 0 skipped
- Failure: `productionLoaderReplacesExistingProviderAndSupportsNameBasedMlDsa` threw `NoSuchFieldError: No field INSTANCE ...` after the marker reported `synthetic-sentinel:bc-absent`. The other three snapshot/cleanup/restoration tests passed.
- Gradle command selected only `com.chimali.ProductionProviderRegistrationTest`; the first malformed filter attempt failed before device work and is not part of this run.
- Interpretation: release R8 removed the Kotlin object singleton field referenced directly by the cross-APK test call. This is a test-to-minified-target ABI mismatch, not evidence that the production path itself failed. The follow-up changes the test to enter through `PostQuantumCrypto`, whose production constructor invokes the loader.
- No real credentials or user content were used. No existing Chimali install was present before the test. No release/publication was performed.

All files here are sanitized outputs; the focused logcat excludes unrelated system lines. APK bytes remain in the candidate worktree build outputs and are bound by hashes in `apk-provenance.txt`.
