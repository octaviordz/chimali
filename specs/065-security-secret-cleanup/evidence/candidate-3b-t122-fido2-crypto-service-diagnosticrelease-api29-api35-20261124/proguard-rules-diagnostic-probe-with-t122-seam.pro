# Keep the direct performance-log sink callable by the release-derived instrumentation probe.
# The rest of the target remains minified/optimized; this target is test-only and not shippable.
-keep class com.chimali.fido2.util.performance.BaselineMeasurements { *; }

# Temporary T122 diagnosticRelease seam; remove after this isolated probe.
-keep class com.chimali.fido2.data.crypto.Fido2CryptoService { *; }
-keep class com.chimali.fido2.data.crypto.PostQuantumCrypto { *; }
-keep interface com.chimali.core.security.api.HdkManager { *; }
-keep class com.chimali.core.security.api.HdkChild { *; }
-keep class com.chimali.core.security.api.HdkKeyPair { *; }
-keep interface com.chimali.core.security.api.MasterSeedProvider { *; }
-keep interface com.chimali.core.security.api.ImportMnemonicResult { *; }
-keep class com.chimali.core.security.api.MasterSeedOwnerKind { *; }
-keep class com.chimali.core.domain.model.CredentialKeyDescriptor { *; }
-keep class com.chimali.core.domain.valueobject.CredentialId { *; }
-keep interface com.chimali.core.common.result.Outcome { *; }
-keep class com.chimali.core.common.result.Outcome$* { *; }
-keep interface com.chimali.core.common.result.DomainError { *; }
-keep class com.chimali.core.common.result.DomainError$* { *; }
-keep class com.chimali.core.domain.valueobject.CredentialId$Companion { *; }
