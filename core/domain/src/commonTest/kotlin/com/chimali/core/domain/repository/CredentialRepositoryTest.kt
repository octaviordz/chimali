package com.chimali.core.domain.repository

import com.chimali.core.domain.util.TestDataFactory
import com.chimali.core.domain.valueobject.CredentialId
import kotlin.test.AfterTest
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue
import kotlinx.coroutines.test.runTest

class CredentialRepositoryTest {
    private val repository = FakeCredentialRepository()

    @AfterTest
    fun clearRepositoryFixture() {
        repository.clear()
    }

    /** @see NFR-SEC-041 and TR-AUTH-031 */
    @Test
    fun saveAndGetCredentialShouldReturnCorrectData() =
        runTest {
            // Given
            val credential =
                TestDataFactory.createCredential(
                    id = CredentialId.fromByteArray(ByteArray(16) { 1 }),
                    title = "Test",
                )

            // When
            val saveResult = repository.saveCredential(credential)
            val getResult = repository.getCredentialById(saveResult.getOrThrow())

            // Then
            assertTrue(saveResult.isSuccess)
            assertTrue(getResult.isSuccess)
            assertEquals(credential, getResult.getOrThrow())
        }

    /** @see NFR-SEC-041 and TR-AUTH-031 */
    @Test
    fun searchCredentialsShouldReturnFilteredList() =
        runTest {
            // Given
            repository.saveCredential(
                TestDataFactory.createCredential(
                    id =
                        CredentialId.fromByteArray(
                            ByteArray(16) {
                                1
                            },
                        ),
                    title = "Apple",
                ),
            )
            repository.saveCredential(
                TestDataFactory.createCredential(
                    id =
                        CredentialId.fromByteArray(
                            ByteArray(16) {
                                2
                            },
                        ),
                    title = "Banana",
                ),
            )

            // When
            val result = repository.searchCredentials("App")

            // Then
            assertTrue(result.isSuccess)
            assertEquals(1, result.getOrThrow().size)
            assertEquals("Apple", result.getOrThrow().first().title)
        }

    /** @see NFR-SEC-041 and TR-AUTH-031 */
    @Test
    fun clearRemovesCredentialReferencesRetainedByTheFake() =
        runTest {
            repository.saveCredential(TestDataFactory.createCredential())

            repository.clear()

            assertTrue(repository.getAllCredentials().getOrThrow().isEmpty())
        }

    /** @see NFR-SEC-041 and TR-AUTH-031 */
    @Test
    fun returnedCredentialSnapshotRemainsCallerOwnedAfterReplacementAndClear() =
        runTest {
            val id = CredentialId.fromByteArray(ByteArray(16) { 7 })
            val original = TestDataFactory.createCredential(id = id, title = "synthetic-original")
            val replacement = TestDataFactory.createCredential(id = id, title = "synthetic-replacement")
            repository.saveCredential(original)

            val returnedSnapshot = repository.getAllCredentials().getOrThrow()
            repository.saveCredential(replacement)

            assertEquals(original, returnedSnapshot.single())
            assertEquals(replacement, repository.getCredentialById(id).getOrThrow())

            repository.clear()

            assertTrue(repository.getAllCredentials().getOrThrow().isEmpty())
            // Clearing the fake drops its map reference; it cannot erase immutable values already returned to callers.
            assertEquals(original, returnedSnapshot.single())
            assertEquals("synthetic-original", returnedSnapshot.single().title)
        }
}
