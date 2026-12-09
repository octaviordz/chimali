# Independent reviewer instructions

1. Run `python -B verify.py`; stop if any hash or identity check fails.
2. Review `prior-review-row.json` as prior-candidate context only. It is not a disposition for this candidate.
3. Inspect the exact source copies and `reports/SnapshotRepositoryImplTest.xml`, especially the two required test cases named in `candidate-binding.json`.
4. Assess assertion adequacy and runtime/heap applicability separately. These are JVM host tests through the public interface type and a concrete implementation, not Android device or heap evidence.
5. Record a candidate-specific disposition and rationale in the single blank row in `review-response-template.csv`. State any unresolved boundaries explicitly. Do not infer integration, production R8/signing, native/provider/WAL/media erasure, cancellation coverage or release acceptance.
