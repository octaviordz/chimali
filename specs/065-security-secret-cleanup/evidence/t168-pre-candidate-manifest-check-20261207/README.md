# T168 debug/release merged-manifest check

Gradle completed `:app:processDebugMainManifest :app:processReleaseMainManifest` successfully (36 tasks UP-TO-DATE, configuration cache reused). Parsed outputs show CAMERA permission and android.hardware.camera only in debug. Both variants retain allowBackup=false and references to backup_rules/data_extraction_rules. Source manifests, backup XMLs, app build file and version catalog are byte-identical to candidate 237200aa and copied with hashes.

This is pre-candidate author validation using cached task outputs in the dirty remediation worktree, not a newly captured exact-candidate build. It verifies merged XML declarations and inspected source backup exclusions, not APK resource packaging, install/runtime permissions, actual OEM backup/device transfer enforcement, production signing/R8, Android provider storage or physical erasure. Permission necessity is not established merely by listing declarations.

Request narrow independent reassessment of U-APP-DEBUG-CAMERA-MANIFEST-001 and U-APP-MANIFEST-BACKUP-001 after inspecting the stated scope. Generic runtime/heap conclusions are unsupported. Original reviewer dispositions remain unchanged; T168 stays open.
