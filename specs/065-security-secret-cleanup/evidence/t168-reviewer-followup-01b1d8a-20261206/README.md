# T168 candidate 01b1d8a — Local Profile lifecycle follow-up

This folder contains supplemental device-test evidence for the independent reassessment of candidate `01b1d8a`. It is separate from the sealed candidate packet and the reviewer-owned response. No reviewer disposition has been changed.

## Candidate binding

- Candidate commit/tree: `01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca` / `5e9342d1a4030efc643a985853cf1d85e5bce902`.
- The tests ran from checkout `dd9a798ab2dcfc8d6335939b3a96c357acec55c4`. Comparing it with the candidate shows `7,099` changed paths, all under `specs/`, and zero changed non-spec paths. Product, test, and build source files therefore match the candidate commit.
- Test source and principal production source hashes from the candidate commit are in `supplement-manifest.json`.
- These are focused `connectedAndroidDeviceTest` results, not a new canonical coverage capture and not a replacement for capture `ed64c21a` or the accepted target comparison.

## Results

`LocalProfileLifecycleTest` passed all seven cases with zero failures, errors, or skips on both:

- Xiaomi Mi A2, Android 10 / API 29 (`2ac6876`), report `api29-LocalProfileLifecycleTest.xml`.
- AOSP Android Test Device emulator, Android 15 / API 35 (`emulator-5554`), report `api35-LocalProfileLifecycleTest.xml`.

The cases cover encrypted recovery-store initialization and reconstruction, owner lifetimes and generation fencing, memory trim, Android credential-signature providers, and encrypted projection rollback. The tests use per-test synthetic inputs and clean their temporary database, recovery file and test-owned keystore aliases. No `com.chimali.fido2` package remained installed on either device after the runs.

Run command on each device:

```powershell
$env:ANDROID_SERIAL='<device serial>'
.\gradlew.bat :feature:fido2:connectedAndroidDeviceTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.crypto.LocalProfileLifecycleTest' --no-configuration-cache --console=plain
```

## Limits

These reports can support reassessment of `U-FIDO-LOCAL-PROFILE-DB-TEST-001` and, if the reviewer finds the API contract applicable, `U-SEC-MASTER-SEED-PROVIDER-API-001`. The reviewer owns those dispositions. The reports do not establish production signing/R8, broad OEM behavior, native/provider erasure, byte-level zeroization, database page/WAL erasure, or physical-media erasure. All other rows and T168's Pending status remain unchanged until the reviewer issues an addendum.

`supplement-manifest.json` binds device, report, APK and source identities. Run `python verify-supplement.py` from this folder to recheck the XML results, checksums, and candidate source bindings. `SHA256SUMS.txt` hashes the supplement files except itself.
