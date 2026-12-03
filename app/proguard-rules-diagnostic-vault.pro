# Test-only seam for the isolated diagnosticRelease VaultRepositoryImpl deletion test.
# This keeps its public service methods and implementation from being removed before
# instrumentation can call them. It does not validate production release R8 retention.
-keep interface com.chimali.feature.vault.api.VaultService { *; }
-keep class com.chimali.feature.vault.internal.VaultRepositoryImpl { *; }
-keep class com.chimali.core.common.result.Outcome$Success { *; }
-keep class com.chimali.feature.vault.api.VaultItem { *; }
