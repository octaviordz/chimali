# RP statistics generated SQL observations

Candidate f5c86b1db57df8926b6a335992ea84c9892f01bf. The checked-in SQL defines get_stats, get_all_stats, and delete_stats. The statistics view projects RP id and name as BLOB columns. In host SQLite 3.50.4, executing the exact delete_stats statement against the candidate view definition returned: cannot modify relying_party_stats because it is a view. The SQLDelight generated worktree code exposes methods for these queries, but its build outputs are not candidate-bound evidence. The candidate source search is limited to literal spellings under feature/fido2/src and does not exclude reflection, generated consumers, external callers, or alternate spelling. The source search finds only the SQL declarations and the DAO absence test.

These observations do not prove release reachability or establish a production defect. The query and view definitions merit independent review before resolving the inventory row.
