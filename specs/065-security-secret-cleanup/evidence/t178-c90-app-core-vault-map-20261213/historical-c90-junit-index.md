# T178 historical c90 JUnit report index

The [index](historical-c90-junit-index.csv) records SHA-256 and reported
JUnit counters for the 32 local XML files under
`c90-packet/successful-run/`. They report 200 cases, with five skips and
zero failures or errors. The totals cover this curated evidence subset.
The local packet attributes the reports to `c90dcff6`. The XML does not
independently attest the executed candidate or binary.

The originals remain in the local packet. Git preserves the
[T178 generator](generate-row-map.py) and the
[46-row map](../t180-consolidated-review-c90dcff6-20261213/inputs/t178-c90-app-core-vault-row-map.csv).
The index does not include predecessor or supplemental XML, captured
console output, or device properties. No test workload was rerun.

## Reproduce the row map

From the T178 evidence directory, run `python generate-row-map.py`. The
generator uses the committed T169 worklist and reconciliation CSVs. It
writes `t178-c90-app-core-vault-row-map.csv` in the T178 directory.

I exported only those two inputs and the generator from Git into a
temporary directory. The generated 46-row CSV matched the consolidated
T180 input and its manifest SHA-256
`971a2354cbf4ef3f7f1a5faeef144847e1145c3ae9f9180933326f4a8fb87bca`.
This reproduces the historical map. Verification of the runtime reports
cited by that map still depends on their retained evidence.
