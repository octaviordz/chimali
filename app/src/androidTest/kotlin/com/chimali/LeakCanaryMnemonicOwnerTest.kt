package com.chimali

import android.os.SystemClock
import androidx.activity.ComponentActivity
import androidx.test.core.app.ActivityScenario
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.clipboard.ClipboardManagerService
import com.chimali.core.common.datastore.EncryptionWrapper
import com.chimali.core.common.datastore.createUserPreferencesDataStore
import com.chimali.core.common.di.DispatchersModule
import com.chimali.core.common.result.Outcome
import com.chimali.core.data.di.coreDataModule
import com.chimali.core.database.EncryptedDriverFactory
import com.chimali.core.database.VaultDatabase
import com.chimali.core.domain.di.DomainModule
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.vault.VaultCommand
import com.chimali.core.domain.eventsourcing.vault.VaultState
import com.chimali.core.domain.eventsourcing.vault.clearSensitiveMemory
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.security.api.HdkKeyPair
import com.chimali.core.security.api.ImportMnemonicResult
import com.chimali.core.security.api.MasterSeedGenerator
import com.chimali.core.security.api.MasterSeedOwnerKind
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.core.security.di.SecurityModule
import com.chimali.core.security.impl.AesGcmEncryptedMetadataService
import com.chimali.core.security.impl.Bip39MasterSeedGenerator
import com.chimali.core.security.impl.HmacMetadataLookupTokenService
import com.chimali.coverage.RoutineCoverageExcluded
import com.chimali.feature.vault.api.VaultIntent
import com.chimali.feature.vault.api.VaultItem
import com.chimali.feature.vault.api.VaultMutationState
import com.chimali.feature.vault.api.VaultService
import com.chimali.feature.vault.api.VaultType
import com.chimali.feature.vault.internal.VaultViewModel
import com.chimali.feature.vault.internal.crypto.VaultCryptoService
import com.chimali.feature.vault.internal.payload.CreditCardPayload
import com.chimali.feature.vault.internal.payload.CustomField
import com.chimali.feature.vault.internal.payload.PasswordPayload
import com.chimali.feature.vault.internal.payload.SecureNotePayload
import com.chimali.feature.vault.internal.payload.SensitivePayload
import com.chimali.feature.vault.internal.vaultModule
import com.chimali.fido2.data.crypto.WalletMasterSeedProvider
import com.chimali.fido2.domain.model.AssertionObject
import com.chimali.fido2.domain.model.GetAssertionOptions
import com.chimali.fido2.domain.model.PasskeyCredential
import com.chimali.fido2.domain.model.PublicKeyCredentialDescriptor
import com.chimali.fido2.domain.model.SensitiveCredentialText
import com.chimali.fido2.domain.repository.CredentialRepository
import com.chimali.fido2.domain.service.BiometricStrength
import com.chimali.fido2.domain.service.BiometricType
import com.chimali.fido2.domain.service.UserVerificationAvailability
import com.chimali.fido2.domain.service.UserVerificationService
import com.chimali.fido2.domain.usecase.DeleteAllCredentialsUseCase
import com.chimali.fido2.domain.usecase.DeleteCredentialUseCase
import com.chimali.fido2.domain.usecase.GetAllCredentialsUseCase
import com.chimali.fido2.domain.usecase.GetAssertionUseCase
import com.chimali.fido2.domain.usecase.SearchCredentialsUseCase
import com.chimali.fido2.presentation.management.CredentialManagementViewModel
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import com.chimali.fido2.presentation.viewmodel.AuthenticationIntent
import com.chimali.fido2.presentation.viewmodel.AuthenticationPromptViewModel
import com.chimali.fido2.presentation.viewmodel.AuthenticationState
import com.chimali.fido2.presentation.viewmodel.DevToolsIntent
import com.chimali.fido2.presentation.viewmodel.DevToolsViewModel
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import java.io.File
import java.io.FileOutputStream
import java.lang.reflect.Proxy
import java.nio.charset.StandardCharsets
import java.util.Base64
import java.util.UUID
import java.util.concurrent.atomic.AtomicReference
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.cancelAndJoin
import kotlinx.coroutines.flow.emptyFlow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import leakcanary.LeakAssertions
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeTrue
import org.junit.Test
import org.koin.android.ext.koin.androidContext
import org.koin.core.qualifier.named
import org.koin.dsl.koinApplication
import org.koin.dsl.module
import org.koin.ksp.generated.module

/** LeakCanary and gated heap checks for synthetic mnemonic, passkey, and vault-owner teardown paths. */
@RoutineCoverageExcluded
@Suppress("LargeClass") // Keep the isolated heap-audit scenarios with their shared synthetic marker roots.
class LeakCanaryMnemonicOwnerTest {
    private companion object {
        const val TEST_TIMEOUT_MILLIS = 30_000L
        const val HEAP_AUDIT_TIMEOUT_MILLIS = 300_000L
        const val VIEW_MODEL_KEY = "synthetic-mnemonic-owner"
        const val AUTHENTICATION_PROMPT_VIEW_MODEL_KEY = "synthetic-authentication-prompt-owner"

        @Volatile
        var heapAuditPositiveControl: String? = null

        @Volatile
        var heapAuditVaultDeleteItemOwner: VaultItem? = null

        @Volatile
        var heapAuditAssertionObjectOwner: AssertionObject? = null
    }

    @Test
    fun activityDisposalClearsSyntheticMnemonicOwnerWithoutRetainingLifecycleObjects() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val sessionId = InstrumentationRegistry.getArguments().getString("sec065HeapRunId")
        val heapAuditSession = sessionId?.let { HeapAuditCaptureSession(context, it) }
        val positiveControl = sessionId?.let { "SEC065_POSITIVE_CONTROL_$it" }
        heapAuditPositiveControl = positiveControl
        try {
            heapAuditSession?.checkpoint("baseline")
            exerciseSyntheticMnemonicOwnerDisposal(heapAuditSession, positiveControl)
            LeakAssertions.assertNoLeaks()
            heapAuditSession?.checkpoint("terminal")
            assertTrue(
                "LeakCanary must not leave an unexpected heap dump in app-private storage",
                sequenceOf(context.filesDir, context.cacheDir)
                    .filter(File::exists)
                    .flatMap { directory -> directory.walkTopDown() }
                    .none { file -> file.isFile && file.extension.equals("hprof", ignoreCase = true) },
            )
        } finally {
            heapAuditPositiveControl = null
            heapAuditSession?.close()
        }
    }

    @Test
    fun assertionObjectClearMemoryErasesSyntheticCredentialAndResponseByteOwners() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val sessionId = InstrumentationRegistry.getArguments().getString("sec065HeapRunId")
        val heapAuditSession = sessionId?.let { HeapAuditCaptureSession(context, it) }
        val positiveControl = sessionId?.let { "SEC065_POSITIVE_CONTROL_$it" }
        val runSuffix = sessionId ?: UUID.randomUUID().toString()
        val credentialIdMarker =
            "I$runSuffix"
                .padEnd(CredentialId.CREDENTIAL_ID_SIZE_BYTES, 'X')
                .take(CredentialId.CREDENTIAL_ID_SIZE_BYTES)
                .toByteArray(StandardCharsets.US_ASCII)
        val credentialDescriptor =
            PublicKeyCredentialDescriptor.create(id = CredentialId.fromByteArray(credentialIdMarker))
        heapAuditPositiveControl = positiveControl
        try {
            heapAuditSession?.let { session ->
                session.writeExpectedMarkers(emptyList(), requireNotNull(positiveControl))
                session.writeBinaryMarker(credentialIdMarker)
            }
            credentialIdMarker.fill(0)
            heapAuditSession?.checkpoint("baseline")
            exerciseSyntheticAssertionObjectCleanup(
                heapAuditSession,
                sessionId,
                credentialDescriptor,
                credentialIdMarker,
            )
            LeakAssertions.assertNoLeaks()
            heapAuditSession?.checkpoint("terminal")
        } finally {
            heapAuditAssertionObjectOwner = null
            heapAuditPositiveControl = null
            heapAuditSession?.close()
        }
    }

    /** Captures marker-bearing credential and response arrays only while AssertionObject owns them. */
    private fun exerciseSyntheticAssertionObjectCleanup(
        heapAuditSession: HeapAuditCaptureSession?,
        sessionId: String?,
        credentialDescriptor: PublicKeyCredentialDescriptor,
        credentialIdInput: ByteArray,
    ) {
        val runSuffix = sessionId ?: UUID.randomUUID().toString()
        val authDataMarker = ByteArray(37)
        val signatureMarker = ByteArray(64)
        "A$runSuffix".toByteArray(StandardCharsets.US_ASCII).copyInto(authDataMarker)
        "S$runSuffix".toByteArray(StandardCharsets.US_ASCII).copyInto(signatureMarker)
        heapAuditSession?.let { session ->
            session.writeBinaryMarker(authDataMarker)
            session.writeBinaryMarker(signatureMarker)
        }

        var assertion: AssertionObject? =
            AssertionObject(
                credential = credentialDescriptor,
                authData = authDataMarker,
                signature = signatureMarker,
                user = null,
            )
        val credentialIdOwnerField =
            AssertionObject::class.java.getDeclaredField("credentialIdOwner").apply { isAccessible = true }
        val credentialIdOwner = credentialIdOwnerField.get(assertion) as ByteArray
        assertTrue("AssertionObject must own a decoded credential-ID copy", credentialIdInput !== credentialIdOwner)
        assertTrue(
            "AssertionObject must store the synthetic credential ID before cleanup",
            credentialIdOwner.size == CredentialId.CREDENTIAL_ID_SIZE_BYTES &&
                credentialIdOwner.any { it != 0.toByte() },
        )
        heapAuditAssertionObjectOwner = assertion
        heapAuditSession?.checkpoint("active")

        requireNotNull(assertion).clearMemory()
        assertTrue(
            "AssertionObject must zero its mutable authenticator-data owner",
            authDataMarker.all {
                it ==
                    0.toByte()
            },
        )
        assertTrue(
            "AssertionObject must zero its mutable credential-ID owner",
            credentialIdOwner.all { it == 0.toByte() },
        )
        assertTrue("AssertionObject must zero its mutable signature owner", signatureMarker.all { it == 0.toByte() })
        assertion = null
        heapAuditAssertionObjectOwner = null
    }

    @Test
    fun credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val sessionId = InstrumentationRegistry.getArguments().getString("sec065HeapRunId")
        val heapAuditSession = sessionId?.let { HeapAuditCaptureSession(context, it) }
        val positiveControl = sessionId?.let { "SEC065_POSITIVE_CONTROL_$it" }
        heapAuditPositiveControl = positiveControl
        val activityScenario = launchHeapAuditOwnerHostActivity()
        var viewModel: CredentialManagementViewModel? = null
        var credential: PasskeyCredential? = null
        var fixture: SyntheticPasskeyHeapFixture? = null
        var activityClosed = false
        try {
            heapAuditSession?.checkpoint("baseline")
            val runSuffix = sessionId ?: UUID.randomUUID().toString()
            fixture = createSyntheticPasskeyHeapFixture(runSuffix)
            credential = requireNotNull(fixture).credential
            if (heapAuditSession != null && positiveControl != null) {
                heapAuditSession.writeExpectedMarkers(
                    requireNotNull(fixture).expectedMarkers,
                    positiveControl,
                )
            }
            activityScenario.onActivity { activity ->
                val repository =
                    Proxy.newProxyInstance(
                        CredentialRepository::class.java.classLoader,
                        arrayOf(CredentialRepository::class.java),
                    ) { _, method, _ ->
                        when (method.name) {
                            "getPagedCredentials" -> Outcome.Success(emptyList<PasskeyCredential>())
                            "searchCredentials" -> emptyFlow<PasskeyCredential>()
                            "toString" -> "SyntheticHeapAuditCredentialRepository"
                            "hashCode" -> System.identityHashCode(activity)
                            "equals" -> false
                            else -> null
                        }
                    } as CredentialRepository
                val owner =
                    CredentialManagementViewModel(
                        GetAllCredentialsUseCase(repository),
                        SearchCredentialsUseCase(repository),
                        DeleteCredentialUseCase(repository),
                        DeleteAllCredentialsUseCase(repository),
                    )
                viewModel = owner
                activity.viewModelStore.put("synthetic-passkey-owner", owner)
                owner.setCredentials(listOf(requireNotNull(fixture).credential))
            }
            assertTrue(requireNotNull(credential).userName.contentEquals(requireNotNull(fixture).accountMarker))
            assertTrue(requireNotNull(credential).rpId.contentEquals(requireNotNull(fixture).rpMarker))
            assertTrue(requireNotNull(credential).userId.contentEquals(requireNotNull(fixture).userIdMarker))
            // The encoded-ID producer's frame has returned. Drop every fixture String before capture.
            fixture = null
            heapAuditSession?.checkpoint("active")
            activityScenario.close()
            activityClosed = true
            assertTrue(
                "ViewModelStore clearing must erase identifying passkey owners",
                requireNotNull(credential).userName.copyCharacters().all { it == '\u0000' },
            )
            assertTrue(
                "ViewModelStore clearing must erase the credential ID bytes",
                requireNotNull(credential).credentialId.all { it == 0.toByte() },
            )
            assertSensitiveTextCleared(requireNotNull(credential).rpId)
            assertSensitiveTextCleared(requireNotNull(credential).userId)
            assertSensitiveTextCleared(requireNotNull(credential).userDisplayName)
            credential = null
            viewModel = null
            LeakAssertions.assertNoLeaks()
            heapAuditSession?.checkpoint("terminal")
        } finally {
            if (!activityClosed) activityScenario.close()
            credential?.eraseSensitiveText()
            fixture = null
            heapAuditPositiveControl = null
            heapAuditSession?.close()
        }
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
        val options = GetAssertionOptions(RpId(rpMarker), ByteArray(32), null)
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

    private data class SyntheticPasskeyHeapFixture(
        val credential: PasskeyCredential,
        val accountMarker: String,
        val rpMarker: String,
        val userIdMarker: String,
        val expectedMarkers: List<String>,
    )

    /** Builds encoded-ID markers in a short-lived frame so measured captures do not retain its locals. */
    private fun createSyntheticPasskeyHeapFixture(runSuffix: String): SyntheticPasskeyHeapFixture {
        val accountMarker = "SEC065_PASSKEY_ACCOUNT_$runSuffix"
        val rpMarker = "sec065-$runSuffix.example"
        val credentialIdMarker = ("SID$runSuffix" + "XYZAAAAAAA").take(32)
        val idBytes = credentialIdMarker.toByteArray(StandardCharsets.US_ASCII)
        try {
            val credentialId = CredentialId.fromByteArray(idBytes)
            val encodedIdMarker = credentialId.encoded
            val userIdMarker = "user_${credentialId.encoded}"
            val credential =
                PasskeyCredential.createTest(
                    id = credentialId,
                    rpId = RpId(rpMarker),
                    userName = accountMarker,
                )
            return SyntheticPasskeyHeapFixture(
                credential = credential,
                accountMarker = accountMarker,
                rpMarker = rpMarker,
                userIdMarker = userIdMarker,
                expectedMarkers = listOf(accountMarker, rpMarker, userIdMarker, encodedIdMarker, credentialIdMarker),
            )
        } finally {
            idBytes.fill(0)
        }
    }

    @Test
    fun vaultDetailDisposalClearsSyntheticNoteAndStoredItemOwners() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val sessionId = InstrumentationRegistry.getArguments().getString("sec065HeapRunId")
        val heapAuditSession = sessionId?.let { HeapAuditCaptureSession(context, it) }
        val positiveControl = sessionId?.let { "SEC065_POSITIVE_CONTROL_$it" }
        heapAuditPositiveControl = positiveControl
        val activityScenario = launchHeapAuditOwnerHostActivity()
        var notePayload: SecureNotePayload? = null
        var vaultItem: VaultItem? = null
        var viewModel: VaultViewModel? = null
        var activityClosed = false
        try {
            heapAuditSession?.checkpoint("baseline")
            val runSuffix = sessionId ?: UUID.randomUUID().toString()
            var noteTitleMarker: String? = "SEC065_VAULT_NOTE_TITLE_$runSuffix"
            var noteContentMarker: String? = "SEC065_VAULT_NOTE_CONTENT_$runSuffix"
            var fieldNameMarker: String? = "SEC065_VAULT_FIELD_NAME_$runSuffix"
            var fieldValueMarker: String? = "SEC065_VAULT_FIELD_VALUE_$runSuffix"
            var storedTitleMarker: String? = "SEC065_VAULT_STORED_TITLE_$runSuffix"
            var encryptedMarker: String? = "SEC065_VAULT_ENCRYPTED_PAYLOAD_$runSuffix"
            var crdtMarker: String? = "SEC065_VAULT_CRDT_STATE_$runSuffix"
            val customField =
                CustomField(
                    requireNotNull(fieldNameMarker).toCharArray(),
                    requireNotNull(fieldValueMarker).toCharArray(),
                    isConcealed = true,
                )
            val payload =
                SecureNotePayload(
                    requireNotNull(noteTitleMarker).toCharArray(),
                    requireNotNull(noteContentMarker).toCharArray(),
                    listOf(customField),
                )
            val item =
                VaultItem(
                    id = UUID.randomUUID(),
                    type = VaultType.NOTE,
                    title = requireNotNull(storedTitleMarker).toCharArray(),
                    payload = requireNotNull(encryptedMarker).toByteArray(StandardCharsets.UTF_8),
                    crdtState = requireNotNull(crdtMarker).toByteArray(StandardCharsets.UTF_8),
                    dateCreated = "2026-11-17T00:00:00Z",
                    dateModified = "2026-11-17T00:00:00Z",
                    lastBackedUpAt = null,
                    identityId = UUID.randomUUID(),
                )
            notePayload = payload
            vaultItem = item
            if (heapAuditSession != null && positiveControl != null) {
                heapAuditSession.writeExpectedMarkers(
                    listOf(
                        requireNotNull(noteTitleMarker),
                        requireNotNull(noteContentMarker),
                        requireNotNull(fieldNameMarker),
                        requireNotNull(fieldValueMarker),
                        requireNotNull(storedTitleMarker),
                        requireNotNull(encryptedMarker),
                        requireNotNull(crdtMarker),
                    ),
                    positiveControl,
                )
            }
            val storedItem = AtomicReference<VaultItem?>(item)
            val decryptedPayload = AtomicReference<SecureNotePayload?>(payload)
            val service =
                Proxy.newProxyInstance(
                    VaultService::class.java.classLoader,
                    arrayOf(VaultService::class.java),
                ) { _, method, _ ->
                    when (method.name) {
                        "getItems" -> Outcome.Success(listOf(requireNotNull(storedItem.getAndSet(null))))
                        "getItemLabelIds" -> Outcome.Success(emptyList<UUID>())
                        "getLabels" -> Outcome.Success(emptyList<Any>())
                        "toString" -> "SyntheticHeapAuditVaultService"
                        else -> null
                    }
                } as VaultService
            val crypto =
                Proxy.newProxyInstance(
                    VaultCryptoService::class.java.classLoader,
                    arrayOf(VaultCryptoService::class.java),
                ) { _, method, _ ->
                    when (method.name) {
                        "decryptSecureNote" -> Outcome.Success(requireNotNull(decryptedPayload.get()))
                        "toString" -> "SyntheticHeapAuditVaultCryptoService"
                        else -> null
                    }
                } as VaultCryptoService
            val clipboard =
                Proxy.newProxyInstance(
                    ClipboardManagerService::class.java.classLoader,
                    arrayOf(ClipboardManagerService::class.java),
                ) { _, method, _ ->
                    when (method.name) {
                        "toString" -> "SyntheticHeapAuditClipboardService"
                        else -> null
                    }
                } as ClipboardManagerService
            val owner = VaultViewModel(service, clipboard, crypto)
            viewModel = owner
            activityScenario.onActivity { activity ->
                activity.viewModelStore.put("synthetic-vault-owner", owner)
            }
            owner.processIntent(VaultIntent.DecryptItem(item.id))
            runBlocking {
                withTimeout(TEST_TIMEOUT_MILLIS) {
                    owner.state.first { it.selectedSecureNotePayload != null }
                }
            }
            storedItem.set(null)
            decryptedPayload.set(null)
            noteTitleMarker = null
            noteContentMarker = null
            fieldNameMarker = null
            fieldValueMarker = null
            storedTitleMarker = null
            encryptedMarker = null
            crdtMarker = null
            heapAuditSession?.checkpoint("active")

            activityScenario.close()
            activityClosed = true
            heapAuditSession?.checkpoint("disposed")
            assertTrue("Vault note title must be erased on ViewModel disposal", payload.title.all { it == '\u0000' })
            assertTrue(
                "Vault note content must be erased on ViewModel disposal",
                payload.content.all { it == '\u0000' },
            )
            assertTrue(
                "Vault custom-field name must be erased on ViewModel disposal",
                customField.name.all {
                    it ==
                        '\u0000'
                },
            )
            assertTrue(
                "Vault custom-field value must be erased on ViewModel disposal",
                customField.value.all {
                    it ==
                        '\u0000'
                },
            )
            assertTrue("Stored vault title must be erased on ViewModel disposal", item.title.all { it == '\u0000' })
            assertTrue(
                "Stored vault payload bytes must be erased on ViewModel disposal",
                item.payload.all {
                    it ==
                        0.toByte()
                },
            )
            assertTrue(
                "Stored vault CRDT bytes must be erased on ViewModel disposal",
                item.crdtState.all {
                    it ==
                        0.toByte()
                },
            )
            notePayload = null
            vaultItem = null
            viewModel = null
            LeakAssertions.assertNoLeaks()
            heapAuditSession?.checkpoint("terminal")
        } finally {
            if (!activityClosed) activityScenario.close()
            notePayload?.clearMemory()
            vaultItem?.clearMemory()
            heapAuditPositiveControl = null
            heapAuditSession?.close()
        }
    }

    @Test
    fun vaultPasswordAndCardDisposalClearsSyntheticPayloadOwners() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val sessionId = InstrumentationRegistry.getArguments().getString("sec065HeapRunId")
        val heapAuditSession = sessionId?.let { HeapAuditCaptureSession(context, it) }
        val positiveControl = sessionId?.let { "SEC065_POSITIVE_CONTROL_$it" }
        heapAuditPositiveControl = positiveControl
        val activityScenario = launchHeapAuditOwnerHostActivity()
        heapAuditSession?.checkpoint("baseline")
        val runSuffix = sessionId ?: UUID.randomUUID().toString()

        fun marker(label: String) = "SEC065_${label}_$runSuffix"
        val passwordField =
            CustomField(marker("PW_FIELD_NAME").toCharArray(), marker("PW_FIELD_VALUE").toCharArray(), true)
        val cardField = CustomField(marker("CC_FIELD_NAME").toCharArray(), marker("CC_FIELD_VALUE").toCharArray(), true)
        val passwordPayload =
            PasswordPayload(
                marker("PW_TITLE").toCharArray(),
                marker("PW_USERNAME").toCharArray(),
                marker("PW_SECRET").toCharArray(),
                marker("PW_URI").toCharArray(),
                marker("PW_NOTES").toCharArray(),
                listOf(passwordField),
            )
        val cardPayload =
            CreditCardPayload(
                marker("CC_TITLE").toCharArray(),
                marker("CC_CARDHOLDER").toCharArray(),
                marker("CC_NUMBER").toCharArray(),
                marker("CC_EXPIRY").toCharArray(),
                marker("CC_CVV").toCharArray(),
                marker("CC_NOTES").toCharArray(),
                listOf(cardField),
            )
        val passwordItem = syntheticVaultItem(VaultType.PASSWORD, "PW", runSuffix)
        val cardItem = syntheticVaultItem(VaultType.CREDIT_CARD, "CC", runSuffix)
        val (passwordViewModel, releasePasswordHarness) = syntheticVaultViewModel(passwordItem, passwordPayload)
        val (cardViewModel, releaseCardHarness) = syntheticVaultViewModel(cardItem, cardPayload)
        var activityClosed = false
        try {
            if (heapAuditSession != null && positiveControl != null) {
                heapAuditSession.writeExpectedMarkers(
                    listOf(
                        "PW_TITLE",
                        "PW_USERNAME",
                        "PW_SECRET",
                        "PW_URI",
                        "PW_NOTES",
                        "PW_FIELD_NAME",
                        "PW_FIELD_VALUE",
                        "CC_TITLE",
                        "CC_CARDHOLDER",
                        "CC_NUMBER",
                        "CC_EXPIRY",
                        "CC_CVV",
                        "CC_NOTES",
                        "CC_FIELD_NAME",
                        "CC_FIELD_VALUE",
                        "PW_STORED_TITLE",
                        "PW_CIPHERTEXT",
                        "PW_CRDT",
                        "CC_STORED_TITLE",
                        "CC_CIPHERTEXT",
                        "CC_CRDT",
                    ).map(::marker),
                    positiveControl,
                )
            }
            activityScenario.onActivity { activity ->
                activity.viewModelStore.put("synthetic-password-owner", passwordViewModel)
                activity.viewModelStore.put("synthetic-card-owner", cardViewModel)
            }
            passwordViewModel.processIntent(VaultIntent.DecryptItem(passwordItem.id))
            cardViewModel.processIntent(VaultIntent.DecryptItem(cardItem.id))
            runBlocking {
                withTimeout(TEST_TIMEOUT_MILLIS) {
                    passwordViewModel.state.first { it.selectedPasswordPayload != null }
                    cardViewModel.state.first { it.selectedCreditCardPayload != null }
                }
            }
            releasePasswordHarness()
            releaseCardHarness()
            heapAuditSession?.checkpoint("active")

            activityScenario.close()
            activityClosed = true
            heapAuditSession?.checkpoint("disposed")
            assertTrue(passwordPayload.title.all { it == '\u0000' })
            assertTrue(passwordPayload.username.all { it == '\u0000' })
            assertTrue(passwordPayload.password.all { it == '\u0000' })
            assertTrue(passwordPayload.uri.all { it == '\u0000' })
            assertTrue(requireNotNull(passwordPayload.notes).all { it == '\u0000' })
            assertTrue(passwordField.name.all { it == '\u0000' })
            assertTrue(passwordField.value.all { it == '\u0000' })
            assertTrue(cardPayload.title.all { it == '\u0000' })
            assertTrue(cardPayload.cardholderName.all { it == '\u0000' })
            assertTrue(cardPayload.cardNumber.all { it == '\u0000' })
            assertTrue(cardPayload.expirationDate.all { it == '\u0000' })
            assertTrue(cardPayload.cvv.all { it == '\u0000' })
            assertTrue(requireNotNull(cardPayload.notes).all { it == '\u0000' })
            assertTrue(cardField.name.all { it == '\u0000' })
            assertTrue(cardField.value.all { it == '\u0000' })
            assertTrue(passwordItem.title.all { it == '\u0000' })
            assertTrue(passwordItem.payload.all { it == 0.toByte() })
            assertTrue(passwordItem.crdtState.all { it == 0.toByte() })
            assertTrue(cardItem.title.all { it == '\u0000' })
            assertTrue(cardItem.payload.all { it == 0.toByte() })
            assertTrue(cardItem.crdtState.all { it == 0.toByte() })
            LeakAssertions.assertNoLeaks()
            heapAuditSession?.checkpoint("terminal")
        } finally {
            if (!activityClosed) activityScenario.close()
            passwordPayload.clearMemory()
            cardPayload.clearMemory()
            passwordItem.clearMemory()
            cardItem.clearMemory()
            heapAuditPositiveControl = null
            heapAuditSession?.close()
        }
    }

    private fun syntheticVaultItem(
        type: VaultType,
        prefix: String,
        runSuffix: String,
    ): VaultItem =
        VaultItem(
            id = UUID.randomUUID(),
            type = type,
            title = "SEC065_${prefix}_STORED_TITLE_$runSuffix".toCharArray(),
            payload = "SEC065_${prefix}_CIPHERTEXT_$runSuffix".toByteArray(StandardCharsets.UTF_8),
            crdtState = "SEC065_${prefix}_CRDT_$runSuffix".toByteArray(StandardCharsets.UTF_8),
            dateCreated = "2026-11-17T00:00:00Z",
            dateModified = "2026-11-17T00:00:00Z",
            lastBackedUpAt = null,
            identityId = UUID.randomUUID(),
        )

    private fun syntheticVaultViewModel(
        item: VaultItem,
        payload: SensitivePayload,
    ): Pair<VaultViewModel, () -> Unit> {
        val type = item.type
        val storedItem = AtomicReference<VaultItem?>(item)
        val decryptedPayload = AtomicReference<SensitivePayload?>(payload)
        val service =
            Proxy.newProxyInstance(
                VaultService::class.java.classLoader,
                arrayOf(VaultService::class.java),
            ) { _, method, _ ->
                when (method.name) {
                    "getItems" -> Outcome.Success(listOf(requireNotNull(storedItem.getAndSet(null))))
                    "getItemLabelIds" -> Outcome.Success(emptyList<UUID>())
                    "getLabels" -> Outcome.Success(emptyList<Any>())
                    "toString" -> "SyntheticHeapAuditVaultService"
                    else -> null
                }
            } as VaultService
        val crypto =
            Proxy.newProxyInstance(
                VaultCryptoService::class.java.classLoader,
                arrayOf(VaultCryptoService::class.java),
            ) { _, method, _ ->
                val expectedMethod =
                    when (type) {
                        VaultType.PASSWORD -> "decryptPassword"
                        VaultType.CREDIT_CARD -> "decryptCreditCard"
                        VaultType.NOTE -> "decryptSecureNote"
                    }
                if (method.name == expectedMethod) Outcome.Success(requireNotNull(decryptedPayload.get())) else null
            } as VaultCryptoService
        val clipboard =
            Proxy.newProxyInstance(
                ClipboardManagerService::class.java.classLoader,
                arrayOf(ClipboardManagerService::class.java),
            ) { _, method, _ -> if (method.name == "toString") "SyntheticHeapAuditClipboardService" else null }
                as ClipboardManagerService
        return VaultViewModel(service, clipboard, crypto) to {
            storedItem.set(null)
            decryptedPayload.set(null)
        }
    }

    private fun assertSensitiveTextCleared(owner: com.chimali.fido2.domain.model.SensitiveCredentialText) {
        val snapshot = owner.copyCharacters()
        try {
            assertTrue("Sensitive credential text must be zeroed", snapshot.all { it == '\u0000' })
        } finally {
            snapshot.fill('\u0000')
        }
    }

    private fun exerciseSyntheticMnemonicOwnerDisposal(
        heapAuditSession: HeapAuditCaptureSession?,
        positiveControl: String?,
    ) {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val testId = UUID.randomUUID().toString()
        val recoveryFile = File(context.filesDir, "hdk-leakcanary-tests/$testId/user-preferences.pb")
        recoveryFile.parentFile?.mkdirs()
        val dataStore = createUserPreferencesDataStore { recoveryFile.absolutePath }
        val mnemonicGenerator = Bip39MasterSeedGenerator()
        val auditedGenerator = HeapAuditedMasterSeedGenerator(mnemonicGenerator, heapAuditSession)
        val provider: MasterSeedProvider =
            WalletMasterSeedProvider(
                masterSeedGenerator = auditedGenerator,
                dataStore = dataStore,
                encryptionWrapper = EncryptionWrapper(),
                lookupTokenService = HmacMetadataLookupTokenService(),
                encryptedMetadataService = AesGcmEncryptedMetadataService(),
            )
        var importBuffer: CharArray? = null
        val viewModel = DevToolsViewModel(provider)
        val activityScenario = launchHeapAuditOwnerHostActivity()
        var revealedBuffer: CharArray? = null
        var activityClosed = false
        val initialized = CompletableDeferred<Unit>()
        var initializationOwner: Job? = null

        try {
            importBuffer = mnemonicGenerator.generateMnemonic()
            if (heapAuditSession != null && positiveControl != null) {
                heapAuditSession.writeExpectedMarkers(requireNotNull(importBuffer), positiveControl)
            }
            val imported =
                runBlocking {
                    provider.importMnemonic(requireNotNull(importBuffer))
                }
            assertEquals(ImportMnemonicResult.Created, imported)
            assertTrue(
                "The provider must consume and erase import input",
                requireNotNull(importBuffer).all { it == '\u0000' },
            )
            activityScenario.onActivity { activity ->
                activity.viewModelStore.put(VIEW_MODEL_KEY, viewModel)
            }
            initializationOwner =
                CoroutineScope(Dispatchers.IO).launch {
                    provider.withSessionOwner(initialize = true, ownerKind = MasterSeedOwnerKind.FOREGROUND) {
                        val cachedPrk = requireNotNull(provider.getMasterSeed())
                        val cachedParent = requireNotNull(provider.getDeviceKeyPair())
                        try {
                            heapAuditSession?.writeBinaryMarker(cachedPrk)
                            heapAuditSession?.writeBinaryMarker(cachedParent.privateKey)
                        } finally {
                            cachedPrk.fill(0)
                            cachedParent.erasePrivateKey()
                            cachedParent.publicKey.fill(0)
                        }
                        initialized.complete(Unit)
                        awaitCancellation()
                    }
                }
            runBlocking {
                withTimeout(TEST_TIMEOUT_MILLIS) {
                    initialized.await()
                }
            }

            viewModel.onIntent(DevToolsIntent.LoadMnemonic)
            val state =
                runBlocking {
                    withTimeout(TEST_TIMEOUT_MILLIS) {
                        viewModel.state.first { it.mnemonicWords != null }
                    }
                }
            revealedBuffer = requireNotNull(state.mnemonicWords)
            heapAuditSession?.checkpoint("active")

            activityScenario.close()
            activityClosed = true

            assertTrue(
                "Activity ViewModelStore clearing must erase the ViewModel-owned mnemonic",
                requireNotNull(revealedBuffer).all { it == '\u0000' },
            )
            heapAuditSession?.checkpoint("disposed")
        } finally {
            importBuffer?.fill('\u0000')
            if (!activityClosed) activityScenario.close()
            clearAndAssertProviderCacheErased(provider)
            runBlocking { initializationOwner?.cancelAndJoin() }
            recoveryFile.parentFile?.deleteRecursively()
        }
    }

    private fun clearAndAssertProviderCacheErased(provider: MasterSeedProvider) {
        val providerType = provider.javaClass
        val prkField = providerType.getDeclaredField("cachedPrk").apply { isAccessible = true }
        val parentField = providerType.getDeclaredField("cachedParent").apply { isAccessible = true }
        val cachedPrk = prkField.get(provider) as? ByteArray
        val cachedParent = parentField.get(provider) as? HdkKeyPair
        provider.clearSession()
        assertTrue("Wallet PRK cache must be zeroed", cachedPrk == null || cachedPrk.all { it == 0.toByte() })
        assertTrue(
            "Wallet parent private scalar must be zeroed",
            cachedParent == null || cachedParent.privateKey.all { it == 0.toByte() },
        )
        assertTrue("Wallet PRK cache reference must be released", prkField.get(provider) == null)
        assertTrue("Wallet parent cache reference must be released", parentField.get(provider) == null)
    }

    @Test
    fun vaultViewModelDeleteClearsSyntheticListedItemOwners() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val sessionId = InstrumentationRegistry.getArguments().getString("sec065HeapRunId")
        val heapAuditSession = sessionId?.let { HeapAuditCaptureSession(context, it) }
        val positiveControl = sessionId?.let { "SEC065_POSITIVE_CONTROL_$it" }
        val runSuffix = sessionId ?: UUID.randomUUID().toString()
        heapAuditPositiveControl = positiveControl
        var expectedMarkers: List<String>? = null
        try {
            if (heapAuditSession != null && positiveControl != null) {
                expectedMarkers =
                    listOf(
                        "SEC065_VAULT_DELETE_TITLE_$runSuffix",
                        "SEC065_VAULT_DELETE_PAYLOAD_$runSuffix",
                        "SEC065_VAULT_DELETE_CRDT_$runSuffix",
                    )
                heapAuditSession.writeExpectedMarkers(requireNotNull(expectedMarkers), positiveControl)
                expectedMarkers = null
                heapAuditSession.checkpoint("baseline")
            }

            val activityScenario = launchHeapAuditOwnerHostActivity()
            try {
                runBlocking {
                    exerciseSyntheticVaultViewModelDelete(
                        context,
                        heapAuditSession,
                        runSuffix,
                        activityScenario,
                    )
                }
            } finally {
                activityScenario.close()
            }
            heapAuditSession?.checkpoint("terminal")
        } finally {
            expectedMarkers = null
            heapAuditPositiveControl = null
            heapAuditSession?.close()
        }
    }

    private suspend fun exerciseSyntheticVaultViewModelDelete(
        context: android.content.Context,
        heapAuditSession: HeapAuditCaptureSession?,
        runSuffix: String,
        activityScenario: ActivityScenario<out ComponentActivity>,
    ) {
        val testKoin =
            koinApplication {
                val instrumentationContext = InstrumentationRegistry.getInstrumentation().context
                androidContext(context)
                modules(
                    DomainModule().module,
                    DispatchersModule().module,
                    SecurityModule().module,
                    module {
                        single {
                            createUserPreferencesDataStore {
                                instrumentationContext.cacheDir
                                    .resolve("t168-user-preferences-$runSuffix.pb")
                                    .absolutePath
                            }
                        }
                        single { EncryptionWrapper() }
                    },
                    module {
                        single {
                            EncryptedDriverFactory(
                                context = context,
                                masterSeedProvider = get(),
                            )
                        }
                        single {
                            val factory: EncryptedDriverFactory = get()
                            VaultDatabase(
                                factory.createDriver(VaultDatabase.Schema, "t168-vault-heap-$runSuffix.db"),
                            )
                        }
                    },
                    coreDataModule,
                    vaultModule,
                    module { single<MasterSeedProvider> { SyntheticHeapAuditMasterSeedProvider() } },
                )
            }
        val koin = testKoin.koin
        val vaultService = koin.get<VaultService>()
        val database = koin.get<VaultDatabase>()
        val aggregate = koin.get<AggregateService<VaultCommand, VaultState>>(named("vault"))
        val clipboard =
            Proxy.newProxyInstance(
                ClipboardManagerService::class.java.classLoader,
                arrayOf(ClipboardManagerService::class.java),
            ) { _, method, _ ->
                when (method.name) {
                    "toString" -> "SyntheticHeapAuditClipboardService"
                    else -> null
                }
            } as ClipboardManagerService
        val crypto =
            Proxy.newProxyInstance(
                VaultCryptoService::class.java.classLoader,
                arrayOf(VaultCryptoService::class.java),
            ) { _, method, _ ->
                when (method.name) {
                    "toString" -> "SyntheticHeapAuditVaultCryptoService"
                    else -> null
                }
            } as VaultCryptoService
        val itemId = UUID.randomUUID()
        var titleMarker: String? = "SEC065_VAULT_DELETE_TITLE_$runSuffix"
        var payloadMarker: String? = "SEC065_VAULT_DELETE_PAYLOAD_$runSuffix"
        var crdtMarker: String? = "SEC065_VAULT_DELETE_CRDT_$runSuffix"
        var item: VaultItem? =
            VaultItem(
                id = itemId,
                type = VaultType.PASSWORD,
                title = requireNotNull(titleMarker).toCharArray(),
                payload = requireNotNull(payloadMarker).toByteArray(StandardCharsets.US_ASCII),
                crdtState = requireNotNull(crdtMarker).toByteArray(StandardCharsets.US_ASCII),
                dateCreated = "2026-12-01T00:00:00Z",
                dateModified = "2026-12-01T00:00:00Z",
                lastBackedUpAt = null,
                identityId = UUID.randomUUID(),
            )
        var retainedItem: VaultItem? = null
        var viewModel: VaultViewModel? = null
        var cleanupRequired = false

        try {
            assertTrue(database.vaultQueries.get_vault_entry_by_id(itemId.toString()).executeAsOneOrNull() == null)
            cleanupRequired = true
            assertTrue(vaultService.saveItem(requireNotNull(item)) is Outcome.Success)
            assertTrue(database.vaultQueries.get_vault_entry_by_id(itemId.toString()).executeAsOneOrNull() != null)
            assertTrue(requireNotNull(item).title.all { it == '\u0000' })
            assertTrue(requireNotNull(item).payload.all { it == 0.toByte() })
            assertTrue(requireNotNull(item).crdtState.all { it == 0.toByte() })
            item = null

            val owner = VaultViewModel(vaultService, clipboard, crypto)
            viewModel = owner
            activityScenario.onActivity { activity ->
                activity.viewModelStore.put("synthetic-vault-delete-owner", owner)
            }
            owner.processIntent(VaultIntent.LoadItems())
            withTimeout(TEST_TIMEOUT_MILLIS) {
                owner.state.first { state -> state.items.any { it.id == itemId } && !state.isLoading }
            }
            retainedItem =
                owner.state.value.items
                    .single { it.id == itemId }
            heapAuditVaultDeleteItemOwner = requireNotNull(retainedItem)
            heapAuditSession?.checkpoint("active")

            owner.processIntent(VaultIntent.DeleteItem(itemId))
            withTimeout(TEST_TIMEOUT_MILLIS) {
                owner.state.first { state ->
                    state.items.none { it.id == itemId } &&
                        state.mutationState == VaultMutationState.SUCCEEDED &&
                        !state.isLoading
                }
            }
            cleanupRequired = false
            assertTrue(database.vaultQueries.get_vault_entry_by_id(itemId.toString()).executeAsOneOrNull() == null)

            val deletedState = aggregate.getState(itemId.toString()).getOrThrow()
            try {
                assertTrue(deletedState.isDeleted)
            } finally {
                deletedState.clearSensitiveMemory()
            }
            assertTrue(
                "ViewModel deletion must erase the list-owned title",
                requireNotNull(retainedItem).title.all { it == '\u0000' },
            )
            assertTrue(
                "ViewModel deletion must erase the list-owned payload",
                requireNotNull(retainedItem).payload.all { it == 0.toByte() },
            )
            assertTrue(
                "ViewModel deletion must erase the list-owned CRDT state",
                requireNotNull(retainedItem).crdtState.all { it == 0.toByte() },
            )
            retainedItem = null
            heapAuditVaultDeleteItemOwner = null
            titleMarker = null
            payloadMarker = null
            crdtMarker = null
            viewModel = null
            heapAuditSession?.checkpoint("deleted")
        } finally {
            if (cleanupRequired) vaultService.deleteItem(itemId)
            item?.clearMemory()
            item = null
            retainedItem?.clearMemory()
            retainedItem = null
            viewModel = null
            heapAuditVaultDeleteItemOwner = null
            titleMarker = null
            payloadMarker = null
            crdtMarker = null
            testKoin.close()
        }
    }

    private class SyntheticHeapAuditMasterSeedProvider : MasterSeedProvider {
        override suspend fun <T> withSessionOwner(
            initialize: Boolean,
            ownerKind: MasterSeedOwnerKind,
            operation: suspend (generation: Long) -> T,
        ): T = operation(1L)

        override fun cancelSessionOwners(ownerKind: MasterSeedOwnerKind) = Unit

        override fun sessionGeneration(): Long = 1L

        override fun isSessionGenerationCurrent(generation: Long): Boolean = generation == 1L

        override fun clearSession() = Unit

        override suspend fun getMasterSeed(): ByteArray = ByteArray(32) { (it + 1).toByte() }

        override suspend fun getDeviceKeyPair(): HdkKeyPair? = null

        override suspend fun getMnemonic(): CharArray? = null

        override suspend fun importMnemonic(mnemonic: CharArray): ImportMnemonicResult =
            error("The synthetic heap-audit provider does not import wallet material")
    }

    private class HeapAuditedMasterSeedGenerator(
        private val delegate: MasterSeedGenerator,
        private val heapAuditSession: HeapAuditCaptureSession?,
    ) : MasterSeedGenerator {
        private var deriveCount = 0

        override fun generateMnemonic(wordCount: Int): CharArray = delegate.generateMnemonic(wordCount)

        override fun deriveSeed(mnemonic: CharArray): ByteArray {
            val seed = delegate.deriveSeed(mnemonic)
            deriveCount++
            if (deriveCount == 2) {
                try {
                    heapAuditSession?.writeBinaryMarker(seed)
                    heapAuditSession?.checkpoint("derivation")
                } catch (failure: Throwable) {
                    seed.fill(0)
                    throw failure
                }
            }
            return seed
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
                check(codeUnit <= 0x7f) { "Heap audit markers must be ASCII" }
                write(codeUnit)
            }
        }

        private fun FileOutputStream.writeAscii(value: CharArray) {
            for (codeUnit in value) {
                check(codeUnit.code <= 0x7f) { "Heap audit markers must be ASCII" }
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
                SystemClock.sleep(100)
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
