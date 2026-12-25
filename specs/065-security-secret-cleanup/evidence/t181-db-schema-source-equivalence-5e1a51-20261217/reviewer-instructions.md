# Independent reviewer instructions — T181 database schema

Review `U-FIDO-DB-SCHEMA-001` as a T181 decision for candidate `5e1a51dcc3f596cfb893f6177d5b914079ed129f` / tree `74bd66f8195204095968b0484127be29b6643e24`. Keep it separate from T188's decision.

1. Verify `SHA256SUMS.txt` and run `python verify_packet.py --repository <Chimali checkout>`.
2. Confirm the prior report is 3/3 at `4d986988520e32b9449e62c502d2fe5ec13336da` and is not a current-candidate run. Verify the five SQL/helper/test/repository/DAO source bindings and empty tracked Gradle configuration diff.
3. Assess the no-production-caller limitation for `clearAllData()` and decide whether this bounded evidence supports the T181 row or requires fresh runtime/lifecycle evidence.
4. Complete `review-response-template.csv` with disposition, rationale, reviewer identity/role/date, independent eligibility, and accepted limitations.
5. Do not infer T181/T188 closure, Android SQLite, durable-media erasure, production, release, hosted integration, publication or promotion acceptance.
