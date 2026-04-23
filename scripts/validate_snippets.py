#!/usr/bin/env python3
"""Validate `.codesnippet` plist files in this repository."""

from __future__ import annotations

import argparse
import glob
import plistlib
import sys
from collections import Counter
from pathlib import Path


REQUIRED_KEYS = {
    "IDECodeSnippetTitle",
    "IDECodeSnippetCompletionPrefix",
    "IDECodeSnippetContents",
    "IDECodeSnippetLanguage",
}


def validate_snippet(path: Path) -> tuple[bool, list[str], str]:
    try:
        with path.open("rb") as file:
            data = plistlib.load(file)
    except Exception as exc:  # pragma: no cover - defensive parsing guard
        return False, [f"failed to parse plist ({exc})"], "<invalid>"

    missing = sorted(REQUIRED_KEYS - set(data.keys()))
    language = data.get("IDECodeSnippetLanguage", "<missing>")
    if missing:
        return False, [f"missing keys: {', '.join(missing)}"], language
    return True, [], language


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate Xcode .codesnippet files in a directory."
    )
    parser.add_argument(
        "--directory",
        default=".",
        help="Directory containing .codesnippet files (default: current directory).",
    )
    args = parser.parse_args()

    pattern = str(Path(args.directory) / "*.codesnippet")
    files = sorted(glob.glob(pattern))
    if not files:
        print(f"No .codesnippet files found under {Path(args.directory).resolve()}")
        return 1

    errors: list[tuple[str, list[str]]] = []
    language_counts: Counter[str] = Counter()

    for file_name in files:
        path = Path(file_name)
        valid, messages, language = validate_snippet(path)
        language_counts[language] += 1
        if not valid:
            errors.append((path.name, messages))

    print(f"Validated files: {len(files)}")
    print("Languages:")
    for language, count in sorted(language_counts.items()):
        print(f"  - {language}: {count}")

    if errors:
        print("\nValidation failures:")
        for file_name, messages in errors:
            for message in messages:
                print(f"  - {file_name}: {message}")
        return 1

    print("\nValidation result: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
