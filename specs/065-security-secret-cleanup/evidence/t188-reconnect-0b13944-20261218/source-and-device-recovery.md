# Reconnect packet source and device evidence

All six entries in [source-bindings.csv](source-bindings.csv) matched the raw source Git blob IDs and SHA-256 values at candidate `0b139441ec979d312f070d50bc5c48bc1b2038aa`. Recover the original source snapshots with `git show <candidate>:<path>` using the recorded paths.

The [preflight](device-preflight.redacted.txt) and [postflight](device-postflight.redacted.txt) receipts were verified against [the packet manifest](SHA256SUMS.txt) before device serial and installed APK path redaction.

The post-test Bluetooth state receipt is byte-identical to the retained [pretest state receipt](nokia-bluetooth-enabled.txt). Both original digests match the manifest.
