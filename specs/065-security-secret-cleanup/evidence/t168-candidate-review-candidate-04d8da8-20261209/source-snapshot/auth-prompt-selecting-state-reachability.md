# T168 focused source reachability: authentication chooser state

- Candidate commit: `04d8da83f8b0fe5854ea9eb9bf93cceea9ff84bf`.
- Candidate tree: `352ced6849e82b23fd249aeead9c57118f5032c5`.
- Review row: `U-FIDO-AUTH-PROMPT-STATE-OWNER-001` (`AuthenticationPromptViewModel` selecting-credential owner).
- Scope: source-level reachability only; this note does not change the reviewer disposition or claim runtime/heap evidence.

## Exact source bindings

- `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/AuthenticationPromptViewModel.kt`: Git blob `87763d071ac7366f6ef21008fa435f25c8a25d0b`; SHA-256 `caa3f88a80a5aa566470ecda157e4c5595536d581f39de32ab3e3906c174561a`.
- `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreen.kt`: Git blob `e21547cb4f025b01efc61d84832008f6dd7374cb`; SHA-256 `8c867dbd5414129aee6501748583f40c499604e01f72c4d10c6913f7d4b90db3`.

## Occurrence audit at the candidate commit

### production constructors (1 occurrence(s))

- `04d8da83f8b0fe5854ea9eb9bf93cceea9ff84bf:feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/AuthenticationPromptViewModel.kt:90:    data class SelectingCredential(`

### production qualified state references (4 occurrence(s))

- `04d8da83f8b0fe5854ea9eb9bf93cceea9ff84bf:feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreen.kt:298:                is AuthenticationState.SelectingCredential -> {`
- `04d8da83f8b0fe5854ea9eb9bf93cceea9ff84bf:feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/AuthenticationPromptViewModel.kt:298:            _state.value !is AuthenticationState.SelectingCredential`
- `04d8da83f8b0fe5854ea9eb9bf93cceea9ff84bf:feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/AuthenticationPromptViewModel.kt:325:            _state.value !is AuthenticationState.SelectingCredential`
- `04d8da83f8b0fe5854ea9eb9bf93cceea9ff84bf:feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/AuthenticationPromptViewModel.kt:638:            is AuthenticationState.SelectingCredential -> state.eraseSensitiveText()`

### production selection intents (2 occurrence(s))

- `04d8da83f8b0fe5854ea9eb9bf93cceea9ff84bf:feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreen.kt:190:        onSelectCredential = { viewModel.handleIntent(AuthenticationIntent.SelectCredential(it)) },`
- `04d8da83f8b0fe5854ea9eb9bf93cceea9ff84bf:feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/AuthenticationPromptViewModel.kt:225:            is AuthenticationIntent.SelectCredential -> onCredentialSelected(intent.credential)`

### test constructors (1 occurrence(s))

- `04d8da83f8b0fe5854ea9eb9bf93cceea9ff84bf:feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/integration/AuthenticationConsentStateOwnershipTest.kt:165:            val state = AuthenticationState.SelectingCredential(rpOwner, listOf(credential))`

## Bounded interpretation for independent review

The production source declares the `SelectingCredential` state, renders it, and erases its owners on state transition, but the exact candidate has no production constructor or transition that produces this state. Direct constructors occur only in test code. Therefore the chooser state is currently unreachable through the checked-in production source call sites; the current product flow does not establish a rendered credential chooser owner. The reviewer should decide whether this makes the mapped owner inapplicable for this candidate or whether the unused declaration should be removed in a later implementation change.

This source scan does not prove runtime absence under reflection or generated/external code, and it does not establish lifecycle cleanup for any future producer. The existing state cleanup unit test proves only that manually constructed state objects erase the supplied mutable owners when `eraseSensitiveText()` is called. Keep the row `Unresolved` unless the independent reviewer records a candidate-specific disposition.
