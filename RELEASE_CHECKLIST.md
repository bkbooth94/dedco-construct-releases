# DED Co. CONSTRUCT — Release Checklist

Status: **PRE-RELEASE / NO INSTALLERS AVAILABLE**

## Security and versioning
- [ ] Build Windows-native hub with app discovery, version comparison, and safe downloads.
- [ ] Build distinct Windows executables LDA.exe, CStudio-PLAY.exe, MUSIC.exe.
- [ ] Include full icon family: 16, 24, 32, 48, 64, 128, 256, 512 PNG/ICO; correct taskbar, installer, shortcut, and favicon.
- [ ] Validate exact executable version resource, publisher, display name, uninstall entry, and app identity.
- [ ] Download assets only over HTTPS and verify SHA-256 and expected size before offering installation.
- [ ] Validate catalog schema and reject unknown executable URLs or malformed versions.
- [ ] Never auto-execute an installer without explicit user confirmation.
- [ ] Verify installation, uninstall, update, rollback, and new-app discovery on actual Windows.
- [ ] Record release notes and versions independent of website builds.
- [ ] Keep private repositories private; no secrets in public release assets.
- [ ] Obtain explicit owner approval before publishing customer-facing assets.

## Publishing protocol
1. Prepare binaries and test locally on Windows.
2. Create GitHub Release draft and attach exact assets.
3. Verify checksums, version resource, install and update behavior.
4. Approve release and publish binaries.
5. Update catalog with complete metadata and set `published: true` only after verification.

No Netlify build, migration, or additional hosted project is required.
