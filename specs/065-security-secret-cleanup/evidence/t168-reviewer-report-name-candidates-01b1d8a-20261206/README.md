# T168 candidate report-name candidates — `01b1d8a`

This supplemental crosswalk identifies unresolved review rows whose candidate source filename has a matching JUnit suite class name in the exact `01b1d8a` capture. It is report-attribution evidence only. The basename match does **not** establish that the test asserts the row's security claim, nor does it establish runtime, heap, provider, or erasure behavior. The independent reviewer must assess relevance and may keep any row Unresolved with an accurate rationale.

The crosswalk includes only rows where the report XML is present in the sealed capture, its SHA-256 matches the capture manifest, and its XML counters match the run manifest. It omits three rows already listed in the report-attribution follow-up crosswalk and `U-CLIP-ERROR-001`, which has its own factual-correction request. The source/test response CSV and the original reviewer disposition are unchanged.

The requested reviewer action is in `reviewer-reassessment-request.md`. Run `python verify-report-name-candidates.py` from this directory to regenerate and validate the CSV, evidence manifest, and checksum file. The verifier is bound to candidate commit `01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca`, tree `5e9342d1a4030efc643a985853cf1d85e5bce902`, and run `ed64c21a-7130-4c12-af91-1b949e1b8076`.
