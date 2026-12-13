# h4-k2-graph-twist-free-c4. The C^4 norm of the chart error, free of the twist

New-math leaf. It serves core k2-graph and closes the open sublemma of
[r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md) section 8. Program:
[h4-k2-graph-twist-free-c4.chem.py](h4-k2-graph-twist-free-c4.chem.py).

**Verdict: proved-conditional, and the previous pass's open residual is removed.** Under H1-H5 of
section 1 **and** the density condition `eps + ||eta||_C0 <= 1/2` (which Lemma F already needs),

    ||phi||_C4 <= C4(kappa) (eps + ||rho/rho_min - 1||_C4),      C4(kappa) = C kappa^4,

with `C` a constant depending on the order only, free of `p` and `d`. The twist `M` does not appear.
Three inputs are read rather than derived here (the chart (a),(b); Lemma F; textbook Faa di Bruno,
Leibniz, the mean value and inverse function theorems) and no second agent has checked the argument,
so `strict_closed` is not met. But the reduction of the previous pass (a surviving term that needed
`eps + eta_4 <= C kappa^3 m`) is **not** a real obstruction: it came from dropping a bound that the
hypotheses supply. Section 7 shows exactly where.

## 0. What this pass changes

The previous pass (its section 9c) isolated the order-4 term `omega0''(j+e2)(e2_ll)^2` and read it with
the density bound `|e2_ll| <= C (eps+eta_4)/m` only. It concluded the term needs `eps + eta_4 <= C kappa^3 m`,
and downgraded the leaf to "reduced". **That step is wrong.** The hypothesis `||e||_C5 <= eps` also gives
`|e2_ll| <= eps`, so the honest bound is the **cap**

    |d_l^b e2| <= min( eps , C_b (eps + eta_b)/m ),    0 <= b <= 4,

with `eta_b <= eta_4`. With the cap the term is `M min(eps, C(eps+eta_4)/m)^2`, and the scalar check
`a_block_term_with_the_cap_is_bounded` shows this is `<= C4(kappa)(eps+eta_4)` in **both** cases of the
minimum, with **no** condition on `eta_4`. The same argument covers every Faa di Bruno block of order
`p >= 2` (the factors are `<= 1`, so higher blocks are smaller, `a_block_of_higher_order_is_smaller`),
and `p = 1` is bounded directly. So the sublemma closes on H1-H5 plus `eps + ||eta||_C0 <= 1/2`.

**What the previous passes got right** (kept here): the chart prices each `j`-derivative at `1/m`
(`A = r_j^-1 d_j = c_j D_j`, `D_j = m^-1 d_j`), so the twist appears only as `kappa = M/m`; the word
coefficient of the chart expansion is an **order constant** `C_k`, not `kappa^k`; and the exponent at
order 4 is `k = 4`, not the crude `M^32`. The reader of the earlier pass should note only that its
section 9c residual is withdrawn here and its `sorry` for it deleted from the program.

## Joins by reading, and sources

| Source | Status |
|---|---|
| r3-k2-graph-decision-relative-hypothesis.md, sections 3 (Lemma F) and 8 (the open sublemma) | **read in full** |
| r3-k2-graph-faa-di-bruno-exponent-improvement.md | **read in full** (its weight count is the model for sections 2, 5) |
| r2-g3-shear-chart-c1-small.md, sections 1 to 8 | **read in full** (setting, `F`, `Psi`, the crude `M^32`) |
| r3-k2-graph-shear-chart-relative-c1.md | **read** (chart (a) to (c)) |
| r2-g4-c4-composition-bound.md | **read** (the recursive `C^k` norm, J3) |
| r3-k2-graph-hyperbolic-m-ends-d-range-check.md, section 2 (U4) | **read** |
| H-ROUND3.md, k2 section; LEAF_B.md H/H6/H7; H-README.md; H-ROUND2.md | **read** |
| Faa di Bruno, Leibniz, mean value theorem, inverse function theorem, chain rule | **textbook, from memory, not looked up** |
| Any paper | **none used** |

Hand joins that no program checks (inputs to this lemma, not proved here):

- **J-area.** `G` preserves `mu = rho dlambda^dj` with `rho` in `C^4`, `rho >= 1`, `eta = rho - 1`,
  `||eta||_C4` finite. A hypothesis; for the real map it is the decision leaf's J-area, open uniformly
  in `d` (README gap 2).
- **J-flux.** Zero flux through every circle of the band. A hypothesis; for the real map it is J-flux,
  known only on `|r| <= 3/2` (decision leaf).
- **J-flux-sup.** `sup_U |e2| <= c (eps + eta_0)/m`. Lemma F of the decision leaf, **read**; re-derived
  by hand in section 3 below.
- **Chart (a), (b).** `Psi` is a `C^5` diffeomorphism onto a set containing `S^1 x {|r| <= 2}`, and `G`
  maps the preimage into `U`. r2-g3-shear-chart-c1-small / r3-k2-graph-shear-chart-relative-c1, **read**.
- **Textbook.** Faa di Bruno, Leibniz, the mean value theorem, the inverse function theorem. Used from
  memory; the program's `sorry` list names them.
- **J-twist.** `kappa <= 6` (decision leaf section 7), used only to say `C4(kappa)` is a number.

## 1. The statement, made exact

`S^1 = R/Z`, `I0 = {|j - 7/2| <= 2/5}`, `U = S^1 x I0`, `j = t/d`. The return map is
`G(l, j) = (l + omega0(j) + e1, j + e2)`, `e = (e1, e2)` 1-periodic in `l`. Hypotheses:

- **(H1) the twist.** `omega0` is `C^5` on `I0`, `m = min |omega0'| >= 11`,
  `M = max_{1<=k<=5} sup |omega0^(k)|`, `kappa = M/m >= 1`, and `kappa <= 6` (J-twist).
- **(H2) the error.** `e` is `C^5` on `U`, `eps = ||e||_C5 <= 1/100`.
- **(H3) the chart.** `r = omega0 + e1 - n - gamma0`, `r_j = omega0' + e1_j`, `|r_j| >= m - eps >= m/2`;
  `Psi = (l, r)`, `Phi = Psi^-1 = (l, J)`, `phi = F o Phi`,
  `F = omega0(j+e2) - omega0(j) + e1(G) - e1`.
- **(H4) J-area.** `G` preserves `mu = rho dlambda^dj`, `rho` in `C^4`, `rho >= 1`, `eta = rho - 1`,
  `eta_k = ||eta||_Ck`. Measure preservation gives `|det DG| = rho/rho(G)`; the identity (3) below uses
  `det DG = +rho/rho(G)`, i.e. that `G` is orientation-preserving. This holds for the real return map (a
  symplectic Poincare map) but is not a consequence of "preserves a positive measure" alone.
- **(H5) J-flux.** Zero flux through every circle `{j = j0}` of the band.
- **(H6) near-constant density.** `eps + ||eta||_C0 <= 1/2`. This is the extra input of this pass; it is
  exactly what Lemma F needs (`delta + N <= 1/2`), and it is the parent's regime (`||eta||_C0 <= C p^J'`
  tiny).

**Claim.** `||phi||_C4 <= C4(kappa)(eps + eta_4)` on `|r| <= 2`, with `C4(kappa) = C kappa^4` and `C` a
constant depending on the order only.

The `C^k` norm is the recursive one of r2-g4-c4-composition-bound (J3): `||f||_C0 = sup|f|`,
`||f||_Ck = sup|f| + sum_i ||d_i f||_C(k-1)`, the `d_i` being the chart derivatives `d_l`, `d_r`. Any
usual norm is within a constant.

## 2. Scaled derivatives, and the chart coefficients

Write `D_j = m^-1 d_j` and `D_l = d_l`. A *scaled derivative* of order `k` is `D_j^a D_l^b` with
`a + b = k`. The chart operators on functions of `(l, j)` are

    A = r_j^-1 d_j = c_j D_j,   c_j = m/r_j,      B = d_l - (r_l/r_j) d_j = D_l - c_l D_j,   c_l = m e1_l / r_j,

so that `d_r (g o Phi) = (A g) o Phi` and `d_l|_r (g o Phi) = (B g) o Phi` (chain rule, `J_r = 1/r_j`,
`J_l = -r_l/r_j`). Then for `k >= 1`

    d_r^{a} d_l^{b} phi = ( W F ) o Phi,   W a word of length a + b in {A, B}.   (2)

**Chart coefficient bounds.**

- `|c_j| <= 2`, `|c_j| >= 1/(2 kappa)` (program: `the_chart_coefficient_upper_bound`,
  `the_chart_coefficient_lower_bound`).
- `|c_l| <= 2 eps` (program: `c_l_is_at_most_two_eps`).
- `D_j c_j = -r_jj / r_j^2` with `|r_jj| <= M + eps <= 2M`, `|r_j| >= m/2`, so
  `|D_j c_j| <= 8 kappa/m` (program: `a_scaled_derivative_of_the_chart_coefficient_is_small`). With
  `m >= 11`, `kappa <= 6` this is `<= 48/11 < 5`, an **order constant**, not a power of `kappa`.

**Key point for section 5.** The scaled derivative of a chart coefficient is bounded by an order constant
(at worst `8 kappa/m < 5`), never by a growing power of `kappa`. This is what makes the word coefficient an
order constant below.

## 3. The bounds on `e2`, with the cap

**(3a) The area identity.** `det DG = (1 + e1_l)(1 + e2_j) - (omega0' + e1_j) e2_l = rho / rho(G)`. So

    omega0' e2_l = (1 - rho/rho(G)) + e1_l + e2_j + e1_l e2_j - e1_j e2_l.   (3)

(program: `the_jacobian_identity`). With `T = 1 - rho/rho(G) = (eta(G) - eta)/(1 + eta(G))` and `rho >= 1`,
`|T| <= |eta(G) - eta| <= 2 eta_0` (program: `the_area_defect_is_bounded_by_eta`). Mean value in the
offset gives the **sharp** form as well: `|eta(j+s) - eta(j)| <= eta_1 |s|`, so `|T| <= eta_1 sup|e2|`
(program: `the_area_defect_is_at_most_eta1_times_E`). Both hold; the second is used at (3c).

**(3b) The flux sup bound.** `sup_U |e2| <= c (eps + eta_0)/m`. This is Lemma F of the decision leaf,
**read**; program names it `the_flux_sup_bound_on_e2`. With zero flux the image circle is a graph
`j = g(l)`; the signed area between the circle and its image bounds the mean displacement by
`|Fl| + (delta + N) E`, and the oscillation of `e2` is at most `sup|e2_l|/4` (the mean distance from a
point of the circle is `1/4`). With `Fl = 0` this is `E <= P/(2(m-N))`, `P = delta + 2N + N^2`, which
(H6) turns into `E <= c(eps+eta_0)/m`. I do not re-derive Lemma F; the join is that it holds for every
circle of the band. (The constant-drift map of the decision leaf shows the flux hypothesis cannot be
dropped.)

**(3c) The `lambda`-derivatives of `e2`.** From (3), `|r_j| |e2_l| <= |T| + 2 eps + eps^2`, and with the
crude `|T| <= 2 eta_0`,

    |e2_l| <= 4 (eps + eta_0)/m.                                          (4, b = 1)

(program: `e2_lambda_is_order_eps_plus_eta_over_m`). Differentiating (3) once in `l`:

    r_j e2_ll = tau_s(j, e2) e2_l + e1_{ll} + e2_{jl} + (smaller products),   tau_s = d_s tau.

Since `tau(j,s) = (eta(j+s)-eta(j))/(1+eta(j+s))`, `tau_s = eta'(j+s)(1+eta(j))/(1+eta(j+s))^2`, so
`|tau_s| <= eta_1(1+eta_0) <= (3/2) eta_1` under (H6). Then `|tau_s e2_l| <= (3/2) eta_1 . 4(eps+eta_0)/m
<= 6 eta_1/m` (program: `the_sharp_area_defect_times_e2_lambda_is_small`), and with `|e1_{ll}|`,
`|e2_{jl}| <= eps`, `|r_j| >= m/2`,

    |e2_ll| <= 6 (eps + eta_1)/m <= 6 (eps + eta_2)/m.                    (4, b = 2)

(program: `e2_ll_is_order_eps_plus_eta_over_m`). Inductively, differentiating (3) `b-1` times for
`2 <= b <= 4` (the density entering through `d_l^{b-1} T`, which brings `eta_b` at worst), one gets the
density form of (4). The cases `b = 1, 2` are the program theorems above; the cases `b = 3, 4` are **not
written out term by term** and are the named sorry `the_lambda_derivative_induction_for_e2` (the same
differentiating argument, with `d_l^i r_j = d_l^i e1_j <= eps` keeping the constants uniform in `m`):

    |d_l^b e2| <= C_b (eps + eta_b)/m,     0 <= b <= 4.                   (4)

Each `d_l^b e2`, `b <= 4`, is a `b`-th derivative of `e2`, so the hypothesis `||e||_C5 <= eps` also gives
`|d_l^b e2| <= eps`. Together:

    |d_l^b e2| <= min( eps , C_b (eps + eta_4)/m ),   0 <= b <= 4.        (5, the CAP)

(program: `the_lambda_derivatives_of_e2_are_capped`, which only restates the min given both bounds;
`eta_b <= eta_4`.) The cap is the fact the previous pass missed.

**(3d) Every derivative of `e2` with a `j` carries a `1/m`.** `D_j^a D_l^b e2 = m^-a d_j^a d_l^b e2`,
`|d_j^a d_l^b e2| <= eps` (H2), so `|D_j^a D_l^b e2| <= eps/m^a <= eps/m` for `a >= 1` (program:
`the_scaled_j_derivative_of_e2_is_small`). The `M`-factors already inside `||e||_C5` are paid by `eps`
itself: this is why `||e||_C5` small (not `||e||_C1`) is the hypothesis.

## 4. The bounds on `F`

`F = F1 + F2`, `F1 = omega0(j + e2) - omega0(j) = e2 Q`, `Q = int_0^1 omega0'(j + t e2) dt`, and
`F2 = e1(G) - e1`.

**(4a) `Q`.** `|Q| <= M = kappa m`. A scaled `j`-derivative costs `kappa` (each `D_j` of `omega0` is
`M/m`); each `l`-derivative brings a factor `e2_l <= min(eps, C(eps+eta_0)/m)`.

**(4b) `F1`.** By Leibniz on `e2 Q`, and Faa di Bruno on `Q`, every term is a product
`omega0^{(p)}(j+e2) . prod_i d_l^{s_i} e2` (with `sum s_i <= 4-p` and the many `D_j`-factors giving
`kappa^{c_j}`). The value block `p = 1`, `s = 0`, is `|F1| <= c kappa (eps+eta_0)` (program:
`F1_is_kappa_times_eps_plus_eta`): the twist `M` is cancelled by the flux sup bound `|e2| <= c(eps+eta_0)/m`.

**(4c) The blocks of order `p >= 2`.** The important ones for the C^4 estimate. A block with `p` factors
`d_l^{s_i} e2` (`s_i >= 1`) is bounded by `M . prod_i min(eps, C(eps+eta_4)/m)` — each factor by the **cap**
(5). With `mm := min(eps, C(eps+eta_4)/m)`,

    |block| <= M mm^p = kappa m mm^p.

For `p = 2`: `kappa m mm^2 = kappa m mm.mm <= kappa m mm.(C(eps+eta_4)/m) <= kappa C eps (eps+eta_4)
<= C kappa^4 (eps+eta_4)` (using `mm <= C(eps+eta_4)/m` and `mm <= eps`). For `p = 3, 4`: `mm^p <= mm^2`
(`mm <= eps <= 1`), so the same bound holds (programs: `a_block_term_with_the_cap_is_bounded`,
`a_block_of_higher_order_is_smaller`).

**(4d) `F2`.** `G = (l + omega0 + e1, j + e2)`. Its scaled derivatives are bounded by `C kappa`: a block
that meets a `j`-slot contributes `<= 2 kappa` (a `j`-derivative of `G_1` is `(omega0^{(s)} + e1_{..})/m^s
<= C kappa`, of `G_2` is `<= eps/m`); a pure-`l` block contributes `1` (from `G_1`) or a capped
`e2`-derivative `<= min(eps, C(eps+eta_4)/m)`. Faa di Bruno for `e1 o G` with `|D^{|pi|} e1| <= eps` gives

    |D^n F2| <= C_n kappa^n (eps + eta_n),    1 <= n <= 4.                (6)

(program: `F2_is_kappa_to_the_k_times_eps_plus_eta`.) The strong form `C_n eps kappa^n` needs the pure-`l`
factors of `G_2` to be `<= C kappa`, which fails for a wild density; (6) is the honest bound, and the
assembly needs only (6) because the `F1` part already carries `eta_n`.

**(4e) `F`.** For `0 <= k <= 4`, `|D^k F| <= C_k kappa^k (eps + eta_k)`, combining (4b), (4c) and (6).

## 5. The word expansion, and the coefficient bound

**Word expansion.** A word `W` of length `k` in `{A, B}` is a composition of `A = c_j D_j` and
`B = D_l - c_l D_j`. Expanding, `W = sum_{|a| <= k} C_a D^a`, where each `C_a` is a finite sum (number of
terms `<= C^k`) of products of at most `k` factors, each one of `c_j, c_l, D^b c_j, D^b c_l`
(`1 <= |b| <= k`).

**Coefficient bound.** `|c_j| <= 2`, `|c_l| <= 2 eps` (section 2). Each `D^b c_j` is a product of scaled
derivatives of `r` over a power of `r_j`, the only numerator of order `>= 1` being `r_jj = omega0'' +
e1_jj` (none of order `1`, since `D_j c_j = -r_jj/r_j^2`), so `|D^b c_j| <= C_b kappa/m`; and
`|D^b c_l| <= C_b eps/m`. With `m >= 11`, `kappa <= 6`, every factor is at most an order constant (at
worst `8 kappa/m < 5`). Hence

    |C_a| <= C_k,       a constant depending on the order k only.   (7)

(program: `the_word_coefficient_is_bounded`). This is the weight count of the Faa di Bruno leaf, in
scaled form.

**Consequence.** For a word `W` of length `k`,

    |W F| <= C_k max_{|a| <= k} |D^a F| <= C_k kappa^k (eps + eta_k),     by (4e).   (8)

The exponent is `k`, not `2k`.

## 6. The composition and the assembly

**Composition.** By (2), each mixed derivative `d_r^a d_l^b phi` is `(W F) o Phi` for one word `W` of
length `a + b`; the preimage of `|r| <= 2` lies in `U` (chart (a)), so its sup over `|r| <= 2` is at most
the sup over `U` of `|W F|` (program: `the_faa_di_bruno_composition`). With (8),

    |d_r^a d_l^b phi| <= C_k kappa^k (eps + eta_k),   0 <= k = a + b <= 4.   (9)

**Assembly.** Sum (9) over `k = 0` to `4`. The order-`0` term is `|phi| <= C kappa (eps+eta_0)
<= C kappa^4 (eps+eta_0)` (programs: `kappa_powers_are_monotone`,
`eps_plus_eta_squared_is_at_most_eps_plus_eta`). Since `eta_k <= eta_4` for `k <= 4`,

    ||phi||_C4 <= 5 C kappa^4 (eps + eta_4) =: C4(kappa)(eps + eta_4),

with `C4(kappa) = 5 C kappa^4` (program: `the_c4_total_is_bounded`). `C` depends on the order only.
`C4` contains no `p` and no `d`: the only inputs are `kappa`, `eps` and `eta`, and `kappa <= 6` by
J-twist. QED (modulo the read joins of section 0).

## 7. Why the previous pass's residual is not an obstruction

The previous pass read the order-4 block `omega0''(j+e2)(e2_ll)^2` as `<= M A_2^2` with
`A_2 = C(eps+eta_4)/m`, giving `C kappa (eps+eta_4)^2/m`, and concluded the bound `C4(kappa)(eps+eta_4)`
"needs `eps + eta_4 <= C kappa^3 m`". Two things are wrong with that.

1. **The cap was dropped.** `e2_ll` is a second derivative of `e2`, so `||e||_C5 <= eps` gives
   `|e2_ll| <= eps`. The genuine bound on the factor is `min(eps, C(eps+eta_4)/m)`, not
   `C(eps+eta_4)/m`. The previous pass's claim that "no bound on `e2_ll` smaller than `A_2` exists" is
   therefore false whenever `A_2 > eps`.
2. **With the cap the term closes unconditionally.** With `mm = min(eps, C(eps+eta_4)/m)`,
   `M mm^2 = kappa m mm^2 = kappa m . mm . mm <= kappa m . eps . mm <= kappa m . eps . C(eps+eta_4)/m
   = kappa C eps (eps+eta_4) <= C kappa^4 (eps+eta_4)`. No case split and no condition on `eta_4` enter.
   The program's `a_block_term_with_the_cap_is_bounded` is exactly this inequality. The same line covers
   every block of order `p >= 2`, since `mm <= eps <= 1` makes higher blocks smaller.

So the honest hypothesis of the sublemma is H1-H5 plus (H6) `eps + ||eta||_C0 <= 1/2`, and the condition
on `eta_4` that the previous pass reported is withdrawn. (H6) is not a new demand on the parent: it is
exactly the hypothesis Lemma F already carries, and the parent runs at `||eta||_C0 <= C p^{J'}` and
`m eps -> 0` (both enormous margins).

**Where the density genuinely enters.** Only in two places, both linear: the flux sup bound
`|e2| <= c(eps+eta_0)/m` (4b, the `p = 1` value), and the `d_l^{b-1} T` term in (3c) that puts `eta_b` in
the density form of (4). Both are absorbed by `eta_4` in the conclusion. The higher density derivatives
`eta_1..eta_4` cannot produce a superlinear term, because wherever they would, the cap (5) bounds the
`e2`-factor by `eps` and the `eps`-factor again by `eps <= 1`.

## 8. What is not shown

- **Named sorries** (the program's `--sorries` list, six): the Faa di Bruno composition (section 6), the
  word expansion and its coefficient bound (section 5), the `d_l^b e2` induction for `b = 3, 4` (section
  3), the flux sup bound (section 3), the chart (a), (b) (section 1), and J-area / J-flux for the real map.
  The `b = 1, 2` cases of the `e2` induction and the scaled `j`-derivative bound `the_scaled_j_derivative_of_e2_is_small`
  are program theorems.
- **The joins by reading** of section 0: the chart, Lemma F, and the textbook facts. No second agent has
  checked this leaf, so strict closure is not met even though the hand proof is complete.
- **The sign of `det DG`.** (H4) uses `det DG = +rho/rho(G)`; measure preservation alone gives only
  `|det DG| = rho/rho(G)`. Orientation preservation is true for the real map but is an unstated
  hypothesis here.
- **Regularity.** `C^5` for `e` is used at (3c) (`e2_{jl}`, `d_l^{b-1} T`'s products to order `4`) and
  (4d) (smoothness of `G`); `C^4` for `rho` is used at (3c) (`d_l^{b-1} T` needs `eta` to order `<= 3`).
  The statement keeps `||e||_C5` and `||eta||_C4` to match the parent, though `||e||_C4`, `||eta||_C3`
  would very nearly suffice.
- **Not claimed:** that the exponent `4` is sharp (the `kappa`-free constant `C` is not optimized); that
  the constants are optimal; that the real return map satisfies J-area and J-flux uniformly in `d` (open,
  README gap 2 and the decision leaf); the extension of J-flux from `|r| <= 3/2` to the full band
  `|r| <= 2`. This leaf proves the C^4 sublemma; it does not supply the two `d`-uniform hypotheses.

Run: `uv run chemlean three_bodies/leaves/h4-k2-graph-twist-free-c4.chem.py` prints
"not finished (29 theorems; resting 6 on sorry, 23 on assumptions)". `--sorries` lists exactly six:
`the_lambda_derivative_induction_for_e2`, `the_faa_di_bruno_composition`,
`the_order_induction_for_the_word_expansion`, `the_flux_sup_bound_on_e2`, `the_chart_is_a_diffeomorphism`,
`the_real_map_has_zero_flux_and_near_constant_density`. The scalar theorems
`a_block_term_with_the_cap_is_bounded` (the corrected residual) and
`the_scaled_j_derivative_of_e2_is_small` are proved by chemlean; the former
`the_degree_two_in_e2_ll_term_needs_a_bounded_density` `sorry` is deleted.
