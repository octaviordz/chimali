package com.chimali.core.common

import android.app.Application
import android.content.pm.ApplicationInfo
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.lang.reflect.Modifier
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BuildVariantT122RealPathDeviceTest {
    @Test
    fun platformActivityThreadReflectionIsPublicAndMatchesApplicationFlag() {
        val activityThread = Class.forName("android.app.ActivityThread")
        assertTrue("ActivityThread class should be public", Modifier.isPublic(activityThread.modifiers))
        val currentApplication = activityThread.getMethod("currentApplication")
        assertTrue("currentApplication method should be public", Modifier.isPublic(currentApplication.modifiers))
        assertTrue("currentApplication should be static", Modifier.isStatic(currentApplication.modifiers))
        val application = currentApplication.invoke(null) as? Application
        assertNotNull("Android should expose the current application to the test process", application)
        val expected = (application!!.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE) != 0
        assertEquals(expected, determineAndroidDebugFlag())
    }
}
