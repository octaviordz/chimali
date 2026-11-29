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
import java.util.concurrent.atomic.AtomicInteger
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
class T122TransportServiceRetryFailureConfiguredProbeTest {
    private class FailingTransport(private val marker: String) : Fido2Transport {
        private val mutableState = MutableStateFlow<Fido2ConnectionState>(Fido2ConnectionState.Idle)
        override val connectionState: StateFlow<Fido2ConnectionState> = mutableState.asStateFlow()
        private val connectCount = AtomicInteger()
        val firstConnect = CountDownLatch(1)
        val retryConnect = CountDownLatch(1)
        val retryDisconnect = CountDownLatch(1)

        override suspend fun connect(): Result<Unit> {
            if (connectCount.incrementAndGet() == 1) firstConnect.countDown() else retryConnect.countDown()
            return Result.failure(IllegalStateException("password=$marker"))
        }

        override suspend fun connectDevice(macAddress: String): Result<Unit> =
            Result.failure(UnsupportedOperationException("not used"))

        override suspend fun disconnect(): Result<Unit> {
            retryDisconnect.countDown()
            return Result.failure(IllegalStateException("password=$marker"))
        }
    }

    @Test
    fun retryCleanupAndReconnectFailuresUseConfiguredSanitizedDestinations() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_SERVICE_RETRY_FAILURE_MARKER_20261124"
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
            assertTrue("initial service connect was not attempted", transport.firstConnect.await(10, TimeUnit.SECONDS))
            assertTrue("initial fixed connect-failure diagnostic was absent", awaitLog(logFile, startLength, "Transport connect failed"))

            context.startService(Fido2TransportService.retryIntent(context))
            assertTrue("retry cleanup disconnect was not attempted", transport.retryDisconnect.await(10, TimeUnit.SECONDS))
            assertTrue("retry reconnect was not attempted", transport.retryConnect.await(10, TimeUnit.SECONDS))
            val expected = listOf("Transport connect failed", "Transport cleanup before retry failed", "Transport retry failed")
            val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(10)
            var appended = readAppended(logFile, startLength)
            while (!expected.all(appended::contains) && System.nanoTime() < deadline) {
                Thread.sleep(50)
                appended = readAppended(logFile, startLength)
            }
            for (message in expected) assertTrue("fixed diagnostic missing from private file: $message", appended.contains(message))
            assertFalse("synthetic marker reached configured private output", appended.contains(marker))
            assertFalse("synthetic exception text reached configured private output", appended.contains("password="))
            Log.i("T122ProbeEvidence", "private-writer: ${appended.lineSequence().filter { line -> expected.any(line::contains) }.joinToString(" | ")}")

            val pid = Process.myPid()
            val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=$pid -v brief")
            val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
            for (message in expected) assertTrue("fixed diagnostic missing from process Logcat: $message", logcat.contains(message))
            assertFalse("synthetic marker reached process Logcat", logcat.contains(marker))
            assertFalse("synthetic exception text reached process Logcat", logcat.contains("password="))
            Log.i("T122ProbeEvidence", "product-logcat: ${logcat.lineSequence().filter { line -> expected.any(line::contains) }.joinToString(" | ")}")
        } finally {
            runCatching { context.startService(Fido2TransportService.stopIntent(context)) }
            unloadKoinModules(testModule)
            Logger.setLogWriters(emptyList())
        }
    }

    private fun awaitLog(file: File, startLength: Long, text: String): Boolean {
        val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(10)
        while (System.nanoTime() < deadline) {
            if (readAppended(file, startLength).contains(text)) return true
            Thread.sleep(50)
        }
        return false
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
