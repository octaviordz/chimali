package com.chimali.fido2.util.performance

import androidx.test.ext.junit.runners.AndroidJUnit4
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.fido2.util.logging.PrivacyScrubbingLogWriter
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class AndroidLookupTraceEventSinkT122DeviceProbeTest {
    @Test
    fun emitSyntheticLookupCorrelationToAndroidLogcat() {
        val processSession = "SEC065_T122_LOOKUP_SINK_20261123_A7D3"
        val previousWriters = Logger.mutableConfig.logWriterList
        val previousSeverity = Logger.mutableConfig.minSeverity
        try {
            Logger.setMinSeverity(Severity.Verbose)
            Logger.setLogWriters(PrivacyScrubbingLogWriter(LogcatWriter()))

            val context = Fido2OperationTraceContext(processSession, 73)
            val accepted = context.correlation.recordLookupCookie(109)
            AndroidLookupTraceEventSink.mapping(context, 109, accepted)
            AndroidLookupTraceEventSink.terminal(
                context,
                LookupTraceOutcome.FAILED,
                valid = true,
                complete = true,
            )
        } finally {
            Logger.setLogWriters(previousWriters)
            Logger.setMinSeverity(previousSeverity)
        }
    }
}
