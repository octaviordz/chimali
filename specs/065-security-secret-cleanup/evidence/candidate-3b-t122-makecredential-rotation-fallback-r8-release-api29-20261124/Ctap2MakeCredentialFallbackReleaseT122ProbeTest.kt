package com.chimali.security

import android.content.pm.ApplicationInfo
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.PrintStream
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
class Ctap2MakeCredentialFallbackReleaseT122ProbeTest {
    @Test
    fun handlerFailureUsesRotatedPrivateFileThenFixedStderrFallback() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)
        val logDirectory = File(context.filesDir, "logs")
        logDirectory.deleteRecursively()
        assertTrue("Release log directory can be created", logDirectory.mkdirs() || logDirectory.isDirectory)
        val currentFile = File(logDirectory, "fido2_crash_log.txt")
        currentFile.writeText("S".repeat(5 * 1024 * 1024 + 1))
        val marker = "SEC065_T122_RELEASE_MC_FALLBACK_20261124"
        val payload = byteArrayOf(0x01, 0xFF.toByte()) + marker.encodeToByteArray()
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
        val originalErr = System.err
        val capturedErr = ByteArrayOutputStream()
        val syntheticErr = PrintStream(capturedErr, true, Charsets.UTF_8.name())

        try {
            val rawResult = invokeHandleRaw(handler, payload)
            val responseBytes = rawResult.javaClass.getMethod("getResponseBytes").invoke(rawResult) as ByteArray
            try {
                assertEquals("CTAP invalid-CBOR status is preserved", 0x12, responseBytes.first().toInt() and 0xFF)
            } finally {
                responseBytes.fill(0)
            }

            val backupFile = File(logDirectory, "fido2_crash_log.bak")
            assertTrue("MakeCredential failure rotates the oversized current file", backupFile.isFile)
            assertTrue("Rotated file retains the synthetic prefill", backupFile.length() > 5L * 1024L * 1024L)
            val rotatedCurrent = currentFile.readText()
            assertTrue("MakeCredential failure is written to the new current file", rotatedCurrent.contains("MakeCredential failed with a FIDO2 error"))
            assertFalse("Current file omits the raw request marker", rotatedCurrent.contains(marker))

            logDirectory.deleteRecursively()
            logDirectory.writeText("synthetic non-directory log path")
            System.setErr(syntheticErr)
            val fallbackResult = invokeHandleRaw(handler, payload)
            val fallbackResponse = fallbackResult.javaClass.getMethod("getResponseBytes").invoke(fallbackResult) as ByteArray
            try {
                assertEquals("Fallback failure preserves CTAP invalid-CBOR status", 0x12, fallbackResponse.first().toInt() and 0xFF)
            } finally {
                fallbackResponse.fill(0)
            }
        } finally {
            System.setErr(originalErr)
            syntheticErr.close()
            payload.fill(0)
            logDirectory.deleteRecursively()
        }

        val fallback = capturedErr.toString(Charsets.UTF_8.name())
        assertTrue("Unavailable release file writer uses the fixed direct fallback", fallback.contains("CrashReportingWriter: local log unavailable"))
        assertFalse("Direct fallback omits raw request marker", fallback.contains(marker))
        assertFalse("Direct fallback omits malformed-request detail", fallback.contains("CBOR") || fallback.contains("exception"))
        assertFalse("Direct fallback omits the synthetic log path", fallback.contains(logDirectory.absolutePath))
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
