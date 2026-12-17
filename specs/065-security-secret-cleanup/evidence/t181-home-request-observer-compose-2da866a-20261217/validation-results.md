# Validation results

- Commit: `2da866a8d65947f6431cc996828a408eca129718`
- Tree: `2806dd6184c2769d788df527f4c4d64a43dd46c2`
- Parent: `5247947e1278eff5b5ac4a8bbd176bfe98ff242a`
- `:feature:fido2:compileAndroidDeviceTest --offline --no-daemon --console=plain`: BUILD SUCCESSFUL.
- `:feature:fido2:ktlintAndroidDeviceTestSourceSetCheck` and `:feature:fido2:detekt`: BUILD SUCCESSFUL.
- Commit-hook Local CI passed Ktlint, Detekt, release lint, manifest checks, compile-all, unit tests and Android host tests. Hosted integration was not run.
- Instrumentation was not executed: ADB failed to connect/start on ports 5038 and 5037. No device result is claimed.
- The worktree contains unrelated changes; only the new instrumentation-test source was staged in this commit. No clean-checkout execution is claimed.
