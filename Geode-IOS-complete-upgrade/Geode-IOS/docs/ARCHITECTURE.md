# Geode-iOS — Architecture

## Scope
The current deliverable is a static website prototype hosted on GitHub Pages. It demonstrates catalogue discovery and local organisation. It is not a game modification loader or installer.

## Components
- `index.html`: project overview and links.
- `catalog.html`: loads catalogue JSON and renders searchable/filterable cards.
- `mod.html`: reads a mod ID from the query string and displays details.
- `favorites.html`: lists IDs stored in browser local storage.
- `settings.html`: displays and clears local favourites.
- `assets/site.css`: shared responsive visual system.
- `assets/app.js`: shared data, escaping and favourites helpers.
- `data/mods.json`: catalogue metadata.
- `manifest.webmanifest`: PWA metadata.
- `sw.js`: caches the static shell and provides an offline fallback.

## Data flow
1. The catalogue page requests `data/mods.json` over HTTP(S).
2. The browser renders entries using DOM templates.
3. Search and filters operate on the loaded in-memory list.
4. Favourites are stored locally under `geode-ios:favourites:v1`.
5. A detail page reads `?id=<mod-id>` and looks up the record in the same JSON file.

## Compatibility states
- `verified`: only after a documented test against an identified game version and environment.
- `declared`: explicitly claimed by the mod author, not independently verified.
- `unknown`: insufficient reliable information.
- `incompatible`: a known incompatibility has been confirmed.

A version string by itself does not prove compatibility.

## Hosting
The prototype is designed for a static host such as GitHub Pages. It has no backend, user accounts, cloud sync or server-side upload API. PWA install and service-worker features require a secure context (HTTPS or localhost).

## Future native app
A future native companion would be a separate application layer. Its design must account for Apple's sandboxing, signing, distribution and API rules. Any game integration must use supported and permission-based methods. No bypass of app protections is part of this architecture.
