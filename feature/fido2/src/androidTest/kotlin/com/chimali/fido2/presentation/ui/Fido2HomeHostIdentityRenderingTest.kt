package com.chimali.fido2.presentation.ui

import android.bluetooth.BluetoothDevice
import androidx.activity.ComponentActivity
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onNodeWithText
import com.chimali.fido2.data.transport.Fido2ConnectionState
import com.chimali.fido2.domain.model.PairedDevice
import com.chimali.fido2.presentation.viewmodel.connectedDeviceDisplayNameState
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.flow.MutableStateFlow
import org.junit.Rule
import org.junit.Test

/** Candidate-bound UI assertions for connected-host identity transitions. */
class Fido2HomeHostIdentityRenderingTest {
    @get:Rule
    val composeRule = createAndroidComposeRule<ComponentActivity>()

    @Test
    fun disconnectAndReplacementRemoveThePreviousHostIdentityFromStatusSemantics() {
        val firstDevice = mockk<BluetoothDevice>()
        every { firstDevice.address } returns "02:00:00:00:00:11"
        every { firstDevice.name } returns "Synthetic Bluetooth name one"
        val secondDevice = mockk<BluetoothDevice>()
        every { secondDevice.address } returns "02:00:00:00:00:22"
        every { secondDevice.name } returns "Synthetic Bluetooth name two"

        val connectionState = MutableStateFlow<Fido2ConnectionState>(Fido2ConnectionState.Connected(firstDevice))
        val pairedDevices =
            MutableStateFlow(
                listOf(
                    PairedDevice(
                        macAddress = "02:00:00:00:00:11",
                        name = "Synthetic paired name one",
                        deviceClass = null,
                        alias = "Synthetic host alias one",
                        lastUsedAt = 1L,
                        createdAt = 1L,
                    ),
                ),
            )

        composeRule.setContent {
            val scope = rememberCoroutineScope()
            val displayNameState =
                remember {
                    connectedDeviceDisplayNameState(scope, connectionState, pairedDevices)
                }
            val displayName by displayNameState.collectAsState()
            val state by connectionState.collectAsState()
            StatusIndicator(state = state, displayName = displayName, hasPairedDevices = true)
        }

        composeRule.onNodeWithText("Synthetic host alias one").assertIsDisplayed()

        composeRule.runOnIdle { connectionState.value = Fido2ConnectionState.Idle }
        composeRule.waitUntil(timeoutMillis = 5_000) {
            composeRule.onAllNodesWithText("Synthetic host alias one").fetchSemanticsNodes().isEmpty()
        }
        composeRule.onNodeWithText("Synthetic host alias one").assertDoesNotExist()
        composeRule.onNodeWithText("Ready to Start").assertIsDisplayed()

        composeRule.runOnIdle {
            pairedDevices.value =
                listOf(
                    PairedDevice(
                        macAddress = "02:00:00:00:00:22",
                        name = "Synthetic paired name two",
                        deviceClass = null,
                        alias = "Synthetic host alias two",
                        lastUsedAt = 2L,
                        createdAt = 2L,
                    ),
                )
            connectionState.value = Fido2ConnectionState.Connected(secondDevice)
        }

        composeRule.onNodeWithText("Synthetic host alias two").assertIsDisplayed()
        composeRule.onNodeWithText("Synthetic host alias one").assertDoesNotExist()
        composeRule.onNodeWithText("Synthetic Bluetooth name one").assertDoesNotExist()
    }
}
