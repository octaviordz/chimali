# Navigation aid manifest correction — T168 candidate 237200aa

This separate author-generated correction rebuilds the report-name and source-reference navigation aids against the exact sealed candidate packet and blank 348-row template. Candidate identity remains `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`, capture `8910af3d-9b5a-425b-8361-8f276f6748b6`.

The archived aid manifests bound an earlier template digest (`528daa9452cceda1c257b8f689b239be6521e486d060b4b68bd8d69e78a23076`). The sealed packet currently binds template digest `ff3970453b2bb264a9d266d9ccad3b5cfc792887942e9efb15f7febbcb87f927`. This stale binding caused both original verifier errors. Rebuilding against the packet's current template regenerated the same 54 report-name CSV rows and 48 source-reference CSV rows byte-for-byte; only template-bound metadata/checksums needed refresh. The source-reference queue remains 165 rows.

Both rebuilt verifiers pass against candidate `237200aa` and capture `8910af3d`; all 54 report hashes match the sealed run manifest and zero reviewer-owned columns were changed. These aids are navigation only and make no security coverage or disposition claims. The original review packet, reviewer response, and disposition are unchanged. The independent disposition's assertion that the original checks exited 0 is still factually incorrect; please issue a reviewer-authored correction/addendum that acknowledges the failed old checks and reassesses the regenerated aids. The original 182 Accepted with limitations / 166 Unresolved tally remains unchanged pending that review.

## Verification

Run `python verify-evidence.py` from any working directory with the candidate repository checkout available. The verifier checks this bundle's hashes, the exact packet template binding, candidate/run identities, row counts, and both original candidate-bound report/source regeneration verifiers. The source-reference review queue remains fail-closed; no disposition is assigned by this correction.
