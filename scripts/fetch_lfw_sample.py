#!/usr/bin/env python3
"""Fetch a small, reproducible LFW sample for the public demo/fallback path.

LFW (Labeled Faces in the Wild) is the open, off-the-shelf face dataset that
stands in for the facilitator's private photos. This is the
**public path** — no one's private photos ever go through it.

What it does:
  1. Download lfw.tgz once (~170 MB) into data/ (cached; skipped if present).
  2. Extract only a handful of identities who have several photos each, so you
     get both a reference face to `label` and a set of photos to `classify`.
  3. Lay them out under data/lfw_sample/<Person_Name>/*.jpg.

Stdlib only (urllib + tarfile) — no extra dependency for a data download.

Usage:
    python scripts/fetch_lfw_sample.py                 # default: 3 people, >=20 imgs
    python scripts/fetch_lfw_sample.py --people 5 --min-images 15
"""

from __future__ import annotations

import argparse
import tarfile
import urllib.request
from collections import defaultdict
from pathlib import Path

LFW_URL = "https://ndownloader.figshare.com/files/5976015"  # lfw.tgz mirror (figshare)
LFW_URL_FALLBACK = "http://vis-www.cs.umass.edu/lfw/lfw.tgz"  # original host

# Anchor to the repo's data/ regardless of where the script is invoked from
# (scripts/fetch_lfw_sample.py -> repo root is two levels up).
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
ARCHIVE = DATA_DIR / "lfw.tgz"
SAMPLE_DIR = DATA_DIR / "lfw_sample"


def download(url: str, dest: Path) -> None:
    print(f"Downloading {url}\n  -> {dest} (~170 MB, one time)…")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url) as resp, open(dest, "wb") as out:  # noqa: S310
        total = int(resp.headers.get("Content-Length", 0))
        read = 0
        while chunk := resp.read(1 << 20):
            out.write(chunk)
            read += len(chunk)
            if total:
                print(f"\r  {read / 1e6:6.1f} / {total / 1e6:6.1f} MB", end="")
        print()


def ensure_archive() -> None:
    if ARCHIVE.exists() and ARCHIVE.stat().st_size > 100_000_000:
        print(f"Archive already present: {ARCHIVE}")
        return
    try:
        download(LFW_URL, ARCHIVE)
    except Exception as exc:  # noqa: BLE001 — fall back to the original host
        print(f"Primary mirror failed ({exc}); trying {LFW_URL_FALLBACK}")
        download(LFW_URL_FALLBACK, ARCHIVE)


def members_by_person(tar: tarfile.TarFile) -> dict[str, list[tarfile.TarInfo]]:
    people: dict[str, list[tarfile.TarInfo]] = defaultdict(list)
    for member in tar.getmembers():
        if member.isfile() and member.name.lower().endswith(".jpg"):
            # paths look like: lfw/George_W_Bush/George_W_Bush_0001.jpg
            parts = Path(member.name).parts
            if len(parts) >= 2:
                people[parts[-2]].append(member)
    return people


def extract_sample(people: int, min_images: int) -> None:
    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)
    with tarfile.open(ARCHIVE, "r:gz") as tar:
        by_person = members_by_person(tar)
        eligible = sorted(
            ((name, m) for name, m in by_person.items() if len(m) >= min_images),
            key=lambda kv: len(kv[1]),
            reverse=True,
        )
        chosen = eligible[:people]
        if not chosen:
            raise SystemExit(
                f"No identity has >= {min_images} images — lower --min-images."
            )
        for name, members in chosen:
            out_dir = SAMPLE_DIR / name
            out_dir.mkdir(parents=True, exist_ok=True)
            for member in members:
                data = tar.extractfile(member)
                if data is None:
                    continue
                (out_dir / Path(member.name).name).write_bytes(data.read())
            print(f"  {name}: {len(members)} images -> {out_dir}")

    print(
        "\nReady. Try:\n"
        f"  face-labeller scan {SAMPLE_DIR}\n"
        "  # then build `label` / `classify` and point them here."
    )


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--people", type=int, default=3, help="How many identities.")
    ap.add_argument("--min-images", type=int, default=20, help="Min photos per identity.")
    args = ap.parse_args()

    ensure_archive()
    extract_sample(args.people, args.min_images)


if __name__ == "__main__":
    main()
