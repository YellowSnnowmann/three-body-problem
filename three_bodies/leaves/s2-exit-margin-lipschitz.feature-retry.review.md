# s2-exit-margin-lipschitz: independent taylor-mvt retry review

Date: 2026-12-14. Chemlean commit: `6f04e153299ade20f6e562c101820d66d7e436f7` (`6f04e153`).

## Verdict

**candidate=false; blocked.** The retry makes no new proved claim and does not discharge the
existing sorry. The whole child remains proved-conditional and non-strict. This is not a candidate
for strict promotion, even pending a follow-up PR.

The original claim was not weakened. `git diff origin/main --` on the leaf's `.chem.py` and `.md`
is empty. In particular, `the_gradient_bound_and_the_mean_value_inequality` still contains the
same joined obligations: the gradient formulas for `E_pair` and `|r x v|^2` on the box, followed by
the multivariable mean value inequality along a segment in the convex box. No example, polynomial
surrogate, extra antecedent, or narrower scalar statement replaces it. The retry report also keeps
the vector VE half outside its scope rather than claiming it.

## Fresh checker outputs

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```text
$ uv run chemlean three_bodies/leaves/s2-exit-margin-lipschitz.chem.py
three_bodies/leaves/s2-exit-margin-lipschitz.chem.py: not finished (9 theorems; resting 1 on sorry, 6 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/s2-exit-margin-lipschitz.chem.py
three_bodies/leaves/s2-exit-margin-lipschitz.chem.py: not finished (9 theorems; resting 1 on sorry, 6 on assumptions)
  three_bodies/leaves/s2-exit-margin-lipschitz.chem.py:90: theorem 'the_gradient_bound_and_the_mean_value_inequality'
    to show: calculus by hand in the md: gradient of E_pair and of |r x v|^2 on the box, then |F(x) - F(c)| <= sup |grad F| |x - c| along the segment, which lies in the convex box

$ uv run chemlean --proofs /tmp/s2-exit-margin-lipschitz-feature-review-proofs.json three_bodies/leaves/s2-exit-margin-lipschitz.chem.py
three_bodies/leaves/s2-exit-margin-lipschitz.chem.py: not finished (9 theorems; resting 1 on sorry, 6 on assumptions)
/tmp/s2-exit-margin-lipschitz-feature-review-proofs.json: ok (8 theorems about every case, checked again)
```

All three commands exited 0. Exit 0 does not mean strict completion: the checker explicitly says
`not finished`.

## Certificate inspection

The fresh `/tmp/s2-exit-margin-lipschitz-feature-review-proofs.json` has format 1 and exactly these
eight theorem entries:

- `the_pair_floor_has_the_inverse_total_mass`;
- `lagrange_identity_in_the_plane`;
- `cauchy_schwarz_for_two_terms`;
- `the_two_weights_on_q_add_to_one`;
- `every_row_of_the_change_has_norm_squared_at_most_two`;
- `b_is_at_most_one_because_the_product_has_a_spare_term`;
- `one_pair_kinetic_energy_is_at_most_all_of_it`;
- `a_margin_at_the_centre_beyond_the_loss_is_a_margin_at_every_point`.

Their `shows` indices cover 13 statements, all with rule `numbers`. The exported `given` fields
record the six theorems' explicit assumptions. The sorry theorem is absent, as it must be. There is
no `increases` certificate step and no certificate for `mean_value` or `taylor_bound`. Thus the
certificate re-check validates only the pre-existing scalar algebra and order steps; it supplies no
newly checked Taylor, MVT, gradient, or Lipschitz step. The hand calculus in the `.md` and the joins
by reading remain unproved and do not count.

## Scalar micro-obligations and exact blockers

The assessment below is limited to the scalar Taylor/MVT/Lipschitz content named by the retry. It
does not treat the planar polynomial identity as a proof of the space vector claim, and it does not
promote any scalar fragment to closure of the child.

1. **The scalar `E_pair` obligation is outside the polynomial rule.** The potential term is
   `k/|r|`, with `|r| = sqrt(r1^2 + r2^2)` in coordinates (and analogously in space). At chemlean
   `6f04e153`, `intervals.mean_value` requires `_is_plain(f)` and raises
   `the function has to be a polynomial in unknowns` otherwise. `_is_plain` rejects roots and
   inverses. No rule proves differentiability of this rational/root expression or the required
   nonzero denominator on the interval. ADR 38 explicitly leaves rational functions and that
   denominator proof for later. The kinetic polynomial summand alone is not the original `E_pair`
   claim.
2. **The planar floor can be written as a polynomial in a segment parameter, but its stated
   Lipschitz conclusion is not certified.** `|r x v|^2` is polynomial in planar components, so this
   representation does not by itself hit the function guard. However, the required constant
   `L_f = c Delta V sqrt(Delta^2 + V^2)/kappa` is not a plain polynomial. `intervals._bound` applies
   `_is_plain` to Taylor/MVT bounds and rejects such a bound with
   `the bound has to be a polynomial in unknowns`. More fundamentally, the current one-runner rule
   does not express the gradient, its supremum over the convex state box, or several coordinates
   moving along a segment. A quartic example or a different polynomial constant would not establish
   the stated bound.
3. **The remaining scalar order/Lipschitz fragments do not fill the mixed sorry.** The existing
   centre-loss implication is chemlean-checked only as the conditional arithmetic theorem exported
   above; its Lipschitz input is not proved by that certificate. The reverse-triangle/`R` and other
   elementary scalar Lipschitz observations discussed in the retry are not new theorems in this
   file and have no new certificates here. Importing a sibling leaf's result or reasoning by hand
   would not discharge this file's general gradient and multivariable MVT obligation.

The one-runner semantics are confirmed by `docs/specs/intervals.md` and ADR 38: all other names are
fixed, ends and bounds may not mention the runner, and facts given about the runner are excluded
from the interval proof. This is the intended soundness restriction, not a checker bug to relax.
The feature also has no strict form, no vector state/norm/gradient/supremum, and no rational/root
MVT rule. The space cross-product, Lagrange, norm, and distance steps remain the separate VE gap.

## Conclusion

The author report's blocked result is sustained by the source, fresh outputs, and fresh certificate.
No newly claimed step is wholly chemlean-checked because no new proof step was added. The exact
sorry and all six assumption-bearing theorems remain as before. Required follow-up is a sound
chemlean extension for rational/root functions with denominator side conditions, non-polynomial
bounds, and multivariable/vector segment reasoning, together with certificates, tests, and an ADR.
Until then this child is non-strict and `candidate=false`.

Sources read for this review: the leaf `.chem.py` and `.md`, the feature retry report, chemlean
`docs/specs/language.md`, `docs/specs/intervals.md`, ADR 38, and the `_is_plain`/`_bound`
implementation at the named commit. No paper was read and no float evidence was used.
