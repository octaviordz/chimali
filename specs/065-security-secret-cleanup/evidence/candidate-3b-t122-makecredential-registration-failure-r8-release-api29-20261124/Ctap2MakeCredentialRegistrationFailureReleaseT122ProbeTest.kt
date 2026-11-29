package com.chimali.security

import android.content.pm.ApplicationInfo
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.presentation.navigation.Fido2UiEvent
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import java.io.File
import java.lang.reflect.InvocationTargetException
import kotlinx.coroutines.CoroutineStart
import kotlinx.coroutines.async
import kotlinx.coroutines.flow.filterIsInstance
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.suspendCancellableCoroutine
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import kotlin.coroutines.Continuation
import kotlin.coroutines.resume
import kotlin.coroutines.resumeWithException
import kotlin.coroutines.intrinsics.COROUTINE_SUSPENDED

@RunWith(AndroidJUnit4::class)
class Ctap2MakeCredentialRegistrationFailureReleaseT122ProbeTest {
    @Test
    fun registrationFailureUsesConfiguredReleaseWriterWithoutSensitiveValues() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)

        val marker = "SEC065_T122_RELEASE_MC_REG_20261124"
        val failureMarker = "${marker}_FAILURE"
        val codecClass = context.classLoader.loadClass("com.chimali.fido2.data.crypto.CborCodec")
        val codec = codecClass.getDeclaredConstructor().newInstance()
        val eventBus = Fido2UiEventBus()
        val lockClass = context.classLoader.loadClass("com.chimali.fido2.domain.service.CeremonyLock")
        val lock = lockClass.getDeclaredConstructor().newInstance()
        val reportParser = context.classLoader.loadClass("com.chimali.fido2.bluetooth.HidReportParser").getDeclaredConstructor().newInstance()
        val requestMap =
            mapOf(
                "1" to ByteArray(32) { 0x52 },
                "2" to mapOf("id" to "example.com", "name" to "${marker}_RP"),
                "3" to mapOf(
                    "id" to "${marker}_CREDENTIAL".encodeToByteArray(),
                    "name" to "${marker}_USER",
                    "displayName" to "${marker}_DISPLAY",
                ),
                "4" to listOf(mapOf("alg" to -7)),
                "6" to mapOf("credProtect" to 3),
            )
        val encoded = codecClass.getMethod("encodeToFido2Format", Map::class.java).invoke(codec, requestMap) as ByteArray
        val payload = byteArrayOf(0x01) + encoded
        val handlerClass = context.classLoader.loadClass("com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler")
        val handler = handlerClass.declaredConstructors.single().newInstance(codec, reportParser, eventBus, lock)
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L

        try {
            val eventWaiter =
                async(start = CoroutineStart.UNDISPATCHED) {
                    eventBus.events.filterIsInstance<Fido2UiEvent.RegistrationRequested>().first()
                }
            val operation = async(start = CoroutineStart.UNDISPATCHED) { invokeHandleRaw(handler, payload) }
            val event = withTimeout(5_000) { eventWaiter.await() }
            event.deferred.complete(Outcome.Error(DomainError.OperationDenied(failureMarker)))
            val rawResult = operation.await()
            event.userInteractionCompleted.await()

            val responseBytes = rawResult.javaClass.getMethod("getResponseBytes").invoke(rawResult) as ByteArray
            try {
                assertEquals("Registration failure CTAP status is preserved", 0x27, responseBytes.first().toInt() and 0xFF)
            } finally {
                responseBytes.fill(0)
            }
            assertEquals("Ceremony lock was released", false, lockClass.getMethod("isLocked").invoke(lock))

            val output = logFile.readText().substring(start.toInt())
            assertTrue("Configured release writer records the fixed registration failure", output.contains("Registration failed or was cancelled"))
            assertTrue("Configured release output retains the offered algorithm metadata", output.contains("Algorithm negotiation: RP requested [-7]"))
            assertTrue("Configured release output retains the credential-policy metadata", output.contains("credProtect policy=3"))
            listOf("${marker}_RP", "${marker}_USER", "${marker}_DISPLAY", "${marker}_CREDENTIAL", failureMarker).forEach { syntheticValue ->
                assertFalse("Configured release output omits $syntheticValue", output.contains(syntheticValue))
            }
        } finally {
            encoded.fill(0)
            payload.fill(0)
            (requestMap.getValue("1") as ByteArray).fill(0)
            @Suppress("UNCHECKED_CAST")
            val userMap = requestMap.getValue("3") as Map<String, Any>
            (userMap.getValue("id") as ByteArray).fill(0)
            eventBus.currentRegistrationRequest?.deferred?.cancel()
        }
    }

    private suspend fun invokeHandleRaw(handler: Any, payload: ByteArray): Any =
        suspendCancellableCoroutine { continuation ->
            val method = handler.javaClass.getDeclaredMethods().single { candidate ->
                candidate.name == "handleRaw" && candidate.parameterTypes.lastOrNull() == Continuation::class.java
            }.apply { isAccessible = true }
            val arguments = arrayOfNulls<Any>(method.parameterCount)
            arguments[0] = payload
            if (method.parameterCount == 3) arguments[1] = null
            arguments[method.parameterCount - 1] = continuation
            try {
                val immediate = method.invoke(handler, *arguments)
                if (immediate !== COROUTINE_SUSPENDED) continuation.resume(immediate!!)
            } catch (failure: InvocationTargetException) {
                continuation.resumeWithException(failure.targetException)
            }
        }
}
