# Independent reviewer instructions — six removed Passkey rows

Please review `README.md` and `successor-crosswalk.csv` first. The requested current candidate is `5e1a51dcc3f596cfb893f6177d5b914079ed129f` / tree `74bd66f8195204095968b0484127be29b6643e24`. The original T188 assessment was for `f5c86b1db57df8926b6a335992ea84c9892f01bf`; do not overwrite or reinterpret that sealed response.

Verify this packet's manifest, then verify each current source/test Git blob against the stated candidate. Inspect the cited retained reports and their own run provenance; reports from c90dcff6, 5e507937, 440009e7, a39d8801 and 47f91ecc are not one combined run and must not be described as a fresh 5e1a51dc test execution.

Return a separate decision for each of the six `review_item_id` values in `review-response-template.csv`. For each, state whether the successor crosswalk and evidence are adequate, what remains unverified, and whether a new exact-candidate test is needed. Preserve every packet-owned column and the original row IDs. Include reviewer name, role, date, rationale, candidate binding and a SHA-256 manifest for the completed response. Do not infer release, production, integration, T181/T207, or overall T188 closure.

