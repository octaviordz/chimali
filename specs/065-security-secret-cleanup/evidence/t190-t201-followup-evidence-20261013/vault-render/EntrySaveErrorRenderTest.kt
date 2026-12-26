package com.chimali.feature.vault.ui

import android.graphics.Bitmap
import androidx.activity.ComponentActivity
import androidx.compose.material3.MaterialTheme
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.onRoot
import java.io.File
import java.io.FileOutputStream
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test

/** Renders the save-error surface on-device and captures a screenshot artifact. */
class EntrySaveErrorRenderTest {
    @get:Rule
    val compose = createAndroidComposeRule<ComponentActivity>()

    @Test
    fun saveErrorRendersMarkerTextLiterallyAndCapturesScreenshot() {
        val marker = "SAVE-ERROR-MARKER-7f3a <b>not-html</b> & 'quotes'"
        compose.setContent {
            MaterialTheme {
                EntrySaveError(message = marker)
            }
        }

        // The renderer must display the message literally: no HTML interpretation,
        // no markup stripping, no truncation of the marker.
        compose.onNodeWithText(marker).assertExists()

        val image = compose.onRoot().captureToImage().asAndroidBitmap()
        assertTrue(image.width > 0 && image.height > 0)

        val out =
            File(
                compose.activity.getExternalFilesDir(null),
                "entry-save-error-render.png",
            )
        FileOutputStream(out).use { stream ->
            image.compress(Bitmap.CompressFormat.PNG, 100, stream)
        }
        assertTrue("screenshot artifact must be non-empty", out.length() > 0)
    }
}
