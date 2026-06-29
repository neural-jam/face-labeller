"""Command-line entrypoint.

    face-labeller scan <folder>                 # works today (Act 0 slice)
    face-labeller label <image> --name <name>   # Act 1 build target
    face-labeller classify <folder> [--threshold T]   # Act 1 build target

Kept on argparse (zero extra deps) so the skeleton stays tiny and readable.
Swapping to Typer/Click is a perfectly good early agentic change if you want it.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__

DEFAULT_STORE = Path("data/faces.json")


def _cmd_scan(args: argparse.Namespace) -> int:
    from .images import find_images

    images = find_images(args.folder)
    for path in images:
        print(path)
    print(f"\n{len(images)} image(s) found under {args.folder}", file=sys.stderr)
    return 0


def _cmd_label(args: argparse.Namespace) -> int:
    from .classify import register

    register(args.name, args.image, args.store)
    print(f"Registered '{args.name}' from {args.image}")
    return 0


def _cmd_classify(args: argparse.Namespace) -> int:
    from .classify import classify_folder

    results = classify_folder(args.folder, args.store, args.threshold)
    for path, label in results:
        print(f"{label}\t{path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="face-labeller",
        description="Local one-shot face labeller (Workshop 3 vehicle).",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_scan = sub.add_parser("scan", help="List image files under a folder (works today).")
    p_scan.add_argument("folder", help="Folder of photos to scan.")
    p_scan.set_defaults(func=_cmd_scan)

    p_label = sub.add_parser("label", help="Register one reference face [Act 1 target].")
    p_label.add_argument("image", help="Path to a single clear photo of the person.")
    p_label.add_argument("--name", required=True, help="Label for this person.")
    p_label.add_argument("--store", type=Path, default=DEFAULT_STORE, help="Face store path.")
    p_label.set_defaults(func=_cmd_label)

    p_clf = sub.add_parser("classify", help="Label a folder against registered faces [Act 1 target].")
    p_clf.add_argument("folder", help="Folder of photos to classify.")
    p_clf.add_argument("--store", type=Path, default=DEFAULT_STORE, help="Face store path.")
    p_clf.add_argument("--threshold", type=float, default=0.5, help="Similarity cutoff (tune it).")
    p_clf.set_defaults(func=_cmd_classify)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except NotImplementedError as exc:
        # A spec'd-but-unbuilt command. Show the spec, not a traceback.
        print(f"\n[not built yet] {exc}\n", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
