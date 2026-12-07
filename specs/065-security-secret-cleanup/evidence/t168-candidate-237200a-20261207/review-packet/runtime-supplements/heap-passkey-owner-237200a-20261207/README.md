# Passkey identity disposal heap evidence — candidate 237200a

The exact-candidate credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners test passed 1/1 on the Xiaomi Mi A2/API 29 and 1/1 on AOSP ATD/API 35. Each run captured baseline, active-owner and post-disposal terminal HPROFs. Candidate, capture, source, APK, analyzer and raw-file identities are bound in evidence-manifest.json.

At the active checkpoint, synthetic passkey identity fields are strongly rooted from the heap-audit Activity ViewModelStore through CredentialManagementViewModel.fullCredentialList into PasskeyCredential. After Activity/ViewModelStore disposal, no target marker is strongly rooted on either device. The terminal heaps still contain unrooted target matches (API 29 hits [3,3,6,16,6]; API 35 [3,3,6,14,6]), with unknown origin. The positive control remains rooted.

The instrumentation asserts that the tested SensitiveCredentialText owners and credential-ID bytes are zeroed after disposal. This is bounded to those test-owned references and code paths. Heap results do not prove all-copy erasure or heap-wide zeroization, and do not address native/provider/keystore buffers, database/WAL/physical media, production R8/signing, OEM coverage, or release behavior.

Raw HPROFs, marker dictionaries and raw analysis outputs are excluded from this packet. They remain under D:\temp\SEC065-heap-candidate-237200a-20261207 with protected ACLs granting access only to the current user and SYSTEM. The packet includes only sanitized counts/root paths, hashes, byte sizes and capture metadata. Run python verify-passkey-heap.py from any location to validate the portable artifacts and, when available, the restricted raw files.
