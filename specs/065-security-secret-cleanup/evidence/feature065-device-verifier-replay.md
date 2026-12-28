# Device evidence verifier replay

The original verifiers ran from temporary extractions of the local archives. Each completed successfully. These checks replay retained evidence verification. They do not rerun instrumentation or establish production R8 behavior.

| Archive | Verified scope |
| --- | --- |
| `t181-credential-render-followup-099d315-asus-api35-20261218.zip` | 36 manifest entries, eight source bindings, API 35 JUnit, and the recorded 312-frame measurement |
| `t181-prompt-identity-asus-api35-67d2e5a5-20261218.zip` | 27 manifest entries, ten source bindings, and two API 35 suites with zero skips or failures |
| `t188-startup-log-proguard-followup-8c8dddd-20261218-r3.zip` | 20 packet hashes, candidate/tree and Git source bindings, API 35 JUnit 1/1, R8 excerpt, and bounded logcat assertion |

The archives contain the original device-bound verifier inputs. The redacted source copies in Git document the verifier logic for reference.
