package com.chimali.security

import android.content.pm.ApplicationInfo
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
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
class Ctap2MakeCredentialBusyGateReleaseT122ProbeTest {
    @Test
    fun busyGateUsesConfiguredReleaseWriterWithoutRequestMarker() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)
        val marker = "SEC065_T122_RELEASE_MC_BUSY_20261124"
        val payload = byteArrayOf(0x01) + marker.encodeToByteArray()
        val dependencies =
            arrayOf(
                "com.chimali.fido2.data.crypto.CborCodec",
                "com.chimali.fido2.bluetooth.HidReportParser",
                "com.chimali.fido2.presentation.navigation.Fido2UiEventBus",
                "com.chimali.fido2.domain.service.CeremonyLock",
            ).map { name ->
                context.classLoader.loadClass(name).getDeclaredConstructor().newInstance()
            }.toTypedArray()
        val lock = dependencies[3]
        val lockClass = lock.javaClass
        assertEquals("Synthetic prior ceremony owns the gate", true, lockClass.getMethod("tryLock").invoke(lock))
        val handlerClass = context.classLoader.loadClass("com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler")
        val handler = handlerClass.declaredConstructors.single().newInstance(*dependencies)
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L

        try {
            val rawResult = invokeHandleRaw(handler, payload)
            val responseBytes = rawResult.javaClass.getMethod("getResponseBytes").invoke(rawResult) as ByteArray
            try {
                assertEquals("Busy-gate CTAP status is preserved", 0x06, responseBytes.first().toInt() and 0xFF)
            } finally {
                responseBytes.fill(0)
            }
            assertEquals("Busy-gate preserves the existing owner", true, lockClass.getMethod("isLocked").invoke(lock))

            val output = logFile.readText().substring(start.toInt())
            assertTrue("Configured release writer records the fixed busy warning", output.contains("MakeCredential: Authenticator is busy with another ceremony"))
            assertFalse("Configured release output omits unparsed request marker", output.contains(marker))
        } finally {
            payload.fill(0)
            lockClass.getMethod("unlock").invoke(lock)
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
