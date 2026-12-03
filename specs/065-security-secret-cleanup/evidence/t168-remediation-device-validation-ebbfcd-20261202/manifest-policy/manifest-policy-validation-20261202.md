# T168 merged debug/release camera permission check

Date: 2026-12-02

## Provenance and scope

This check ran in the dirty implementation worktree `D:\temp\chimali-sec065-remediation-ebbfcd`, branch `codex/sec065-t168-remediation`, based on `ebbfcd4c97d9f8803ec6a81aed750ec44bd4c47`. It is not candidate-bound evidence for `b8859f87` or a release artifact.

## Results

- `:app:processDebugMainManifest` and `:app:processReleaseMainManifest`: passed.
- `tools/security/verify-debug-camera-manifest.ps1`: passed; merged debug manifest contains `android.permission.CAMERA`; merged release manifest does not.
- `tools/security/test-debug-camera-manifest-verifier.ps1`: passed all cases. The expected debug/release pair is accepted; debug omission, release leakage, and malformed XML are rejected.
- `tools/local-ci.ps1` now invokes both manifest processing tasks and both policy scripts.

## Exact artifacts

- Debug merged manifest: `debug-merged-AndroidManifest.xml`, 19,482 bytes, SHA-256 `8DB32CF00A9699EBD34C50A08CA966AF3ED39F6FD2C5899B20B6FC9664D3BDDA`.
- Release merged manifest: `release-merged-AndroidManifest.xml`, 14,777 bytes, SHA-256 `EB30C3F34283AD6099BC24910024B5A33D9A965F7F472A5B4A08CBFB729C1F8A`.
- Verifier: `tools/security/verify-debug-camera-manifest.ps1`, SHA-256 `605D92611D9533C4187D62056036E192941ECF7F4AC91046A0E602D4217428C8`.
- Regression script: `tools/security/test-debug-camera-manifest-verifier.ps1`, SHA-256 `0DD1BC6CAA90DBEBF8661DA8760C8FCD7DDC6F52C3D4362C5C14178AD7D50DA8`.
- CI integration: `tools/local-ci.ps1`, SHA-256 `40920CD20A7B81BEF7CEB8E1BA141B574D131DA70130591A5D752F69A6A998EE`.
- `validation-transcript.txt` contains the exact successful Gradle and PowerShell output.

## Limits

The result verifies local merged manifests from this dirty source tree. It does not establish the manifest in an owner-committed candidate, signed APK/AAB, Play-delivered package, or OEM permission behavior. Those remain unverified; T168 stays open.
