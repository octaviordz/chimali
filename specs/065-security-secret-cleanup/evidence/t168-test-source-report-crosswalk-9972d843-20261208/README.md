# T168 candidate 9972d843 source/report crosswalk

This author supplement maps seven unresolved rows from the prior d441834 review response to test-source files and passing JUnit cases in the exact `9972d843a02d1f924519e8c8f5875feb67ea22d6` candidate capture (`e61b16ac-2fe0-45f9-8a40-47d6dd4c3166`, Android 15/API 35 ATD). The seven source files are byte-identical to the files named by those d441834 rows. The manifest binds every row to the exact candidate source blob, report digest, suite counters and test-case names.

The crosswalk covers app-shell overlay (2 cases), authentication-prompt UI (7), local-profile lifecycle/database (7), paired-device lifecycle (1), lifecycle-cleared state (1, mapped to two rows), and edit-screen lifecycle (1): 19 distinct passing test cases and 20 row-to-case mappings. This corrects report-presence attribution only. It does not assign new dispositions or prove that each test is sufficient for the security claim in its row.

`ProductionAppProcessRestartTest` appears as a two-case suite in the capture, but both methods return without exercising behavior when the required `appProcessRestartTestId` instrumentation argument is absent. It is explicitly excluded from the 20-case count. The dedicated two-phase restart supplement from candidate d441834 is not automatically transferred to 9972d843.

The local-profile tests in this capture ran on API 35 ATD. The earlier physical API 29 local-profile supplement is bound to d441834 and is not evidence for this candidate. Heap/native/provider/IME/accessibility/storage erasure, production R8/signing, hosted integration and release acceptance remain outside scope. The sealed candidate packet and its reviewer template are unmodified; reviewer dispositions remain pending.

Run `python verify-crosswalk.py` from this directory. For the complete candidate capture, also run the neighboring `t168-passkey-removal-review-candidate-9972d843-20261208/verify-packet.py`.
