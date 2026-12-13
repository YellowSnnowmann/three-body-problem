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

## Work on the hard problem

Start with the open obligations in [LEAF_B.md](LEAF_B.md) and the latest handoff in
[CONTINUE.md](CONTINUE.md). Pick a gap that blocks a parent claim.

1. **Split the gap into lemmas.** Give each lemma an ID, exact hypotheses and conclusion,
   the lemmas it needs, and the step it supplies to the parent. Check that the pieces
   together cover every case of the original claim.
2. **Try cheap agents first.** Give each ready lemma to one agent on a low-cost model for a
   short first pass. Run independent lemmas in parallel. Give each agent its own files in
   `three_bodies/leaves/`. Ask for a proof, a counterexample, or the exact step that blocks it,
   with the arguments tried and any new assumptions or `sorry`s.
3. **Escalate the bottlenecks.** Send stuck lemmas and gaps found in review to a stronger model
   with the exact claim, the first attempt, and the missing step. Use the strongest available
   model for gaps that still block the parent after that pass or need a new proof strategy.
4. **Check each claimed proof or refutation.** Use a different agent to look for missing cases,
   unjustified hypotheses, and gaps between lemmas. Run chemlean and `--sorries` on each new
   proof file. Keep each unproved dependency open and link to it in the leaf index.
5. **Put the proof back together.** Check that each lemma gives the next step what it needs.
   Close a node only when every needed leaf has passed independent review and every dependency
   and join is checked, with no `sorry` or open reduction. Record what closed and what still
   blocks the parent. Run the general theorem's `--sorries` check below.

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
