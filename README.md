# DED Co. CONSTRUCT [Suite] — Release Distribution

**Pre-release infrastructure. No customer installers are published.**

This public repository will host only signed-off Windows installer binaries, version metadata, and checksums. Application source repositories remain private.

Initial apps: `LDA.exe` (Lost Dog Arcade), `CStudio-PLAY.exe` (Catalog Studio/Player), `MUSIC.exe` (MOS DAWSON Listening Room).

The hub uses the Admin Toolbox terminal icon; Arcade uses the circular Arcade icon; Catalog Player and Listening Room use the white-and-red music icon.

## Release gate

- `catalog.json` stays `published: false` until tested Windows binaries are approved.
- Never publish source code, private tokens, customer data, or backend secrets.
- Each downloadable asset needs a version, SHA-256 digest, size, and public URL.
- Desktop updates require an explicit validated installer; website content updates are separate.
- Users must confirm installs and updates; no unattended executable downloads or execution.
- New applications are discovered through catalog metadata after approval.

No Netlify project or production website deployment is required.
