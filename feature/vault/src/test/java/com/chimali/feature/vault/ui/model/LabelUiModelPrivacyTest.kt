package com.chimali.feature.vault.ui.model

import java.util.UUID
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class LabelUiModelPrivacyTest {
    @Test
    fun `diagnostic representation redacts label identity and metadata`() {
        val labelName = "synthetic-private-label-${UUID.randomUUID()}"
        val color = "#ABCDEF"
        val id = UUID.randomUUID()

        val diagnostic = LabelUiModel(id = id, name = labelName, colorHex = color).toString()

        assertTrue(diagnostic.contains("redacted"))
        assertFalse(diagnostic.contains(labelName))
        assertFalse(diagnostic.contains(color))
        assertFalse(diagnostic.contains(id.toString()))
    }
}
