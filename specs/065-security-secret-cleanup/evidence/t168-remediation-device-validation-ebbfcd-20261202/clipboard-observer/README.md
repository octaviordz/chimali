# Clipboard observer schema instrumentation — 2026-12-02

The exact observer isolation instrumentation test passed 1/1 on the physical Xiaomi Mi A2/API 29 after the host-provisioned synthetic observer token was installed correctly. The corrected test accepts the observer's always-present `sensitiveFlag` key and requires its value to be JSON null or Boolean.

A previous Gradle task attempt skipped because installation cleared the pre-provisioned test token; its skipped XML is retained and is not counted as a pass. The passing test was invoked directly after installing the APKs and provisioning the synthetic token. It generated only synthetic clipboard metadata controls.

Afterward, ownership-checked observation found the clipboard absent and skipped clearing. No clear was requested or claimed. The two audit packages were uninstalled. No clipboard text was read. The terminal record and APK/source digests are in `clipboard-observer-instrumentation-20261202.txt`.

This is dirty-worktree device evidence. It does not refresh the candidate, establish release behavior, or substitute for independent review. T168 remains open.
