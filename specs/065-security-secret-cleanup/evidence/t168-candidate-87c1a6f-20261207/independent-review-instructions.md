# Independent review instructions — T168 candidate 87c1a6f

Review candidate `87c1a6ff05b2e36e96e9e25e8cda811dcb84f245` / tree `6cfb826e5141ea7ea48cbf1e1ea64240af5e1ff3` and capture `97621d98-3a6e-40e0-a628-02910f56f96a` only. Do not modify the sealed prior-review artifacts or this blank response template.

1. Run this packet verifier and confirm it passes before reviewing. Also inspect the sealed prior packet at `evidence/t168-candidate-237200a-20261207/review-packet/` and verify its manifest before carrying forward any earlier disposition.
2. Verify the two-file source delta against the exact candidate, then assess `U-PREF-PROTO-SEED-001` and `U-CONSENT-USECASE-001` against the changed source and current capture.
3. For each of the other 346 rows, explicitly state whether the latest `237200aa` disposition carries forward. Reassess any row whose applicability or evidence changed because of the source delta, new capture, or new candidate identity. Do not infer carry-forward from identical text alone.
4. Complete all five reviewer-owned columns for all 348 rows in a separate response artifact. Preserve every non-reviewer column exactly as supplied in `t168-independent-review-response-template.csv`.
5. Record an overall disposition and limitations. The transformed-target comparison passed, but publication is Pending, integration is Unverified, and promotion is ineligible. Do not represent this packet as integration or release approval.

Preserve the prior full review and focused addendum under `prior-review/`. Return the completed response, disposition, findings, and their SHA-256 manifest in a separate sibling folder named for candidate `87c1a6f`. Keep all “Unresolved” outcomes and unavailable gates explicit.
