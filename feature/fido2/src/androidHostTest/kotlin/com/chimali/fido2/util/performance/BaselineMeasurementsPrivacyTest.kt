@file:Suppress("ForbiddenImport")

package com.chimali.fido2.util.performance

import android.util.Log
import com.chimali.core.common.isDebug
import io.mockk.every
import io.mockk.mockkStatic
import io.mockk.unmockkStatic
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertTrue

// This test observes Android's direct logging API because that is the sink under audit.
class BaselineMeasurementsPrivacyTest {
    /** @see NFR-SEC-030, FR-008, FR-009, and NFR-PERF-030 */
    @Test
    fun `direct Android timing output uses the fixed operation label`() {
        val records = mutableListOf<String>()
        mockkStatic(Log::class)
        every { Log.println(any<Int>(), any<String>(), any<String>()) } answers {
            records += thirdArg<String>()
            0
        }

        try {
            val operation = LatencyOperation.MAKE_CREDENTIAL
            val packet = byteArrayOf(1, 2, 3)
            BaselineMeasurements.start(operation)
            BaselineMeasurements.processingComplete(operation)
            BaselineMeasurements.trackResponse(operation, listOf(packet))
            BaselineMeasurements.reportAccepted(packet, accepted = true)

            if (isDebug) {
                assertEquals(1, records.size)
                assertTrue(records.single().contains("operation=MakeCredential"))
            } else {
                assertTrue(records.isEmpty(), "Direct timing output must be suppressed in non-debug builds")
            }
            val stringParametersAccepted =
                BaselineMeasurements::class.java.methods
                    .filter {
                        it.name in
                            setOf(
                                "start",
                                "startUserInteraction",
                                "endUserInteraction",
                                "processingComplete",
                                "trackResponse",
                                "traceContext",
                            )
                    }.any { method ->
                        method.parameterTypes.any { it == String::class.java }
                    }
            assertFalse(
                stringParametersAccepted,
                "The timing emitter must not expose caller-supplied string parameters",
            )
        } finally {
            unmockkStatic(Log::class)
        }
    }

    @Test
    fun `disconnect diagnostic is suppressed outside debug builds`() {
        val records = mutableListOf<String>()
        mockkStatic(Log::class)
        every { Log.println(any<Int>(), any<String>(), any<String>()) } answers {
            records += thirdArg<String>()
            0
        }

        try {
            BaselineMeasurements.start(LatencyOperation.MAKE_CREDENTIAL)
            BaselineMeasurements.disconnect()

            if (isDebug) {
                assertEquals(1, records.size)
                assertEquals("incomplete=true reason=disconnect", records.single())
            } else {
                assertTrue(records.isEmpty(), "Direct timing output must be suppressed in non-debug builds")
            }
        } finally {
            BaselineMeasurements.disconnect()
            unmockkStatic(Log::class)
        }
    }
}
