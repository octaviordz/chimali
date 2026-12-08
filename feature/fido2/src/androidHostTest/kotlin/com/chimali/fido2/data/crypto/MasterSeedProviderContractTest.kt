package com.chimali.fido2.data.crypto

import com.chimali.core.common.annotation.Req
import com.chimali.core.security.api.HdkKeyPair
import com.chimali.core.security.api.MasterSeedProvider
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertNotSame
import kotlin.test.assertTrue
import kotlinx.coroutines.test.runTest

/**
 * Reusable conformance checks for implementations of the public [MasterSeedProvider] contract.
 * Subclasses supply a deterministic provider fixture; the assertions intentionally depend only
 * on the interface, not on a provider implementation or its backing store.
 */
abstract class MasterSeedProviderContractTest {
    protected abstract val provider: MasterSeedProvider

    @Test
    @Req("NFR-SEC-041", "TR-AUTH-031")
    fun repeatedGettersReturnIndependentCallerOwnedMutableValues() =
        runTest {
            var rootOne: ByteArray? = null
            var rootTwo: ByteArray? = null
            var mnemonicOne: CharArray? = null
            var mnemonicTwo: CharArray? = null
            var keyPairOne: HdkKeyPair? = null
            var keyPairTwo: HdkKeyPair? = null

            try {
                provider.withSessionOwner {
                    val firstRoot = requireNotNull(provider.getMasterSeed())
                    val secondRoot = requireNotNull(provider.getMasterSeed())
                    val firstMnemonic = requireNotNull(provider.getMnemonic())
                    val secondMnemonic = requireNotNull(provider.getMnemonic())
                    val firstKeyPair = requireNotNull(provider.getDeviceKeyPair())
                    val secondKeyPair = requireNotNull(provider.getDeviceKeyPair())
                    rootOne = firstRoot
                    rootTwo = secondRoot
                    mnemonicOne = firstMnemonic
                    mnemonicTwo = secondMnemonic
                    keyPairOne = firstKeyPair
                    keyPairTwo = secondKeyPair

                    assertNotSame(firstRoot, secondRoot)
                    assertContentEquals(firstRoot, secondRoot)
                    assertNotSame(firstMnemonic, secondMnemonic)
                    assertContentEquals(firstMnemonic, secondMnemonic)
                    assertNotSame(firstKeyPair.privateKey, secondKeyPair.privateKey)
                    assertNotSame(firstKeyPair.publicKey, secondKeyPair.publicKey)
                    assertContentEquals(firstKeyPair.privateKey, secondKeyPair.privateKey)
                    assertContentEquals(firstKeyPair.publicKey, secondKeyPair.publicKey)

                    firstRoot.fill(0)
                    firstMnemonic.fill('\u0000')
                    firstKeyPair.erasePrivateKey()
                    firstKeyPair.publicKey.fill(0)

                    assertTrue(
                        secondRoot.any { it != 0.toByte() },
                        "clearing one root must not erase another getter's owner",
                    )
                    assertTrue(
                        secondMnemonic.any { it != '\u0000' },
                        "clearing one mnemonic must not erase another getter's owner",
                    )
                    assertTrue(
                        secondKeyPair.privateKey.any {
                            it != 0.toByte()
                        },
                        "clearing one private key must not erase another getter's owner",
                    )
                    assertTrue(
                        secondKeyPair.publicKey.any { it != 0.toByte() },
                        "mutating one public key copy must not mutate another",
                    )
                }
            } finally {
                rootOne?.fill(0)
                rootTwo?.fill(0)
                mnemonicOne?.fill('\u0000')
                mnemonicTwo?.fill('\u0000')
                keyPairOne?.erasePrivateKey()
                keyPairTwo?.erasePrivateKey()
                keyPairOne?.publicKey?.fill(0)
                keyPairTwo?.publicKey?.fill(0)
                provider.clearSession()
            }
        }
}
