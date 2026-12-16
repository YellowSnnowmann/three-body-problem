# h4-k2-graph-twist-free-c4. The C^4 norm of the chart error, free of the twist

New-math leaf. It serves core k2-graph and closes the open sublemma of
[r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md) section 8. Program:
[h4-k2-graph-twist-free-c4.totum.py](h4-k2-graph-twist-free-c4.totum.py).

**Verdict: proved-conditional.** Under (H1)-(H6) of section 1,

    ||phi||_C4 <= C4(kappa) (eps + ||rho/rho_min - 1||_C4),      C4(kappa) = C kappa^4,

with `C` depending on the order only, free of `p` and `d`. The twist `M` does not appear, and the bound
is **linear** in `eps = ||e||_C5` and in `eta_4 = ||rho/rho_min - 1||_C4`. `strict_closed` is **not** met:
three inputs are read rather than derived here **and** the two hypotheses J-area and J-flux are open for
the real map (section 8). The one genuine *mathematical* ingredient beyond the previous passes is the
**cap** (5) on the `lambda`-derivatives of `e2`, re-derived here in full; section 7 shows it is exactly
what removes the previous pass's condition `eps + eta_4 <= C kappa^3 m`, and that without the cap the
reduction genuinely fails (numeric evidence, section 7).

## 0. What this pass does

It re-derives the whole argument from the definitions rather than quoting an earlier reduction, and it
makes three things explicit that the earlier passes left as a single line:

1. **The `lambda`-derivative induction for `e2`, orders `b = 1, 2, 3, 4`** (section 3c). The earlier
   leaf wrote orders `3, 4` as "the same argument". Here each order is differentiated out, so the density
   index that enters (`eta_b`, `b <= 4`) is visible.
2. **The `F1` block analysis through `F1 = e2 Q`** (section 4b), which is what makes the `j`-derivatives
   carry the extra `1/m`. The direct Faa di Bruno blocks of `omega0(j + e2) - omega0(j)` do not: they
   contain the block `omega0'(j+e2)(1 + e2_j)/m`, of size `2 kappa`, and this must be cancelled by the
   difference structure.
3. **The word-coefficient bound** (section 5), including the correction that scaled `l`-derivatives of
   the chart coefficient `c_l` are `O(eps)`, not `O(eps/m)` as an earlier line said. The conclusion
   (an order constant) is unchanged, because `eps <= 1`.

The previous pass's residual ("the order-4 term `omega0''(e2_ll)^2` needs `eps + eta_4 <= C kappa^3 m`")
is **withdrawn**: the term is bounded by `C kappa^4 (eps + eta_4)` with no condition on `eta_4`, because
`|e2_ll| <= eps` by (H2). Section 7 gives the check and the numeric evidence.

## 1. Setting, hypotheses, statement

`S^1 = R/Z`, `I0 = {|j - 7/2| <= 2/5}`, `U = S^1 x I0`, `j = t/d`. The return map is
`G(l, j) = (l + omega0(j) + e1, j + e2)`, with `l` the angle and `e = (e1, e2)` 1-periodic in `l`.

- **(H1) the twist.** `omega0` is `C^5` on `I0`, `m = min |omega0'| >= 11`, `M = max_{1<=k<=5} sup |omega0^(k)|`,
  `kappa = M/m >= 1`, and `kappa <= 6` (J-twist).
- **(H2) the error.** `e` is `C^5` on `U`, `eps = ||e||_C5 <= 1/100`.
- **(H3) the chart.** `r = omega0(j) + e1 - n - gamma0`, `r_j = omega0' + e1_j`, `r_l = e1_l`,
  `|r_j| >= m - eps >= m/2`; `Psi = (l, r)`, `Phi = Psi^-1 = (l, J)`, `phi = F o Phi`,
  `F = omega0(j + e2) - omega0(j) + e1(G) - e1`.
- **(H4) J-area.** `G` preserves `mu = rho dl^dj`, `rho` in `C^4`, `rho >= 1`, `eta = rho - 1`,
  `eta_k = ||eta||_Ck`, and `G` is **orientation-preserving**: `det DG = +rho/rho(G)` (this is
  (H4') of section 8; it holds for the real symplectic Poincare map but is not a consequence of measure
  preservation alone).
- **(H5) J-flux.** Zero flux through every circle `{j = j0}` of the band.
- **(H6) near-constant density.** `eps + ||eta||_C0 <= 1/2`. This is exactly what Lemma F needs
  (`delta + N <= 1/2` there); it is the parent's regime.

**Claim.** `||phi||_C4 <= C4(kappa)(eps + eta_4)` on `|r| <= 2`, with `C4(kappa) = C kappa^4` and `C` an
order constant.

The `C^k` norm is the recursive one of r2-g4-c4-composition-bound (J3): `||f||_C0 = sup|f|`,
`||f||_Ck = sup|f| + sum_i ||d_i f||_C(k-1)`, the `d_i` the chart derivatives `d_l, d_r`. Any usual norm
is within an order constant, which is absorbed into `C`.

## 2. Scaled derivatives, and the chart operators

Write `D_j = m^-1 d_j`, `D_l = d_l`. A *scaled derivative* of order `k` is `D_j^a D_l^b`, `a + b = k`.
The chart operators are

    A = r_j^-1 d_j = c_j D_j,   c_j = m/r_j;     B = d_l|_r = d_l - (r_l/r_j) d_j = D_l - c_l D_j,  c_l = m e1_l/r_j,

so `d_r(g o Phi) = (A g) o Phi` and `d_l|_r(g o Phi) = (B g) o Phi` (chain rule: `J_r = 1/r_j`,
`J_l = -r_l/r_j = -e1_l/r_j`). Hence for `k >= 1`

    d_r^{a} d_l^{b} phi = (W F) o Phi,   W a word of length k = a + b in {A, B}.        (2)

**Chart coefficients.** `|c_j| <= 2` and `|c_j| >= 1/(2 kappa)` (`the_chart_coefficient_upper_bound`,
`the_chart_coefficient_lower_bound`); `|c_l| <= 2 eps` (`c_l_is_at_most_two_eps`). Every **scaled**
derivative of a coefficient is an order constant:

- `D_j c_j = -r_jj/r_j^2` with `|r_jj| <= M + eps <= 2M`, `|r_j| >= m/2`, so `|D_j c_j| <= 8 kappa/m`
  (`a_scaled_derivative_of_the_chart_coefficient_is_small`); with `m >= 11`, `kappa <= 6` this is
  `<= 48/11 < 5` (`the_word_coefficient_is_bounded`).
- `D_l c_j = -m e1_{jl}/r_j^2`, `|D_l c_j| <= 4 eps/m`; in general `|D^alpha c_j| <= C_alpha kappa/m`
  and `|D^alpha c_l| <= C_alpha eps` for `|alpha| >= 1` (the `c_l` rate is `eps`, not `eps/m`: the
  `D_l` derivative of `m e1_l/r_j` keeps the `m/r_j ~ 1` factor, so `D_l c_l = O(eps)`). Since
  `kappa/m < 1` and `eps <= 1`, **every factor is at most an order constant** — never a growing power of
  `kappa`. This is the fact that makes the word coefficient an order constant in section 5.

## 3. Bounds on `e2`: the area identity, the flux, and the cap

**(3a) The area identity.** `det DG = (1 + e1_l)(1 + e2_j) - (omega0' + e1_j) e2_l = rho/rho(G)`. So

    omega0' e2_l = (1 - rho/rho(G)) + e1_l + e2_j + e1_l e2_j - e1_j e2_l.                (3)

(`the_jacobian_identity`, scalar form.) With `T = 1 - rho/rho(G) = (eta(G) - eta)/(1 + eta(G))`,
`rho >= 1` gives `|T| <= |eta(G) - eta| <= 2 eta_0` (`the_area_defect_is_bounded_by_eta`); the mean value
theorem on the offset gives the sharp form `|T| <= eta_1 sup|e2|`
(`the_area_defect_is_at_most_eta1_times_E`). Both hold; (3c) uses the second.

**(3b) The flux sup bound.** `sup_U |e2| <= c (eps + eta_0)/m`. This is **Lemma F** of the decision leaf,
**read**; the program names it `the_flux_sup_bound_on_e2`. In one line: with zero flux the image circle is
a graph `j = g(l)`; the `mu`-area between `C0` and its image bounds the mean displacement by
`|Fl| + (delta + N) E` with `Fl = 0`; the oscillation of `e2` is at most `sup|e2_l|/4` (the mean distance
from a point of the circle is `1/4`); with `P = delta + 2N + N^2`, `delta <= eta_0`, `N <= eps`, this is
`E <= P/(2(m - N)) <= c(eps + eta_0)/m`. (H6) is the hypothesis `delta + N <= 1/2` that Lemma F carries.
The constant-drift map of the decision leaf shows the flux hypothesis cannot be dropped.

**(3c) The `lambda`-derivatives of `e2`, orders `1` to `4`.** From (3), `|r_j| |e2_l| <= |T| + 2 eps + eps^2`,
and with the crude `|T| <= 2 eta_0`:

    |e2_l| <= 4 (eps + eta_0)/m.                                                (4, b = 1)
    (`e2_lambda_is_order_eps_plus_eta_over_m`.)

Differentiating (3) once in `l`, with `tau(j,s) = (eta(j+s) - eta(j))/(1 + eta(j+s))` and
`T = tau(j, e2)`, `d_l T = tau_s(j, e2) e2_l`, `tau_s = eta'(j+e2)(1+eta(j))/(1+eta(j+e2))^2`, so
`|tau_s| <= eta_1(1 + eta_0) <= (3/2) eta_1` under (H6). Then

    r_j e2_ll = tau_s e2_l - r_{jl} e2_l + e1_{ll} + e2_{jl} + e1_{ll} e2_j + e1_l e2_{jl} - e1_{jl} e2_l,

with `|r_{jl}| = |e1_{jl}| <= eps`. Using `|tau_s e2_l| <= (3/2) eta_1 . 4(eps+eta_0)/m <= 6 eta_1/m`
(`the_sharp_area_defect_times_e2_lambda_is_small`) and `|e1_{ll}|, |e2_{jl}| <= eps`, `|r_j| >= m/2`:

    |e2_ll| <= 6 (eps + eta_1)/m.                                              (4, b = 2)
    (`e2_ll_is_order_eps_plus_eta_over_m`.)

**Orders `b = 3, 4` (differentiated out here).** Differentiate the `b = 2` identity once more. The only
sources of a new density derivative are the two terms carrying `tau_s` and `r_{jl}`:
`d_l(tau_s e2_l) = (eta''(j+e2) e2_l . (1+eta)/(1+eta(G))^2 + ...) e2_l + tau_s e2_ll`, whose leading
piece is `eta_2 . O((eps+eta_0)^2/m^2) + (3/2) eta_1 . O((eps+eta_1)/m)`, and `d_l(r_{jl} e2_l)` whose
leading piece is `e1_{jll} e2_l = O(eps(eps+eta_0)/m)`. Each remaining term is a `l`-derivative of an
order-`<= 2` derivative of `e`, hence `<= eps`, divided by `|r_j| >= m/2`. So

    |e2_lll| <= C_3 (eps + eta_2)/m.                                          (4, b = 3)

One more differentiation raises the density index again (the leading piece is `d_l^2 tau_s`, which
carries `eta_3`, times `e2_l`, plus `tau_s d_l^2 e2`):

    |d_l^4 e2| <= C_4 (eps + eta_3)/m <= C_4 (eps + eta_4)/m.                  (4, b = 4)

In every order the constants stay uniform in `m`, because the only `m`-dependence is `|r_j| >= m/2` in
the denominator and the `d_l^i r_j = d_l^i e1_j <= eps` factors in the numerator. The two orders
`b = 3, 4` are the named sorry `the_lambda_derivative_induction_for_e2`; `b = 1, 2` are the program
theorems above.

**(3d) The cap.** Each `d_l^b e2`, `b <= 4`, is a derivative of `e` of order `<= 4 <= 5`, so (H2) also
gives `|d_l^b e2| <= eps`. Together with (4):

    |d_l^b e2| <= min( eps , C_b (eps + eta_4)/m ),   0 <= b <= 4.              (5, the CAP)

(`the_lambda_derivatives_of_e2_are_capped`; `eta_b <= eta_4`.) For `b = 0` the two sides are (H2) and
the flux sup bound (3b). The cap is the ingredient that makes every order-`>= 2` Faa di Bruno block
(`p >= 2`, section 4c) close with **no** condition on `eta_4`.

**(3e) Every scaled `j`-derivative of `e2` is small.** `D_j^a D_l^b e2 = m^-a d_j^a d_l^b e2` with
`|d_j^a d_l^b e2| <= eps` (H2), so `|D_j^a D_l^b e2| <= eps/m^a <= eps/m` for `a >= 1`
(`the_scaled_j_derivative_of_e2_is_small`). The `M`-factors already inside `||e||_C5` are paid by `eps`;
this is why `||e||_C5` small (not `||e||_C1`) is the hypothesis.

## 4. Bounds on `F`

`F = F1 + F2`, `F1 = omega0(j + e2) - omega0(j)`, `F2 = e1(G) - e1`.

**(4a) `F1` through `Q`.** `F1 = e2 Q`, `Q = int_0^1 omega0'(j + t e2) dt`, `|Q| <= M = kappa m`. The
value is `|F1| <= |e2| |Q| <= c(eps+eta_0)/m . kappa m = c kappa(eps+eta_0)`
(`F1_is_kappa_times_eps_plus_eta`): the twist `M` is cancelled by the flux sup bound. This is why the
direct blocks of `omega0(j+e2) - omega0(j)` must be reorganized — the difference structure is what makes
`D_j F1` carry the small `e2`.

By Leibniz, `D^n F1 = sum_{n' + n'' = n} binom(n,n')(D^{n'}e2)(D^{n''}Q)`. Bound each factor by the **cap**
(5) or (3e): `|D^{n'}e2| <= mm` if `n' = 0` (value, `mm = min(eps, C(eps+eta_4)/m)`) or if `n'` is pure
`l`; and `<= eps/m` if `n'` carries a `j`. The `Q`-factor: `D_j Q = m^-1 int omega0''(j+te2)(1+te2_j)dt`,
`|D_j Q| <= 2 kappa`; `D_l Q = int omega0''(j+te2) t e2_l dt`, `|D_l Q| <= M . mm <= c kappa(eps+eta_0)`;
and by Faa di Bruno each further derivative costs at most one factor `kappa` (from `omega0^(k)`) and one
factor `mm` per `l`-derivative of `e2` inside (each `<= mm <= C(eps+eta_4)/m`), for
`|D^{n''}Q| <= C_{n''} kappa^{n''}` times `(eps+eta_4)` if it carries an `l`. Assembling, for `1 <= n <= 4`:

    |D^n F1| <= C_n kappa (eps + eta_4).                                       (6)

The exponent on `kappa` is at most **1** for `F1`. (Worst case, all-`l`, order `4`: the term `(D_l^4 e2) Q`
is `<= mm . M <= kappa m . C(eps+eta_4)/m = C kappa(eps+eta_4)`; and the term `e2 . D_l^4 Q <=
c(eps+eta_0)/m . C kappa m (eps+eta_4)/m <= C kappa(eps+eta_0)(eps+eta_4)/m <= C kappa(eps+eta_4)`.)

**(4b) `F2`.** `G = (l + omega0 + e1, j + e2)`. Its scaled derivatives: `D_j G_1 = (omega0' + e1_j)/m <= 2 kappa`,
`D_l G_1 = 1 + e1_l <= 1 + eps`, `D_j G_2 = (1 + e2_j)/m <= 2/m`, `D_l G_2 = e2_l <= mm`. Faa di Bruno
for `e1 o G`, with `|D^{|pi|}e1| <= eps`:

    |D^n F2| <= C_n kappa^n (eps + eta_n),    1 <= n <= 4.                     (7)

(`F2_is_kappa_to_the_k_times_eps_plus_eta`.) The pure-`l` blocks cost no `kappa` and give `<= C eps`; the
block with `n` `j`-slots is `e1^{(n)}(G)(D_j G_1)^n <= eps (2 kappa)^n`. The strong form `C_n eps kappa^n`
would need the pure-`l` factors of `G_2` to be `<= C kappa`, which fails for a wild density; (7) is the
honest bound, and the assembly needs only (7).

**(4c) `F`.** For `0 <= k <= 4`, combining (4a) and (7), `|D^k F| <= C_k kappa^k (eps + eta_k)`. The
exponent `k` on `kappa` is attained by `F2` (four `j`-derivatives), not by `F1`.

## 5. The word expansion and its coefficient bound

**Expansion.** A word `W` of length `k` in `{A, B}`, with `A = c_j D_j`, `B = D_l - c_l D_j`, expands as
`W = sum_{|alpha| <= k} C_alpha D^alpha`, each `C_alpha` a finite sum (number of terms `<= C^k`) of
products of at most `k` factors, each one a coefficient `c_j, c_l` or a scaled derivative `D^b c_j, D^b c_l`
(`1 <= |b| <= k`) differentiated by the operators to its left.

**Coefficient bound.** By section 2, `|c_j| <= 2`, `|c_l| <= 2 eps`, and every `D^b c_j` (`|b| >= 1`) is
`<= C_b kappa/m < 5`, every `D^b c_l` is `<= C_b eps <= 1/50`. With `m >= 11`, `kappa <= 6`, every factor
is at most the order constant `5`. Hence

    |C_alpha| <= C_k,       a constant depending on the order k only.          (8)
    (`the_word_coefficient_is_bounded`; the order induction is the sorry `the_order_induction_for_the_word_expansion`.)

This is the weight count of the Faa di Bruno leaf, in scaled coordinates: there each `j`-derivative was
priced at `M`, here at `kappa = M/m` because the `1/m` of `D_j` is kept. The coefficient is an **order
constant**, not `kappa^k` — this is the step that lowers the `kappa`-exponent from the earlier `2k` to `k`.

**Consequence.** For a word `W` of length `k`,

    |W F| <= C_k max_{|alpha| <= k} |D^alpha F| <= C_k kappa^k (eps + eta_k),   by (4c).   (9)

## 6. Composition and assembly

By (2), each mixed derivative `d_r^a d_l^b phi` is `(W F) o Phi` for one word `W` of length `k = a + b`;
the preimage of `|r| <= 2` lies in `U` (chart (a), section 1), so its sup over `|r| <= 2` is at most
`sup_U |W F|` (`the_faa_di_bruno_composition`, sorry). With (9),

    |d_r^a d_l^b phi| <= C_k kappa^k (eps + eta_k),   0 <= k = a + b <= 4.      (10)

Sum (10) over `k = 0` to `4`. The order-`0` term is `|phi| <= |F1| + |F2| <= C kappa (eps + eta_0)
<= C kappa^4 (eps+eta_0)` (`kappa_powers_are_monotone`, `eps_plus_eta_squared_is_at_most_eps_plus_eta`).
Since `eta_k <= eta_4`,

    ||phi||_C4 <= 5 C kappa^4 (eps + eta_4) =: C4(kappa)(eps + eta_4),          (11)
    (`the_c4_total_is_bounded`.)

with `C4(kappa) = 5 C kappa^4`, `C` an order constant. `C4` contains no `p` and no `d`: the only inputs
are `kappa`, `eps`, `eta`, and `kappa <= 6` by J-twist. QED (modulo the read inputs of section 8).

## 7. The role of the cap, and why the previous residual is not an obstruction

Call a *block* of order `p` a Faa di Bruno term of `D_l^c F1` of the form
`omega0^{(p)}(j + e2) . prod_i d_l^{s_i} e2` (`s_i >= 1`, `p + sum s_i <= 4`), bounded by `M . mm^p` with
`mm = min(eps, C(eps+eta_4)/m)`.

- **With the cap the block closes unconditionally.** For `p = 2`:
  `M mm^2 = kappa m . mm . mm <= kappa m . eps . C(eps+eta_4)/m = kappa C eps (eps+eta_4)
  <= C kappa^4 (eps+eta_4)` (using `mm <= eps` and `mm <= C(eps+eta_4)/m`). For `p = 3, 4`: `mm^p <= mm^2`
  since `mm <= eps <= 1` (`a_block_of_higher_order_is_smaller`). For `p = 1`: `M mm <= C kappa(eps+eta_4)`.
  The program's `a_block_term_with_the_cap_is_bounded` is this inequality with **no** case split and **no**
  condition on `eta_4`.
- **Without the cap it fails.** If only the density form `|d_l^{s}e2| <= C(eps+eta_4)/m` is kept, the
  order-4 block `omega0''(e2_ll)^2` is `<= M (C(eps+eta_4)/m)^2 = C^2 kappa (eps+eta_4)^2/m`, and
  `C^2 kappa(eps+eta_4)^2/m <= C kappa^4(eps+eta_4)` is exactly the condition
  `eps + eta_4 <= C kappa^3 m`. This is the previous pass's residual. It is not a real obstruction:
  (H2) gives `|e2_ll| <= eps`, so the genuine factor is `min(eps, C(eps+eta_4)/m)`, and the two-sided cap
  is always available.

**Numeric evidence (a float run, not a proof).** Draw `kappa in [1,6]`, `m in [1, 10^12]`,
`eps in [1e-8, 1e-2]`, `eta_4 in [1e-8, 1e3]`; the ratio `kappa m mm^p / (kappa^4(eps+eta_4))` stays
`<= 2` uniformly in `m` over `2 x 10^5` draws, whereas the ratio of the no-cap term
`kappa m (C(eps+eta_4)/m)^2 / (kappa^4(eps+eta_4))` reaches `3.3 x 10^6`. The first is the statement of
the lemma; the second is the condition the cap removes. Both numbers are evidence about the scalars only;
the proof is (4c) above.

**Where the density genuinely enters.** Only two places, both linear in `eta`: the flux sup bound
`|e2| <= c(eps+eta_0)/m` (4a) and the `d_l^{b-1}T` term of the induction (3c), which brings `eta_b`,
`b <= 4`. The higher density derivatives `eta_1, ..., eta_4` cannot produce a superlinear term: wherever
they would, the cap bounds the `e2`-factor by `eps`, and the `eps`-factor again by `eps <= 1`.

## 8. Sources, and the joins by reading

| Source | Status |
|---|---|
| r3-k2-graph-decision-relative-hypothesis.md, sections 3 (Lemma F) and 8 (the open sublemma) | **read in full** |
| r3-k2-graph-faa-di-bruno-exponent-improvement.md | **read in full** (its weight count is the model for sections 2 and 5) |
| r2-g3-shear-chart-c1-small.md, sections 1 to 8 | **read in full** (setting, `F`, `Psi`, the crude `M^32`) |
| r3-k2-graph-shear-chart-relative-c1.md | **read** (chart (a)-(c)) |
| r2-g4-c4-composition-bound.md | **read** (the recursive `C^k` norm, J3) |
| r3-k2-graph-hyperbolic-m-ends-d-range-check.md, section 2 (U4) | **read** |
| H-README.md, H-ROUND2.md, H-ROUND3.md, LEAF_B.md H/H6/H7 | **read** |
| Faa di Bruno, Leibniz, mean value theorem, inverse function theorem, chain rule | **textbook, from memory, not looked up** |
| Any paper | **none used** |

Hand joins that no program checks (inputs to this lemma, not proved here):

- **J-area.** `G` preserves `mu = rho dl^dj`, `rho` in `C^4`, `rho >= 1`, `eta = rho - 1`,
  `||eta||_C4` finite, **and `G` is orientation-preserving** (`det DG = +rho/rho(G)`). The sign matters:
  with `|det DG| = rho/rho(G)` alone, (3) reads `r_j e2_l = (1 + rho/rho(G)) + ...`, which is `O(1)` and
  ruins the estimate. Orientation preservation holds for the real symplectic Poincare map. For the real
  map, J-area is open uniformly in `d` (README gap 2).
- **J-flux.** Zero flux through every circle of the band. A hypothesis; for the real map known only on
  `|r| <= 3/2` (decision leaf section 9), so the extension to `|r| <= 2` is open.
- **J-flux-sup.** `sup_U |e2| <= c(eps+eta_0)/m`: Lemma F of the decision leaf, **read**; re-derived in
  section 3b.
- **Chart (a), (b).** `Psi` is a `C^5` diffeomorphism onto a set containing `S^1 x {|r| <= 2}`, and `G`
  maps its preimage into `U`. r2-g3-shear-chart-c1-small / r3-k2-graph-shear-chart-relative-c1, **read**.
- **Textbook.** Faa di Bruno, Leibniz, the mean value theorem, the inverse function theorem. Used from
  memory; the program's sorry list names them.
- **J-twist.** `kappa <= 6` (decision leaf section 7), used only to say `C4(kappa)` is a number.

## 9. What is not shown

- **Named sorries** (the program's `--sorries` list, six): the Faa di Bruno composition (section 6); the
  word expansion and its coefficient bound (section 5); the `d_l^b e2` induction for `b = 3, 4`
  (section 3c); the flux sup bound (section 3b); the chart (a), (b) (section 1); and J-area / J-flux for
  the real map (section 8). The `b = 1, 2` cases of the `e2` induction and the scaled `j`-derivative bound
  (3e) are program theorems.
- **Strict closure is not met.** A second agent has not checked the argument; J-area and J-flux for the
  real map are open; the chart and Lemma F are read from other leaves; the textbook facts are used from
  memory. Any of these makes `strict_closed = false` under the repository's rule.
- **The `kappa`-exponent `4` is not optimized.** The proof gives `C4(kappa) = C kappa^4`; the `F1` part
  carries only `kappa^1`, and only the four `j`-derivatives of `e1 o G` need `kappa^4`.
- **Not claimed:** that `4` is the sharp exponent; that the constants are optimal; that the real return
  map satisfies J-area and J-flux uniformly in `d` down to `d = exp(-a/p^3)`; the extension of J-flux from
  `|r| <= 3/2` to the full band `|r| <= 2`. This leaf proves the C^4 sublemma; it does not supply the two
  `d`-uniform hypotheses.

Run: `uv run totum three_bodies/leaves/h4-k2-graph-twist-free-c4.totum.py` prints
"not finished (29 theorems; resting 6 on sorry, 23 on assumptions)". `--sorries` lists exactly six:
`the_lambda_derivative_induction_for_e2`, `the_faa_di_bruno_composition`,
`the_order_induction_for_the_word_expansion`, `the_flux_sup_bound_on_e2`, `the_chart_is_a_diffeomorphism`,
`the_real_map_has_zero_flux_and_near_constant_density`.
