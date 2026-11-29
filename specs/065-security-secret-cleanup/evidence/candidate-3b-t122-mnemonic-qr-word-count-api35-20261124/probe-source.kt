package com.chimali.fido2.presentation.ui

import android.Manifest
import android.app.Instrumentation
import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.test.platform.app.InstrumentationRegistry
import androidx.core.content.ContextCompat
import com.chimali.fido2.Fido2Initializer
import com.google.android.gms.tasks.Tasks
import com.google.mlkit.vision.barcode.BarcodeScanner
import com.google.mlkit.vision.barcode.BarcodeScanning
import com.google.mlkit.vision.barcode.common.Barcode
import com.google.mlkit.vision.common.InputImage
import io.mockk.every
import io.mockk.mockk
import io.mockk.mockkStatic
import io.mockk.unmockkStatic
import java.io.File
import java.util.concurrent.atomic.AtomicBoolean
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test

class MnemonicQrScannerT122WordCountDeviceTest {
    @get:Rule
    val composeRule = createAndroidComposeRule<ComponentActivity>()

    @Test
    fun invalidSyntheticBarcodeLogsOnlyWordCount() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val permissionContext = instrumentation.context
        val hadCameraPermission =
            ContextCompat.checkSelfPermission(permissionContext, Manifest.permission.CAMERA) ==
                android.content.pm.PackageManager.PERMISSION_GRANTED
        instrumentation.uiAutomation.grantRuntimePermission(permissionContext.packageName, Manifest.permission.CAMERA)
        Fido2Initializer.init(context)

        val marker = "SEC065_T122_QR_RAW_VALUE_MARKER_20261124"
        val fixedMessage = "QR scan had 1 words, need 24. Continuing scanner..."
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val scanner = mockk<BarcodeScanner>()
        val barcode = mockk<Barcode>()
        every { barcode.getRawValue() } returns marker
        val supplied = AtomicBoolean(false)
        every { scanner.process(any<InputImage>()) } answers {
            Tasks.forResult<List<Barcode>>(
                if (supplied.compareAndSet(false, true)) listOf(barcode) else emptyList(),
            )
        }
        every { scanner.close() } returns Unit
        mockkStatic(BarcodeScanning::class)
        every { BarcodeScanning.getClient() } returns scanner
        val showScanner = mutableStateOf(true)

        try {
            composeRule.setContent {
                if (showScanner.value) MnemonicQrScanner(onScan = {})
            }
            composeRule.waitUntil(20_000) {
                logFile.isFile && logFile.length() > oldLength && fixedMessage in logFile.readText().drop(oldLength.toInt())
            }
            instrumentation.runOnMainSync { showScanner.value = false }
            composeRule.waitForIdle()
            val privateOutput = logFile.readText().drop(oldLength.toInt())
            val processLogcat = instrumentation.readProcessLogcat(Process.myPid())
            assertTrue("fixed word-count diagnostic should reach the configured private writer", fixedMessage in privateOutput)
            assertTrue("fixed word-count diagnostic should reach configured process Logcat", fixedMessage in processLogcat)
            assertFalse("raw QR marker must not reach private output", marker in privateOutput)
            assertFalse("raw QR marker must not reach process Logcat", marker in processLogcat)
            Log.i(CAPTURE_TAG, "PRIVATE_FILE: ${privateOutput.lines().last { fixedMessage in it }}")
            Log.i(CAPTURE_TAG, "PROCESS_LOGCAT: ${processLogcat.lines().last { fixedMessage in it }}")
        } finally {
            instrumentation.runOnMainSync { showScanner.value = false }
            composeRule.waitForIdle()
            unmockkStatic(BarcodeScanning::class)
            if (!hadCameraPermission) {
                instrumentation.uiAutomation.revokeRuntimePermission(permissionContext.packageName, Manifest.permission.CAMERA)
            }
        }
    }

    private fun Instrumentation.readProcessLogcat(pid: Int): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d -t 500 --pid $pid -v raw")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private companion object {
        const val CAPTURE_TAG = "SEC065-T122-QR-CAPTURE"
    }
}
