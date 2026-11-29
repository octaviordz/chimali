package com.chimali.fido2.ctap2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.data.crypto.CborCodec
import com.chimali.fido2.domain.service.CeremonyLock
import com.chimali.fido2.presentation.navigation.Fido2UiEvent
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import java.io.File
import kotlinx.coroutines.CancellationException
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
class MakeCredentialCancellationT122DeviceTest {
    @Test
    fun callerCancellationDoesNotLogCancellationCauseOrStrandCeremonyState() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertEquals("com.chimali.t122mcapi29", context.packageName)
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)

        val codec = CborCodec()
        val eventBus = Fido2UiEventBus()
        val lock = CeremonyLock()
        val handler = Ctap2MakeCredentialHandler(codec, HidReportParser(), eventBus, lock)
        val rpMarker = "SEC065_T122_MC_CANCEL_RP_20261124"
        val userMarker = "SEC065_T122_MC_CANCEL_USER_20261124"
        val displayMarker = "SEC065_T122_MC_CANCEL_DISPLAY_20261124"
        val credentialMarker = "SEC065_T122_MC_CANCEL_CREDENTIAL_20261124"
        val cancellationMarker = "SEC065_T122_MC_CANCEL_CAUSE_20261124"
        val requestMap =
            mapOf(
                "1" to ByteArray(32) { 0x33 },
                "2" to mapOf("id" to "example.com", "name" to rpMarker),
                "3" to mapOf(
                    "id" to credentialMarker.encodeToByteArray(),
                    "name" to userMarker,
                    "displayName" to displayMarker,
                ),
                "4" to listOf(mapOf("alg" to -7)),
            )
        val encoded = codec.encodeToFido2Format(requestMap)
        val payload = byteArrayOf(0x01) + encoded
        val runId = "SEC065_T122_MC_CANCEL_${System.currentTimeMillis()}"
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
            operation.cancel(CancellationException(cancellationMarker))
            operation.join()
            event.userInteractionCompleted.await()

            assertTrue("Operation was cancelled", operation.isCancelled)
            assertTrue("Event deferred was cancelled", event.deferred.isCancelled)
            assertFalse("Ceremony lock was released", lock.isLocked)

            val privateOutput = logFile.readText()
            assertTrue(privateOutput.contains("Algorithm negotiation: RP requested [-7]"))
            assertFalse(privateOutput.contains("Registration failed or was cancelled"))
            assertFalse(privateOutput.contains("MakeCredential timed out"))
            listOf(rpMarker, userMarker, displayMarker, credentialMarker, cancellationMarker).forEach { marker ->
                assertFalse("Private output omitted $marker", privateOutput.contains(marker))
            }
            privateOutput.lineSequence()
                .filter { it.contains("Algorithm negotiation:") }
                .forEach { Log.i(TEST_TAG, "PRIVATE_FILE_ENTRY:$it") }
            Log.i(TEST_TAG, end)

            val pid = Process.myPid()
            val logcat = instrumentation.readShellOutput("logcat -d -t 1600 --pid $pid -v raw")
            val beginIndex = logcat.lastIndexOf(begin)
            val endIndex = logcat.indexOf(end, beginIndex + begin.length)
            assertTrue("Process Logcat contains the begin marker", beginIndex >= 0)
            assertTrue("Process Logcat contains the end marker", endIndex > beginIndex)
            val emitted = logcat.substring(beginIndex + begin.length, endIndex)
            assertTrue(emitted.contains("Algorithm negotiation: RP requested [-7]"))
            assertTrue(emitted.contains("Event dispatched — awaiting user response via deferred"))
            assertFalse(emitted.contains("Registration failed or was cancelled"))
            assertFalse(emitted.contains("MakeCredential timed out"))
            listOf(rpMarker, userMarker, displayMarker, credentialMarker, cancellationMarker).forEach { marker ->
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
