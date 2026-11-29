package com.chimali.fido2.service

import android.Manifest
import android.os.Build
import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.data.transport.Fido2ConnectionState
import com.chimali.fido2.data.transport.Fido2Transport
import java.io.File
import java.io.RandomAccessFile
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.koin.core.context.loadKoinModules
import org.koin.core.context.unloadKoinModules
import org.koin.dsl.module

@RunWith(AndroidJUnit4::class)
class T122TransportServiceConnectFailureConfiguredProbeTest {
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

    @Test
    fun serviceConnectFailureUsesConfiguredSanitizedDestinations() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_SERVICE_CONNECT_FAILURE_MARKER_20261124"
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            instrumentation.uiAutomation.grantRuntimePermission(context.packageName, Manifest.permission.BLUETOOTH_CONNECT)
            instrumentation.uiAutomation.grantRuntimePermission(context.packageName, Manifest.permission.POST_NOTIFICATIONS)
        }

        Fido2Initializer.init(context)
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startLength = if (logFile.exists()) logFile.length() else 0L
        val transport = FailingTransport(marker)
        val testModule = module { single<Fido2Transport> { transport } }
        loadKoinModules(testModule)
        try {
            context.startForegroundService(Fido2TransportService.startIntent(context))
            assertTrue("service did not invoke the selected transport", transport.connectCalled.await(10, TimeUnit.SECONDS))

            val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(10)
            var appended = readAppended(logFile, startLength)
            while (!appended.contains("Transport connect failed") && System.nanoTime() < deadline) {
                Thread.sleep(50)
                appended = readAppended(logFile, startLength)
            }
            assertTrue("fixed connect-failure record was absent from the configured private log", appended.contains("Transport connect failed"))
            assertFalse("exception marker reached the configured private log", appended.contains(marker))
            assertFalse("exception message reached the configured private log", appended.contains("password="))
            val sanitizedPrivateExcerpt =
                appended.lineSequence().filter { it.contains("Transport connect failed") }.joinToString("\n")
            Log.i("T122ProbeEvidence", "private-writer: $sanitizedPrivateExcerpt")

            val pid = Process.myPid()
            val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=$pid -v brief")
            val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
            assertTrue("fixed connect-failure record was absent from process Logcat", logcat.contains("Transport connect failed"))
            assertFalse("exception marker reached process Logcat", logcat.contains(marker))
            assertFalse("exception message reached process Logcat", logcat.contains("password="))
            val sanitizedLogcatExcerpt = logcat.lineSequence().filter { it.contains("Transport connect failed") }.joinToString("\n")
            Log.i("T122ProbeEvidence", "product-logcat: $sanitizedLogcatExcerpt")
        } finally {
            runCatching { context.startService(Fido2TransportService.stopIntent(context)) }
            unloadKoinModules(testModule)
            Logger.setLogWriters(emptyList())
        }
    }

    private fun readAppended(file: File, originalLength: Long): String {
        if (!file.exists()) return ""
        return RandomAccessFile(file, "r").use { handle ->
            val offset = if (handle.length() < originalLength) 0L else originalLength
            handle.seek(offset)
            ByteArray((handle.length() - offset).toInt()).also(handle::readFully).decodeToString()
        }
    }
}
