@Test
fun `wallet initialization diagnostic omits mnemonic and seed material`() = runTest {
    CapturedDiagnostics().use { diagnostics ->
        provider.withSessionOwner { provider.getMasterSeed()?.fill(0) }
        assertTrue(diagnostics.size > 0)
        assertTrue(diagnostics.containsMessage("Wallet root initialized"))
        diagnostics.assertNoSensitiveValues(phrase, Base64.getEncoder().encodeToString(seed), seed.joinToString("") { "%02x".format(it) })
    }
}
