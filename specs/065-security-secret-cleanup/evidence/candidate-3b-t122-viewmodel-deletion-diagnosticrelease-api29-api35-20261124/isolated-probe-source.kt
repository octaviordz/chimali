package com.chimali.security

import android.content.pm.ApplicationInfo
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

@RunWith(AndroidJUnit4::class)
class CredentialManagementDeleteAllIsolatedT122ProbeTest {
    @Test
    fun singleDeleteFailureWritesFixedDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = requireNotNull(InstrumentationRegistry.getArguments().getString("syntheticMarker"))
        require(marker.matches(Regex("SEC065_[A-Z0-9_]{12,64}")))
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)

        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val repository = syntheticRepository(marker, CopyOnWriteArrayList())
        val store = ViewModelStore()
        try {
            val viewModel = CredentialManagementViewModel(
                GetAllCredentialsUseCase(repository),
                SearchCredentialsUseCase(repository),
                DeleteCredentialUseCase(repository),
                DeleteAllCredentialsUseCase(repository),
            )
            store.put("t122-single-delete-isolated", viewModel)
            val id = CredentialId.fromEncoded("QUJDREVGR0hJSktMTU5PUFFSU1RVVldY")
            viewModel.onIntent(CredentialManagementIntent.ConfirmDelete(id))

            val deadline = System.currentTimeMillis() + 10_000L
            while (!logFile.readFrom(start).contains("Credential deletion failed") && System.currentTimeMillis() < deadline) {
                Thread.sleep(50L)
            }
            val appended = logFile.readFrom(start)
            assertEquals("Single-delete state uses its fixed error", "Failed to delete credential", viewModel.state.value.error)
            assertTrue("Configured private writer records fixed single-delete diagnostic", appended.contains("Credential deletion failed"))
            assertFalse("Synthetic DomainError message is absent from private output", appended.contains(marker))
        } finally {
            store.clear()
        }
    }

    @Test
    fun pendingRemovalCommitFailureWritesFixedDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = requireNotNull(InstrumentationRegistry.getArguments().getString("syntheticMarker"))
        require(marker.matches(Regex("SEC065_[A-Z0-9_]{12,64}")))
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)

        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val repository = syntheticRepository(marker, CopyOnWriteArrayList())
        val store = ViewModelStore()
        try {
            val viewModel = CredentialManagementViewModel(
                GetAllCredentialsUseCase(repository),
                SearchCredentialsUseCase(repository),
                DeleteCredentialUseCase(repository),
                DeleteAllCredentialsUseCase(repository),
            )
            store.put("t122-pending-commit-isolated", viewModel)
            val id = CredentialId.fromEncoded("QUJDREVGR0hJSktMTU5PUFFSU1RVVldY")
            viewModel.onIntent(CredentialManagementIntent.CommitDelete(id))

            val deadline = System.currentTimeMillis() + 10_000L
            while (!logFile.readFrom(start).contains("Credential removal commit failed") && System.currentTimeMillis() < deadline) {
                Thread.sleep(50L)
            }
            val appended = logFile.readFrom(start)
            assertTrue("Configured private writer records fixed commit-failure diagnostic", appended.contains("Credential removal commit failed"))
            assertFalse("Synthetic DomainError message is absent from private output", appended.contains(marker))
        } finally {
            store.clear()
        }
    }

    @Test
    fun deleteAllFailureInvokesRepositoryAndWritesFixedDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = requireNotNull(InstrumentationRegistry.getArguments().getString("syntheticMarker"))
        require(marker.matches(Regex("SEC065_[A-Z0-9_]{12,64}")))
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)

        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val repositoryCalls = CopyOnWriteArrayList<String>()
        val repository = syntheticRepository(marker, repositoryCalls)
        val store = ViewModelStore()
        try {
            val viewModel = CredentialManagementViewModel(
                GetAllCredentialsUseCase(repository),
                SearchCredentialsUseCase(repository),
                DeleteCredentialUseCase(repository),
                DeleteAllCredentialsUseCase(repository),
            )
            store.put("t122-delete-all-isolated", viewModel)
            viewModel.onIntent(CredentialManagementIntent.ConfirmDeleteAll)

            val deadline = System.currentTimeMillis() + 10_000L
            while (
                (viewModel.state.value.error != "Failed to delete all credentials" ||
                    !logFile.readFrom(start).contains("Failed to delete all credentials")) &&
                System.currentTimeMillis() < deadline
            ) {
                Thread.sleep(50L)
            }
            val appended = logFile.readFrom(start)
            assertEquals("Delete-all repository method was invoked exactly once", listOf("deleteAllCredentials"), repositoryCalls.toList())
            assertEquals("Delete-all state uses its fixed error", "Failed to delete all credentials", viewModel.state.value.error)
            assertTrue("Configured private writer records fixed delete-all diagnostic", appended.contains("Failed to delete all credentials"))
            assertFalse("Synthetic DomainError message is absent from private output", appended.contains(marker))
        } finally {
            store.clear()
        }
    }

    private fun syntheticRepository(marker: String, calls: MutableList<String>): CredentialRepository =
        Proxy.newProxyInstance(
            CredentialRepository::class.java.classLoader,
            arrayOf(CredentialRepository::class.java),
        ) { proxy, method, args ->
            when {
                method.name == "getPagedCredentials" -> Outcome.Success(emptyList<PasskeyCredential>())
                method.name.startsWith("deleteAllCredentials") -> {
                    calls += method.name.substringBefore('-')
                    Outcome.Error(DomainError.UnknownError("synthetic delete-all error: $marker"))
                }
                method.name.startsWith("deleteCredential") -> Outcome.Error(DomainError.UnknownError("synthetic delete error: $marker"))
                method.name == "searchCredentials" -> emptyFlow<PasskeyCredential>()
                method.name == "toString" -> "SyntheticT122CredentialRepository"
                method.name == "hashCode" -> System.identityHashCode(proxy)
                method.name == "equals" -> proxy === args?.firstOrNull()
                else -> error("Unexpected repository method in isolated probe: ${method.name}")
            }
        } as CredentialRepository

    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return RandomAccessFile(this, "r").use { file ->
            file.seek(offset)
            ByteArray((file.length() - offset).toInt()).also(file::readFully).decodeToString()
        }
    }
}
