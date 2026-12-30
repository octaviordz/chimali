# T179 historical FIDO2 host report index

The [report index](historical-fido2-host-report-index.csv) records the SHA-256
and JUnit totals of the 183 local XML files under `c90-packet/fido2-host/`.
They report 1,399 tests with zero failures, errors or skips. This index
preserves report identities and counters without copying captured output or
machine paths. The reports are attributed to the historical c90 packet by
its local directory and evidence map. The XML does not independently
establish the candidate or executed artifact.

The map generator can use the retained original XML or the committed
[report fields](historical-c90-junit-map-inputs.json), which include the
183 host reports and one connected report. The retained fields are suite
identity, JUnit counters and test names. The JSON also records the SHA-256
of each original XML file. The test names and counters are sufficient to
reproduce the map with the committed ownership partition and T169 inputs.
The
[consolidated review input](../t180-consolidated-review-c90dcff6-20261213/inputs/t179-c90-fido-macrobenchmark-row-map.csv)
retains the generated map. No workload was rerun for this inventory.
