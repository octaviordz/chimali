# Independent review instructions — T176 c90 clipboard interruption

Review only the two fresh Mi A2/API 29 process-interruption runs in this supplement. First verify `SHA256SUMS.txt`, then run `verify.py --repository <candidate-checkout>`.

Confirm that the build receipt binds both installed APK digests to candidate `c90dcff66996510ae0f74a2b2fbf94654fe0fc55` / tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`, and that the raw receipts show separate ordinary `am kill` and `am force-stop` cases after the 30-second deadline. Review the empty-clipboard preflight and ownership-checked test-marker teardown for each run.

Record whether the evidence supports the narrow post-deadline clipboard observation. Keep the observed marker state distinct from automatic app cleanup: the terminated app has no terminal cleanup receipt. Preserve API/OEM, clipboard history, production signing/R8, and release limits. Do not alter candidate source, earlier sealed T170/T172 review artifacts, or owner-level dispositions.
