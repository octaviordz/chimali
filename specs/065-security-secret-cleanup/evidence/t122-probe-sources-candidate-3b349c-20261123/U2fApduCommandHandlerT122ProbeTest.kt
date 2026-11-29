package com.chimali.fido2.data.transport

import com.chimali.fido2.bluetooth.CtapHidMessage
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.data.crypto.CborCodec
import com.chimali.fido2.ctap2.Ctap2ResponseBuilder
import com.chimali.fido2.testing.CapturedDiagnostics
import kotlinx.coroutines.test.runTest
import kotlin.test.Test
import kotlin.test.assertTrue

class U2fApduCommandHandlerT122ProbeTest {
    @Test
    fun unknownInstructionDiagnosticContainsOnlyPayloadLengthAndProtocolCode() = runTest {
        val marker = "synthetic-apdu-payload-secret-marker"
        val parser = HidReportParser()
        val handler = U2fApduCommandHandler(
            hidReportParser = parser,
            responseBuilder = Ctap2ResponseBuilder(CborCodec(), parser),
            enqueuePackets = { _, _ -> },
            launchCborOperation = { _, _ -> error("unexpected CTAP2 dispatch") },
        )
        val payload = byteArrayOf(0x00, 0xFE.toByte(), 0x00, 0x00) + marker.toByteArray()
        CapturedDiagnostics().use { diagnostics ->
            handler.handle(CtapHidMessage(ByteArray(4), 0x03, payload), 12L)
            assertTrue(diagnostics.size >= 2)
            assertTrue(diagnostics.containsMessage("CTAPHID_MSG payload length="))
            assertTrue(diagnostics.containsMessage("CTAPHID_MSG U2F INS=0xfe unknown"))
            diagnostics.assertNoSensitiveValues(marker)
        }
        payload.fill(0)
    }
}
