# T181/T188 passkey storage-error review supplement

This packet is bound to candidate `57308f4c229816319331024a5219579c8333cbba`, tree `84fcea215cafa19e072b4eb8e8abec5ae42f3e2e`. It requests independent reassessment of `USAGE-U-FIDO-PASSKEY-STORAGE-ERROR-001`, which remains unresolved in the current T181/T188 registers.

## Exact-candidate evidence

The host report records `26` tests, `0` failures, `0` errors and `0` skips. It contains a direct test for fixed-message sanitization, cause suppression, marker removal and cancellation propagation. It also contains a repository-bound `PasskeyEventStoreRepositoryImpl.append` failure test: the mocked encryption operation throws a marker exception; the caller sees only `Passkey storage operation failed`, with no cause or marker, and observed key/plaintext buffers are erased.

The packet includes `StorageResult.kt`, the event-store and snapshot repository call sites, and the exact host test source. The snapshot repository call sites are included for scope review but do not have a new matching failure injection in this supplement. Evidence is synthetic host-JVM behavior only; it does not establish Android/iOS device behavior, production R8/signing, provider/native/OS retention, database/WAL/media erasure, hosted integration, or release acceptance.
