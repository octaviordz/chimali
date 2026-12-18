package com.chimali.fido2.data.transport

/** Keeps ownership cleanup active across setup, use, and teardown failures. */
@Suppress("TooGenericExceptionCaught")
internal inline fun <T : Any> withOwnedResource(
    acquire: () -> T,
    setup: () -> Unit,
    releaseSetup: () -> Unit,
    clear: (T) -> Unit,
    action: (T) -> Unit,
) {
    var resource: T? = null
    var primaryFailure: Throwable? = null
    try {
        val acquired = acquire()
        resource = acquired
        setup()
        action(acquired)
    } catch (failure: Throwable) {
        primaryFailure = failure
    }

    var cleanupFailure: Throwable? = null
    val acquired = resource
    if (acquired != null) {
        try {
            releaseSetup()
        } catch (failure: Throwable) {
            cleanupFailure = failure
        }
        try {
            clear(acquired)
        } catch (failure: Throwable) {
            val previousCleanupFailure = cleanupFailure
            if (previousCleanupFailure == null) {
                cleanupFailure = failure
            } else if (previousCleanupFailure !== failure) {
                previousCleanupFailure.addSuppressed(failure)
            }
        }
    }

    val originalFailure = primaryFailure
    if (originalFailure != null) {
        if (cleanupFailure != null && originalFailure !== cleanupFailure) {
            originalFailure.addSuppressed(cleanupFailure)
        }
        throw originalFailure
    }
    cleanupFailure?.let { throw it }
}
