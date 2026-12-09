# Independent reviewer instructions

1. Run `python -B verify.py`; stop if any hash or identity check fails.
2. Review the prior `9972d843` row as historical context only; do not transfer that disposition.
3. Inspect the exact candidate source copies and both JUnit reports named in `candidate-binding.json`. Verify the required cases in each suite.
4. Assess assertion adequacy and runtime/heap applicability separately. These are host/JVM tests over the Vault and Passkey implementations through the shared interface; they do not establish Android device or heap erasure.
5. Record a candidate-specific disposition and rationale in the one-row `review-response-template.csv`. State whether the evidence supports the contract for the two current implementations, and list limits for future implementations, cancellation, native/provider/WAL/media, production R8/signing, hosted integration and release acceptance.
