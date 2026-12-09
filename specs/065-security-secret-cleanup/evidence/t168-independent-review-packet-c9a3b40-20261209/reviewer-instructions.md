# Reviewer instructions — T168 candidate c9a3b40

1. Extract the package and run `python -B verify.py --repository <candidate-checkout>` against the exact candidate commit.
2. Read `README.md`, then inspect the changed-source patch and captured `AuthenticationIntegrationTest` report.
3. Review the 348 main rows and six removed-source rows. The fa7073bc response is a prior disposition; the 9aa953a packet is included only as predecessor evidence and template context. Neither accepts candidate c9a3b40.
4. Fill every `reviewer_*` field in `review-response-template.csv` and `reviewer_*` fields in `removed-row-response-template.csv`, recording rationale and limitations.
5. Record overall disposition and accepted limits separately. Do not treat the transformed-target comparison as integration or release approval.
