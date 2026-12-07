# Mnemonic owner heap evidence — candidate 237200a

The exact-candidate `activityDisposalClearsSyntheticMnemonicOwnerWithoutRetainingLifecycleObjects` instrumentation test passed 1/1 on the physical Xiaomi Mi A2/API 29 and 1/1 on AOSP ATD/API 35. Five checkpoints were captured per device: baseline, derivation, active, disposed and terminal.

At the active checkpoint, the synthetic mnemonic text, cached PRK probe and cached parent private-key probe had strong roots; the derived-seed probe was not found. At disposed and terminal checkpoints, no target marker had a strong root on either device. The positive-control marker remained rooted at every checkpoint. However, API 29 still had **8 unrooted mnemonic-text matches and 2 unrooted PRK-byte matches** at terminal; their origin is unknown. API 35 had no unrooted target matches at terminal.

This supports a narrow Java-heap reachability claim for the tested synthetic mnemonic-owner teardown. It does not prove byte-level zeroization, removal of all cryptographic/provider copies, native/runtime allocator or Android Keystore erasure, or database/WAL/physical-media erasure. `heapAudit` is debuggable and unminified, so this is not production R8/signing evidence.

Exact source/build/analyzer/device/manifest bindings and sanitized marker counts are in `evidence-manifest.json`. Raw HPROFs and expected-marker dictionaries remain outside this packet at `D:\temp\SEC065-heap-candidate-237200a-20261207` with inheritance disabled and access limited to the current user and SYSTEM.
