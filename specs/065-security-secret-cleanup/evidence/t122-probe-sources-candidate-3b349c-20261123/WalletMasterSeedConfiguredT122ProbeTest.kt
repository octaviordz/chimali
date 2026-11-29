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
import java.util.Base64

class WalletMasterSeedConfiguredT122ProbeTest {
    @Test
    fun walletInitializationDiagnosticUsesConfiguredLogcatWithoutSeedValues() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        Fido2Initializer.init(instrumentation.targetContext)
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val phrase =
            "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon " +
                "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon art"
        val phraseMarker = phrase
        val seed = ByteArray(64) { it.toByte() }
        val seedHex = seed.joinToString("") { "%02x".format(it) }
        val seedBase64 = Base64.getEncoder().encodeToString(seed)
        val generator = mockk<MasterSeedGenerator>()
        val encryption = mockk<EncryptionWrapper>()
        every { generator.generateMnemonic(any()) } returns phrase.toCharArray()
        every { generator.deriveSeed(any()) } answers { seed.copyOf() }
        every { encryption.encrypt(any()) } answers {
            firstArg<ByteArray>().copyOf().also { firstArg<ByteArray>().fill(0) }
        }
        every { encryption.decrypt(any()) } answers { firstArg<ByteArray>().copyOf() }
        val provider =
            WalletMasterSeedProvider(
                generator,
                InMemoryDataStore(),
                encryption,
                mockk<MetadataLookupTokenService>(relaxed = true),
                mockk<EncryptedMetadataService>(relaxed = true),
            )
        try {
            val before = readLogcat(instrumentation)
            runBlocking {
                provider.withSessionOwner {
                    provider.getMasterSeed()?.fill(0)
                }
            }
            val expected = "Wallet root initialized"
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            assertTrue("Wallet initialization diagnostic must reach configured process Logcat", after.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
            assertFalse("Mnemonic and seed material must not appear in process Logcat", after.lineSequence().filter { it.contains(" $pid ") }.any { it.contains(phraseMarker) || it.contains(seedHex) || it.contains(seedBase64) })
            assertFalse("The initialization label must be new to this probe", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
        } finally {
            provider.clearSession()
            seed.fill(0)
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
        override suspend fun updateData(transform: suspend (UserPreferences) -> UserPreferences): UserPreferences =
            transform(state.value).also { state.value = it }
    }
}


