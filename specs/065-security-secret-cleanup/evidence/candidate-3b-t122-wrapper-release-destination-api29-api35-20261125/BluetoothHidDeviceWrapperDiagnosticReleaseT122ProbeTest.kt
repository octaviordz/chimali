package com.chimali.security

import android.content.Context
import android.content.ContextWrapper
import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class BluetoothHidDeviceWrapperDiagnosticReleaseT122ProbeTest {
    @Test
    fun noAdapterWarningUsesPrivateFileAndDoesNotReachReleaseLogcat() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_WRAPPER_RELEASE_${System.currentTimeMillis()}"
        assertTrue("target must be non-debuggable", context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE == 0)
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L

        val wrapperContext = object : ContextWrapper(context) {
            override fun getSystemService(name: String): Any? =
                if (name == Context.BLUETOOTH_SERVICE) null else super.getSystemService(name)
        }
        val wrapperType = Class.forName("com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapper")
        val wrapper = wrapperType.getDeclaredConstructor(Context::class.java).newInstance(wrapperContext)
        val connect = wrapperType.getDeclaredMethod("connect", String::class.java).apply { isAccessible = true }
        assertFalse("null adapter returns false", connect.invoke(wrapper, marker) as Boolean)

        val appended = logFile.readFrom(if (logFile.exists() && logFile.length() < startingLength) 0L else startingLength)
        assertTrue("WARN diagnostic reaches configured private output", appended.contains("connect: BluetoothAdapter not available"))
        assertFalse("private output omits synthetic marker", appended.contains(marker))

        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
        val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
        assertFalse("non-debuggable target does not route warning to Logcat", logcat.contains("connect: BluetoothAdapter not available"))
        assertFalse("Logcat omits synthetic marker", logcat.contains(marker))
    }

    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return inputStream().bufferedReader().use { reader ->
            if (offset > 0) reader.skip(offset)
            reader.readText()
        }
    }
}