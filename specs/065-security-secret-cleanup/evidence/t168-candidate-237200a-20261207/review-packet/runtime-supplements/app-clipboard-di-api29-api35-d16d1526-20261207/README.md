# Clipboard DI wiring evidence — d16d1526

Candidate d16d1526bbbabce5454528f84f1b8f0891486e53 / tree da06f9a54bc4324f91f1e1b666e79377bb2d4c39; canonical coverage capture 3d40a43e-33b4-43fd-9bf4-a2c959488763.

The exact-candidate VaultPasskeyWiringTest suite was run on the physical Xiaomi Mi A2/API 29 and AOSP ATD/API 35 emulator. Both device reports show 5/5 passing, including productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder. That case resolves the production Koin graph's ClipboardManagerService to AndroidClipboardManagerService and checks module-order compatibility.

This evidence supports DI binding only. It does not exercise clipboard contents, sensitive metadata, cleanup, interruption, process death, system history/sync, or heap/storage erasure. It is shrunkDebug, not production R8 or signing. Independent review is required; no disposition is inferred.
