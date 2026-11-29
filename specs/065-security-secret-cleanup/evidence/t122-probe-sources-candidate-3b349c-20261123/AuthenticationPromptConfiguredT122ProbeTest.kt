package com.chimali.fido2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.lifecycle.ViewModelStore
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.security.api.MasterSeedOwnerKind
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.fido2.domain.model.GetAssertionOptions
import com.chimali.fido2.domain.service.BiometricStrength
import com.chimali.fido2.domain.service.UserVerificationAvailability
import com.chimali.fido2.domain.service.UserVerificationService
import com.chimali.fido2.domain.usecase.GetAssertionUseCase
import com.chimali.fido2.presentation.navigation.Fido2UiEvent
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import com.chimali.fido2.presentation.viewmodel.AuthenticationPromptViewModel
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.CompletableDeferred
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class AuthenticationPromptConfiguredT122ProbeTest {
    @Test
    fun incomingRequestGuardUsesConfiguredLogcatWithoutRpDetails() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        Fido2Initializer.init(instrumentation.targetContext)
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)

        val service = mockk<UserVerificationService>()
        coEvery { service.getUserVerificationAvailability() } returns
            UserVerificationAvailability(
                isBiometricAvailable = true,
                isPinAvailable = false,
                isDeviceLockAvailable = false,
                supportedBiometricTypes = emptyList(),
                maxPinLength = 8,
                minPinLength = 4,
                biometricStrength = BiometricStrength.STRONG,
            )
        val seedProvider = mockk<MasterSeedProvider>(relaxed = true)
        every { seedProvider.sessionGeneration() } returns 1L
        every { seedProvider.isSessionGenerationCurrent(any()) } returns true
        coEvery { seedProvider.withSessionOwner<Unit>(false, MasterSeedOwnerKind.FOREGROUND, any()) } coAnswers {
            thirdArg<suspend (Long) -> Unit>()(1L)
        }
        val bus = Fido2UiEventBus()
        val prompt = AuthenticationPromptViewModel(mockk<GetAssertionUseCase>(relaxed = true), service, bus, seedProvider)
        val store = ViewModelStore().apply { put("t122-auth-prompt", prompt) }
        val firstOptions = GetAssertionOptions(RpId("first.synthetic.example"), ByteArray(32), allowCredentials = null)
        val secondOptions = GetAssertionOptions(RpId("second.synthetic.example"), ByteArray(32), allowCredentials = null)
        val firstResponse = CompletableDeferred<com.chimali.core.common.result.Outcome<com.chimali.fido2.domain.model.AssertionObject, com.chimali.core.common.result.DomainError>>()
        val secondResponse = CompletableDeferred<com.chimali.core.common.result.Outcome<com.chimali.fido2.domain.model.AssertionObject, com.chimali.core.common.result.DomainError>>()
        try {
            val before = readLogcat(instrumentation)
            bus.dispatch(Fido2UiEvent.AuthenticationRequested(firstOptions, firstResponse))
            val stateDeadline = SystemClock.elapsedRealtime() + 5_000L
            while (prompt.state.value is com.chimali.fido2.presentation.viewmodel.AuthenticationState.Idle && SystemClock.elapsedRealtime() < stateDeadline) {
                SystemClock.sleep(25L)
            }
            assertFalse("The first request must leave Idle before testing the guard", prompt.state.value is com.chimali.fido2.presentation.viewmodel.AuthenticationState.Idle)
            bus.dispatch(Fido2UiEvent.AuthenticationRequested(secondOptions, secondResponse))
            val marker = "Ignoring incoming AuthenticationRequested"
            val pid = Process.myPid().toString()
            var after = readLogcat(instrumentation)
            val logDeadline = SystemClock.elapsedRealtime() + 5_000L
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(marker) } && SystemClock.elapsedRealtime() < logDeadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            assertTrue("The candidate guard diagnostic must reach this process's configured Logcat", after.lineSequence().any { it.contains(" $pid ") && it.contains(marker) })
            assertFalse("RP identifiers must not appear in this process's guard diagnostic", after.lineSequence().filter { it.contains(" $pid ") }.any { it.contains("first.synthetic.example") || it.contains("second.synthetic.example") })
            assertFalse("The guard diagnostic must be new to this test", before.lineSequence().any { it.contains(" $pid ") && it.contains(marker) })
        } finally {
            firstResponse.cancel()
            secondResponse.cancel()
            store.clear()
            firstOptions.eraseSensitiveText()
            secondOptions.eraseSensitiveText()
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}

