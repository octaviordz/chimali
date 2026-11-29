@Test
fun `authentication auto-confirm diagnostic excludes synthetic rp and failure values`() = runTest {
    val rpMarker = "synthetic-auth-rp-marker.example"
    val failureMarker = "synthetic-auth-failure-marker"
    coEvery { userVerificationService.getUserVerificationAvailability() } returns
        UserVerificationAvailability(
            isBiometricAvailable = false,
            isPinAvailable = false,
            isDeviceLockAvailable = false,
            supportedBiometricTypes = emptyList(),
            maxPinLength = 8,
            minPinLength = 4,
            biometricStrength = BiometricStrength.STRONG,
        )
    val assertionUseCase = mockk<GetAssertionUseCase>(relaxed = true)
    coEvery { assertionUseCase(any(), any()) } returns Outcome.Error(DomainError.OperationDenied(failureMarker))
    val prompt = AuthenticationPromptViewModel(assertionUseCase, userVerificationService, Fido2UiEventBus(), masterSeedProvider)
    val options = GetAssertionOptions(RpId(rpMarker), ByteArray(32), allowCredentials = null, userVerification = UserVerificationRequirement.PREFERRED)
    try {
        CapturedDiagnostics().use { diagnostics ->
            prompt.handleIntent(AuthenticationIntent.InitAuthentication(options))
            advanceUntilIdle()
            assertTrue(diagnostics.size > 0)
            assertTrue(diagnostics.containsMessage("Auto-confirming authentication (UV capability: NONE)"))
            diagnostics.assertNoSensitiveValues(rpMarker, failureMarker)
        }
        prompt.handleIntent(AuthenticationIntent.CancelAuthentication)
        advanceUntilIdle()
    } finally { options.eraseSensitiveText() }
}
