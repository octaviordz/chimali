package com.chimali.fido2

import kotlin.test.Test
import kotlin.test.assertEquals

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
}
