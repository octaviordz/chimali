# T260 provider-state isolation follow-up — reviewer dispatch

The supplemental packet is ready for independent review:

- Packet: `t260-provider-state-isolation-followup-47361726-20261219.zip`
- Packet SHA-256: `07b18400f34b60ab49a27adc3cf5cace8f927f02ba3c5cdc7228468602ff0b81`
- Packet sidecar: `t260-provider-state-isolation-followup-47361726-20261219.zip.sha256`
- Internal manifest SHA-256: `280886b5c6723f16352967e22cd396ad8ac32b2364926d95f6dafa9c8607dc13`
- Internal manifest: 10 payload files; ZIP contains 11 entries including the manifest. ZIP decompression and all payload hashes verified.

Candidate: `47361726af5c5f3a8b5e62345230e51420bfe098` / tree `57ba68760cbef5b95a8e397f9f53db5f11d2ff02`, parent `cdddfe926577fe0027f9d8242f6049f04d7947cb`. The change serializes the provider-state instrumentation against the asynchronous application startup warm-up using the shared `Security` class monitor.

The prior device runtime packet for `cdddfe92` is included as predecessor evidence only. The new candidate has not compiled or run on a device: Gradle wrapper startup was denied by its distribution lock; direct Gradle startup failed to load `native-platform.dll`; default ADB could not start its server at port 5037 and returned no devices. Full details and reviewer questions are in `reviewer-instructions.md` inside the ZIP.

T260 remains open. The independent reviewer should assess the isolation correction and state whether the known limitation around unrelated registry mutators needs further control. No prior runtime result is attributed to `47361726`.
