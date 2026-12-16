package com.chimali.fido2.data.database

import app.cash.sqldelight.db.QueryResult
import app.cash.sqldelight.driver.jdbc.sqlite.JdbcSqliteDriver
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertTrue

/** Exercises the generated SQLDelight schema against SQLite, including its logical cleanup query. */
class DatabaseSchemaTest {
    @Test
    fun `schema creates expected tables sensitive blob columns indexes and views`() {
        val driver = JdbcSqliteDriver(JdbcSqliteDriver.IN_MEMORY)
        try {
            Fido2Database.Schema.create(driver)

            assertEquals(
                setOf(
                    "passkey_credential",
                    "relying_party",
                    "user_consent_record",
                    "bluetooth_hid_session",
                    "event_store",
                    "snapshot_store",
                    "paired_device",
                ),
                schemaObjects(driver, "table"),
            )
            assertEquals(
                listOf(
                    "id",
                    "created_at",
                    "last_used_at",
                    "updated_at",
                    "aaguid",
                    "cose_algorithm",
                    "credential_id",
                    "cred_protect_policy",
                    "derivation_profile",
                    "encrypted_metadata",
                    "label",
                    "public_key",
                    "rp_id",
                    "rp_id_index",
                    "rp_name",
                    "sign_count",
                    "user_display_name",
                    "user_id",
                    "user_id_index",
                    "user_name",
                ),
                tableColumns(driver, "passkey_credential"),
            )
            assertEquals("BLOB", columnType(driver, "passkey_credential", "rp_id"))
            assertEquals("BLOB", columnType(driver, "passkey_credential", "user_id"))
            assertEquals("BLOB", columnType(driver, "passkey_credential", "encrypted_metadata"))
            assertEquals("BLOB", columnType(driver, "user_consent_record", "rp_id"))
            assertEquals("BLOB", columnType(driver, "event_store", "payload"))
            assertEquals("BLOB", columnType(driver, "snapshot_store", "payload"))
            assertEquals(
                setOf(
                    "idx_passkey_credential_rp_id",
                    "idx_passkey_credential_user_id",
                    "idx_passkey_credential_rp_id_index",
                    "idx_passkey_credential_user_id_index",
                    "idx_user_consent_record_rp_id",
                    "idx_user_consent_record_rp_id_index",
                    "idx_user_consent_record_timestamp",
                    "idx_bluetooth_hid_session_is_active",
                ),
                schemaObjects(driver, "index"),
            )
            assertEquals(
                setOf("credential_summary", "relying_party_stats"),
                schemaObjects(driver, "view"),
            )
            assertTrue(
                foreignKeyTargetColumns(driver, "user_consent_record").contains("relying_party.id"),
            )
        } finally {
            driver.close()
        }
    }

    @Test
    fun `deleting relying party cascades its consent rows`() {
        val driver = JdbcSqliteDriver(JdbcSqliteDriver.IN_MEMORY)
        try {
            Fido2Database.Schema.create(driver)
            driver.execute(null, "PRAGMA foreign_keys = ON", 0)
            val database = Fido2Database(driver)
            val rpId = "https://schema.example".encodeToByteArray()

            database.relyingPartyQueries.insert(
                id = rpId,
                created_at = 1L,
                last_used_at = null,
                updated_at = 1L,
                credential_count = 0L,
                encrypted_metadata = null,
                icon_url = null,
                is_blocked = 0L,
                name = "Schema RP".encodeToByteArray(),
            )
            database.userConsentRecordQueries.insert(
                id = "schema-consent",
                created_at = 1L,
                timestamp = 1L,
                updated_at = 1L,
                biometric_used = 0L,
                credential_id = null,
                device_id = null,
                ip_address = null,
                operation_type = "AUTHENTICATION",
                pin_used = 0L,
                rp_id = rpId,
                rp_id_index = null,
                user_agent = null,
            )
            assertEquals(1L, database.userConsentRecordQueries.count_all().executeAsOne())

            database.relyingPartyQueries.delete_by_id(rpId)

            assertEquals(0L, database.userConsentRecordQueries.count_all().executeAsOne())
        } finally {
            driver.close()
        }
    }

    @Test
    fun `truncate all removes every persisted table including paired devices`() {
        val driver = JdbcSqliteDriver(JdbcSqliteDriver.IN_MEMORY)
        try {
            Fido2Database.Schema.create(driver)
            driver.execute(null, "PRAGMA foreign_keys = ON", 0)
            val database = Fido2Database(driver)
            val rpId = "https://truncate.example".encodeToByteArray()

            database.relyingPartyQueries.insert(
                id = rpId,
                created_at = 1L,
                last_used_at = null,
                updated_at = 1L,
                credential_count = 1L,
                encrypted_metadata = byteArrayOf(1),
                icon_url = null,
                is_blocked = 0L,
                name = "Synthetic RP".encodeToByteArray(),
            )
            database.passkeyCredentialQueries.insert(
                id = "synthetic-passkey",
                created_at = 1L,
                last_used_at = null,
                updated_at = 1L,
                aaguid = "synthetic-aaguid",
                cose_algorithm = -7L,
                credential_id = "synthetic-credential-id",
                cred_protect_policy = 1L,
                derivation_profile = "P256",
                encrypted_metadata = byteArrayOf(2),
                label = "Synthetic credential",
                public_key = "synthetic-public-key",
                rp_id = rpId,
                rp_id_index = byteArrayOf(3),
                rp_name = "Synthetic RP".encodeToByteArray(),
                sign_count = 0L,
                user_display_name = "Synthetic user".encodeToByteArray(),
                user_id = "synthetic-user-id".encodeToByteArray(),
                user_id_index = byteArrayOf(4),
                user_name = "synthetic-user".encodeToByteArray(),
            )
            database.userConsentRecordQueries.insert(
                id = "synthetic-consent",
                created_at = 1L,
                timestamp = 1L,
                updated_at = 1L,
                biometric_used = 0L,
                credential_id = "synthetic-credential-id",
                device_id = "synthetic-device",
                ip_address = "192.0.2.1",
                operation_type = "AUTHENTICATION",
                pin_used = 0L,
                rp_id = rpId,
                rp_id_index = byteArrayOf(5),
                user_agent = "synthetic-agent",
            )
            val insertSessionSql =
                """
                INSERT INTO bluetooth_hid_session
                    (session_id, start_time, last_activity_time, host_device_address, is_active, protocol_version)
                VALUES ('synthetic-session', 1, 1, '02:00:00:00:00:01', 1, '1')
                """.trimIndent()
            driver.execute(null, insertSessionSql, 0)
            database.fido2DatabaseQueries.insert_event(
                aggregate_id = "synthetic-aggregate",
                sequence_number = 1L,
                timestamp = "2026-12-16T00:00:00Z",
                payload = byteArrayOf(6),
            )
            database.fido2DatabaseQueries.insert_snapshot(
                aggregate_id = "synthetic-aggregate",
                sequence_number = 1L,
                timestamp = "2026-12-16T00:00:00Z",
                payload = byteArrayOf(7),
            )
            database.pairedDeviceQueries.insert_or_replace(
                mac_address = "02:00:00:00:00:02",
                created_at = 1L,
                last_used_at = 1L,
                alias = "Synthetic paired device",
                device_class = 1L,
                name = "Synthetic host",
            )

            assertEquals(1L, database.passkeyCredentialQueries.count_all().executeAsOne())
            assertEquals(1L, database.relyingPartyQueries.count_all().executeAsOne())
            assertEquals(1L, database.userConsentRecordQueries.count_all().executeAsOne())
            assertEquals(
                1,
                database.pairedDeviceQueries
                    .select_all()
                    .executeAsList()
                    .size,
            )
            assertEquals(1L, countRows(driver, "bluetooth_hid_session"))
            assertEquals(1L, countRows(driver, "event_store"))
            assertEquals(1L, countRows(driver, "snapshot_store"))

            val failPairedDeviceDeleteSql =
                """
                CREATE TRIGGER reject_paired_device_delete
                BEFORE DELETE ON paired_device
                BEGIN SELECT RAISE(ABORT, 'synthetic failure'); END
                """.trimIndent()
            driver.execute(null, failPairedDeviceDeleteSql, 0)
            assertFailsWith<Exception> { database.clearAllData() }
            assertEquals(1L, database.passkeyCredentialQueries.count_all().executeAsOne())
            assertEquals(1L, database.relyingPartyQueries.count_all().executeAsOne())
            assertEquals(1L, database.userConsentRecordQueries.count_all().executeAsOne())
            assertEquals(
                1,
                database.pairedDeviceQueries
                    .select_all()
                    .executeAsList()
                    .size,
            )
            assertEquals(1L, countRows(driver, "bluetooth_hid_session"))
            assertEquals(1L, countRows(driver, "event_store"))
            assertEquals(1L, countRows(driver, "snapshot_store"))

            driver.execute(null, "DROP TRIGGER reject_paired_device_delete", 0)
            database.clearAllData()

            assertEquals(0L, database.passkeyCredentialQueries.count_all().executeAsOne())
            assertEquals(0L, database.relyingPartyQueries.count_all().executeAsOne())
            assertEquals(0L, database.userConsentRecordQueries.count_all().executeAsOne())
            assertTrue(
                database.pairedDeviceQueries
                    .select_all()
                    .executeAsList()
                    .isEmpty(),
            )
            assertEquals(0L, countRows(driver, "bluetooth_hid_session"))
            assertEquals(0L, countRows(driver, "event_store"))
            assertEquals(0L, countRows(driver, "snapshot_store"))
        } finally {
            driver.close()
        }
    }

    private fun schemaObjects(
        driver: JdbcSqliteDriver,
        type: String,
    ): Set<String> =
        scalarTextSet(
            driver,
            "SELECT name FROM sqlite_master WHERE type = '$type' AND name NOT LIKE 'sqlite_%'",
        )

    private fun tableColumns(
        driver: JdbcSqliteDriver,
        table: String,
    ): List<String> =
        requireNotNull(
            driver
                .executeQuery(
                    identifier = null,
                    sql = "PRAGMA table_info($table)",
                    mapper = { cursor ->
                        val names = mutableListOf<String>()
                        while (cursor.next().value) names += requireNotNull(cursor.getString(1))
                        QueryResult.Value(names)
                    },
                    parameters = 0,
                ).value,
        )

    private fun columnType(
        driver: JdbcSqliteDriver,
        table: String,
        column: String,
    ): String? =
        requireNotNull(
            driver
                .executeQuery(
                    identifier = null,
                    sql = "PRAGMA table_info($table)",
                    mapper = { cursor ->
                        var type: String? = null
                        while (cursor.next().value) {
                            if (cursor.getString(1) == column) type = cursor.getString(2)
                        }
                        QueryResult.Value(type)
                    },
                    parameters = 0,
                ).value,
        )

    private fun foreignKeyTargetColumns(
        driver: JdbcSqliteDriver,
        table: String,
    ): Set<String> =
        requireNotNull(
            driver
                .executeQuery(
                    identifier = null,
                    sql = "PRAGMA foreign_key_list($table)",
                    mapper = { cursor ->
                        val targets = mutableSetOf<String>()
                        while (cursor.next().value) {
                            targets += "${requireNotNull(cursor.getString(2))}.${requireNotNull(cursor.getString(4))}"
                        }
                        QueryResult.Value(targets)
                    },
                    parameters = 0,
                ).value,
        )

    private fun scalarTextSet(
        driver: JdbcSqliteDriver,
        sql: String,
    ): Set<String> =
        requireNotNull(
            driver
                .executeQuery(
                    identifier = null,
                    sql = sql,
                    mapper = { cursor ->
                        val values = mutableSetOf<String>()
                        while (cursor.next().value) values += requireNotNull(cursor.getString(0))
                        QueryResult.Value(values)
                    },
                    parameters = 0,
                ).value,
        )

    private fun countRows(
        driver: JdbcSqliteDriver,
        table: String,
    ): Long =
        requireNotNull(
            driver
                .executeQuery(
                    identifier = null,
                    sql = "SELECT COUNT(*) FROM $table",
                    mapper = { cursor ->
                        cursor.next()
                        QueryResult.Value(requireNotNull(cursor.getLong(0)))
                    },
                    parameters = 0,
                ).value,
        )
}
