# Recovering the original clipboard review packet

Eight original manifest entries are byte-identical to members in the committed [revision 2 archive](../../t181-clipboard-minified-api35-review-packet-67d2e5a5-20261218-v2.zip). Recover those members using the paths below. The original instructions and manifest are retained here, together with the README with its device serial redacted.

| Original entry | Revision 2 member | SHA-256 |
| --- | --- | --- |
| `binary-artifact-note.md` | `binary-artifact-note.md` | `eea8e57e223cbf5fa51d163f6d3b3b67effadad66eec66b97cb6934a199caf67` |
| `capture-metadata.md` | `capture-metadata.md` | `c483b9c144fce82c0c2ded8e1a397f775fa6b605c700ee9f038a9c7da9321d78` |
| `device-logcat.txt` | `device-logcat.txt` | `16575fb4899ee940eb813bfa6b64b788a2993a0cfe85141345f056d99d1b6965` |
| `exit-code.txt` | `exit-code.txt` | `13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354` |
| `gradle-transcript.txt` | `gradle-transcript.txt` | `7c6128aac32bc03755465284ba7ce1a0c5941cb6ac9ef4702bd08cb9d0a8aeba` |
| `implementation-commit.patch` | `implementation-commit.patch` | `0f3924798c36aefe749dac1ed34cf9a3b85b7d1b08ddb789f2258a8a8101ce82` |
| `junit-result.xml` | `junit-result.xml` | `cf58f99ff9610284a76ac90bbada6fd986fef0631a48d66e8f346f26ef5dd566` |
| `workspace-source-delta.patch` | `workspace-source-delta.patch` | `dba552a3050704f20c7995a1bf877fb16df366dcb9fb18aa5a1b9c8b341f615d` |

## Transfer archive hashes

Both local containers passed ZIP CRC validation. The original ZIP
verified all ten manifest entries and has SHA-256
`dbc8cca1862ebfc8e2e8c5d012ab7f9372a73e00777633ec6ceae767f0efdd62`.
Revision 2 verified all eleven entries and has SHA-256
`8b3719727281e6ec69719cc3832ec0b7b87ec73962d8cbb98f4b6010bf210dde`.
The local revision 2 container also matches Git blob
`428bd58a5b0d60a7d4632f6540d8f59b440abb11` from commit `a86f91f4`.
Use the local original container when the exact first transfer is required.
