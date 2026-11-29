# T160 Validator Source Classification Check

- Date: 2026-11-29
- Procedure: The evidence validator copies its own PowerShell source to a temporary artifact, declares it as `[supporting-evidence]` with an exact path and matching SHA-256, and validates the full candidate record. It requires acceptance and removes the fixture in `finally` cleanup.
- Detection rule: Content scanning first requires a JSON object as the first non-whitespace character, then scans JSON-member syntax across the complete file. This avoids treating JSON literals embedded in PowerShell source as a clipboard-controller artifact while still inspecting malformed/oversized JSON objects.
- Result: The validator source was accepted as supporting evidence. The same run accepted the declared eligible physical controller fixture and rejected malformed, oversized, unlabeled, ambiguous and mislabeled controller fixtures.
- Candidate-index verification: e70363d947cf8245d59dd750fe6294daf93f0a21 / tree b747e9416aa3f8e4b15e1e7a47862649e86e01f6; 1,066 records; two candidate rows; one Passed/Satisfied claim; zero errors; 4,104 artifact hashes; 20/20 synthetic invalid examples rejected.
- Validator SHA-256: `c2f67d27b423512683d1b6c9f119126109238ddedfd55175b2e89fec13e9033a`.
- Limits: This validates evidence-index rules, not application behavior, and does not assert the current worktree equals the frozen candidate or establish release acceptance.
