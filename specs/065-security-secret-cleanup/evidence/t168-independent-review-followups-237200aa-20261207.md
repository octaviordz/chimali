# T168 independent review follow-ups — candidate 237200aa

**Candidate:** `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`

**Canonical capture:** `8910af3d-9b5a-425b-8361-8f276f6748b6`

**Current independent disposition:** Pending; not approved for integration or release. The sealed 348-row reviewer return records 182 Accepted with limitations and 166 Unresolved. T168 remains open. This index and its supplemental evidence do not alter reviewer-owned cells or dispositions.

## Reviewer actions

1. **Correct the navigation verifier-status contradiction.** The reviewer summary reports failures from the report-name and source-reference navigation checks, while the disposition says all listed checks passed. The original manifests had a stale template digest (`528daa…`) while the sealed packet template is `ff3970…`. The separate author rebuild at `t168-candidate-237200a-20261207/navigation-regeneration-correction-20261207/` binds the sealed template and passes both regeneration verifiers. The 54 report-name and 48 source-reference CSV rows are byte-identical to the old outputs; 165 zero-suite usages remain in the manual queue. Please correct the original-check status and reassess affected lead rationale using the rebuilt manifests. The original packet and response stay unchanged.
2. **Reassess the typed vault draft and ownership host tests.** `t168-candidate-237200a-20261207/vault-draft-owner-followup-20261207/` binds exact 237200aa sources and three host reports (9/9 total) for `MutableDraftFieldTest`, `DraftOwnershipTest`, and `VaultEditingPayloadCleanupTest`. Review narrowly for `U-VAULT-PASSWORD-DRAFT-OWNER-001`, `U-VAULT-CARD-DRAFT-OWNER-001`, `U-VAULT-NOTE-DRAFT-OWNER-001`, `U-VAULT-DRAFT-TEXT-HELPERS-001`, `U-VAULT-SUBMISSION-HANDOFF-001`, and `U-VAULT-EDIT-SESSION-CLEANUP-001`. These reports were not part of canonical capture `8910af3d`.
3. Reassess `U-VAULT-CRYPTO-SERVICE-001`, `U-VAULT-LEGACY-PASSWORD-FIXTURE-001`, `U-VAULT-LEGACY-CARD-FIXTURE-001`, and `U-VAULT-LEGACY-NOTE-FIXTURE-001` using `t168-candidate-237200a-20261207/vault-crypto-ownership-followup-20261207/`. The three exact-candidate host suites pass 18/18 and bind the relevant crypto sources, tests, and synthetic legacy fixtures. Review only the directly demonstrated host-test behavior; this supplement was not part of the canonical capture.
4. Review the 37/37 host-test supplement at `t168-candidate-237200a-20261207/consent-ownership-host-followup-20261207/` for `U-CONSENT-DAO-001`, and only the directly exercised consent-flow/mapping operations of `U-FIDO-CREDENTIAL-REPOSITORY-OWNERS-001` and `U-FIDO-ENTITY-MAPPER-PARTIAL-OWNER-001`. Relevant sources match the candidate, but execution used a dirty worktree whose two product differences are retained. Preserve that execution limit and all device/heap/storage limits.
5. Inspect `t168-error-privacy-evidence-scope-237200aa-20261207.md` for three shared error rows. It binds the existing 4/4 host report and exact source hashes, and distinguishes the default helper assertions from unsanitized generic messages/causes.
6. Inspect the pre-candidate declaration check in `t168-pre-candidate-manifest-check-20261207/` for the debug-camera and backup-manifest rows. Gradle reused cached outputs; restrict reassessment to the parsed merged XML and candidate-identical source declarations. Runtime permissions, OEM transfer/backup enforcement and packaged resources are outside this evidence.
7. Keep all remaining open rows and limitations explicit. The supplements do not prove Compose framework retention, full route/lifecycle behavior, asynchronous ViewModel submission, device/heap outcomes, production R8/signing, hosted integration, storage/WAL, or platform/provider erasure.

## Evidence integrity

The sealed packet remains under `t168-candidate-237200a-20261207/review-packet/`; its verifier passes 3,876 files. The original reviewer return remains under `reviewer-response/`. The archive checksum index includes the navigation correction, both vault supplements, and the consent ownership supplement. No new candidate is implied by this follow-up index.
