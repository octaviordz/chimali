package com.chimali.fido2.data.database

import app.cash.sqldelight.driver.jdbc.sqlite.JdbcSqliteDriver
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertNull
import kotlinx.coroutines.test.runTest

/** Exercises the generated SQLDelight queries against SQLite instead of testing only domain models. */
class SensitiveSqlDelightQueriesTest {
    @Test
    fun `consent queries bind and return blob RP identifiers and nullable text metadata`() =
        runTest {
            val driver = JdbcSqliteDriver(JdbcSqliteDriver.IN_MEMORY)
            try {
                Fido2Database.Schema.create(driver)
                val database = Fido2Database(driver)
                val rpId = byteArrayOf(0x68, 0x74, 0x74, 0x70, 0x73)
                val rpIndex = byteArrayOf(1, 3, 5)
                val queries = database.userConsentRecordQueries

                queries.insert(
                    id = "synthetic-consent",
                    created_at = 1L,
                    timestamp = 2L,
                    updated_at = 3L,
                    biometric_used = 0L,
                    credential_id = "synthetic-credential",
                    device_id = "synthetic-device",
                    ip_address = "192.0.2.42",
                    operation_type = "AUTHENTICATION",
                    pin_used = 0L,
                    rp_id = rpId,
                    rp_id_index = rpIndex,
                    user_agent = "synthetic-agent",
                )

                val row = queries.select_by_id("synthetic-consent").executeAsOne()
                val returnedRpId: ByteArray = row.rp_id
                val returnedRpIndex: ByteArray? = row.rp_id_index
                val returnedCredentialId: String? = row.credential_id
                val returnedDeviceId: String? = row.device_id
                val returnedIpAddress: String? = row.ip_address
                val returnedUserAgent: String? = row.user_agent
                assertContentEquals(rpId, returnedRpId)
                assertContentEquals(rpIndex, returnedRpIndex)
                assertEquals("synthetic-credential", returnedCredentialId)
                assertEquals("synthetic-device", returnedDeviceId)
                assertEquals("192.0.2.42", returnedIpAddress)
                assertEquals("synthetic-agent", returnedUserAgent)

                queries.delete_by_id("synthetic-consent")
                assertEquals(0L, queries.count_all().executeAsOne())
            } finally {
                driver.close()
            }
        }

    @Test
    fun `relying party queries retain BLOB-backed identifiers and names and omit removed top query`() =
        runTest {
            val driver = JdbcSqliteDriver(JdbcSqliteDriver.IN_MEMORY)
            try {
                Fido2Database.Schema.create(driver)
                val queries = Fido2Database(driver).relyingPartyQueries
                val id = "https://synthetic.example".encodeToByteArray()
                val name = "Synthetic RP".encodeToByteArray()
                val encryptedMetadata = byteArrayOf(7, 8, 9)

                queries.insert(
                    id = id,
                    created_at = 1L,
                    last_used_at = null,
                    updated_at = 1L,
                    credential_count = 1L,
                    encrypted_metadata = encryptedMetadata,
                    icon_url = null,
                    is_blocked = 0L,
                    name = name,
                )

                val row = queries.select_by_id(id).executeAsOne()
                val returnedId: ByteArray = row.id
                val returnedName: ByteArray = row.name
                val returnedMetadata: ByteArray? = row.encrypted_metadata
                assertContentEquals(id, returnedId)
                assertContentEquals(name, returnedName)
                assertContentEquals(encryptedMetadata, returnedMetadata)
                assertNull(row.last_used_at)
                assertFalse(RelyingPartyQueries::class.java.methods.any { it.name == "get_top_relying_parties" })
            } finally {
                driver.close()
            }
        }

    @Test
    fun `passkey queries return identifying RP and user projections as BLOBs`() =
        runTest {
            val driver = JdbcSqliteDriver(JdbcSqliteDriver.IN_MEMORY)
            try {
                Fido2Database.Schema.create(driver)
                val queries = Fido2Database(driver).passkeyCredentialQueries
                val rpId = "https://synthetic.example".encodeToByteArray()
                val rpName = "Synthetic RP".encodeToByteArray()
                val userId = "synthetic-user".encodeToByteArray()
                val userName = "synthetic-name".encodeToByteArray()
                val displayName = "Synthetic User".encodeToByteArray()
                val rpIndex = byteArrayOf(2, 4, 6)
                val userIndex = byteArrayOf(1, 5, 9)

                queries.insert(
                    id = "synthetic-passkey",
                    created_at = 1L,
                    last_used_at = 2L,
                    updated_at = 3L,
                    aaguid = "synthetic-aaguid",
                    cose_algorithm = -7L,
                    credential_id = "synthetic-credential",
                    cred_protect_policy = 1L,
                    derivation_profile = "P256",
                    encrypted_metadata = byteArrayOf(3, 2, 1),
                    label = "Synthetic credential",
                    public_key = "synthetic-public-key",
                    rp_id = rpId,
                    rp_id_index = rpIndex,
                    rp_name = rpName,
                    sign_count = 0L,
                    user_display_name = displayName,
                    user_id = userId,
                    user_id_index = userIndex,
                    user_name = userName,
                )

                val row = queries.select_by_id("synthetic-passkey").executeAsOne()
                val returnedRpId: ByteArray = row.rp_id
                val returnedRpName: ByteArray = row.rp_name
                val returnedUserId: ByteArray = row.user_id
                val returnedUserName: ByteArray = row.user_name
                val returnedDisplayName: ByteArray = row.user_display_name
                val returnedRpIndex: ByteArray? = row.rp_id_index
                val returnedUserIndex: ByteArray? = row.user_id_index
                assertContentEquals(rpId, returnedRpId)
                assertContentEquals(rpName, returnedRpName)
                assertContentEquals(userId, returnedUserId)
                assertContentEquals(userName, returnedUserName)
                assertContentEquals(displayName, returnedDisplayName)
                assertContentEquals(rpIndex, returnedRpIndex)
                assertContentEquals(userIndex, returnedUserIndex)
            } finally {
                driver.close()
            }
        }
}
