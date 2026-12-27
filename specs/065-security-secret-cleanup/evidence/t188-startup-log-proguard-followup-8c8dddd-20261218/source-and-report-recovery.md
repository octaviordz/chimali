# T188 startup-warning evidence recovery

All five entries in [source-bindings.csv](source-bindings.csv) match raw Git blobs at candidate `8c8dddd564f032ef61031989234a6e0c58d6c09c`, tree `391f12006850df34403c5d6e980af4f2251a96dc`. Recover a source by running `git show <candidate>:<path>` and comparing its SHA-256 with the table.

The original JUnit XML matched its packet manifest. The retained redacted JUnit report is structurally identical except for the device serial value. It preserves the one passing test and its recorded metadata. The original report is omitted from Git. This check verifies historical evidence only. It does not rerun instrumentation or establish production R8 behavior.
