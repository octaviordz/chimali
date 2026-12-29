# Provider isolation packet retention

The original and revision 2 ZIPs passed CRC and manifest verification. The non-archive payloads are recoverable from Git history.

## t260-provider-state-isolation-followup-47361726-20261219.zip

Archive SHA-256 `07b18400f34b60ab49a27adc3cf5cace8f927f02ba3c5cdc7228468602ff0b81`.

- `prior-runtime-cdddfe92.zip` has SHA-256 `9298876e3709d86708414ac2c0a44ae55945a73b4ab26393e7f0d36ddc765f8d` and remains in the local archive.

## t260-provider-state-isolation-followup-47361726-20261219-r2.zip

Archive SHA-256 `b2c7300eb8d279b897840e443168334f8a00719625d80d71eace1475863d7866`.

- `prior-runtime-cdddfe92.zip` has SHA-256 `9298876e3709d86708414ac2c0a44ae55945a73b4ab26393e7f0d36ddc765f8d` and remains in the local archive.
- `superseded-r1-packet.zip` has SHA-256 `07b18400f34b60ab49a27adc3cf5cace8f927f02ba3c5cdc7228468602ff0b81` and remains in the local archive.

The original ZIP sidecar matches the committed [revision 2 sidecar](../t260-provider-state-isolation-followup-47361726-20261219-r2/superseded-r1-packet.zip.sha256) byte-for-byte. Both verify the original ZIP nested in revision 2.
