# Bluetooth and onboarding host evidence — candidate 3b349c

**Candidate commit/tree:** 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774  
**Checkout:** clean detached candidate worktree at D:\octav\source\repos\.worktrees\chimali\feature065-candidate-3b349c  
**Invocation:** .\gradlew.bat :core:bluetooth:testDebugUnitTest :feature:onboarding:testDebugUnitTest --console=plain --no-daemon --rerun-tasks  
**Date:** 2026-11-23

| Suite | Result | Retained report |
|---|---:|---|
| BluetoothHidAuthenticatorImplTest | 3/3 passed; 0 failures, errors or skips | [XML](candidate-3b-bluetooth-onboarding-results-20261123/TEST-com.chimali.core.bluetooth.impl.BluetoothHidAuthenticatorImplTest.xml) — SHA-256 8DD0D43C6E7F484E458695144B010C6ACF012420753387705F9A4A4465B4E082 |
| OnboardingViewModelTest | 7/7 passed; 0 failures, errors or skips | [XML](candidate-3b-bluetooth-onboarding-results-20261123/TEST-com.chimali.feature.onboarding.presentation.viewmodel.OnboardingViewModelTest.xml) — SHA-256 726A944E5678573D55E211ADD1CE62578316F784EB4918BF19E79860A3B1DAEC |

The Bluetooth suite exercised permission-failure diagnostic redaction, stop/reset behavior, disconnected-profile handling, advertising state and host callbacks. The onboarding suite exercised sanitized storage-error reporting and saving-state cleanup, selection validation, persistence, navigation defaults and back-to-intro state. These are host unit tests only. They do not establish Android Bluetooth profile/device lifecycle behavior, Compose rendering/runtime retention, or configured diagnostic destination output.

This adds candidate-specific evidence for the corresponding source and test usages in source-inventory.json; it does not close T121's broader owner-by-owner terminal-outcome and retention audit or T122's per-emitter destination reconciliation.