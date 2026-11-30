# T166 T162 review index reconciliation

**Date:** 2026-11-30. **Disposition:** Historical scope and original digests are preserved. No target publication, integration result, or release status is upgraded by this document.

## Run `cd35cf15` / review packet `20df2909`

- Original index pin: SHA-256 `8AF66148C8DB237C031055850E8883603389FF73888FF83ED8CA4BAAA117B651`.
- Current packet SHA-256: `126c00df2b7607bda81fcfe75d7a0aee190d1b371716869a237c1552057e7160`. The original bytes were not found in the associated retained review-delivery, assessment, run, and independent-review folders examined. The current packet is not represented as the old pinned artifact.
- The current packet's Reviewer record says “Approved with limitations,” while its Publication record still lists the independent reviewer disposition, owner/admin acceptance, publication receipt and read-back as Pending. This conflict leaves the original row **Unverified**; owner acceptance/publication remain pending. The prior published baseline and later exact-run target refresh are distinct records.
- The original digest remains recorded here as the historical expected pin; the index now identifies the available packet by its current digest. The missing original bytes are explicitly Unverified.

## Run `f3bdf59b`

- The existing row’s non-taxonomy `Eligible; reviewer-approved, owner-accepted; publication blocked` status is normalized to **Unverified**. The packet SHA-256 `a467528ba58d6a85413d7883181ba2f64a06c8a4781362f7392d310fe454fc75` is unchanged. Its reviewer approval and authenticated owner/admin acceptance remain recorded, while the transformed-predecessor publisher block, lack of archive update, and absent candidate comparison remain unchanged.

## Run `332f0f71`

- Original index pin: SHA-256 `1ad18ad6c010aba93dfd1aa83c4a3327a58d8e0c55cc04450a5ae2928e94eff9`.
- A byte-identical copy was recovered from the retained `formal-review-packet.md` delivery package and is preserved at [`historical/t162-review-332f0f71-pre-review-20261130.md`](historical/t162-review-332f0f71-pre-review-20261130.md), with the original digest intact.
- The original row’s `Eligible; independent review pending` status is normalized to **Pending approval**, preserving the pre-review packet’s historical scope. The current packet is SHA-256 `834b85ed75abb2b25262011bf4c23b1786b8a588cfd013bcd71458e44cb09d45` and contains later independent approval, owner acceptance and publication/read-back at archive commit `ddb8298264590e0cd16403e9303fa79dbd7a2e43`. That later disposition is documented as later evidence, not backdated into the original row; run `332f0f71` was subsequently superseded by the exact-run refresh recorded elsewhere.

## Validation and boundaries

After updating the index, `validate-feature-065-evidence.ps1` was rerun; its retained output is [`evidence-validation-t166-review-index-reconciliation-20261130.md`](evidence-validation-t166-review-index-reconciliation-20261130.md). Existing evidence-index findings remain diagnostic and do not change historical outcomes. The unresolved `cd35cf15` original packet remains **Unverified**. This is not a T037 pass, target acceptance, integration result or release approval.