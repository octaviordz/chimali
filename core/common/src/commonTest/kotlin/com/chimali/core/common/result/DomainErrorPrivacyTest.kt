package com.chimali.core.common.result

import com.chimali.core.common.annotation.Req
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse

class DomainErrorPrivacyTest {
    @Test
    @Req("NFR-SEC-030", "FR-008", "FR-009")
    fun `domain error and outcome string forms omit untrusted messages and causes`() {
        val secretMarker = "synthetic-sensitive-error-marker"
        val cause = IllegalStateException("synthetic-sensitive-cause-marker")
        val errors =
            listOf(
                DomainError.NetworkError(secretMarker, cause),
                DomainError.DatabaseError(secretMarker, cause),
                DomainError.StorageError(secretMarker, cause),
                DomainError.SecurityError(secretMarker, cause),
                DomainError.CryptoError(secretMarker, cause),
                DomainError.ValidationError(secretMarker, cause),
                DomainError.OperationDenied(secretMarker, cause),
                DomainError.OperationCanceled(secretMarker, cause),
                DomainError.NotFound(secretMarker, cause),
                DomainError.UnknownError(secretMarker, cause),
            )

        errors.forEach { error ->
            val errorString = error.toString()
            val outcomeString = Outcome.Error(error).toString()

            assertFalse(errorString.contains(secretMarker))
            assertFalse(errorString.contains(cause.message.orEmpty()))
            assertFalse(outcomeString.contains(secretMarker))
            assertFalse(outcomeString.contains(cause.message.orEmpty()))
            assertEquals("DomainError.${error::class.simpleName}", errorString)
        }
    }
}
