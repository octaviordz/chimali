# T188 BLE discovery transfer recovery

The local original ZIP `t188-ble-discovery-peer-897239a-20261218.zip`
passed CRC verification and all 29 enclosed manifest checks. Its SHA-256
is `1a5acc27eb4b3f1052dc6276e4a94c1fe4e7e8ede8da9bd2dc03593dd625618f`.

Of the 30 archive members, 28 match Git blobs already reachable from the
evidence branch. The other two have redacted copies in Git. Comparison
against the verified archive showed that the copies preserve the line
count and redact only device identifiers and installed APK paths.

| Original | Original SHA-256 | Git copy |
| --- | --- | --- |
| `device-preflight.txt` | `268925f47d2f5d453d008d9a445b78eb187a03ed768f59114a2222b3f5671d3e` | [Preflight](device-preflight.redacted.txt) |
| `device-postflight.txt` | `39558ac924dc9ac7a733d893a47511d79cdec54c7c5a980ee91ea972aaae3a77` | [Postflight](device-postflight.redacted.txt) |

Use the original ZIP for exact transfer verification. These checks concern
artifact integrity and do not extend the historical run's disposition.
