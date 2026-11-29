package com.chimali.fido2.ctap2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.data.crypto.CborCodec
import com.chimali.fido2.domain.service.CeremonyLock
import com.chimali.fido2.presentation.navigation.Fido2UiEvent
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import java.io.File
import kotlinx.coroutines.CoroutineStart
import kotlinx.coroutines.async
import kotlinx.coroutines.flow.filterIsInstance
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class MakeCredentialRegistrationFailureT122DeviceTest {
    @Test
    fun registeredRequestFailureEmitsBoundedDiagnosticsAndReturnsProtocolStatus() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertEquals("com.chimali.t122mcapi29", context.packageName)
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)

        val codec = CborCodec()
        val eventBus = Fido2UiEventBus()
        val lock = CeremonyLock()
        val handler = Ctap2MakeCredentialHandler(codec, HidReportParser(), eventBus, lock)
        val rpMarker = "SEC065_T122_MC_REG_RP_20261124"
        val userMarker = "SEC065_T122_MC_REG_USER_20261124"
        val displayMarker = "SEC065_T122_MC_REG_DISPLAY_20261124"
        val credentialMarker = "SEC065_T122_MC_REG_CREDENTIAL_20261124"
        val failureMarker = "SEC065_T122_MC_REG_FAILURE_20261124"
        val requestMap =
            mapOf(
                "1" to ByteArray(32) { 0x22 },
                "2" to mapOf("id" to "example.com", "name" to rpMarker),
                "3" to mapOf(
                    "id" to credentialMarker.encodeToByteArray(),
                    "name" to userMarker,
                    "displayName" to displayMarker,
                ),
                "4" to listOf(mapOf("alg" to -7)),
                "6" to mapOf("credProtect" to 3),
            )
        val encoded = codec.encodeToFido2Format(requestMap)
        val payload = byteArrayOf(0x01) + encoded
        val runId = "SEC065_T122_MC_REG_FAIL_${System.currentTimeMillis()}"
        val begin = "$runId-BEGIN"
        val end = "$runId-END"
        val logFile = File(File(context.filesDir, "logs"), "fido2_crash_log.txt")
        try {
            Log.i(TEST_TAG, begin)
            val eventWaiter =
                async(start = CoroutineStart.UNDISPATCHED) {
                    eventBus.events.filterIsInstance<Fido2UiEvent.RegistrationRequested>().first()
                }
            val operation = async(start = CoroutineStart.UNDISPATCHED) { handler.handleRaw(payload) }
            val event = withTimeout(5_000) { eventWaiter.await() }
            assertEquals("RP marker is held only by the synthetic event", rpMarker, event.options.rp.name)
            event.deferred.complete(Outcome.Error(DomainError.OperationDenied(failureMarker)))

            val result = operation.await()
            event.userInteractionCompleted.await()
            assertEquals("Operation-denied CTAP status", 0x27, result.status.toInt() and 0xFF)
            assertFalse("Ceremony lock was released", lock.isLocked)

            val privateOutput = logFile.readText()
            assertTrue(privateOutput.contains("Algorithm negotiation: RP requested [-7]"))
            assertTrue(privateOutput.contains("credProtect policy=3"))
            assertTrue(privateOutput.contains("Registration failed or was cancelled"))
            listOf(rpMarker, userMarker, displayMarker, credentialMarker, failureMarker).forEach { marker ->
                assertFalse("Private output omitted $marker", privateOutput.contains(marker))
            }
            val privateLines =
                privateOutput.lineSequence().filter {
                    it.contains("Algorithm negotiation:") ||
                        it.contains("credProtect policy=") ||
                        it.contains("Registration failed or was cancelled")
                }.toList()
            privateLines.forEach { Log.i(TEST_TAG, "PRIVATE_FILE_ENTRY:$it") }
            Log.i(TEST_TAG, end)

            val pid = Process.myPid()
            val logcat = instrumentation.readShellOutput("logcat -d -t 1600 --pid $pid -v raw")
            val beginIndex = logcat.lastIndexOf(begin)
            val endIndex = logcat.indexOf(end, beginIndex + begin.length)
            assertTrue("Process Logcat contains the begin marker", beginIndex >= 0)
            assertTrue("Process Logcat contains the end marker", endIndex > beginIndex)
            val emitted = logcat.substring(beginIndex + begin.length, endIndex)
            assertTrue(emitted.contains("Algorithm negotiation: RP requested [-7]"))
            assertTrue(emitted.contains("credProtect policy=3"))
            assertTrue(emitted.contains("Registration failed or was cancelled"))
            listOf(rpMarker, userMarker, displayMarker, credentialMarker, failureMarker).forEach { marker ->
                assertFalse("Process Logcat omitted $marker", emitted.contains(marker))
            }
        } finally {
            encoded.fill(0)
            payload.fill(0)
            requestMap["1"]?.let { (it as ByteArray).fill(0) }
            requestMap["3"]?.let { user ->
                @Suppress("UNCHECKED_CAST")
                val map = user as Map<String, Any>
                (map.getValue("id") as ByteArray).fill(0)
            }
            eventBus.currentRegistrationRequest?.deferred?.cancel()
        }
        Unit
    }

    private fun android.app.Instrumentation.readShellOutput(command: String): String {
        val descriptor: ParcelFileDescriptor = uiAutomation.executeShellCommand(command)
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private companion object {
        const val TEST_TAG = "SEC065-T122-MakeCredential"
    }
}
