package com.chimali.security

import android.content.Context
import android.content.ContextWrapper
import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.security.api.HdkKeyPair
import com.chimali.core.security.api.ImportMnemonicResult
import com.chimali.core.security.api.MasterSeedOwnerKind
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.fido2.presentation.viewmodel.DevToolsIntent
import com.chimali.fido2.presentation.viewmodel.DevToolsViewModel
import java.io.File
import java.io.RandomAccessFile
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class DevToolsBiometricDiagnosticT122ProbeTest {
    @Test
    fun biometricErrorUsesConfiguredPrivateAndLogcatWritersWithoutPlatformValues() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val message = "SEC065_SYNTHETIC_BIOMETRIC_MESSAGE_T122"
        val code = 2718
        val fixedLineCountBefore =
            instrumentation
                .readProcessLogcat()
                .lineSequence()
                .count { it.contains("Biometric error received") }

        val viewModel = DevToolsViewModel(NoOpMasterSeedProvider)
        viewModel.onIntent(DevToolsIntent.BiometricError(errorCode = code, message = message))

        assertEquals("The UI may display the platform-provided message", message, viewModel.state.value.error)
        val deadline = System.currentTimeMillis() + 3_000
        var appended = logFile.readFrom(start)
        while (!appended.contains("Biometric error received") && System.currentTimeMillis() < deadline) {
            Thread.sleep(50)
            appended = logFile.readFrom(start)
        }
        assertTrue("The initialized private writer receives the fixed diagnostic", appended.contains("Biometric error received"))
        assertFalse("Private diagnostic omits platform code", appended.contains(code.toString()))
        assertFalse("Private diagnostic omits platform message", appended.contains(message))

        val logcatAfter = instrumentation.readProcessLogcat()
        assertTrue("The configured Logcat writer receives the fixed diagnostic", logcatAfter.contains("Biometric error received"))
        assertTrue(
            "This event adds a fixed diagnostic to the process Logcat",
            logcatAfter.lineSequence().count { it.contains("Biometric error received") } > fixedLineCountBefore,
        )
        assertFalse("Logcat omits platform code", logcatAfter.contains(code.toString()))
        assertFalse("Logcat omits platform message", logcatAfter.contains(message))
        assertTrue("The test ran in the isolated diagnostic target", context.packageName.contains("diagnosticdebug"))
        println("T122_CONFIGURED_LOGCAT_EXCERPT_BEGIN")
        logcatAfter.lineSequence().filter { it.contains("Biometric error received") }.forEach(::println)
        println("T122_CONFIGURED_LOGCAT_EXCERPT_END; synthetic_code_absent=true; synthetic_message_absent=true")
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

    private object NoOpMasterSeedProvider : MasterSeedProvider {
        override suspend fun <T> withSessionOwner(
            initialize: Boolean,
            ownerKind: MasterSeedOwnerKind,
            operation: suspend (generation: Long) -> T,
        ): T = operation(1L)

        override fun cancelSessionOwners(ownerKind: MasterSeedOwnerKind) = Unit
        override fun sessionGeneration(): Long = 1L
        override fun isSessionGenerationCurrent(generation: Long): Boolean = true
        override fun clearSession() = Unit
        override suspend fun getMasterSeed(): ByteArray? = null
        override suspend fun getDeviceKeyPair(): HdkKeyPair? = null
        override suspend fun getMnemonic(): CharArray? = null
        override suspend fun importMnemonic(mnemonic: CharArray): ImportMnemonicResult = ImportMnemonicResult.Created
    }
}
