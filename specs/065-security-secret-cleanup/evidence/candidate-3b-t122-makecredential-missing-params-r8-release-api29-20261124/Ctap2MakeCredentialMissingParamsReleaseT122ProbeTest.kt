package com.chimali.security

import android.content.pm.ApplicationInfo
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import java.io.File
import java.lang.reflect.InvocationTargetException
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.suspendCancellableCoroutine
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
class Ctap2MakeCredentialMissingParamsReleaseT122ProbeTest {
    @Test
    fun missingPublicKeyParametersUsesFixedReleaseDiagnosticWithoutRequestValues() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)

        val marker = "SEC065_T122_RELEASE_MC_MISSING_PARAMS_20261124"
        val codecClass = context.classLoader.loadClass("com.chimali.fido2.data.crypto.CborCodec")
        val codec = codecClass.getDeclaredConstructor().newInstance()
        val lockClass = context.classLoader.loadClass("com.chimali.fido2.domain.service.CeremonyLock")
        val lock = lockClass.getDeclaredConstructor().newInstance()
        val reportParser = context.classLoader.loadClass("com.chimali.fido2.bluetooth.HidReportParser").getDeclaredConstructor().newInstance()
        val eventBus = context.classLoader.loadClass("com.chimali.fido2.presentation.navigation.Fido2UiEventBus").getDeclaredConstructor().newInstance()
        val requestMap =
            mapOf(
                "1" to ByteArray(32) { 0x63 },
                "2" to mapOf("id" to "example.com", "name" to "${marker}_RP"),
                "3" to mapOf(
                    "id" to "${marker}_USER_ID".encodeToByteArray(),
                    "name" to "${marker}_USER",
                    "displayName" to "${marker}_DISPLAY",
                ),
                // Deliberately omit required pubKeyCredParams (0x04).
            )
        val requestData = codecClass.getMethod("encodeToFido2Format", Map::class.java).invoke(codec, requestMap) as ByteArray
        val payload = byteArrayOf(0x01) + requestData
        val handlerClass = context.classLoader.loadClass("com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler")
        val handler = handlerClass.declaredConstructors.single().newInstance(codec, reportParser, eventBus, lock)
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")

        try {
            val rawResult = invokeHandleRaw(handler, payload)
            val responseBytes = rawResult.javaClass.getMethod("getResponseBytes").invoke(rawResult) as ByteArray
            try {
                assertEquals("Missing required parameters map to invalid-CBOR status", 0x12, responseBytes.first().toInt() and 0xFF)
            } finally {
                responseBytes.fill(0)
            }
            assertEquals("Ceremony lock released after parse failure", false, lockClass.getMethod("isLocked").invoke(lock))

            val output = logFile.readText()
            assertTrue("Configured release writer records the fixed FIDO2 failure label", output.contains("MakeCredential failed with a FIDO2 error"))
            listOf(marker, "Missing pubKeyCredParams", "Missing user entity").forEach { sensitiveOrDetail ->
                assertFalse("Configured release output omits $sensitiveOrDetail", output.contains(sensitiveOrDetail))
            }
        } finally {
            requestData.fill(0)
            payload.fill(0)
            (requestMap.getValue("1") as ByteArray).fill(0)
            @Suppress("UNCHECKED_CAST")
            val userMap = requestMap.getValue("3") as Map<String, Any>
            (userMap.getValue("id") as ByteArray).fill(0)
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
