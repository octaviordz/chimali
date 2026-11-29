package com.chimali.security

import android.app.ActivityManager
import android.app.NotificationManager
import android.content.ContentProvider
import android.content.ContentValues
import android.content.Intent
import android.content.pm.ApplicationInfo
import android.database.Cursor
import android.net.Uri
import android.os.Bundle
import android.os.Process
import androidx.annotation.Keep
import com.chimali.fido2.data.transport.Fido2ConnectionState
import com.chimali.fido2.data.transport.Fido2Transport
import com.chimali.fido2.service.Fido2TransportService
import java.io.File
import java.io.RandomAccessFile
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import org.koin.core.context.loadKoinModules
import org.koin.core.context.unloadKoinModules
import org.koin.dsl.module

/** DiagnosticRelease-only same-DEX seam for a successful service activation and stop. */
@Keep
class T122TransportServiceSuccessProbeProvider : ContentProvider() {
    private class SuccessfulTransport : Fido2Transport {
        private val mutableState = MutableStateFlow<Fido2ConnectionState>(Fido2ConnectionState.Idle)
        override val connectionState: StateFlow<Fido2ConnectionState> = mutableState.asStateFlow()
        val connectCalled = CountDownLatch(1)
        val disconnectCalled = CountDownLatch(1)

        override suspend fun connect(): Result<Unit> {
            connectCalled.countDown()
            return Result.success(Unit)
        }

        override suspend fun connectDevice(macAddress: String): Result<Unit> =
            Result.failure(UnsupportedOperationException("not used"))

        override suspend fun disconnect(): Result<Unit> {
            disconnectCalled.countDown()
            return Result.success(Unit)
        }
    }

    override fun onCreate(): Boolean = true

    override fun call(method: String, arg: String?, extras: Bundle?): Bundle {
        require(method == METHOD_START_STOP_SUCCESS)
        val appContext = requireNotNull(context).applicationContext
        val logFile = appContext.filesDir.resolve("logs/fido2_crash_log.txt")
        val initialLength = if (logFile.exists()) logFile.length() else 0L
        val transport = SuccessfulTransport()
        val testModule = module { single<Fido2Transport> { transport } }
        loadKoinModules(testModule)
        try {
            appContext.startForegroundService(Fido2TransportService.startIntent(appContext))
            check(transport.connectCalled.await(TIMEOUT_SECONDS, TimeUnit.SECONDS)) {
                "The service did not invoke the successful probe transport"
            }
            waitForPrivateLog(logFile, initialLength, ACTIVE_MESSAGE)
            check(awaitState(TIMEOUT_SECONDS) { isTransportNotificationActive(appContext) }) {
                "The service foreground notification was not observable before ACTION_STOP"
            }
            appContext.startService(Fido2TransportService.stopIntent(appContext))
            check(transport.disconnectCalled.await(TIMEOUT_SECONDS, TimeUnit.SECONDS)) {
                "The service did not invoke the probe transport disconnect"
            }
            check(awaitState(TIMEOUT_SECONDS) { !isServiceRunning(appContext) }) {
                "Fido2TransportService remained running after ACTION_STOP"
            }
            check(awaitState(TIMEOUT_SECONDS) { !isTransportNotificationActive(appContext) }) {
                "The foreground notification remained active after ACTION_STOP"
            }
            return Bundle().apply {
                putBoolean(
                    EXTRA_TARGET_DEBUGGABLE,
                    appContext.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0,
                )
                putInt(EXTRA_TARGET_PID, Process.myPid())
                putLong(EXTRA_INITIAL_LOG_LENGTH, initialLength)
                putBoolean(EXTRA_SERVICE_TERMINATED, !isServiceRunning(appContext))
                putBoolean(EXTRA_NOTIFICATION_REMOVED, !isTransportNotificationActive(appContext))
            }
        } finally {
            appContext.stopService(Intent(appContext, Fido2TransportService::class.java))
            unloadKoinModules(testModule)
        }
    }

    private fun waitForPrivateLog(file: File, initialLength: Long, expected: String) {
        val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(TIMEOUT_SECONDS)
        while (System.nanoTime() < deadline) {
            if (readAppended(file, initialLength).contains(expected)) return
            Thread.sleep(POLL_INTERVAL_MILLIS)
        }
        error("Fixed service-active diagnostic was absent from private output")
    }

    @Suppress("DEPRECATION")
    private fun isServiceRunning(appContext: android.content.Context): Boolean {
        val activityManager = appContext.getSystemService(android.content.Context.ACTIVITY_SERVICE) as ActivityManager
        return activityManager.getRunningServices(Int.MAX_VALUE).any {
            it.service.className == Fido2TransportService::class.java.name
        }
    }

    private fun isTransportNotificationActive(appContext: android.content.Context): Boolean {
        val notificationManager = appContext.getSystemService(android.content.Context.NOTIFICATION_SERVICE) as NotificationManager
        return notificationManager.activeNotifications.any { it.id == TRANSPORT_NOTIFICATION_ID }
    }

    private fun awaitState(timeoutSeconds: Long, predicate: () -> Boolean): Boolean {
        val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(timeoutSeconds)
        while (System.nanoTime() < deadline) {
            if (predicate()) return true
            Thread.sleep(POLL_INTERVAL_MILLIS)
        }
        return predicate()
    }

    private fun readAppended(file: File, initialLength: Long): String {
        if (!file.exists()) return ""
        return RandomAccessFile(file, "r").use { handle ->
            val offset = if (handle.length() < initialLength) 0L else initialLength
            handle.seek(offset)
            ByteArray((handle.length() - offset).toInt()).also(handle::readFully).decodeToString()
        }
    }

    override fun query(uri: Uri, projection: Array<out String>?, selection: String?, selectionArgs: Array<out String>?, sortOrder: String?): Cursor? = null
    override fun getType(uri: Uri): String? = null
    override fun insert(uri: Uri, values: ContentValues?): Uri? = null
    override fun delete(uri: Uri, selection: String?, selectionArgs: Array<out String>?): Int = 0
    override fun update(uri: Uri, values: ContentValues?, selection: String?, selectionArgs: Array<out String>?): Int = 0

    companion object {
        const val METHOD_START_STOP_SUCCESS = "startStopSuccess"
        const val EXTRA_TARGET_DEBUGGABLE = "targetDebuggable"
        const val EXTRA_TARGET_PID = "targetPid"
        const val EXTRA_INITIAL_LOG_LENGTH = "initialLogLength"
        const val EXTRA_SERVICE_TERMINATED = "serviceTerminated"
        const val EXTRA_NOTIFICATION_REMOVED = "notificationRemoved"
        private const val TRANSPORT_NOTIFICATION_ID = 1001
        const val ACTIVE_MESSAGE = "FIDO2 transport is active — service running in foreground"
        private const val TIMEOUT_SECONDS = 10L
        private const val POLL_INTERVAL_MILLIS = 50L
    }
}
