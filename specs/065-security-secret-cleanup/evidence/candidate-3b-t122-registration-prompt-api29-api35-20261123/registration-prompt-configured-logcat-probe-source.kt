package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.lifecycle.ViewModelStore
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.model.UserConsentRecord
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.domain.valueobject.UserId
import com.chimali.core.security.api.HdkKeyPair
import com.chimali.core.security.api.ImportMnemonicResult
import com.chimali.core.security.api.MasterSeedOwnerKind
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.fido2.domain.model.AuthenticatorSelectionCriteria
import com.chimali.fido2.domain.model.MakeCredentialOptions
import com.chimali.fido2.domain.model.MakeCredentialResult
import com.chimali.fido2.domain.model.PublicKeyCredentialParameters
import com.chimali.fido2.domain.model.PublicKeyCredentialRpEntity
import com.chimali.fido2.domain.model.PublicKeyCredentialUserEntity
import com.chimali.fido2.domain.model.UserVerificationRequirement
import com.chimali.fido2.domain.usecase.RegisterCredentialUseCase
import com.chimali.fido2.domain.service.BiometricEnrollmentStatus
import com.chimali.fido2.domain.service.BiometricStrength
import com.chimali.fido2.domain.service.BiometricType
import com.chimali.fido2.domain.service.PinConfiguration
import com.chimali.fido2.domain.service.UserVerificationAvailability
import com.chimali.fido2.domain.service.UserVerificationRequirement as ServiceUserVerificationRequirement
import com.chimali.fido2.domain.service.UserVerificationService
import com.chimali.fido2.domain.service.VerificationContext
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import com.chimali.fido2.presentation.navigation.Fido2UiEvent
import com.chimali.fido2.presentation.viewmodel.RegistrationPromptViewModel
import com.chimali.fido2.presentation.viewmodel.RegistrationIntent
import com.chimali.fido2.presentation.viewmodel.RegistrationState
import java.util.concurrent.TimeUnit
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.emptyFlow
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.koin.core.context.GlobalContext

@RunWith(AndroidJUnit4::class)
class RegistrationPromptDiagnosticT122ProbeTest {
    @Test
    fun registrationRequestAndCancellationDiagnosticsOmitRpAndAccountMarkers() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_SYNTHETIC_RP_AND_ACCOUNT_T122"
        val fixedMessage = "Registration request received"
        val bus = Fido2UiEventBus()
        val viewModel =
            RegistrationPromptViewModel(
                registerCredentialUseCase = GlobalContext.get().get<RegisterCredentialUseCase>(),
                userVerificationService = NoDeviceUserVerificationService,
                uiEventBus = bus,
                masterSeedProvider = NoOpMasterSeedProvider,
            )
        val viewModelStore = ViewModelStore().apply { put("registration-diagnostic-probe", viewModel) }
        val baselineCount = instrumentation.readProcessLogcat().lineSequence().count { it.contains(fixedMessage) }
        val options =
            MakeCredentialOptions.create(
                rp = PublicKeyCredentialRpEntity.create(RpId("sec065.example"), marker),
                user = PublicKeyCredentialUserEntity.create(UserId.fromByteArray(marker.encodeToByteArray()), marker, marker),
                challenge = ByteArray(32) { it.toByte() },
                pubKeyCredParams = PublicKeyCredentialParameters.createES256P256(),
                authenticatorSelection = AuthenticatorSelectionCriteria.create(userVerification = UserVerificationRequirement.REQUIRED),
                selectedAlgId = CredentialKeyDescriptor.COSE_ES256,
            )
        val response = CompletableDeferred<Outcome<MakeCredentialResult, DomainError>>()

        bus.dispatch(Fido2UiEvent.RegistrationRequested(options, response))
        waitUntil { viewModel.state.value is RegistrationState.AwaitingUserConsent }
        response.cancel()
        waitUntil { viewModel.state.value == RegistrationState.Cancelled }

        val logcat = instrumentation.readProcessLogcat()
        assertTrue("The configured process Logcat receives the fixed request diagnostic", logcat.lineSequence().count { it.contains(fixedMessage) } > baselineCount)
        assertFalse("Configured diagnostics omit RP and account values", logcat.contains(marker))
        assertTrue("The test ran in the isolated diagnostic target", context.packageName.contains("diagnosticdebug"))
        viewModelStore.clear()
    }

    private suspend fun waitUntil(predicate: () -> Boolean) {
        val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(5)
        while (!predicate() && System.nanoTime() < deadline) delay(20)
        assertTrue("Expected ViewModel state was not reached", predicate())
    }

    private fun android.app.Instrumentation.readProcessLogcat(): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private object NoDeviceUserVerificationService : UserVerificationService {
        override suspend fun isUserVerificationRequiredForText(rpId: CharSequence, operationType: String, context: VerificationContext?) = ServiceUserVerificationRequirement.NOT_REQUIRED
        override suspend fun getUserVerificationAvailability() = UserVerificationAvailability(true, false, false, listOf(BiometricType.FINGERPRINT), 0, 0, BiometricStrength.STRONG)
        override suspend fun isBiometricAvailable() = true
        override suspend fun isPinAvailable() = false
        override suspend fun getBiometricEnrollmentStatus() = BiometricEnrollmentStatus(false, emptyList(), BiometricStrength.STRONG, kotlinx.datetime.Clock.System.now())
        override suspend fun getPinConfiguration() = PinConfiguration(0, 0, false, null, 0, 0)
        override suspend fun recordUserConsent(consent: UserConsentRecord): Outcome<Unit, DomainError> = Outcome.Success(Unit)
        override fun getRecentConsentRecords(rpId: RpId?, limit: Int): Flow<UserConsentRecord> = emptyFlow()
        override suspend fun isUserVerificationRequired(rpId: RpId, operationType: String, context: VerificationContext?) = ServiceUserVerificationRequirement.NOT_REQUIRED
    }

    private object NoOpMasterSeedProvider : MasterSeedProvider {
        override suspend fun <T> withSessionOwner(initialize: Boolean, ownerKind: MasterSeedOwnerKind, operation: suspend (generation: Long) -> T): T = operation(1L)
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
