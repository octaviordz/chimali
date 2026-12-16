package com.chimali.fido2.performance

import java.lang.reflect.Field
import kotlin.test.Test
import kotlin.test.assertNotNull
import kotlin.test.assertSame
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

                // Assert the exact pre-disposal arrays were cleared. Re-reading fields alone could
                // pass if dispose replaced an owner with a clean copy and left the old bytes live.
                assertSame(summaryBefore, fixture.field<Any>("currentSummary"))
                assertSame(rpCredentialBefore, fixture.field<Any>("relyingPartyCredential"))
                assertSame(generatedBefore, fixture.field<ByteArray>("generatedKeyBytes"))
                assertSame(summaryKeyBefore, summaryBefore.byteArray("getStoredPublicKeyEncoding"))
                assertSame(rpCredentialIdBefore, rpCredentialBefore.byteArray("getCredentialId"))
                assertTrue(summaryKeyBefore.all { it == 0.toByte() })
                assertTrue(rpCredentialIdBefore.all { it == 0.toByte() })
                assertTrue(generatedBefore.all { it == 0.toByte() })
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

    private fun Any.byteArray(getter: String): ByteArray =
        javaClass.getMethod(getter).invoke(this) as ByteArray
}
