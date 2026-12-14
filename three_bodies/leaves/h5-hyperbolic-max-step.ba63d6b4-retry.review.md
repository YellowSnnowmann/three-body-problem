# Independent review: h5 retry at chemlean ba63d6b4

**Candidate: false.** The retry remains blocked and is not strict. No `sorry` was removed. The
reported counts and certificate recheck reproduce exactly at chemlean
`ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`).

## Scope and claims checked

The target is still the universal claim `ln(1+x) >= x/2` for every `x` in `(0,1]`, together with
the exact step-size consequence

`L = ceil(ln(r0/mu)/ln(1+gamma/2)) <= 4 ln(r0/mu)/gamma + 1`.

The four open steps remain `induction_closed_forward_for_unstable_type`,
`ln_one_plus_x_at_least_half_x`, `exact_return_map_has_the_row_form` (J1), and
`traverse_stays_in_the_neighbourhood` (J2). The induction stays out of this retry's scope; J1 and
J2 stay open dynamical joins. The single-point `encloses` result is only an example and does not
discharge the universal log claim.

There is no diff in `h5-hyperbolic-max-step.chem.py`. Thus no hypothesis, conclusion, example, or
case changed. The `.md` diff is only the added retry section. The retry record keeps blocked,
scoped-only status and does not promote a partial probe or a conditional algebra proof to strict.

At `ba63d6b4`, `docs/specs/exp-log.md` lists the one-sided `log P <= P - 1`, exp/log inverses and
monotonicity, but no companion lower bound `log P >= 1 - 1/P`, no product or reciprocal log law,
and no rule that introduces a fresh atom for a comparison with `log 1 = 0`. This supports the
named blocker: the rational step-size algebra needs both `log(1+gamma/2) >= gamma/4` and
`log(r0/mu) >= 0`, and neither is certified here. The required companion lower bound remains a
follow-up chemlean PR with checker support, tests and an ADR, not a proof added to this leaf.

## Fresh checks at the pinned revision

The editable checkout had advanced to `50ac9f02` by review time. To avoid attributing newer code
to this retry, I extracted commit `ba63d6b4` to `/tmp/chemlean-ba63-h5-review` and ran the target
from the worktree with `PYTHONPATH=/tmp/chemlean-ba63-h5-review/src uv run python -m chemlean`.
The imported module was `/tmp/chemlean-ba63-h5-review/src/chemlean/__init__.py`.

```text
$ ... -m chemlean three_bodies/leaves/h5-hyperbolic-max-step.chem.py
three_bodies/leaves/h5-hyperbolic-max-step.chem.py: not finished (11 theorems; resting 4 on sorry, 7 on assumptions)

$ ... -m chemlean --sorries three_bodies/leaves/h5-hyperbolic-max-step.chem.py
three_bodies/leaves/h5-hyperbolic-max-step.chem.py: not finished (11 theorems; resting 4 on sorry, 7 on assumptions)
  three_bodies/leaves/h5-hyperbolic-max-step.chem.py:94: theorem 'induction_closed_forward_for_unstable_type'
    to show: induction on the segment, shown by hand in h5-hyperbolic-max-step.md section 4
  three_bodies/leaves/h5-hyperbolic-max-step.chem.py:100: theorem 'ln_one_plus_x_at_least_half_x'
    to show: elementary calculus, concavity of ln, used only to turn the node count into 4 ln(r0/mu)/g
  three_bodies/leaves/h5-hyperbolic-max-step.chem.py:106: theorem 'exact_return_map_has_the_row_form'
    to show: dynamical input of note 184 section 3 and 5: derivative bounds of the return map, persistence of z_*(t); no machine check
  three_bodies/leaves/h5-hyperbolic-max-step.chem.py:112: theorem 'traverse_stays_in_the_neighbourhood'
    to show: H3 (notes 184 section 2): a long safe crossing is forced into the local neighbourhood

$ ... -m chemlean --proofs /tmp/h5-hyperbolic-max-step-ba63-review-proofs.json three_bodies/leaves/h5-hyperbolic-max-step.chem.py
three_bodies/leaves/h5-hyperbolic-max-step.chem.py: not finished (11 theorems; resting 4 on sorry, 7 on assumptions)
/tmp/h5-hyperbolic-max-step-ba63-review-proofs.json: ok (7 theorems about every case, checked again)
```

## Certificate inspection

`/tmp/h5-hyperbolic-max-step-ba63-review-proofs.json` has format 1, seven theorem entries and nine
proved statements. The entries are exactly the two a-priori row bounds, unstable forward growth
(two statements), comparability of consecutive maxima, stable backward growth, no-reversal (two
statements), and node-count algebra. Every statement uses only rule `numbers`; there are no exp/log,
flow, induction, or dynamical certificates.

Every ordinary unknown atom name in the certificates matches the plain-name pattern
`[A-Za-z_][A-Za-z_0-9]*`. The node-count certificate also contains the expected derived inverse
atom, not a disguised claim or hand join. The givens and conclusions are the rational inequalities
written in the source. No hand/read join, log fact, source assertion, or example-only enclosure is
embedded in any newly claimed strict obligation. Indeed, the retry adds no strict obligation at
all: the seven pre-existing conditional scalar checks recheck, while the four named open steps are
unchanged.

## Verdict and remaining blockers

The author's `candidate: false` and blocked status are correct. This is useful negative evidence
about `ba63d6b4`, not a strict closure. The blockers are the universal J3 log inequality and its
nonnegativity companion for `r0/mu`, plus the unchanged sequence induction, J1 and J2. Candidate
status remains pending the follow-up chemlean PR and subsequent proof of the full scoped claim.
