# Perfetto frame-timeline analysis for the API 35 macrobenchmark runs

Question: why did the API 35 ATD `FrameTimingMetric` fail with “Observed no expect/actual slices in trace,” and does a standard API 35 emulator behave differently?

Analyzed traces:

- `evidence/t168-macrobenchmark-api35-atd-b8859f87-20261202/api35-atd-trace-iter000.perfetto-trace` — SHA-256 `bc1c67ba845d24438d9d6f57b688443f96d29171f10b1fce54d0ec2e5f85d66f`.
- `evidence/t168-macrobenchmark-api35-googleapis-b8859f87-20261202/CredentialListScrollBenchmark_scrollCredentialList_iter000_2026-12-02-10-54-11.perfetto-trace` — SHA-256 `2e604d2d70d686d882301e2a0fb44cb272133d2ae0f9faafa18ec8b8e4c03e41`.

## Queries and findings

Schema was checked with `SELECT * FROM actual_frame_timeline_slice LIMIT 0;` and `SELECT * FROM expected_frame_timeline_slice LIMIT 0;`. The used fields are `id`, `upid`, `layer_name`; `process` fields are `upid` and `name`.

```sql
SELECT p.name, COUNT(a.id) AS target_actual_frames
FROM process p
LEFT JOIN actual_frame_timeline_slice a ON a.upid = p.upid
WHERE p.name = 'com.chimali.benchmark'
GROUP BY p.name;
```

```sql
SELECT p.name, COUNT(e.id) AS target_expected_frames
FROM process p
LEFT JOIN expected_frame_timeline_slice e ON e.upid = p.upid
WHERE p.name = 'com.chimali.benchmark'
GROUP BY p.name;
```

```sql
SELECT COUNT(*) FROM actual_frame_timeline_slice;
SELECT COUNT(*) FROM expected_frame_timeline_slice;
```

Results:

| Trace | Target actual | Target expected | Total actual | Total expected |
|---|---:|---:|---:|---:|
| API 35 AOSP ATD | 0 | 0 | 215 | 140 |
| API 35 Google APIs emulator, emulator guard suppressed | 157 | 154 | — | — |

- [SQL] The ATD trace is parseable and contains system frame data, but no actual or expected frame-timeline rows associated with `com.chimali.benchmark`. The process itself appears in the trace.
- [SQL] The standard API 35 Google APIs emulator trace contains target-associated expected and actual rows. Its test passed only after `androidx.benchmark.suppressErrors=EMULATOR` was supplied.
- [INFERRED] The ATD error is consistent with the ATD trace lacking target-app frame-timeline rows, rather than the local trace query failing or the trace file being unavailable.
- [GAP] These observations do not establish why the ATD lacks target rows. They also do not make emulator timing valid: AndroidX's emulator warning states that emulator results are not representative and suppression compromises accuracy.

The standard-emulator values are diagnostic only and are not performance acceptance results. This investigation does not establish production signing, live HID, storage/Keystore/provider erasure, or cross-device performance.
