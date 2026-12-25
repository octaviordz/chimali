# Reviewer instructions — T189 remediation patch (revision 3)

Please review the two remediation changes listed in `README.md` against the exact source snapshot and final FIDO2 host-suite reports in this folder. The baseline is commit `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`, tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`. The remediation patch is uncommitted and does not have a candidate tree identity yet.

For each affected `review_item_id`, return:

1. `reviewer_disposition` (`Accepted with limitations`, `Unresolved`, or `Rejected`)
2. `reviewer_assertion_adequacy`
3. `reviewer_runtime_applicability_and_evidence`
4. `reviewer_heap_applicability_and_evidence`
5. `reviewer_limitations`
6. `reviewer_rationale`

Affected IDs:
- `USAGE-U-FIDO-LEGACY-REPOSITORY-IMPL-OWNER-001`
- `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-IMPL-001`

Assess independently:
- Whether repository persistence/query/deletion now do what their contracts claim and whether service success follows durable persistence.
- Whether the DAO’s `rp_id` plaintext column and `rp_id_index` token are acceptable for this security scope.
- Whether owned text projections, malformed UTF-8 rejection, operation buffer erasure, cancellation propagation, flow limits, downstream failure cleanup, and deletion semantics are sound.
- Whether the legacy registration method should fail closed, be deprecated, or be removed, and whether this affects the real MakeCredential flow.
- Whether the tests provide sufficient focused evidence, including the full host test run (1,419 cases, zero failures/errors/skips).

The JUnit XML reports are in `validation/test-results/`; the current source files are in `source-snapshot/`. `t188-rejected-findings.csv` preserves the original row inputs and review rationale. The source patch is a provisional patch review only. Do not infer runtime/heap, physical-device, API 35, process-death, production signing/R8, hosted-integration, or release acceptance. The final six-field response should be recorded separately and its hash manifest returned. Do not edit or replace the sealed T188 response.

Once the implementation is committed and an exact refreshed candidate is captured, reassess both rows against that candidate and its build evidence. Keep the new candidate response separate from this source-patch assessment and from R4.
