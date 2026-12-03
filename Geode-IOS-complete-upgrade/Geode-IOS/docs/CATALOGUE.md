# Catalogue data format

The source of catalogue data is `data/mods.json`.

## Top-level fields
- `catalog_version`: version of the catalogue schema/content.
- `game_version`: context version for this catalogue snapshot.
- `updated_at`: ISO date (`YYYY-MM-DD`).
- `notice`: short statement describing the dataset.
- `mods`: array of mod records.

## Mod record
| Field | Type | Meaning |
|---|---|---|
| `id` | string | Stable unique ID |
| `name` | string | Display name |
| `author` | string | Author or project owner |
| `version` | string | Mod version, or demo marker |
| `category` | string | `interface`, `practice`, `visual`, or `utility` |
| `description` | string | Short factual summary |
| `game_versions` | string array | Versions claimed by the source |
| `compatibility` | string | `verified`, `declared`, `unknown`, `incompatible` |
| `project_url` | URL string | Original project/source page |
| `download_url` | URL string | Optional authorised release URL; blank for demo entries |
| `status` | string | `demo` or `listed` |
| `tags` | string array | Search terms |
| `updated_at` | string | ISO date |

## Trust and review rules
- Never invent entries or attribute work to an author without evidence.
- Prefer an official repository or author-maintained project page.
- A download link must point to an authorised release and should not be added for sample data.
- `verified` requires a recorded test environment, exact app/game version and date. The current simple schema should be expanded with a verification record before any real item is marked verified.
- Do not describe `declared` or `unknown` entries as working.
- Keep demo records visibly marked and non-downloadable.
