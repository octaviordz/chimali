package com.chimali.fido2.performance

import java.lang.reflect.Field
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertNotNull
import kotlin.test.assertTrue
import kotlinx.coroutines.test.runTest

/** Row-specific check that fixture disposal zeroes every credential-owner buffer. */
class SimulatedAssessmentFixtureDisposeOwnershipTest {
    @Test
    fun `dispose zeroes summary public key encoding, RP credential id and generated key bytes`() =
        runTest {
            val fixture = SimulatedAssessmentFixture()
            try {
                fixture.registration(
                    runId = "dispose-ownership",
                    attemptId = "registration-warmup-1",
                    actionId = "action-1",
                    kind = AttemptKind.WARMUP,
                    repetition = 1,
                )

                val summaryBefore = fixture.field<Any>("currentSummary")
                val rpCredentialBefore = fixture.field<Any>("relyingPartyCredential")
                val generatedBefore = fixture.field<ByteArray>("generatedKeyBytes")
                assertNotNull(summaryBefore)
                assertNotNull(rpCredentialBefore)
                assertTrue(generatedBefore.any { it != 0.toByte() })
                val summaryKeyBefore =
                    summaryBefore.javaClass
                        .getMethod("getStoredPublicKeyEncoding")
                        .invoke(summaryBefore)
                        .let { it as ByteArray }
                val rpCredentialIdBefore =
                    rpCredentialBefore.javaClass
                        .getMethod("getCredentialId")
                        .invoke(rpCredentialBefore)
                        .let { it as ByteArray }
                assertTrue(summaryKeyBefore.any { it != 0.toByte() })
                assertTrue(rpCredentialIdBefore.any { it != 0.toByte() })
                assertTrue(generatedBefore.any { it != 0.toByte() })

                fixture.dispose()

                val summaryKeyAfter =
                    fixture
                        .field<Any>("currentSummary")
                        .javaClass
                        .getMethod("getStoredPublicKeyEncoding")
                        .invoke(fixture.field<Any>("currentSummary"))
                        .let { it as ByteArray }
                assertEquals(summaryKeyBefore.size, summaryKeyAfter.size)
                assertTrue(summaryKeyAfter.all { it == 0.toByte() })
                assertTrue(fixture.field<ByteArray>("generatedKeyBytes").all { it == 0.toByte() })
                val rpCredentialIdAfter =
                    fixture
                        .field<Any>("relyingPartyCredential")
                        .javaClass
                        .getMethod("getCredentialId")
                        .invoke(fixture.field<Any>("relyingPartyCredential"))
                        .let { it as ByteArray }
                assertEquals(rpCredentialIdBefore.size, rpCredentialIdAfter.size)
                assertTrue(rpCredentialIdAfter.all { it == 0.toByte() })
            } finally {
                fixture.dispose()
            }
        }

    private inline fun <reified T> SimulatedAssessmentFixture.field(name: String): T {
        val field: Field =
            SimulatedAssessmentFixture::class.java.getDeclaredField(name).apply { isAccessible = true }
        @Suppress("UNCHECKED_CAST")
        return field.get(this) as T
    }
}
