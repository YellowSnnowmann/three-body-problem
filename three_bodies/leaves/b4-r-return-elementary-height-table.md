# b4-r-return-elementary-height-table

Serves node R and M0 (`LEAF_B.md`) as the arithmetic layer only. Covers residual ID
`r-return-r5`. Files: this note and
[`b4-r-return-elementary-height-table.chem.py`](b4-r-return-elementary-height-table.chem.py).

Status: **proved-conditional.** Facts 1, 2 and 4 are shown in full (modulo the floor axiom
J1, which is the existence of the floor function itself). Fact 3 is reduced to its definition
plus two textbook items I did **not** read (the product formula and the Mahler form), which
stand as the two named `sorry`s in the program. Fact 5, the full V1/V2 term table, is shown
row by row. The program reports `not finished (33 theorems; resting 5 on `sorry`, 12 on
assumptions)`; `--sorries` lists two, `product_formula` and `mahler_form_of_the_height`.

**What this lemma is not.** These are standalone arithmetic facts. They are **not** evidence
for node R and do not resurrect the grid contradiction. The grid route to R is dead: leaf
`r3-grid-approximation` needs the hypothesis (CH) `C(H) < H`, and leaves
`r2-g6-r-ch-exponent-chain` and `r4-exponent-comparison` refute it (`C(H) > 2H + 5`). The
table bounds the *height* of reconstructed records; it says nothing about whether R's
hypotheses are ever met, and it does not close R or M0.

## 0. What is asked, and the headline

The five obligations, all `sorry` steps of `r3-grid-approximation.chem.py`:

1. `nearest_integer_exists` — a nearest integer within `1/2` exists (the floor).
2. `product_difference` — the triangle-inequality bound on a product difference.
3. `weil_sum_product_inverse_root` — the standard absolute-logarithmic-Weil-height rules.
4. `naive_height_from_weil` — the coefficient bound `H(a) <= 2^deg(a) M(a) = (2 e^h)^deg`.
5. `r3_reconstruction_height` — the full V1/V2 term table of note 132 section 2.

Facts 1, 2, 4 are finite and mechanical. Fact 3 is textbook. Fact 5 is the table.

## 1. Setting

Fix the reconstruction of note 132 section 2 (read, sections 1 to 3). Let
`X' = p/Q = (q1, q2, u1, u2)` be the grid point, `Y = (R, 0)`, `R` a positive integer.
Masses `m1, m2, m3` positive rational, `m = m1 + m2`, `n = m1 m2/m`, `K = m + m3`,
`f = m m3/K`, `c = m3`, `b1 = m2/m`, `b2 = -m1/m`, `|b_i| < 1`. `E, L` fixed algebraic. Then

    V2 = (L - n (q1 u2 - q2 u1)) / (f R),
    Xi = (2/f) [ E - n ((u1^2+u2^2)/2 - m/|q|) + c sum_i m_i/a_i ] - V2^2,
    V1 = sqrt(Xi),   a_i = sqrt((R + b_i q1)^2 + (b_i q2)^2),   |q| = sqrt(q1^2 + q2^2).

The joins J1 to J3 at the top of the program are the only things not checked by a program.
`T = log((B+1)Q)` bounds `h(q_i), h(u_i)`; `rho = log R`; `l0 = max(h(E), h(L))`;
`mu = max h` over the rational data `m1, m2, m3, m, n, f, c, b1, b2, 2, 1/2`; and `log 2`
is written `c` in the program. All of `T, rho, l0, mu` are at least `0`.

## 2. Fact 1: nearest_integer_exists (proved, modulo the floor axiom)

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
foundational; no source is quoted. They are not provable in this language because they are
the existence of the floor function itself. The program's scan over `M <= 40`, `|N| <= 120`
(`floor_half_on_many_rationals`) is evidence, not proof.

This is exactly the statement of `r3-grid-approximation.chem.py`'s `nearest_integer_exists`.
It is needed by the grid argument, whose real case (as `r2-g10-textbook-floor-half` records)
uses the real form.

## 3. Fact 2: product_difference (proved)

**Claim.** If `|a|, |b| <= B` and `|a - a'|, |b - b'| <= d`, then
`|a b - a' b'| <= B d + (B + d) d`.

**Proof.** The identity `a b - a' b' = a (b - b') + b' (a - a')` holds (`product_identity`).
First `|b'| <= |b| + |b - b'| <= B + d`. Then `|a (b - b')| <= B d` and
`|b' (a - a')| <= (B + d) d`. The triangle inequality gives the claim. The program splits
each bound into two one-sided inequalities (`product_difference_upper`, `..._lower`,
`product_difference`), each from two products of nonnegative givens. No `sorry`.

With `a = q1, a' = q1', b = u2, b' = u2'`, `B` the box bound and `d = delta` the grid error,
this is the `product_difference` of `r3-grid-approximation.chem.py`.

## 4. Fact 3: weil_sum_product_inverse_root (reduced; two unread items)

Let `K` be a number field of degree `d`, and let `v` run over its places, with local degree
`n_v = [K_v : Q_v]`. The absolute logarithmic Weil height is

    h(a) = (1/d) sum_v n_v log^+ |a|_v,    log^+ t = log max(1, t).

Only finitely many terms are nonzero for `a != 0`, and for each rational place `p`,
`sum_{v | p} n_v = d`.

**Local inequalities (proved by hand).**

- Non-archimedean `v`: `|a + b|_v <= max(|a|_v, |b|_v)`, so
  `log^+|a+b|_v <= log^+|a|_v + log^+|b|_v`.
- Archimedean `v`: `|a + b|_v <= |a|_v + |b|_v <= 2 max(|a|_v, |b|_v)`, and
  `max(|a|_v,|b|_v) <= max(1,|a|_v) max(1,|b|_v)`, so
  `log^+|a+b|_v <= log^+|a|_v + log^+|b|_v + log 2`.
- Both: `log^+|ab|_v = log^+|a|_v + log^+|b|_v` and, for `a != 0`,
  `log^+|1/a|_v = log^+|a|_v - log|a|_v` and `log^+|a^{1/2}|_v = (1/2) log^+|a|_v`
  (the second because `|·|_v` does not see which square root is taken).

**(i) Sum.** Sum the archimedean bound with weights `n_v/d`. The archimedean weights total
`sum_{v|infty} n_v / d = (r1 + 2 r2)/d = 1`, where `d = r1 + 2 r2`. Hence
`h(a+b) <= h(a) + h(b) + log 2`. For `k` terms the same recursion gives `+ log k`.

**(ii) Product.** `h(ab) = h(a) + h(b)` (equality).

**(iv) Root.** `h(a^{1/2}) = h(a)/2`.

**(iii) Inverse.** Summing `log^+|1/a|_v = log^+|a|_v - log|a|_v` gives
`h(1/a) = h(a) - (1/d) sum_v n_v log|a|_v`. The last term is `0` by the **product formula**.

So the only items not proved above are:

- **J2a. Product formula.** `sum_v n_v log|a|_v = 0` for `a != 0`. Textbook (Bombieri and
  Gubler, *Heights in Diophantine Geometry*, ch. 1; Waldschmidt). **Quoted from memory, NOT
  read in this pass.** Named `sorry` `product_formula`.
- **J2b. Mahler form.** `h(a) = (1/deg a) log M(P)`, `P` the primitive minimal polynomial;
  Jensen's formula plus Gauss's lemma. Same source. **Quoted, NOT read.** Named `sorry`
  `mahler_form_of_the_height`.

Nothing here rests on a source I read. The two items are stated as `sorry` and nothing is
claimed to close them. The reduction is strictly smaller than the original single `sorry`:
only the local inequalities (properties of absolute values) and monotonicity of `log` remain,
and those are proved above.

## 5. Fact 4: naive_height_from_weil (proved in full)

**Claim.** For `a` of degree `d` with primitive minimal polynomial `P = a_d prod_j (X - a_j)`
and Mahler measure `M = M(P) = |a_d| prod_j max(1, |a_j|)`, the largest absolute coefficient
`H(a)` satisfies `H(a) <= C(d,k) M <= 2^d M = (2 e^{h(a)})^d`.

**Proof.** The coefficient of `X^{d-k}` is `(-1)^k a_d e_k(a_1, ..., a_d)`, where `e_k` is the
elementary symmetric polynomial, a sum of `C(d,k)` products `prod_{j in S} a_j`, `|S| = k`.
For each `S`,

    |a_d prod_{j in S} a_j| = |a_d| prod_{j in S} |a_j| <= |a_d| prod_j max(1, |a_j|) = M,

because `|a_j| <= max(1, |a_j|)`. So `|coeff| <= C(d,k) M`. Since `sum_k C(d,k) = 2^d` and
every term is positive, `C(d,k) <= 2^d`. Hence `H(a) <= 2^d M(P) = 2^d e^{d h(a)}` by J2b, i.e.
`H(a) <= (2 e^{h(a)})^d`. QED.

The program checks `C(d,k) <= 2^d` for `d <= 12` exactly
(`binomial_coefficient_below_two_to_the_d`) and the one- and two-factor product bound
(`max_product_dominates_each_subset_product`). The general `k` is the same line. This is
fact 6 of `r3-grid-approximation.md` and fact (v) of `r2-g10-textbook-weil-height-facts`,
proved here independently. It uses J2b; it is therefore conditional on J2b only. The
combinatorial part is unconditional.

## 6. Fact 5: r3_reconstruction_height, the full term table (proved)

Every row uses facts (i), (ii), (iv) of section 4. "add" means the sum rule `+ log k` for `k`
terms; "product" means the product rule. Heights are in the absolute logarithmic height.
Each row is a theorem in the program; a wrong coefficient fails the check.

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

- **Row 1.** `h(q_i) = h(u_i) <= T`. Product: `h(q1 u2) = 2T`, `h(q2 u1) = 2T`. Add two terms:
  `4T + log 2`. (`table_cross`.)
- **Row 2.** `h(n(q1 u2 - q2 u1)) = mu + (4T + log 2)`. `h(L - n(q1u2-q2u1)) = l0 + mu + 4T +
  log 2 + log 2`. `h(f R) = mu + rho`. Product with `1/(fR)`: `h(V2) = l0 + 2 mu + 4T + rho +
  2 log 2`. (`table_v2`.) Here `f R` is a **nonzero** denominator (`f > 0`, `R >= 1`, section 7).
- **Row 4.** `h(u1^2 + u2^2) = 2T + 2T + log 2 = 4T + log 2`; `h(n/2) = h(n) + h(2) = 2 mu`.
  (`table_norm_squared_term`.) The denominator `2` is nonzero.
- **Row 5.** `h(nm) = 2 mu`. `h(1/|q|) = h(|q|) = (1/2) h(q1^2 + q2^2) = (1/2)(4T + log 2)`.
  (`table_inverse_norm_term`.) The denominator `|q|` is **nonzero** (section 7).
- **Row 6.** `h(R + b_i q1) = rho + mu + T + log 2` (one product, one sum).
  `h((R + b_i q1)^2) = 2 rho + 2 mu + 2T + 2 log 2`. `h(b_i^2 q2^2) = 2 mu + 2T`. Add two
  terms: `2 rho + 4 mu + 4T + 3 log 2`. (`table_denominator_square`.)
- **Row 7.** `h(a_i) = h(s_i)/2 = rho + 2 mu + 2T + (3/2) log 2`, since `a_i = sqrt(s_i)`.
  Product with `m_i`: `rho + 3 mu + 2T + (3/2) log 2`. (`table_mass_over_outer`.)
- **Row 8.** Two terms (row 7): `2 rho + 6 mu + 4T + 3 log 2`, add `+ log 2`:
  `2 rho + 6 mu + 4T + 4 log 2`. Product with `c`: `+ mu`. (`table_third_mass_sum`.)
- **Row 9.** Four terms `E` (`l0`), `(n/2)(u1^2+u2^2)` (`4T + 2 mu + log 2`), `nm/|q|`
  (`2T + 2 mu + (1/2) log 2`), `c sum` (`2 rho + 7 mu + 4T + 4 log 2`), plus `log 4 = 2 log 2`:
  `l0 + 10T + 2 rho + 11 mu + (1 + 1/2 + 4 + 2) log 2 = l0 + 10T + 2 rho + 11 mu + (15/2) log 2`.
  (`table_bracket`.)
- **Row 10.** `h((2/f) bracket) = 2 mu + (row 9)`. `Xi` is a difference of two terms, add
  `log 2`; with `h(V2^2)` (row 3): `(row 9) + 2 mu + (row 3) + log 2 = 3 l0 + 18T + 4 rho +
  17 mu + (15/2 + 4 + 1) log 2 = 3 l0 + 18T + 4 rho + 17 mu + (25/2) log 2`. (`table_xi`.)
- **Row 11.** `h(V1) = h(Xi)/2 = (3/2) l0 + 9T + 2 rho + (17/2) mu + (25/4) log 2`.
  (`table_v1`.)

**Constants of the final bound.** Fact 4 gives `H(V2) <= (2 e^{h(V2)})^{d_F}` and
`H(V1) <= (2 e^{h(V1)})^{16 d_F}`. With `e^T = (B+1)Q`, `e^rho = R`, `e^{c} = 2`:
`2 e^{h(V2)} = 2 \cdot 4 \cdot e^{l0+2mu}(B+1)^4 Q^4 R = 8 e^{l0+2mu}(B+1)^4 Q^4 R`
(`final_v2_constant`), and `2 e^{h(V1)} = 2^{29/4} e^{(3/2)l0+(17/2)mu}(B+1)^9 Q^9 R^2`, since
`1 + 25/4 = 29/4` (`final_v1_constant`). This matches `c_*` and `c' = 16 d_F` of
`r3-grid-approximation.md` section 4.

## 7. All denominators are nonzero

The reconstruction divides by `f, R, |q|, a_1, a_2`, and `2`, and its defining formulas divide
by `m` (in `n`) and `K` (in `f`).

- `m = m1 + m2 > 0`, `n = m1 m2 / m > 0`, `f = m m3 / K > 0` with `K = m + m3 > 0`, for
  positive masses. (`reduced_masses_are_positive`.)
- `R >= 1 > 0`. (`outer_radius_is_positive`.)
- `|q|^2 = q1^2 + q2^2 >= q0^2 > 0` under hypothesis (D) `q != 0` of the reconstruction, i.e.
  `|q| >= q0 > 0`. (`norm_squared_is_positive`.)
- `a_i^2 = s_i = (R + b_i q1)^2 + (b_i q2)^2 > 0`: with `|b_i| < 1` and `R >= 1` the first
  square `(R + b_i q1)^2` is positive once `|q1| < R`; a sum of two squares of reals is
  `>= 0` always and `> 0` unless both vanish, which the first rules out for `R >= 1`.
  (`denominator_square_is_positive`, shown for `|b_i q1| <= R - 1/2`.)
- `2 != 0`.

No denominator is assumed nonzero silently: each is shown from positivity of the masses, of the
radius, and of the norm.

## 8. Interface to R and M0 (and what is explicitly not closed)

- This table is the arithmetic layer only. It bound the heights of the reconstructed records
  `V1, V2, |q|, a_i` of note 132 section 2. Node R's later-crossing hypotheses (polynomial
  height of records, a spin slack, a peak-radius hypothesis) are **not** propagated here and
  are **not** supplied by this lemma. The missing later-crossing hypotheses remain open, as
  `LEAF_B.md` node R and `r2-hypotheses-at-later-crossings.md` state.
- M0 ("no more distant excursions") is untouched. This lemma gives no confinement and no
  no-more-distant-excursions statement. Silence from an event search is not used as proof
  anywhere here, and no timeout is used as proof.
- No node or old leaf is closed by this lemma. It supplies the mechanical discharges
  `r-return-r5` and nothing about R's truth.

## 9. Sources, joins, sorries

Sources, with read status:

- note 132, sections 1 to 3 — **read**. The formulas for `V2` and `V1^2` and the setting are
  note 132 section 2.
- `r3-grid-approximation.md` — **read** (the leaf whose sorries these are).
- `r4-exponent-comparison.md` — **read** (why the grid cannot close R).
- `r2-g10-textbook-floor-half.md`, `r2-g10-textbook-weil-height-facts.md` — **read**; facts 1
  and 4 are re-proved here independently and agree.
- Bombieri and Gubler, *Heights in Diophantine Geometry*, ch. 1; Waldschmidt — **quoted from
  memory, NOT read**. Facts J2a and J2b rest on them and on nothing else.
- No external source is quoted and relied on except J2a, J2b, and both are marked unread.

Joins made by reading (not checked by any program):

- **J1.** Division with remainder (rationals) and the Archimedean axiom (reals): the existence
  of the floor. Foundational, no source quoted.
- **J2.** The two textbook items of fact 3 (product formula, Mahler form):
  `product_formula`, `mahler_form_of_the_height`.
- **J3.** The physics of note 132 section 2 (that `V2`, `Xi`, `V1` are as displayed). Note
  132's claim, not checked here.

Named `sorry`s (`uv run chemlean --sorries`, two):

- `product_formula` — J2a, textbook, unread.
- `mahler_form_of_the_height` — J2b, textbook, unread.

`weil_sum_product_inverse_root`, `naive_height_from_weil`, `r3_reconstruction_height`, and
the top theorem `b4_r_return_elementary_height_table` rest on these two; that is the count of
5 "resting on `sorry`" in the program output.

## 10. Status

**proved-conditional.** Facts 1, 2 and 4 are shown in full (fact 1 modulo the floor axiom J1,
which is definitional; facts 2 and 4 unconditional). Fact 3 is reduced to its definition, the
local inequalities (proved by hand), and two unread textbook items. Fact 5 is shown row by
row; it inherits fact 3's two items only through the height rules. `strict_closed` is **false**
because the product formula and the Mahler form are read-only joins of an unread source; no
`sorry` or join is hidden, and no case is dropped.

## Checks run

- `uv run chemlean three_bodies/leaves/b4-r-return-elementary-height-table.chem.py`:
  `not finished (33 theorems; resting 5 on sorry, 12 on assumptions)`.
- `uv run chemlean --sorries ...`: lists `product_formula` and `mahler_form_of_the_height`.
- No float run, no full test suite, no `ruff`, by instruction.
