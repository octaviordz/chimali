package com.chimali.fido2.util.performance

import android.os.Build
import android.os.Trace
import androidx.test.ext.junit.runners.AndroidJUnit4
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withContext
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeTrue
import org.junit.Test
import org.junit.runner.RunWith

/**
 * Drives the real lookup-trace path on-device so an external logcat capture can verify
 * the sink output carries only correlation fields and no sensitive markers.
 */
@RunWith(AndroidJUnit4::class)
class LookupTraceSinkPrivacyDeviceTest {
    @Test
    fun lookupSectionEmitsSinkEventsWithCorrelationFieldsOnly() =
        runBlocking {
            assumeTrue(
                "Async app trace sections require Android Q or newer",
                Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q,
            )
            assumeTrue("Start Perfetto with this test app in atrace_apps", Trace.isEnabled())

            val operation =
                Fido2OperationTraceContext(
                    "synthetic-sink-privacy-probe",
                    SYNTHETIC_OPERATION_COOKIE,
                )
            withContext(operation) {
                PerformanceTrace.section(LOOKUP_SECTION) {
                    delay(SUSPENSION_DELAY_MILLIS)
                    withContext(Dispatchers.IO) { Thread.yield() }
                }
            }

            assertTrue(operation.correlation.hasLookupMapping())
            withTimeout(CORRELATION_COMPLETION_TIMEOUT_MS) {
                while (!operation.correlation.isComplete()) delay(1)
            }
            assertTrue(operation.correlation.isComplete())
        }

    private companion object {
        const val LOOKUP_SECTION = "Fido2.Registration.SettingsLookup"
        const val SYNTHETIC_OPERATION_COOKIE = 840199
        const val SUSPENSION_DELAY_MILLIS = 5L
        const val CORRELATION_COMPLETION_TIMEOUT_MS = 5_000L
    }
}
