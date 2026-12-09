# Exact-candidate vault detail UI supplement — API 29 and API 35

Candidate: `43aa3a965b52057f4b89d10d092785c314a3c180` / tree `285b69ea6f8b88d1d412057e5ca4cb12207ce085`.

The focused `SensitiveDetailScreenDisposalTest` ran from the exact candidate checkout. Six synthetic disposal/replacement cases passed on the physical Xiaomi Mi A2/API 29 and six passed on the API 35 AOSP ATD emulator. Gradle selected both attached devices even though the Mi A2 serial was specified; the invocation and both per-device reports preserve that fact.

This supports only the tested Compose disposal and replacement of synthetic mutable payload buffers on these two configurations. It does not establish heap absence, native/provider copies, process-death behavior, persistent storage erasure, production signing/R8, OEM-wide behavior, or inclusion in the canonical coverage run. The earlier API 35-only supplement remains intact.

Run `python -B verify.py` in this directory to verify exact candidate/source bindings, both reports, invocation transcript, counts, and checksums.
