# Archive member recovery

The [recovery index](feature065-archive-member-recovery.csv) covers 217 file entries in 13 local archives. Each archive matched the inventory digest and passed CRC verification. Each indexed member matched a blob reachable from the evidence branch. Recover the raw member with `git cat-file blob <git_blob>` and verify its SHA-256. Repacking recovered files may produce different ZIP bytes.
