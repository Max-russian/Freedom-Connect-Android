# Freedom Connect

Android no-root DPI-circumvention client. The build is based on the GPL-3.0
[BarisKeser-ByeDPI project](https://github.com/barkeser2002/BarisKeser-ByeDPI),
which bundles the ByeDPI **v0.17.3** native engine and Android VPN/TUN integration.

## Included

- Local ByeDPI SOCKS5 engine; no remote VPN server.
- Android `VpnService` + `hev-socks5-tunnel`.
- Per-app allowlist: Discord, YouTube and Telegram are selected by default; only selected apps enter the local tunnel.
- Automatic post-connect reachability check for Discord, YouTube and Telegram through the local SOCKS5 engine (parallel, about five seconds).
- Manual strategy testing with three general-purpose candidates; it chooses the lowest-latency successful result.
- Test target defaults to `discord.com`; the user can change it to another site.
- Strategy checks use bounded connection/read timeouts and aim for about five seconds.

## Important limits

- This is not the Zapret2 NFQUEUE kernel engine. On unrooted Android, the app uses a userspace VPN/TUN path.
- A five-second strategy probe is a quick diagnostic, not a guarantee. A provider may block the target, DNS, UDP, or other service endpoints independently.
- No single DPI strategy is fastest or effective on every network. The tester selects the lowest-latency candidate that gets a response.
- The tunnel does not encrypt traffic or hide the device's public IP. It does not use a remote VPN server.

## Build

GitHub Actions checks out the pinned upstream commit, including native submodules, applies
`scripts/patch_upstream.py`, builds the debug APK, and uploads the artifact.

Upstream source and GPL-3.0 license: https://github.com/barkeser2002/BarisKeser-ByeDPI


## Russian public VPN server profiles

The app can fetch the current Russian OpenVPN profile list from the VPN Gate public
catalog and share a selected `.ovpn` profile with an installed OpenVPN client.
This is a profile discovery/import handoff only: it does **not** embed an OpenVPN
engine into Freedom Connect, and Android permits only one active `VpnService`
at a time. Stop the local ByeDPI tunnel before connecting with a separate OpenVPN
client. VPN Gate nodes are volunteer-operated, may disappear without notice, and
the catalog ping is not a measurement from the user's phone. The catalog does
not guarantee a server city or proximity to Stavropol.
