# CodeSnippets
给点动力,我能再进步一点

## What this repository contains

This repository is a collection of Xcode `.codesnippet` files (Objective-C / Objective-C++ / generic snippets). It does not contain a standalone app target (`.xcodeproj`/`.xcworkspace`) to build or run directly.

## Development environment setup

### 1) Required tooling

- Python 3 (used for local validation)
- `xmllint` (optional, for XML syntax checks)
- Xcode (for actually using snippets inside Xcode on macOS)

### 2) Validate snippet files locally

From the repository root:

- `python3 scripts/validate_snippets.py`

Expected output ends with:

- `Validation result: PASS`

### 3) Install snippets into Xcode (macOS)

Copy all `.codesnippet` files into:

- `~/Library/Developer/Xcode/UserData/CodeSnippets/`

Then restart Xcode (or re-open the code editor area) to load snippets.
