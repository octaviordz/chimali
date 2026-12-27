# Lookup and paired-event source recovery

All 18 source snapshots match the original manifest and source ledger. The 15 tracked inputs can be recovered from their candidate Git paths in the ledger. The three remaining inputs were untracked at build time. The original paired-event test snapshot is retained here because it differs from the test now in the Gradle source set. The lookup and credential-list test snapshots match the copies under `../t181-paired-event-transport-67d2e5a5-20261218/source/untracked/`. No workload was rerun.
