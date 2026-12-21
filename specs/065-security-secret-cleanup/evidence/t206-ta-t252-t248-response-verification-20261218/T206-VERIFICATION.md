# T206 response verification record

**Verification date:** 2026-12-18  
**Reviewer:** T. A. — Independent security reviewer  
**Owner rule:** Prior review participation is permitted when disclosed; independence from implementation/test authorship and absence of actual conflicts remain required. The owner confirmed cross-session independence. T. A. attested to no authorship/material implementation and no known conflict, while disclosing prior T252 and T248-row assessments.

## Integrity checks

| Artifact | Result |
| --- | --- |
| `TA-T252-T248-20261218.zip` | SHA-256 matches `fef99a52a1ae0518a6b728fd53b0b2936be6741ee1af4e0913a9c5c695f6ee72`; ZIP CRC passes |
| Outer manifest | SHA-256 `30387f5620549e517414266d3d5dda72966d3ef4c74916e6b5c13c2db5988bfa`; both nested ZIP digests match |
| `T248.zip` | SHA-256 matches `f0d3b6246966d197898e2e765c8ba3c208b14b629aeb297525ccd8b5d7c61979`; CRC and nested payload manifest pass |
| `T252.zip` | SHA-256 matches `e398b18d287315dba7c79eaeeb1d52b128cfd7e2a36b5bd5bfeb40f287068279`; CRC and nested payload manifest pass |
| T248 source/evidence packet | Candidate/tree, four Git blobs, 19 packet hashes, exact template identity and host JUnit 3/3 pass; ZIP CRC passes |
| T252 source/evidence packet | Candidate/tree, eight Git bindings, 36 manifest entries, ASUS/API 35 JUnit 1/1 and 312-frame measurement pass; ZIP CRC passes |
| T248 additional helper source | Reviewer-cited `OwnedResourceCleanup.kt` candidate blob independently matches `3d82838e4b5fd746ec19b0c8a08c9e1d302edb21` |
| Candidate lineage | T248 `3b03ea06` and T252 `099d315f` resolve to the stated trees and are ancestors of this checkout |
| Historical ledger inputs | R10 T181/T207 folder manifest (`8ec2c665e62c4abf54db4d29b5caf02c06d1f99543e6d2934b8f7a129b010738`) and R15 T188 folder manifest (`9be3d5ff1cd70c990a001e9d96acd3d02161f2ca28e413d485b154938c61d56a`) verify before reconciliation; preserved ledger files match their recorded SHA-256 values |
| CSV responses | T248 exact row; T252 two ordered scopes; template-owned IDs/candidate fields preserved; reviewer fields populated; all three dispositions are Accepted with limitations |

The reproducible verifier is `reconcile_reviews.py`. It runs the two sealed packet verifiers, validates the response archives/manifests and schemas, checks candidate trees/ancestry and source, then creates the additive R11/R16 views. It completed successfully:

```text
PASS: 19 packet hashes, candidate/tree, 4 source blobs, 3/3 host JUnit and response template verified
PASS: 36 manifest entries; 8 source bindings; candidate 099d315; ASUS/API 35 JUnit and frame measurement verified (312 frames)
PASS: outer ZIP SHA/CRC/manifest, both response ZIPs/manifests, response schemas and immutable fields, candidate bindings, both packet verifiers
PASS: preserved R10 T181/T207 and R15 T188 ledger manifests and source hashes
PASS: T181 66 Accepted with limitations / 17 Unresolved; T207 93 / 43; T188 R16 86 / 10
Current HEAD/tree: 3b03ea064874a7590ebf4e3e474d19a0d5812d4a / 585385ab35d5a3371c98e9221d5c67c690112c8c
```

## Register treatment

- R10 T181 and T207 CSVs and R15 T188 ledger are copied byte-for-byte as historical inputs. Their original counts and decisions are unchanged.
- R11 adds T252's `099d315` T181 and T207 acceptance separately. T181 changes from 65/18 to 66/17; T207 changes from 92/44 to 93/43, where counts are Accepted with limitations / Unresolved.
- R16 adds T248's exact `3b03ea06` T188 acceptance. The T248 source matches the reviewed commit at current HEAD; the unrelated changed `FidoBleReconnectStressDeviceTest.kt` source row remains Unresolved. The 96-row candidate-aware T188 view changes from R15 85/11 to R16 86/10.
- The old `67d2e5a5` T252 technical Unresolved and T207 Accepted-with-limitations decisions remain historically valid for that candidate. They are not overwritten by `099d315`.
- The R6 T188 Rejected disposition at `a221f970` remains preserved. The later T248 acceptance applies only to `3b03ea06`.

These are bounded, candidate-aware dispositions. They do not close T181, T188 or T207 overall, nor grant release, production, hosted integration, publication or promotion acceptance.
