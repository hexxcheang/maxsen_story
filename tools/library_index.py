#!/usr/bin/env python3
"""List reference files that aren't in library/catalog.md yet.

Checks library/picture-ads/, library/generated/ and, if present, ../maxsen_website/assets/ (original images only).
Run from the maxsen_story repo root:  python3 tools/library_index.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
catalog = (ROOT / "library" / "catalog.md").read_text(encoding="utf-8")
EXTS = {".jpg", ".jpeg", ".png", ".webp", ".mp4", ".mov"}
SIZED = re.compile(r"-(480|800|1200)\.")

folders = [ROOT / "library" / "picture-ads", ROOT / "library" / "generated"]
site_assets = ROOT.parent / "maxsen_website" / "assets"
if site_assets.is_dir():
    folders.append(site_assets)

import fnmatch
patterns = [t for t in re.findall(r"[A-Za-z0-9_.*-]+", catalog) if "*" in t]

def covered(stem, name):
    if stem in catalog or name in catalog:
        return True
    return any(fnmatch.fnmatch(stem, pat) or fnmatch.fnmatch(name, pat) for pat in patterns)

missing = []
for folder in folders:
    for f in sorted(folder.iterdir()):
        if f.suffix.lower() not in EXTS or SIZED.search(f.name):
            continue
        if folder == site_assets and f.suffix.lower() == ".webp":
            continue  # webp copies are made by the website build
        stem = f.stem
        if not covered(stem, f.name):
            missing.append(str(f.relative_to(ROOT.parent)))

if missing:
    print(f"{len(missing)} file(s) not in library/catalog.md:")
    for m in missing:
        print("  " + m)
else:
    print("Every reference file is catalogued.")
