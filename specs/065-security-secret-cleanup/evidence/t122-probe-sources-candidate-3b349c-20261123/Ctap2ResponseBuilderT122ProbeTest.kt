package com.chimali.fido2.ctap2

import co.touchlab.kermit.LogWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.fido2.bluetooth.CID_SIZE
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.data.crypto.CborCodec
import com.chimali.fido2.domain.service.AuthenticatorInfoProvider
import kotlin.test.Test
import kotlin.test.assertTrue

class Ctap2ResponseBuilderT122ProbeTest {
    @Test
    fun getInfoDiagnosticOmitsAaguidAndDeviceIdentity() {
        val priorWriters = Logger.mutableConfig.logWriterList
        val priorSeverity = Logger.mutableConfig.minSeverity
        val messages = mutableListOf<String>()
        val info = AuthenticatorInfoProvider().getAuthenticatorInfo()
        val encodedAaguid = info.aaguid.joinToString("") { "%02x".format(it) }
        try {
            Logger.setMinSeverity(Severity.Verbose)
            Logger.setLogWriters(object : LogWriter() {
                override fun log(severity: Severity, message: String, tag: String, throwable: Throwable?) {
                    messages += message
                    throwable?.let { messages += it.stackTraceToString() }
                }
            })
            Ctap2ResponseBuilder(CborCodec(), HidReportParser()).getInfoResponse(ByteArray(CID_SIZE), info)
            assertTrue(messages.any { "aaguid=16bytes" in it }, messages.toString())
            assertTrue(messages.none { encodedAaguid in it }, messages.toString())
            assertTrue(messages.none { info.serialNumber in it }, messages.toString())
            assertTrue(messages.none { info.firmwareVersion in it }, messages.toString())
        } finally {
            Logger.setLogWriters(priorWriters)
            Logger.setMinSeverity(priorSeverity)
            messages.clear()
        }
    }
}
