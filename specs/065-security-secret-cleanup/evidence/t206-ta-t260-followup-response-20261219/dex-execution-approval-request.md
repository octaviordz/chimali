# Approval request — bounded offline T260 DEX cross-check

## Decision requested

Approve or reject one bounded local analysis of already sealed DEX files using the installed Android SDK smali/baksmali 3.0.9 implementation. This request is not approval to run a production build, access the network, inspect unrelated files, or alter the original packet. No DEX tool has been launched for this follow-up.

## Why this approval is needed

The automatic approval review for the earlier DEX verification unexpectedly observed a connection to a Visual Studio telemetry endpoint with an unknown payload. The sender and payload remain Unverified because event-specific process/connection records were unavailable. The reviewer explicitly prohibited indirect execution to bypass that decision. Therefore, ordinary tool availability is not being treated as authorization.

## Proposed bounded method

1. Verify the sealed original packet digest `ba75ca7335c8c13ae4b338a38fdcdfc84a18c0566eb8b9938628f0a37aab4c7a`, ZIP CRC and embedded manifest; verify each of the three DEX member hashes recorded below before extraction.
2. Use Android SDK smali/baksmali 3.0.9 from `C:\Users\octav\AppData\Local\Android\Sdk\cmdline-tools\22.0\lib\external\com\android\tools\smali\` as the independent DEX implementation. The packaged entry class is `com.android.tools.smali.baksmali.Main`; Google Android source documents the `disassemble` command, `--code-offsets`, and output-directory option ([source](https://android.googlesource.com/platform/external/smali/%2B/9f794030da3ca3c18d7955a78edf0257c7c5dad9/baksmali/src/main/java/org/jf/baksmali/DisassembleCommand.java)). Recheck component hashes immediately before invocation. Recorded hashes:
   - `C:\Program Files\Microsoft\jdk-25.0.5.103-hotspot\bin\java.exe` SHA-256 `05401753383b91f21af9b766d894b245e28dde7211eee91ae570fbc5de26677a`.
   - `smali-baksmali-3.0.9.jar` SHA-256 `e7d0166945565a87f3997d1aea8779202dbb6cb0585a39ee20bab8a2f5ba87f6`.
   - `smali-dexlib2-3.0.9.jar` SHA-256 `8b547506f62f91d74b70f4beb4989b99e1ff61fc50b2525e9796ca35f0a351dc`.
   - `smali-util-3.0.9.jar` SHA-256 `4673762894ba4156081fc5c642f74d6e78aef8b1a9c7702d691e3171d8cc1153`.
   - Supporting classpath JAR hashes: `guava-33.4.0-jre.jar` `b918c98a7e44dbe94ebd9fe3e40cddaadb5a93e6a78eb6008b42df237241e538`; `failureaccess-1.0.2.jar` `8a8f81cf9b359e3f6dfa691a1e776985c061ef2f223c9b2c80753e1b458e8064`; `listenablefuture-9999.0-empty-to-avoid-conflict-with-guava.jar` `b372a037d4230aa57fbeffdef30fd6123f9c0c2db85d0aced00c91b974f33f99`; `jsr305-3.0.2.jar` `766ad2a0783f2687962c8ad74ceecc38a28b9f72a2d085ee438b7813e928d0c7`; `error_prone_annotations-2.36.0.jar` `77440e270b0bc9a249903c5a076c36a722c4886ca4f42675f2903a1c53ed61a5`; `jcommander-1.78.jar` `7891debb84b5f83e9bd57593ebece3399abbe0fd938cf306b3534c57913b9615`.
3. Invoke Java directly from the approved PowerShell session with the pinned classpath and arguments `com.android.tools.smali.baksmali.Main disassemble --code-offsets <dex-file> -o <new-output-directory>`. Execute once for each hash-verified DEX member. Capture stdout/stderr separately and `$LASTEXITCODE` immediately after each process; retain decoded call offsets, method descriptors, and a deterministic output manifest. Do not wrap the tool to evade review, inspect unrelated files, or transmit app/user runtime data.
4. Run using the applicable automatic approval mechanism. The method must be executed with network access denied by that mechanism. If the mechanism cannot demonstrate that restriction, do not execute and leave the check pending; do not claim a verified offline run.
5. Compare the resulting call sites with the custom parser’s reported offsets and the original packet’s zero result. Report per-DEX counts and explain whether the original command’s ignored exit status/stderr or search format accounts for its result. A matching result alone does not establish runtime reachability or sensitive-data disclosure.

## Exact input identities

Candidate: `6bc58586fa92ef65ca798495268f2421deab24a5` / tree `eee83212ac76b1727cfa003a169216c8b679cfe0`.

| Packet member | SHA-256 |
| --- | --- |
| `release-dex/classes.dex` | `61c8c64ffc6fbc359517cf7dda984b3faec1fa0328d40486cd0449c9c7650fe9` |
| `release-dex/classes2.dex` | `d106ddfd5b7933a23d6442b8b2466cbafa2d32f2c2bb9ae60f535b8a2872a3c0` |
| `release-dex/classes3.dex` | `0a5ce57a79e16ff668204cbe6252d174338575286e744c6480a58e53a9ee5b56` |

The custom parser’s result remains provisional: 3/23/0 direct invokes; the original packet reports zero across all three. The exact provider descriptor list matches 17/17 across retained reports, but neither report comparison nor descriptor presence independently verifies invoke instructions.

## Explicit exclusions and limitations

- This approval request does not attribute the historical Visual Studio connection or classify its payload.
- It does not authorize a production-equivalent runtime provider test. The four production-signing environment values are not configured. The latest default-port ADB query stalled and was interrupted without verifying a current device identity.
- It does not change the original packets, reviewer responses, T181/T207 ledgers, or task dispositions.
- T260, T181 and T207 remain Unresolved; no release, production, hosted integration, publication, promotion, or closure is implied.

