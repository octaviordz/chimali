# T121 Android clipboard Koin binding source trace — candidate 3b

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Related usages: `U-APP-CLIPBOARD-DI-001`, `U-CLIP-DI-001`, and `U-APP-CLIPBOARD-WIRING-TEST-001`.
- The source SHA-256 values below come from the exact-candidate inventory snapshot `evidence/source-inventory-candidate-3b-before-qr-scanner-reassessment-20261124.json` (snapshot SHA-256 `491251BC659522AF572680F3636B9D887490BF43F29E732FB1FADFBB3BF9E6B2`):
  - `core/common/src/androidMain/kotlin/com/chimali/core/clipboard/AndroidClipboardManagerService.kt`: `fa906b44607bd28319d8e13d695b2f857171d340f57b19ed36b4b8f0cca410a1`.
  - `core/common/src/commonMain/kotlin/com/chimali/core/clipboard/di/ClipboardModule.kt`: `6c73163c1b3a6b74ef5a3206da4f64d0e276e685174a5780cfef2c57f698f647`.
  - `app/src/main/kotlin/com/chimali/ChimaliApplication.kt`: `be99800640df71415b346bed5b7972551e2a9839b37001188542b3df2349f7c5`.
  - `app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt`: `0e984291f329c974d95adeb8ecb2aef06629ac8e13f6343ff3b5e5ecca767d9d`.

## Source trace

`AndroidClipboardManagerService` carries `@Single(binds = [ClipboardManagerService::class])`. `ClipboardModule` uses `@ComponentScan("com.chimali.core.clipboard")`, and `ChimaliApplication` includes `ClipboardModule().module` in its production Koin module list. These candidate source declarations form the intended Android binding path for `ClipboardManagerService`.

The retained API 35 `VaultPasskeyWiringTest` includes `ClipboardModule().module` in both relative core/feature module orders and checks graph creation. Its three test methods do not directly request `ClipboardManagerService` or `AndroidClipboardManagerService`; therefore that run is not a direct binding-resolution assertion. Supporting instrumentation summary: `evidence/candidate-3b-app-wiring-api35-results-20261123/vault-passkey-wiring-api35-instrumentation.txt` (SHA-256 `F5CF95F7270BFEE90F61D8BA2A147951B0B304250E8C63A85A4603466B7FCE77`).

## Result and limits

This source trace reconciles the candidate DI declarations and corrects the scope of the existing wiring test. It does not independently establish generated Koin registration, direct service resolution in the production graph, clipboard operation behavior, Android lifecycle cleanup, or provider/platform retention. Treat the graph-startup run as module-composition evidence only. The clipboard service's functional host/device evidence is recorded separately; T121 remains open.
