# T168 candidate 01b1d8a — FIDO notification privacy follow-up

This folder records a focused device run of the exact candidate's `Fido2AuthNotificationPrivacyDeviceTest` on API 35 AOSP ATD. It remains separate from the sealed candidate capture and independent reviewer response.

## Result and scope

Both cases passed (2 tests, 0 failures, errors, or skips). The run verifies that a synthetic relying-party marker is absent from the public notification version and that a posted synthetic authentication notification is removed from Android's active notification manager. The test's `finally` block cancels its synthetic notification and deletes its test channel.

The result is limited to one API 35 emulator and this test-owned synthetic notification. It does not prove notification cleanup for every process-death/OEM path, production R8/signing, or heap/provider erasure. Reviewers own disposition of `U-FIDO-AUTH-NOTIFICATION-PRIVACY-DEVICE-TEST-001`.

Run `python verify-evidence.py` from this directory to validate the candidate/source binding, JUnit report, command output, cleanup observation, and checksums.
