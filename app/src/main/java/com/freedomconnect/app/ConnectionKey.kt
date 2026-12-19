package com.freedomconnect.app

data class ConnectionKey(
    val sourceAddress: String,
    val destinationAddress: String,
    val sourcePort: Int,
    val destinationPort: Int,
    val protocol: Int
)
