package com.chimali.fido2.testing

import co.touchlab.kermit.Logger
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertTrue

class CapturedDiagnosticsOwnershipTest {
    @Test
    fun `closing diagnostics drops captured messages and throwable text`() {
        val messageMarker = "synthetic-diagnostic-message-marker"
        val throwableMarker = "synthetic-diagnostic-throwable-marker"
        val priorWriters = Logger.mutableConfig.logWriterList
        val priorSeverity = Logger.mutableConfig.minSeverity
        val diagnostics = CapturedDiagnostics()

        try {
            Logger.d(messageMarker)
            Logger.e(IllegalStateException(throwableMarker)) { "synthetic failure" }

            assertTrue(diagnostics.size >= 2, "expected message and throwable records")
            assertTrue(diagnostics.containsMessage(messageMarker))
            assertTrue(diagnostics.containsMessage(throwableMarker))
        } finally {
            diagnostics.close()
        }

        assertEquals(0, diagnostics.size)
        assertFalse(diagnostics.containsMessage(messageMarker))
        assertFalse(diagnostics.containsMessage(throwableMarker))
        assertEquals(priorWriters, Logger.mutableConfig.logWriterList)
        assertEquals(priorSeverity, Logger.mutableConfig.minSeverity)
    }
}
