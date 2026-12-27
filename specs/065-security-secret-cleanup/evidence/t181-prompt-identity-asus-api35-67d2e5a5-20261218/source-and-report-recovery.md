# T181 prompt identity evidence recovery

All 7 tracked source bindings match raw Git blobs at candidate `67d2e5a5715bb80428eff323efe4e35eacfb5057`. Three additional sources were untracked build inputs. The redacted XML preserves both passing cases and all XML fields other than the device serial, verified against the manifest-bound original.

The original APK receipt records SHA-256 `e297b0bf1ea82b3b0a8f769e887c2ec79ff4133df9f80c1047ed840ccba5942b` for the local instrumentation APK. This preserves the recorded digest. The APK bytes were not rehashed, and installed bytes were not independently verified. The test used synthetic identities and fake launchers in a dirty checkout.
