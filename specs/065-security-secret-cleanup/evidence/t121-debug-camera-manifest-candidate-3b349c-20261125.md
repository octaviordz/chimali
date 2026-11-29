# T121 candidate 3b debug-camera manifest owner outcome

## Candidate and source

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Usage: `U-APP-DEBUG-CAMERA-MANIFEST-001`.
- Candidate source: `app/src/debug/AndroidManifest.xml`, SHA-256 `62F1852626000D6FD41393FDF39EA368332A6A44200FAF1F22B6945D66362FC9`.

## Candidate build observation

Ran `./gradlew.bat :app:processReleaseMainManifest :app:processDebugMainManifest --no-daemon --console=plain` from the clean frozen candidate worktree. The task succeeded. The retained verifier and output are under `candidate-3b-t121-debug-camera-manifest-20261125/`.

- `debug` merged manifest: CAMERA permission present; `android.hardware.camera` feature present with `android:required="false"`; SHA-256 `8DB32CF00A9699EBD34C50A08CA966AF3ED39F6FD2C5899B20B6FC9664D3BDDA`.
- `release` merged manifest: CAMERA permission absent; camera hardware feature absent; SHA-256 `EB30C3F34283AD6099BC24910024B5A33D9A965F7F472A5B4A08CBFB729C1F8A`.

This verifies the declared variant packaging outcome for this candidate. It does not exercise camera permission grant/denial, scanner UI, camera frames, ML Kit decoding, provider/native retention or OEM behavior.

## Boundary and owner scope

The manifest owns only debug-variant permission and optional-hardware declarations; it represents no image, decoded QR string, seed, mutable buffer or other secret. No registered platform text boundary applies to this static declaration, so `boundary_ids` remains blank with this source-specific rationale. `BND-SYS-001` applies separately to the runtime `MnemonicQrScanner` camera/ML Kit `Barcode.rawValue` ingestion path. Package installation/permission behavior remains Android Package Manager/platform-owned and is not asserted to erase or expose camera data. No application secret acquisition, transfer or cleanup outcome belongs to this manifest owner.

## Status

The candidate revision and exact debug/release merge were reconciled in the inventory. Runtime permission behavior and the separate scanner/provider lifecycle remain UnVerified; this bounded reconciliation does not close T121.
