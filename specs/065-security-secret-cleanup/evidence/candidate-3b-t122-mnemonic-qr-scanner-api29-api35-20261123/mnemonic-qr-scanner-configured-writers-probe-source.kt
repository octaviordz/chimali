package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import java.io.RandomAccessFile
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class MnemonicQrScannerDiagnosticT122ProbeTest {
    @Test
    fun cameraBindAndReleaseFailuresUseFixedConfiguredDiagnostics() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val marker = "SEC065_SYNTHETIC_CAMERA_EXCEPTION_T122"
        val messageBefore = "Camera bind failed"
        val messageAfter = "Failed to unbind camera on release"
        val fixedLinesBefore = instrumentation.readProcessLogcat().lineSequence().count {
            it.contains(messageBefore) || it.contains(messageAfter)
        }
        val owner = Class.forName("com.chimali.fido2.presentation.ui.MnemonicQrScannerKt")
        val bindFailure = owner.getDeclaredMethod(
            "reportMnemonicCameraBindFailure",
            Exception::class.java,
            kotlin.jvm.functions.Function1::class.java,
        )
        val releaseFailure = owner.getDeclaredMethod("logMnemonicCameraReleaseFailure", Exception::class.java)
        bindFailure.isAccessible = true
        releaseFailure.isAccessible = true
        var callbackError: String? = null

        bindFailure.invoke(null, IllegalStateException(marker), { error: String -> callbackError = error })
        releaseFailure.invoke(null, IllegalStateException(marker))

        assertEquals("Camera error", callbackError)
        var appended = logFile.readFrom(start)
        val deadline = System.currentTimeMillis() + 3_000
        while ((!appended.contains(messageBefore) || !appended.contains(messageAfter)) && System.currentTimeMillis() < deadline) {
            Thread.sleep(50)
            appended = logFile.readFrom(start)
        }
        assertTrue("Configured private writer records the fixed bind diagnostic", appended.contains(messageBefore))
        assertTrue("Configured private writer records the fixed release diagnostic", appended.contains(messageAfter))
        assertFalse("Private diagnostics omit the synthetic exception marker", appended.contains(marker))

        val logcat = instrumentation.readProcessLogcat()
        assertTrue("Both events add fixed process Logcat records", logcat.lineSequence().count {
            it.contains(messageBefore) || it.contains(messageAfter)
        } >= fixedLinesBefore + 2)
        assertTrue("Logcat contains the fixed bind diagnostic", logcat.contains(messageBefore))
        assertTrue("Logcat contains the fixed release diagnostic", logcat.contains(messageAfter))
        assertFalse("Logcat omits the synthetic exception marker", logcat.contains(marker))
        assertTrue("The test ran in the isolated diagnostic target", context.packageName.contains("diagnosticdebug"))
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
