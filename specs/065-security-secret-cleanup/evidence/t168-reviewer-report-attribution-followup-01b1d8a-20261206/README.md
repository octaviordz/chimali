# T168 candidate 01b1d8a — unmapped JUnit report crosswalk

The completed reviewer CSV has ten Unresolved rows whose inventory status names a passing test and whose candidate packet contains the exact-candidate JUnit XML for that named suite. For all ten, the reviewer response reports `matching_suite_count=0`, leaves the mapped report path empty, and says no candidate-bound JUnit report exists.

`unmapped-report-crosswalk.csv` binds each row to the report inside the sealed `ed64c21a` candidate capture, including source hash, report digest, test count, outcome, and case names. It does **not** claim that the test is sufficient for accepting the row: these host unit tests do not prove Android runtime, Compose/IME ownership, heap lifetime, or zeroization where those limits apply. The reviewer may retain each row as Unresolved, but should correct report-attribution rationale to acknowledge the exact report and identify the remaining gap.

Run `python verify-crosswalk.py` from this folder to validate the response rows, candidate source hashes, packet report digests, XML totals, and checksum index. This supplement leaves the reviewer response and sealed packet unchanged.
