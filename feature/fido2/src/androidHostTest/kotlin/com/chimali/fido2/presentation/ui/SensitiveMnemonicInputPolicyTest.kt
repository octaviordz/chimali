package com.chimali.fido2.presentation.ui

import android.text.InputType
import android.view.inputmethod.EditorInfo
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

/** Verifies the retention and suggestion flags requested for manually entered recovery words. */
class SensitiveMnemonicInputPolicyTest {
    @Test
    fun imePolicyPreservesActionAndAddsRetentionRestrictions() {
        val options = protectedMnemonicImeOptions(EditorInfo.IME_ACTION_DONE)

        assertEquals(EditorInfo.IME_ACTION_DONE, options and EditorInfo.IME_MASK_ACTION)
        assertTrue(options and EditorInfo.IME_FLAG_NO_PERSONALIZED_LEARNING != 0)
        assertTrue(options and EditorInfo.IME_FLAG_NO_EXTRACT_UI != 0)
        assertTrue(options and EditorInfo.IME_FLAG_NO_FULLSCREEN != 0)
    }

    @Test
    fun textPolicyDisablesSuggestionsWithoutChangingOtherInputClasses() {
        val textType =
            InputType.TYPE_CLASS_TEXT or InputType.TYPE_TEXT_FLAG_AUTO_CORRECT or
                InputType.TYPE_TEXT_FLAG_AUTO_COMPLETE or InputType.TYPE_TEXT_FLAG_MULTI_LINE

        val protected = protectedMnemonicInputType(textType)

        assertEquals(0, protected and InputType.TYPE_TEXT_FLAG_AUTO_CORRECT)
        assertEquals(0, protected and InputType.TYPE_TEXT_FLAG_AUTO_COMPLETE)
        assertTrue(protected and InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS != 0)
        assertTrue(protected and InputType.TYPE_TEXT_FLAG_MULTI_LINE != 0)
        assertEquals(InputType.TYPE_CLASS_NUMBER, protectedMnemonicInputType(InputType.TYPE_CLASS_NUMBER))
    }
}
