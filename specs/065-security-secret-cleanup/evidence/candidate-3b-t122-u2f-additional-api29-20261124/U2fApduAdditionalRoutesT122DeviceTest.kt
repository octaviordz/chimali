package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.CTAPHID_CBOR
import com.chimali.fido2.bluetooth.CtapHidMessage
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.ctap2.Ctap2ResponseBuilder
import com.chimali.fido2.data.crypto.CborCodec
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class U2fApduAdditionalRoutesT122DeviceTest {
    @Test
    fun commandRoutesEmitFixedDiagnosticsAndTransferOnlyDeclaredCborData() = runBlocking {
        Fido2Initializer.init(InstrumentationRegistry.getInstrumentation().targetContext)

        val parser = HidReportParser()
        val responses = mutableListOf<Int>()
        var cborDispatches = 0
        val handler = U2fApduCommandHandler(
            hidReportParser = parser,
            responseBuilder = Ctap2ResponseBuilder(CborCodec(), parser),
            enqueuePackets = { packets, _ ->
                responses += packets.size
                packets.forEach { it.fill(0) }
            },
            launchCborOperation = { message, _ ->
                cborDispatches++
                assertEquals(CTAPHID_CBOR, message.command)
                assertArrayEquals(byteArrayOf(0x04), message.payload)
                message.clearMemory()
            },
        )
        val cid = byteArrayOf(1, 2, 3, 4)

        val register = byteArrayOf(0x00, 0x01, 0x00, 0x00) + marker("REGISTER")
        val authenticate = byteArrayOf(0x00, 0x02, 0x00, 0x00) + marker("AUTHENTICATE")
        val emptyCtap2 = byteArrayOf(0x00, 0x10, 0x00, 0x00) + marker("EMPTY")
        val routedCtap2 = byteArrayOf(0x00, 0x10, 0x00, 0x00, 0x01, 0x04) + marker("ROUTED")
        val malformedExtended = byteArrayOf(0x00, 0x10, 0x00, 0x00, 0x00, 0x00, 0xFF.toByte()) + marker("EXTENDED")
        try {
            handler.handle(CtapHidMessage(cid.copyOf(), 0x03, register), 21L)
            handler.handle(CtapHidMessage(cid.copyOf(), 0x03, authenticate), 21L)
            handler.handle(CtapHidMessage(cid.copyOf(), 0x03, emptyCtap2), 21L)
            handler.handle(CtapHidMessage(cid.copyOf(), 0x03, routedCtap2), 21L)
            handler.handle(CtapHidMessage(cid.copyOf(), 0x03, malformedExtended), 21L)
        } finally {
            listOf(register, authenticate, emptyCtap2, routedCtap2, malformedExtended).forEach { it.fill(0) }
            cid.fill(0)
        }

        assertEquals(4, responses.size)
        assertEquals(1, cborDispatches)
    }

    private fun marker(label: String): ByteArray = "SEC065_T122_U2F_${label}_20261124".encodeToByteArray()
}
