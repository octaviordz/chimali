# R.B. four-scope response verification

Date: 2026-12-17

Preserved the supplied response files and ZIP unchanged from `D:\temp\RB-four-independent-20261217`. Incoming ZIP SHA-256: `641485c30f150b8e81d0e946b778574e45c902e55ce03b7872e9eca4c2d305c6`. Incoming manifest SHA-256: `ad11fcb099201bba8aaf82a2b8d7d4b3850f9d67413ae4b79fab1ee522485d8d`. All five payload hashes match; ZIP CRC passed; the six archive members match extracted files byte-for-byte.

Original packet verifiers passed against the candidate checkout `D:\octav\source\repos\.worktrees\chimali\sec065-t176-c90dcff6\specs\065-security-secret-cleanup`: T241 `verify_packet.py`; T188 screen `verify_packet.py`; T188 paired-host schema `verify.py`; T181 packet `verify_packet.py`; T181 erratum `verify_erratum.py` with the original packet. Erratum unit tests passed 2/2. These are integrity and binding checks, not fresh workload execution.

## Reconciliation

- Additive T188 R13 is derived from unchanged R12. It retains all 96 IDs and original R12 fields, adding R13 disposition/basis fields. Only `USAGE-U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001` changes from Unresolved to Accepted with limitations for exact `c3116e95f388b7ce0d68b2e5bf601cec8b851841` / `9b1c1572dc87918a393752a127b42145f4f147df`. R13 tally: **71 Accepted with limitations / 25 Unresolved**.
- Paired-host schema is bound to older candidate `440009e7017e68c83875e20f07355ad34b4d4b1b` / `a24825adf4232d35f269575484993177be9f0d91`. It corroborates the existing eligible T.A. disposition and is excluded from current-head R13.
- T181 harness response is bound to `217156ca121b3e4453176502ba7ab36fdfa233d7` / `f2d27c92e637c0dc9a54c7c5af27572bf7f6f5d2`; this is a candidate-specific confirmation of a disabled-tracing assumption skip. Historical R10 remains **65/18**.
- T241 is Complete with limitations for fake launcher/session delayed-callback ownership. Real biometric behavior and broad task/security gates remain outside scope.

R.B. states non-authorship for all four scopes and relies on owner cross-session independence confirmation; prior T242 involvement is disclosed and separate. This intake does not close T181/T188, alter T207, transfer decisions across candidates, or grant production, release, hosted integration, publication or promotion acceptance. Historical responses and ledgers remain preserved.
