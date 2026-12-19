# Freedom Connect

Android prototype for selecting Discord, YouTube and Telegram and preparing a local Android VPN service.

## Current status

- Dark redesigned interface.
- Discord, YouTube and Telegram selection.
- Local Android `VpnService` permission and foreground service scaffold.
- Basic IPv4 packet parsing utility.
- GitHub Actions workflow builds a debug APK and publishes it as an artifact.

## Important limitation

This repository is an early prototype. The current VPN service only establishes a local TUN interface for selected apps. It does **not** yet forward packets, implement a complete TCP/UDP stack, or perform DPI bypass. Do not treat the current build as a working censorship-circumvention tool. Packet routing will be added only after a correct and testable transport layer is implemented.

## Build

GitHub Actions runs on pushes to `main`. Open **Actions → Android CI → latest run → Artifacts** to download the debug APK.

Application ID: `com.freedomconnect.app`
Minimum Android: 6.0 (API 23)
Target SDK: 29
