# r2-g10-textbook-weil-height-facts

Status: **reduced.** The rational and quadratic case is proved (one small sorry for the
k-term sum and one for a gcd fact, both elementary and given by hand below). The special
case does **not** cover the r3 construction, because the degrees there are up to `16 d_F`.
The general algebraic facts stay one named sorry, `general_algebraic_weil_facts`.

Files: this note and `r2-g10-textbook-weil-height-facts.chem.py`
(`uv run chemlean` on it: not finished, 3 named sorries, listed at the end).

## Joins made by reading, and sources

- J1. For a rational `p/q` in lowest terms (`q > 0`), `h(p/q) = log max(|p|, q)`. This is
  the definition `h = (1/d) log M(P)` with `d = 1` and `P = qX - p`, which has
  `M(P) = max(q, |p|)`. Definition-level join, by hand.
- J2. Going from integer inequalities to log inequalities is monotonicity of `log`. By hand.
- J3. Bombieri and Gubler, *Heights in Diophantine Geometry*, ch. 1; Waldschmidt:
  **recalled, NOT read.** Everything about general algebraic numbers rests on them and is
  the named sorry `general_algebraic_weil_facts`.
- J4. `r3-grid-approximation.md` section 4 (repo). Read. It is the only place the facts are used.
- No float run is used. The exact scans in the program are finite evidence, not proof.

## 1. Which degrees appear? The special case does not cover r3

In section 4 of `r3-grid-approximation.md`, the grid point `X' = p/Q` is rational. Then:

- `V2 = (L - n(q1 u2 - q2 u1)) / (f R)`. If `E` and `L` were rational, `V2` is rational.
  Otherwise it lies in `F = Q(E, L)` of degree `d_F`, which the note leaves open.
- `|q| = sqrt(q1^2 + q2^2)`, `a_1`, `a_2` are square roots of three rationals. They are
  each of degree at most 2, and the three together generate a field of degree up to 8
  (multiquadratic, independent in general; note `a1-sqrt-independence`).
- `Xi` lies in that field (times `F`), so `Xi` has degree up to `8 d_F`, and
  `V1 = sqrt(Xi)` has degree up to `16 d_F`. This is the `16 d_F` of the note.

So even with `E` and `L` rational, `V1` has degree up to 16, not at most 2. The hoped-for
reduction ("only square roots of rationals appear, degree at most 2") is **false as a
description of V1**. It is true of the leaves `V2` (rational `E, L`), `|q|`, `a_i`, `m_i/a_i`
taken one at a time. The sums in `Xi` mix those leaves, and the sum rule is needed in a
multiquadratic field, not in `Q`.

So the rational lemma below is exact but does not by itself replace the two sorries in
`r3-grid-approximation.chem.py`. What it does give is a model and a check, and the
reduction in section 4 of what the general facts need.

## 2. Rational facts (proved)

Write `a = p1/q1`, `b = p2/q2` in lowest terms, `q_i > 0`, `H(a) = max(|p1|, q1)`, so
`h(a) = log H(a)`. Put `H1 = H(a)`, `H2 = H(b)`. Reducing a fraction by its gcd only lowers
both numerator and denominator, so it only lowers `H`.

**(i) Product.** `ab = p1 p2 / (q1 q2)`. Then `|p1 p2| <= H1 H2` and `q1 q2 <= H1 H2`.
(Theorem `product_numerator_denominator_below_H1_H2`; the proof is
`(H1 - |p1|) H2 >= 0` and `|p1| (H2 - |p2|) >= 0`, and the same for `q`.)
So `H(ab) <= H1 H2` and `h(ab) <= h(a) + h(b)`. No extra constant.

**(ii) Sum.** `a + b = (p1 q2 + p2 q1) / (q1 q2)`. Then `|p1| q2 <= H1 H2` and
`|p2| q1 <= H1 H2`, so the numerator is at most `2 H1 H2`; the denominator is at most
`H1 H2`. So `H(a+b) <= 2 H1 H2` and `h(a+b) <= h(a) + h(b) + log 2`.
(Theorem `sum_numerator_denominator_below_2_H1_H2`.) For `k` terms the numerator is at most
`k prod H_i` and the denominator at most `prod H_i`, by induction: this is the sorry
`sum_of_k_terms_log_k`, which is one more line of the same inequality and is not
written in chemlean.

**(iii) Inverse.** For `a != 0`, `1/a = q1 / p1`, with the sign moved to the numerator.
It is in lowest terms and `max(q1, |p1|) = H1`. So `h(1/a) = h(a)`.
(Theorem `inverse_swaps_numerator_and_denominator`, a one-line check.)

**(iv) Squares and square roots.** If `gcd(p, q) = 1` then `gcd(p^2, q^2) = 1` (a prime
dividing both squares divides both `p` and `q`): the sorry `square_has_height_squared`
holds this one step. Then `H(a^2) = max(p^2, q^2) = H(a)^2`, so `h(a^2) = 2 h(a)`.

For the root: if `sqrt(a)` is rational, `h(sqrt a) = h(a)/2` by the previous line. If it is
irrational, it is a root of `q X^2 - p`, which is primitive since `gcd(p, q) = 1`, and has
roots `+r, -r` with `|r|^2 = |p|/q` (real if `p > 0`, imaginary if `p < 0`). So
`M = q max(1, |r|)^2 = q max(1, |p|/q) = max(q, |p|) = H(a)`. With degree 2,
`h(sqrt a) = (1/2) log M = (1/2) h(a)`. (Theorem
`quadratic_mahler_equals_naive_height_of_the_square`; the cases `|p| >= q` and `|p| < q`
are the two values of the max, and only the first is run in chemlean, the second is
`q * 1 = q`.) This covers a real or imaginary square root of a rational.

**(v) Naive height.** For degree `d <= 2` and `P = a_d prod (X - a_j)`, the coefficient of
`X^(d-k)` has size at most `C(d,k) M(P)` (each of the `C(d,k)` products of `k` roots is
at most `prod max(1,|a_j|)`, times `|a_d|`). Since `C(d,k) <= 2^d`, `H <= 2^d M`. This
argument is the one in `r3-grid-approximation.md` fact 6 and holds for every `d`, not only
`d <= 2`. So (v) is **proved for every degree** here, by hand, from the definition
`M(P) = |a_d| prod max(1, |a_j|)`. The textbook part is only `h(a) = (1/d) log M(P)`,
which is the definition of `h` for an algebraic number in the Mahler form.
For a quadratic with `P = q X^2 - p` the bound is equality `H = M`, shown above.

Exact finite scan (evidence, theorem `rational_facts_exact_scan`): for every nonzero
rational with `|p|, q <= 6`, (i), (ii), (iii) and `H(a^2) = H(a)^2` hold. The scan
`rational_sum_bound_ratio_scan` finds that the ratio `H(a+b)/(H(a)H(b))` reaches 1
(for `1/2 + 1/3 = 5/6`) and does not exceed 2. The factor 2 is not claimed sharp.

## 3. What the general facts need (reduced, strictly smaller)

The general sorry `general_algebraic_weil_facts` is cut down to these pieces.

- **Definition.** For `a` in a number field `K` of degree `d` over `Q`,
  `h(a) = sum_v (d_v/d) log^+ |a|_v`, where `v` runs over all places, `d_v` is the local degree,
  `sum_v d_v = d` over places above a given place of `Q`. The equality of this with
  `(1/deg a) log M(P)` is Jensen's formula plus Gauss's lemma. **Textbook, not read: sorry.**
- **Local inequalities** (elementary, hand): for every place, with `eps_v = 2` for
  archimedean and `1` otherwise, and `log^+ t = log max(1, t)`:
  `log^+|ab|_v <= log^+|a|_v + log^+|b|_v`,
  `log^+|a + b|_v <= log^+|a|_v + log^+|b|_v + log eps_v`, and
  `log^+|a^{1/2}|_v = (1/2) log^+|a|_v`.
- **Summing over places.** Weighted by `d_v/d`, the sum of `log eps_v` is at most `log 2`
  since the archimedean weights sum to at most 1. This gives (i), (ii), (iv).
- **Inverse.** `log^+ |1/a|_v = log^+|a|_v - log|a|_v` and the sum of `(d_v/d) log|a|_v` is 0
  for `a != 0`. That is the **product formula**, textbook, not read. It gives (iii).
- **Independence of the field.** `h` does not change when `K` is enlarged. Part of the
  textbook definition, not read.

So the unread items are exactly: the product formula, the Mahler-measure form of `h`, and
independence of `K`. Everything else is an elementary inequality, written above.
(For (ii) with `a = -b`, or `a + b = 0`, the height of 0 is 0 and the bound is trivial.
The facts as used in the table need nonzero `a, b, a+b`; the table's sums are of
nonzero reals in the reconstruction under hypothesis (D) only where stated. This is
r3's business and not rechecked here.)

## 4. Verdict on the statement given

- The statement (i) to (v) is **true** as written, for algebraic numbers and for the
  absolute logarithmic Weil height, with `H` the largest absolute coefficient of the
  primitive minimal polynomial and `M` its Mahler measure.
- The restricted question "do only rational or quadratic data occur in r3?" is **no**:
  `V1` has degree up to `16 d_F`, section 1. So the two sorries in the r3 program cannot be
  replaced by the rational lemma alone.
- The two r3 sorries `weil_sum_product_inverse_root` and `naive_height_from_weil` can be
  reduced: `naive_height_from_weil` is (v), proved in section 2 by hand from the Mahler form
  of `h`. The first is reduced to the definition-level facts of section 3 (product formula,
  Mahler form, independence of the field).

## 5. Named sorries in the program

- `sum_of_k_terms_log_k`: induction on `k`, elementary, not written.
- `square_has_height_squared`: `gcd(p,q) = 1` implies `gcd(p^2, q^2) = 1`, elementary.
- `general_algebraic_weil_facts`: textbook, section 3. Unread source.

Hand joins: J1 to J4 above, the `gcd` step, and the (v) coefficient bound (by hand in
section 2, the same text as r3 fact 6; not in chemlean).
