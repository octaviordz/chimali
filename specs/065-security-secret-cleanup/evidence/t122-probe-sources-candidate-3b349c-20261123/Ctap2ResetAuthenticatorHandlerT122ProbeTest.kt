package com.chimali.fido2.ctap2

import com.chimali.fido2.domain.exception.Fido2Exception
import com.chimali.fido2.domain.usecase.ResetAuthenticatorUseCase
import com.chimali.fido2.testing.CapturedDiagnostics
import io.mockk.coEvery
import io.mockk.mockk
import kotlinx.coroutines.runBlocking
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertTrue

class Ctap2ResetAuthenticatorHandlerT122ProbeTest {
    @Test
    fun resetFailureEmitsOnlyFixedDiagnostics() = runBlocking {
        val marker = "synthetic-reset-account-error-marker"
        val useCase = mockk<ResetAuthenticatorUseCase>()
        coEvery { useCase.invoke() } throws Fido2Exception.CryptographicException(marker)
        val diagnostics = CapturedDiagnostics()
        try {
            val response = Ctap2ResetAuthenticatorHandler(useCase).handle(byteArrayOf(0x07))
            assertContentEquals(byteArrayOf(0x17), response)
            assertTrue(diagnostics.containsMessage("Handling authenticatorReset"))
            assertTrue(diagnostics.containsMessage("Authenticator reset failed with a FIDO2 error"))
            diagnostics.assertNoSensitiveValues(marker)
        } finally {
            diagnostics.close()
        }
    }
}
