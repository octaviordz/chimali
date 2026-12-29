# Provider-state revision 3 verifier replay

Recover the verifier and its inputs from [the committed compile review intake](../t260-clean-compile-review-intake-20261219.zip), member `incoming-addendum/revision-3-review-packet.zip`.

The original verifier passed using a temporary Git worktree at `d882912a`. It checked the candidate identity and source delta, the retained offline compile log, the prior reviewer response and packet, and all eight revision 3 payload hashes. This replay verified the retained compile evidence. Android instrumentation did not run.
