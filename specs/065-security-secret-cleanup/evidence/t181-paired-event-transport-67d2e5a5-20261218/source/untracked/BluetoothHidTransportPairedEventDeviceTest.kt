package com.chimali.fido2.data.transport

import android.annotation.SuppressLint
import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothManager
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.datastore.EncryptionWrapper
import com.chimali.core.common.datastore.createUserPreferencesDataStore
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.model.CredentialSummary
import com.chimali.core.domain.time.TimeProvider
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.events.Fido2Event
import com.chimali.core.events.Fido2EventBus
import com.chimali.core.security.hdkeys.HdkP256
import com.chimali.core.security.impl.AesGcmEncryptedMetadataService
import com.chimali.core.security.impl.Bip39MasterSeedGenerator
import com.chimali.core.security.impl.HmacMetadataLookupTokenService
import com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapper
import com.chimali.fido2.bluetooth.CTAPHID_CBOR
import com.chimali.fido2.bluetooth.CtapHidMessage
import com.chimali.fido2.bluetooth.HidConnectionState
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.ctap2.Ctap2GetAssertionHandler
import com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler
import com.chimali.fido2.ctap2.Ctap2ResponseBuilder
import com.chimali.fido2.data.crypto.AssertionExtensionOutputProvider
import com.chimali.fido2.data.crypto.CborCodec
import com.chimali.fido2.data.crypto.ClientDataHashService
import com.chimali.fido2.data.crypto.Fido2CryptoService
import com.chimali.fido2.data.crypto.PostQuantumCrypto
import com.chimali.fido2.data.crypto.WalletMasterSeedProvider
import com.chimali.fido2.domain.coordinator.PairedDeviceEventCoordinator
import com.chimali.fido2.domain.model.AssertionObject
import com.chimali.fido2.domain.model.UserVerificationRequirement as RequestUserVerificationRequirement
import com.chimali.fido2.domain.repository.CredentialRepository
import com.chimali.fido2.domain.repository.PairedDeviceRepository
import com.chimali.fido2.domain.service.AuthenticatorInfoProvider
import com.chimali.fido2.domain.service.BiometricEnrollmentStatus
import com.chimali.fido2.domain.service.CeremonyLock
import com.chimali.fido2.domain.service.PinConfiguration
import com.chimali.fido2.domain.service.UserVerificationAvailability
import com.chimali.fido2.domain.service.UserVerificationRequirement as ServiceUserVerificationRequirement
import com.chimali.fido2.domain.service.UserVerificationService
import com.chimali.fido2.domain.service.VerificationContext
import com.chimali.fido2.domain.usecase.GetAssertionUseCase
import com.chimali.fido2.domain.usecase.SavePairedDeviceUseCase
import com.chimali.fido2.domain.usecase.SelectCredentialUseCase
import com.chimali.fido2.presentation.navigation.Fido2UiEvent
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import java.io.File
import java.lang.reflect.Proxy
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.async
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.emptyFlow
import kotlinx.coroutines.flow.filterIsInstance
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import kotlinx.datetime.Clock
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/**
 * Proves the paired-event publication path: a successful GetAssertion over the transport
 * publishes [Fido2Event.InteractionSuccessful] while a host is connected.
 */
@RunWith(AndroidJUnit4::class)
class BluetoothHidTransportPairedEventDeviceTest {
    private companion object {
        const val STORE_RELATIVE_PATH = "hdk-transport-paired-event/%s/user-preferences.pb"
        const val TEST_TIMEOUT_MILLIS = 10_000L
        const val RP_ID = "transport-paired-event.example"
        const val ASSERTION_COMMAND: Byte = 0x02
        const val USER_VERIFICATION_OPTION = "uv"
        const val CREDENTIAL_ID_FILL: Byte = 0x5A
        const val P256_PUBLIC_KEY_ENCODING_SIZE = 65
        const val CLIENT_DATA_HASH_SIZE = 32
        const val CHANNEL_ID_BYTE_0: Byte = 0x0A
        const val CHANNEL_ID_BYTE_1: Byte = 0x0B
        const val CHANNEL_ID_BYTE_2: Byte = 0x0C
        const val CHANNEL_ID_BYTE_3: Byte = 0x0D
        const val UNEXPECTED_VERIFICATION_CALL = "Unexpected verification call"
        const val SYNTHETIC_HOST_MAC = "02:00:00:00:00:01"
    }

    /** @see NFR-SEC-041 and TR-AUTH-031 */
    @Test
    @SuppressLint("MissingPermission")
    fun successfulAssertionPublishesInteractionSuccessfulForConnectedHost() =
        runBlocking {
            val context = InstrumentationRegistry.getInstrumentation().targetContext
            val fixtureId =
                java.util.UUID
                    .randomUUID()
                    .toString()
            val recoveryFile = File(context.filesDir, STORE_RELATIVE_PATH.format(fixtureId))
            recoveryFile.parentFile?.mkdirs()
            val provider =
                WalletMasterSeedProvider(
                    masterSeedGenerator = Bip39MasterSeedGenerator(),
                    dataStore = createUserPreferencesDataStore { recoveryFile.absolutePath },
                    encryptionWrapper = EncryptionWrapper(),
                    lookupTokenService = HmacMetadataLookupTokenService(),
                    encryptedMetadataService = AesGcmEncryptedMetadataService(),
                )
            val credentialIdBytes = ByteArray(CredentialId.MIN_CREDENTIAL_ID_BYTES) { CREDENTIAL_ID_FILL }
            val credentialId =
                try {
                    CredentialId.fromByteArray(credentialIdBytes)
                } finally {
                    credentialIdBytes.fill(0)
                }
            val storedPublicKeyEncoding = ByteArray(P256_PUBLIC_KEY_ENCODING_SIZE)
            val summary =
                CredentialSummary.fromRpId(
                    id = credentialId.encoded,
                    rpId = RpId(RP_ID),
                    credentialId = credentialId,
                    lastUsedAt = Clock.System.now(),
                    coseAlgorithm = CredentialKeyDescriptor.COSE_ES256,
                    derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
                    storedPublicKeyEncoding = storedPublicKeyEncoding,
                )
            val credentialRepository = candidateRepository(listOf(summary))
            val uiEventBus = Fido2UiEventBus()
            val parser = HidReportParser()
            val cborCodec = CborCodec()
            val crypto = Fido2CryptoService(HdkP256, provider, PostQuantumCrypto(), Dispatchers.Default)
            val assertionUseCase =
                GetAssertionUseCase(
                    credentialRepository = credentialRepository,
                    userVerificationService = UnusedUserVerificationService,
                    selectCredentialUseCase = SelectCredentialUseCase(),
                    cryptoService = crypto,
                    clientDataHashService = ClientDataHashService(),
                    assertionExtensionOutputProvider = AssertionExtensionOutputProvider(),
                )
            val assertionHandler =
                Ctap2GetAssertionHandler(
                    cborCodec = cborCodec,
                    hidReportParser = parser,
                    uiEventBus = uiEventBus,
                    getAssertionUseCase = assertionUseCase,
                    ceremonyLock = CeremonyLock(),
                )
            val eventBus = Fido2EventBus()
            val pairedDeviceRepository =
                object : PairedDeviceRepository {
                    override fun getAllPairedDevices(): Flow<List<com.chimali.fido2.domain.model.PairedDevice>> =
                        emptyFlow()

                    override suspend fun saveDevice(device: com.chimali.fido2.domain.model.PairedDevice) =
                        Outcome.Success(Unit)

                    override suspend fun deleteDevice(macAddress: String) = Outcome.Success(Unit)

                    override suspend fun updateAlias(
                        macAddress: String,
                        alias: String?,
                    ) = Outcome.Success(Unit)
                }
            val pairedDeviceCoordinator =
                PairedDeviceEventCoordinator(
                    fido2EventBus = eventBus,
                    savePairedDeviceUseCase = SavePairedDeviceUseCase(pairedDeviceRepository, TimeProvider()),
                )
            val hidWrapper = BluetoothHidDeviceWrapper(context)
            val transport =
                BluetoothHidTransportImpl(
                    hidWrapper = hidWrapper,
                    hidReportParser = parser,
                    makeCredentialHandler =
                        Ctap2MakeCredentialHandler(
                            cborCodec = cborCodec,
                            hidReportParser = parser,
                            uiEventBus = uiEventBus,
                            ceremonyLock = CeremonyLock(),
                        ),
                    getAssertionHandler = assertionHandler,
                    responseBuilder = Ctap2ResponseBuilder(cborCodec, parser),
                    authenticatorInfoProvider = AuthenticatorInfoProvider(),
                    fido2EventBus = eventBus,
                    pairedDeviceEventCoordinator = pairedDeviceCoordinator,
                    userVerificationService = UnusedUserVerificationService,
                    masterSeedProvider = provider,
                )
            val hostDevice = syntheticHostDevice(context)
            forceConnectedState(hidWrapper, hostDevice)

            val interactionReceived =
                async {
                    eventBus.events
                        .filterIsInstance<Fido2Event.InteractionSuccessful>()
                        .first()
                }
            val requestReceived =
                async {
                    uiEventBus.events
                        .filterIsInstance<Fido2UiEvent.AuthenticationRequested>()
                        .first()
                }
            var pendingRequest: Fido2UiEvent.AuthenticationRequested? = null
            val channelId =
                byteArrayOf(
                    CHANNEL_ID_BYTE_0,
                    CHANNEL_ID_BYTE_1,
                    CHANNEL_ID_BYTE_2,
                    CHANNEL_ID_BYTE_3,
                )
            var messagePayload: ByteArray? = null
            val clientDataHash = ByteArray(CLIENT_DATA_HASH_SIZE) { it.toByte() }

            try {
                transport.registerChannelForTest(channelId)
                val encodedRequest =
                    cborCodec.encodeToFido2Format(
                        mapOf(
                            "1" to RP_ID,
                            "2" to clientDataHash,
                            "5" to mapOf(USER_VERIFICATION_OPTION to true),
                        ),
                    )
                messagePayload = byteArrayOf(ASSERTION_COMMAND) + encodedRequest
                encodedRequest.fill(0)
                transport.dispatchMessage(
                    CtapHidMessage(
                        channelId = channelId,
                        command = CTAPHID_CBOR,
                        payload = requireNotNull(messagePayload),
                    ),
                )
                val request = withTimeout(TEST_TIMEOUT_MILLIS) { requestReceived.await() }
                pendingRequest = request
                assertTrue(
                    "The real GetAssertion handler must publish its pending UI request",
                    request.options.userVerification == RequestUserVerificationRequirement.REQUIRED,
                )
                assertTrue(
                    "The test must retain the original nonzero request RP-ID before completion",
                    request.options.rpIdText.any { it != '\u0000' },
                )
                assertTrue(
                    "The test must retain the original nonzero client-data hash before completion",
                    request.options.clientDataHash.any { it != 0.toByte() },
                )
                assertTrue(
                    "The candidate projection must still contain the synthetic RP-ID before completion",
                    summary.rpIdText.contentEquals(RP_ID),
                )

                // Complete the ceremony successfully; the transport must then publish
                // InteractionSuccessful for the connected host.
                request.deferred.complete(
                    Outcome.Success(AssertionObject.createTest(credentialId, RpId(RP_ID))),
                )

                val interaction = withTimeout(TEST_TIMEOUT_MILLIS) { interactionReceived.await() }
                assertEquals(hostDevice.address, interaction.hostDeviceAddress)

                // The transport publishes InteractionSuccessful only after the handler's
                // GetAssertion cleanup scopes have returned. Keep references from the UI
                // request and repository projection to observe those exact owners here.
                assertTrue(
                    "The retained request RP-ID owner must be zeroed before success publication",
                    request.options.rpIdText.indices
                        .all { request.options.rpIdText[it] == '\u0000' },
                )
                assertTrue(
                    "The retained decoded client-data hash must be zeroed before success publication",
                    request.options.clientDataHash.all { it == 0.toByte() },
                )
                assertTrue(
                    "The retained candidate RP-ID owner must be zeroed before success publication",
                    summary.rpIdText.indices.all { summary.rpIdText[it] == '\u0000' },
                )
            } finally {
                interactionReceived.cancel()
                requestReceived.cancel()
                pendingRequest?.let { request ->
                    request.deferred.cancel()
                    request.userInteractionCompleted.cancel()
                    request.options.clientDataHash.fill(0)
                    request.options.eraseSensitiveText()
                }
                runCatching { transport.disconnect() }
                forceIdleState(hidWrapper)
                messagePayload?.fill(0)
                channelId.fill(0)
                clientDataHash.fill(0)
                summary.eraseSensitiveText()
                storedPublicKeyEncoding.fill(0)
                parser.reset()
                provider.clearSession()
                recoveryFile.parentFile?.deleteRecursively()
            }
        }

    @SuppressLint("MissingPermission")
    private fun syntheticHostDevice(context: android.content.Context): BluetoothDevice {
        val adapter: BluetoothAdapter? =
            context.getSystemService(BluetoothManager::class.java)?.adapter
                ?: BluetoothAdapter.getDefaultAdapter()
        return requireNotNull(adapter?.getRemoteDevice(SYNTHETIC_HOST_MAC)) {
            "Bluetooth adapter unavailable on this device"
        }
    }

    private fun forceConnectedState(
        hidWrapper: BluetoothHidDeviceWrapper,
        device: BluetoothDevice,
    ) {
        val field =
            BluetoothHidDeviceWrapper::class.java
                .getDeclaredField("_connectionState")
                .apply { isAccessible = true }
        @Suppress("UNCHECKED_CAST")
        (field.get(hidWrapper) as MutableStateFlow<HidConnectionState>).value =
            HidConnectionState.Connected(device)
    }

    private fun forceIdleState(hidWrapper: BluetoothHidDeviceWrapper) {
        runCatching {
            val field =
                BluetoothHidDeviceWrapper::class.java
                    .getDeclaredField("_connectionState")
                    .apply { isAccessible = true }
            @Suppress("UNCHECKED_CAST")
            (field.get(hidWrapper) as MutableStateFlow<HidConnectionState>).value =
                HidConnectionState.Idle
        }
    }

    private fun candidateRepository(summaries: List<CredentialSummary>): CredentialRepository =
        Proxy.newProxyInstance(
            CredentialRepository::class.java.classLoader,
            arrayOf(CredentialRepository::class.java),
        ) { proxy, method, arguments ->
            when {
                method.name.startsWith("getCredentialSummariesForRp") -> {
                    val requestedRpId = arguments?.firstOrNull()
                    require(requestedRpId is CharSequence)
                    require(summaries.all { it.rpIdText.contentEquals(requestedRpId) })
                    Outcome.Success(summaries)
                }
                method.name == "toString" -> "SyntheticCredentialRepository"
                method.name == "hashCode" -> System.identityHashCode(proxy)
                method.name == "equals" -> proxy === arguments?.firstOrNull()
                else -> error("Unexpected credential repository call: ${method.name}")
            }
        } as CredentialRepository

    private object UnusedUserVerificationService : UserVerificationService {
        override suspend fun getUserVerificationAvailability(): UserVerificationAvailability =
            error("A UI decision is intentionally pending in this transport test")

        override suspend fun isBiometricAvailable(): Boolean = error(UNEXPECTED_VERIFICATION_CALL)

        override suspend fun isPinAvailable(): Boolean = error(UNEXPECTED_VERIFICATION_CALL)

        override suspend fun getBiometricEnrollmentStatus(): BiometricEnrollmentStatus =
            error(UNEXPECTED_VERIFICATION_CALL)

        override suspend fun getPinConfiguration(): PinConfiguration = error(UNEXPECTED_VERIFICATION_CALL)

        override suspend fun recordUserConsent(consent: com.chimali.core.domain.model.UserConsentRecord) =
            error(UNEXPECTED_VERIFICATION_CALL)

        override fun getRecentConsentRecords(
            rpId: RpId?,
            limit: Int,
        ): Flow<com.chimali.core.domain.model.UserConsentRecord> = error(UNEXPECTED_VERIFICATION_CALL)

        override suspend fun isUserVerificationRequiredForText(
            rpId: CharSequence,
            operationType: String,
            context: VerificationContext?,
        ): ServiceUserVerificationRequirement = error(UNEXPECTED_VERIFICATION_CALL)

        override suspend fun isUserVerificationRequired(
            rpId: RpId,
            operationType: String,
            context: VerificationContext?,
        ): ServiceUserVerificationRequirement = error(UNEXPECTED_VERIFICATION_CALL)
    }
}
