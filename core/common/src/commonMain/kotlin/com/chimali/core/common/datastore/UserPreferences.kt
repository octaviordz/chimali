package com.chimali.core.common.datastore

import com.chimali.core.common.annotation.Req
import kotlinx.serialization.ExperimentalSerializationApi
import kotlinx.serialization.Serializable
import kotlinx.serialization.protobuf.ProtoNumber

@OptIn(ExperimentalSerializationApi::class)
@Serializable
data class UserPreferences(
    @ProtoNumber(1)
    val migrationVersion: Int = 0,
    @ProtoNumber(2)
    val migrationCompleted: Boolean = false,
    @ProtoNumber(3)
    val encryptedWalletSeed: String = "",
    @ProtoNumber(4)
    val maxCredentialCount: Int = 0,
    @ProtoNumber(5)
    val onboardingCompleted: Boolean = false,
    @ProtoNumber(6)
    val vaultFeatureEnabled: Boolean = false,
    @ProtoNumber(7)
    val passkeyAuthenticatorFeatureEnabled: Boolean = false,
    @ProtoNumber(8)
    val lastVisitedMainScreen: String = "",
    @ProtoNumber(9)
    @Req("FR-BT-SEL-010", "TR-BT-SEL-010")
    val bluetoothTransport: String = "fido_ble",
    @ProtoNumber(10)
    @Req("FR-BT-SEL-010", "TR-BT-SEL-010")
    val bluetoothTransportSelectedAtEpochMillis: Long = 0L,
    /** Mutable encrypted recovery payload. Field 3 is retained only for one-time legacy migration. */
    @ProtoNumber(11)
    val encryptedWalletSeedCiphertext: ByteArray = byteArrayOf(),
) {
    override fun equals(other: Any?): Boolean =
        this === other ||
            (
                other is UserPreferences &&
                    migrationVersion == other.migrationVersion &&
                    migrationCompleted == other.migrationCompleted &&
                    encryptedWalletSeed == other.encryptedWalletSeed &&
                    maxCredentialCount == other.maxCredentialCount &&
                    onboardingCompleted == other.onboardingCompleted &&
                    vaultFeatureEnabled == other.vaultFeatureEnabled &&
                    passkeyAuthenticatorFeatureEnabled == other.passkeyAuthenticatorFeatureEnabled &&
                    lastVisitedMainScreen == other.lastVisitedMainScreen &&
                    bluetoothTransport == other.bluetoothTransport &&
                    bluetoothTransportSelectedAtEpochMillis == other.bluetoothTransportSelectedAtEpochMillis &&
                    encryptedWalletSeedCiphertext.contentEquals(other.encryptedWalletSeedCiphertext)
            )

    override fun hashCode(): Int {
        var result = migrationVersion
        result = 31 * result + migrationCompleted.hashCode()
        result = 31 * result + encryptedWalletSeed.hashCode()
        result = 31 * result + maxCredentialCount
        result = 31 * result + onboardingCompleted.hashCode()
        result = 31 * result + vaultFeatureEnabled.hashCode()
        result = 31 * result + passkeyAuthenticatorFeatureEnabled.hashCode()
        result = 31 * result + lastVisitedMainScreen.hashCode()
        result = 31 * result + bluetoothTransport.hashCode()
        result = 31 * result + bluetoothTransportSelectedAtEpochMillis.hashCode()
        result = 31 * result + encryptedWalletSeedCiphertext.contentHashCode()
        return result
    }

    /** Avoid exposing persisted recovery ciphertext through generated data-class diagnostics. */
    override fun toString(): String =
        "UserPreferences(" +
            "migrationVersion=$migrationVersion, " +
            "migrationCompleted=$migrationCompleted, " +
            "encryptedWalletSeed=<redacted>, " +
            "maxCredentialCount=$maxCredentialCount, " +
            "onboardingCompleted=$onboardingCompleted, " +
            "vaultFeatureEnabled=$vaultFeatureEnabled, " +
            "passkeyAuthenticatorFeatureEnabled=$passkeyAuthenticatorFeatureEnabled, " +
            "lastVisitedMainScreen=$lastVisitedMainScreen, " +
            "bluetoothTransport=$bluetoothTransport, " +
            "bluetoothTransportSelectedAtEpochMillis=$bluetoothTransportSelectedAtEpochMillis, " +
            "encryptedWalletSeedCiphertext=<redacted>)"
}
