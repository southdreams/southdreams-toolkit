#!/usr/bin/env python3
"""
====================================================
  DIRTY ROAD DEDUPER v1.0
  by Dirty Road Creations | SouthDreams
  github.com/southdreams
====================================================
  Finds and removes duplicate files in any folder.
  Safe mode ON by default — shows you what it'll
  delete BEFORE it actually deletes anything.
====================================================
"""

import os
import hashlib
import argparse
from pathlib import Path
from collections import defaultdict


# ── STEP 1: HASH A FILE ──────────────────────────────────────────────────────
# A "hash" is like a fingerprint for a file.
# Two files with the exact same fingerprint = exact duplicates.

def get_file_hash(filepath):
    """Read a file and return its unique fingerprint (MD5 hash)."""
    hasher = hashlib.md5()
    try:
        with open(filepath, "rb") as f:
            # Read in chunks so huge files don't crash your RAM
            while chunk := f.read(8192):
                hasher.update(chunk)
        return hasher.hexdigest()
    except (OSError, PermissionError):
        # If we can't read the file, skip it safely
        return None


# ── STEP 2: SCAN A FOLDER ────────────────────────────────────────────────────
# Walk through every file in the target folder (and subfolders if you want).
# Group files by their fingerprint.

def scan_for_duplicates(folder, recursive=True):
    """
    Scan a folder and return a dict where:
    - Key   = file fingerprint (hash)
    - Value = list of file paths that share that fingerprint
    """
    hash_map = defaultdict(list)
    folder_path = Path(folder)

    if not folder_path.exists():
        print(f"  [ERROR] Folder not found: {folder}")
        return {}

    print(f"\n  Scanning: {folder_path.resolve()}")
    print("  Please wait...\n")

    # Walk the folder
    if recursive:
        all_files = [f for f in folder_path.rglob("*") if f.is_file()]
    else:
        all_files = [f for f in folder_path.glob("*") if f.is_file()]

    total = len(all_files)
    print(f"  Found {total} file(s) total. Fingerprinting them now...")

    for i, filepath in enumerate(all_files, 1):
        print(f"  [{i}/{total}] {filepath.name}", end="\r")
        file_hash = get_file_hash(filepath)
        if file_hash:
            hash_map[file_hash].append(filepath)

    print("\n")  # Clean up the carriage return line

    # Only return groups that have MORE than one file (those are the duplicates)
    duplicates = {h: paths for h, paths in hash_map.items() if len(paths) > 1}
    return duplicates


# ── STEP 3: REPORT THE FINDINGS ──────────────────────────────────────────────

def print_report(duplicates):
    """Print a clean report of all duplicate groups found."""
    if not duplicates:
        print("  ✅  No duplicates found. Your folder is clean!")
        return

    total_groups = len(duplicates)
    total_dupes  = sum(len(paths) - 1 for paths in duplicates.values())

    print(f"  ⚠️   Found {total_groups} group(s) of duplicates.")
    print(f"  ⚠️   That's {total_dupes} extra file(s) taking up space.\n")
    print("  " + "─" * 50)

    for i, (file_hash, paths) in enumerate(duplicates.items(), 1):
        print(f"\n  GROUP {i}  (fingerprint: {file_hash[:10]}...)")
        print(f"  KEEP  →  {paths[0]}")
        for dupe in paths[1:]:
            print(f"  DELETE → {dupe}")

    print("\n  " + "─" * 50)


# ── STEP 4: DELETE THE DUPLICATES ────────────────────────────────────────────

def delete_duplicates(duplicates, dry_run=True):
    """
    Delete the duplicate files.
    
    dry_run=True  → SAFE MODE: just SHOWS what would be deleted (default)
    dry_run=False → LIVE MODE: actually deletes the files
    """
    if not duplicates:
        return

    if dry_run:
        print("\n  🛡️  SAFE MODE is ON. Nothing was deleted.")
        print("  Run with --confirm to actually delete duplicates.\n")
        return

    deleted_count = 0
    freed_bytes   = 0

    print("\n  🔥  LIVE MODE — Deleting duplicates now...\n")

    for file_hash, paths in duplicates.items():
        # Always keep the FIRST file, delete the rest
        for dupe in paths[1:]:
            try:
                size = dupe.stat().st_size
                dupe.unlink()  # This is the actual delete
                freed_bytes += size
                deleted_count += 1
                print(f"  DELETED: {dupe}")
            except (OSError, PermissionError) as e:
                print(f"  SKIPPED (permission error): {dupe} — {e}")

    freed_mb = freed_bytes / (1024 * 1024)
    print(f"\n  ✅  Done! Deleted {deleted_count} file(s).")
    print(f"  💾  Freed up {freed_mb:.2f} MB of space.\n")


# ── MAIN: TIE IT ALL TOGETHER ────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Dirty Road Deduper — Find and remove duplicate files.",
        formatter_class=argparse.RawTextHelpFormatter
    )

    parser.add_argument(
        "folder",
        help="Path to the folder you want to scan.\nExample: python deduper.py /home/user/Downloads"
    )
    parser.add_argument(
        "--confirm",
        action="store_true",
        help="Actually DELETE the duplicates.\nWithout this flag, the script runs in safe preview mode."
    )
    parser.add_argument(
        "--no-recursive",
        action="store_true",
        help="Only scan the top folder. Don't go into subfolders."
    )

    args = parser.parse_args()

    # Banner
    print("""
====================================================
  DIRTY ROAD DEDUPER v1.0
  by Dirty Road Creations | SouthDreams
  github.com/southdreams
====================================================
    """)

    recursive = not args.no_recursive
    dry_run   = not args.confirm

    # Run the scan
    duplicates = scan_for_duplicates(args.folder, recursive=recursive)

    # Print the report
    print_report(duplicates)

    # Delete (or preview)
    delete_duplicates(duplicates, dry_run=dry_run)


if __name__ == "__main__":
    main()
