package com.chimali.fido2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.datastore.core.DataStore
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.common.datastore.EncryptionWrapper
import com.chimali.core.common.datastore.UserPreferences
import com.chimali.core.database.EncryptedDriverFactory
import com.chimali.core.security.api.EncryptedMetadataService
import com.chimali.core.security.api.MasterSeedGenerator
import com.chimali.core.security.api.MetadataLookupTokenService
import com.chimali.fido2.data.crypto.WalletMasterSeedProvider
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File
import java.util.Base64
import java.util.UUID

class EncryptedDriverFactoryConfiguredT122ProbeTest {
    @Test
    fun integrityFailureUsesConfiguredLogcatWithoutSeedOrExceptionMarkers() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        Fido2Initializer.init(context)
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val phrase = "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon art"
        val seed = ByteArray(64) { it.toByte() }
        val seedHex = seed.joinToString("") { "%02x".format(it) }
        val seedBase64 = Base64.getEncoder().encodeToString(seed)
        val databaseMarker = "SEC065_DB_PATH_${UUID.randomUUID()}"
        val generator = mockk<MasterSeedGenerator>()
        val encryption = mockk<EncryptionWrapper>()
        every { generator.generateMnemonic(any()) } returns phrase.toCharArray()
        every { generator.deriveSeed(any()) } answers { seed.copyOf() }
        every { encryption.encrypt(any()) } answers { firstArg<ByteArray>().copyOf().also { firstArg<ByteArray>().fill(0) } }
        every { encryption.decrypt(any()) } answers { firstArg<ByteArray>().copyOf() }
        val provider = WalletMasterSeedProvider(generator, InMemoryDataStore(), encryption, mockk<MetadataLookupTokenService>(relaxed = true), mockk<EncryptedMetadataService>(relaxed = true))
        val databaseName = "$databaseMarker.db"
        val databaseFile = context.getDatabasePath(databaseName)
        databaseFile.parentFile?.mkdirs()
        databaseFile.writeBytes(byteArrayOf(0x53, 0x45, 0x43, 0x30, 0x36, 0x35))
        val before = readLogcat(instrumentation)
        try {
            runBlocking { provider.withSessionOwner { provider.getMasterSeed()?.fill(0) } }
            val result = EncryptedDriverFactory(context, provider).verifyIntegrity(databaseName)
            assertFalse("corrupt synthetic database must fail integrity", result)
            val expected = "Database integrity check failed"
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val processLines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed integrity diagnostic must reach configured Logcat", processLines.any { it.contains(expected) })
            assertFalse("seed, mnemonic, or exception markers must not reach Logcat", processLines.any { it.contains(phrase) || it.contains(seedHex) || it.contains(seedBase64) || it.contains(databaseMarker) })
            assertFalse("diagnostic must be newly emitted by this probe", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
        } finally {
            provider.clearSession()
            seed.fill(0)
            databaseFile.delete()
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private class InMemoryDataStore : DataStore<UserPreferences> {
        private val state = MutableStateFlow(UserPreferences())
        override val data: Flow<UserPreferences> get() = state
        override suspend fun updateData(transform: suspend (UserPreferences) -> UserPreferences): UserPreferences = transform(state.value).also { state.value = it }
    }
}

