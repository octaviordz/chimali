# T168 independent-review follow-ups — candidate 0de1089

## Candidate binding

These supplemental review materials apply only to candidate commit `0de10891578078bb1f527f825dcfa5c97d3b78af`, tree `1a6f7faf618622be1eddb57a4f1a0a307ff0ef37`. The sealed candidate packet remains `t168-candidate-0de1089-20261207/`; do not edit its blank 348-row response template or its checksums. Record responses in a separate sibling directory.

## Review scope

Please review the following exact-candidate supplements and return row-specific dispositions, rationale, and accepted limitations:

1. **Vault list/navigation lifecycle**: `t168-vault-list-lifecycle-0de1089-20261207/README.md` and `review-followup.md`. Reassess `U-VAULT-LIST-LIFECYCLE-ANDROID-TEST-001`, `U-VAULT-LIST-LIFECYCLE-001`, and `U-VAULT-NAV-OWNER-TEST-001`. The API 29 Mi A2 run covers 21 synthetic in-memory instrumentation cases: seven scenarios across PASSWORD, CREDIT_CARD, and NOTE, with 21 passed, zero failures, and zero ignored. Limit conclusions to this device and synthetic lifecycle/navigation behavior; this does not prove production persistence, API 35/OEM behavior, process death, heap absence, clipboard behavior, production R8/signing, native/provider/OS storage, or physical-media erasure.
2. **Vault ViewModel deletion heap**: `t168-heap-vaultdelete-0de1089-20261207/README.md`. Reassess the applicable vault mutable-owner/deletion row(s), especially `U-VAULT-ITEM-MUTABLE-OWNER-001`. The two-device synthetic heap cohort found zero strongly rooted target-marker matches at deleted/terminal checkpoints, while unrooted matches remained with unknown origin. Do not infer byte-level zeroization, absence from heap, production R8/signing, native/provider/OS storage cleanup, process-death cleanup, WAL or physical-media erasure, or real-secret behavior.

The supplements do not themselves change any reviewer disposition or the overall Pending status. Keep unsupported claims and all unrelated rows unresolved. Preserve the distinctions between source/test evidence, runtime evidence, heap evidence, production behavior, integration acceptance, and release readiness.

## Integrity and verification

The supplement checksum manifests and selected reviewer-facing documents had these SHA-256 digests when this index was prepared:

| Artifact | SHA-256 |
| --- | --- |
| `t168-vault-list-lifecycle-0de1089-20261207/SHA256SUMS.txt` | `a417cbd4d2d7c8b5e692ece9c3dc96c1fe5811b03d3223b9845c8215a4e39039` |
| `t168-vault-list-lifecycle-0de1089-20261207/README.md` | `156b10f42ec9b63d06800122def56d05e282f25d530b18703cdfd0a87b2e88ca` |
| `t168-vault-list-lifecycle-0de1089-20261207/review-followup.md` | `cebaaca1cdd30c77b1fd0d94788855f1762cdb8ae371d12f9c5c4d76b34e1fe2` |
| `t168-heap-vaultdelete-0de1089-20261207/SHA256SUMS.txt` | `60cc118fad42328278700456b9037886933bfec0a3aa154bc958c0bd0ca6f77f` |
| `t168-heap-vaultdelete-0de1089-20261207/README.md` | `d6cd8bff2a744c7504b15c6357642e7c59c18620df41e215cceb26473aa771d2` |

Run the sealed packet and supplement verifiers from the repository root:

```powershell
python specs/065-security-secret-cleanup/evidence/t168-candidate-0de1089-20261207/verify-packet.py
python specs/065-security-secret-cleanup/evidence/t168-vault-list-lifecycle-0de1089-20261207/verify-vault-list-lifecycle.py
python specs/065-security-secret-cleanup/evidence/t168-heap-vaultdelete-0de1089-20261207/verify-heap-followup.py
```

All three passed when this follow-up index was prepared. The reviewer should rerun them and independently verify the listed digests before relying on the evidence. The API 29 device has been disconnected; no further physical-device action is required to review these artifacts.
