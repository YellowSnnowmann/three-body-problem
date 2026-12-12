# Working here

This file is the guide for humans and coding agents. `CLAUDE.md` is a symlink to it.

**What this is.** Research on the three-body problem, in chemlean programs (`*.chem.py`) and plain
Python scripts that run them, all in `three_bodies/`. chemlean is a library here: its source is
the editable checkout that `pyproject.toml` names. Read its `docs/specs/language.md` before using
a word of the language.

## Rules

- **Proofs stay in Python,** with chemlean's own prover. No Lean.
- **Do not trust the prover.** A new rule of proof belongs in chemlean, with its part in
  `certificates.py`, its tests, and an ADR, and goes there as a pull request. Never make the
  checker laxer so that a proof passes.
- **Never bend a claim until it passes.** Do not weaken a theorem, widen a bound, or drop a case
  because it is false. Find out what is wrong.
- **`sorry` marks a step that is not shown,** and names what it stands for. Never replace one with
  a few cases if it stands for every case. Run `--sorries` on `general_theorem.chem.py` after a
  change, and say what it lists.
- **Say what is joined by reading.** Each file lists, at its top, the joins that no program checks.
- **Name sources, and say if they were read.** A paper that was only quoted is marked so, and
  nothing rests on it.
- A float run is a guess and not a proof. Say which a number is.

## Checks

```sh
uv run ruff check . && uv run ruff format --check .
uv run pytest
uv run chemlean --sorries three_bodies/general_theorem.chem.py
```

## Git

- Work on a branch, never on `main`. Open pull requests ready for review.
- Never squash commits. Commit subjects are short and imperative.
- Plain words and short sentences in docs. Markdown files stay at 500 lines or fewer.
