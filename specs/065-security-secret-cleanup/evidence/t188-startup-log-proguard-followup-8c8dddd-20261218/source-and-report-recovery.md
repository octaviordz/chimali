# T188 startup-warning evidence recovery

All five entries in [source-bindings.csv](source-bindings.csv) match raw Git blobs at candidate `8c8dddd564f032ef61031989234a6e0c58d6c09c`, tree `391f12006850df34403c5d6e980af4f2251a96dc`. Recover a source by running `git show <candidate>:<path>` and comparing its SHA-256 with the table.

The original JUnit XML matched its packet manifest. The retained redacted JUnit report is structurally identical except for the device serial value. It preserves the one passing test and its recorded metadata. The original report is omitted from Git. This check verifies historical evidence only. It does not rerun instrumentation or establish production R8 behavior.

## Archive revision verification

The original, R2 and R3 ZIPs passed CRC and every internal manifest check. R2 adds the diagnostic R8 rebuild transcript and updates the run evidence. R3 changes only the README and verifier among the manifest payloads. The committed R8 build transcript, APK provenance, focused Logcat and mapping excerpt are byte-identical to the R3 entries. The transcript reports successful minification for the diagnostic variant. This check does not repeat the build or independently inspect the APK.

The [candidate identity receipt](candidate.txt) records the diagnosticRelease variant and the worktree state. Its commit, tree and parent were verified against Git.

The [device identity receipt](device-identity.redacted.txt) retains the recorded device and platform metadata with the serial redacted. Its original SHA-256 matches the packet manifest at `da11c80aae25f9135f81f25e6365dbe256549f87a4d583ce59c42744c30bbeb7`.
