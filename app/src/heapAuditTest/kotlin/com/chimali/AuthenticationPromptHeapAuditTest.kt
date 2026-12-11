package com.chimali

import android.os.SystemClock
import androidx.activity.ComponentActivity
import androidx.test.core.app.ActivityScenario
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.coverage.RoutineCoverageExcluded
import com.chimali.fido2.domain.model.GetAssertionOptions
import com.chimali.fido2.domain.model.SensitiveCredentialText
import com.chimali.fido2.domain.service.BiometricStrength
import com.chimali.fido2.domain.service.BiometricType
import com.chimali.fido2.domain.service.UserVerificationAvailability
import com.chimali.fido2.domain.service.UserVerificationService
import com.chimali.fido2.domain.usecase.GetAssertionUseCase
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import com.chimali.fido2.presentation.viewmodel.AuthenticationIntent
import com.chimali.fido2.presentation.viewmodel.AuthenticationPromptViewModel
import com.chimali.fido2.presentation.viewmodel.AuthenticationState
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import java.io.File
import java.io.FileOutputStream
import java.util.Base64
import java.util.UUID
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import leakcanary.LeakAssertions
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeTrue
import org.junit.Test

@RoutineCoverageExcluded
class AuthenticationPromptHeapAuditTest {
    private companion object {
        const val TEST_TIMEOUT_MILLIS = 30_000L
        const val HEAP_AUDIT_TIMEOUT_MILLIS = 300_000L
        const val CHALLENGE_BYTES = 32
        const val ASCII_MAX = 0x7f
        const val CHECKPOINT_POLL_MILLIS = 100L
        const val AUTHENTICATION_PROMPT_VIEW_MODEL_KEY = "synthetic-authentication-prompt-owner"

        @Volatile var heapAuditPositiveControl: String? = null
    }

    @Test
    fun authenticationPromptDisposalClearsSyntheticConsentRpOwners() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val sessionId = InstrumentationRegistry.getArguments().getString("sec065HeapRunId")
        val heapAuditSession = sessionId?.let { HeapAuditCaptureSession(context, it) }
        val positiveControl = sessionId?.let { "SEC065_POSITIVE_CONTROL_$it" }
        heapAuditPositiveControl = positiveControl
        val activityScenario = launchHeapAuditOwnerHostActivity()
        var fixture: AuthenticationConsentHeapFixture? = null
        var activityClosed = false
        try {
            heapAuditSession?.checkpoint("baseline")
            fixture =
                createAuthenticationConsentHeapFixture(
                    sessionId ?: UUID.randomUUID().toString(),
                    activityScenario,
                )
            if (heapAuditSession != null && positiveControl != null) {
                heapAuditSession.writeExpectedMarkers(
                    requireNotNull(fixture).expectedMarkers,
                    positiveControl,
                )
            }
            assertAuthenticationConsentActive(requireNotNull(fixture))
            fixture = requireNotNull(fixture).copy(expectedMarkers = emptyList())
            heapAuditSession?.checkpoint("active")

            activityScenario.close()
            activityClosed = true
            assertAuthenticationConsentDisposed(requireNotNull(fixture))
            fixture = null
            LeakAssertions.assertNoLeaks()
            heapAuditSession?.checkpoint("terminal")
        } finally {
            if (!activityClosed) activityScenario.close()
            fixture?.let { remaining ->
                remaining.rpIdOwner.erase()
                remaining.rpNameOwner.erase()
                remaining.options.eraseSensitiveText()
            }
            heapAuditPositiveControl = null
            heapAuditSession?.close()
        }
    }

    private data class AuthenticationConsentHeapFixture(
        val options: GetAssertionOptions,
        val rpIdOwner: SensitiveCredentialText,
        val rpNameOwner: SensitiveCredentialText,
        val expectedMarkers: List<String>,
    )

    /** Creates state owners in a short-lived frame so its synthetic marker String is not kept live. */
    private fun createAuthenticationConsentHeapFixture(
        runSuffix: String,
        activityScenario: ActivityScenario<out ComponentActivity>,
    ): AuthenticationConsentHeapFixture {
        val rpMarker = "sec065-auth-prompt-$runSuffix.example"
        val options = GetAssertionOptions(RpId(rpMarker), ByteArray(CHALLENGE_BYTES), null)
        val userVerificationService = mockk<UserVerificationService>()
        coEvery { userVerificationService.getUserVerificationAvailability() } returns
            UserVerificationAvailability(
                isBiometricAvailable = true,
                isPinAvailable = false,
                isDeviceLockAvailable = false,
                supportedBiometricTypes = listOf(BiometricType.FINGERPRINT),
                maxPinLength = 8,
                minPinLength = 4,
                biometricStrength = BiometricStrength.STRONG,
            )
        val masterSeedProvider = mockk<MasterSeedProvider>()
        every { masterSeedProvider.sessionGeneration() } returns 1L
        every { masterSeedProvider.isSessionGenerationCurrent(any()) } returns true
        val viewModel =
            AuthenticationPromptViewModel(
                mockk<GetAssertionUseCase>(),
                userVerificationService,
                Fido2UiEventBus(),
                masterSeedProvider,
            )
        activityScenario.onActivity { activity ->
            activity.viewModelStore.put(AUTHENTICATION_PROMPT_VIEW_MODEL_KEY, viewModel)
        }
        viewModel.handleIntent(AuthenticationIntent.InitAuthentication(options))
        val consent =
            runBlocking {
                withTimeout(TEST_TIMEOUT_MILLIS) {
                    viewModel.state.first { it is AuthenticationState.AwaitingUserConsent }
                }
            } as AuthenticationState.AwaitingUserConsent
        check(consent.rpId.contentEquals(rpMarker))
        return AuthenticationConsentHeapFixture(
            options = options,
            rpIdOwner = consent.rpId,
            rpNameOwner = consent.rpName,
            expectedMarkers = listOf(rpMarker),
        )
    }

    private fun assertAuthenticationConsentDisposed(fixture: AuthenticationConsentHeapFixture) {
        assertSensitiveTextCleared(fixture.rpIdOwner)
        assertSensitiveTextCleared(fixture.rpNameOwner)
        fixture.options.eraseSensitiveText()
    }

    private fun assertAuthenticationConsentActive(fixture: AuthenticationConsentHeapFixture) {
        assertTrue(fixture.rpIdOwner.contentEquals(fixture.expectedMarkers.single()))
    }

    private fun assertSensitiveTextCleared(owner: com.chimali.fido2.domain.model.SensitiveCredentialText) {
        val snapshot = owner.copyCharacters()
        try {
            assertTrue("Sensitive credential text must be zeroed", snapshot.all { it == '\u0000' })
        } finally {
            snapshot.fill('\u0000')
        }
    }

    /** A gated host handshake lets an external profiler capture only the isolated synthetic PID. */
    private class HeapAuditCaptureSession(
        context: android.content.Context,
        sessionId: String,
    ) {
        private val directory = File(context.filesDir, "security-heap-audit/$sessionId")

        init {
            require(sessionId.matches(Regex("[A-Za-z0-9_-]{1,64}")))
            check(directory.mkdirs() || directory.isDirectory)
        }

        fun writeExpectedMarkers(
            mnemonic: CharArray,
            positiveControl: String,
        ) {
            FileOutputStream(File(directory, "expected-markers.txt")).use { output ->
                output.writeAsciiLine(mnemonic)
                output.writeAscii("CONTROL:")
                output.writeAsciiLine(positiveControl)
            }
        }

        fun writeBinaryMarker(marker: ByteArray) {
            FileOutputStream(File(directory, "expected-markers.txt"), true).use { output ->
                output.writeAscii("B64:")
                output.writeAsciiLine(Base64.getEncoder().encodeToString(marker))
            }
        }

        fun writeExpectedMarkers(
            passkeyMarker: String,
            positiveControl: String,
        ) {
            FileOutputStream(File(directory, "expected-markers.txt")).use { output ->
                output.writeAsciiLine(passkeyMarker)
                output.writeAsciiLine(positiveControl)
            }
        }

        fun writeExpectedMarkers(
            passkeyMarkers: List<String>,
            positiveControl: String,
        ) {
            FileOutputStream(File(directory, "expected-markers.txt")).use { output ->
                passkeyMarkers.forEach { marker -> output.writeAsciiLine(marker) }
                output.writeAscii("CONTROL:")
                output.writeAsciiLine(positiveControl)
            }
        }

        /** Synthetic marker dictionaries are ASCII; avoid encoder buffers in the measured app heap. */
        private fun FileOutputStream.writeAscii(value: CharSequence) {
            for (index in 0 until value.length) {
                val codeUnit = value[index].code
                check(codeUnit <= ASCII_MAX) { "Heap audit markers must be ASCII" }
                write(codeUnit)
            }
        }

        private fun FileOutputStream.writeAscii(value: CharArray) {
            for (codeUnit in value) {
                check(codeUnit.code <= ASCII_MAX) { "Heap audit markers must be ASCII" }
                write(codeUnit.code)
            }
        }

        private fun FileOutputStream.writeAsciiLine(value: CharSequence) {
            writeAscii(value)
            write('\n'.code)
        }

        private fun FileOutputStream.writeAsciiLine(value: CharArray) {
            writeAscii(value)
            write('\n'.code)
        }

        fun checkpoint(stage: String) {
            check(stage.matches(Regex("[a-z]{3,16}")))
            File(directory, "phase").writeText(stage)
            val acknowledgement = File(directory, "$stage.captured")
            val deadline = SystemClock.elapsedRealtime() + HEAP_AUDIT_TIMEOUT_MILLIS
            while (!acknowledgement.exists() && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(CHECKPOINT_POLL_MILLIS)
            }
            check(acknowledgement.isFile) { "Heap audit capture checkpoint timed out" }
            check(acknowledgement.delete())
        }

        fun close() {
            directory.deleteRecursively()
        }
    }
}

private fun launchHeapAuditOwnerHostActivity() =
    try {
        val activityClass =
            Class
                .forName("com.chimali.security.HeapAuditOwnerHostActivity")
                .asSubclass(ComponentActivity::class.java)
        ActivityScenario.launch(activityClass)
    } catch (_: ClassNotFoundException) {
        assumeTrue("Heap owner tests require the heapAudit target variant", false)
        error("Unreachable after assumption failure")
    }
