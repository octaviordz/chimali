package com.chimali.security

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
import java.util.concurrent.atomic.AtomicInteger
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import org.koin.core.context.loadKoinModules
import org.koin.core.context.unloadKoinModules
import org.koin.dsl.module

/** DiagnosticRelease-only same-DEX seam for lifecycle failure branches after R8 mapping. */
@Keep
class T122TransportFailureReleaseProbeProvider : ContentProvider() {
    private enum class Scenario { RETRY_FAILURES, STOP_DISCONNECT_FAILURE }

    private class ScriptedTransport(
        private val scenario: Scenario,
        private val marker: String,
    ) : Fido2Transport {
        private val mutableState = MutableStateFlow<Fido2ConnectionState>(Fido2ConnectionState.Idle)
        override val connectionState: StateFlow<Fido2ConnectionState> = mutableState.asStateFlow()
        private val connectCount = AtomicInteger()
        val firstConnectCalled = CountDownLatch(1)
        val secondConnectCalled = CountDownLatch(1)
        val disconnectCalled = CountDownLatch(1)

        override suspend fun connect(): Result<Unit> {
            when (connectCount.incrementAndGet()) {
                1 -> firstConnectCalled.countDown()
                else -> secondConnectCalled.countDown()
            }
            return when (scenario) {
                Scenario.RETRY_FAILURES -> Result.failure(IllegalStateException("password=$marker"))
                Scenario.STOP_DISCONNECT_FAILURE -> Result.success(Unit)
            }
        }

        override suspend fun connectDevice(macAddress: String): Result<Unit> =
            Result.failure(UnsupportedOperationException("not used"))

        override suspend fun disconnect(): Result<Unit> {
            disconnectCalled.countDown()
            return Result.failure(IllegalStateException("password=$marker"))
        }
    }

    override fun onCreate(): Boolean = true

    override fun call(method: String, arg: String?, extras: Bundle?): Bundle {
        val scenario =
            when (method) {
                METHOD_RETRY_FAILURES -> Scenario.RETRY_FAILURES
                METHOD_STOP_DISCONNECT_FAILURE -> Scenario.STOP_DISCONNECT_FAILURE
                else -> error("Unsupported probe method")
            }
        val appContext = requireNotNull(context).applicationContext
        val marker = requireNotNull(extras?.getString(EXTRA_MARKER))
        require(marker.matches(Regex("SEC065_T122_[A-Z0-9_]{12,64}")))
        val logFile = appContext.filesDir.resolve("logs/fido2_crash_log.txt")
        val initialLength = if (logFile.exists()) logFile.length() else 0L
        val transport = ScriptedTransport(scenario, marker)
        val testModule = module { single<Fido2Transport> { transport } }
        loadKoinModules(testModule)
        try {
            appContext.startForegroundService(Fido2TransportService.startIntent(appContext))
            check(transport.firstConnectCalled.await(TIMEOUT_SECONDS, TimeUnit.SECONDS)) {
                "The service did not begin the synthetic connect"
            }

            val expectedMessages =
                when (scenario) {
                    Scenario.RETRY_FAILURES -> {
                        awaitPrivate(logFile, initialLength, CONNECT_FAILURE_MESSAGE)
                        appContext.startForegroundService(Fido2TransportService.retryIntent(appContext))
                        check(transport.secondConnectCalled.await(TIMEOUT_SECONDS, TimeUnit.SECONDS)) {
                            "ACTION_RETRY did not invoke the synthetic reconnect"
                        }
                        check(transport.disconnectCalled.await(TIMEOUT_SECONDS, TimeUnit.SECONDS)) {
                            "ACTION_RETRY did not invoke the synthetic cleanup"
                        }
                        listOf(CONNECT_FAILURE_MESSAGE, RETRY_CLEANUP_FAILURE_MESSAGE, RETRY_FAILURE_MESSAGE)
                    }
                    Scenario.STOP_DISCONNECT_FAILURE -> {
                        awaitPrivate(logFile, initialLength, ACTIVE_MESSAGE)
                        appContext.startService(Fido2TransportService.stopIntent(appContext))
                        check(transport.disconnectCalled.await(TIMEOUT_SECONDS, TimeUnit.SECONDS)) {
                            "ACTION_STOP did not invoke the synthetic disconnect"
                        }
                        listOf(DISCONNECT_FAILURE_MESSAGE)
                    }
                }

            for (message in expectedMessages) awaitPrivate(logFile, initialLength, message)
            val appended = readAppended(logFile, initialLength)
            check(expectedMessages.all(appended::contains)) { "A fixed lifecycle diagnostic was absent from private output" }
            check(!appended.contains(marker) && !appended.contains("password=")) {
                "Synthetic exception content reached private output"
            }
            return Bundle().apply {
                putBoolean(EXTRA_TARGET_DEBUGGABLE, appContext.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
                putInt(EXTRA_TARGET_PID, Process.myPid())
                putLong(EXTRA_INITIAL_LOG_LENGTH, initialLength)
                putStringArrayList(EXTRA_EXPECTED_MESSAGES, ArrayList(expectedMessages))
            }
        } finally {
            appContext.stopService(Intent(appContext, Fido2TransportService::class.java))
            unloadKoinModules(testModule)
        }
    }

    private fun awaitPrivate(file: File, initialLength: Long, expected: String) {
        val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(TIMEOUT_SECONDS)
        while (System.nanoTime() < deadline) {
            if (readAppended(file, initialLength).contains(expected)) return
            Thread.sleep(POLL_INTERVAL_MILLIS)
        }
        error("Expected fixed service diagnostic was absent from private output: $expected")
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
        const val METHOD_RETRY_FAILURES = "retryFailures"
        const val METHOD_STOP_DISCONNECT_FAILURE = "stopDisconnectFailure"
        const val EXTRA_MARKER = "syntheticMarker"
        const val EXTRA_TARGET_DEBUGGABLE = "targetDebuggable"
        const val EXTRA_TARGET_PID = "targetPid"
        const val EXTRA_INITIAL_LOG_LENGTH = "initialLogLength"
        const val EXTRA_EXPECTED_MESSAGES = "expectedMessages"
        const val CONNECT_FAILURE_MESSAGE = "Transport connect failed"
        const val RETRY_CLEANUP_FAILURE_MESSAGE = "Transport cleanup before retry failed"
        const val RETRY_FAILURE_MESSAGE = "Transport retry failed"
        const val DISCONNECT_FAILURE_MESSAGE = "Transport disconnect failed"
        const val ACTIVE_MESSAGE = "FIDO2 transport is active — service running in foreground"
        private const val TIMEOUT_SECONDS = 10L
        private const val POLL_INTERVAL_MILLIS = 50L
    }
}
