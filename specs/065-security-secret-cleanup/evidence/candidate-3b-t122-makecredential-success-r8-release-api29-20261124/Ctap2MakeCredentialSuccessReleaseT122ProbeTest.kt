package com.chimali.security

import android.content.pm.ApplicationInfo
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.domain.valueobject.UserId
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.domain.model.AttestationObject
import com.chimali.fido2.domain.model.AuthenticatorData
import com.chimali.fido2.domain.model.ClientData
import com.chimali.fido2.domain.model.MakeCredentialResult
import com.chimali.fido2.domain.model.PasskeyCredential
import com.chimali.fido2.presentation.navigation.Fido2UiEvent
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import java.io.File
import java.security.KeyPairGenerator
import java.security.MessageDigest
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
class Ctap2MakeCredentialSuccessReleaseT122ProbeTest {
    @Test
    fun successfulRegistrationUsesConfiguredReleaseWriterWithoutSensitiveValues() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)

        val marker = "SEC065_T122_RELEASE_MC_SUCCESS_20261124"
        val codecClass = context.classLoader.loadClass("com.chimali.fido2.data.crypto.CborCodec")
        val codec = codecClass.getDeclaredConstructor().newInstance()
        val eventBus = Fido2UiEventBus()
        val lockClass = context.classLoader.loadClass("com.chimali.fido2.domain.service.CeremonyLock")
        val lock = lockClass.getDeclaredConstructor().newInstance()
        val reportParser = context.classLoader.loadClass("com.chimali.fido2.bluetooth.HidReportParser").getDeclaredConstructor().newInstance()
        val requestMap =
            mapOf(
                "1" to ByteArray(32) { 0x54 },
                "2" to mapOf("id" to "example.com", "name" to "${marker}_RP"),
                "3" to mapOf(
                    "id" to "${marker}_REQUEST_CREDENTIAL".encodeToByteArray(),
                    "name" to "${marker}_USER",
                    "displayName" to "${marker}_DISPLAY",
                ),
                "4" to listOf(mapOf("alg" to -7)),
            )
        val encoded = codecClass.getMethod("encodeToFido2Format", Map::class.java).invoke(codec, requestMap) as ByteArray
        val payload = byteArrayOf(0x01) + encoded
        val handlerClass = context.classLoader.loadClass("com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler")
        val handler = handlerClass.declaredConstructors.single().newInstance(codec, reportParser, eventBus, lock)
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")

        try {
            val eventWaiter =
                async(start = CoroutineStart.UNDISPATCHED) {
                    eventBus.events.filterIsInstance<Fido2UiEvent.RegistrationRequested>().first()
                }
            val operation = async(start = CoroutineStart.UNDISPATCHED) { invokeHandleRaw(handler, payload) }
            val event = withTimeout(5_000) { eventWaiter.await() }
            val idBytes = ByteArray(32) { 0x31 }
            val aaguid = ByteArray(16) { 0x22 }
            val credentialBytes = ByteArray(32) { 0x43 }
            val challenge = ByteArray(32) { 0x54 }
            val keyPair = KeyPairGenerator.getInstance("EC").apply { initialize(256) }.generateKeyPair()
            val credential =
                PasskeyCredential.create(
                    id = CredentialId.fromByteArray(idBytes),
                    rpId = RpId("example.com"),
                    userId = UserId.fromByteArray(byteArrayOf(0x55, 0x66)),
                    userName = "${marker}_USER",
                    userDisplayName = "${marker}_DISPLAY",
                    publicKey = keyPair.public,
                    aaguid = aaguid,
                    credentialId = credentialBytes,
                    coseAlgorithm = -7,
                    derivationProfile = CredentialKeyDescriptor.profileFor(-7),
                )
            val clientData = ClientData.create(challenge = challenge, origin = "https://example.com")
            val attestation =
                AttestationObject.createSelfAttested(
                    authData =
                        AuthenticatorData.create(
                            rpIdHash = MessageDigest.getInstance("SHA-256").digest("example.com".encodeToByteArray()),
                            flags = byteArrayOf(0x45),
                            aaguid = aaguid,
                            credentialId = credentialBytes,
                            publicKey = keyPair.public.encoded,
                        ),
                    clientData = clientData,
                )
            event.deferred.complete(Outcome.Success(MakeCredentialResult(attestation, credential)))

            val rawResult = withTimeout(10_000) { operation.await() }
            withTimeout(5_000) { event.userInteractionCompleted.await() }
            val responseBytes = rawResult.javaClass.getMethod("getResponseBytes").invoke(rawResult) as ByteArray
            try {
                assertEquals("Successful MakeCredential CTAP status", 0x00, responseBytes.first().toInt() and 0xFF)
                assertTrue("Success response has encoded attestation bytes", responseBytes.size > 1)
            } finally {
                responseBytes.fill(0)
            }
            assertEquals("Ceremony lock was released", false, lockClass.getMethod("isLocked").invoke(lock))

            val output = logFile.readText()
            listOf(marker, "${marker}_RP", "${marker}_USER", "${marker}_DISPLAY", "${marker}_REQUEST_CREDENTIAL").forEach { syntheticValue ->
                assertFalse("Configured release output omits $syntheticValue", output.contains(syntheticValue))
            }
            assertTrue("Configured writer is active and records protocol negotiation", output.contains("Algorithm negotiation: RP requested [-7]"))
            assertFalse("Release-configured writer suppresses the debug-level success payload diagnostic", output.contains("MakeCredential response ready payloadLen="))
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
            } catch (failure: java.lang.reflect.InvocationTargetException) {
                continuation.resumeWithException(failure.targetException)
            }
        }
}
