# Test-only seam for the isolated diagnosticRelease VaultRepositoryImpl deletion test.
# This keeps its public service methods and implementation from being removed before
# instrumentation can call them. It does not validate production release R8 retention.
-keep interface com.chimali.feature.vault.api.VaultService { *; }
-keep class com.chimali.feature.vault.internal.VaultRepositoryImpl { *; }
-keep class com.chimali.core.common.result.Outcome$Success { *; }
-keep class com.chimali.feature.vault.api.VaultItem { *; }
# Instrumentation code calls the SQLDelight database API directly across the app/test
# APK boundary. Preserve that API for this diagnostic target only; ordinary release
# optimization remains unchanged. This is a test seam, not evidence of production R8
# retention for the database package.
-keep class com.chimali.core.database.** { *; }
-keep interface com.chimali.core.security.api.MasterSeedProvider { *; }
