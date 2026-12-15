#!/usr/bin/env python3
"""Emit one legally-obliged 5 A.M. wake-up text."""

import os
import shutil
import sys
import tempfile
from pathlib import Path

WAKE_TEXT = (
    "Morning! It's 5 A.M. — your bed filed a restraining order, so "
    "legally I have to keep texting until you stand up."
)
MAX_CHARS = 140


def check_gate(text):
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise ValueError("entry must be 1-140 non-whitespace characters")
    if "\n" in text or not text.endswith("."):
        raise ValueError("entry must be one line ending with a period")


def empty_folder(folder):
    # Clear the contents only; the folder itself may be a grader mount.
    for child in folder.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def write_entry(out_dir, text):
    """Stage inside the output folder, then rename into place atomically."""
    fd, staging = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
        os.chmod(staging, 0o644)
        os.replace(staging, out_dir / "entry.txt")
    except BaseException:
        if os.path.exists(staging):
            os.unlink(staging)
        raise


def main():
    check_gate(WAKE_TEXT)
    out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    empty_folder(out_dir)
    write_entry(out_dir, WAKE_TEXT)


if __name__ == "__main__":
    main()
