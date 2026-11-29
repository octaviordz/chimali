package com.chimali.security

import androidx.test.ext.junit.runners.AndroidJUnit4
import com.chimali.core.domain.model.ConsentOperationType
import com.chimali.core.domain.model.SensitiveText
import com.chimali.core.domain.model.UserConsentRecord
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Diagnostic-only check: distinguish Android Regex/CharSequence behavior from R8 optimization. */
@RunWith(AndroidJUnit4::class)
class SensitiveTextRpValidationDiagnosticTest {
    @Test
    fun sensitiveTextRpValidationMatchesUnminifiedAndroidBehavior() {
        val pattern = "^https?://[a-zA-Z0-9.-]+(:[0-9]+)?(/[a-zA-Z0-9./_-]*)?$"
        val plainMatches = Regex(pattern).matches("https://example.com")
        val owner = SensitiveText.copyOf("https://example.com")
        val sensitiveMatches = try {
            Regex(pattern).matches(owner)
        } finally {
            owner.erase()
        }
        val consent = try {
            UserConsentRecord.fromText("SYNTHETIC_CONSENT", ConsentOperationType.REGISTRATION, "https://example.com")
        } catch (failure: IllegalArgumentException) {
            assertTrue("Only fixed RP validation wording is expected", failure.message == "RP ID must be a valid domain or HTTPS origin")
            null
        }
        try {
            assertTrue("Literal String should match the RP rule", plainMatches)
            assertFalse("Diagnostic expectation: same characters in SensitiveText are rejected", sensitiveMatches)
            assertNull("Consent factory should reproduce the RP validation rejection", consent)
        } finally {
            consent?.eraseSensitiveText()
        }
    }
}
