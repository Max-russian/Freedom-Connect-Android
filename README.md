# Freedom Connect

Android DPI-circumvention client build for devices without root access.

## Current implementation

The APK is built from the open-source [ByeDPIAndroid](https://github.com/dovecoteescapee/ByeDPIAndroid) project and its native dependencies:

- ByeDPI local SOCKS proxy for DPI desynchronization.
- hev-socks5-tunnel to connect Android's local VPN/TUN interface to the proxy.
- No remote VPN server; traffic processing is local on the device.
- A 5-second parallel connectivity check for Discord, YouTube and Telegram, sent through the local SOCKS proxy.

The Android VPN permission is required. Root and Shizuku are not required.

## Important limitations

- This is not the Zapret2 NFQUEUE kernel engine. Android's unrooted application sandbox cannot attach NFQUEUE rules to the system firewall. The app uses a VPN/TUN userspace architecture instead.
- No DPI strategy works on every ISP. The five-second test reports whether the selected endpoints respond through the local proxy; it does not guarantee that all features of each service work.
- The current upstream VPN mode routes device traffic through the local tunnel. Per-app selection from the earlier prototype has not yet been wired into the upstream VPN service.
- The test is an endpoint reachability check, not a speed benchmark.

## Build and source

GitHub Actions checks out the upstream source with its Git submodules, applies the branding and diagnostics patch in `scripts/patch_upstream.py`, builds the debug APK, and uploads it as an artifact.

Upstream project: https://github.com/dovecoteescapee/ByeDPIAndroid

The upstream Android application is GPL-3.0 licensed. Its source and license are retained in the build checkout. Native submodules retain their own licenses and notices.
