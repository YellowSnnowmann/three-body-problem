# a3 multiquad scalar package

This file records the six universal scalar obligations proved in
`a3-multiquad-reduction.chem.py` and now kept in the standalone
`a3-multiquad-scalar-package.chem.py`. The a3 file keeps the same six public theorem names
as wrappers through `use("a3-multiquad-scalar-package")`. The package has no `sorry`, no
assertions, and no random or concrete-state checks.

## Exact obligations

All unknowns below are positive. The `example` values in the program guide the proof search;
they do not restrict the universal statements.

1. **`inverse_distance_is_a_rational_multiple_of_the_root`.**
   Given `u^2 = s` and `r = m u`, show
   `1/r = u/(m s)`.
2. **`same_class_inverse_distances_are_rational`.**
   Given `u^2 = s`, `r12 = m12 u`, and `r13 = m13 u`, show
   `(1/r12)(1/r13) = 1/(s m12 m13)`.
3. **`square_root_product_rule`.**
   Given `d = g dp`, `e = g ep`, `u^2 = d`, `v^2 = e`, and `w^2 = dp ep`, show
   `u v = g w`. No gcd property of `g` is assumed.
4. **`the_eight_monomials_span_is_closed_under_products`.**
   Given `r12^2 = q12`, `r13^2 = q13`, and `r23^2 = q23`, write
   `M(a,b,c) = r12^a r13^b r23^c`. For each of the 64 ordered pairs
   `(a,b,c), (d,e,f)` in `{0,1}^3`, show
   `M(a,b,c) M(d,e,f) = q12^((a+d)//2) q13^((b+e)//2) q23^((c+f)//2)
   M((a+d)%2, (b+e)%2, (c+f)%2)`.
   Despite the stable historical function name, this is only the pairwise multiplication
   table. It is not a checked proof that arbitrary finite Q-linear combinations are closed
   under multiplication.
5. **`triple_root_product_in_rank_two`.**
   Given `s23 = s12 s13`, `u1^2 = s12`, `u2^2 = s13`, and `u3^2 = s23`, show
   `u1 u2 u3 = s23`.
6. **`inverse_product_of_three_pairs_reduces_to_the_roots`.**
   Given `s23 = s12 s13`, `u1^2 = s12`, `u2^2 = s13`, `u3^2 = s23`,
   `r12 = m12 u1`, `r13 = m13 u2`, and `r23 = m23 u3`, show
   `(1/r12)(1/r13)(1/r23) = u1 u2 u3/(m12 m13 m23 s12 s13 s23)`.

The last two obligations cover only the special relation `s23 = s12*s13`. They do not prove
the general rank-two merge, whose square-class relation is
`s23 = s12*s13/gcd(s12,s13)^2`.

## Joins made by reading

- **J1.** In the a3 application, the `q_ij` and resulting scalar coefficients are rational.
  The package proves positive-real scalar identities; it does not formalize that application.
- **J2.** Extending the 64 pairwise identities to arbitrary finite Q-linear combinations,
  and then to every polynomial term, is a hand induction. The package does not check finite-
  linear-combination span closure.
- **J3.** The general rank-two merge with the `gcd^2` denominator needs an additional
  reduction. Combining the last two special-case theorems to conclude rationality of the
  inverse triple product is also a reading join.
- **J4.** The a3 wrappers expose these six functions unchanged through `use`; their relevance
  to the d-form algorithm is read with the a3 report.

Sources read: the a3 chem file and report, and chemlean `docs/specs/language.md`. Notes 79
and 117 were not read, and nothing here rests on them. All checks are exact; no float is used.

## Verification at chemlean `6f04e153`

```text
$ uv run chemlean three_bodies/leaves/a3-multiquad-scalar-package.chem.py
three_bodies/leaves/a3-multiquad-scalar-package.chem.py: ok (6 theorems; resting 6 on assumptions)
EXIT:0

$ uv run chemlean --sorries three_bodies/leaves/a3-multiquad-scalar-package.chem.py
three_bodies/leaves/a3-multiquad-scalar-package.chem.py: ok (6 theorems; resting 6 on assumptions)
EXIT:0

$ uv run chemlean --proofs /tmp/a3-multiquad-scalar-package-proofs.json three_bodies/leaves/a3-multiquad-scalar-package.chem.py
three_bodies/leaves/a3-multiquad-scalar-package.chem.py: ok (6 theorems; resting 6 on assumptions)
/tmp/a3-multiquad-scalar-package-proofs.json: ok (6 theorems about every case, checked again)
EXIT:0
```

The scoped ruff check and format check for both chem files also exit 0. Their exact outputs
and all a3 outputs are in `a3-multiquad-reduction.feature-retry.md`.
