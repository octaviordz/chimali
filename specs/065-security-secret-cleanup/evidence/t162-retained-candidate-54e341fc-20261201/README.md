# T162 candidate comparison retention

**Status:** Verified local retention snapshot for the scoped comparison. It preserves the exact sealed candidate run, published transformed target, canonical comparison, owner/reviewer records, and trusted harness inputs. The comparison is non-promotable; this package does not claim integration or release approval.

## Retained artifacts

- `candidate-run/54e341fc-4cf0-4ce6-846c-3cc69b20ddb1/`: candidate `0fef38a219f01d17fe438899b45caf523c5b033f` / tree `eef13cad10e47524ed318f00be5c1036ead71a09`, including sealed V2 removal proof. Bundle SHA-256 `80a96f6d547914210b2f45476ae570598b0f4941d057461968cebb1e761358d4`; 3,664 files / 46,938,617 bytes.
- `canonical-comparison/`: canonical baseline-resolution binding plus final trusted verifier `decision.json` and `decision.md`; comparison result Passed, compatibility/regression/floors/tests passed, promotion false, integration Unverified.
- `canonical-comparison/retained-replay/`: a fresh trusted verifier replay from the retained target bundle/index and candidate bundle; the comparison outcome reproduced with no changed evidence.
- `published-baseline/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/`: exact published transformed target run; bundle SHA-256 `23a671910c4587f303ee542f4e8cfae3458521feaf89d715ba5f0b26f19e253f`; 3,350 files / 41,008,250 bytes.
- `published-baseline/baselines/current.json`: exact accepted archive index used by canonical comparison. The archive ref was verified at commit `f882791344e10b2d378ce2cc0abcb615b4ad94d2`; index SHA-256 `cb1ea2e3c9236df045b8146163ec477506bc3639abd9918b68b699460936165b`.
- `published-baseline/assessments/5826020c-430c-4dc2-82cd-3bee8014a5ae/`: target acceptance record, canonical owner review receipt, retained verifier decision and third-party reviewed decision.
- `published-baseline/target-publication-receipt.json`: guarded publication receipt with `content_readback_verified=true` and read-back commit matching the remote ref.
- `target-refresh-review-packet/`: exact target review packet, supplemental reviewer disposition and their manifests. The reviewer approved target refresh only; reviewer G.H. is identified in the supplement per the owner's instruction, role was not supplied, and no explicit independence attestation was provided.
- `publication-history/`: preserves the first immutable owner review attempt and its retry verifier output. That attempt’s suffixed verification-directory path was rejected before archive mutation; the subsequent canonical-path owner receipt is the one bound to the successful publication.
- `trusted-harness/`: all 20 policy-required files exported from harness commit `72d7c2a363a380a006cbf4a086602cdb9892bfe6`, tree `324b3a72d6701e425d8b827b458e393de64abfd4`.
- `SHA256SUMS.txt`: per-file SHA-256 manifest for this complete retention directory, excluding itself.

## Integrity and result

The copy was checked against the source candidate and published target bundles. The retained evidence records 301 candidate suites / 1,915 cases (1,910 passed, 0 failed, 0 errors, 5 skipped in non-required suites), complete collection, passing floors, compatible measurement profile, and non-decreasing applicable regression checks. The `:core:bluetooth` removal proof is bound to the exact candidate and published target inventory/counters; target counts are preserved and candidate aggregate counts exclude the removed module.

A post-capture console warning said Android could not remove the temporary test-filter file because `com.chimali.fido2.test` was no longer installed. It did not create a collection error; actual removal of that file could not be independently observed and remains unverified. The target used the authorized AGP 9.5.1 transformation and one API 35 emulator. Hosted integration, production signing/R8, other OEM/runtime profiles, and release readiness are not established.

See [`../t162-canonical-comparison-5826020c-54e341fc-20261201.md`](../t162-canonical-comparison-5826020c-54e341fc-20261201.md) for the exact commands, identities, hashes and decisions.
