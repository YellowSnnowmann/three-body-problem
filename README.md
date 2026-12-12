# The three-body problem

Three bodies start from an exactly known state. What becomes of them? This repository tries to
answer that for any start, and to prove that each answer is right. It is open research.

It is written in [chemlean](https://github.com/tinyhumansai/litmas), a language embedded in Python
with its own prover, which this repository uses as a library. All the work is in
[`three_bodies/`](three_bodies/README.md); start with its README.

## Where it stands

To take the work up, read [`STATUS.md`](STATUS.md).

`three_bodies/general_theorem.chem.py` says when the question has an answer that holds for ever. It
rests on one step that is not shown, and it is open:

| Step | What it is |
| --- | --- |
| Energy of 0 or below: do the three stay together for ever? | **Open.** Nobody knows. |

Many theorems are joined by reading, not by the prover. Each file lists where. No outside expert
has reviewed the mathematics.

## Set up

It needs [uv](https://docs.astral.sh/uv/) and a checkout of chemlean's `main` beside this one, at
`../chemlean`. `pyproject.toml` installs it from there, editable, so a change to the prover is seen
here at once. A new rule of proof goes to chemlean as a pull request.

```sh
uv sync
uv run chemlean --sorries three_bodies/general_theorem.chem.py   # the steps that are not shown
uv run chemlean three_bodies/fact_zero_push.chem.py               # check one file
uv run pytest                                                      # the tests
uv run ruff check . && uv run ruff format --check .
```

## Where it came from

`three_bodies/` was `examples/three_bodies/` of chemlean, at commit `0d5b8e8c` of the branch
`three-body-proof` (draft pull request tinyhumansai/litmas#88). Its history is there.
