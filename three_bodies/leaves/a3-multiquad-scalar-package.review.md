# Independent review: a3 multiquad scalar package

**Verdict: sound. `strict_closed=true` for the standalone six-obligation micro-leaf only.**

This verdict does not close or promote a3. It covers exactly the six implications stated in
`a3-multiquad-scalar-package.md`; it does not include finite-linear-combination span closure,
the arbitrary-polynomial reduction, the general d-form ring law, a general rank-two merge, or
the a1 independence obligation.

- **Files reviewed:** `a3-multiquad-scalar-package.chem.py`,
  `a3-multiquad-scalar-package.md`, and the six wrappers and parent obligations in
  `a3-multiquad-reduction.chem.py`. The parent report was read to check its status language.
- **Language rules read:** chemlean `docs/specs/language.md`, `every-case.md`, and
  `certificates.md`.
- **chemlean reviewed:** editable checkout `/home/ubuntu/work/chemlean`, HEAD and requested
  baseline both `6f04e153299ade20f6e562c101820d66d7e436f7`.
- **Reviewed source SHA-256:** package chem
  `08823c2ef241f21f8e627d20db561bc368d531956bf1a1aab84a42d9da4cc1ff`; package md
  `5ad11aa810dda34c9f636f4befa33d5db1533aff193fde79cfcacb61c436a65c`; a3 chem
  `4aaeecbdcd84520b6bdca20830fdcf49f56172080ed23a80e4dae098fa243cea`.

## Exact obligations and mathematical correctness

All unknowns are positive real unknowns. The stated `given` relations are exactly the
hypotheses in the report. No squarefree, gcd, rationality, or application-side hypothesis is
secretly used in a formal statement.

1. **Inverse distance.** From `r = m u` and `u^2 = s`,
   `u/(m*s) = u/(m*u^2) = 1/(m*u) = 1/r`. Positivity makes every denominator nonzero. The
   conclusion and both hypotheses match the report exactly.
2. **Same-class inverse distances.** The same calculation in each factor gives
   `(1/r12)(1/r13) = 1/(m12*m13*u^2) = 1/(s*m12*m13)`. This is universal in all six positive
   unknowns, not the old finite grid.
3. **Square-root product.** The hypotheses imply
   `(u*v)^2 = d*e = g^2*dp*ep = (g*w)^2`. Both `u*v` and `g*w` are positive, hence equal. No
   gcd property of `g` is needed or assumed.
4. **Eight-monomial table.** `_MONOMIAL_EXPONENTS` is exactly the eight vectors in `{0,1}^3`.
   The two nested loops enumerate all 64 ordered pairs. For each coordinate the written target
   uses exponent `(a+b)//2` on `q` and `(a+b)%2` on `r`; this follows from `r^2 = q` in the
   cases `a+b = 0,1,2`. Thus the coefficient and residual parity monomial are correct for every
   entry. This is a complete 64-entry pairwise multiplication table, not a sample.
5. **Restricted triple root product.** The hypotheses imply
   `(u1*u2*u3)^2 = s12*s13*s23 = s23^2`. Positivity gives `u1*u2*u3 = s23`. The formal relation
   is exactly `s23 = s12*s13`, with no gcd denominator.
6. **Restricted inverse triple product.** Applying the first identity to each pair gives the
   stated product with numerator `u1*u2*u3` and denominator
   `m12*m13*m23*s12*s13*s23`. Its formal hypotheses include the same restriction
   `s23 = s12*s13`; the elementary inverse identity itself needs no general rank-two claim.

The `example=` lists provide consistent states for the proof search. They are not quantifiers
and do not replace any unknown by a constant in the exported statements. The certificates use
universal named atoms with `above: 0` and the stated `given` relations.

## Scope and reading joins

None of J1--J4 is inside any of the six implications:

- J1 concerns rationality in the later a3 application, not these positive-real identities.
- J2 is the unproved extension from pairwise products to arbitrary finite Q-linear
  combinations. It is not used to prove any table entry.
- J3 concerns the unchecked general relation `s23 = s12*s13/gcd(s12,s13)^2` and the separate
  transitivity join that would make the special inverse triple product rational. Neither is a
  premise or conclusion needed by the six certified implications.
- J4 concerns exposure through wrappers and relevance to the d-form algorithm. Wrapper exposure
  was checked directly; d-form relevance is outside this micro-leaf.

The package contains no `sorry`, assertion, random test, float, or hand-proved substitute. Its
helpers only construct the fixed monomials and targets; every one of the 64 claims is passed to
chemlean `show`. The accumulator evaluates `show` before `and ok`, so no table entry is skipped.

The docstrings and report do not overstate the result. The historical function name
`the_eight_monomials_span_is_closed_under_products` is explicitly qualified in the package
docstring, package report, and a3 wrapper: only the pairwise table is checked, not products of
arbitrary finite Q-linear combinations. Both triple-product docstrings and the package report
explicitly restrict coverage to `s23 = s12*s13` and exclude the general gcd-denominator case.
The fact that this special relation need not itself force rank exactly two does not affect the
exact implications being closed here.

## Certificate inspection

The fresh package JSON has `format = 1`, exactly six uniquely named theorem records, and 69
statements. Every statement has rule `numbers`. The six `shows` counts are respectively
`1, 1, 1, 64, 1, 1`. The table theorem references exactly 64 distinct statements, IDs `3..66`;
the remaining statements are IDs `0,1,2,67,68`. Each statement has one conclusion and one proof
block. The three table hypotheses in every statement are exactly `r12^2=q12`, `r13^2=q13`, and
`r23^2=q23`.

Inspection with the standalone certificate checker printed the actual `given` and `so` formulas.
Twenty-seven table entries had already simplified to `0 == 0`; the other 37 retain nontrivial
square-reduction equalities. This is consistent with direct algebraic simplification of entries
whose exponents do not require a nontrivial reduction; the table is not vacuous as a whole. The
last two certificate statements retain the `s23-s12*s13=0` hypothesis and the exact stated
conclusions.

Direct recheck of the exported package certificates also succeeded:

```text
$ uv run python -I -m chemlean.certificates /tmp/a3-multiquad-scalar-package-independent-review-proofs.json
/tmp/a3-multiquad-scalar-package-independent-review-proofs.json: ok (6 theorems)
EXIT:0
```

The a3 export contains exactly `{"format": 1, "theorems": [], "statements": []}`. This is
expected after extraction: the direct universal certificates live in the imported package. It
is not being counted as additional proof of the parent.

## Wrapper and parent audit

`_scalar = use("a3-multiquad-scalar-package")` is followed by wrappers with exactly the same six
public theorem names, in the same order as the package. Each wrapper's only executable statement
is `return _scalar.<same_name>()`. No wrapper changes a hypothesis, conclusion, or name.

The parent still has all three explicit open theorems:

- `every_polynomial_in_inverse_distances_lies_in_the_span` at line 438;
- `the_d_form_product_is_a_ring_product_for_every_class_set` at line 462;
- `sqrt_independence_needed_for_zero_test` at line 475.

Its report remains **proved-conditional**, and the ordinary run remains **not finished**. Thus
extraction neither removes a parent `sorry` nor promotes the parent.

## Fresh verification at 6f04e153

All commands below were run from
`/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves` during this review.

```text
$ uv run chemlean three_bodies/leaves/a3-multiquad-scalar-package.chem.py
three_bodies/leaves/a3-multiquad-scalar-package.chem.py: ok (6 theorems; resting 6 on assumptions)
EXIT:0

$ uv run chemlean --sorries three_bodies/leaves/a3-multiquad-scalar-package.chem.py
three_bodies/leaves/a3-multiquad-scalar-package.chem.py: ok (6 theorems; resting 6 on assumptions)
EXIT:0

$ uv run chemlean --proofs /tmp/a3-multiquad-scalar-package-independent-review-proofs.json three_bodies/leaves/a3-multiquad-scalar-package.chem.py
three_bodies/leaves/a3-multiquad-scalar-package.chem.py: ok (6 theorems; resting 6 on assumptions)
/tmp/a3-multiquad-scalar-package-independent-review-proofs.json: ok (6 theorems about every case, checked again)
EXIT:0

$ uv run chemlean three_bodies/leaves/a3-multiquad-reduction.chem.py
three_bodies/leaves/a3-multiquad-reduction.chem.py: not finished (6 assertions, 14 theorems; resting 3 on sorry, 6 on assumptions)
EXIT:0

$ uv run chemlean --sorries three_bodies/leaves/a3-multiquad-reduction.chem.py
three_bodies/leaves/a3-multiquad-reduction.chem.py: not finished (6 assertions, 14 theorems; resting 3 on sorry, 6 on assumptions)
  three_bodies/leaves/a3-multiquad-reduction.chem.py:438: theorem 'every_polynomial_in_inverse_distances_lies_in_the_span'
  three_bodies/leaves/a3-multiquad-reduction.chem.py:462: theorem 'the_d_form_product_is_a_ring_product_for_every_class_set'
  three_bodies/leaves/a3-multiquad-reduction.chem.py:475: theorem 'sqrt_independence_needed_for_zero_test'
EXIT:0

$ uv run chemlean --proofs /tmp/a3-multiquad-reduction-independent-review-proofs.json three_bodies/leaves/a3-multiquad-reduction.chem.py
three_bodies/leaves/a3-multiquad-reduction.chem.py: not finished (6 assertions, 14 theorems; resting 3 on sorry, 6 on assumptions)
/tmp/a3-multiquad-reduction-independent-review-proofs.json: ok (0 theorems about every case, checked again)
EXIT:0

$ uv run ruff check three_bodies/leaves/a3-multiquad-scalar-package.chem.py three_bodies/leaves/a3-multiquad-reduction.chem.py
All checks passed!
EXIT:0

$ uv run ruff format --check three_bodies/leaves/a3-multiquad-scalar-package.chem.py three_bodies/leaves/a3-multiquad-reduction.chem.py
2 files already formatted
EXIT:0
```

## Conclusion

All six exact stated implications are universal, mathematically correct, chemlean-checked, and
accepted again by the certificate checker. The 64-entry scope is complete, and the restricted
rank-two relation is neither dropped nor broadened. No reading join is needed inside those six
obligations. Therefore the standalone package is one strict micro-leaf. The three parent
`sorry`s and all application/general-closure joins remain open and unchanged.
