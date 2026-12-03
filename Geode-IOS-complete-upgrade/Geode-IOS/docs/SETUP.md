# Development setup

## Windows
1. Install Python 3.
2. Download or clone the repository.
3. Open PowerShell in the repository folder.
4. Run `py -m http.server 8000`.
5. Visit `http://localhost:8000/`.
6. Stop the server with `Ctrl+C`.

The JSON fetch used by the catalogue needs HTTP. Opening the HTML directly as a `file://` URL will not work correctly.

## Validate catalogue data
Run `py scripts/validate_catalog.py`.

## GitHub Pages
In repository settings, open **Pages**, select **Deploy from a branch**, choose `main` and `/ (root)`, then save. Wait for the deployment to finish.
