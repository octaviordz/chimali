package com.chimali.security

import java.nio.file.Files
import java.nio.file.Path
import javax.xml.XMLConstants
import javax.xml.parsers.DocumentBuilderFactory
import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Assertions.assertNotNull
import org.junit.jupiter.api.Assertions.assertTrue
import org.junit.jupiter.api.Test

class AndroidManifestPermissionPolicyTest {
    @Test
    fun `app and fido manifests request only the approved permission set`() {
        val expectedPermissions =
            setOf(
                "android.permission.BLUETOOTH",
                "android.permission.BLUETOOTH_ADMIN",
                "android.permission.BLUETOOTH_ADVERTISE",
                "android.permission.BLUETOOTH_CONNECT",
                "android.permission.BLUETOOTH_SCAN",
                "android.permission.FOREGROUND_SERVICE",
                "android.permission.FOREGROUND_SERVICE_CONNECTED_DEVICE",
                "android.permission.ACCESS_FINE_LOCATION",
                "android.permission.INTERNET",
                "android.permission.POST_NOTIFICATIONS",
                "android.permission.USE_BIOMETRIC",
                "android.permission.USE_FINGERPRINT",
            )
        val manifests =
            listOf(
                repositoryRoot().resolve("app/src/main/AndroidManifest.xml"),
                repositoryRoot().resolve("feature/fido2/src/androidMain/AndroidManifest.xml"),
            )

        val declaredPermissions = manifests.map(::readDeclaredPermissions)

        assertEquals(2, declaredPermissions.size)
        declaredPermissions.forEach { assertEquals(expectedPermissions, it.keys) }
    }

    @Test
    fun `legacy bluetooth and location permissions expire after api 30`() {
        val permissions = readDeclaredPermissions(repositoryRoot().resolve("app/src/main/AndroidManifest.xml"))
        val legacyPermissions =
            setOf(
                "android.permission.BLUETOOTH",
                "android.permission.BLUETOOTH_ADMIN",
                "android.permission.ACCESS_FINE_LOCATION",
            )

        legacyPermissions.forEach { permission ->
            assertEquals("30", permissions[permission]?.getAttributeNS(ANDROID_NAMESPACE, "maxSdkVersion"))
        }
    }

    @Test
    fun `bluetooth scan declares no physical location derivation`() {
        val permissions = readDeclaredPermissions(repositoryRoot().resolve("app/src/main/AndroidManifest.xml"))
        val scanPermission = permissions["android.permission.BLUETOOTH_SCAN"]

        assertNotNull(scanPermission)
        assertEquals(
            "neverForLocation",
            requireNotNull(scanPermission).getAttributeNS(ANDROID_NAMESPACE, "usesPermissionFlags"),
        )
    }

    private fun readDeclaredPermissions(manifest: Path): Map<String, org.w3c.dom.Element> {
        assertTrue(Files.isRegularFile(manifest), "Manifest not found: $manifest")
        val factory =
            DocumentBuilderFactory.newInstance().apply {
                isNamespaceAware = true
                setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true)
                setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)
                setFeature("http://xml.org/sax/features/external-general-entities", false)
                setFeature("http://xml.org/sax/features/external-parameter-entities", false)
                setAttribute("http://javax.xml.XMLConstants/property/accessExternalDTD", "")
                setAttribute("http://javax.xml.XMLConstants/property/accessExternalSchema", "")
            }
        val nodes = factory.newDocumentBuilder().parse(manifest.toFile()).getElementsByTagName("uses-permission")
        val declarations =
            (0 until nodes.length).map { index ->
                val element = nodes.item(index) as org.w3c.dom.Element
                element
            }
        val names = declarations.map { it.getAttributeNS(ANDROID_NAMESPACE, "name") }
        assertEquals(names.size, names.toSet().size, "Duplicate permission declaration in $manifest")
        return declarations.associateBy { it.getAttributeNS(ANDROID_NAMESPACE, "name") }
    }

    private fun repositoryRoot(): Path =
        generateSequence(Path.of("").toAbsolutePath()) { it.parent }
            .first {
                Files.isRegularFile(it.resolve("settings.gradle.kts")) ||
                    Files.isRegularFile(it.resolve("settings.gradle"))
            }

    private companion object {
        const val ANDROID_NAMESPACE = "http://schemas.android.com/apk/res/android"
    }
}
