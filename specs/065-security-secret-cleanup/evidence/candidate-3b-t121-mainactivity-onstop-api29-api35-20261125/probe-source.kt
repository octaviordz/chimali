package com.chimali

import androidx.lifecycle.Lifecycle
import androidx.test.core.app.ActivityScenario
import androidx.test.ext.junit.runners.AndroidJUnit4
import com.chimali.core.security.api.MasterSeedOwnerKind
import com.chimali.core.security.api.MasterSeedProvider
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.cancelAndJoin
import kotlinx.coroutines.launch
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.koin.core.context.GlobalContext

@RunWith(AndroidJUnit4::class)
class T121MainActivityForegroundOwnerProbeTest {
    @Test
    fun stoppingActivityCancelsForegroundOwnerAndPreservesAuthenticatorOwner() = runBlocking {
        var scenario: ActivityScenario<MainActivity>? = null
        var foregroundJob: Job? = null
        var authenticatorJob: Job? = null
        var provider: MasterSeedProvider? = null
        val scope = CoroutineScope(Job() + Dispatchers.IO)
        try {
            scenario = ActivityScenario.launch(MainActivity::class.java)
            provider = GlobalContext.get().get<MasterSeedProvider>()
            val foregroundStarted = CompletableDeferred<Unit>()
            val authenticatorStarted = CompletableDeferred<Unit>()
            foregroundJob = scope.launch {
                provider.withSessionOwner(initialize = false, ownerKind = MasterSeedOwnerKind.FOREGROUND) {
                    foregroundStarted.complete(Unit)
                    awaitCancellation()
                }
            }
            authenticatorJob = scope.launch {
                provider.withSessionOwner(initialize = false, ownerKind = MasterSeedOwnerKind.AUTHENTICATOR) {
                    authenticatorStarted.complete(Unit)
                    awaitCancellation()
                }
            }
            withTimeout(15000) { foregroundStarted.await(); authenticatorStarted.await() }
            scenario.moveToState(Lifecycle.State.CREATED)
            withTimeout(15000) { foregroundJob.join() }
            assertTrue("Activity onStop must cancel its foreground seed owner", foregroundJob.isCancelled)
            assertTrue("Activity onStop must preserve unrelated authenticator owners", authenticatorJob.isActive)
        } finally {
            scenario?.close()
            provider?.clearSession()
            foregroundJob?.cancelAndJoin()
            authenticatorJob?.cancelAndJoin()
            scope.coroutineContext[Job]?.cancelAndJoin()
        }
    }
}