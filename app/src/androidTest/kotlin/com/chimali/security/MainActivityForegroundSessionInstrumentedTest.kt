package com.chimali.security

import androidx.lifecycle.Lifecycle
import androidx.test.core.app.ActivityScenario
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.ChimaliApplication
import com.chimali.MainActivity
import com.chimali.core.security.api.HdkKeyPair
import com.chimali.core.security.api.ImportMnemonicResult
import com.chimali.core.security.api.MasterSeedOwnerKind
import com.chimali.core.security.api.MasterSeedProvider
import java.util.concurrent.CopyOnWriteArrayList
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.koin.android.ext.android.getKoin
import org.koin.dsl.module

/** Exercises the real Activity stop callback with a synthetic provider injected into Koin. */
@RunWith(AndroidJUnit4::class)
class MainActivityForegroundSessionInstrumentedTest {
    @Test
    fun stoppingActivityCancelsForegroundOwnersWithoutFencingSession() {
        val application =
            InstrumentationRegistry.getInstrumentation().targetContext.applicationContext as ChimaliApplication
        val koin = application.getKoin()
        val provider = RecordingMasterSeedProvider()
        val testModule =
            module {
                single<MasterSeedProvider> { provider }
            }

        koin.loadModules(listOf(testModule), allowOverride = true)
        try {
            ActivityScenario.launch(MainActivity::class.java).use { scenario ->
                scenario.moveToState(Lifecycle.State.CREATED)
                assertEquals(listOf(MasterSeedOwnerKind.FOREGROUND), provider.cancelledKinds.toList())
                assertEquals(0, provider.clearSessionCalls)
            }
        } finally {
            koin.unloadModules(listOf(testModule))
        }
        assertTrue(
            "The isolated test provider should receive exactly one stop cancellation",
            provider.cancelledKinds.size == 1,
        )
    }

    private class RecordingMasterSeedProvider : MasterSeedProvider {
        val cancelledKinds = CopyOnWriteArrayList<MasterSeedOwnerKind>()
        var clearSessionCalls: Int = 0
            private set

        override suspend fun <T> withSessionOwner(
            initialize: Boolean,
            ownerKind: MasterSeedOwnerKind,
            operation: suspend (generation: Long) -> T,
        ): T = operation(0)

        override fun cancelSessionOwners(ownerKind: MasterSeedOwnerKind) {
            cancelledKinds += ownerKind
        }

        override fun sessionGeneration(): Long = 0

        override fun isSessionGenerationCurrent(generation: Long): Boolean = generation == 0L

        override fun clearSession() {
            clearSessionCalls += 1
        }

        override suspend fun getMasterSeed(): ByteArray? = null

        override suspend fun getDeviceKeyPair(): HdkKeyPair? = null

        override suspend fun getMnemonic(): CharArray? = null

        override suspend fun importMnemonic(mnemonic: CharArray): ImportMnemonicResult = ImportMnemonicResult.Created
    }
}
