package com.chimali

import androidx.lifecycle.Lifecycle
import androidx.test.core.app.ActivityScenario
import androidx.test.core.app.ApplicationProvider
import androidx.test.ext.junit.runners.AndroidJUnit4
import com.chimali.core.security.api.MasterSeedOwnerKind
import com.chimali.core.security.api.MasterSeedProvider
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.cancel
import kotlinx.coroutines.cancelAndJoin
import kotlinx.coroutines.launch
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.koin.android.ext.android.getKoin

/** Verifies the production Activity lifecycle cancels only foreground wallet-session owners. */
@RunWith(AndroidJUnit4::class)
class MainActivityForegroundOwnerLifecycleTest {
    @Test
    fun stoppingMainActivityCancelsForegroundOwnerAndPreservesAuthenticatorOwner() =
        runBlocking {
            val application =
                ApplicationProvider.getApplicationContext<ChimaliApplication>()
            val provider = application.getKoin().get<MasterSeedProvider>()
            val ownerScope = CoroutineScope(SupervisorJob() + Dispatchers.Default)
            val foregroundStarted = CompletableDeferred<Unit>()
            val foregroundCancelled = CompletableDeferred<Unit>()
            val authenticatorStarted = CompletableDeferred<Unit>()
            val foregroundOwner =
                launchSuspendedOwner(
                    scope = ownerScope,
                    provider = provider,
                    ownerKind = MasterSeedOwnerKind.FOREGROUND,
                    started = foregroundStarted,
                    cancelled = foregroundCancelled,
                )
            val authenticatorOwner =
                launchSuspendedOwner(
                    scope = ownerScope,
                    provider = provider,
                    ownerKind = MasterSeedOwnerKind.AUTHENTICATOR,
                    started = authenticatorStarted,
                )
            var activityScenario: ActivityScenario<MainActivity>? = null

            try {
                withTimeout(5_000) {
                    foregroundStarted.await()
                    authenticatorStarted.await()
                }
                activityScenario = ActivityScenario.launch(MainActivity::class.java)
                activityScenario.moveToState(Lifecycle.State.CREATED)

                withTimeout(5_000) {
                    foregroundCancelled.await()
                    foregroundOwner.join()
                }

                assertFalse("onStop must cancel the foreground owner", foregroundOwner.isActive)
                assertTrue("onStop must preserve the admitted authenticator owner", authenticatorOwner.isActive)
            } finally {
                activityScenario?.close()
                foregroundOwner.cancelAndJoin()
                authenticatorOwner.cancelAndJoin()
                ownerScope.cancel()
            }
        }

    private fun launchSuspendedOwner(
        scope: CoroutineScope,
        provider: MasterSeedProvider,
        ownerKind: MasterSeedOwnerKind,
        started: CompletableDeferred<Unit>,
        cancelled: CompletableDeferred<Unit>? = null,
    ): Job =
        scope.launch {
            try {
                provider.withSessionOwner(initialize = false, ownerKind = ownerKind) {
                    started.complete(Unit)
                    awaitCancellation()
                }
            } catch (cancellation: CancellationException) {
                cancelled?.complete(Unit)
                throw cancellation
            }
        }
}
