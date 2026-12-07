# Local profile lifecycle device evidence — d16d1526

Candidate d16d1526bbbabce5454528f84f1b8f0891486e53 / tree da06f9a54bc4324f91f1e1b666e79377bb2d4c39; canonical coverage run 3d40a43e-33b4-43fd-9bf4-a2c959488763.

The exact-candidate LocalProfileLifecycleTest device suite passed 7/7 on a physical Xiaomi Mi A2/API 29 and 7/7 on an AOSP ATD/API 35 emulator. It exercises Android Keystore wrapping for a synthetic wallet recovery field, persistence/reopen through the app's DataStore path, encrypted SQLite3MC database creation/reopen, session ownership/fencing, memory-trim behavior, and signature verification.

The suite uses unique synthetic run IDs, test-only recovery files and database names, and isolated Keystore aliases. Its cleanup removes the temporary recovery directory and database; teardown deletes each test alias and asserts absence. No recovery preference file, database, seed, key, or raw device data is included in this packet.

This evidence directly supplements U-FIDO-LOCAL-PROFILE-DB-TEST-001, whose canonical matching suite count remains zero. It does not establish production R8/signing, iOS/OEM breadth, WAL/native/provider zeroization, or physical storage erasure. Independent review is required.
