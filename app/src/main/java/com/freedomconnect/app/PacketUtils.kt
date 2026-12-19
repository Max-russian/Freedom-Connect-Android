package com.freedomconnect.app

object PacketUtils {

    data class IPv4Packet(
        val sourceAddress: String,
        val destinationAddress: String,
        val protocol: Int,
        val headerLength: Int,
        val totalLength: Int,
        val payloadOffset: Int,
        val identification: Int,
        val flagsAndFragmentOffset: Int
    ) {
        val isFragmented: Boolean
            get() = (flagsAndFragmentOffset and 0x3FFF) != 0
    }

    fun parseIPv4(data: ByteArray, length: Int): IPv4Packet? {
        if (length < 20 || length > data.size) return null
        if (((data[0].toInt() ushr 4) and 0x0F) != 4) return null

        val headerLength = (data[0].toInt() and 0x0F) * 4
        if (headerLength < 20 || headerLength > length) return null

        val totalLength = readUnsignedShort(data, 2) ?: return null
        if (totalLength < headerLength || totalLength > length) return null

        val identification = readUnsignedShort(data, 4) ?: return null
        val fragmentInfo = readUnsignedShort(data, 6) ?: return null

        return IPv4Packet(
            sourceAddress = ipv4ToString(data, 12),
            destinationAddress = ipv4ToString(data, 16),
            protocol = data[9].toInt() and 0xFF,
            headerLength = headerLength,
            totalLength = totalLength,
            payloadOffset = headerLength,
            identification = identification,
            flagsAndFragmentOffset = fragmentInfo
        )
    }

    private fun ipv4ToString(data: ByteArray, offset: Int): String {
        if (offset < 0 || offset + 4 > data.size) return ""
        return "${data[offset].toInt() and 0xFF}." +
            "${data[offset + 1].toInt() and 0xFF}." +
            "${data[offset + 2].toInt() and 0xFF}." +
            "${data[offset + 3].toInt() and 0xFF}"
    }

    fun readUnsignedShort(data: ByteArray, offset: Int): Int? {
        if (offset < 0 || offset + 2 > data.size) return null
        return ((data[offset].toInt() and 0xFF) shl 8) or
            (data[offset + 1].toInt() and 0xFF)
    }

    fun internetChecksum(data: ByteArray, offset: Int, length: Int): Int {
        if (offset < 0 || length < 0 || offset > data.size - length) return 0
        var sum = 0L
        var index = offset
        val end = offset + length

        while (index + 1 < end) {
            val value = ((data[index].toInt() and 0xFF) shl 8) or
                (data[index + 1].toInt() and 0xFF)
            sum += value.toLong()
            index += 2
        }
        if (index < end) {
            sum += ((data[index].toInt() and 0xFF) shl 8).toLong()
        }
        while ((sum shr 16) != 0L) {
            sum = (sum and 0xFFFFL) + (sum shr 16)
        }
        return sum.inv().toInt() and 0xFFFF
    }
}
