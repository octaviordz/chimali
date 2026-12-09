package com.chimali.core.common.datastore

import androidx.datastore.core.CorruptionException
import com.chimali.core.common.annotation.Req
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertFalse
import kotlin.test.assertNull
import kotlin.test.assertTrue
import kotlinx.coroutines.test.runTest
import okio.Buffer

class UserPreferencesSerializerTest {
    @Test
    fun diagnosticsRedactEncryptedWalletSeed() {
        val marker = "synthetic-encrypted-recovery-marker"
        val ciphertextMarker = marker.encodeToByteArray()

        val diagnostic =
            UserPreferences(
                encryptedWalletSeed = marker,
                encryptedWalletSeedCiphertext = ciphertextMarker,
            ).toString()

        assertFalse(diagnostic.contains(marker))
        assertTrue(diagnostic.contains("encryptedWalletSeed=<redacted>"))
        assertTrue(diagnostic.contains("encryptedWalletSeedCiphertext=<redacted>"))
    }

    @Test
    fun testSerializationAndDeserialization() =
        runTest {
            val original =
                UserPreferences(
                    migrationVersion = 1,
                    migrationCompleted = true,
                    encryptedWalletSeed = "encrypted_seed_data",
                    maxCredentialCount = 10,
                )

            val buffer = Buffer()
            UserPreferencesSerializer.writeTo(original, buffer)

            val deserialized = UserPreferencesSerializer.readFrom(buffer)
            assertEquals(original, deserialized)
        }

    @Test
    fun encryptedRecoveryCiphertextUsesMutableBytesAndRoundTripsByContent() =
        runTest {
            val marker = "synthetic-ciphertext-marker".encodeToByteArray()
            val original = UserPreferences(encryptedWalletSeedCiphertext = marker)
            val buffer = Buffer()

            UserPreferencesSerializer.writeTo(original, buffer)
            val deserialized = UserPreferencesSerializer.readFrom(buffer)

            assertContentEquals(marker, deserialized.encryptedWalletSeedCiphertext)
            assertTrue(deserialized.encryptedWalletSeed.isEmpty())
            assertEquals(original, deserialized)
            marker.fill(0)
            deserialized.encryptedWalletSeedCiphertext.fill(0)
        }

    @Test
    @Req("FR-BT-SEL-010", "TR-BT-SEL-010")
    fun testDefaultValue() {
        val default = UserPreferencesSerializer.defaultValue
        assertEquals(0, default.migrationVersion)
        assertFalse(default.migrationCompleted)
        assertEquals("", default.encryptedWalletSeed)
        assertTrue(default.encryptedWalletSeedCiphertext.isEmpty())
        assertEquals(0, default.maxCredentialCount)
        assertEquals("fido_ble", default.bluetoothTransport)
        assertEquals(0L, default.bluetoothTransportSelectedAtEpochMillis)
    }

    @Test
    @Req("FR-BT-SEL-010", "TR-BT-SEL-010")
    fun testTransportRoundTripSerialization() =
        runTest {
            val original =
                UserPreferences(
                    migrationVersion = 2,
                    migrationCompleted = true,
                    encryptedWalletSeed = "seed_data",
                    maxCredentialCount = 5,
                    onboardingCompleted = true,
                    vaultFeatureEnabled = true,
                    passkeyAuthenticatorFeatureEnabled = true,
                    lastVisitedMainScreen = "home",
                    bluetoothTransport = "classic_hid",
                    bluetoothTransportSelectedAtEpochMillis = 1712000000000L,
                )

            val buffer = Buffer()
            UserPreferencesSerializer.writeTo(original, buffer)

            val deserialized = UserPreferencesSerializer.readFrom(buffer)
            assertEquals(original, deserialized)
            assertEquals("classic_hid", deserialized.bluetoothTransport)
            assertEquals(1712000000000L, deserialized.bluetoothTransportSelectedAtEpochMillis)
        }

    @Test
    @Req("FR-BT-SEL-020", "TR-BT-SEL-010")
    fun testUnrelatedFieldPreservation() =
        runTest {
            val baseline =
                UserPreferences(
                    migrationVersion = 3,
                    migrationCompleted = true,
                    encryptedWalletSeed = "wallet_seed_secure",
                    maxCredentialCount = 100,
                    onboardingCompleted = true,
                    vaultFeatureEnabled = true,
                    passkeyAuthenticatorFeatureEnabled = true,
                    lastVisitedMainScreen = "vault",
                    bluetoothTransport = "fido_ble",
                    bluetoothTransportSelectedAtEpochMillis = 0L,
                )

            val updated =
                baseline.copy(
                    bluetoothTransport = "classic_hid",
                    bluetoothTransportSelectedAtEpochMillis = 1700000000000L,
                )

            val buffer = Buffer()
            UserPreferencesSerializer.writeTo(updated, buffer)
            val deserialized = UserPreferencesSerializer.readFrom(buffer)

            assertEquals(3, deserialized.migrationVersion)
            assertEquals(true, deserialized.migrationCompleted)
            assertEquals("wallet_seed_secure", deserialized.encryptedWalletSeed)
            assertEquals(100, deserialized.maxCredentialCount)
            assertEquals(true, deserialized.onboardingCompleted)
            assertEquals(true, deserialized.vaultFeatureEnabled)
            assertEquals(true, deserialized.passkeyAuthenticatorFeatureEnabled)
            assertEquals("vault", deserialized.lastVisitedMainScreen)
            assertEquals("classic_hid", deserialized.bluetoothTransport)
            assertEquals(1700000000000L, deserialized.bluetoothTransportSelectedAtEpochMillis)
        }

    @Test
    @Req("FR-BT-SEL-010", "TR-BT-SEL-010")
    fun testLosslessUnknownTransportSerialization() =
        runTest {
            val original =
                UserPreferences(
                    bluetoothTransport = "unknown_future_transport_mode",
                    bluetoothTransportSelectedAtEpochMillis = 42L,
                )

            val buffer = Buffer()
            UserPreferencesSerializer.writeTo(original, buffer)

            val deserialized = UserPreferencesSerializer.readFrom(buffer)
            assertEquals("unknown_future_transport_mode", deserialized.bluetoothTransport)
            assertEquals(42L, deserialized.bluetoothTransportSelectedAtEpochMillis)
        }

    @Test
    fun malformedInputReturnsSanitizedCorruptionError() =
        runTest {
            val source = Buffer().write(byteArrayOf(0xFF.toByte()))

            val error =
                assertFailsWith<CorruptionException> {
                    UserPreferencesSerializer.readFrom(source)
                }

            assertEquals("Cannot read proto.", error.message)
            assertNull(error.cause)
        }

    @Test
    fun temporarySerializedBytesAreClearedAfterSuccessfulUse() {
        val bytes = byteArrayOf(0x53, 0x45, 0x43)

        val result = withClearedBytes(bytes) { it.size }

        assertEquals(3, result)
        assertTrue(bytes.all { it == 0.toByte() })
    }

    @Test
    fun temporarySerializedBytesAreClearedWhenUseThrows() {
        val bytes = byteArrayOf(0x53, 0x45, 0x43)

        assertFailsWith<IllegalStateException> {
            withClearedBytes(bytes) { throw IllegalStateException("synthetic failure") }
        }

        assertTrue(bytes.all { it == 0.toByte() })
    }
}
