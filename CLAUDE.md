# CLAUDE.md — seed

> This is a **deliberately thin** starting point. In Act 0 you make it yours:
> add the conventions, guardrails, and context that make the agent a good
> collaborator on *this* repo. A `CLAUDE.md` you wrote and understand is the
> primary take-home — keep it portable (it works as `AGENTS.md` too).

## What this project is
A local, on-device one-shot face labeller. Off-the-shelf face model; the work is
building the app well. See `BUILD_PLAN.md` for what gets built when.

## How to run things
- Setup: `./setup.sh` (uv-managed; Python 3.11).
- Run the CLI: `uv run face-labeller <command>`.
- Tests: `uv run pytest -q`.

## Conventions
- `src/` layout; the package is `face_labeller`.
- Keep the CV off-the-shelf. Never optimise for model accuracy — that is not the
  point of this project.
- The face stack is imported **lazily** (only in `faces`/`classify`) so `scan`
  stays instant. Keep it that way.

## Posture (the one that matters)
Read every diff before you accept it. Own what ships. If the agent flags
something, ask it to show the evidence, not just the claim.

<!-- Act 0: add your own rules below. What should the agent always do here?
     What should it never do? What context would a new collaborator need? -->
