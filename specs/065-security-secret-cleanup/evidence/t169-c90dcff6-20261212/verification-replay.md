# T169 reconciliation replay

The tool retained in commit `028dd024` passed in read-only mode with `python -B specs/065-security-secret-cleanup/evidence/t169-reconcile.py --verify`. It reproduced the five CSVs and the summary, and verified the output manifest.

The historical `c90dcff6` result contains 348 unique owners, 105 owners requiring a decision, and zero automatic disposition upgrades. No registers were rewritten.
