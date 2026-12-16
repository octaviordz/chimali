package com.chimali.fido2.domain.model

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse

class PairedDeviceModelPrivacyTest {
    @Test
    fun `toString redacts paired host identity and user supplied labels`() {
        val address = "02:00:00:00:00:7A"
        val hostName = "synthetic-host-name-7A"
        val alias = "synthetic-user-alias-7A"
        val device =
            PairedDevice(
                macAddress = address,
                name = hostName,
                deviceClass = 0x0100,
                alias = alias,
                lastUsedAt = 1L,
                createdAt = 1L,
            )

        val rendered = device.toString()

        assertEquals("PairedDevice([sensitive host fields redacted])", rendered)
        assertFalse(rendered.contains(address))
        assertFalse(rendered.contains(hostName))
        assertFalse(rendered.contains(alias))
    }
}
