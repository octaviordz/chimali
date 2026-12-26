package com.chimali.fido2.presentation.management

import android.view.Choreographer
import androidx.activity.ComponentActivity
import androidx.compose.ui.test.hasScrollAction
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.test.swipeDown
import androidx.compose.ui.test.swipeUp
import androidx.lifecycle.ViewModelStore
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.time.TimeProvider
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.domain.valueobject.UserId
import com.chimali.fido2.domain.model.PasskeyCredential
import com.chimali.fido2.domain.usecase.DeleteCredentialUseCase
import com.chimali.fido2.domain.usecase.GetAllCredentialsUseCase
import com.chimali.fido2.domain.usecase.SearchCredentialsUseCase
import io.mockk.clearMocks
import io.mockk.coEvery
import io.mockk.mockk
import java.io.File
import java.security.PublicKey
import java.util.concurrent.atomic.AtomicInteger
import org.junit.After
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test

/**
 * Row-specific render-boundary measurement for the named FIDO credential list:
 * mounts [CredentialListScreen] with a large synthetic dataset on-device and records
 * Choreographer frame production across scripted scrolls.
 */
class CredentialListRenderBoundaryDeviceTest {
    @get:Rule
    val composeTestRule = createAndroidComposeRule<ComponentActivity>()

    private val getAllCredentialsUseCase: GetAllCredentialsUseCase = mockk()
    private val searchCredentialsUseCase: SearchCredentialsUseCase = mockk()
    private val deleteCredentialUseCase: DeleteCredentialUseCase = mockk()
    private val credentialFixtures = mutableListOf<PasskeyCredential>()
    private val publicKeyFixtures = mutableListOf<PublicKey>()
    private val viewModels = mutableListOf<CredentialManagementViewModel>()
    private val viewModelStore = ViewModelStore()

    @After
    fun clearCredentialFixtures() {
        viewModels.forEach {
            it.onIntent(CredentialManagementIntent.ScreenStopped)
        }
        viewModelStore.clear()
        credentialFixtures.forEach { credential ->
            credential.eraseSensitiveText()
            credential.aaguid.fill(0)
        }
        viewModels.clear()
        credentialFixtures.clear()
        publicKeyFixtures.forEach { clearMocks(it) }
        publicKeyFixtures.clear()
        clearMocks(getAllCredentialsUseCase, searchCredentialsUseCase, deleteCredentialUseCase)
    }

    @Test
    fun credentialListRendersAndScrollsLargeDatasetOnDevice() {
        val credentials = (0 until DATASET_SIZE).map { index -> createCredential(index) }
        coEvery { getAllCredentialsUseCase(any(), any()) } coAnswers {
            val limit = firstArg<Long>()
            val offset = secondArg<Long>()
            Outcome.Success(credentials.drop(offset.toInt()).take(limit.toInt()))
        }

        val viewModel =
            CredentialManagementViewModel(
                getAllCredentialsUseCase,
                searchCredentialsUseCase,
                deleteCredentialUseCase,
                null,
            ).also {
                viewModels += it
                viewModelStore.put("credential-render-${viewModels.size}", it)
            }

        composeTestRule.setContent {
            CredentialListScreen(viewModel = viewModel, onNavigateUp = {})
        }

        composeTestRule.waitUntil(timeoutMillis = 20_000) {
            composeTestRule
                .onAllNodes(hasText("credential-user-", substring = true))
                .fetchSemanticsNodes()
                .isNotEmpty()
        }

        val frameCounter = AtomicInteger()
        val collecting = java.util.concurrent.atomic.AtomicBoolean(true)
        composeTestRule.activity.runOnUiThread {
            val choreographer = Choreographer.getInstance()
            val frameCallback =
                object : Choreographer.FrameCallback {
                    override fun doFrame(frameTimeNanos: Long) {
                        frameCounter.incrementAndGet()
                        if (collecting.get()) choreographer.postFrameCallback(this)
                    }
                }
            choreographer.postFrameCallback(frameCallback)
        }

        try {
            repeat(SCROLL_GESTURES) {
                composeTestRule
                    .onNode(hasScrollAction())
                    .performTouchInput { swipeUp() }
                composeTestRule.waitForIdle()
            }
            // Scroll back to prove bidirectional traversal of the dataset.
            repeat(SCROLL_GESTURES) {
                composeTestRule
                    .onNode(hasScrollAction())
                    .performTouchInput { swipeDown() }
                composeTestRule.waitForIdle()
            }
        } finally {
            collecting.set(false)
        }

        val frames = frameCounter.get()
        assertTrue("Credential list produced no frames during scroll", frames > 0)

        val artifact =
            File(
                composeTestRule.activity.getExternalFilesDir(null),
                "credential-list-render-boundary.txt",
            )
        artifact.writeText(
            buildString {
                appendLine("dataset_size=$DATASET_SIZE")
                appendLine("scroll_gestures=$SCROLL_GESTURES")
                appendLine("frames_during_scroll=$frames")
                appendLine("device=${android.os.Build.MODEL} sdk=${android.os.Build.VERSION.SDK_INT}")
            },
        )
        assertTrue(artifact.length() > 0)
    }

    private fun createCredential(index: Int): PasskeyCredential {
        val credentialIdBytes = ByteArray(CredentialId.MIN_CREDENTIAL_ID_BYTES) { (index + 1).toByte() }
        val idBytes = ByteArray(CredentialId.MIN_CREDENTIAL_ID_BYTES) { (index * 7 + 3).toByte() }
        val aaguid = ByteArray(16)
        val id =
            try {
                CredentialId.fromByteArray(idBytes)
            } finally {
                idBytes.fill(0)
            }
        val publicKey = mockk<PublicKey>(relaxed = true)
        publicKeyFixtures += publicKey
        return PasskeyCredential(
            id = id,
            rpId = RpId("render-boundary.example"),
            userId = UserId("credential-user-%02d".format(index)),
            userName = "credential-user-%02d".format(index),
            userDisplayName = "Credential User %02d".format(index),
            publicKey = publicKey,
            signCount = index.toLong(),
            createdAt = TimeProvider().now(),
            lastUsedAt = TimeProvider().now(),
            aaguid = aaguid,
            credentialId = credentialIdBytes,
            derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
        ).also(credentialFixtures::add)
    }

    private companion object {
        const val DATASET_SIZE = 120
        const val SCROLL_GESTURES = 6
    }
}
