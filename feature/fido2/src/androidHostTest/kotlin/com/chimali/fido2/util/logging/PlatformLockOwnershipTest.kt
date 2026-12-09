package com.chimali.fido2.util.logging

import java.util.concurrent.CountDownLatch
import java.util.concurrent.Executors
import java.util.concurrent.TimeUnit
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertSame
import kotlin.test.assertTrue

class PlatformLockOwnershipTest {
    @Test
    fun `withLock releases exactly once after a successful block`() {
        val lock = CountingLock()

        val result = lock.withLock { "synthetic result" }

        assertEquals("synthetic result", result)
        assertEquals(1, lock.acquisitions)
        assertEquals(1, lock.releases)
    }

    @Test
    fun `withLock releases exactly once when a block throws`() {
        val lock = CountingLock()
        val failure = IllegalStateException("synthetic lock-block failure")

        val observed =
            runCatching {
                lock.withLock { throw failure }
            }.exceptionOrNull()

        assertSame(failure, observed)
        assertEquals(1, lock.acquisitions)
        assertEquals(1, lock.releases)
    }

    @Test
    fun `Android platform lock permits reentrant use`() {
        val lock = AndroidPlatformLock()
        var innermostBlockRan = false

        lock.withLock {
            lock.withLock {
                innermostBlockRan = true
            }
        }

        assertTrue(innermostBlockRan)
    }

    @Test
    fun `Android platform lock excludes a second thread until release`() {
        val lock = AndroidPlatformLock()
        val firstEntered = CountDownLatch(1)
        val releaseFirst = CountDownLatch(1)
        val secondEntered = CountDownLatch(1)
        val executor = Executors.newFixedThreadPool(2)

        try {
            val first =
                executor.submit {
                    lock.withLock {
                        firstEntered.countDown()
                        check(releaseFirst.await(5, TimeUnit.SECONDS))
                    }
                }
            assertTrue(firstEntered.await(5, TimeUnit.SECONDS), "first thread did not acquire the lock")

            val second =
                executor.submit {
                    lock.withLock { secondEntered.countDown() }
                }

            assertFalse(
                secondEntered.await(100, TimeUnit.MILLISECONDS),
                "second thread entered while the first thread held the lock",
            )
            releaseFirst.countDown()
            first.get(5, TimeUnit.SECONDS)
            second.get(5, TimeUnit.SECONDS)
            assertEquals(0L, secondEntered.count)
        } finally {
            releaseFirst.countDown()
            executor.shutdownNow()
            assertTrue(executor.awaitTermination(5, TimeUnit.SECONDS), "lock test threads did not terminate")
        }
    }

    private class CountingLock : PlatformLock {
        var acquisitions: Int = 0
            private set
        var releases: Int = 0
            private set

        override fun lock() {
            acquisitions++
        }

        override fun unlock() {
            releases++
        }
    }
}
