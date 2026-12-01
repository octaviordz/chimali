package com.chimali.macrobenchmark

import android.os.Build
import androidx.benchmark.macro.CompilationMode
import androidx.benchmark.macro.ExperimentalMacrobenchmarkApi
import androidx.benchmark.macro.FrameTimingMetric
import androidx.benchmark.macro.StartupMode
import androidx.benchmark.macro.junit4.MacrobenchmarkRule
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.uiautomator.By
import androidx.test.uiautomator.BySelector
import androidx.test.uiautomator.StaleObjectException
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.Until
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
@OptIn(ExperimentalMacrobenchmarkApi::class)
class CredentialListScrollBenchmark {
    private val targetPackage: String
        get() =
            InstrumentationRegistry.getArguments().getString("targetPackage")
                ?: error("Macrobenchmark targetPackage must be supplied by the benchmark variant")

    @get:Rule
    val benchmarkRule = MacrobenchmarkRule()

    @Test
    fun scrollCredentialList() {
        benchmarkRule.measureRepeated(
            packageName = targetPackage,
            metrics = listOf(FrameTimingMetric()),
            compilationMode =
                if (Build.VERSION.SDK_INT >= API_34) {
                    CompilationMode.DEFAULT
                } else {
                    CompilationMode.Ignore()
                },
            startupMode = StartupMode.COLD,
            iterations = ITERATIONS,
            setupBlock = {
                pressHome()
                startActivityAndWait()
                dismissNonessentialPermissionPrompts(device)
                completeVaultOnboardingIfNeeded(device)
                ensureSyntheticVaultDataset(device)

                assertNotNull(
                    "Synthetic benchmark credentials were not visible",
                    device.wait(Until.findObject(By.textContains(DATASET_PREFIX)), WAIT_TIMEOUT_MS),
                )
                pressHome()
            },
        ) {
            pressHome()
            startActivityAndWait()
            dismissNonessentialPermissionPrompts(device)
            assertNotNull(
                "Cold launch did not open the Credentials Vault; visible text: ${visibleText(device)}",
                device.wait(Until.findObject(By.text("Credentials Vault")), WAIT_TIMEOUT_MS),
            )
            val initiallyVisible = visibleDatasetTitles(device)
            assertTrue(
                "Vault did not display synthetic benchmark rows; visible text: ${visibleText(device)}",
                initiallyVisible.isNotEmpty(),
            )
            repeat(SCROLL_SWIPES) { swipeVaultList(device, down = true) }
            val afterDownwardScroll = visibleDatasetTitles(device)
            assertTrue("Vault list did not move when swiped", initiallyVisible != afterDownwardScroll)
            repeat(SCROLL_SWIPES) { swipeVaultList(device, down = false) }
            assertTrue("Vault list did not return when swiped upward", visibleDatasetTitles(device).isNotEmpty())
        }
    }

    private fun dismissNonessentialPermissionPrompts(device: UiDevice) {
        repeat(MAX_PERMISSION_PROMPTS) {
            val denyButton = device.wait(Until.findObject(By.text("DENY")), SHORT_TIMEOUT_MS)
            val playProtectDecline =
                if (denyButton == null) device.wait(Until.findObject(By.text("Don't send")), SHORT_TIMEOUT_MS) else null
            val dismissal = denyButton ?: playProtectDecline ?: return
            try {
                dismissal.click()
            } catch (_: StaleObjectException) {
                return
            }
            device.waitForIdle()
        }
    }

    private fun completeVaultOnboardingIfNeeded(device: UiDevice) {
        val continueButton = device.wait(Until.findObject(By.text("Continue")), SHORT_TIMEOUT_MS)
        if (continueButton != null) {
            continueButton.click()
            val vaultCheckbox = device.wait(Until.findObject(By.clazz("android.widget.CheckBox")), WAIT_TIMEOUT_MS)
            assertNotNull("Feature selection did not expose the Vault option", vaultCheckbox)
            requireNotNull(vaultCheckbox).click()
            val finishButton = device.wait(Until.findObject(By.text("Finish")), WAIT_TIMEOUT_MS)
            assertNotNull("Feature selection did not allow finishing setup", finishButton)
            requireNotNull(finishButton).click()
        }

        assertNotNull(
            "App did not open the Credentials Vault",
            device.wait(Until.findObject(By.text("Credentials Vault")), WAIT_TIMEOUT_MS),
        )
    }

    private fun ensureSyntheticVaultDataset(device: UiDevice) {
        repeat(DATASET_SIZE) { index ->
            if (device.hasObject(By.text(datasetTitle(index)))) return@repeat
            val addItem = device.wait(Until.findObject(By.desc("Add Item")), WAIT_TIMEOUT_MS)
            assertNotNull("Vault did not expose its accessible add-item action", addItem)
            requireNotNull(addItem).click()
            val passwordType = device.wait(Until.findObject(By.text("Password")), WAIT_TIMEOUT_MS)
            assertNotNull(
                "Vault add menu did not expose password entries at ${device.displayWidth}x${device.displayHeight}; " +
                    "visible labels: ${visibleText(device)}",
                passwordType,
            )
            requireNotNull(passwordType).click()

            val fields = device.wait(Until.findObject(By.clazz("android.widget.EditText")), WAIT_TIMEOUT_MS)
            assertNotNull("Password form did not expose its title field", fields)
            val editFields = device.findObjects(By.clazz("android.widget.EditText"))
            assertTrue("Password form expected title and password fields", editFields.size >= PASSWORD_FIELD_INDEX + 1)
            editFields[TITLE_FIELD_INDEX].text = datasetTitle(index)
            editFields[PASSWORD_FIELD_INDEX].text = "SyntheticOnly-${index.toString().padStart(2, '0')}"

            val saveButton = device.wait(Until.findObject(By.text("Save")), WAIT_TIMEOUT_MS)
            assertNotNull(
                "Password form did not expose Save; visible labels: ${visibleText(device)}",
                saveButton,
            )
            requireNotNull(saveButton).click()
            device.waitForIdle()
        }
    }

    private fun visibleText(device: UiDevice): String =
        device
            .findObjects(By.clazz("android.widget.TextView"))
            .joinToString(separator = " | ") { it.text }

    private fun visibleDatasetTitles(device: UiDevice): Set<String> {
        repeat(ACCESSIBILITY_READ_ATTEMPTS) {
            device.waitForIdle()
            try {
                return device
                    .findObjects(By.clazz("android.widget.TextView"))
                    .map { it.text }
                    .filter { it.contains(DATASET_PREFIX) }
                    .toSet()
            } catch (_: StaleObjectException) {
                // Compose can replace a visible row node while a list fling is settling.
            }
        }
        return emptySet()
    }

    private fun swipeVaultList(
        device: UiDevice,
        down: Boolean,
    ) {
        val startY = (device.displayHeight * LIST_GESTURE_START_Y_FRACTION).toInt()
        val endY = (device.displayHeight * LIST_GESTURE_END_Y_FRACTION).toInt()
        val didSwipe =
            if (down) {
                device.swipe(device.displayWidth / 2, startY, device.displayWidth / 2, endY, SWIPE_STEPS)
            } else {
                device.swipe(device.displayWidth / 2, endY, device.displayWidth / 2, startY, SWIPE_STEPS)
            }
        assertTrue("Could not perform a Vault list swipe", didSwipe)
    }

    private fun UiDevice.hasObject(selector: BySelector): Boolean = findObject(selector) != null

    private companion object {
        const val ITERATIONS = 5
        const val API_34 = 34
        const val WAIT_TIMEOUT_MS = 5_000L
        const val SHORT_TIMEOUT_MS = 500L
        const val MAX_PERMISSION_PROMPTS = 3
        const val LIST_GESTURE_START_Y_FRACTION = 0.78f
        const val LIST_GESTURE_END_Y_FRACTION = 0.30f
        const val SWIPE_STEPS = 20
        const val SCROLL_SWIPES = 2
        const val ACCESSIBILITY_READ_ATTEMPTS = 3
        const val DATASET_SIZE = 12
        const val TITLE_FIELD_INDEX = 0
        const val PASSWORD_FIELD_INDEX = 2
        const val DATASET_PREFIX = "Benchmark Credential"
        const val DATASET_TITLE = "Benchmark Credential 00"

        fun datasetTitle(index: Int) = "Benchmark Credential ${index.toString().padStart(2, '0')}"
    }
}
