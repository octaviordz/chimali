package com.chimali.fido2.util.logging

/**
 * Synchronous, reentrant mutual exclusion for platform code that must not overlap.
 * Implementations must pair each successful [lock] with exactly one [unlock] on the same thread.
 */
interface PlatformLock {
    fun lock()

    fun unlock()
}

/** Acquires this lock for [block] and releases it on both normal and exceptional exits. */
inline fun <T> PlatformLock.withLock(block: () -> T): T {
    lock()
    try {
        return block()
    } finally {
        unlock()
    }
}
