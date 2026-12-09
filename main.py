#!/usr/bin/env python3
"""Write one commit message to /output/entry.txt.

The entry is a single-line commit message: an AI agent's deadpan
'small refactor' that quietly touched 214 files.
"""

import os
from pathlib import Path

ENTRY = (
    "refactor: rename getUser -> fetchUser across 214 files; "
    "CI failed twice, one test caught it, "
    "reviewer replied 'lgtm' at 2am"
)


def resolve_output_dir() -> Path:
    """Resolve the output directory.

    MAKEFUN_OUTPUT_DIR unset -> ./out (repo root).
    Absolute value -> use as-is.
    Relative value -> resolve from the repo root.
    """
    repo_root = Path(__file__).resolve().parent
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return repo_root / "out"
    candidate = Path(raw)
    if candidate.is_absolute():
        return candidate
    return repo_root / candidate


def main() -> None:
    # Gate: the entry must be 1-140 characters of non-whitespace text.
    assert 1 <= len(ENTRY.strip()) <= 140, "entry violates the 140-char gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
