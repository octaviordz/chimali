package com.chimali.fido2.domain.service.impl

import android.app.KeyguardManager
import android.os.Build
import android.os.SystemClock
import androidx.biometric.BiometricManager
import com.chimali.core.common.annotation.Req
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.UserConsentRecord
import com.chimali.core.domain.time.TimeProvider
import com.chimali.core.domain.valueobject.RpId
import com.chimali.fido2.domain.repository.UserConsentRepository
import com.chimali.fido2.domain.service.BiometricEnrollmentStatus
import com.chimali.fido2.domain.service.BiometricStrength
import com.chimali.fido2.domain.service.BiometricType
import com.chimali.fido2.domain.service.PinConfiguration
import com.chimali.fido2.domain.service.UserVerificationAvailability
import com.chimali.fido2.domain.service.UserVerificationRequirement
import com.chimali.fido2.domain.service.UserVerificationService
import com.chimali.fido2.domain.service.VerificationContext
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.collect
import kotlinx.coroutines.flow.flow
import org.koin.core.annotation.Single

@Single
class UserVerificationServiceImpl(
    private val biometricManager: BiometricManager,
    private val keyguardManager: KeyguardManager,
    private val timeProvider: TimeProvider,
    private val userConsentRepository: UserConsentRepository,
) : UserVerificationService {
    private var elapsedRealtimeMs: () -> Long = SystemClock::elapsedRealtime

    /** Host-test seam for deterministic cache-expiration checks. */
    internal constructor(
        biometricManager: BiometricManager,
        keyguardManager: KeyguardManager,
        timeProvider: TimeProvider,
        userConsentRepository: UserConsentRepository,
        elapsedRealtimeMs: () -> Long,
    ) : this(biometricManager, keyguardManager, timeProvider, userConsentRepository) {
        this.elapsedRealtimeMs = elapsedRealtimeMs
    }

    companion object {
        /** How long a cached availability result is considered fresh (10 seconds). */
        private const val CACHE_TTL_MS = 10_000L
        private const val MAX_PIN_LENGTH = 16
        private const val MIN_PIN_LENGTH = 4
        private const val DEFAULT_LOCKOUT_DURATION = 30_000L
        private const val DEFAULT_MAX_ATTEMPTS = 3
    }

    // ── Biometric availability cache ──────────────────────────────────────────
    //
    // Problem: BiometricManager.canAuthenticate() performs a synchronous Binder IPC
    // call into the Android SystemServer (BiometricService). On Android 12+, this
    // IPC call consistently adds 30–150ms per invocation. During a single GetAssertion
    // ceremony, getUserVerificationAvailability() calls canAuthenticate() TWICE
    // (once for BIOMETRIC_STRONG, once for DEVICE_CREDENTIAL), contributing up to
    // 300ms of unnecessary overhead to the NFR-PERF-030 budget when the result is
    // always the same within a short session window.
    //
    // Fix: Cache the result for CACHE_TTL_MS (10 seconds). This is safe because:
    //  - The device lock state cannot change mid-ceremony without the user dismissing
    //    the Bluetooth session first (the screen cannot lock while HID reports are
    //    being exchanged without interrupting the CTAP2 channel).
    //  - Even if the cache is stale, the actual biometric authentication (which is
    //    NOT cached here) would still catch a changed state and deny the ceremony.
    //  - The TTL (10s) is short enough to reflect user-initiated enrolment changes
    //    (e.g., adding a new fingerprint) within the same session.
    //
    // Thread safety: Both fields are @Volatile. Reads and writes are individually
    // atomic on JVM. A minor TOCTOU window between the TTL check and the write-back
    // is intentionally tolerated — the worst outcome is one extra redundant IPC call
    // (a cache miss), never an inconsistent state.

    /**
     * The most recently computed [UserVerificationAvailability], or null if never queried.
     * Written after every cache miss; read on every call to [getUserVerificationAvailability].
     */
    @Volatile private var cachedAvailability: UserVerificationAvailability? = null

    /**
     * Monotonic elapsed-realtime timestamp (ms) at which [cachedAvailability] was last populated.
     * Wall-clock changes must not extend the security-posture cache lifetime.
     */
    @Volatile private var cacheTimestampMs: Long = 0L

    // ── UserVerificationService implementation ────────────────────────────────

    override suspend fun getUserVerificationAvailability(): UserVerificationAvailability {
        // ── Fast path: return cached result if still within TTL ───────────────
        val now = elapsedRealtimeMs()
        cachedAvailability?.let { cached ->
            if (now - cacheTimestampMs < CACHE_TTL_MS) {
                return cached // ← no Binder IPC; just a memory read
            }
        }

        // ── Slow path: cache miss — query BiometricManager via Binder IPC ─────
        // This is the only code path that crosses the process boundary into
        // SystemServer. Both calls are made here and their results merged into a
        // single UserVerificationAvailability so that subsequent calls within the
        // same ceremony hit the cache.
        val biometricAvailable =
            biometricManager.canAuthenticate(
                BiometricManager.Authenticators.BIOMETRIC_STRONG,
            ) == BiometricManager.BIOMETRIC_SUCCESS
        val pinAvailable = isDeviceCredentialAvailable()

        val result =
            UserVerificationAvailability(
                isBiometricAvailable = biometricAvailable,
                isPinAvailable = pinAvailable,
                isDeviceLockAvailable = pinAvailable,
                supportedBiometricTypes = if (biometricAvailable) listOf(BiometricType.FINGERPRINT) else emptyList(),
                maxPinLength = MAX_PIN_LENGTH,
                minPinLength = MIN_PIN_LENGTH,
                biometricStrength = BiometricStrength.STRONG,
            )

        // Write-back: store result and snapshot the time for the next TTL check.
        cachedAvailability = result
        cacheTimestampMs = now
        return result
    }

    /**
     * Clears the cached availability result, forcing a fresh Binder IPC query
     * on the next call to [getUserVerificationAvailability].
     *
     * Call this when you know the device lock/biometric state has changed (e.g.,
     * after a HID disconnect or from a BiometricManager enrolment intent result).
     */
    fun invalidateAvailabilityCache() {
        cachedAvailability = null
        cacheTimestampMs = 0L
    }

    override suspend fun isBiometricAvailable(): Boolean =
        biometricManager.canAuthenticate(
            BiometricManager.Authenticators.BIOMETRIC_STRONG,
        ) == BiometricManager.BIOMETRIC_SUCCESS

    override suspend fun isPinAvailable(): Boolean = isDeviceCredentialAvailable()

    private fun isDeviceCredentialAvailable(): Boolean =
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.R) {
            // Android 10 and earlier do not support DEVICE_CREDENTIAL in canAuthenticate().
            // KeyguardManager recognizes PIN, pattern, and password on those releases.
            keyguardManager.isDeviceSecure
        } else {
            biometricManager.canAuthenticate(
                BiometricManager.Authenticators.DEVICE_CREDENTIAL,
            ) == BiometricManager.BIOMETRIC_SUCCESS
        }

    override suspend fun getBiometricEnrollmentStatus(): BiometricEnrollmentStatus {
        val canAuth =
            biometricManager.canAuthenticate(
                BiometricManager.Authenticators.BIOMETRIC_STRONG,
            ) == BiometricManager.BIOMETRIC_SUCCESS
        return BiometricEnrollmentStatus(
            isEnrolled = canAuth,
            enrolledTypes = if (canAuth) listOf(BiometricType.FINGERPRINT) else emptyList(),
            enrollmentStrength = BiometricStrength.STRONG,
            lastUpdated = timeProvider.now(),
        )
    }

    override suspend fun getPinConfiguration(): PinConfiguration =
        PinConfiguration(
            minLength = MIN_PIN_LENGTH,
            maxLength = MAX_PIN_LENGTH,
            isComplexityRequired = false,
            allowedSpecialChars = null,
            maxAttempts = DEFAULT_MAX_ATTEMPTS,
            lockoutDuration = DEFAULT_LOCKOUT_DURATION,
        )

    override suspend fun recordUserConsent(consent: UserConsentRecord): Outcome<Unit, DomainError> =
        userConsentRepository.recordConsent(consent).fold(
            onSuccess = { Outcome.Success(Unit) },
            onFailure = { Outcome.Error(DomainError.DatabaseError("Unable to persist user consent")) },
        )

    override fun getRecentConsentRecords(
        rpId: RpId?,
        limit: Int,
    ): Flow<UserConsentRecord> =
        flow {
            if (limit <= 0) return@flow
            var emitted = 0
            val records =
                if (rpId ==
                    null
                ) {
                    userConsentRepository.getAllConsentRecords()
                } else {
                    userConsentRepository.getConsentRecordsByRpId(rpId)
                }
            val pendingOwners = mutableListOf<UserConsentRecord>()
            try {
                records.collect { batch ->
                    pendingOwners.addAll(batch)
                    while (pendingOwners.isNotEmpty()) {
                        val record = pendingOwners.first()
                        if (emitted >= limit) {
                            record.eraseSensitiveText()
                            pendingOwners.removeAt(0)
                            continue
                        }
                        emitted++
                        var transferred = false
                        try {
                            emit(record)
                            transferred = true
                        } finally {
                            // Match repository batch ownership: downstream failure means ownership
                            // did not transfer, so erase the current record before propagating.
                            if (!transferred) record.eraseSensitiveText()
                        }
                        pendingOwners.removeAt(0)
                    }
                }
            } finally {
                pendingOwners.forEach(UserConsentRecord::eraseSensitiveText)
            }
        }

    /** Current verification policy borrows the RP only for this decision and retains no association. */
    @Req("NFR-SEC-041", "TR-AUTH-031")
    override suspend fun isUserVerificationRequiredForText(
        rpId: CharSequence,
        operationType: String,
        context: VerificationContext?,
    ): UserVerificationRequirement = UserVerificationRequirement.PREFERRED

    override suspend fun isUserVerificationRequired(
        rpId: RpId,
        operationType: String,
        context: VerificationContext?,
    ): UserVerificationRequirement = UserVerificationRequirement.PREFERRED
}
