package com.chimali.security

import android.os.ParcelFileDescriptor
import androidx.lifecycle.ViewModelStore
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.fido2.domain.model.PasskeyCredential
import com.chimali.fido2.domain.repository.CredentialRepository
import com.chimali.fido2.domain.usecase.DeleteAllCredentialsUseCase
import com.chimali.fido2.domain.usecase.DeleteCredentialUseCase
import com.chimali.fido2.domain.usecase.GetAllCredentialsUseCase
import com.chimali.fido2.domain.usecase.SearchCredentialsUseCase
import com.chimali.fido2.presentation.management.CredentialManagementIntent
import com.chimali.fido2.presentation.management.CredentialManagementViewModel
import java.io.File
import java.io.RandomAccessFile
import java.lang.reflect.Proxy
import kotlinx.coroutines.flow.emptyFlow
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Drives the real ViewModel delete-failure branch with a synthetic repository. */
@RunWith(AndroidJUnit4::class)
class CredentialManagementViewModelDeleteFailureConfiguredT122ProbeTest {
    @Test
    fun deleteFailureUsesFixedConfiguredDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = requireNotNull(InstrumentationRegistry.getArguments().getString("syntheticMarker"))
        require(marker.matches(Regex("SEC065_[A-Z0-9_]{12,64}")))
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val repository = syntheticRepository(marker)
        val viewModelStore = ViewModelStore()
        try {
            val viewModel =
                CredentialManagementViewModel(
                    GetAllCredentialsUseCase(repository),
                    SearchCredentialsUseCase(repository),
                    DeleteCredentialUseCase(repository),
                    DeleteAllCredentialsUseCase(repository),
                )
            viewModelStore.put("t122-view-model-delete", viewModel)
            val id = CredentialId.fromEncoded("QUJDREVGR0hJSktMTU5PUFFSU1RVVldY")
            viewModel.onIntent(CredentialManagementIntent.ConfirmDelete(id))

            var deadline = System.currentTimeMillis() + 10_000L
            var appended = logFile.readFrom(start)
            while (
                (viewModel.state.value.error != "Failed to delete credential" ||
                    !appended.contains("Credential deletion failed")) &&
                System.currentTimeMillis() < deadline
            ) {
                Thread.sleep(50L)
                appended = logFile.readFrom(start)
            }

            assertEquals("The ViewModel exposes only its fixed error", "Failed to delete credential", viewModel.state.value.error)
            assertTrue("Configured private writer records the fixed delete-failure diagnostic", appended.contains("Credential deletion failed"))
            assertFalse("The synthetic DomainError message is absent from private output", appended.contains(marker))

            viewModel.onIntent(CredentialManagementIntent.ConfirmDeleteAll)
            deadline = System.currentTimeMillis() + 10_000L
            while (
                (viewModel.state.value.error != "Failed to delete all credentials" ||
                    !logFile.readFrom(start).contains("Failed to delete all credentials")) &&
                System.currentTimeMillis() < deadline
            ) {
                Thread.sleep(50L)
            }
            assertEquals("Delete-all state uses its fixed error", "Failed to delete all credentials", viewModel.state.value.error)

            viewModel.onIntent(CredentialManagementIntent.CommitDelete(id))
            deadline = System.currentTimeMillis() + 10_000L
            appended = logFile.readFrom(start)
            while (!appended.contains("Credential removal commit failed") && System.currentTimeMillis() < deadline) {
                Thread.sleep(50L)
                appended = logFile.readFrom(start)
            }
            assertTrue("Pending-removal commit failure reaches the private writer", appended.contains("Credential removal commit failed"))
            assertTrue("Delete-all failure reaches the private writer", appended.contains("Failed to delete all credentials"))
            assertFalse("Synthetic repository error is absent from private output", appended.contains(marker))
            val ownLogcat = instrumentation.readOwnProcessLogcat()
            assertTrue("Configured Logcat records the fixed delete-failure diagnostic", ownLogcat.contains("Credential deletion failed"))
            assertTrue("Configured Logcat records the fixed delete-all diagnostic", ownLogcat.contains("Failed to delete all credentials"))
            assertTrue("Configured Logcat records the fixed pending-removal diagnostic", ownLogcat.contains("Credential removal commit failed"))
            assertFalse("The synthetic DomainError message is absent from app-process Logcat", ownLogcat.contains(marker))
        } finally {
            viewModelStore.clear()
        }
    }

    private fun syntheticRepository(marker: String): CredentialRepository =
        Proxy.newProxyInstance(
            CredentialRepository::class.java.classLoader,
            arrayOf(CredentialRepository::class.java),
        ) { proxy, method, args ->
            when {
                method.name == "getPagedCredentials" -> Outcome.Success(emptyList<PasskeyCredential>())
                method.name.startsWith("deleteCredential") ->
                    Outcome.Error(DomainError.UnknownError("synthetic delete error: $marker"))
                method.name.startsWith("deleteAllCredentials") ->
                    Outcome.Error(DomainError.UnknownError("synthetic delete-all error: $marker"))
                method.name == "searchCredentials" -> emptyFlow<PasskeyCredential>()
                method.name == "toString" -> "SyntheticT122CredentialRepository"
                method.name == "hashCode" -> System.identityHashCode(proxy)
                method.name == "equals" -> proxy === args?.firstOrNull()
                else -> error("Unexpected repository method in this probe: ${method.name}")
            }
        } as CredentialRepository

    private fun android.app.Instrumentation.readOwnProcessLogcat(): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d --pid=${android.os.Process.myPid()} -t 500 -v brief")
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
