package com.chimali.security

import android.content.ContextWrapper
import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import com.chimali.fido2.Fido2Initializer
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.PrintStream
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class Fido2InitializerFallbackDiagnosticReleaseT122ProbeTest {
    @Test
    fun initializerUsesFixedFallbackWhenDiagnosticReleasePrivateLogPathIsUnavailable() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val targetContext = instrumentation.targetContext
        val marker = "SEC065_T122_R8_FALLBACK_MARKER_7D31"
        val isolatedRoot = targetContext.cacheDir.resolve("t122-r8-fallback-path-blocker")
        isolatedRoot.deleteRecursively()
        isolatedRoot.mkdirs()
        isolatedRoot.resolve("logs").writeText(marker)
        val isolatedContext =
            object : ContextWrapper(targetContext) {
                override fun getFilesDir(): File = isolatedRoot
            }
        val originalErr = System.err
        val capturedErr = ByteArrayOutputStream()
        val capturedStream = PrintStream(capturedErr, true, Charsets.UTF_8.name())

        try {
            System.setErr(capturedStream)
            Fido2Initializer.init(isolatedContext)
            Logger.i("CTAPHID_INIT: channel assigned; synthetic=$marker")

            val fallback = capturedErr.toString(Charsets.UTF_8.name())
            assertTrue(
                "diagnosticRelease emits only the fixed unavailable fallback",
                fallback.contains("CrashReportingWriter: local log unavailable"),
            )
            assertFalse("fallback omits synthetic message marker", fallback.contains(marker))
            assertFalse("fallback omits isolated path", fallback.contains(isolatedRoot.absolutePath))
            assertFalse("fallback omits filesystem exception detail", fallback.contains("not a directory"))

            val descriptor =
                instrumentation.uiAutomation.executeShellCommand(
                    "logcat -d --pid=${Process.myPid()} -v brief",
                )
            val logcat =
                ParcelFileDescriptor.AutoCloseInputStream(descriptor)
                    .bufferedReader()
                    .use { it.readText() }
            assertFalse("non-debuggable writer does not expose the message to Logcat", logcat.contains(marker))
            assertFalse("non-debuggable writer routes CTAPHID_INIT only to the private sink", logcat.contains("CTAPHID_INIT: channel assigned"))
            Log.i(
                "T122ProbeEvidence",
                "diagnosticRelease initializer fallback assertion passed; synthetic markers absent from fallback and process Logcat",
            )
        } finally {
            System.setErr(originalErr)
            capturedStream.close()
            isolatedRoot.deleteRecursively()
            Logger.setLogWriters(emptyList())
            Fido2Initializer.init(targetContext)
        }
    }
}
