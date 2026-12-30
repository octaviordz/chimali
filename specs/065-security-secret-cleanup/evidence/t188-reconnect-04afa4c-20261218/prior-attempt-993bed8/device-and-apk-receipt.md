# T188 predecessor device and APK receipt

Candidate `993bed845622831f87957235aec2cec60060f92e`, tree `b2461cc45a662ac767e3ea98d977095cbcab81fc`.

The captured preflight recorded a Motorola Moto G Stylus 5G (2022), API 33, with Bluetooth on and a Nokia 5.4, API 31, with Bluetooth off. These are preflight observations.

The predecessor instrumentation APK was 163,352,780 bytes. The recorded installed APK digest on each device matched the locally recorded SHA-256 `9763f49447dc4960093b8766147579e2fe0b8a63b90a8124f193410054d97387`. The receipt verifies the retained digest records against the original packet manifest. The APK bytes were not rehashed and the device run was not repeated.

Device serials and installation paths are omitted from this receipt. The original packet manifest identifies the two input transcripts. See [attempt history](../attempt-history.md) for the result and limitations.

## Recovery from the successor packet

The standalone predecessor receipts match the successor packet inputs byte-for-byte. The committed copies retain full bytes for the three test transcripts and redacted bytes for the two device receipts.

| Standalone file | Original SHA-256 | Retained copy |
| --- | --- | --- |
| `device-preflight.txt` | `b4a87ba6a6c73069ac65f86fa292d83b89ff01b2bcba17e212735ed15287e0d8` | [device-preflight.redacted.txt](device-preflight.redacted.txt) |
| `installed-apk-digests.txt` | `a4fb9ba57da093a9912de86ddd2d17e58aa03073b1858a776b689cc40aad2397` | [installed-apk-digests.redacted.txt](installed-apk-digests.redacted.txt) |
| `peer-motorola-api33.txt` | `1ed92b6e21b2e6353e7336ac864b2e018460bd5b264594a9f74de4738651861f` | [peer-motorola-api33.txt](peer-motorola-api33.txt) |
| `scanner-discovery-diagnostic-nokia-api31.txt` | `84646777712a0415d7d5bd645fc2c53566752aa7212549754198146bc2a740ee` | [scanner-discovery-diagnostic-nokia-api31.txt](scanner-discovery-diagnostic-nokia-api31.txt) |
| `scanner-nokia-api31.txt` | `4a522798c99127514a414d1094d57c8f0313248c56f29776df339054e30fd480` | [scanner-nokia-api31.txt](scanner-nokia-api31.txt) |

## Local toolchain and successor receipt

The predecessor directory retains a Gradle 9.6.0 version report on Windows
11 amd64 and a Microsoft OpenJDK 25.0.5.1 version report. These identify
the tools reported in the local files. The same directory also holds an
APK provenance receipt whose embedded candidate and parent identify it
as a successor `04afa4c` record.

| Local receipt | SHA-256 |
| --- | --- |
| `gradle-version.txt` | `8676b7544de6f67afa28a95e9c147b0eee863e609eee95e56d0532526c4bb25f` |
| `java-version.txt` | `1ea7f21be2bf1ff84c70bb975ba5176a87afd931263effd2dd37620c0dec8d45` |
| `apk-provenance-04afa4c.txt` | `c053c0886dfe1808a0d02b8d22dec3a8ee7235a3fd889f6ad3b0ded2d1ac830b` |

The successor receipt records APK SHA-256
`bc895b6997c82cafa656dd7ccebeb6ddda310353c5ecb04dda934e9ff04f7549`.
The predecessor APK digest remains the one recorded above.
