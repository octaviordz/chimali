# Focused reviewer correction request — candidate 237200aa

Please issue a reviewer-authored correction or addendum for the verifier-status inconsistency in candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`, capture `8910af3d-9b5a-425b-8361-8f276f6748b6`.

The reviewer summary reported that the report-name and source-reference navigation checks exited `1`, and independent reruns confirmed errors because both old manifests referenced template SHA-256 `528daa9452cceda1c257b8f689b239be6521e486d060b4b68bd8d69e78a23076` while the sealed packet template is `ff3970453b2bb264a9d266d9ccad3b5cfc792887942e9efb15f7febbcb87f927`. The reviewer disposition incorrectly states those original checks exited `0`.

An author-generated, separate rebuild is now available at `navigation-regeneration-correction-20261207/`. Its verifier passes against the exact sealed packet and candidate: report-name CSV (54 rows), source-reference CSV (48 rows), and the 165-row manual queue. Regenerated CSVs are byte-identical to the archived CSVs; the corrected manifests bind the current template digest. The bundle does not assign coverage or dispositions and does not modify the original packet or reviewer response.

Please confirm whether the regenerated navigation aids are valid for reviewer use, correct the statement about the original checks, and reassess any row whose rationale relied on those aids. Keep the prior 182 Accepted with limitations / 166 Unresolved tally unless row-specific reassessment changes it. T168 remains open and Pending.
