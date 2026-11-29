package com.chimali.fido2.util.performance

import co.touchlab.kermit.LogWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class AndroidLookupTraceEventSinkT122ProbeTest {
    @Test
    fun mappingAndTerminalEmitOnlySyntheticCorrelationFields() {
        val processSession = "synthetic-t122-process-session-7a9c"
        val records = mutableListOf<Triple<Severity, String, String>>()
        val previousWriters = Logger.mutableConfig.logWriterList
        val previousSeverity = Logger.mutableConfig.minSeverity
        try {
            Logger.setMinSeverity(Severity.Verbose)
            Logger.setLogWriters(
                object : LogWriter() {
                    override fun log(
                        severity: Severity,
                        message: String,
                        tag: String,
                        throwable: Throwable?,
                    ) {
                        records += Triple(severity, tag, message)
                        check(throwable == null)
                    }
                },
            )
            val context = Fido2OperationTraceContext(processSession, 41)
            val accepted = context.correlation.recordLookupCookie(42)

            AndroidLookupTraceEventSink.mapping(context, 42, accepted)
            AndroidLookupTraceEventSink.terminal(
                context,
                LookupTraceOutcome.FAILED,
                valid = true,
                complete = true,
            )

            assertEquals(2, records.size)
            assertTrue(records.all { (_, tag, _) -> tag == "ChimaliT062" })
            assertEquals(
                "event=lookup_mapping process_session=$processSession operation_cookie=41 lookup_trace_cookie=42 accepted=true",
                records[0].third,
            )
            assertEquals(
                "event=lookup_terminal process_session=$processSession operation_cookie=41 lookup_trace_cookie=42 outcome=failed valid=true complete=true",
                records[1].third,
            )
        } finally {
            Logger.setLogWriters(previousWriters)
            Logger.setMinSeverity(previousSeverity)
        }
    }
}
