package com.chimali.fido2.util.crypto

import co.touchlab.kermit.Logger
import java.security.Security
import org.bouncycastle.jce.provider.BouncyCastleProvider

/**
 * Handles the registration of the bundled BouncyCastle provider on Android.
 */
object BouncyCastleLoader {
    /**
     * Ensures that the bundled BouncyCastle provider is registered and takes precedence
     * over the system "BC" provider, which is often crippled on modern Android versions.
     */
    fun ensureRegistered(): BouncyCastleProvider =
        synchronized(Security::class.java) {
            val existing = Security.getProvider(BouncyCastleProvider.PROVIDER_NAME)

            // The Security class monitor is shared across application/test class loaders, unlike
            // synchronization on this Kotlin object. This serializes all Chimali loader copies.
            // If the bundled version is already registered, reuse that exact global instance.
            if (existing is BouncyCastleProvider) {
                return@synchronized existing
            }

            Logger.i { "Registering bundled BouncyCastle provider (replacing existing: ${existing != null})" }

            Security.removeProvider(BouncyCastleProvider.PROVIDER_NAME)
            val newProvider = BouncyCastleProvider()
            val insertedPosition = Security.insertProviderAt(newProvider, 1)
            check(insertedPosition == 1) {
                "Bundled BouncyCastle provider could not be registered at the required priority"
            }
            check(Security.getProvider(BouncyCastleProvider.PROVIDER_NAME) === newProvider) {
                "Bundled BouncyCastle provider registration could not be verified"
            }

            newProvider
        }
}
