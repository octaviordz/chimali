package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import app.cash.sqldelight.driver.android.AndroidSqliteDriver
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.fido2.data.database.Fido2Database
import com.chimali.fido2.data.repository.PairedDeviceRepositoryImpl
import com.chimali.fido2.domain.model.PairedDevice
import java.io.File
import java.io.RandomAccessFile
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class PairedDeviceRepositoryDiagnosticT122ProbeTest {
    @Test
    fun pairedDeviceSqlFailuresUseFixedConfiguredDiagnostics() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val addressMarker = "SEC065_SYNTHETIC_DEVICE_ADDRESS_T122"
        val sensitiveMarkers = listOf(addressMarker, "SEC065_SYNTHETIC_DEVICE_NAME_T122", "SEC065_SYNTHETIC_DEVICE_ALIAS_T122")
        val fixedMessages = listOf(
            "Failed to save paired device",
            "Failed to update paired device alias",
            "Failed to delete paired device",
        )
        val beforeLogcat = instrumentation.readProcessLogcat()
        val beforeCounts = fixedMessages.map { message -> beforeLogcat.lineSequence().count { it.contains(message) } }
        val driver = AndroidSqliteDriver(Fido2Database.Schema, context, null)
        try {
            val database = Fido2Database(driver)
            driver.execute(null, "DROP TABLE paired_device", 0)
            val repository = PairedDeviceRepositoryImpl(database)
            val device = PairedDevice(addressMarker, "SEC065_SYNTHETIC_DEVICE_NAME_T122", 1, "SEC065_SYNTHETIC_DEVICE_ALIAS_T122", 2L, 1L)

            val save = repository.saveDevice(device)
            val update = repository.updateAlias(addressMarker, "synthetic-alias")
            val delete = repository.deleteDevice(addressMarker)

            assertTrue(save is Outcome.Error && save.error is DomainError.DatabaseError)
            assertTrue(update is Outcome.Error && update.error is DomainError.DatabaseError)
            assertTrue(delete is Outcome.Error && delete.error is DomainError.DatabaseError)
            var appended = logFile.readFrom(start)
            val deadline = System.currentTimeMillis() + 3_000
            while (fixedMessages.any { !appended.contains(it) } && System.currentTimeMillis() < deadline) {
                Thread.sleep(50)
                appended = logFile.readFrom(start)
            }
            fixedMessages.forEach { assertTrue("Private writer records $it", appended.contains(it)) }
            sensitiveMarkers.forEach { marker ->
                assertFalse("Private writer omits synthetic device data", appended.contains(marker))
            }

            val logcat = instrumentation.readProcessLogcat()
            fixedMessages.forEachIndexed { index, message ->
                val afterCount = logcat.lineSequence().count { it.contains(message) }
                assertTrue("Logcat receives new fixed diagnostic: $message", afterCount > beforeCounts[index])
            }
            sensitiveMarkers.forEach { marker ->
                assertFalse("Logcat omits synthetic device data", logcat.contains(marker))
            }
            println("T122_PRIVATE_WRITER_FILTERED_BEGIN")
            appended.lineSequence().filter { line -> fixedMessages.any(line::contains) }.forEach(::println)
            println("T122_PRIVATE_WRITER_FILTERED_END")
            println("T122_LOGCAT_FILTERED_BEGIN")
            logcat.lineSequence().filter { line -> fixedMessages.any(line::contains) }.forEach(::println)
            println("T122_LOGCAT_FILTERED_END")
            assertTrue("The test ran in the isolated diagnostic target", context.packageName.contains("diagnosticdebug"))
        } finally {
            driver.close()
        }
    }

    private fun android.app.Instrumentation.readProcessLogcat(): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return RandomAccessFile(this, "r").use { file ->
            file.seek(offset)
            ByteArray((file.length() - offset).toInt()).also(file::readFully).decodeToString()
        }
    }
}
