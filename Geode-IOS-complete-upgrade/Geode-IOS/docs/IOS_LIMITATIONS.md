# iOS platform limitations — research notes

This document is a planning guide, not legal or platform approval.

- Ordinary iOS apps are sandboxed and cannot freely inspect or modify another app's private data or runtime.
- Native iOS development normally uses macOS and Xcode.
- App signing, entitlements, distribution policies and third-party licences must be considered before implementation.
- A web catalogue or PWA cannot install mods into a separate iOS game.
- The project must not rely on bypassing signatures, sandboxing, DRM, anti-cheat or other app/device protections.
- Future work should focus first on a useful companion catalogue and supported APIs.

Before making implementation decisions, consult current official Apple developer documentation and the licences of every third-party project involved.
