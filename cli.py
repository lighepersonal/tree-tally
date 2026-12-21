"""Standalone CLI for tree-tally."""

import argparse
from pathlib import Path
from collections import Counter
import os
import stat


def raise_walk_error(exc):
    raise exc


def run(args) -> int:
    if not args.directory.is_dir() or args.directory.is_symlink():
        raise ValueError("expected a real directory")
    sizes, counts = Counter(), Counter()
    for folder, _, files in os.walk(args.directory, onerror=raise_walk_error):
        for filename in files:
            path = Path(folder, filename)
            info = path.lstat()
            if stat.S_ISREG(info.st_mode):
                suffix = path.suffix.casefold() or "(none)"
                counts[suffix] += 1
                sizes[suffix] += info.st_size
    for suffix in sorted(counts, key=lambda key: (-sizes[key], key)):
        print(f"{suffix} {counts[suffix]} files {sizes[suffix]} bytes")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description='Summarize file counts and byte totals by extension.')
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    try:
        return run(args)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{parser.prog}: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
