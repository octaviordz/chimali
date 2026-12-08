# T168 focused security review addendum — legacy common-domain Passkey removal

This addendum requests candidate-specific review of the legacy common-domain Passkey path removal in candidate `9972d843a02d1f924519e8c8f5875feb67ea22d6` / tree `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b`.

## Candidate and evidence identity

- Capture: `e61b16ac-2fe0-45f9-8a40-47d6dd4c3166`; API 35 Android ATD; collection Complete; tests Passed.
- Trusted harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / tree `324b3a72d6701e425d8b827b458e393de64abfd4`.
- Comparison target: published run `5826020c-430c-4dc2-82cd-3bee8014a5ae`, original target `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tested transformed tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`, AGP 9.5.1.
- Canonical result: transformed-target comparison passed; collection, tests, floors, compatibility and regression passed. `promotion_eligible=false`, publication Pending, integration Unverified. This is not integration or release acceptance.
- The `:core:bluetooth` removal proof is bound to this exact candidate and the published target inventory/counters; original target counts are retained.
- Capture logged the post-workload cleanup warning `run-as: unknown package: com.chimali.fido2.test`; the warning is not represented as successful cleanup evidence.

## Change under review

The source delta removes six unreferenced legacy common-domain files: `Passkey.kt`, `PasskeyId.kt`, `PasskeyRepository.kt`, `Fido2Service.kt`, `PasskeyUseCases.kt`, and `PasskeyTest.kt`. Repository reachability inspection found no production callers, implementations, or DI bindings. Regenerated Android and iOS Koin modules no longer emit the orphan use-case factories. The active FIDO2 path remains in `feature/fido2`. The classification register no longer names the deleted common-domain models as active owners.

`candidate-source-delta.patch` is the exact source/document diff. `candidate-run/` is the exact capture, and `comparison/` contains the successful transformed-target-only decision. `prior-review/` preserves the completed d441834 review context; it does not change that prior record. `removed-passkey-usage-review-template.csv` maps all six removed source-inventory entries, including the three that were not rows in the prior 348-row reviewer response.

## Review scope and limits

Please assess each removed entry: whether deletion is accurate, whether any production or test path was missed, and the candidate-specific disposition. For the three entries previously recorded as Unresolved, explicitly state whether verified removal supersedes that disposition or whether another concern remains. For the other three inventory entries, state whether removal resolves the mapped owner concern.

For unaffected prior rows, explicitly state whether d441834 dispositions carry forward to `9972d843` or identify rows requiring reassessment. T168 remains Pending and open. This focused addendum does not provide overall security approval.
