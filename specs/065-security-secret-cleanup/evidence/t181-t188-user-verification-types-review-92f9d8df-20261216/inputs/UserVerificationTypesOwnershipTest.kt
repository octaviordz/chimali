package com.chimali.fido2.domain.service

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertNull
import kotlin.test.assertTrue
import kotlinx.datetime.Instant

class UserVerificationTypesOwnershipTest {
    @Test
    fun `availability reports no method when all sources are unavailable`() {
        val availability =
            UserVerificationAvailability(
                isBiometricAvailable = false,
                isPinAvailable = false,
                isDeviceLockAvailable = false,
                supportedBiometricTypes = emptyList(),
                maxPinLength = 8,
                minPinLength = 4,
                biometricStrength = BiometricStrength.WEAK,
            )

        assertFalse(availability.hasAnyVerificationMethod())
        assertEquals(VerificationMethod.NONE, availability.getBestAvailableMethod())
    }

    @Test
    fun `availability prefers biometric then pin then device lock`() {
        fun availability(
            biometric: Boolean,
            pin: Boolean,
            lock: Boolean,
        ) = UserVerificationAvailability(
            isBiometricAvailable = biometric,
            isPinAvailable = pin,
            isDeviceLockAvailable = lock,
            supportedBiometricTypes = emptyList(),
            maxPinLength = 8,
            minPinLength = 4,
            biometricStrength = BiometricStrength.WEAK,
        )

        assertEquals(VerificationMethod.BIOMETRIC, availability(true, true, true).getBestAvailableMethod())
        assertEquals(VerificationMethod.PIN, availability(false, true, true).getBestAvailableMethod())
        assertEquals(VerificationMethod.DEVICE_LOCK, availability(false, false, true).getBestAvailableMethod())
    }

    @Test
    fun `enrollment status exposes strongest enrolled biometric type only when enrolled`() {
        val enrolled =
            BiometricEnrollmentStatus(
                isEnrolled = true,
                enrolledTypes = listOf(BiometricType.FINGERPRINT, BiometricType.IRIS),
                enrollmentStrength = BiometricStrength.STRONG,
                lastUpdated = Instant.fromEpochMilliseconds(0),
            )
        assertTrue(enrolled.hasAnyEnrollment())
        assertEquals(BiometricType.IRIS, enrolled.getStrongestType())

        val emptyTypes = enrolled.copy(enrolledTypes = emptyList())
        assertFalse(emptyTypes.hasAnyEnrollment())

        val notEnrolled = enrolled.copy(isEnrolled = false)
        assertFalse(notEnrolled.hasAnyEnrollment())
    }

    @Test
    fun `pin configuration enforces length bounds`() {
        val config =
            PinConfiguration(
                minLength = 4,
                maxLength = 8,
                isComplexityRequired = false,
                allowedSpecialChars = null,
                maxAttempts = 3,
                lockoutDuration = 30_000L,
            )

        assertTrue(config.validatePin("1234"))
        assertTrue(config.validatePin("12345678"))
        assertFalse(config.validatePin("123"))
        assertFalse(config.validatePin("123456789"))
    }

    @Test
    fun `pin configuration complexity requires letter and digit`() {
        val config =
            PinConfiguration(
                minLength = 4,
                maxLength = 8,
                isComplexityRequired = true,
                allowedSpecialChars = "!@#",
                maxAttempts = 3,
                lockoutDuration = 30_000L,
            )

        assertTrue(config.validatePin("ab12"))
        assertFalse(config.validatePin("abcd"))
        assertFalse(config.validatePin("1234"))
    }

    @Test
    fun `verification types retain policy metadata but no pin or biometric template`() {
        val config =
            PinConfiguration(
                minLength = 4,
                maxLength = 8,
                isComplexityRequired = true,
                allowedSpecialChars = "!@#",
                maxAttempts = 3,
                lockoutDuration = 30_000L,
            )
        val pinSentinel = "Ab12"

        assertTrue(config.validatePin(pinSentinel))
        assertEquals(
            setOf(
                "minLength",
                "maxLength",
                "isComplexityRequired",
                "allowedSpecialChars",
                "maxAttempts",
                "lockoutDuration",
            ),
            PinConfiguration::class.java.declaredFields
                .filterNot {
                    it.isSynthetic || it.name.startsWith("\$")
                }.map { it.name }
                .toSet(),
        )
        assertEquals(
            setOf(
                "isBiometricAvailable",
                "isPinAvailable",
                "isDeviceLockAvailable",
                "supportedBiometricTypes",
                "maxPinLength",
                "minPinLength",
                "biometricStrength",
            ),
            UserVerificationAvailability::class.java.declaredFields
                .filterNot {
                    it.isSynthetic ||
                        it.name.startsWith("\$")
                }.map { it.name }
                .toSet(),
        )
        assertEquals(
            setOf("isEnrolled", "enrolledTypes", "enrollmentStrength", "lastUpdated"),
            BiometricEnrollmentStatus::class.java.declaredFields
                .filterNot {
                    it.isSynthetic || it.name.startsWith("\$")
                }.map { it.name }
                .toSet(),
        )
        assertFalse(PinConfiguration::class.java.declaredFields.any { it.name == "pin" })
    }

    @Test
    fun `biometric type parsing is case-insensitive and maps unknown to none`() {
        assertEquals(BiometricType.FINGERPRINT, BiometricType.fromString("Fingerprint"))
        assertEquals(BiometricType.FACE, BiometricType.fromString("FACE"))
        assertEquals(BiometricType.IRIS, BiometricType.fromString("iris"))
        assertEquals(BiometricType.VOICE, BiometricType.fromString("Voice"))
        assertEquals(BiometricType.NONE, BiometricType.fromString("retina"))
        assertEquals(BiometricType.NONE, BiometricType.fromString(""))
    }

    @Test
    fun `verification state and context enums expose the expected contract surface`() {
        assertTrue(VerificationState.entries.contains(VerificationState.CANCELLED))
        assertTrue(VerificationState.entries.contains(VerificationState.ERROR))
        assertTrue(VerificationContext.entries.contains(VerificationContext.CREDENTIAL_CREATION))
        assertNull(BiometricType.fromString("unknown").takeIf { it != BiometricType.NONE })
    }
}
