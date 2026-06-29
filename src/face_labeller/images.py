"""Image discovery and IO — the Act 0 thin slice.

This module works today. It is the surface for the very first agentic change:
a small, safe, obviously-incomplete starting point you can ask the agent to
extend (sort the listing, add a count, skip unreadable files, ...).
"""

from __future__ import annotations

from pathlib import Path

# Lower-cased suffixes we treat as photos. Intentionally small — extending this
# (HEIC from phones, for example) is a fine first agentic task.
IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def find_images(folder: str | Path) -> list[Path]:
    """Return every image file under *folder*, recursively, sorted by path.

    Raises FileNotFoundError if the folder does not exist — a clear failure is
    better than a silent empty list (the ownership posture, in miniature).
    """
    root = Path(folder)
    if not root.exists():
        raise FileNotFoundError(f"No such folder: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Not a folder: {root}")

    return sorted(
        p
        for p in root.rglob("*")
        if p.is_file() and p.suffix.lower() in IMAGE_SUFFIXES
    )
