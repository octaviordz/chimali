# Reassessment 4 source recovery

All 56 original manifest digests matched the retained files. Recover each source snapshot with `git cat-file blob <object>` and compare its SHA-256 with [the original manifest](reassessment4-SHA256SUMS.txt).

| Original snapshot | Git blob |
| --- | --- |
| `host-runs/CredentialIdRepresentationPrivacyTest.kt` | `45eef58300cfbdb6e3d080514582eec1b07a3e77` |
| `device-runs/LookupTraceSinkPrivacyDeviceTest.kt` | `7b721bfa9d8e8256f075190857680c179b9e8522` |
| `device-runs/paired-event-3devices/BluetoothHidTransportPairedEventDeviceTest.kt` | `5bbcd17c2b93a5e1f16029562184f4a9261d2ae1` |
| `host-runs/PairedDeviceSchemaCleanupTest.kt` | `08c46dfd7f749c8b8758dd61c1b59ceca095ac29` |

The original `vault-render/entry-save-error-render.png` is byte-identical to the retained [API 35 screenshot](vault-render/entry-save-error-render-api35.png).
