# Independent review: s2 exit-margin vector retry

Date: 2026-12-14. chemlean: `ba63d6b4`
(`ba63d6b472512d7cc275e7849c7aa8d76eb9db83`). The editable chemlean checkout reports only the
untracked `.claude/worktrees/`; no source change is present.

**candidate=true, for the eight vector micro-obligations only. CANDIDATE STRICT remains pending
the chemlean follow-up PR; it is not strict now. The child remains proved-conditional, non-strict,
and open.**

## Fresh checks

Run independently from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
$ uv run chemlean three_bodies/leaves/s2-exit-margin-lipschitz.chem.py
three_bodies/leaves/s2-exit-margin-lipschitz.chem.py: not finished (17 theorems; resting 1 on sorry, 7 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/s2-exit-margin-lipschitz.chem.py
three_bodies/leaves/s2-exit-margin-lipschitz.chem.py: not finished (17 theorems; resting 1 on sorry, 7 on assumptions)
  three_bodies/leaves/s2-exit-margin-lipschitz.chem.py:92: theorem 'the_gradient_bound_and_the_mean_value_inequality'
    to show: calculus by hand in the md: gradient of E_pair and of |r x v|^2 on the box, then |F(x) - F(c)| <= sup |grad F| |x - c| along the segment, which lies in the convex box

$ uv run chemlean --proofs /tmp/s2-exit-margin-lipschitz-ba63-review-proofs.json three_bodies/leaves/s2-exit-margin-lipschitz.chem.py
three_bodies/leaves/s2-exit-margin-lipschitz.chem.py: not finished (17 theorems; resting 1 on sorry, 7 on assumptions)
/tmp/s2-exit-margin-lipschitz-ba63-review-proofs.json: ok (16 theorems about every case, checked again)
```

The certificate file was inspected. It contains 16 theorem records and 31 scalar statements, all
using the `numbers` rule. The new records point to statement indices 13--30 (zero-based): Lagrange
13; cross norm 14; vector Cauchy--Schwarz 15; triangle 16--19; reverse triangle 20--27; row
expansion 28; floor-gradient norm 29; pair-energy-gradient norm 30--31. The multiple statements for
the root inequalities and pair-energy identity include their generated side obligations; the second
checker accepts all of them. The pair-energy certificate carries the explicit positivity
`r1^2+r2^2+r3^2 > 0`. No certificate exists for the `sorry`, as required.

## Scope and claim review

The diff preserves all nine original theorems and their claims. Its only original-code change is
the line wrap in `lagrange_identity_in_the_plane`; the eight new theorems are appended. The sole
`sorry` remains unchanged at line 92.

The eight added claims match the retry report exactly:

- `lagrange_identity_in_space`: the full three-dimensional identity
  `|r x v|^2 = |r|^2 |v|^2 - (r.v)^2`.
- `the_cross_product_is_at_most_the_product_of_the_lengths`: the squared cross-product bound.
- `cauchy_schwarz_for_vectors`: `(r.v)^2 <= |r|^2 |v|^2`.
- `the_triangle_inequality_for_the_vector_norm`: `|r+v| <= |r|+|v|`.
- `the_reverse_triangle_inequality_for_the_vector_norm`: both stated halves for `r-v`.
- `the_squared_norm_of_a_row_combination_expands`: the exact square, with no extra hypothesis.
- `the_floor_gradient_squared_norm`: the exact norm identity for the two explicitly named blocks.
- `the_pair_energy_gradient_squared_norm`: the exact six-component norm identity, under the needed
  noncollision hypothesis `norm_squared(rv) > 0`.

All unknown names are plain identifiers. No case is dropped, no bound is widened, and no example
or finite collection of cases replaces a universal claim. The added pair-energy hypothesis is
necessary for its denominators and is disclosed. No hand or reading join occurs inside any of the
new `show(...)` conclusions. In particular, the two so-called gradient theorems claim only algebra
of named blocks; identifying those blocks with derivatives is expressly left outside the claim.
The vector-to-scalar compilation remains the general implementation join of the vectors feature,
not an additional leaf-specific mathematical assumption.

Two comments are stale after this addition: the module docstring still says the space Lagrange
identity is read from the plane case, and the comment above `lagrange_identity_in_space` still says
the md reads the space case by hand. The current md correctly says it is checked. This is a
documentation cleanup, not a gap in the certified claim or a reason to reject the scoped candidate.

## What remains open

The retry correctly keeps all non-vector work outside its scoped result:

- `D-MVT`: the multivariable mean-value inequality on the convex box and the required `C^1` step.
  This remains in the one `sorry` and blocks the child.
- `D-GRAD`: identification of the named blocks with the actual derivatives remains by hand and
  blocks the child.
- `D-LAG`: the exact space identity and cross norm are checked, but the summed bilinear cross bound
  remains by hand.
- `D-DIST`: the reverse-triangle inequalities are checked, but distance to `Sigma_A` as an infimum
  remains a reading.
- `D-KIN`, `D-PAIR`, `D-SPEC`, `D-NORM`: the physical and norm identifications remain open joins or
  remarks.
- `D-A` and H-A: `A(x)` remains undefined in the repository.
- H-label, H-box, and H-vel (`D-LABEL`, `D-BOX`, `D-VEL0`) remain structural or external checks.
- The section 8 float evidence remains a guess, not a proof; section 7 remains a scope limitation.

Thus the retry does not remove a `sorry`, close S2, or justify promotion to strict. Its accurate
result is the scoped, independently reproduced candidate above, pending the chemlean follow-up PR.
