package com.chimali.security

import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import androidx.lifecycle.ViewModelStore
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.result.Outcome
import com.chimali.fido2.domain.model.PasskeyCredential
import com.chimali.fido2.domain.repository.CredentialRepository
import com.chimali.fido2.domain.usecase.DeleteAllCredentialsUseCase
import com.chimali.fido2.domain.usecase.DeleteCredentialUseCase
import com.chimali.fido2.domain.usecase.GetAllCredentialsUseCase
import com.chimali.fido2.domain.usecase.SearchCredentialsUseCase
import com.chimali.fido2.presentation.management.CredentialManagementIntent
import com.chimali.fido2.presentation.management.CredentialManagementViewModel
import java.io.File
import java.io.IOException
import java.io.RandomAccessFile
import java.lang.reflect.Proxy
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flow
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Release-derived probe for the real ViewModel search failure with a synthetic repository. */
@RunWith(AndroidJUnit4::class)
class CredentialManagementViewModelReleaseConfiguredT122ProbeTest {
    @Test
    fun searchFailureUsesFixedPrivateDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = requireNotNull(InstrumentationRegistry.getArguments().getString("syntheticMarker"))
        require(marker.matches(Regex("SEC065_[A-Z0-9_]{12,64}")))
        assertEquals(
            "The release-derived app must be non-debuggable",
            0,
            context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE,
        )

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
            viewModelStore.put("t122-view-model", viewModel)
            val viewModelField = CredentialManagementViewModel::class.java.getDeclaredField("logger").apply {
                isAccessible = true
            }
            assertTrue("The concrete release ViewModel was constructed", viewModelField.get(viewModel) != null)

            viewModel.onIntent(CredentialManagementIntent.UpdateSearchQuery(marker))
            val deadline = System.currentTimeMillis() + 10_000L
            var appended = logFile.readFrom(start)
            while (
                (viewModel.state.value.error != "Credential search failed" ||
                    !appended.contains("Credential search failed")) &&
                System.currentTimeMillis() < deadline
            ) {
                Thread.sleep(50L)
                appended = logFile.readFrom(start)
            }

            assertEquals("The ViewModel exposes only its fixed error", "Credential search failed", viewModel.state.value.error)
            assertTrue("Configured release private writer records the fixed diagnostic", appended.contains("Credential search failed"))
            assertFalse("The synthetic IOException marker is absent from private output", appended.contains(marker))
            val ownLogcat = instrumentation.readOwnProcessLogcat()
            assertFalse("The synthetic query marker is absent from app-process Logcat", ownLogcat.contains(marker))
        } finally {
            viewModelStore.clear()
        }
    }

    private fun syntheticRepository(marker: String): CredentialRepository =
        Proxy.newProxyInstance(
            CredentialRepository::class.java.classLoader,
            arrayOf(CredentialRepository::class.java),
        ) { proxy, method, args ->
            when (method.name) {
                "getPagedCredentials" -> Outcome.Success(emptyList<PasskeyCredential>())
                "searchCredentials" ->
                    flow<PasskeyCredential> {
                        throw IOException("synthetic search failure: $marker")
                    }
                "toString" -> "SyntheticT122CredentialRepository"
                "hashCode" -> System.identityHashCode(proxy)
                "equals" -> proxy === args?.firstOrNull()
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
