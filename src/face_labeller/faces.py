"""Face detection + embedding — Act 1 build target (NOT built yet).

This is where the off-the-shelf model lives. The lesson is NOT the model; it is
how you *build around* it — read the diff, hunt the edge cases, own what ships.
Keep the CV off-the-shelf. Never let model accuracy become the point.

Suggested spec to build against (your design may differ — that is the exercise):

    detector() -> a loaded InsightFace FaceAnalysis app (loaded once, reused)
    embed_largest_face(image_path) -> np.ndarray | None
        Detect faces, take the largest (closest to camera), return its
        normalised embedding. Return None when there is NO face — "no face" is
        a real, common case, not an error (an early edge case to surface).

Why lazy: imported only when you actually run detection, so `scan` stays instant
and setup-time import errors never block the Act 0 slice.
"""

from __future__ import annotations

from pathlib import Path


def embed_largest_face(image_path: str | Path):
    """Return the embedding of the largest face in *image_path*, or None.

    Build target — Act 1. Wire up InsightFace here. Decide deliberately:
      - which face when there are several? (largest is one answer, not the only)
      - what does "no face" return, and how does the caller handle it?
      - do you normalise the embedding? (cosine similarity assumes you do)
    """
    raise NotImplementedError(
        "faces.embed_largest_face is an Act 1 build target — see the docstring "
        "and BUILD_PLAN.md. Ask the agent to implement it against this spec, "
        "then read the diff before you accept it."
    )
