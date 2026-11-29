package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.database.EncryptedDriverFactory
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.koin.core.context.GlobalContext
import java.io.RandomAccessFile

@RunWith(AndroidJUnit4::class)
class EncryptedDriverFactoryReleaseDestinationT122ProbeTest {
    @Test
    fun syntheticIntegrityFailureUsesPrivateWriterAndOmitsDatabaseMarker() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val pid = Process.myPid().toString()
        val expected = "Database integrity check failed"
        val before = readLogcat(instrumentation).lineSequence().count { it.contains(" $pid ") && it.contains(expected) }
        val runId = SystemClock.elapsedRealtime()
        val marker = "synthetic-t122-database-path-$runId"
        val databaseName = "sec065_t122_$runId.db"
        val databaseFile = context.getDatabasePath(databaseName)
        assertTrue("Synthetic database parent directory must be creatable", databaseFile.parentFile?.mkdirs() == true || databaseFile.parentFile?.isDirectory == true)
        databaseFile.writeText(marker)
        try {
            val factory = GlobalContext.get().get<EncryptedDriverFactory>()
            assertFalse("Synthetic isolated integrity check must fail closed", factory.verifyIntegrity(databaseName))

            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var appended = readAppended(logFile, startingLength)
            while (!appended.contains(expected) && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                appended = readAppended(logFile, startingLength)
            }
            assertTrue("Fixed integrity warning should reach app-private output", appended.contains(expected))
            assertFalse("Synthetic database marker must not reach app-private diagnostics", appended.contains(marker))
            assertFalse("Synthetic database marker must not reach process Logcat", readLogcat(instrumentation).contains(marker))
            val afterLogcat = readLogcat(instrumentation)
            val after = afterLogcat.lineSequence().count { it.contains(" $pid ") && it.contains(expected) }
            assertEquals("Release diagnostics must stay out of process Logcat", before, after)
            Log.i("T122_SEC065", "PRIVATE_FILE integrity_warning_present=true database_marker_absent=true app_logcat_message_delta=0")
        } finally {
            listOf(databaseFile, java.io.File("${databaseFile.path}-wal"), java.io.File("${databaseFile.path}-shm"), java.io.File("${databaseFile.path}-journal"))
                .forEach { it.delete() }
        }
    }

    private fun readAppended(file: java.io.File, startingLength: Long): String {
        if (!file.exists()) return ""
        val offset = if (file.length() < startingLength) 0L else startingLength
        return RandomAccessFile(file, "r").use { input ->
            input.seek(offset)
            ByteArray(input.length().toInt() - offset.toInt()).also(input::readFully).decodeToString()
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}
