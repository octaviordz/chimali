package com.chimali.di

import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.ChimaliApplication
import com.chimali.core.clipboard.AndroidClipboardManagerService
import com.chimali.core.clipboard.ClipboardManagerService
import com.chimali.core.clipboard.di.ClipboardModule
import com.chimali.core.common.datastore.EncryptionWrapper
import com.chimali.core.common.datastore.createUserPreferencesDataStore
import com.chimali.core.common.di.DispatchersModule
import com.chimali.core.common.result.Outcome
import com.chimali.core.data.di.coreDataModule
import com.chimali.core.database.EncryptedDriverFactory
import com.chimali.core.database.VaultDatabase
import com.chimali.core.database.di.databaseModule
import com.chimali.core.domain.di.DomainModule
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.passkey.PasskeyCommand
import com.chimali.core.domain.eventsourcing.passkey.PasskeyState
import com.chimali.core.domain.eventsourcing.vault.VaultCommand
import com.chimali.core.domain.eventsourcing.vault.VaultState
import com.chimali.core.domain.eventsourcing.vault.clearSensitiveMemory
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.repository.EventStoreRepository
import com.chimali.core.domain.repository.SnapshotRepository
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.security.api.HdkKeyPair
import com.chimali.core.security.api.ImportMnemonicResult
import com.chimali.core.security.api.MasterSeedOwnerKind
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.core.security.di.SecurityModule
import com.chimali.feature.onboarding.di.onboardingModule
import com.chimali.feature.settings.di.settingsModule
import com.chimali.feature.vault.api.VaultItem
import com.chimali.feature.vault.api.VaultService
import com.chimali.feature.vault.api.VaultType
import com.chimali.feature.vault.internal.vaultModule
import com.chimali.fido2.di.Fido2Module
import java.util.UUID
import kotlinx.coroutines.NonCancellable
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withContext
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotSame
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.koin.android.ext.android.getKoin
import org.koin.android.ext.koin.androidContext
import org.koin.core.qualifier.named
import org.koin.dsl.koinApplication
import org.koin.dsl.module
import org.koin.ksp.generated.module

private inline fun <T> withClearedVaultState(
    result: Result<VaultState>,
    block: (VaultState) -> T,
): T {
    val state = result.getOrThrow()
    try {
        return block(state)
    } finally {
        state.clearSensitiveMemory()
    }
}

private inline fun <T> withClearedPasskeyState(
    result: Result<PasskeyState>,
    block: (PasskeyState) -> T,
): T {
    val state = result.getOrThrow()
    try {
        return block(state)
    } finally {
        state.eraseSensitiveMetadata()
    }
}

@RunWith(AndroidJUnit4::class)
class VaultPasskeyWiringTest {
    @Test
    fun ownedAggregateStatesAreClearedAfterSuccessfulAndExceptionalUse() {
        val vaultTitle = "synthetic-title".toCharArray()
        val vaultPayload = byteArrayOf(1, 2, 3)
        val vaultState = VaultState(title = vaultTitle, payload = vaultPayload)
        withClearedVaultState(Result.success(vaultState)) { state ->
            assertTrue(state.title.contentEquals("synthetic-title".toCharArray()))
            assertArrayEquals(byteArrayOf(1, 2, 3), state.payload)
        }
        assertArrayEquals(CharArray(vaultTitle.size), vaultTitle)
        assertArrayEquals(ByteArray(vaultPayload.size), vaultPayload)

        val passkeyRpId = "synthetic.example".toCharArray()
        val passkeyUser = "synthetic-user".toCharArray()
        val passkeyCredentialId = byteArrayOf(4, 5, 6)
        val passkeyState =
            PasskeyState(
                rpId = passkeyRpId,
                userId = passkeyUser,
                credentialId = passkeyCredentialId,
            )
        var callbackThrew = false
        try {
            withClearedPasskeyState(Result.success(passkeyState)) {
                throw IllegalStateException("synthetic callback failure")
            }
        } catch (failure: IllegalStateException) {
            callbackThrew = true
            assertEquals("synthetic callback failure", failure.message)
        }
        assertTrue(callbackThrew)
        assertArrayEquals(CharArray(passkeyRpId.size), passkeyRpId)
        assertArrayEquals(CharArray(passkeyUser.size), passkeyUser)
        assertArrayEquals(ByteArray(passkeyCredentialId.size), passkeyCredentialId)
    }

    @Test
    fun productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder() {
        val application = ApplicationProvider.getApplicationContext<ChimaliApplication>()
        val productionClipboard = application.getKoin().get<ClipboardManagerService>()
        assertTrue(productionClipboard is AndroidClipboardManagerService)

        fun coreModules(testDataStoreModule: org.koin.core.module.Module) =
            listOf(
                DomainModule().module,
                DispatchersModule().module,
                SecurityModule().module,
                testDataStoreModule,
                ClipboardModule().module,
                databaseModule,
                coreDataModule,
            )
        val featureModules = listOf(Fido2Module().module, onboardingModule, settingsModule, vaultModule)

        listOf(true, false).forEachIndexed { index, coreFirst ->
            val cacheDirectory = ApplicationProvider.getApplicationContext<ChimaliApplication>().cacheDir
            val testDataStorePath =
                cacheDirectory
                    .resolve("t168-module-order-$index-${UUID.randomUUID()}.pb")
                    .absolutePath
            val testDataStoreModule =
                module {
                    single { createUserPreferencesDataStore { testDataStorePath } }
                    single { EncryptionWrapper() }
                }
            val modulesInOrder =
                if (coreFirst) {
                    coreModules(testDataStoreModule) + featureModules
                } else {
                    featureModules + coreModules(testDataStoreModule)
                }
            val isolated =
                koinApplication {
                    androidContext(application)
                    modules(modulesInOrder)
                }
            try {
                // Resolve a production platform binding in both module orders, and avoid
                // instantiating stores that would use the application's DataStore file.
                val clipboard = isolated.koin.get<ClipboardManagerService>()
                assertTrue(clipboard is AndroidClipboardManagerService)
            } finally {
                isolated.close()
            }
        }
    }

    @Test
    fun productionGraphKeepsVaultAndPasskeyAggregatesQualified() {
        val isolated = createIsolatedTestGraph()
        try {
            val koin = isolated.koin
            val vault = koin.get<AggregateService<VaultCommand, VaultState>>(named("vault"))
            val passkey = koin.get<AggregateService<PasskeyCommand, PasskeyState>>(named("passkey"))
            val vaultEvents = koin.get<EventStoreRepository>(named("vault"))
            val passkeyEvents = koin.get<EventStoreRepository>(named("passkey"))
            val vaultSnapshots = koin.get<SnapshotRepository>(named("vault"))
            val passkeySnapshots = koin.get<SnapshotRepository>(named("passkey"))

            assertNotSame(vault, passkey)
            assertNotSame(vaultEvents, passkeyEvents)
            assertNotSame(vaultSnapshots, passkeySnapshots)
        } finally {
            isolated.close()
        }
    }

    @Test
    fun productionGraphPersistsVaultTypesAndPasskeyIndependently() =
        runBlocking {
            val isolated = createIsolatedTestGraph()
            try {
                val koin = isolated.koin
                val vault = koin.get<AggregateService<VaultCommand, VaultState>>(named("vault"))
                val passkey = koin.get<AggregateService<PasskeyCommand, PasskeyState>>(named("passkey"))
                val identityId = UUID.randomUUID().toString()
                val vaultIds =
                    listOf(VaultType.PASSWORD, VaultType.CREDIT_CARD, VaultType.NOTE)
                        .associateWith { UUID.randomUUID().toString() }
                val passkeyId = UUID.randomUUID().toString()
                val cleanupFailures = mutableListOf<Throwable>()
                var primaryFailure: Throwable? = null
                var cleanupFailureToThrow: Throwable? = null

                try {
                    vaultIds.forEach { (type, id) ->
                        executeVaultCommandAndClear(
                            vault,
                            id,
                            VaultCommand.Create(id, type.name, type.name, byteArrayOf(1, 2, 3), identityId),
                        )
                    }

                    vaultIds.forEach { (type, id) ->
                        inspectVaultState(vault, id) { reopened ->
                            assertEquals(type.name, reopened.type)
                            assertTrue(reopened.payload.contentEquals(byteArrayOf(1, 2, 3)))
                        }
                    }

                    val passwordId = vaultIds.getValue(VaultType.PASSWORD)
                    executeVaultCommandAndClear(
                        vault,
                        passwordId,
                        VaultCommand.Update(passwordId, title = "updated", payload = byteArrayOf(9)),
                    )
                    inspectVaultState(vault, passwordId) { updated ->
                        assertTrue(updated.title.contentEquals("updated".toCharArray()))
                    }

                    executePasskeyCommandAndClear(
                        passkey,
                        passkeyId,
                        PasskeyCommand.Register(
                            id = passkeyId,
                            rpId = "example.com",
                            userId = "user",
                            userName = "user@example.com",
                            userDisplayName = "User",
                            credentialId = ByteArray(CredentialId.MIN_CREDENTIAL_ID_BYTES) { it.toByte() },
                            publicKey = "public-key",
                            aaguid = "aaguid",
                            signCount = 0,
                            coseAlgorithm = CredentialKeyDescriptor.COSE_ES256,
                            derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
                        ),
                    )
                    executePasskeyCommandAndClear(passkey, passkeyId, PasskeyCommand.Authenticate(passkeyId, 1))
                    inspectPasskeyState(passkey, passkeyId) { state -> assertEquals(1, state.signCount) }
                    inspectVaultState(vault, passwordId) { updated ->
                        assertTrue(updated.title.contentEquals("updated".toCharArray()))
                    }

                    vaultIds.values.forEach { id ->
                        executeVaultCommandAndClear(vault, id, VaultCommand.Delete(id))
                        inspectVaultState(vault, id) { deleted -> assertTrue(deleted.isDeleted) }
                    }
                } catch (failure: Throwable) {
                    primaryFailure = failure
                    throw failure
                } finally {
                    withContext(NonCancellable) {
                        vaultIds.values.forEach { id ->
                            try {
                                executeVaultCommandAndClear(vault, id, VaultCommand.Delete(id))
                            } catch (cleanupFailure: Throwable) {
                                cleanupFailures += cleanupFailure
                            }
                        }
                        try {
                            executePasskeyCommandAndClear(passkey, passkeyId, PasskeyCommand.Delete(passkeyId))
                        } catch (cleanupFailure: Throwable) {
                            cleanupFailures += cleanupFailure
                        }

                        val originalFailure = primaryFailure
                        if (originalFailure != null) cleanupFailures.forEach(originalFailure::addSuppressed)
                        if (originalFailure == null && cleanupFailures.isNotEmpty()) {
                            val firstFailure = cleanupFailures.first()
                            cleanupFailures.drop(1).forEach(firstFailure::addSuppressed)
                            cleanupFailureToThrow = firstFailure
                        }
                    }
                }
                cleanupFailureToThrow?.let { throw it }
                Unit
            } finally {
                isolated.close()
            }
        }

    @Test
    fun productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection() =
        runBlocking {
            val isolated = createIsolatedTestGraph()
            try {
                val koin = isolated.koin
                val vaultService = koin.get<VaultService>()
                val aggregate = koin.get<AggregateService<VaultCommand, VaultState>>(named("vault"))
                val itemId = UUID.randomUUID()
                val item =
                    VaultItem(
                        id = itemId,
                        type = VaultType.PASSWORD,
                        title = "synthetic-t168-delete-marker".toCharArray(),
                        payload = byteArrayOf(0x53, 0x59, 0x4E, 0x54, 0x48),
                        crdtState = byteArrayOf(0x43, 0x52, 0x44, 0x54),
                        dateCreated = "2026-12-01T00:00:00Z",
                        dateModified = "2026-12-01T00:00:00Z",
                        lastBackedUpAt = null,
                        identityId = UUID.randomUUID(),
                    )
                var cleanupRequired = false

                try {
                    assertFalse(containsVaultItem(vaultService, itemId))
                    cleanupRequired = true
                    assertTrue(vaultService.saveItem(item) is Outcome.Success)
                    assertTrue(item.title.all { it == '\u0000' })
                    assertTrue(item.payload.all { it == 0.toByte() })
                    assertTrue(item.crdtState.all { it == 0.toByte() })
                    assertTrue(containsVaultItem(vaultService, itemId))

                    assertTrue(vaultService.deleteItem(itemId) is Outcome.Success)
                    cleanupRequired = false
                    assertFalse(containsVaultItem(vaultService, itemId))

                    val deletedState = aggregate.getState(itemId.toString()).getOrThrow()
                    try {
                        assertTrue(deletedState.isDeleted)
                    } finally {
                        deletedState.clearSensitiveMemory()
                    }
                } finally {
                    try {
                        if (cleanupRequired) vaultService.deleteItem(itemId)
                    } finally {
                        item.clearMemory()
                    }
                }
            } finally {
                isolated.close()
            }
        }

    private fun createIsolatedTestGraph() =
        koinApplication {
            val application = ApplicationProvider.getApplicationContext<ChimaliApplication>()
            val instrumentationContext = InstrumentationRegistry.getInstrumentation().context
            val runId = UUID.randomUUID().toString()
            androidContext(application)
            modules(
                DomainModule().module,
                DispatchersModule().module,
                SecurityModule().module,
                module {
                    single {
                        createUserPreferencesDataStore {
                            instrumentationContext.cacheDir.resolve("t168-user-preferences-$runId.pb").absolutePath
                        }
                    }
                    single { EncryptionWrapper() }
                },
                module {
                    single {
                        EncryptedDriverFactory(
                            context = application,
                            masterSeedProvider = get(),
                        )
                    }
                    single {
                        val factory: EncryptedDriverFactory = get()
                        VaultDatabase(factory.createDriver(VaultDatabase.Schema, "t168-vault-$runId.db"))
                    }
                },
                coreDataModule,
                Fido2Module().module,
                onboardingModule,
                settingsModule,
                vaultModule,
                module { single<MasterSeedProvider> { SyntheticTestMasterSeedProvider() } },
            )
        }

    private suspend fun executeVaultCommandAndClear(
        vault: AggregateService<VaultCommand, VaultState>,
        id: String,
        command: VaultCommand,
    ) {
        vault.execute(id, command).getOrThrow().clearSensitiveMemory()
    }

    private suspend fun inspectVaultState(
        vault: AggregateService<VaultCommand, VaultState>,
        id: String,
        inspect: (VaultState) -> Unit,
    ) {
        val state = vault.getState(id).getOrThrow()
        try {
            inspect(state)
        } finally {
            state.clearSensitiveMemory()
        }
    }

    private suspend fun executePasskeyCommandAndClear(
        passkey: AggregateService<PasskeyCommand, PasskeyState>,
        id: String,
        command: PasskeyCommand,
    ) {
        passkey.execute(id, command).getOrThrow().eraseSensitiveMetadata()
    }

    private suspend fun inspectPasskeyState(
        passkey: AggregateService<PasskeyCommand, PasskeyState>,
        id: String,
        inspect: (PasskeyState) -> Unit,
    ) {
        val state = passkey.getState(id).getOrThrow()
        try {
            inspect(state)
        } finally {
            state.eraseSensitiveMetadata()
        }
    }

    private class SyntheticTestMasterSeedProvider : MasterSeedProvider {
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
            error("The synthetic T168 graph does not import wallet material")
    }

    private suspend fun containsVaultItem(
        vaultService: VaultService,
        itemId: UUID,
    ): Boolean {
        val result = vaultService.getItems(null)
        assertTrue("Vault item lookup should succeed", result is Outcome.Success)
        val items = (result as Outcome.Success).data
        return try {
            items.any { it.id == itemId }
        } finally {
            items.forEach(VaultItem::clearMemory)
        }
    }
}
