# Geode-iOS

**An independent Geometry Dash mod catalogue and iOS companion concept.**

> **Status:** The repository contains a static web catalogue prototype and project documentation. It does not contain a native iOS app, a working game loader, or a mod installer. The starter catalogue records are demonstrations, not verified mods.

## Live prototype

If GitHub Pages is enabled for the `main` branch and repository root:

- Home: `https://zynox999.github.io/Geode-IOS/`
- Catalogue: `https://zynox999.github.io/Geode-IOS/catalog.html`
- Favourites: `https://zynox999.github.io/Geode-IOS/favorites.html`
- Settings: `https://zynox999.github.io/Geode-IOS/settings.html`

## Features in this prototype

- Shared dark UI with responsive layouts.
- Catalogue loaded from `data/mods.json`.
- Search by name, author, description and tags.
- Category and compatibility filters.
- Individual mod detail pages (`mod.html?id=...`).
- Browser-local favourites (no account or cloud sync).
- Settings page to clear local favourites.
- PWA manifest and service-worker shell caching for supported browsers.
- Offline fallback page.
- JSON catalogue validation through GitHub Actions.

## Repository structure

```text
Geode-IOS/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/validate.yml
├── assets/
│   ├── app.js
│   ├── icon.svg
│   └── site.css
├── data/mods.json
├── docs/
│   ├── ARCHITECTURE.md
│   ├── CATALOGUE.md
│   ├── IOS_LIMITATIONS.md
│   └── SETUP.md
├── scripts/validate_catalog.py
├── index.html
├── catalog.html
├── mod.html
├── favorites.html
├── settings.html
├── manifest.webmanifest
├── sw.js
├── offline.html
├── README.md
├── ROADMAP.md
├── CONTRIBUTING.md
├── CHANGELOG.md
└── SECURITY.md
```

## Run locally on Windows

The catalogue fetches JSON, so do not open `catalog.html` by double-clicking it (`file://`). Use a local HTTP server:

1. Install Python 3 if it is not already installed.
2. Open PowerShell in the project folder.
3. Run:

```powershell
py -m http.server 8000
```

4. Open `http://localhost:8000/` in your browser.
5. Stop the server with `Ctrl+C`.

No JavaScript package manager or framework is required.

## Add a catalogue entry

Read [`docs/CATALOGUE.md`](docs/CATALOGUE.md), edit `data/mods.json`, and run:

```powershell
py scripts/validate_catalog.py
```

Do not mark compatibility as verified unless the project has documented a real test against the stated game version. Do not add a download URL unless it points to an authorised, official project release.

## GitHub Pages

In GitHub, open **Settings → Pages** and choose **Deploy from a branch**, branch `main`, folder `/ (root)`. Save and wait for deployment. The service worker and PWA install experience require HTTPS; GitHub Pages provides HTTPS.

## Development and collaboration

- Development plan: [`ROADMAP.md`](ROADMAP.md)
- Architecture: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)
- Catalogue schema: [`docs/CATALOGUE.md`](docs/CATALOGUE.md)
- iOS limitations: [`docs/IOS_LIMITATIONS.md`](docs/IOS_LIMITATIONS.md)
- Contribution rules: [`CONTRIBUTING.md`](CONTRIBUTING.md)
- Security reporting: [`SECURITY.md`](SECURITY.md)

## Native iOS development

A standard native iOS build uses macOS and Xcode. A Windows PC can be used for web development, documentation, JSON data and GitHub workflows, but it cannot run Apple's standard Xcode build toolchain. Any future game integration must use supported, permission-based methods and respect iOS security, distribution rules and third-party licences.

## Project identity and licensing

Geode-iOS is independent and is not affiliated with RobTop Games or the Geode project. Geometry Dash and Geode names and assets belong to their respective owners. No project-wide open-source licence has been selected yet; until one is chosen, do not assume that repository contents may be redistributed or reused under an open-source licence.
