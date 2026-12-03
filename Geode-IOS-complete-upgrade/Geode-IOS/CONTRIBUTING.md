# Contributing to Geode-iOS

Thanks for your interest in the project.

## Before making changes
- Read `README.md`, `ROADMAP.md` and the relevant files in `docs/`.
- Keep the project description accurate: this repository does not provide a working iOS mod loader or installer.
- Do not add copyrighted assets, third-party code or mod packages unless their licences and permissions allow it.

## Catalogue contributions
- Edit `data/mods.json` using the schema in `docs/CATALOGUE.md`.
- Use a stable, lowercase `id` with hyphens.
- Link to the original author or official project page.
- Do not invent authors, versions, download links or compatibility claims.
- Use `unknown` unless compatibility has been properly established.
- Keep demonstration records clearly labelled as `demo`.

## Testing
Run:

```powershell
py scripts/validate_catalog.py
py -m http.server 8000
```

Then inspect the home page, catalogue filters, detail pages, favourites and settings in a browser.

## Pull requests
- Explain what changed and why.
- Include screenshots for visible UI changes.
- List the tests you ran.
- Keep changes focused and update documentation when behaviour changes.
