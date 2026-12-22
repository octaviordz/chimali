# T188 additive current-source reconciliation R14

This additive view carries forward only independently reviewed T188 decisions whose reviewed source file has the exact same Git blob at both the reviewed candidate and current HEAD `8c8dddd564f032ef61031989234a6e0c58d6c09c` / tree `391f12006850df34403c5d6e980af4f2251a96dc`, or whose reviewed removal remains absent in both trees. Historical R13 remains byte-preserved as `r13-source.csv` and is not edited.

Thirteen newly reconciled unresolved rows are T238–T240, T242, T244–T245, six T247 inventory removals, and T250. Each decision is `Accepted with limitations` at its own candidate; all six reviewed removed paths remain absent at the current tree. T246 is also an eligible Accepted-with-limitations decision, but its `Fido2HomeScreen.kt` source differs at current HEAD and it is deliberately not carried forward. The source-equivalence overlay records the reviewed commit/tree, exact source path/blob or retained removal state, eligibility and review reference. The T243 row was also checked but was already `Accepted with limitations` in R13, so it produces no count change.

R13 baseline: 96 rows; 71 Accepted with limitations / 25 Unresolved. R14 current-source view: 96 rows; 84 Accepted with limitations / 12 Unresolved. No rejected rows. This is a candidate-aware source overlay, not a new independent review of the entire current commit, a new device run, or evidence that test binaries/build environments are equivalent.

The following remain explicitly outside the carry-forward: the T252 successor review; T248's rejected predecessor and pending remediation review; T249 and T253; T254; all source paths changed since their accepted candidates; device/platform, heap, provider/native/OS, optimized production signing, release, hosted integration and overall T181/T188 closure.

`input-verification.txt` records re-run T206 checks. `reconcile_r14.py` rebuilds this output only if the current candidate, source equivalence, reviewer dispositions, eligibility and tally match the recorded prerequisites. Run it from the repository root with `python <this-folder>/reconcile_r14.py`.
