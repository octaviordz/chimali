# Candidate 3b app unit suite — 2026-11-22

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Clean detached candidate checkout; Windows; Gradle 9.6.0; JDK 25.
- Invocation: `.\gradlew.bat :app:testDebugUnitTest --console=plain --no-daemon --rerun-tasks`.
- Gradle resolved this alias to `:app:testShrunkDebugUnitTest`; BUILD SUCCESSFUL, 191 tasks executed.
- Result: 7 tests across 3 XML reports; zero failures, errors or skips.

| Report | Tests | Failures | Errors | Skipped | SHA-256 |
|---|---:|---:|---:|---:|---|
| `TEST-com.chimali.MainActivityPermissionDiagnosticTest.xml` | 2 | 0 | 0 | 0 | `96849B62643862A338FBFE0A822E225B45174C97604B3C095101AC3B6D602AB2` |
| `TEST-com.chimali.navigation.AppRoutingTest.xml` | 2 | 0 | 0 | 0 | `0E5CEF0CE5DC5E5F557C4466A5806798239186F7E50D9790DFDC125E892F3E34` |
| `TEST-com.chimali.WalletSessionMemoryPressureTest.xml` | 3 | 0 | 0 | 0 | `30F9B6C216268C036EEAB0DD4E2D86504204C08E23AA5A6513DED5E2B95505B1` |

This is the complete app unit-test task result on candidate 3b, not complete app integration, physical-device, heap or all-owner terminal-outcome evidence. T121 and T122 remain open.
