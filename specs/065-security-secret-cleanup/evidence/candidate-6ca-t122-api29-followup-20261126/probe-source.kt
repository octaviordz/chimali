package com.chimali.security

import android.content.pm.ApplicationInfo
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
import java.util.concurrent.CopyOnWriteArrayList
import kotlinx.coroutines.flow.emptyFlow
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Drives the real ViewModel delete-failure branch with a synthetic repository. */
@RunWith(AndroidJUnit4::class)
class CredentialManagementViewModelDeleteFailureReleaseT122ProbeTest {
    @Test
    fun deleteFailureUsesFixedConfiguredDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = requireNotNull(InstrumentationRegistry.getArguments().getString("syntheticMarker"))
        require(marker.matches(Regex("SEC065_[A-Z0-9_]{12,64}")))
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val repositoryCalls = CopyOnWriteArrayList<String>()
        val repository = syntheticRepository(marker, repositoryCalls)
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

            assertEquals("Single-delete must reach its fixed state; calls=$repositoryCalls state=${viewModel.state.value}", "Failed to delete credential", viewModel.state.value.error)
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
            assertEquals("Delete-all must invoke repository and reach fixed state; calls=$repositoryCalls state=${viewModel.state.value}", "Failed to delete all credentials", viewModel.state.value.error)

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
            assertFalse("The synthetic DomainError message is absent from app-process Logcat", ownLogcat.contains(marker))
            assertEquals("Single-delete, delete-all and pending-removal each reach the repository", 3, repositoryCalls.size)
            assertTrue("First repository call is single-delete: $repositoryCalls", repositoryCalls[0].startsWith("deleteCredential"))
            assertTrue("Second repository call is delete-all: $repositoryCalls", repositoryCalls[1].startsWith("deleteAllCredentials"))
            assertTrue("Third repository call is pending-removal commit: $repositoryCalls", repositoryCalls[2].startsWith("deleteCredential"))
        } finally {
            viewModelStore.clear()
        }
    }

    private fun syntheticRepository(marker: String, calls: MutableList<String>): CredentialRepository =
        Proxy.newProxyInstance(
            CredentialRepository::class.java.classLoader,
            arrayOf(CredentialRepository::class.java),
        ) { proxy, method, args ->
            when {
                method.name == "getPagedCredentials" -> Outcome.Success(emptyList<PasskeyCredential>())
                method.name.startsWith("deleteCredential") -> {
                    calls += method.name
                    Outcome.Error(DomainError.UnknownError("synthetic delete error: $marker"))
                }
                method.name.startsWith("deleteAllCredentials") -> {
                    calls += method.name
                    Outcome.Error(DomainError.UnknownError("synthetic delete-all error: $marker"))
                }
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
