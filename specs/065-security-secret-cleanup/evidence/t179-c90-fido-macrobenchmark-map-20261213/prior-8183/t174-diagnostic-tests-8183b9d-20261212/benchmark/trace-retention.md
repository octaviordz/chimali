# T174 benchmark trace verification

The local T174 evidence directory still contains all five original API 29
Perfetto traces. All 28 entries in the [original manifest](../SHA256SUMS.txt)
matched the local packet, including the traces and both original JUnit XML
reports. The historical `verify-benchmark.py` exited successfully using
that complete local packet.

The verifier checks JUnit counts, summary and JSON metrics, the presence
of five API 29 traces, and the preserved API 35 failure. The separate
manifest check verifies the trace bytes. This pass did not parse the
traces to derive frame metrics or rerun the benchmark.

Keep the original local T174 packet available for exact verification.
The tracked redacted JUnit copies and metric summaries preserve review
context. The original traces remain in the local packet.
