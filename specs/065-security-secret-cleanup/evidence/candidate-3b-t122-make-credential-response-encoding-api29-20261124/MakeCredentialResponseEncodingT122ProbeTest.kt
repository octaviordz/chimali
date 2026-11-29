package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler
import com.chimali.fido2.data.crypto.CborCodec
import com.chimali.fido2.domain.model.AttestationObject
import com.chimali.fido2.domain.model.AttestationStatement
import com.chimali.fido2.domain.model.AuthenticatorData
import com.chimali.fido2.domain.model.ClientData
import com.chimali.fido2.domain.service.CeremonyLock
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import com.chimali.fido2.util.logging.AndroidLogDirectoryProvider
import com.chimali.fido2.util.logging.LocalCrashReportingLogWriter
import com.chimali.fido2.util.logging.PrivacyScrubbingLogWriter
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Synthetic valid response encoder probe; does not start a ceremony or use camera/Bluetooth. */
@RunWith(AndroidJUnit4::class)
class MakeCredentialResponseEncodingT122ProbeTest {
    @Test
    fun validResponseEncodingEmitsOnlyFixedLengthDiagnostics() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_SYNTHETIC_MAKE_CREDENTIAL_ORIGIN_T122"
        val runId = "SEC065_RUN_MAKE_CREDENTIAL_T122_${System.currentTimeMillis()}"
        val begin = "$runId-BEGIN"
        val end = "$runId-END"
        val priorWriters = Logger.mutableConfig.logWriterList
        val priorSeverity = Logger.mutableConfig.minSeverity
        Logger.setLogWriters(listOf(PrivacyScrubbingLogWriter(LogcatWriter()), LocalCrashReportingLogWriter(AndroidLogDirectoryProvider(context))))
        Log.i(TEST_TAG, begin)
        val attestation = AttestationObject.create(
            fmt = "none",
            authData = AuthenticatorData.create(
                rpIdHash = ByteArray(32) { 1 },
                flags = byteArrayOf(1),
                counter = 0,
                aaguid = ByteArray(16) { 2 },
                credentialId = byteArrayOf(3, 4, 5),
                publicKey = byteArrayOf(6, 7, 8, 9),
            ),
            attStmt = AttestationStatement("none", "none", null, null, null),
            clientData = ClientData.create(challenge = ByteArray(16) { 10 }, origin = "https://$marker.example"),
        )
        var encoded: ByteArray? = null
        try {
            val handler = Ctap2MakeCredentialHandler(CborCodec(), HidReportParser(), Fido2UiEventBus(), CeremonyLock())
            val method = handler.javaClass.getDeclaredMethod("encodeAttestationResponse", AttestationObject::class.java)
            method.isAccessible = true
            encoded = method.invoke(handler, attestation) as ByteArray
            assertTrue("Synthetic CTAP response was encoded", encoded!!.isNotEmpty())

            Log.i(TEST_TAG, end)
            val pid = Process.myPid()
            val logcat = instrumentation.readShellOutput("logcat -d -t 1000 --pid $pid -v raw")
            val beginIndex = logcat.lastIndexOf(begin)
            val endIndex = logcat.indexOf(end, beginIndex + begin.length)
            assertTrue("Process Logcat contains the test start marker", beginIndex >= 0)
            assertTrue("Process Logcat contains the test end marker", endIndex > beginIndex)
            val emitted = logcat.substring(beginIndex + begin.length, endIndex)
            assertTrue("Process Logcat captured fixed auth-data length message", emitted.contains("attestation encoded authDataLen="))
            assertTrue("Process Logcat captured fixed encoded-response length message", emitted.contains("MakeCredential CBOR response:"))
            assertFalse("Process Logcat omitted synthetic origin marker", emitted.contains(marker))
            assertTrue("Isolated diagnostic package", context.packageName == "com.chimali.diagnosticdebug")
        } finally {
            encoded?.fill(0)
            attestation.eraseSensitiveData()
            Logger.setLogWriters(priorWriters)
            Logger.setMinSeverity(priorSeverity)
        }
    }

    private fun android.app.Instrumentation.readShellOutput(command: String): String {
        val descriptor: ParcelFileDescriptor = uiAutomation.executeShellCommand(command)
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private companion object {
        const val TEST_TAG = "SEC065-T122-MakeCredential"
    }
}
