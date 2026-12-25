# Owner signing and runtime decision

The project owner states that Chimali has no releases, production signing process or production signing identity. The review must not be blocked on creating a production signing identity, secret-manager setup, or appointment of a signing owner.

For candidate-bound runtime testing, the owner authorized an appropriate temporary local test key for the release-configured application and instrumentation test APK. The build must use the intended release variant and R8 configuration. Any current Gradle signing-input requirement is resolved with a temporary documented local test setup. Evidence must include app and test APK package/version identity, hashes, signing certificate fingerprints, exact source/commit/tree binding, installed-artifact readback, instrumentation target package, and actual test results. Passwords and private keys must not be included.

The permitted description is “release-configured, test-signed runtime result.” It is not production-signed and does not validate a future release-signing process. DEX approval and network-denial requirements are separate and remain in force.

This owner decision is included to resolve the prior ambiguity in “production-equivalent.” It does not itself grant task closure, production acceptance, release readiness, hosted integration, publication or promotion.
