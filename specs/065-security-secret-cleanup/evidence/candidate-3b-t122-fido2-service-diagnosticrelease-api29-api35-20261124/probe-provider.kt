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
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import org.koin.core.context.loadKoinModules
import org.koin.core.context.unloadKoinModules
import org.koin.dsl.module

/** DiagnosticRelease-only same-DEX seam for exercising service paths after target R8 mapping. */
@Keep
class T122TransportServiceDiagnosticProbeProvider : ContentProvider() {
    private class FailingTransport(private val marker: String) : Fido2Transport {
        private val mutableState = MutableStateFlow<Fido2ConnectionState>(Fido2ConnectionState.Idle)
        override val connectionState: StateFlow<Fido2ConnectionState> = mutableState.asStateFlow()
        val connectCalled = CountDownLatch(1)

        override suspend fun connect(): Result<Unit> {
            connectCalled.countDown()
            return Result.failure(IllegalStateException("password=$marker"))
        }

        override suspend fun connectDevice(macAddress: String): Result<Unit> =
            Result.failure(UnsupportedOperationException("not used"))

        override suspend fun disconnect(): Result<Unit> = Result.success(Unit)
    }

    override fun onCreate(): Boolean = true

    override fun call(
        method: String,
        arg: String?,
        extras: Bundle?,
    ): Bundle {
        require(method == METHOD_START_CONNECT_FAILURE)
        val appContext = requireNotNull(context).applicationContext
        val marker = requireNotNull(extras?.getString(EXTRA_MARKER))
        require(marker.matches(Regex("SEC065_T122_[A-Z0-9_]{12,64}")))
        val logFile = appContext.filesDir.resolve("logs/fido2_crash_log.txt")
        val initialLength = if (logFile.exists()) logFile.length() else 0L
        val transport = FailingTransport(marker)
        val testModule = module { single<Fido2Transport> { transport } }
        loadKoinModules(testModule)
        try {
            appContext.startForegroundService(Fido2TransportService.startIntent(appContext))
            check(transport.connectCalled.await(TIMEOUT_SECONDS, TimeUnit.SECONDS)) {
                "The service did not invoke the probe transport"
            }
            val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(TIMEOUT_SECONDS)
            var appended = readAppended(logFile, initialLength)
            while (!appended.contains(CONNECT_FAILURE_MESSAGE) && System.nanoTime() < deadline) {
                Thread.sleep(POLL_INTERVAL_MILLIS)
                appended = readAppended(logFile, initialLength)
            }
            check(appended.contains(CONNECT_FAILURE_MESSAGE)) { "Fixed service diagnostic was absent from private output" }
            check(!appended.contains(marker) && !appended.contains("password=")) {
                "Synthetic exception content reached private output"
            }
            return Bundle().apply {
                putBoolean(EXTRA_TARGET_DEBUGGABLE, appContext.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
                putInt(EXTRA_TARGET_PID, Process.myPid())
                putLong(EXTRA_INITIAL_LOG_LENGTH, initialLength)
            }
        } finally {
            appContext.stopService(Intent(appContext, Fido2TransportService::class.java))
            unloadKoinModules(testModule)
        }
    }

    override fun query(
        uri: Uri,
        projection: Array<out String>?,
        selection: String?,
        selectionArgs: Array<out String>?,
        sortOrder: String?,
    ): Cursor? = null

    override fun getType(uri: Uri): String? = null

    override fun insert(uri: Uri, values: ContentValues?): Uri? = null

    override fun delete(uri: Uri, selection: String?, selectionArgs: Array<out String>?): Int = 0

    override fun update(
        uri: Uri,
        values: ContentValues?,
        selection: String?,
        selectionArgs: Array<out String>?,
    ): Int = 0

    private fun readAppended(file: File, initialLength: Long): String {
        if (!file.exists()) return ""
        return RandomAccessFile(file, "r").use { handle ->
            val offset = if (handle.length() < initialLength) 0L else initialLength
            handle.seek(offset)
            ByteArray((handle.length() - offset).toInt()).also(handle::readFully).decodeToString()
        }
    }

    companion object {
        const val METHOD_START_CONNECT_FAILURE = "startConnectFailure"
        const val EXTRA_MARKER = "syntheticMarker"
        const val EXTRA_TARGET_DEBUGGABLE = "targetDebuggable"
        const val EXTRA_TARGET_PID = "targetPid"
        const val EXTRA_INITIAL_LOG_LENGTH = "initialLogLength"
        const val CONNECT_FAILURE_MESSAGE = "Transport connect failed"
        private const val TIMEOUT_SECONDS = 10L
        private const val POLL_INTERVAL_MILLIS = 50L
    }
}
