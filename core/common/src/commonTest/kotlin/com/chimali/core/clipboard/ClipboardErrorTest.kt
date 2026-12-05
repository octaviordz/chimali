package com.chimali.core.clipboard

import com.chimali.core.common.annotation.Req
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertNull

class ClipboardErrorTest {
    @Test
    @Req("NFR-SEC-050", "TR-CLIP-010", "FR-006", "FR-007")
    fun clipboardErrorsDiscardCallerAndPlatformDetails() {
        val sensitiveMarker = "synthetic-clipboard-error-marker"
        val platformCause = IllegalStateException(sensitiveMarker)
        val errors =
            listOf(
                ClipboardError.ClipboardUnavailable() to "Clipboard service unavailable",
                ClipboardError.CopyAdmissionRejected() to "Copy is temporarily unavailable. Try again later.",
                ClipboardError.CopyFailed(sensitiveMarker, platformCause) to "Copy failed",
                ClipboardError.ClearFailed(sensitiveMarker, platformCause) to "Clear failed",
                ClipboardError.PlatformError(sensitiveMarker, sensitiveMarker, sensitiveMarker, platformCause) to
                    "Clipboard operation failed",
            )

        errors.forEach { (error, expectedMessage) ->
            assertEquals(expectedMessage, error.message)
            assertNull(error.cause)
            assertFalse(error.toString().contains(sensitiveMarker))
            assertFalse(error.toString().contains("IllegalStateException"))
        }
    }
}
