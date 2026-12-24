# T181 exact-candidate host evidence — three owner rows

Candidate `5e1a51dcc3f596cfb893f6177d5b914079ed129f` / tree `74bd66f8195204095968b0484127be29b6643e24`. One current-candidate `testAndroidHostTest` run covers three separate T181 rows. The reports record **7 tests total**: repository API 3/3, database schema 3/3, service API 1/1; all have zero failures, errors and skips.

The run used a dirty worktree. The verifier binds every selected source and tracked Gradle/wrapper input to candidate Git objects and confirms their working-tree bytes match. No clean-checkout claim is made. The full command transcript, test filters, timestamps, reports and limitations are retained.

Review each row separately. Keep the database helper's lack of a production call site and repository/service owner-transfer limits explicit.
