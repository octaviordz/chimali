# T260 / T181 / T207 — exact 0083 R8 configured-entry capture

Date: 2026-12-20

## Candidate and clean build

- Commit: `0083f39dbed8e97ce46216a518c3b9829a1fa10d`
- Git tree: `8c2c7f96c1785a25970fbe778199ecb56476cfd0`
- Pre-build worktree status: clean (`git status --porcelain` empty).
- Release build command: `gradlew.bat :app:clean :app:assembleRelease :app:assembleReleaseAndroidTest --offline --no-daemon --rerun-tasks --no-configuration-cache -PchimaliTestBuildType=release`.
- Build exit: 0; 419 tasks executed; elapsed 3m14s. `:app:minifyReleaseWithR8` and `:app:minifyReleaseAndroidTestWithR8` both executed.
- Toolchain: Gradle 9.6.0; AGP 9.5.1; Kotlin 2.3.21; Microsoft JDK 25.0.5.1 launcher; Gradle daemon JDK 21; Android Build Tools 36.1.0.
- Gradle resolved `org.bouncycastle:bcprov-jdk18on:1.83` for `releaseRuntimeClasspath`; the module directly requests 1.80 and conflict resolution selected 1.83. The resolved JAR is included under `inputs/` and its whole-file and per-class SHA-256 values are recorded in `r8-entry-applicability.csv`.

## Temporary local test signing

The owner authorized a release-configured, locally test-signed result. For this build only, the four `CHIMALI_RELEASE_*` environment variables pointed to a newly generated temporary PKCS#12 self-signed test key outside the checkout. The signing alias was `chimali-r14-test`; the certificate SHA-256 is `247b6c8fc4f46a7f7a04ff2c5b36d298d642efe12522ccb6096fb8634cedd87b`. The password and private key are not in this packet. The temporary key and password file are removed after artifact verification. The public Android debug keystore was rejected by the project guard and was not used.

## Outputs from that build

- App APK: `com.chimali`, 62,875,984 bytes, SHA-256 `dd4a56aace802278f2c8a01a92c729fabcbef93e51fe6f600d5fa7364aeb0b91`.
- Android-test APK: `com.chimali.test`, 3,199,172 bytes, SHA-256 `97eedd1b2f5bfcfa12f85b483d2ba15db1b11fb461e35c57e4eebf094c3da4db`.
- Both signatures were verified by `apksigner`; both show the test certificate fingerprint above. The test APK uses AndroidJUnitRunner and targets `com.chimali`.
- The build log, dependency insight, signature output, package metadata and full app/test R8 output files are retained here. The APK bytes are in sibling archive `../t260-r14-0083-release-test-signed-apks-20261220.zip` (SHA-256 `c56148a315ec9dd181081ee8f531eaaaa866f23e76d2dd32ad6dcabf3c51e3b0`), whose own manifest lists both APK hashes. No instrumentation test was run as part of this capture.

## R8 entry applicability and result

The effective app release configuration includes `feature/fido2/proguard-rules.pro`. All 17 explicit BC keep entries match a class present in resolved BC 1.83 input. For all 17 classes, the exact-build R8 `seeds.txt` contains the class, `mapping.txt` contains its original fully qualified name mapped to itself, and `usage.txt` does not list it as removed. See `r8-entry-applicability.csv` and the complete outputs in `r8-outputs.zip`.

| Configured BC class | Present in resolved JAR | R8 seed | Mapping retained unchanged | Listed removed |
|---|---:|---:|---:|---:|
| `org.bouncycastle.jcajce.provider.asymmetric.EC$Mappings` | Yes | Yes | Yes; unchanged | No | `ac7ec4129fd77ff9…` |
| `org.bouncycastle.jcajce.provider.asymmetric.EdEC$Mappings` | Yes | Yes | Yes; unchanged | No | `50b7d04aafd51f86…` |
| `org.bouncycastle.jcajce.provider.asymmetric.MLDSA$Mappings` | Yes | Yes | Yes; unchanged | No | `e5fec11580ef8496…` |
| `org.bouncycastle.jcajce.provider.asymmetric.ec.KeyFactorySpi$EC` | Yes | Yes | Yes; unchanged | No | `291b8ecd10d2fc32…` |
| `org.bouncycastle.jcajce.provider.asymmetric.ec.KeyPairGeneratorSpi$EC` | Yes | Yes | Yes; unchanged | No | `6a0e589c822e0f7f…` |
| `org.bouncycastle.jcajce.provider.asymmetric.ec.SignatureSpi$ecDSA` | Yes | Yes | Yes; unchanged | No | `d802e2991f521014…` |
| `org.bouncycastle.jcajce.provider.asymmetric.ec.SignatureSpi$ecDSA256` | Yes | Yes | Yes; unchanged | No | `1f23728462827904…` |
| `org.bouncycastle.jcajce.provider.asymmetric.edec.KeyFactorySpi$Ed25519` | Yes | Yes | Yes; unchanged | No | `9ced87f02d4d2cc3…` |
| `org.bouncycastle.jcajce.provider.asymmetric.edec.KeyFactorySpi$EdDSA` | Yes | Yes | Yes; unchanged | No | `ce5a345b8a626a4e…` |
| `org.bouncycastle.jcajce.provider.asymmetric.edec.KeyPairGeneratorSpi$Ed25519` | Yes | Yes | Yes; unchanged | No | `69350c70c401aa18…` |
| `org.bouncycastle.jcajce.provider.asymmetric.edec.SignatureSpi$Ed25519` | Yes | Yes | Yes; unchanged | No | `80a2b65acc6e8148…` |
| `org.bouncycastle.jcajce.provider.asymmetric.mldsa.MLDSAKeyFactorySpi$Pure` | Yes | Yes | Yes; unchanged | No | `920bb26278941be1…` |
| `org.bouncycastle.jcajce.provider.asymmetric.mldsa.MLDSAKeyFactorySpi$MLDSA65` | Yes | Yes | Yes; unchanged | No | `30868e60a775a1d7…` |
| `org.bouncycastle.jcajce.provider.asymmetric.mldsa.MLDSAKeyPairGeneratorSpi$Pure` | Yes | Yes | Yes; unchanged | No | `666e11e3bc675679…` |
| `org.bouncycastle.jcajce.provider.asymmetric.mldsa.MLDSAKeyPairGeneratorSpi$MLDSA65` | Yes | Yes | Yes; unchanged | No | `e35d1012f65f9e54…` |
| `org.bouncycastle.jcajce.provider.asymmetric.mldsa.SignatureSpi$MLDSA` | Yes | Yes | Yes; unchanged | No | `8871c5019c88d38a…` |
| `org.bouncycastle.jcajce.provider.asymmetric.mldsa.SignatureSpi$MLDSA65` | Yes | Yes | Yes; unchanged | No | `46f2ae8815f4acdf…` |

The generic rule `-keep class com.chimali.fido2.**.**$serializer { *; }` is present in effective R8 configuration. It has no applicable class in this candidate build: the exact-commit Git source audit records no `@Serializable` declarations in `app/src` or `feature/fido2/src` (`serializer-source-audit.txt`), the build-time scan of the FIDO runtime/compile class JARs reported zero generated `$serializer` classes, and the R8 seeds, mapping and usage contain zero matching FIDO2 serializer entries. A separate clean exact-0083 compile-only reproduction ran the two bundle tasks; both output JARs were byte-identical to the hashes recorded during the R8 build. Those exact JAR bytes and the reproduction log are included in `r8-class-inputs.zip` and `classjar-reproduction-build.log`. This is an applicability finding for this candidate, not a claim about serializer rules in other modules or future code.

## Criterion interpretation and remaining limits

The source-inventory row `U-FIDO-PROGUARD-SECURITY-RELEASE-001` links FR-008, FR-009 and NFR-SEC-041. FR-008 requires prohibited diagnostic emissions to be excluded and confirmed source defects remediated. FR-009 requires confirmed defects and the four historical fixed-label edits to be reconciled to the candidate. The inventory’s stated representations include release removal of Android Log calls and preservation of configured reflective crypto/serialization entry points. NFR-SEC-041 itself specifies the current local credential derivation profile; it does not independently define an R8 per-class test. T181’s task text requires candidate-bound assertion and runtime/heap evidence where applicable, remediation and independent reassessment; it does not state that an inapplicable serializer rule must have a runtime test. This capture supports the bounded exact-build R8 rule-preservation claim for the 17 applicable BC entries and establishes that the serializer rule is unmatched for this candidate.

It does not verify crypto operations for every EC/EdEC/ML-DSA class; the separately reviewed 0083 runtime evidence remains limited to its five-test synthetic-sentinel scenario. It does not inspect DEX or prove Android Log call-site removal. DEX 0/26 and 17-class counts remain disputed/report-only, and no DEX tool/parser was run. Telemetry sender/payload remain Unverified. Genuine platform-BC replacement remains Unverified and is not asserted as a requirement. T181 and underlying T207 remain Unresolved; T260 remains open. No release distribution, production signing, hosted integration, publication, promotion or task closure is claimed.

## Source blob bindings

| Path | 0083 Git blob |
|---|---|
| `app/build.gradle.kts` | `3439ce5c33b589e2bf507a8ea55721aecc56782c` |
| `app/proguard-rules.pro` | `a2165c082f9edf63def6cbc28ae5c2ad1af7ccc4` |
| `feature/fido2/build.gradle.kts` | `0fdcf52fcd380bcbe7033ee323ad4c60dbf168ab` |
| `feature/fido2/proguard-rules.pro` | `5c8fca0f619e49328e0a6021c931e0b7ed4a909c` |
| `gradle/libs.versions.toml` | `10240d8a1186a85ab936786bbc5149a1d6cabb39` |

## Failed setup attempts preserved as non-results

- Initial external init-script attempt changed `signingConfig` after project validation was registered; `validateProductionReleaseSigning` failed before R8. No artifact/test result is claimed.
- A subsequent attempt pointed the signing inputs at the public Android debug keystore; the project guard rejected it at `validateProductionReleaseSigning`. No artifact/test result is claimed.
- The successful invocation used only the ephemeral, distinct test certificate described above. Raw successful build output is `release-r8-build.log`; failed attempt diagnostics were kept outside this packet and are not candidate evidence.

## Reproduced FIDO2 class-JAR inputs

To retain direct evidence for serializer-rule applicability, a separate clean worktree at the same exact commit/tree ran only `:feature:fido2:bundleAndroidMainClassesToRuntimeJar` and `:feature:fido2:bundleAndroidMainClassesToCompileJar` offline with Gradle 9.6.0. The 40-task compile-only build exited 0. Both output JAR hashes exactly match the values recorded during the app R8 build (`331075355a4da5bcecc381fba73cfc4a42f18d90a073db26290aec7932014cf5` runtime; `8d4cc67d0d8476fdfe22a6a8460900193ee9bc81e5d3d4e81036ce2fd5ea4406` compile). The actual JAR bytes and raw reproduction log are included. This establishes that the same FIDO2 class-JAR bytes used for the R8 build contain no `com.chimali.fido2.**$serializer` entries. The compile-only reproduction is not a test run.
