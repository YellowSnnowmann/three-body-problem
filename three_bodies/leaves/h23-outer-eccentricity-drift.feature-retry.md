# h23-outer-eccentricity-drift: feature retry with `geometric_sum` and `power_series_tail`

Date: 2026-12-14. Worktree `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.
Editable chemlean resolves to `/home/ubuntu/work/chemlean/src/chemlean`, checkout
`6f04e153299ade20f6e562c101820d66d7e436f7` (short `6f04e153`).

## Outcome

**Blocked.** No `sorry` was removed. The two sorries in
[`h23-outer-eccentricity-drift.chem.py`](h23-outer-eccentricity-drift.chem.py) are not
series-sum or series-tail claims. They are the leaf's named remainder estimates J3 and J5,
which the leaf's own markdown (section 5 and section 7) and the mechanical ledger
[`m1-extract-h23-outer-eccentricity-drift.md`](m1-extract-h23-outer-eccentricity-drift.md)
(D02, D04, D15) record as external analysis: multipole and Cauchy estimates, exact ellipse
moments, circuit means, and Taylor's formula.

`geometric_sum` and `power_series_tail` both call `repeats` and have no rule of their own
([ADR 44](/home/ubuntu/work/chemlean/docs/adr/0044-bounds-for-sums-of-any-length.md),
[series spec](/home/ubuntu/work/chemlean/docs/specs/series.md)). Each keeps claims about the
state after any number of steps. The words make their own unknowns
(`geometric_sum_so_far`, `geometric_next_term`, `series_tail`, `series_tail_bound`, ...).
Those unknowns cannot be named, so neither word can state a bound on the leaf's named error
terms, nor hand such a bound to `show` or `joined`. A probe in `/tmp/h23probe/probe.chem.py`
compiled both a `power_series_tail` theorem and a theorem that names it, but the second theorem
has nothing from the word to consume.

The feature therefore cannot carry either sorry. The checks below are the unmodified file.

## Exact sorries left open

Run 2 lists them at lines 209 and 218:

- `the_remainders_and_the_exhaustion_of_p4_terms` (line 209): "bounds: K nu relative
  corrections from inner `|b| = O(p^2)`, `c = O(p)`, octupole (relative `p^4`), and the
  dependence on `Q, H` inside a circuit; hand join J3".
- `the_p2_relative_corrections_to_dC_are_frozen_constants_up_to_p4_variation` (line 218):
  "J5: each relative-`p^2` factor in (3) (`C/(rho H)`, `a^2 l^2`, `p^2 Q`) is its circuit mean
  plus a relative-`p^4` variation (order `p^7` in `dC/dtheta`, the order of `T`, kept in (3));
  what remains after that must be `O(p^8)` in `dC/dtheta`".

## Exact commands and outputs

All ran from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves` on the unmodified
file. Byte hashes: chem `520484e379c87b74b99959df30a0f07f70de3810`, markdown
`9b53d64f326b5ffaf0e12cd0311525ecff014735`.

```text
$ uv run chemlean three_bodies/leaves/h23-outer-eccentricity-drift.chem.py
three_bodies/leaves/h23-outer-eccentricity-drift.chem.py: not finished (7 theorems; resting 2 on sorry, 1 on assumptions)
exit 0

$ uv run chemlean --sorries three_bodies/leaves/h23-outer-eccentricity-drift.chem.py
three_bodies/leaves/h23-outer-eccentricity-drift.chem.py: not finished (7 theorems; resting 2 on sorry, 1 on assumptions)
  three_bodies/leaves/h23-outer-eccentricity-drift.chem.py:209: theorem 'the_remainders_and_the_exhaustion_of_p4_terms'
    to show: bounds: K nu relative corrections from inner |b| = O(p^2), c = O(p), octupole (relative p^4), and the dependence on Q, H inside a circuit; hand join J3
  three_bodies/leaves/h23-outer-eccentricity-drift.chem.py:218: theorem 'the_p2_relative_corrections_to_dC_are_frozen_constants_up_to_p4_variation'
    to show: J5: each relative-p^2 factor in (3) (C/(rho H), a^2 l^2, p^2 Q) is its circuit mean plus a relative-p^4 variation (order p^7 in dC/dtheta, the order of T, kept in (3)); what remains after that must be O(p^8) in dC/dtheta
exit 0

$ uv run chemlean --proofs /tmp/h23-outer-eccentricity-drift-feature-proofs.json three_bodies/leaves/h23-outer-eccentricity-drift.chem.py
three_bodies/leaves/h23-outer-eccentricity-drift.chem.py: not finished (7 theorems; resting 2 on sorry, 1 on assumptions)
/tmp/h23-outer-eccentricity-drift-feature-proofs.json: ok (2 theorems about every case, checked again)
exit 0
```

The proofs file holds only the two `numbers`-rule theorems,
`the_spin_torque_gives_dC_and_dlogH_with_the_stated_constants` and
`the_ring_moment_of_two_masses_is_nu_a_squared`. The other finished theorems prove their
polynomial identities by exact Python arithmetic in the program, not by a chemlean proof rule.
None touches either sorry.

## Why the feature does not reach these sorries

### R1 (J3), `the_remainders_and_the_exhaustion_of_p4_terms`

The claim is a uniform bound on named error terms of `d(X, Y1)/dtheta` and `dC/dtheta` on the
compact band. Its content is the size of each neglected term, not a sum of terms:

- inner `|b| = O(p^2)` changes the quadrupole by relative `O(p^4)` (the trace and traceless
  parts come from the exact ellipse moments; the linear term in `b` vanishes);
- tilt `c = O(p)` gives an in-plane correction `O(c^2)`, with the linear part along `m` only;
- octupole and hexadecapole relative `O(p^4)`, and no other `p^4` term acts in a circuit;
- changes of `Q, H` inside a circuit are relative `O(p^4)`.

The missing mathematics is the multipole expansion of the pair potential with explicit
coefficient bounds `c_n`, the Cauchy estimate for harmonic functions to bound `|grad w|`, the
exact ellipse averages, and uniform constants on the band. These are the hand joins S1 to S3
and B1 to B5 of [`r2-g5-xy-drift-remainder.md`](r2-g5-xy-drift-remainder.md) section 6, not a
finite sum.

The only sum here is the `n >= 3` multipole tail. Even that cannot use the new word as the
leaf needs. `power_series_tail` would bound a tail after any number of terms, but it makes its
own `series_tail` and `series_tail_bound` unknowns, which the program cannot name. The bound
cannot be attached to the named error `E` or used by `show`. The word shows a `repeats` claim,
not an inequality about a named number (series spec, "What it does not do"; ADR 44, "What we
decided against"). Adding the size hypotheses `|b| <= B p^2`, `|c| <= C p`, and so on as
givens would assume the conclusion, which the ledger forbids (D15).

### R2 (J5), `the_p2_relative_corrections_to_dC_are_frozen_constants_up_to_p4_variation`

The claim is about circuit means: each relative-`p^2` scale factor is its mean over a circuit
plus a relative-`p^4` variation, and the leftover is `O(p^8)`. This needs:

- the exact trigonometric moments `int W0 x y = 0`, `int x y W0 = 0` and `int P' P = 0` over a
  circuit (an integral, the `integrals-ext` gap; chemlean has none here);
- the flow ODEs to say each factor varies by relative `p^4` over a circuit (`ode-flow`);
- Taylor's formula with integral remainder to bound the leftover (`taylor-mvt`).

`geometric_sum` bounds a sum over terms. `power_series_tail` bounds a tail of a power series.
Neither integrates over a circuit, neither reads a flow, and neither states a limit. The spec
is explicit: the result is a claim about steps, there is no limit, and the remainder going to
zero is not shown. So the feature says nothing about `dC/dtheta = ... + O(p^8)`.

## What is missing, as a feature and as mathematics

- **Feature.** Nothing in `geometric_sum` / `power_series_tail` can express a bound on a named
  quantity, because the kept claims belong to unknowns the word makes and the program cannot
  name. A feature that could discharge these sorries would need to state a numeric inequality
  about named unknowns, and then be consumable by `show`/`joined`.
- **Mathematics.** R1 needs the multipole/Cauchy/ellipse analysis with uniform band constants.
  R2 needs circuit integrals, the flow ODEs, and Taylor with integral remainder. Both are
  external analysis, exactly as the ledger records.

## Status

No `sorry` was proved by chemlean. No claim was weakened, no antecedent was added, and no
example replaced a universal statement. The chem program and its markdown are unchanged; only
this retry file was added. Any future success would be CANDIDATE STRICT, pending the chemlean
follow-up PR, not promoted strict.
