#!/usr/bin/env python3
"""Validate the Geode-iOS catalogue JSON without third-party dependencies."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data" / "mods.json"
CATEGORIES = {"interface", "practice", "visual", "utility"}
COMPAT = {"verified", "declared", "unknown", "incompatible"}
REQUIRED = {"id","name","author","version","category","description","game_versions","compatibility","project_url","download_url","status","tags","updated_at"}

def fail(message):
    print(f"ERROR: {message}")
    return 1

def main():
    try:
        data = json.loads(FILE.read_text(encoding="utf-8"))
    except Exception as exc:
        return fail(f"Cannot parse {FILE.relative_to(ROOT)}: {exc}")
    if not isinstance(data, dict) or not isinstance(data.get("mods"), list):
        return fail("Top-level object must contain a mods array.")
    seen = set()
    for index, mod in enumerate(data["mods"], start=1):
        prefix = f"mods[{index}]"
        if not isinstance(mod, dict):
            return fail(f"{prefix} must be an object.")
        missing = REQUIRED - mod.keys()
        if missing:
            return fail(f"{prefix} is missing: {', '.join(sorted(missing))}")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", str(mod["id"])):
            return fail(f"{prefix}.id must be lowercase kebab-case.")
        if mod["id"] in seen:
            return fail(f"Duplicate ID: {mod['id']}")
        seen.add(mod["id"])
        for field in ("name","author","version","description"):
            if not isinstance(mod[field], str) or not mod[field].strip():
                return fail(f"{prefix}.{field} must be a non-empty string.")
        if mod["category"] not in CATEGORIES:
            return fail(f"{prefix}.category must be one of {sorted(CATEGORIES)}.")
        if mod["compatibility"] not in COMPAT:
            return fail(f"{prefix}.compatibility must be one of {sorted(COMPAT)}.")
        if mod["status"] not in {"demo","listed","planned"}:
            return fail(f"{prefix}.status must be demo, listed, or planned.")
        if not isinstance(mod["game_versions"], list) or not all(isinstance(v,str) for v in mod["game_versions"]):
            return fail(f"{prefix}.game_versions must be an array of strings.")
        if not isinstance(mod["tags"], list) or not all(isinstance(v,str) for v in mod["tags"]):
            return fail(f"{prefix}.tags must be an array of strings.")
        for field in ("project_url","download_url"):
            value = mod[field]
            if value:
                parsed = urlparse(value)
                if parsed.scheme != "https" or not parsed.netloc:
                    return fail(f"{prefix}.{field} must be blank or a valid HTTPS URL.")
        if mod["status"] in {"demo","planned"} and mod["download_url"]:
            return fail(f"{prefix}: demo and planned records must not have a download URL.")
    print(f"OK: validated {len(data['mods'])} catalogue entries.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
