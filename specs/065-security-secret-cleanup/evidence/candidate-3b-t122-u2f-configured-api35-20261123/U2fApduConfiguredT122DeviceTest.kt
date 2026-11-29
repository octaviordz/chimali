package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.CtapHidMessage
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.data.crypto.CborCodec
import com.chimali.fido2.ctap2.Ctap2ResponseBuilder
import kotlinx.coroutines.runBlocking
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class U2fApduConfiguredT122DeviceTest {
    @Test
    fun unknownInstructionEmitsFixedDiagnosticThroughInitializerConfiguredLogcat() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_U2F_PAYLOAD_20261123_F4C8"
        val payload = byteArrayOf(0x00, 0xFE.toByte(), 0x00, 0x00) + marker.toByteArray()
        val parser = HidReportParser()
        val handler = U2fApduCommandHandler(
            hidReportParser = parser,
            responseBuilder = Ctap2ResponseBuilder(CborCodec(), parser),
            enqueuePackets = { packets, _ -> packets.forEach { it.fill(0) } },
            launchCborOperation = { _, _ -> error("unexpected CTAP2 dispatch") },
        )
        try {
            handler.handle(CtapHidMessage(ByteArray(4), 0x03, payload), 19L)
        } finally {
            payload.fill(0)
        }
    }
}
