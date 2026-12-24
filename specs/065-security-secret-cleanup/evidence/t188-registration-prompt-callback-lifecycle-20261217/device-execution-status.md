# Device test execution status

The focused test `RegistrationPromptSystemCallbackDeviceTest#delayedCallbackFromCancelledPromptKeepsReplacementPromptOwnedAndCarriesOldId` has not been executed on a device.

Attempted emulator: `sec065_candidate3b_aosp35`, API 35 AOSP. The process was launched read-only, with snapshots disabled, headless, on emulator port 5556, and with temporary user/emulator homes redirected to the worktree's `.tmp` directory. Startup repeatedly failed with:

```text
ERROR | Unexpected error while creating: C:\Users\octav\.android\avd\sec065_candidate3b_aosp35.avd\snapshot.lock.lock (error: 5)
```

ADB inventory after stopping the failed emulator:

- Port 5038: no devices.
- Port 5039: no devices.
- Port 5037: daemon could not start in this session.

The temporary emulator process, log files, and temporary homes were stopped/removed. No AVD contents or existing user lock files were modified. The device test must be run after an authorized Android device becomes available or the AVD lock permission issue is resolved.
