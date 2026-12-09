# T168 exact-candidate clipboard process-termination observation

These supplemental runs are bound to candidate `43aa3a965b52057f4b89d10d092785c314a3c180` / tree `285b69ea6f8b88d1d412057e5ca4cb12207ce085`. They used the synthetic clipboard-audit target built from that exact candidate on a physical Xiaomi Mi A2 running Android 10 / API 29 and an Android Test ATD emulator running API 35.

On both cohorts, the target published a synthetic sensitive marker. After ordinary background process termination (`am kill`) and beyond the scheduled 30-second deadline, the independent observer still read the marker (`marker-match`, `sensitiveFlag=true`). The target had no terminal cleanup outcome because its process was gone. On each device, the observer then submitted an ownership-checked clear request and observed the entry absent. This does **not** show automatic clipboard cleanup after process death.

The audit-only target and observer APKs were uninstalled from both cohorts after the observations. No real credential or clipboard text is included in these artifacts. The measured claim is limited to one API 29 Xiaomi device and one API 35 ATD emulator, this synthetic audit harness, and ordinary process termination. It does not establish force-stop behavior, app-level cleanup after process death, OEM-wide behavior, production signing/R8, heap erasure, or native/provider/storage erasure.

`evidence-manifest.json` binds the capture JSON, candidate source blobs, merged manifests, installed APK hashes, device identity, and outcome. `SHA256SUMS.txt` covers every file in this supplement except itself. Run `python -B verify-clipboard.py` here to validate the bindings and checksums.
