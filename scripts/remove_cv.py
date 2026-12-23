#!/usr/bin/env python3
"""
Remove one or more CVs from resume-bench by CV ID (e.g. 042) or GitHub username.

Usage:
    python3 scripts/remove_cv.py <id_or_username> [<id_or_username> ...]

Removes matching files from resumes/raw/ and resumes/text/, updates manifest.json,
and prints the git-filter-repo command if you also want to scrub the files from git history.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "manifest.json"


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/remove_cv.py <id_or_username> [...]")
        return 1

    targets = {arg.strip().lower().lstrip("@") for arg in sys.argv[1:] if arg.strip()}
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    resumes = manifest.get("resumes", [])

    kept = []
    removed = []
    for entry in resumes:
        entry_id = str(entry.get("id", "")).lower()
        entry_id_unpadded = entry_id.lstrip("0") or "0"
        owner = str(entry.get("owner", "")).lower()
        if entry_id in targets or entry_id_unpadded in targets or owner in targets:
            removed.append(entry)
        else:
            kept.append(entry)

    if not removed:
        print(f"No matching CVs found for: {', '.join(sorted(targets))}")
        return 1

    removed_paths = []
    for entry in removed:
        for key in ("raw_file", "text_file"):
            rel = entry.get(key)
            if rel:
                p = ROOT / rel
                removed_paths.append(rel)
                if p.exists():
                    p.unlink()
                    print(f"Deleted: {rel}")
                else:
                    print(f"Already missing: {rel}")

    counts = {}
    level_counts = {}
    track_counts = {}
    for entry in kept:
        fmt = entry["format"]
        counts[fmt] = counts.get(fmt, 0) + 1
        lvl = entry.get("level")
        if lvl:
            level_counts[lvl] = level_counts.get(lvl, 0) + 1
        for tr in entry.get("tracks") or []:
            track_counts[tr] = track_counts.get(tr, 0) + 1

    region_counts = {}
    for entry in kept:
        if entry.get("region"):
            region_counts[entry["region"]] = region_counts.get(entry["region"], 0) + 1

    manifest["total"] = len(kept)
    manifest["counts_by_format"] = counts
    if level_counts:
        manifest["counts_by_level"] = {
            k: level_counts.get(k, 0)
            for k in ["intern", "new_grad", "junior", "mid", "senior", "staff_plus", "manager"]
        }
    if track_counts:
        manifest["counts_by_track"] = dict(sorted(track_counts.items(), key=lambda kv: -kv[1]))
    if region_counts:
        manifest["counts_by_region"] = region_counts
    manifest["resumes"] = kept
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    print(f"\nRemoved {len(removed)} CV(s). Remaining total: {len(kept)}")
    print("\nTo also purge these files from git history (requires git-filter-repo):")
    path_flags = " ".join(f"--path {p}" for p in removed_paths)
    print(f"  git filter-repo --invert-paths {path_flags}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
