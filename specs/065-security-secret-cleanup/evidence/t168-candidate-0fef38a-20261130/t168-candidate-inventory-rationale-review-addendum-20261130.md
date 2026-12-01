# T168 Candidate Inventory-Rationale Reconciliation — `0fef38a`

The independent review identified 22 non-initializer rows whose pinned `canonical_inventory_file_rationale` incorrectly describes Fido2Initializer. This addendum provides candidate-specific source hashes and implementation-author rationale proposals for those exact rows, derived from the previously prepared 38-file remediation register and rechecked against candidate `0fef38a219f01d17fe438899b45caf523c5b033f` / tree `eef13cad10e47524ed318f00be5c1036ead71a09`.

The 22-row CSV map records each usage ID, candidate source path, candidate content SHA-256, whether it matches the completed candidate review response, the incorrect historical rationale, and a source-specific rationale proposal. Verification found **22/22 candidate source hashes match**, all 22 paths have proposals, and all 22 paths are unique.

This is a correction proposal, not an amended canonical inventory or reviewer disposition. The historical T121 inventory and completed independent review response are preserved unchanged. The reviewer should accept or revise the proposed file rationales and record a supplemental disposition. Only after that review should a refreshed candidate-bound inventory digest be published. The separate removed benchmark source-path mapping also remains for reviewer reassessment; it is not one of these 22 rationale rows.

- Mapping: `t168-candidate-file-rationale-correction-map-20261130.csv`
- Mapping SHA-256: `684bb47ae3a8d8f1ea49768cc611213512bee63e8b1bc97def89abbda5ce8bcf`
- Verification performed from exact candidate Git blobs; no historical artifact or reviewer-owned response was modified.
