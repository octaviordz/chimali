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
class Ctap2MakeCredentialUnsupportedAlgorithmReleaseT122ProbeTest {
    @Test
    fun unsupportedAlgorithmFailureUsesConfiguredReleaseWriter() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)

        val codecClass = context.classLoader.loadClass("com.chimali.fido2.data.crypto.CborCodec")
        val codec = codecClass.getDeclaredConstructor().newInstance()
        val marker = "SEC065_T122_RELEASE_MC_ALG_20261124"
        val requestMap =
            mapOf(
                "1" to ByteArray(32) { 0x37 },
                "2" to mapOf("id" to "example.com", "name" to "${marker}_RP"),
                "3" to mapOf(
                    "id" to "${marker}_CREDENTIAL".encodeToByteArray(),
                    "name" to "${marker}_USER",
                    "displayName" to "${marker}_DISPLAY",
                ),
                "4" to listOf(mapOf("alg" to 123456789)),
            )
        val encoded = codecClass.getMethod("encodeToFido2Format", Map::class.java).invoke(codec, requestMap) as ByteArray
        val payload = byteArrayOf(0x01) + encoded
        val dependencies =
            arrayOf(
                "com.chimali.fido2.data.crypto.CborCodec",
                "com.chimali.fido2.bluetooth.HidReportParser",
                "com.chimali.fido2.presentation.navigation.Fido2UiEventBus",
                "com.chimali.fido2.domain.service.CeremonyLock",
            ).map { name ->
                context.classLoader.loadClass(name).getDeclaredConstructor().newInstance()
            }.toTypedArray()
        val handlerClass = context.classLoader.loadClass("com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler")
        val handler = handlerClass.declaredConstructors.single().newInstance(*dependencies)
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L

        try {
            val rawResult = invokeHandleRaw(handler, payload)
            val responseBytes = rawResult.javaClass.getMethod("getResponseBytes").invoke(rawResult) as ByteArray
            try {
                assertEquals("Unsupported-algorithm CTAP status is preserved", 0x26, responseBytes.first().toInt() and 0xFF)
            } finally {
                responseBytes.fill(0)
            }

            val output = logFile.readText().substring(start.toInt())
            assertTrue("Configured release writer records the fixed algorithm failure", output.contains("Algorithm negotiation failed"))
            assertTrue("Request-controlled algorithm metadata is observable for policy review", output.contains("123456789"))
            listOf("${marker}_RP", "${marker}_USER", "${marker}_DISPLAY", "${marker}_CREDENTIAL").forEach { syntheticIdentity ->
                assertFalse("Configured release output omits $syntheticIdentity", output.contains(syntheticIdentity))
            }
        } finally {
            encoded.fill(0)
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
