package com.chimali.fido2.util.performance

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import java.io.File
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class Fido2InitializerT122DeviceProbeTest {
    @Test
    fun initializedCandidateWritersCaptureSyntheticLookupEvents() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)

        val operation = Fido2OperationTraceContext("SEC065_T122_INIT_LOOKUP_20261123_C8E1", 81)
        val accepted = operation.correlation.recordLookupCookie(123)
        AndroidLookupTraceEventSink.mapping(operation, 123, accepted)
        AndroidLookupTraceEventSink.terminal(
            operation,
            LookupTraceOutcome.FAILED,
            valid = true,
            complete = true,
        )

        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        assertTrue("Fido2Initializer should configure the private crash log", logFile.isFile)
        val contents = logFile.readText()
        assertTrue("Configured private writer should contain mapping event", "event=lookup_mapping" in contents)
        assertTrue("Configured private writer should contain terminal event", "event=lookup_terminal" in contents)
        assertTrue("Synthetic process session should remain correlated", "SEC065_T122_INIT_LOOKUP_20261123_C8E1" in contents)
    }
}
