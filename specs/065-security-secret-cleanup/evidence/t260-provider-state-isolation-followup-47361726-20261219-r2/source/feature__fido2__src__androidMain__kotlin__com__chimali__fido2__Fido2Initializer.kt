package com.chimali.fido2

import android.content.Context
import co.touchlab.kermit.LogWriter
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import com.chimali.core.common.annotation.Req
import com.chimali.fido2.service.clearStaleAuthenticationRequestNotification
import com.chimali.fido2.util.logging.LocalCrashReportingLogWriter
import com.chimali.fido2.util.logging.PrivacyScrubbingLogWriter
import com.chimali.fido2.util.performance.WarmUpHelper
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.launch

/**
 * Handles module-specific initialization for the FIDO2 feature.
 */
object Fido2Initializer {
    private val featureScope = CoroutineScope(SupervisorJob() + Dispatchers.Default)

    /** Configures local privacy-scrubbed logging and starts best-effort cryptographic warm-up. */
    @Req("NFR-SEC-010", "FR-AUTH-030")
    fun init(context: Context) {
        val writers =
            buildFido2LogWriters(
                isDebugBuild = com.chimali.core.common.isDebug,
                createDebugWriter = { LogcatWriter() },
                createLocalWriter = {
                    LocalCrashReportingLogWriter(
                        com.chimali.fido2.util.logging
                            .AndroidLogDirectoryProvider(context),
                    )
                },
            )

        runFido2StartupSequence(
            installLogWriters = {
                Logger.setLogWriters(writers)
                Logger.d("FIDO2 Logging Initialized (Local-only. Privacy Scrubbing Active)")
            },
            clearStaleNotification = {
                // Authentication request owners are process-local. A prior process may have died
                // before its Service.onDestroy callback could cancel the request notification.
                clearStaleAuthenticationRequestNotification(context)
            },
            startProviderWarmup = {
                // Best-effort provider warm-up; device measurements remain the source of performance evidence.
                featureScope.launch {
                    WarmUpHelper.warmUpBouncyCastle()
                }
            },
        )
    }
}

internal fun buildFido2LogWriters(
    isDebugBuild: Boolean,
    createDebugWriter: () -> LogWriter,
    createLocalWriter: () -> LogWriter,
): List<LogWriter> =
    buildList {
        if (isDebugBuild) add(PrivacyScrubbingLogWriter(createDebugWriter()))
        add(createLocalWriter())
    }

internal fun runFido2StartupSequence(
    installLogWriters: () -> Unit,
    clearStaleNotification: () -> Unit,
    startProviderWarmup: () -> Unit,
) {
    installLogWriters()
    clearStaleNotification()
    startProviderWarmup()
}
