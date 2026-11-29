package com.chimali.security

import android.content.ContentProvider
import android.content.ContentValues
import android.content.pm.ApplicationInfo
import android.database.Cursor
import android.net.Uri
import android.os.Bundle
import android.os.Process
import androidx.annotation.Keep
import com.chimali.fido2.service.Fido2TransportService
import java.io.File
import java.io.RandomAccessFile
import java.util.concurrent.TimeUnit

/** DiagnosticRelease-only probe for the service's Bluetooth-permission rejection branch. */
@Keep
class T122TransportPermissionReleaseProbeProvider : ContentProvider() {
    override fun onCreate(): Boolean = true

    override fun call(method: String, arg: String?, extras: Bundle?): Bundle {
        check(method == METHOD_PERMISSION_REJECTED)
        val appContext = requireNotNull(context).applicationContext
        val marker = requireNotNull(extras?.getString(EXTRA_MARKER))
        require(marker.matches(Regex("SEC065_T122_[A-Z0-9_]{12,64}")))
        val logFile = appContext.filesDir.resolve("logs/fido2_crash_log.txt")
        val initialLength = if (logFile.exists()) logFile.length() else 0L

        // A normal service start lets the permission-rejection branch stop cleanly without
        // Android's foreground-service promotion deadline requiring startForeground().
        appContext.startService(Fido2TransportService.startIntent(appContext))
        val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(TIMEOUT_SECONDS)
        var appended = ""
        while (System.nanoTime() < deadline) {
            appended = readAppended(logFile, initialLength)
            if (appended.contains(PERMISSION_WARNING)) break
            Thread.sleep(POLL_INTERVAL_MILLIS)
        }
        check(appended.contains(PERMISSION_WARNING)) { "Permission-rejection diagnostic was absent from private output" }
        check(!appended.contains(marker) && !appended.contains("password=")) { "Synthetic marker reached private output" }

        return Bundle().apply {
            putBoolean(EXTRA_TARGET_DEBUGGABLE, appContext.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
            putInt(EXTRA_TARGET_PID, Process.myPid())
            putLong(EXTRA_INITIAL_LOG_LENGTH, initialLength)
            putString(EXTRA_EXPECTED_MESSAGE, PERMISSION_WARNING)
        }
    }

    private fun readAppended(file: File, initialLength: Long): String {
        if (!file.exists()) return ""
        return RandomAccessFile(file, "r").use { handle ->
            val offset = if (handle.length() < initialLength) 0L else initialLength
            handle.seek(offset)
            ByteArray((handle.length() - offset).toInt()).also(handle::readFully).decodeToString()
        }
    }

    override fun query(uri: Uri, projection: Array<out String>?, selection: String?, selectionArgs: Array<out String>?, sortOrder: String?): Cursor? = null
    override fun getType(uri: Uri): String? = null
    override fun insert(uri: Uri, values: ContentValues?): Uri? = null
    override fun delete(uri: Uri, selection: String?, selectionArgs: Array<out String>?): Int = 0
    override fun update(uri: Uri, values: ContentValues?, selection: String?, selectionArgs: Array<out String>?): Int = 0

    companion object {
        const val METHOD_PERMISSION_REJECTED = "permissionRejected"
        const val EXTRA_MARKER = "syntheticMarker"
        const val EXTRA_TARGET_DEBUGGABLE = "targetDebuggable"
        const val EXTRA_TARGET_PID = "targetPid"
        const val EXTRA_INITIAL_LOG_LENGTH = "initialLogLength"
        const val EXTRA_EXPECTED_MESSAGE = "expectedMessage"
        const val PERMISSION_WARNING = "Bluetooth permissions are unavailable; stopping transport service without a foreground restart"
        private const val TIMEOUT_SECONDS = 10L
        private const val POLL_INTERVAL_MILLIS = 50L
    }
}
