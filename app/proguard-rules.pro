# ProGuard rules for Chimali

# SLF4J
-dontwarn org.slf4j.impl.StaticMDCBinder
-dontwarn org.slf4j.impl.StaticLoggerBinder
-dontwarn org.slf4j.impl.StaticMarkerBinder

# WorkManager
-keep class androidx.work.impl.WorkDatabase { *; }
-keep class androidx.work.impl.WorkDatabase_Impl { *; }

# Room
-keep class androidx.room.MultiInstanceInvalidationService { *; }

# General Jetpack Startup
-keep class androidx.startup.InitializationProvider { *; }

# Instrumentation emits synthetic diagnostics through the configured Kermit writer across the
# app/test classloader boundary, so retain the small logging API as a coherent release ABI.
-keep class co.touchlab.kermit.** { *; }
-keep interface co.touchlab.kermit.** { *; }
-keep enum co.touchlab.kermit.** { *; }

# The configured diagnostic writer is exercised from the release instrumentation APK.
# Keep its intentionally public writer contract across the optimized target/test boundary.
-keep interface com.chimali.fido2.util.logging.LogDirectoryProvider { *; }
-keep class com.chimali.fido2.util.logging.LocalCrashReportingLogWriter { *; }
-keep class com.chimali.fido2.util.logging.AndroidLogDirectoryProvider { *; }

# The direct Logcat regression calls this production warning path from the release test APK.
-keep class com.chimali.MainActivityKt {
    public static void logDeniedStartupPermissions(java.util.Map, kotlin.jvm.functions.Function2);
}

# Koin (Keep internal components used by reflection)
-keep class org.koin.core.module.** { *; }
-keep class org.koin.core.qualifier.** { *; }
-keep class org.koin.core.** { *; }
-keep class org.koin.dsl.** { *; }
# Feature composition creates Koin modules dynamically. Keep their annotated
# module classes in shrunk builds as well as the generated registration code.
-keep class com.chimali.**.di.** { *; }
-keep class com.chimali.**ModuleKt { *; }
-keep class org.koin.ksp.generated.** { *; }
-keep interface com.chimali.core.clipboard.ClipboardManagerService { *; }
-keep interface com.chimali.core.domain.eventsourcing.AggregateService { *; }
-keep interface com.chimali.core.domain.repository.EventStoreRepository { *; }
-keep interface com.chimali.core.domain.repository.SnapshotRepository { *; }
-keep class com.chimali.core.domain.eventsourcing.vault.** { *; }
-keep class com.chimali.core.domain.eventsourcing.passkey.** { *; }
-keep class org.koin.android.** { *; }

# Tracing (required by AndroidJUnitRunner)
-keep class androidx.tracing.Trace { *; }

# Kotlin Standard Library
-keep class kotlin.** { *; }
-keep interface kotlin.** { *; }
-keep enum kotlin.** { *; }
-keepclassmembers class kotlin.** { *; }

# Kotlin Coroutines
-keep class kotlinx.coroutines.** { *; }
-keep interface kotlinx.coroutines.** { *; }
-keepclassmembers class kotlinx.coroutines.** { *; }

# Kotlinx Datetime
-keep class kotlinx.datetime.** { *; }
-keep interface kotlinx.datetime.** { *; }
-keepclassmembers class kotlinx.datetime.** { *; }
-keep class kotlinx.datetime.Clock$System { *; }
-keep class kotlinx.datetime.Clock { *; }

# AndroidX (Targeted keeps for app startup stability)
-keep class androidx.startup.InitializationProvider { *; }
-keep class androidx.work.impl.WorkDatabase { *; }
-keep class androidx.work.impl.WorkDatabase_Impl { *; }
-keep class androidx.room.MultiInstanceInvalidationService { *; }
-keep class androidx.tracing.Trace { *; }

# Collections (Used by Compose and reflection)
-keep class androidx.collection.** { *; }
-keep interface androidx.collection.** { *; }
-keepclassmembers class androidx.collection.** { *; }

# Compose (Required for testability and runtime stability)
-keep class androidx.compose.** { *; }
-keep interface androidx.compose.** { *; }
-keep enum androidx.compose.** { *; }
-keepclassmembers class androidx.compose.** { *; }

# Lifecycle and SavedState (Required for ViewTreeOwner resolution in tests)
-keep class androidx.lifecycle.** { *; }
-keep class androidx.savedstate.** { *; }
# LifecycleRegistry's Android-specific thread check calls ArchTaskExecutor.isMainThread()
# across this library boundary. Keeping the executor API prevents R8 from removing the
# concrete override while retaining the lifecycle helper that invokes it.
-keep class androidx.arch.core.** { *; }

# General Hardening Attributes
-keepattributes Signature,AnnotationDefault,EnclosingMethod,InnerClasses,SourceFile,LineNumberTable,*Annotation*

# SQLite JDBC references desktop-only JDBC types that are not present on Android.
-dontwarn java.sql.JDBCType

# SQLite JDBC's JNI_OnLoad resolves this field reflectively/native-side.
-keep class org.sqlite.** { *; }
