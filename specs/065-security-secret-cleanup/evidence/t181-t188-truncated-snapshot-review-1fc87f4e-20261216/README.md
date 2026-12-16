# T181/T188 truncated snapshot decoder review supplement

This packet is bound to candidate `1fc87f4e4a42633b95bc5bb07470953f42e4d61c`, tree `aac8530c79d872fbc8c861e7adf04d22580c6609`. It requests independent reassessment of `USAGE-U-FIDO-PASSKEY-SNAPSHOT-DECODE-OWNER-001`, which remains unresolved in the current T181/T188 registers.

## New evidence

The `SensitiveJsonFields.decode` path captures a synthetic `rpId` into a mutable array, then encounters a later truncated `userId` value. The decoder is never invoked, and the same array reference retained by the test is verified zeroed after the parse exception. This is direct evidence for cleanup of earlier extracted parser-owned fields when parsing later JSON truncates. The source also contains an existing snapshot attachment-failure cleanup path and a test for decoded state/credential ID cleanup when attachment fails.

The exact-candidate focused JUnit report records `26` tests, `0` failures, `0` errors and `0` skips. The test uses synthetic data on the host JVM. It does not establish cleanup of immutable serializer/provider/native copies, every malformed-input or cancellation branch, platform runtime behavior, or production release properties.

The reviewer should provide separate T181 and T188 dispositions and state whether the new test closes the identified row-level gap.
