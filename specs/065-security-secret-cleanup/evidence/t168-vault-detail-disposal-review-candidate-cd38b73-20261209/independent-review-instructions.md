# Independent review instructions

Review only the three usage IDs in `review-response-template.csv` against candidate `cd38b730c6bb45358d975f92d4ce20fb521a66a7` / tree `1c961c0f22366753df6f04ebb14a40b37eef8a76`. Run `python -B verify.py` first.

For each row, state whether the candidate-bound reports support the narrow claim that the specific detail screen overwrites its mutable payload/custom-field arrays on disposal. For the password screen, also assess the result when the screen receives a replacement payload: old buffers should be erased while the new payload remains intact until its own disposal.

Keep immutable Compose/String and platform retention, heap/native erasure, clipboard, production R8/signing, and release behavior unresolved. This focused packet does not disposition the other T168 rows or overall release readiness. Do not carry forward prior-candidate dispositions without an explicit candidate-specific basis.
