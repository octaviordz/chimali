# T260 provider-state review intake — candidate db78f38c

## Reviewer response integrity

Preserved T. A.'s response at `provider-state-review-response-ta-db78-20261219.zip` without editing it.

- ZIP SHA-256: `7903492dc376691cc64b9d157411ee988fe4a4ed74ca071747ebcdd16836212d`
- ZIP CRC: passed
- Embedded manifest SHA-256: `be22f4bce3f1f821492b1164c264003bb3fa1825b96799062e2aae70a0617c3d`
- Both files listed in the response archive manifest (`review-note.md`, `review-response.csv`) match their recorded SHA-256 values.
- The single CSV decision is bound to commit `db78f38c470f980d2fb9a05aa513238a7538cb5b` / tree `bd5166120126d499e3c49804c1fd8e4f0a5654dd`, scope `T260 provider-state test`, with disposition `Unresolved`.
- Reviewer states non-authorship of the candidate and tests, prior review of the `ec998e69` predecessor, owner confirmation of cross-session independence and no other known conflict. This intake preserves that eligibility attestation; it does not independently authenticate the reviewer.

## Technical result

The reviewer accepts the revision-2 source and fault-injection design by inspection. The four instrumentation tests have not been executed. Disposition remains **Unresolved pending instrumentation execution**.

The requested run must execute all four focused cases in an isolated test process on an authorized production-equivalent release target. The runtime record must bind the exact candidate, test-source hash, installed artifact hashes, device identity, execution command, individual JUnit results and logs. It must identify whether the preexisting provider was the Android platform BC or the synthetic sentinel.

## Environment check and blocker

- `app/build.gradle.kts` configures production signing only when all four environment variables are present: `CHIMALI_RELEASE_STORE_FILE`, `CHIMALI_RELEASE_STORE_PASSWORD`, `CHIMALI_RELEASE_KEY_ALIAS` and `CHIMALI_RELEASE_KEY_PASSWORD`. The build deliberately has no debug-signing fallback for `release`.
- None of the four variables was present in the session environment. The local `.android/debug.keystore` is a debug key and cannot satisfy the requested production-equivalent target.
- Default-port and port-5038 ADB enumeration did not return during this check. Port 5039 responded after starting its ADB server and reported no attached devices. No authorized Android target was identified.
- The available/default `shrunkDebug` instrumentation target is debug-signed and disables R8 optimization because it is debuggable. It cannot satisfy the review's production-equivalent runtime condition.

No device test was attempted, no production signing secret was read or changed, and no DEX tool was run. Runtime execution is blocked until an authorized production-equivalent signed build and reachable, authorized Android target are available. T181/T207, DEX reconciliation, telemetry attribution and overall T260 remain separate and unresolved.
