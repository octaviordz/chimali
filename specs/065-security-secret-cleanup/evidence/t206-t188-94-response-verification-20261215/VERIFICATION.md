# T188 response intake — 2026-12-15

Response ZIP SHA-256 658fa87b4cdec655739e19f61f94a35fd96134492bf470a86ea4d64e31143907. Four-file response manifest and ZIP bytes verified. Request ZIP SHA-256 adf825b207218172522fd9da2cec2e3140543d773305c6b54f7fb9f6bfdf09ef. Exact header, ordered 94 unique IDs, 22 immutable fields and six populated reviewer fields verified. Git candidate f5c86b1db57df8926b6a335992ea84c9892f01bf tree 303f346161f123c3e049d6f963188371db17a76b: 88 source hashes matched and six removed paths absent. Reviewer states independence with owner confirmation. Reviewer did not rerun workloads.

Additive 96-row tracking revision combines the 94 returned decisions with the two previously verified decisions: 38 accepted with limitations, 58 unresolved. Historical fields and earlier tracking preserved. T188 remains open.

## Evidence reference verification

Verified the published SHA-256 values of all three input ZIPs and every entry in their embedded SHA-256 manifests. The request packet had 44 entries, the R5 candidate packet had 7,444, and the T180 predecessor packet had 1,193. All 397 evidence citations matched the named archive members and their hashes. The citations point to 80 distinct archive members and cover 92 review IDs. Recomputed the cited JUnit outcome counts from test cases and checked each named test case and its outcome. Context citations were verified by path and hash. The two iOS rows without artifact citations are unresolved: `USAGE-U-CORE-BUILDVARIANT-IOS-001` and `USAGE-U-PREF-DI-IOS-001`. These checks used retained artifacts. No workloads were rerun.

## Register reconciliation

Applied the review against `f5c86b1d` by exact review ID. Revision 3 preserves every revision 2 field and records the new candidate dispositions and reviewer rationale in added columns. The two previously reviewed T188 decisions retain their existing candidate overlays. The delta lists only rows whose effective disposition changed.

| Register | Unique IDs | New decisions applied | Dispositions changed | Accepted with limitations | Unresolved |
| --- | ---: | ---: | ---: | ---: | ---: |
| T188 tracking | 96 | 94 | — | 38 | 58 |
| T207 | 136 | 94 | 32 | 74 (was 82) | 62 (was 54) |
| T181 | 83 | 41 | 12 | 45 (was 47) | 38 (was 36) |

Both revised registers have zero rejected rows. Verified exact ID order and membership, preservation of all prior register fields, and the 83-row view's membership in the 136-ID register. T207 reconciliation is complete with limitations. T168, T181, T188 and T189 remain open.
