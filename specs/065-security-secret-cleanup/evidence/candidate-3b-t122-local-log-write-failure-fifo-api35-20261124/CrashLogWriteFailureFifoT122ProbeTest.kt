package com.chimali.security

import android.content.ContextWrapper
import android.system.Os
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Severity
import com.chimali.fido2.util.logging.AndroidLogDirectoryProvider
import com.chimali.fido2.util.logging.LocalCrashReportingLogWriter
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.FileInputStream
import java.io.PrintStream
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit
import java.util.concurrent.atomic.AtomicReference
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class CrashLogWriteFailureFifoT122ProbeTest {
    @Test
    fun fifoReaderClosureUsesFixedWriteFailureFallback() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val marker = "SEC065_T122_FIFO_WRITE_FAILURE_${System.currentTimeMillis()}"
        val runDirectory = context.filesDir.resolve("t122-fifo-write-failure-${System.currentTimeMillis()}")
        assertTrue("Unique temporary directory must be created", runDirectory.mkdir())

        val readerReady = CountDownLatch(1)
        val allowReaderClose = CountDownLatch(1)
        val writerFailure = AtomicReference<Throwable?>(null)
        val readerFailure = AtomicReference<Throwable?>(null)
        val fifo = runDirectory.resolve("logs/fido2_crash_log.txt")
        val captured = ByteArrayOutputStream()
        val previousErr = System.err
        var writerThread: Thread? = null
        var readerThread: Thread? = null
        try {
            val isolatedContext =
                object : ContextWrapper(context) {
                    override fun getFilesDir(): File = runDirectory
                }
            val writer = LocalCrashReportingLogWriter(AndroidLogDirectoryProvider(isolatedContext))
            Os.mkfifo(fifo.absolutePath, 384)
            val message = "diagnostic=${"safe-text, ".repeat(200_000)} marker=$marker"

            readerThread =
                Thread {
                    try {
                        FileInputStream(fifo).use {
                            readerReady.countDown()
                            allowReaderClose.await()
                        }
                    } catch (failure: Throwable) {
                        readerFailure.set(failure)
                        readerReady.countDown()
                    }
                }.apply { name = "t122-fifo-reader" }
            writerThread =
                Thread {
                    try {
                        writer.log(Severity.Error, message, "SEC065_TAG_$marker", IllegalStateException("private=$marker"))
                    } catch (failure: Throwable) {
                        writerFailure.set(failure)
                    }
                }.apply { name = "t122-fifo-writer" }

            System.setErr(PrintStream(captured))
            readerThread.start()
            writerThread.start()
            assertTrue("FIFO reader must pair with the sink open", readerReady.await(5, TimeUnit.SECONDS))
            Thread.sleep(250)
            allowReaderClose.countDown()
            writerThread.join(10_000)
            readerThread.join(10_000)

            assertFalse("Writer thread must complete after the reader closes", writerThread.isAlive)
            assertFalse("Reader thread must complete", readerThread.isAlive)
            assertEquals("Sink I/O failure must be handled by the writer", null, writerFailure.get())
            assertEquals("FIFO setup must not fail", null, readerFailure.get())
            assertEquals(
                "The inner write/flush catch must emit only its fixed fallback",
                "CrashReportingWriter: write failed",
                captured.toString().trim(),
            )
            assertFalse("Fallback must omit synthetic marker", captured.toString().contains(marker))
            assertFalse("Fallback must omit private path", captured.toString().contains(runDirectory.absolutePath))
        } finally {
            allowReaderClose.countDown()
            System.setErr(previousErr)
            writerThread?.join(10_000)
            readerThread?.join(10_000)
            runDirectory.deleteRecursively()
        }
    }
}
