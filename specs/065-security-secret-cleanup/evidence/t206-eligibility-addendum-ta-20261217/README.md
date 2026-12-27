# T206 eligibility addendum intake

`TA-eligibility-20261217.zip`, `addendum.md`, `eligibility.csv`, and `SHA256SUMS.txt` are preserved reviewer inputs. Do not edit those inputs. `verify_addendum.py` verifies archive bytes/CRC, manifests, the original combined response, all 18 candidate/tree bindings, and the addendum's owner-independence statement.

`reconcile_eligibility.py` creates `candidate-specific-eligibility-overlay.csv`, `t188-candidate-aware-effective-r12.csv`, `t181-candidate-specific-overlay-ta-20261217.csv`, and this folder's `T206-VERIFICATION-AND-RECONCILIATION.md`. T188 R12 applies only dispositions whose reviewed commit exactly equals the R11 candidate head; the prior T188 R11, T181 R10, and historical f5 ledgers are preserved. The eligibility overlay records 17 formal-eligible accepted-with-limitations decisions (16 T188, one T181) and one supplemental A5/T242 decision.

T242's separate eligible-review transfer is under `../t206-t242-independent-review-transfer-20261217/`. The reviewer must satisfy its non-authorship condition. T181/T188/T207/T189 task status and release or publication gates remain separate.


Follow-up after the addendum: R.B. formally reviewed T242 at its exact `a1e48ff3` candidate; see `../t242-independent-review-response-rb-20261217/`. `reconcile_task_status.py` maps the eligible T.A. rows to T238–T240 and T243–T247, verifies their completed checkboxes and preserves T241 as open. The `candidate-specific-eligibility-overlay.csv` is an intake snapshot; T242 is separately resolved by R.B., not by changing that historic snapshot.
