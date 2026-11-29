package com.chimali.security

import android.content.ContentProvider
import android.content.ContentValues
import android.content.pm.ApplicationInfo
import android.database.Cursor
import android.net.Uri
import android.os.Bundle
import android.os.Process
import androidx.annotation.Keep
import com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapper
import com.chimali.fido2.data.transport.BluetoothHidTransportImpl
import kotlinx.coroutines.runBlocking
import org.koin.core.context.GlobalContext

/** Same-DEX release probe that calls the production transport with Bluetooth permission denied. */
@Keep
class T122BluetoothHidTransportDiagnosticReleaseProbeProvider : ContentProvider() {
    override fun onCreate(): Boolean = true

    override fun call(method: String, arg: String?, extras: Bundle?): Bundle {
        check(method == METHOD_CONNECT_PERMISSION_FAILURE)
        val appContext = requireNotNull(context).applicationContext
        val logFile = appContext.filesDir.resolve("logs/fido2_crash_log.txt")
        val initialLength = if (logFile.exists()) logFile.length() else 0L
        val koin = GlobalContext.get()
        // Use a fresh wrapper so Application startup's background connection attempt cannot
        // race this permission-denial probe through the shared singleton.
        val wrapper = BluetoothHidDeviceWrapper(appContext)
        val transport =
            BluetoothHidTransportImpl(
                hidWrapper = wrapper,
                hidReportParser = koin.get(),
                makeCredentialHandler = koin.get(),
                getAssertionHandler = koin.get(),
                responseBuilder = koin.get(),
                authenticatorInfoProvider = koin.get(),
                fido2EventBus = koin.get(),
                pairedDeviceEventCoordinator = koin.get(),
                userVerificationService = koin.get(),
                masterSeedProvider = koin.get(),
            )
        var permissionFailureFrames = ""
        val outcome =
            try {
                val result = runBlocking { transport.connect() }
                check(result.isFailure) { "Transport unexpectedly connected while Bluetooth permission was denied" }
                OUTCOME_RETURNED_FAILURE
            } catch (failure: SecurityException) {
                // Record the real platform branch. In particular, permission can be rejected
                // during stale-app unregister before connect() reaches its Fido2Exception path.
                permissionFailureFrames =
                    failure.stackTrace.take(12).joinToString(" <- ") { "${it.className}.${it.methodName}" }
                OUTCOME_ESCAPED_SECURITY_EXCEPTION
            }
        val appended = readAppended(logFile, initialLength)
        check(!appended.contains("password=")) { "Password text reached private output" }
        return Bundle().apply {
            putBoolean(EXTRA_TARGET_DEBUGGABLE, appContext.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
            putInt(EXTRA_TARGET_PID, Process.myPid())
            putLong(EXTRA_INITIAL_LOG_LENGTH, initialLength)
            putString(EXTRA_OUTCOME, outcome)
            putString(EXTRA_SECURITY_EXCEPTION_FRAMES, permissionFailureFrames)
            putBoolean(EXTRA_WRAPPER_MESSAGE_PRESENT, appended.contains(WRAPPER_PERMISSION_MESSAGE))
            putBoolean(EXTRA_TRANSPORT_MESSAGE_PRESENT, appended.contains(TRANSPORT_FAILURE_MESSAGE))
        }
    }

    private fun readAppended(file: java.io.File, initialLength: Long): String {
        if (!file.exists()) return ""
        return java.io.RandomAccessFile(file, "r").use { handle ->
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
        const val METHOD_CONNECT_PERMISSION_FAILURE = "connectPermissionFailure"
        const val EXTRA_TARGET_DEBUGGABLE = "targetDebuggable"
        const val EXTRA_TARGET_PID = "targetPid"
        const val EXTRA_INITIAL_LOG_LENGTH = "initialLogLength"
        const val EXTRA_OUTCOME = "outcome"
        const val EXTRA_SECURITY_EXCEPTION_FRAMES = "securityExceptionFrames"
        const val EXTRA_WRAPPER_MESSAGE_PRESENT = "wrapperMessagePresent"
        const val EXTRA_TRANSPORT_MESSAGE_PRESENT = "transportMessagePresent"
        const val OUTCOME_RETURNED_FAILURE = "returned_failure"
        const val OUTCOME_ESCAPED_SECURITY_EXCEPTION = "escaped_security_exception"
        const val WRAPPER_PERMISSION_MESSAGE = "SecurityException in getProfileProxy - missing BLUETOOTH_CONNECT permission?"
        const val TRANSPORT_FAILURE_MESSAGE = "Bluetooth HID transport connection failed"
    }
}
