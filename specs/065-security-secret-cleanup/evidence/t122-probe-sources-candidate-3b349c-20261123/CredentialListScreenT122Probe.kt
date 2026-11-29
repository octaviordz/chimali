@Test
fun biometricFallbackDiagnosticIsFixedAndOmitsCredentialMarkers() {
    val originalWriters = Logger.config.logWriterList
    val originalSeverity = Logger.config.minSeverity
    val records = mutableListOf<String>()
    Logger.setMinSeverity(Severity.Verbose)
    Logger.setLogWriters(
        object : LogWriter() {
            override fun log(severity: Severity, message: String, tag: String, throwable: Throwable?) {
                records += message
                throwable?.let { records += it.stackTraceToString() }
            }
        },
    )
    try {
        val credential = createCredential()
        coEvery { getAllCredentialsUseCase(any(), any()) } returns Outcome.Success(listOf(credential))
        val viewModel = setupViewModel()
        composeTestRule.setContent { CredentialListScreen(viewModel = viewModel, onNavigateUp = {}) }
        viewModel.onIntent(CredentialManagementIntent.ShowDeleteDialog(credential))
        composeTestRule.waitForIdle()
        composeTestRule.onNodeWithText("Delete").performClick()
        composeTestRule.onNodeWithText("Use PIN instead").performClick()
        composeTestRule.waitForIdle()
        assertTrue(records.any { "CredentialList: Biometric prompt fallback/dismissed" in it })
        assertFalse(records.any { "testuser" in it || "example.com" in it })
    } finally {
        Logger.setLogWriters(originalWriters)
        Logger.setMinSeverity(originalSeverity)
    }
}
