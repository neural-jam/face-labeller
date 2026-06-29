"""One-shot labelling: register one face, classify the rest — Act 1 build target.

The whole tool in one sentence: label ONE true sample of a person's face, then
sort a photo set into "is them" / "is not them" by embedding similarity against
a threshold. Fully on-device.

Build targets (Act 1, against the loop plan → act → observe → intervene):

    register(name, reference_image, store_path)
        Embed the reference face, save it under `name` in a small on-disk store
        (a JSON of name -> embedding is plenty; keep it inspectable).

    classify_folder(folder, store_path, threshold)
        For every image: embed the largest face, compare (cosine similarity) to
        each registered face, and label it with the best match ABOVE threshold —
        otherwise "unknown". Return the per-image results.

The threshold is the heart of the exercise. It is not a constant to guess; it is
a decision you make by observing real output and adjusting — the core loop with
real stakes (mislabelling a person is a visible failure).
"""

from __future__ import annotations

from pathlib import Path


def register(name: str, reference_image: str | Path, store_path: str | Path) -> None:
    """Register one reference face under *name*. Act 1 build target."""
    raise NotImplementedError(
        "classify.register is an Act 1 build target — see the docstring and "
        "BUILD_PLAN.md."
    )


def classify_folder(
    folder: str | Path,
    store_path: str | Path,
    threshold: float = 0.5,
):
    """Label every photo in *folder* against the registered faces. Act 1 target."""
    raise NotImplementedError(
        "classify.classify_folder is an Act 1 build target — see the docstring "
        "and BUILD_PLAN.md."
    )
