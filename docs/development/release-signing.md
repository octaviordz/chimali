# Android release signing

The `release` build type must use an explicitly configured production signing identity. It must not fall back to the public Android debug keystore. Release APK/AAB packaging fails when the signing identity is absent or partially configured.

Provide these process environment variables to the Gradle invocation or CI job:

- `CHIMALI_RELEASE_STORE_FILE`
- `CHIMALI_RELEASE_STORE_PASSWORD`
- `CHIMALI_RELEASE_KEY_ALIAS`
- `CHIMALI_RELEASE_KEY_PASSWORD`

Keep the keystore and passwords in the approved secret store; do not commit them or put passwords in Gradle command-line arguments. The release signing gate also verifies that the configured keystore path exists. AGP validates the key alias and credentials when packaging.

`devRelease` is a development-only signing identity used by isolated diagnostic/audit variants. It is not an acceptable identity for a product release. The debug, `shrunkDebug`, benchmark, and diagnostic variants remain available for their distinct development and test purposes.

Run `tools/security/test-release-signing-policy.ps1` to verify that missing and partial configuration fail closed and that a complete test configuration selects the intended signing identities. The test uses the local public debug keystore only to exercise Gradle configuration; it does not package or approve a product release.
