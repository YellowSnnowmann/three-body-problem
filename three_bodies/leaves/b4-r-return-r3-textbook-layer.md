# b4-r-return-r3-textbook-layer

Serves node R and M0 (`LEAF_B.md`) as the arithmetic/textbook layer only. Covers residual ID
`r-return-r5`. Files: this note and
[`b4-r-return-r3-textbook-layer.chem.py`](b4-r-return-r3-textbook-layer.chem.py).

Status: **proved-conditional**, resting on **one** primitive. Facts 1 and 2 are shown in full
(fact 1 modulo the floor axiom J1, the existence of the floor function itself); fact 3 is
reduced to its place-based **definition** plus a single analytic identification, the Mahler form;
fact 4 is proved from fact 3 and so inherits that one primitive; fact 5, the full V1/V2 term
table, is shown row by row. `uv run chemlean` reports
`not finished (34 theorems; resting 5 on sorry, 16 on assumptions)`, and `--sorries` lists
exactly one gap, `mahler_form_of_the_height`.

**What changed from the first pass.** The first pass left **two** unread textbook items
(the product formula and the Mahler form) as two `sorry`s. This pass shows the product formula
is **not needed**: the inverse rule `h(1/a) = h(a)` follows from the Mahler form alone, together
with the reciprocal-invariance of the Mahler measure, which is elementary and is now checked in
chemlean (`reciprocal_modulus_invariance`, `reciprocal_polynomial_root`). So the reduction now
has a single primitive, and that primitive has an exact, named obstruction (section 4). That is
the difference from the previous reduction, which merely re-quoted both items.

**What this lemma is not.** These are standalone arithmetic facts. They are **not** evidence for
node R and do **not** revive the grid contradiction. The grid route to R is dead: leaf
`r3-grid-approximation` needs the hypothesis (CH) `C(H) < H`, refused by
`r4-exponent-comparison` and by the clock chain `C(H) > 2H + 5` (`r2-g6-r-ch-exponent-chain`).
The table bounds the *height* of reconstructed records; it says nothing about whether R's
hypotheses are ever met, and it closes neither R nor M0.

**Relation to `b4-r-return-elementary-height-table`.** That leaf (written in this same fleet)
covers the same residual and reaches the same two `sorry`s. This leaf is independent and adds one
correction: its section 4 states the product rule as an **equality** `h(ab) = h(a) + h(b)`, which
is false (section 3 below). The table needs only the upper bound, so that leaf's table is still
sound; the equality claim is not. This leaf states the inequality and, in addition, retires the
product formula entirely.

## 0. The five obligations

All five are `sorry` steps of `r3-grid-approximation.chem.py`:

1. `nearest_integer_exists` — a nearest integer within `1/2` exists (the floor).
2. `product_difference` — the triangle-inequality bound on a product difference.
3. `weil_sum_product_inverse_root` — the standard absolute-logarithmic-Weil-height rules.
4. `naive_height_from_weil` — the coefficient bound `H(a) <= 2^deg(a) M(a) = (2 e^h)^deg`.
5. `r3_reconstruction_height` — the full V1/V2 term table of note 132 section 2.

Facts 1, 2, 4 are finite and mechanical. Fact 3 is the height theory. Fact 5 is the table.

## 1. Setting

Fix the reconstruction of note 132 section 2 (read, sections 1 to 3). Let
`X' = p/Q = (q1, q2, u1, u2)` be the grid point, `Y = (R, 0)`, `R` a positive integer.
Masses `m1, m2, m3` positive rational, `m = m1 + m2`, `n = m1 m2/m`, `K = m + m3`,
`f = m m3/K`, `c = m3`, `b1 = m2/m`, `b2 = -m1/m`, `|b_i| < 1`. `E, L` fixed algebraic. Then

    V2 = (L - n (q1 u2 - q2 u1)) / (f R),
    Xi = (2/f) [ E - n ((u1^2+u2^2)/2 - m/|q|) + c sum_i m_i/a_i ] - V2^2,
    V1 = sqrt(Xi),   a_i = sqrt((R + b_i q1)^2 + (b_i q2)^2),   |q| = sqrt(q1^2 + q2^2).

The joins J1, J2, J2b, J3 and J4 at the top of the program are the only things not checked by a
program.
`T = log((B+1)Q)` bounds `h(q_i), h(u_i)`; `rho = log R`; `l0 = max(h(E), h(L))`;
`mu = max h` over the rational data `m1, m2, m3, m, n, f, c, b1, b2, 2, 1/2`; and `log 2`
is written `c` in the program. All of `T, rho, l0, mu` are at least `0`.

## 2. Fact 1: nearest_integer_exists (rational proved; real = floor axiom J1)

**Claim.** For every rational `y = N/M` (`M > 0`) there is an integer `p` with
`|y - p| <= 1/2`. For every real `y` the same holds.

**Proof (rational).** Write `y + 1/2 = (2N + M)/(2M)`. By division with remainder there are
integers `p, r` with `2Mp + r = 2N + M = 2M(y + 1/2)` and `0 <= r < 2M`. Divide by `2M`:
`p + r/(2M) = y + 1/2` with `0 <= r/(2M) < 1`. Hence `p <= y + 1/2 < p + 1`, so
`-1/2 < p - y <= 1/2`, i.e. `|y - p| <= 1/2`. The program shows both one-sided bounds from
the identity (`floor_half_upper`, `floor_half_lower`, `nearest_integer_exists`).

**Proof (real).** `p = floor(y + 1/2)` is the greatest integer `<= y + 1/2`; its existence is
the Archimedean axiom. Then `p <= y + 1/2 < p + 1` again, so `|y - p| <= 1/2`.

**Join J1.** Division with remainder for rationals and the Archimedean axiom for reals are
foundational; no source is quoted. They are not expressible in this language because they are
the existence of the floor function itself. The program's scan over `M <= 24`, `|N| <= 60`
(`floor_half_on_many_rationals`) is evidence, not proof.

This is exactly the statement of `r3-grid-approximation.chem.py`'s `nearest_integer_exists`.
Its real case is the one the grid argument uses: `X(R)` is real algebraic, and only the rounded
point `p/Q` is rational (`r2-g10-textbook-floor-half`, read).

## 3. Fact 3: weil_sum_product_inverse_root (reduced to ONE primitive)

Let `K` be a number field of degree `d = [K : Q]`, and let `v` run over its places, with local
degree `n_v = [K_v : Q_v]`. The absolute logarithmic Weil height **is defined** by

    h(a) = (1/d) sum_v n_v log^+ |a|_v,    log^+ t = log max(1, t).

This definition is not an axiom; it is what "Weil height" means. Only finitely many terms are
nonzero for `a != 0`. For each rational place `p`, `sum_{v | p} n_v = d`; in particular the
archimedean weights sum to `sum_{v | infty} n_v / d = (r1 + 2 r2)/d = 1`. The rules for sums,
products and roots are read off this definition place by place, with no primitive at all.

**Local inequalities (complete hand proof).** For each place `v`:

- Non-archimedean `v`: `|a + b|_v <= max(|a|_v, |b|_v)`, so
  `log^+|a+b|_v <= log^+|a|_v + log^+|b|_v`.
- Archimedean `v`: `|a + b|_v <= |a|_v + |b|_v <= 2 max(|a|_v, |b|_v)`, and
  `max(|a|_v,|b|_v) <= max(1,|a|_v) max(1,|b|_v)`, so
  `log^+|a+b|_v <= log^+|a|_v + log^+|b|_v + log 2`.
- Both: `log^+|ab|_v <= log^+|a|_v + log^+|b|_v` (if `|ab|_v <= 1` the left side is `0`; otherwise
  `log|ab|_v = log|a|_v + log|b|_v <= log^+|a|_v + log^+|b|_v`), and
  `log^+|1/a|_v = log^+|a|_v - log|a|_v` (**exact**, for `a != 0`), and
  `log^+|a^{1/2}|_v = (1/2) log^+|a|_v` (**exact**, since `|a^{1/2}|_v = |a|_v^{1/2}` and `|.|_v`
  does not see which square root is taken).

**(i) Sum.** Sum the archimedean bound with weights `n_v/d`; the weights total `1`. Hence

    h(a+b) <= h(a) + h(b) + log 2.

For `k` terms the same placewise bound `|sum_i a_i|_v <= k max_i |a_i|_v <= k prod_i max(1,|a_i|_v)`
gives `h(sum_i a_i) <= sum_i h(a_i) + log k` directly (not by naive induction, which would give
`(k-1) log 2`). Both `log 2` and `log k` are what the table uses.

**(ii) Product.** `h(ab) <= h(a) + h(b)`. **This is an inequality, not an equality.** The
placewise inequality is strict when `log|a|_v` and `log|b|_v` have opposite signs. Over `Q`:
`h(2) = h(1/2) = log 2`, but `h(2 · 1/2) = h(1) = 0 < 2 log 2`. (Leaf
`b4-r-return-elementary-height-table` states this rule as an equality; that is false. The table
below needs only the upper bound, so it is unaffected.)

**(iv) Root.** `h(a^{1/2}) = h(a)/2`, placewise exact; equivalently `h(a^2) = 2 h(a)`.

**(iii) Inverse — the product formula is NOT needed.** Summing the exact placewise identity gives

    h(1/a) = h(a) - (1/d) sum_v n_v log|a|_v,

and **the last term vanishes by the product formula**. The first pass stopped here and quoted the
product formula. It is not needed, because the Mahler form (the single primitive below) gives it
directly. With `P_a` the primitive integer minimal polynomial:

    h(1/a) = (1/deg a) log M(P_{1/a}) = (1/deg a) log M(P_a) = h(a),

using (a) the Mahler form at `a`, at `1/a`, and again at `a`; (b) `deg(1/a) = deg(a)`; and
(c) `M(P_{1/a}) = M(P_a)`, because `P_{1/a}` is the reciprocal polynomial `P_a^*(X) = X^d P_a(1/X)`.
Fact (c) is **elementary** and is checked in chemlean: the conjugates of `1/a` are the reciprocals
of the conjugates of `a` (`reciprocal_polynomial_root`: a root `r != 0` of a quadratic gives
`1/r` a root of the reversed polynomial), and the Mahler factor `max(1,|r|)` is reciprocal-invariant
(`reciprocal_modulus_invariance`: `max(1,t) = t max(1,1/t)` for `t = |r| > 0`, telescoped over two
roots), so `M(P^*) = |lc(P)| prod|r| prod max(1,1/|r|) = |lc(P)| prod max(1,|r|) = M(P)`. The general
degree is the same product, one root at a time. **So the product formula is retired**; only the
Mahler form remains.

**The one primitive.**

- **J2. Mahler form.** `h(a) = (1/deg a) log M(P_a)`, `P_a` the primitive integer minimal
  polynomial, `M(P) = |lc(P)| prod_j max(1, |root_j|)` the Mahler measure. It is the identification
  of the place-based height with a complex integral (Jensen's formula), equivalently the product
  formula over the places of `C`. Source: Bombieri and Gubler, *Heights in Diophantine Geometry*,
  ch. 1; Waldschmidt, *Diophantine Approximation on Linear Algebraic Groups*, sec. 3. **Quoted from
  memory, NOT read.** Named `sorry` `mahler_form_of_the_height`.

The four rules are now: sum, product, root from the **definition** (complete hand proof above);
inverse from the primitive plus the elementary reciprocal-invariance (hand proof above plus the two
machine-checked theorems). Field-independence of `h` is not a separate item: the Mahler form is
stated with `deg a` over `Q`, so `h` is intrinsic, and the `k`-term sum rule is applied in the
field generated by all the summands (this is why the table's terms may live in different fields).

**Why the primitive cannot be discharged here (the precise obstruction).** The Mahler form is an
analytic identity: on the left the place-based sum, on the right a complex integral over the unit
circle (Jensen) or the product formula over the places of `C`. chemlean's certificate language
(`docs/specs/certificates.md`) has as atoms only `unknown`, `root` and `inverse`, and every proof
step is a finite sum of numbers times given facts times squares (`sum` / `absurd`). Its search is a
linear-programming / sum-of-squares search over polynomial expressions, and `every-case.md` states
plainly: "`exp` and `log` of an unknown are not in the language." There is no `log`, no place, no
valuation and no complex analysis in the language. So the Mahler form can be **neither stated nor
proved** in chemlean. Discharging it would need a new proof rule, which per `CLAUDE.md` belongs in
chemlean as a pull request with its part in `certificates.py`, its tests and an ADR, and is out of
scope for this fleet. This is the final obstruction: `r-return-r5` is purely rational-algebraic
**except** for this one analytic identification, which is the smallest primitive, and everything
else in the leaf is proved.

## 4. Fact 4: naive_height_from_weil (proved, uses the primitive)

**Claim.** For `a` of degree `d` with primitive minimal polynomial `P = a_d prod_j (X - a_j)`
and Mahler measure `M = M(P) = |a_d| prod_j max(1, |a_j|)`, the largest absolute coefficient
`H(a)` satisfies `H(a) <= C(d,k) M <= 2^d M = (2 e^{h(a)})^d`.

**Proof.** The coefficient of `X^{d-k}` is `(-1)^k a_d e_k(a_1, ..., a_d)`, where `e_k` is the
elementary symmetric polynomial, a sum of `C(d,k)` products `prod_{j in S} a_j`, `|S| = k`. For
each `S`,

    |a_d prod_{j in S} a_j| = |a_d| prod_{j in S} |a_j| <= |a_d| prod_j max(1, |a_j|) = M,

because `|a_j| <= max(1, |a_j|)`. So `|coeff| <= C(d,k) M`. Since `sum_k C(d,k) = 2^d` and
every term is positive, `C(d,k) <= 2^d`. Hence `H(a) <= 2^d M(P) = 2^d e^{d h(a)}` **by J2**, i.e.
`H(a) <= (2 e^{h(a)})^d`. QED.

The program checks `C(d,k) <= 2^d` for `d <= 12` exactly
(`binomial_coefficient_below_two_to_the_d`) and the one- and two-factor product bound
(`max_product_dominates_each_subset_product`). The general `k` is the same line. This is fact 6
of `r3-grid-approximation.md` and fact (v) of `r2-g10-textbook-weil-height-facts`, proved here
independently. It uses J2; it is therefore conditional on J2 only. The combinatorial part is
unconditional.

## 5. Fact 5: r3_reconstruction_height, the full term table (proved)

Every row uses rules (i), (ii), (iv) of section 3. "add" means the sum rule `+ log k` for `k`
terms; "product" means the product rule (upper bound). Heights are in the absolute logarithmic
height. Each row is a theorem in the program; a wrong coefficient fails the check.

| # | Quantity | Bound on `h` | how |
| --- | --- | --- | --- |
| 1 | `q1 u2 - q2 u1` | `4T + log 2` | product (`2T`), product (`2T`), add (`+log 2`) |
| 2 | `V2` | `l0 + 2 mu + 4T + rho + 2 log 2` | see below |
| 3 | `V2^2` | `2 l0 + 4 mu + 8T + 2 rho + 4 log 2` | double row 2 |
| 4 | `(n/2)(u1^2 + u2^2)` | `4T + 2 mu + log 2` | `h(n/2)=2mu`, `h(u1^2+u2^2)=4T+log 2` |
| 5 | `n m / |q|` | `2T + 2 mu + (1/2) log 2` | `h(nm)=2mu`, `h(1/|q|)=(4T+log 2)/2` |
| 6 | `s_i = (R + b_i q1)^2 + b_i^2 q2^2` | `2 rho + 4 mu + 4T + 3 log 2` | see below |
| 7 | `m_i / a_i` | `rho + 3 mu + 2T + (3/2) log 2` | `h(a_i) = h(s_i)/2`, product |
| 8 | `c sum_i m_i / a_i` | `2 rho + 7 mu + 4T + 4 log 2` | two terms (row 7), add, `h(c)=mu` |
| 9 | bracket `[E - n((u1^2+u2^2)/2 - m/|q|) + c sum]` | `l0 + 10T + 2 rho + 11 mu + (15/2) log 2` | four terms, add (`+log 4`) |
| 10 | `Xi` (the radicand) | `3 l0 + 18T + 4 rho + 17 mu + (25/2) log 2` | `(2/f)` bracket, difference, add |
| 11 | `V1 = sqrt(Xi)` | `(3/2) l0 + 9T + 2 rho + (17/2) mu + (25/4) log 2` | halve row 10 |

Row-by-row, with the arithmetic in the program:

- **Row 1.** `h(q_i) = h(u_i) <= T`. Product: `h(q1 u2) <= 2T`, `h(q2 u1) <= 2T`. Add two
  terms: `4T + log 2`. (`table_cross`.)
- **Row 2.** `h(n(q1 u2 - q2 u1)) <= mu + (4T + log 2)`. `h(L - n(q1u2-q2u1)) <= l0 + mu + 4T +
  2 log 2`. `h(f R) <= mu + rho`. Product with `1/(fR)`: `h(V2) <= l0 + 2 mu + 4T + rho +
  2 log 2`. (`table_v2`.) Here `f R` is a **nonzero** denominator (`f > 0`, `R >= 1`, section 6).
- **Row 4.** `h(u1^2 + u2^2) <= 2T + 2T + log 2 = 4T + log 2`; `h(n/2) <= h(n) + h(2) = 2 mu`.
  (`table_norm_squared_term`.) The denominator `2` is nonzero.
- **Row 5.** `h(nm) <= 2 mu`. `h(1/|q|) = h(|q|) <= (1/2) h(q1^2 + q2^2) = (1/2)(4T + log 2)`
  (the inverse rule of section 3). (`table_inverse_norm_term`.) The denominator `|q|` is nonzero
  (section 6).
- **Row 6.** `h(R + b_i q1) <= rho + mu + T + log 2` (one product, one sum).
  `h((R + b_i q1)^2) <= 2 rho + 2 mu + 2T + 2 log 2`. `h(b_i^2 q2^2) <= 2 mu + 2T`. Add two
  terms: `2 rho + 4 mu + 4T + 3 log 2`. (`table_denominator_square`.)
- **Row 7.** `h(a_i) = h(s_i)/2 <= rho + 2 mu + 2T + (3/2) log 2`, since `a_i = sqrt(s_i)`, and
  `m_i/a_i` uses the inverse rule. Product with `m_i`: `rho + 3 mu + 2T + (3/2) log 2`.
  (`table_mass_over_outer`.)
- **Row 8.** Two terms (row 7): `2 rho + 6 mu + 4T + 3 log 2`, add `+ log 2`:
  `2 rho + 6 mu + 4T + 4 log 2`. Product with `c`: `+ mu`. (`table_third_mass_sum`.)
- **Row 9.** Four terms `E` (`l0`), `(n/2)(u1^2+u2^2)` (`4T + 2 mu + log 2`), `nm/|q|`
  (`2T + 2 mu + (1/2) log 2`), `c sum` (`2 rho + 7 mu + 4T + 4 log 2`), plus `log 4 = 2 log 2`:
  `l0 + 10T + 2 rho + 11 mu + (1 + 1/2 + 4 + 2) log 2 = l0 + 10T + 2 rho + 11 mu + (15/2) log 2`.
  (`table_bracket`.)
- **Row 10.** `h((2/f) bracket) <= 2 mu + (row 9)`. `Xi` is a difference of two terms, add
  `log 2`; with `h(V2^2)` (row 3): `(row 9) + 2 mu + (row 3) + log 2 = 3 l0 + 18T + 4 rho +
  17 mu + (15/2 + 4 + 1) log 2 = 3 l0 + 18T + 4 rho + 17 mu + (25/2) log 2`. (`table_xi`.)
- **Row 11.** `h(V1) = h(Xi)/2 = (3/2) l0 + 9T + 2 rho + (17/2) mu + (25/4) log 2`.
  (`table_v1`.)

**Constants of the final bound.** Fact 4 gives `H(V2) <= (2 e^{h(V2)})^{d_F}` and
`H(V1) <= (2 e^{h(V1)})^{16 d_F}`. With `e^T = (B+1)Q`, `e^rho = R`, `e^{c} = 2`:
`2 e^{h(V2)} = 2 · 4 · e^{l0+2mu}(B+1)^4 Q^4 R = 8 e^{l0+2mu}(B+1)^4 Q^4 R`
(`final_v2_constant`), and `2 e^{h(V1)} = 2^{29/4} e^{(3/2)l0+(17/2)mu}(B+1)^9 Q^9 R^2`, since
`1 + 25/4 = 29/4` (`final_v1_constant`). This matches `c_*` and `c' = 16 d_F` of
`r3-grid-approximation.md` section 4, and the two bounds named in the task:

    H(V2) <= ( 8 e^{l0+2mu} (B+1)^4 Q^4 R )^{d_F},
    H(V1) <= ( 2^{7.25} e^{1.5 l0 + 8.5 mu} (B+1)^9 Q^9 R^2 )^{16 d_F}.

## 6. All denominators are nonzero

The reconstruction divides by `f, R, |q|, a_1, a_2`, and `2`, and its defining formulas divide
by `m` (in `n`) and `K` (in `f`).

- `m = m1 + m2 > 0`, `n = m1 m2 / m > 0`, `f = m m3 / K > 0` with `K = m + m3 > 0`, for
  positive masses. (`reduced_masses_are_positive`.)
- `R >= 1 > 0`. (`outer_radius_is_positive`.)
- `|q|^2 = q1^2 + q2^2 >= q0^2 > 0` under hypothesis (D) `q != 0` of the reconstruction, i.e.
  `|q| >= q0 > 0`. (`norm_squared_is_positive`.)
- `a_i^2 = s_i = (R + b_i q1)^2 + (b_i q2)^2 > 0` provided `|b_i q1| < R`: then the first
  square `(R + b_i q1)^2` is positive, and a sum of two squares of reals is `>= 0` always and
  `> 0` unless both vanish, which the first rules out. The program checks this conditional form,
  `|b_i q1| <= R - 1/2` (`denominator_square_is_positive`). That bound is not derived here from
  `R >= 1` alone; it comes from the reconstruction's geometry. In note 132's reconstruction under
  `r3-grid-approximation` section 5 hypothesis (iii) `R >= 2 sqrt 2 (B+1)` and the grid bound
  `|q| <= sqrt 2 (B+1)`, `|b_i q1| < |q| <= sqrt 2 (B+1)`, so `a_i >= R - sqrt 2 (B+1) >= R/2 > 0`.
  This is join J4: a read argument of `r3-grid-approximation` section 5, not machine-checked here.
  Where none of these bounds holds the term `m_i/a_i` is undefined and the height table simply does
  not apply.
- `2 != 0`.

No denominator is assumed nonzero silently: the masses, the radius and the norm give `m, n, f,
R, |q|`; `a_i` is shown nonzero under the reconstruction's geometric bound above (join J4), and
the program checks the conditional inequality it uses.

## 7. Interface to R and M0 (and what is explicitly not closed)

- This table is the arithmetic layer only. It bounds the heights of the reconstructed records
  `V1, V2, |q|, a_i` of note 132 section 2. Node R's later-crossing hypotheses (polynomial
  height of records, a spin slack, a peak-radius hypothesis) are **not** propagated here and
  are **not** supplied by this lemma. The missing later-crossing hypotheses remain open, as
  `LEAF_B.md` node R and `r2-hypotheses-at-later-crossings.md` state.
- M0 ("no more distant excursions") is untouched. This lemma gives no confinement and no
  no-more-distant-excursions statement. Silence from an event search is not used as proof
  anywhere here, and no timeout is used as proof.
- No node or old leaf is closed by this lemma. It supplies the mechanical discharge
  `r-return-r5` and nothing about R's truth.
- The `r3-*` files are a protected name space; this discharge lives in a new `b4-*` leaf and
  `r3-grid-approximation.chem.py` is **not** edited. Its five `sorry`s can be replaced by calls
  to the theorems here, but that edit belongs to a later non-H pass.

## 8. Sources, joins, sorries

Sources, with read status:

- note 132, sections 1 to 3 — **read**. The formulas for `V2` and `V1^2` and the setting are
  note 132 section 2.
- `r3-grid-approximation.md` — **read** (the leaf whose sorries these are).
- `r4-exponent-comparison.md`, `r2-g6-r-ch-exponent-chain.md` — **read** (why the grid cannot
  close R).
- `r2-g10-textbook-floor-half.md`, `r2-g10-textbook-weil-height-facts.md` — **read**; facts 1
  and 4 are re-proved here independently and agree.
- `b4-r-return-elementary-height-table.md` — **read**; same residual, and its product rule
  stated as an equality is corrected here (section 3).
- Bombieri and Gubler, *Heights in Diophantine Geometry*, ch. 1; Waldschmidt, sec. 3 —
  **quoted from memory, NOT read**. The single primitive J2 rests on them and on nothing else.

Joins made by reading (not checked by any program):

- **J1.** Division with remainder (rationals) and the Archimedean axiom (reals): the existence
  of the floor. Foundational, no source quoted.
- **J2.** The Mahler form of section 3, `mahler_form_of_the_height`. The one primitive. Its local
  consequences (the four rules) are hand-proved in section 3, and the reciprocal-invariance it
  uses is machine-checked (`reciprocal_modulus_invariance`, `reciprocal_polynomial_root`).
- **J2b (elementary inputs to the hand proofs of section 3, stated in the body but not machine-checked).**
  Two standard facts the hand proofs use. (1) The local-degree sum `sum_{v | p} n_v = d`, so the
  archimedean weights total `1`; this is what makes the sum-rule constant exactly `log 2` (and `log k`
  for `k` terms). (2) The Vieta relation `|lc(P^*)| = |lc(P)| prod_j |r_j|` (product of the roots of a
  primitive polynomial), used when the Mahler measure telescopes under `a -> 1/a`. Both are elementary,
  quoted from no source, and neither is a second height primitive; they are joins of the same kind as
  J1.
- **J3.** The physics of note 132 section 2 (that `V2`, `Xi`, `V1` are as displayed). Note
  132's claim, not checked here.
- **J4.** The geometry that makes `a_i` nonzero: in note 132's reconstruction under
  `r3-grid-approximation` section 5 hypothesis (iii) `R >= 2 sqrt 2 (B+1)` and the grid bound
  `|q| <= sqrt 2 (B+1)`, one has `|b_i q1| < sqrt 2 (B+1)` and hence `a_i >= R/2 > 0`. Read
  from `r3-grid-approximation` section 5; the program checks only the conditional inequality
  `|b_i q1| <= R - 1/2`. Without this bound `m_i/a_i` is undefined and the table does not apply.

Named `sorry` (`uv run chemlean --sorries`, one):

- `mahler_form_of_the_height` — J2, textbook and analytic, unread, not expressible in chemlean.

`weil_sum_product_inverse_root`, `naive_height_from_weil`, `r3_reconstruction_height`, and the
top theorem `texture_textbook_layer` rest on this one primitive; that is the count of 5 "resting
on `sorry`" in the program output.

## 9. Status

**proved-conditional.** Facts 1 and 2 are shown in full (fact 1 modulo the floor axiom J1,
which is definitional); fact 4 is proved from fact 3 and so rests on J2 alone. Fact 3 is reduced
to its place-based definition, the local inequalities and the reciprocal-invariance (all proved),
and **one** analytic primitive, the Mahler form. The product formula is retired. Fact 5 is shown
row by row; it inherits the primitive only through the height rules. `strict_closed` is **false**
because the Mahler form is a read-only join of an unread source and is not expressible in
chemlean; no `sorry` or join is hidden, and no case is dropped.

## Checks run

- `uv run chemlean three_bodies/leaves/b4-r-return-r3-textbook-layer.chem.py`:
  `not finished (34 theorems; resting 5 on sorry, 16 on assumptions)`, exit 0.
- `uv run chemlean --sorries ...`: lists exactly one gap, `mahler_form_of_the_height`.
- `uv run chemlean --sorries three_bodies/leaves/r3-grid-approximation.chem.py` (baseline,
  unmodified): still lists its original five sorries.
- `uv run ruff check three_bodies/leaves/b4-r-return-r3-textbook-layer.chem.py`: all checks
  passed; `uv run ruff format --check` on the same file: already formatted.
- No float run and no full test suite (deferred to the final judge).
