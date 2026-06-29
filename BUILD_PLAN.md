# BUILD_PLAN — what gets built, and when

This repo is the **starting line**, not the finished tool. Below is the build
trajectory across the day's four acts. Each act is something you build *with the
agent* — read every diff, own what ships. The facilitator runs this same path on
their photo set; if you have no project of your own, this is yours to build.

> Keep the computer vision off-the-shelf. The lesson is the loop and the
> patterns, never model accuracy.

## Act 0 — Orient & wire up
The skeleton already gives you a runnable slice: `face-labeller scan <folder>`
(see `src/face_labeller/images.py`). 
- Write your first `CLAUDE.md` (a seed is provided — make it yours).
- Ship one small agentic change to `scan` (a count, a `--sort` flag, skip
  unreadable files). Watch the loop happen once, end to end.

## Act 1 — The loop on purpose
Build the heart of the tool against the specs in the stubs:
- `faces.embed_largest_face` (`src/face_labeller/faces.py`) — detect + embed.
- `classify.register` and `classify.classify_folder` (`src/face_labeller/classify.py`).
- The **threshold** is not a constant to guess — you set it by *observing* real
  output and adjusting. plan → act → observe → intervene, with real stakes
  (mislabelling a person is a visible failure).

## Act 2 — The patterns layer
Build the reusable, portable layer on top of the working tool:
- **Spec/test-first + edge-case hunting** — multiple faces, no face, profile /
  occluded faces, the threshold boundary. Surface them in *planning*, where they
  reshape the design (the test seeds in `tests/` show the shape).
- **A skill** you own (start tiny — the one-thing-well constraint is the trick).
- **A reviewer subagent** — dissect a real one, strip it, rebuild a smaller one
  for this domain.
- **MCP + signal-vs-noise tooling** — current docs in context, and what the
  token compressors quietly drop.

## Act 3 — Local & portable
- Run the loop against a **local model** (facilitator demo) — the privacy
  cash-in: code that can't leave the laptop can still run the loop.
- Make the instruction layer **portable** (`AGENTS.md` ↔ `CLAUDE.md`).
- Fill in your **stack-decision worksheet** — pay / local / skip.

## The take-home
Not this tool — the **portable pattern layer** you built on it: a `CLAUDE.md` you
understand, a skill and a subagent you made (not copied), and your stack
decision. Drop them into a different repo next week and the agent is immediately
a useful collaborator. That is the test.
