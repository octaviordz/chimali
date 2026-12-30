# Earlier paired-event instrumentation receipts

A separate local transcript reports `OK (1 test)` for
`BluetoothHidTransportPairedEventDeviceTest#successfulAssertionPublishesInteractionSuccessfulForConnectedHost`.
Its accompanying receipt identifies the same production commit and tree
as the [later packet](README.md), but records APK SHA-256
`ed79817d9bd504850eaf15ce3d40677aff3b764a0e69fcc63b667c49e6375146`.
The receipt records that digest for the local APK and both installed
readbacks. The later packet records a different APK digest.

| Earlier local receipt | SHA-256 |
| --- | --- |
| `capture-provenance.txt` | `edd11a58105c1a100946fc51860e0d8fe1f37e5fc0b18bdaa0d3bd445a5aa7af` |
| `instrumentation-run.txt` | `5c59971250697deb7a19ee8bb9ac171be52c499904976f19783282bc45222208` |

The earlier receipt records a test-source hash, but this pass did not
locate matching source bytes. Keep the earlier observation separate
from the later packet's cleanup assertions and provenance.

## Source recovery check

The earlier receipt records source SHA-256
`37a8e1b9604b03691cc969999570334ef2c81ca9a351a231d348dd789899f211`.
Three reachable Git blobs and nine archive members named
`BluetoothHidTransportPairedEventDeviceTest.kt` were checked using original
bytes and LF/CRLF variants. None matched. The earlier source binding
remains unverified.
