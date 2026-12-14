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

## The sorry tree

The proof tree of [LEAF_B.md](LEAF_B.md) is written out in
[`three_bodies/tree/`](three_bodies/tree/). `what_is_left_is_open` in the general theorem calls
its root, `node_d`. So the `sorry`s that `--sorries` lists for the general theorem are the open
work, and nothing else is.

- **Every open step is a named `sorry` in a leaf.** A leaf is a `leaf_<id>` theorem in the tree.
  It either calls the theorems of its program in `three_bodies/leaves/`, so that the program's own
  named `sorry`s show, or it returns one `sorry("<leaf id>: <exact open statement>")`. An open
  input that a program only takes as given is an open step too: name it in such a `sorry` leaf.
- **A node is a theorem built from its children.** A `node_<id>` theorem returns
  `child_a() and child_b() ...`, and nothing else. Its docstring states the node's exact claim,
  and, under "joined by reading", the hand step from its children to it.
- **Never put a `sorry` in a node.** A test checks this.
- **`--sorries` on the general theorem is the list of open work.** To read it by node, run
  `uv run python three_bodies/tree/frontier.py` (add `--list` for each step, or `--node S2`).
- **To split a leaf,** replace its `sorry` with a node that calls new leaves. The new leaves
  together must cover every case of the old `sorry`. Never replace it with a few cases.
- **To close a leaf,** make its theorem prove with no `sorry`. Do not delete a `sorry`, or drop a
  call to a leaf, to make the list shorter.
- **A node is closed** when `--sorries` lists nothing under it, and its joins by reading, and
  those of every leaf under it, are checked by an independent reader.
- **If you rename or remove a theorem that the tree calls,** update the tree in the same change.
  The general theorem will not load otherwise.
- The old rules still hold. Do not weaken a claim, widen a bound or drop a case to make a proof
  pass. Do not trust the prover.

## Work on the hard problem

Start with the open leaves that `three_bodies/tree/frontier.py` prints, the obligations in
[LEAF_B.md](LEAF_B.md), and the latest handoff in [CONTINUE.md](CONTINUE.md). Pick a gap that
blocks a parent claim.

- **Check what the gap is equivalent to before splitting it.** Compare its exact hypotheses and
  conclusion with the parent and with named open problems. Record the comparison. If it is
  equivalent to a known open problem, stop that attack and report the equivalence instead of
  spending an agent round on smaller restatements.
- **Budget every workflow.** Before launch, state its target parent, maximum total agents,
  concurrency, and cost or token budget. Keep independent reviews inside that budget. Stop at the
  limit and report the exact remaining obstruction; do not start another round merely to spend
  the rest.
- **Measure mathematical progress by parents and core claims.** Report closed parent nodes and
  progress on exact-rational boundedness, oscillation, and parabolic escape. New micro-leaves,
  theorem counts, and certificate counts describe coverage, not progress toward closing a parent.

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
   proof file. Keep each unproved dependency open as a named `sorry`, and wire the new lemmas
   into the tree: the leaf they split becomes a node that calls them.
5. **Put the proof back together.** Check that each lemma gives the next step what it needs.
   Close a node only when every needed leaf has passed independent review and every dependency
   and join is checked, with no `sorry` or open reduction. Record what closed and what still
   blocks the parent. Run the general theorem's `--sorries` check below.

## Checks

```sh
uv run ruff check . && uv run ruff format --check .
uv run pytest
uv run chemlean --sorries three_bodies/general_theorem.chem.py
uv run python three_bodies/tree/frontier.py
```

The `--sorries` run checks every leaf program that the tree calls. It takes some minutes.

## Git

- Work on a branch, never on `main`. Open pull requests ready for review.
- Never squash commits. Commit subjects are short and imperative.
- Plain words and short sentences in docs. Markdown files stay at 500 lines or fewer.
