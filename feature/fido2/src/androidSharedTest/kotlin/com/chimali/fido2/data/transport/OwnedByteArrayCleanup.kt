package com.chimali.fido2.data.transport

internal inline fun forEachAndClear(
    values: List<ByteArray>,
    action: (Int, ByteArray) -> Unit,
) {
    try {
        values.forEachIndexed(action)
    } finally {
        values.forEach { it.fill(0) }
    }
}
