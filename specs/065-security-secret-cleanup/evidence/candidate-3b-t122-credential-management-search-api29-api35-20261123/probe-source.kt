package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.lifecycle.ViewModelStore
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.result.Outcome
import com.chimali.fido2.domain.usecase.DeleteAllCredentialsUseCase
import com.chimali.fido2.domain.usecase.DeleteCredentialUseCase
import com.chimali.fido2.domain.usecase.GetAllCredentialsUseCase
import com.chimali.fido2.domain.usecase.SearchCredentialsUseCase
import com.chimali.fido2.presentation.management.CredentialManagementIntent
import com.chimali.fido2.presentation.management.CredentialManagementViewModel
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import java.io.File
import java.io.RandomAccessFile
import java.io.IOException
import kotlinx.coroutines.delay
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class CredentialManagementViewModelConfiguredT122ProbeTest {
    @Test
    fun searchFailureDiagnosticOmitsSyntheticQueryMarker() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_SYNTHETIC_MANAGEMENT_QUERY_T122"
        val fixedMessage = "Credential search failed"
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val getAll = mockk<GetAllCredentialsUseCase>()
        val search = mockk<SearchCredentialsUseCase>()
        val delete = mockk<DeleteCredentialUseCase>(relaxed = true)
        val deleteAll = mockk<DeleteAllCredentialsUseCase>(relaxed = true)
        coEvery { getAll(any(), any()) } returns Outcome.Success(emptyList())
        every { search(any()) } returns kotlinx.coroutines.flow.flow { throw IOException(marker) }
        val beforeLogcat = instrumentation.readProcessLogcat()
        val beforeCount = beforeLogcat.lineSequence().count { it.contains(fixedMessage) }
        val viewModel = CredentialManagementViewModel(getAll, search, delete, deleteAll)
        val store = ViewModelStore()
        try {
            store.put("t122", viewModel)
            delay(400)
            viewModel.onIntent(CredentialManagementIntent.UpdateSearchQuery(marker))
            val deadline = System.currentTimeMillis() + 3_000
            while (viewModel.state.value.error != fixedMessage && System.currentTimeMillis() < deadline) {
                delay(25)
            }
            assertEquals(fixedMessage, viewModel.state.value.error)
            var appended = logFile.readFrom(start)
            while (!appended.contains(fixedMessage) && System.currentTimeMillis() < deadline) {
                delay(25)
                appended = logFile.readFrom(start)
            }
            assertTrue("Private writer contains the fixed search failure", appended.contains(fixedMessage))
            assertFalse("Private writer omits the synthetic query marker", appended.contains(marker))
            val logcat = instrumentation.readProcessLogcat()
            assertTrue(
                "Logcat receives the fixed diagnostic",
                logcat.lineSequence().count { it.contains(fixedMessage) } > beforeCount,
            )
            assertFalse("Logcat omits the synthetic query marker", logcat.contains(marker))
        } finally {
            store.clear()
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
