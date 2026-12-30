# T252 credential component render archive recovery

The original local archive matches the [recorded SHA-256](../t181-credential-component-render-asus-api35-67d2e5a5-20261218.zip.sha256).
ZIP CRC verification and all 24 enclosed manifest checks passed.

The [member recovery map](archive-member-recovery.csv) identifies 21
byte-identical Git blobs reachable from the evidence branch. Empty
`git_blob` fields identify the four originals to retrieve from the local
archive. Three have redacted Git counterparts. The fourth is the
workspace source delta associated with the historical dirty-worktree run.

Use the original container for exact transfer verification. This record
does not change the historical test result or its provenance limits.

The workspace source delta is also recoverable as
`workspace-source-delta.patch` from the clipboard review revision 2 ZIP
at commit `a86f91f4`. The archived bytes match the render packet member
and its recorded SHA-256. The delta changes only the documentation comment
on `Fido2DatabaseCleanup.kt`.
