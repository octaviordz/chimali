# T181 harness assumption source-binding correction

The original binding CSV repeats the 40-character Git blob ID in its SHA-256 column. For candidate `217156ca121b3e4453176502ba7ab36fdfa233d7` and source `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/util/performance/LowerOverheadControlExplorationDeviceTest.kt`, the Git blob ID is `5c60dc35a62edc4db22c30ad94e1051ddce0f40a` and the SHA-256 is `d96fa3d2ada100c060c364fbba86eb3de6a210bec269dbb070927b67c596fdca`. The raw candidate blob is byte-identical to the packet source and matches its original manifest entry. The historical CSV is left intact.

The manifest-verified compile log reports a successful build with `compileAndroidDeviceTest UP-TO-DATE`. The retained instrumentation transcript records one assumption skip (status `-4`) despite the runner summary `OK (1 test)`. This is evidence of the disabled-tracing precondition only.
