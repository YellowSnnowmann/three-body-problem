# h11-diameter-from-spin retry at chemlean ba63d6b4

Date: 2026-12-14. Branch `h-polar-leaves`. Editable chemlean is the main
checkout at commit `ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (the merge of
PR #129, vectors and matrices). No chemlean file, count, parent or config was
changed.

Feature used: vectors (ADR 42, `docs/specs/vectors.md`) and the first-hit rule
`hits` (ADR 41, `docs/specs/first-hits.md`). Also read: `docs/specs/language.md`
and `docs/specs/exp-log.md` (ADR 36).

## What changed in the target

The old `vector_and_dynamical_joins` theorem held three bare sorries J1, J2, J3.
It was split, and the parts that vectors can check are now theorems:

* J2, cross-product norm bounds:
  `inner_spin_is_bounded_by_the_norms` (|q x u| <= |q||u|) and
  `outer_spin_is_bounded_by_the_norms` (|Y x V| <= |Y||V|).
  Both are Lagrange's identity plus `dot^2 >= 0`, written with `cross`,
  `norm_squared` and `sqrt`.
* J2, pair-centre convexity:
  `pair_centre_lies_inside_the_diameter` shows
  |x3 - (alpha x1 + beta x2)|^2 <= D^2 from |x3-x1|, |x3-x2| <= D,
  alpha, beta >= 0, alpha + beta = 1; `a_bounded_square_gives_a_bounded_length`
  turns R^2 <= D^2 with R, D >= 0 into R <= D.
* J3, triangle inequality: `gaps_obey_the_triangle_inequality` shows
  |a+b| <= |a|+|b| for the gap vectors, which is the triangle inequality among
  the three gaps. `two_small_gaps_cap_the_diameter` stays as it was.

The whole J2 sorry is discharged: every bound it named is now proved. The J3
sorry is narrowed to the continuity and interval-crossing part, which is not
proved, so it stays.

No hypothesis or conclusion was weakened, widened, dropped, or replaced by an
example. The old theorems are unchanged.

## Actual command outputs

From `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
$ uv run chemlean three_bodies/leaves/h11-diameter-from-spin.chem.py
three_bodies/leaves/h11-diameter-from-spin.chem.py: not finished (13 theorems; resting 3 on sorry, 8 on assumptions)
```

```
$ uv run chemlean --sorries three_bodies/leaves/h11-diameter-from-spin.chem.py
three_bodies/leaves/h11-diameter-from-spin.chem.py: not finished (13 theorems; resting 3 on sorry, 8 on assumptions)
  three_bodies/leaves/h11-diameter-from-spin.chem.py:142: theorem 'jacobi_energy_and_spin_are_the_notes'
    to show: J1: E and L of notes 95/183 are total energy and spin over mu12, weights 1, m3/m2, m3/m1; the mass ratios are positive proper fractions that no whole-number `given` case can witness, and the velocity and spin transformation is a source join
    waiting for it: theorem 'h11_chain'
  three_bodies/leaves/h11-diameter-from-spin.chem.py:154: theorem 'nearest_pair_tie_is_an_interval_crossing'
    to show: J3: gaps are continuous in time and the sets with a unique nearest pair are open, so a tie of nearest gaps is an interval-crossing; `hits` only shows a first zero of a level rising at a fixed positive rate and cannot show that a continuous gap difference that is nonzero at one time stays nonzero on the connected prefix
    waiting for it: theorem 'h11_chain'
```

```
$ uv run chemlean --proofs /tmp/h11-diameter-from-spin-ba63-proofs.json three_bodies/leaves/h11-diameter-from-spin.chem.py
three_bodies/leaves/h11-diameter-from-spin.chem.py: not finished (13 theorems; resting 3 on sorry, 8 on assumptions)
/tmp/h11-diameter-from-spin-ba63-proofs.json: ok (10 theorems about every case, checked again)
```

The certificate file is 32157 bytes. "resting 3 on sorry" counts the two
sorry-bearing theorems and the theorem that calls them; `--sorries` lists the
two actual sorry steps.

`ruff check` on this file reports 11 findings, all on the unchanged theorem
lines that were already there at HEAD (the same file at HEAD reports 13). The
new vector theorems add none.

## Remaining blockers, stated exactly

* J1 (source join). The energy and spin of note 95 are those over the reduced
  mass mu12, with weights 1, m3/m2, m3/m1. Two things are outside the prover
  here. (a) The weight algebra defines alpha = m1/(m1+m2) and beta =
  m2/(m1+m2), which lie strictly between 0 and 1. Every chemlean `given` has to
  name a whole-number case, and no whole-number assignment meets
  alpha(m1+m2) = m1 with positive masses, so the defining equations cannot be
  given. (b) Agreeing the note's E and L with the physical total energy and
  spin needs the velocity and spin transform between body and Jacobi
  coordinates, which is a source join. Neither is a polynomial identity in the
  declared variables.
* J3 (analytic join). The gaps are continuous in time, so the sets with a
  unique nearest pair are open and their union over a connected prefix is the
  prefix. No chemlean rule says that a continuous function which is nonzero at
  one time stays nonzero on a connected interval. `hits` proves the opposite
  direction: the existence of a first zero of a level that rises at a fixed
  positive rate. The triangle inequality half of J3 is proved; the continuity
  and interval-crossing half is not.

## Status

The J2 theorems (four) and the J3 triangle theorem pass `--proofs` and the
second checker at chemlean ba63d6b4. They are **CANDIDATE STRICT**, pending the
chemlean follow-up PR and independent review, and are not promoted here.

The leaf h11 itself is **not strict**: two named sorries remain, J1 and the
continuity/interval-crossing half of J3. No strict count, parent, or registry
is changed.
