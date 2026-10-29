---
title: Touch ID SSH Keys
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Touch ID SSH Keys

SSH private keys normally sit on disk, where they can be copied, stolen or deleted, and they are used without any confirmation. This technique, [documented by Nicolas Mattia][post], keeps the key in the Mac's Secure Enclave, a hardware module that can sign data but never export the private key. Every use requires a fingerprint.

## How it works

1. Create a non-extractable, biometric-protected identity with `sc_auth create-ctk-identity -l ssh-key -k p-256-ne -t bio`.
2. Register it with the SSH agent through Apple's `ssh-keychain.dylib` using `ssh-add`, entering an empty PIN. This step is repeated after each reboot.
3. Print the public key with `ssh-add -L` and add it to GitHub or another server. Operations such as `git push` then prompt for Touch ID.

## Limitations

- The key cannot be exported or backed up, so a lost or dead Mac means recreating and re-registering the identity everywhere.
- The `-t none` option avoids prompts but lets programs use the key silently.
- The creation and SSH bridge tools are poorly documented Apple components.
- Behavior with multiple hardware authenticators is untested, and the technique works only on macOS.

## Radar Assessment

Touch ID SSH Keys sits in Assess, inner position. It trades backup and portability for strong theft resistance and visible confirmation on each use. There is no first-person use yet, so it is worth exploring rather than trialling.

## References

[post]: https://nmattia.com/posts/2026-10-19-setting-up-ssh-keys-touch-id/
