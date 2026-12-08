# Independent security review instructions — T168 candidate 9972d843

Review candidate `9972d843a02d1f924519e8c8f5875feb67ea22d6` (tree `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b`) against its exact capture `e61b16ac-2fe0-45f9-8a40-47d6dd4c3166`. This is a security review of the candidate and its evidence, not publication, integration, or release approval.

## Before reviewing

1. Run `py verify-packet.py` in this directory.
2. Review the candidate capture, canonical comparison, and removal proof at `../t168-passkey-removal-review-candidate-9972d843-20261208/`.
3. Verify the eight candidate-bound supplement folders linked in `README.md`; read each supplement's stated scope and limitations.
4. Compare the prior d441834 review only as a baseline for reassessment. Candidate-specific evidence must support every disposition carried to 9972.

## Review the 348-row response

Complete all five `reviewer_*` fields for every row in `t168-independent-review-response-template.csv`. Evaluate assertion adequacy, runtime applicability/evidence, heap applicability/evidence, disposition, and rationale. Use `Accepted with limitations` only for the narrow claim directly supported. Keep unsupported or unobserved claims `Unresolved`; identify accepted limitations explicitly. The three existing rows whose source files were deleted are represented in the separate removal addendum; connect those row dispositions to the removal review rather than describing deleted paths as active code.

Reassess the specific 9972 evidence groups: heap read/list/delete, test/source/report attribution, API 29 vault UI lifecycle, process restart, typed entry draft ownership, additional source/report mappings, owner/repository report mappings, and performance metadata. Report attribution alone does not establish assertion adequacy. Preserve API/device/build variant/synthetic-data limits.

## Review removed legacy Passkey paths

Complete all six rows of `removed-passkey-usage-review-template.csv` in the focused sibling packet. Verify that each path is absent from the exact candidate and that production callers, implementations, generated DI bindings, or tests were not missed. State whether the removal resolves that mapped concern. For the three rows present in the 348-row response, align the row disposition with the removal finding. Keep the three removal-only usages separately dispositioned.

## Prior concern continuity

Explicitly disposition the earlier concerns recorded in the d441834 response and findings: clipboard lifecycle and termination, exceptional cleanup, Bluetooth handling and removed-module proof, test-report attribution, inventory accuracy, vault ownership/deletion, and all newly supplied candidate-bound supplements. State which prior d441834 dispositions carry forward, which are revised, and which are unsupported by 9972 evidence. Do not silently copy dispositions.

## Return format

Create a separate response directory. Return the completed 348-row CSV, completed six-row removal CSV, concise overall disposition, findings/accepted-limitations record, and SHA-256 manifest. Keep the sealed source templates unchanged. Overall status should remain Pending unless every applicable independent security and release gate is actually satisfied; transformed-target comparison alone is not integration acceptance.
