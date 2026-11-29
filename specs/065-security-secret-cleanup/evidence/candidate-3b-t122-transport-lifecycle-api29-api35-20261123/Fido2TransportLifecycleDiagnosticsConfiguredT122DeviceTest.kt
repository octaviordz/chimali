package com.chimali.fido2.service

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import java.io.File
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class Fido2TransportLifecycleDiagnosticsConfiguredT122DeviceTest {
    @Test
    fun lifecycleFailureLabelsOmitSyntheticExceptionDetails() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_TRANSPORT_FAILURE_DETAIL_20261123_5E91"
        val failure = Result.failure<Unit>(IllegalStateException(marker))
        TransportLifecycleFailure.entries.forEach { operation ->
            logTransportLifecycleFailure(failure, operation)
        }

        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        assertTrue("configured private writer should create the crash log", logFile.isFile)
        val output = logFile.readText()
        listOf(
            "Transport connect failed",
            "Transport disconnect failed",
            "Transport cleanup before retry failed",
            "Transport retry failed",
        ).forEach { label ->
            assertTrue("configured private writer should contain $label", label in output)
        }
        assertTrue("synthetic failure detail must not reach private writer", marker !in output)
    }
}
