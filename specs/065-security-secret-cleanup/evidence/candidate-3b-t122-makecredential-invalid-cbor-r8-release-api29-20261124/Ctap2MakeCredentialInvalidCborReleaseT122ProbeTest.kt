package com.chimali.security

import android.content.pm.ApplicationInfo
import android.util.Log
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
class Ctap2MakeCredentialInvalidCborReleaseT122ProbeTest {
    @Test
    fun invalidCborFailureUsesConfiguredReleaseWriterWithoutRequestBytes() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)

        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val marker = "SEC065_T122_RELEASE_MC_RAW_20261124"
        val payload = byteArrayOf(0x01, 0xFF.toByte()) + marker.encodeToByteArray()
        val dependencies =
            arrayOf(
                "com.chimali.fido2.data.crypto.CborCodec",
                "com.chimali.fido2.bluetooth.HidReportParser",
                "com.chimali.fido2.presentation.navigation.Fido2UiEventBus",
                "com.chimali.fido2.domain.service.CeremonyLock",
            ).map { name ->
                context.classLoader.loadClass(name).getDeclaredConstructor().apply { isAccessible = true }.newInstance()
            }.toTypedArray()
        val handlerClass = context.classLoader.loadClass("com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler")
        val handler = handlerClass.declaredConstructors.single().apply { isAccessible = true }.newInstance(*dependencies)
        try {
            val start = if (logFile.exists()) logFile.length() else 0L
            val rawResult = invokeHandleRaw(handler, payload)
            val responseBytes = rawResult.javaClass.getMethod("getResponseBytes").invoke(rawResult) as ByteArray
            try {
                assertEquals("CTAP invalid-CBOR status is preserved", 0x12, responseBytes.first().toInt() and 0xFF)
            } finally {
                responseBytes.fill(0)
            }

            val output = logFile.readText().substring(start.toInt())
            assertTrue("Configured release private writer records the fixed failure", output.contains("MakeCredential failed with a FIDO2 error"))
            assertFalse("Raw synthetic request marker is absent from private output", output.contains(marker))
        } finally {
            payload.fill(0)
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
