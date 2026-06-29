# face-labeller

A local, on-device **one-shot face labeller**. Label one true sample of a
person's face, then sort a photo set into "is them" / "is not them" by face
similarity. Everything runs on your machine; no photos leave it.

This is the **Workshop 3 vehicle project**. The point is not computer vision —
the model is off-the-shelf. The point is **building the app well, agentically**:
the loop (plan → act → observe → intervene), reading diffs, owning what ships,
and the reusable patterns you assemble along the way.

It ships as a thin skeleton on purpose. `scan` works today. `label` and
`classify` are **specified but unbuilt** — you build them across the day with
your agent. See [BUILD_PLAN.md](BUILD_PLAN.md).

## Setup (one command)

```bash
./setup.sh
```

Requires [uv](https://docs.astral.sh/uv/). uv fetches Python 3.11, creates the
venv, and installs the face stack (InsightFace + onnxruntime — no dlib, no
compiler needed). First face detection downloads a model pack (~300 MB) once.

> **Windows:** `./setup.sh` needs WSL or Git-Bash. Without either, just run the
> one command it wraps directly: `uv sync`.

## Verify it runs

```bash
uv run face-labeller scan data
```

## Get the public photo set (LFW)

The reproducible/fallback path uses **LFW** (Labeled Faces in the Wild), an open
face dataset that stands in for private photos:

```bash
uv run python scripts/fetch_lfw_sample.py        # ~170 MB, one time
uv run face-labeller scan data/lfw_sample
```

## The commands

| Command | Status | What it does |
|---|---|---|
| `face-labeller scan <folder>` | **works** | List image files (the Act 0 slice). |
| `face-labeller label <image> --name <name>` | build target | Register one reference face. |
| `face-labeller classify <folder> [--threshold T]` | build target | Label every photo against the registered faces. |

## Data & privacy

Nothing under `data/` is committed (`.gitignore`). The **public** path (LFW) is
for demos and reproducibility; any **private** photos you point it at stay on
your laptop and never get uploaded — that substitution is the privacy lesson,
made literal.

## Tests

```bash
uv run pytest -q
```
