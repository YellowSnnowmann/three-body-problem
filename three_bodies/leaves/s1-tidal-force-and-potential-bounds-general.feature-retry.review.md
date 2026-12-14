# Independent review: s1 taylor-mvt feature retry

Date: 2026-12-14.

**candidate: false**

The whole child remains non-strict. The retry removed no `sorry`, added no checked proof step,
and did not change the target `.chem.py`. There is no scalar Taylor/MVT micro-obligation newly
discharged by this attempt, so there is nothing to mark as a candidate pending a chemlean PR.

## Version and preservation of the claim

The editable chemlean checkout is at
`6f04e153299ade20f6e562c101820d66d7e436f7` (`6f04e153`).

`git diff -- three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py` is empty.
Its seven theorem statements, hypotheses, bounds, and the named `sorry` are therefore unchanged.
The target `.md` differs only by the five-line retry pointer at the end; the theorem statement,
constants, cases, and hand-proof joins are unchanged. No claim was weakened.

## Fresh outputs

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
$ uv run chemlean three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py
three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py: not finished (7 theorems; resting 1 on sorry, 3 on assumptions)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py
three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py: not finished (7 theorems; resting 1 on sorry, 3 on assumptions)
  three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py:89: theorem 'taylor_remainder_and_segment_steps'
    to show: Taylor with integral remainder for F(z)=z/|z|^3 along the segment, with the norms 2, 6, 24
exit=0

$ uv run chemlean --proofs /tmp/s1-tidal-force-and-potential-bounds-general-feature-review-proofs.json three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py
three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.chem.py: not finished (7 theorems; resting 1 on sorry, 3 on assumptions)
/tmp/s1-tidal-force-and-potential-bounds-general-feature-review-proofs.json: ok (5 theorems about every case, checked again)
exit=0
```

The fresh certificate file was inspected. It has format 1 and five theorem entries:
`second_derivative_norm_squared_is_at_most_36`,
`second_derivative_polynomial_identity`, `third_derivative_polynomial_identity`,
`third_derivative_norm_squared_is_at_most_16`, and `mass_fraction_facts`. Its eleven statements
use the `numbers` rule and contain the expected polynomial sums and explicit `given` hypotheses.
There is no `taylor-mvt` certificate and no certificate for
`taylor_remainder_and_segment_steps`. The constants theorem is checked inline but is not among
the five `shows` certificate entries.

## Exact blocker and scope

The sole open target is still line 89: the analytic Taylor-with-integral-remainder argument for
the vector-valued map `F(z)=z/|z|^3` along a segment, including the associated vector estimates.
The existing scalar certificates check the second- and third-derivative polynomial bounds; they
do not prove the analytic Taylor theorem, identify the hand-derived derivative formulas with the
map, or discharge the segment/potential joins. Those hand arguments and read joins do not count
as new chemlean-checked steps.

Accordingly, the retry report's blocked conclusion is correct. No newly claimed analytic step is
wholly chemlean-checked, no scalar surrogate may replace the original claim, and no strict or
candidate-strict status is justified. A follow-up would need the actual vector/analytic
obligation, not merely the already-checked scalar polynomial ingredients.
