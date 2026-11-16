---
title: rVPN-core
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# rVPN-core

People who need a private connection on hostile networks face two problems: the traffic is encrypted but still recognisable as a VPN, and the operator of the relay is often trusted to see everything. rVPN-core is an open-source VPN written in Rust that tries to solve both. Traffic is encrypted on the device and decrypted only at its destination, and the connection is made to look like ordinary HTTPS.

## How it works

- Handshake and keys: [X3DH and Double Ratchet][readme] (the Signal scheme), no passwords or accounts, keys rotate continuously.
- Disguise: WebSocket over TLS, a real website on port 443 with the VPN endpoint hidden behind it, randomly chosen decoy login pages, and TLS fingerprints that imitate Chrome, Firefox or Safari.
- Use: a CLI client with SOCKS5 mode or TUN mode (root), a relay server, and a live traffic dashboard with a JSON API.

## Components and availability

- This repo holds the client, server, protocol libraries and mobile FFI bindings. Native macOS, iOS and Android apps are maintained separately and are not in this repo.
- Licensing is AGPL-3.0 or a commercial license for proprietary use.
- The operator is PDG Global Limited, which [funds development and sells the mobile apps][site]. No foundation or governance body is described.

## Stated limits

[SECURITY.md][security] lists three limits: the client must trust one relay, there is no post-quantum protection, and traffic timing and volume remain visible. It also says endpoint compromise and sophisticated traffic analysis are out of scope. The audit table is empty ("TBD"). The site's "indistinguishable from HTTPS" wording is stronger than that caveat.

## Radar Assessment

rVPN-core sits in Assess, center position. It addresses a real need, censorship-resistant private access, with a modern design, and the repository has [240 stars and one open issue][api] since its creation in June 2026. There is no first-person use and no independent security audit, and the stealth claims are self-reported, so it is worth exploring rather than trialling.

## References

[readme]: https://github.com/PDG-Global/rVPN-core
[api]: https://api.github.com/repos/PDG-Global/rVPN-core
[security]: https://github.com/PDG-Global/rVPN-core/blob/main/SECURITY.md
[site]: https://rvpn.org/
