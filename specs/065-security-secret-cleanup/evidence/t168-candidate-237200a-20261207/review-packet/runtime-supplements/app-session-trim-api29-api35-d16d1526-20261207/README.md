# App session-trim callback evidence — d16d1526

Candidate d16d1526bbbabce5454528f84f1b8f0891486e53 / tree da06f9a54bc4324f91f1e1b666e79377bb2d4c39; canonical coverage capture 3d40a43e-33b4-43fd-9bf4-a2c959488763.

The production Application memory-trim callback was exercised with the exact candidate source on a physical Xiaomi Mi A2/API 29 and an AOSP ATD/API 35 emulator. The instrumented test invokes the three listed severe trim levels and asserts that the production MasterSeedProvider generation advances exactly once for each callback; the test clears the synthetic in-memory session in a finally block. Each device run reports one passed test with no failures, errors, or skips.

This evidence supports only the behavior of the callback when invoked. It does not show that Android will deliver a callback before process termination, or prove heap/native/provider/database/WAL/physical-media erasure. The variant is shrunkDebug, which disables R8 optimization/obfuscation; the result does not establish production signing, OEM coverage, iOS behavior, or release readiness. Independent review is required.

See evidence-manifest.json for source, report hashes, device identities, command, and exact limits.
