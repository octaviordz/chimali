package com.chimali.di

import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import com.chimali.ChimaliApplication
import com.chimali.core.clipboard.AndroidClipboardManagerService
import com.chimali.core.clipboard.ClipboardManagerService
import com.chimali.core.clipboard.di.ClipboardModule
import com.chimali.core.common.di.DispatchersModule
import com.chimali.core.common.di.dataStoreModule
import com.chimali.core.data.di.coreDataModule
import com.chimali.core.database.di.databaseModule
import com.chimali.core.domain.di.DomainModule
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.passkey.PasskeyCommand
import com.chimali.core.domain.eventsourcing.passkey.PasskeyState
import com.chimali.core.domain.eventsourcing.vault.VaultCommand
import com.chimali.core.domain.eventsourcing.vault.VaultState
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.repository.EventStoreRepository
import com.chimali.core.domain.repository.SnapshotRepository
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.security.di.SecurityModule
import com.chimali.feature.onboarding.di.onboardingModule
import com.chimali.feature.settings.di.settingsModule
import com.chimali.feature.vault.api.VaultType
import com.chimali.feature.vault.internal.vaultModule
import com.chimali.fido2.di.Fido2Module
import java.util.UUID
import kotlinx.coroutines.NonCancellable
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withContext
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotSame
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.koin.android.ext.android.getKoin
import org.koin.android.ext.koin.androidContext
import org.koin.core.qualifier.named
import org.koin.dsl.koinApplication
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
        val coreModules =
            listOf(
                DomainModule().module,
                DispatchersModule().module,
                SecurityModule().module,
                dataStoreModule,
                ClipboardModule().module,
                databaseModule,
                coreDataModule,
            )
        val featureModules = listOf(Fido2Module().module, onboardingModule, settingsModule, vaultModule)

        listOf(coreModules + featureModules, featureModules + coreModules).forEach { modulesInOrder ->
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
        val application = ApplicationProvider.getApplicationContext<ChimaliApplication>()
        val koin = application.getKoin()
        val vault = koin.get<AggregateService<VaultCommand, VaultState>>(named("vault"))
        val passkey = koin.get<AggregateService<PasskeyCommand, PasskeyState>>(named("passkey"))
        val vaultEvents = koin.get<EventStoreRepository>(named("vault"))
        val passkeyEvents = koin.get<EventStoreRepository>(named("passkey"))
        val vaultSnapshots = koin.get<SnapshotRepository>(named("vault"))
        val passkeySnapshots = koin.get<SnapshotRepository>(named("passkey"))

        assertNotSame(vault, passkey)
        assertNotSame(vaultEvents, passkeyEvents)
        assertNotSame(vaultSnapshots, passkeySnapshots)
    }

    @Test
    fun productionGraphPersistsVaultTypesAndPasskeyIndependently() =
        runBlocking {
            val application = ApplicationProvider.getApplicationContext<ChimaliApplication>()
            val koin = application.getKoin()
            val vault = koin.get<AggregateService<VaultCommand, VaultState>>(named("vault"))
            val passkey = koin.get<AggregateService<PasskeyCommand, PasskeyState>>(named("passkey"))
            val identityId = UUID.randomUUID().toString()
            val vaultIds =
                listOf(VaultType.PASSWORD, VaultType.CREDIT_CARD, VaultType.NOTE)
                    .associateWith { UUID.randomUUID().toString() }
            val passkeyId = UUID.randomUUID().toString()
            val attemptedVaultIds = mutableSetOf<String>()
            val deletedVaultIds = mutableSetOf<String>()
            val cleanupFailures = mutableListOf<Throwable>()
            var passkeyRegistrationAttempted = false
            var primaryFailure: Throwable? = null

            try {
                vaultIds.forEach { (type, id) ->
                    attemptedVaultIds += id
                    withClearedVaultState(
                        vault.execute(
                            id,
                            VaultCommand.Create(id, type.name, type.name, byteArrayOf(1, 2, 3), identityId),
                        ),
                    ) {}
                }

                vaultIds.forEach { (type, id) ->
                    withClearedVaultState(vault.getState(id)) { reopened ->
                        assertEquals(type.name, reopened.type)
                        assertTrue(reopened.payload.contentEquals(byteArrayOf(1, 2, 3)))
                    }
                }

                val passwordId = vaultIds.getValue(VaultType.PASSWORD)
                withClearedVaultState(
                    vault.execute(
                        passwordId,
                        VaultCommand.Update(passwordId, title = "updated", payload = byteArrayOf(9)),
                    ),
                ) {}
                withClearedVaultState(vault.getState(passwordId)) { updated ->
                    assertTrue(updated.title.contentEquals("updated".toCharArray()))
                }

                passkeyRegistrationAttempted = true
                withClearedPasskeyState(
                    passkey.execute(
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
                    ),
                ) {}
                withClearedPasskeyState(passkey.execute(passkeyId, PasskeyCommand.Authenticate(passkeyId, 1))) {}
                withClearedPasskeyState(passkey.getState(passkeyId)) { passkeyState ->
                    assertEquals(1, passkeyState.signCount)
                }
                withClearedVaultState(vault.getState(passwordId)) { updated ->
                    assertTrue(updated.title.contentEquals("updated".toCharArray()))
                }

                vaultIds.values.forEach { id ->
                    withClearedVaultState(vault.execute(id, VaultCommand.Delete(id))) {}
                    deletedVaultIds += id
                    withClearedVaultState(vault.getState(id)) { deleted ->
                        assertTrue(deleted.isDeleted)
                    }
                }
            } catch (failure: Throwable) {
                primaryFailure = failure
                throw failure
            } finally {
                withContext(NonCancellable) {
                    attemptedVaultIds
                        .filterNot(deletedVaultIds::contains)
                        .forEach { id ->
                            try {
                                withClearedVaultState(vault.execute(id, VaultCommand.Delete(id))) {}
                            } catch (cleanupFailure: Throwable) {
                                cleanupFailures += cleanupFailure
                            }
                        }
                    if (passkeyRegistrationAttempted) {
                        try {
                            withClearedPasskeyState(passkey.execute(passkeyId, PasskeyCommand.Delete(passkeyId))) {}
                        } catch (cleanupFailure: Throwable) {
                            cleanupFailures += cleanupFailure
                        }
                    }

                    val originalFailure = primaryFailure
                    if (originalFailure != null) {
                        cleanupFailures.forEach(originalFailure::addSuppressed)
                    }
                }
            }

            if (primaryFailure == null && cleanupFailures.isNotEmpty()) {
                val firstFailure = cleanupFailures.first()
                cleanupFailures.drop(1).forEach(firstFailure::addSuppressed)
                throw firstFailure
            }
        }
}
