# T181 database schema source-equivalence addendum

Requests one separate T181 disposition for `U-FIDO-DB-SCHEMA-001` at candidate `5e1a51dcc3f596cfb893f6177d5b914079ed129f` / tree `74bd66f8195204095968b0484127be29b6643e24`. Do not transfer the T188 disposition for this row.

The retained `DatabaseSchemaTest` XML reports 3 passed, 0 failures/errors/skips on prior candidate `4d986988520e32b9449e62c502d2fe5ec13336da` / tree `33199987dce0c0ec628e3951a9b1bf161c1fcc7e` only. Five source files (SQL schema, cleanup helper, host test, credential repository and relying-party DAO) match byte-for-byte at both commits. No tracked Gradle build/config path changed between them. No current-candidate run is claimed.

The candidate helper has no production call site; the packet asks whether the bounded source-equivalent host/JDBC evidence supports a T181 schema/query disposition or a fresh execution/lifecycle proof is required.
