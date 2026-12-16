package com.chimali.fido2

import co.touchlab.kermit.LogWriter
import co.touchlab.kermit.Severity
import com.chimali.fido2.util.logging.PrivacyScrubbingLogWriter
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertIs
import kotlin.test.assertSame

class Fido2StartupSequenceTest {
    @Test
    fun installsPrivacyScrubbedWritersBeforeStaleNotificationCleanupAndWarmup() {
        val events = mutableListOf<String>()

        runFido2StartupSequence(
            installLogWriters = { events += "install-log-writers" },
            clearStaleNotification = { events += "clear-stale-notification" },
            startProviderWarmup = { events += "start-provider-warmup" },
        )

        assertEquals(
            listOf("install-log-writers", "clear-stale-notification", "start-provider-warmup"),
            events,
        )
    }

    @Test
    fun debugConfigurationCreatesPrivacyWriterBeforeLocalWriter() {
        val events = mutableListOf<String>()
        val localWriter = RecordingWriter()

        val writers =
            buildFido2LogWriters(
                isDebugBuild = true,
                createDebugWriter = {
                    events += "debug"
                    RecordingWriter()
                },
                createLocalWriter = {
                    events += "local"
                    localWriter
                },
            )

        assertEquals(listOf("debug", "local"), events)
        assertEquals(2, writers.size)
        assertIs<PrivacyScrubbingLogWriter>(writers[0])
        assertSame(localWriter, writers[1])
    }

    @Test
    fun releaseConfigurationDoesNotCreateDebugWriter() {
        val events = mutableListOf<String>()
        val localWriter = RecordingWriter()

        val writers =
            buildFido2LogWriters(
                isDebugBuild = false,
                createDebugWriter = {
                    events += "debug"
                    RecordingWriter()
                },
                createLocalWriter = {
                    events += "local"
                    localWriter
                },
            )

        assertEquals(listOf("local"), events)
        assertSame(localWriter, writers.single())
    }

    private class RecordingWriter : LogWriter() {
        override fun log(
            severity: Severity,
            message: String,
            tag: String,
            throwable: Throwable?,
        ) = Unit
    }
}
