# r3-k2-graph-decision-relative-hypothesis. Which hypothesis the shear chart needs

Round 3 leaf, kind reduction. It serves k2-graph. This is the second pass. It replaces the first
pass, whose findings are kept in section 1. Program:
[r3-k2-graph-decision-relative-hypothesis.chem.py](r3-k2-graph-decision-relative-hypothesis.chem.py)
(24 theorems, 5 `sorry`, all joins about the real map or open statements).

**Verdict: reduced. The lemma as posed is ill-posed. The missing idea is area preservation plus zero
flux. With them the relative hypothesis is not a hypothesis at all: it follows from an absolute one.**

- "Not `d >= p^s`": **right** (section 7).
- "Iff `sup|e2| <= 1/(12 M)`": **false as stated**, in both directions, for general maps of the
  form (A1) (section 1). The first pass showed this.
- **New.** For a map that preserves an area form `rho dlambda^dj` with `rho` nearly constant
  (hypothesis P), the error in claim (c) has no factor `M` in front of the derivatives of `e`. The
  only place `M` enters is `M sup|e2|`, and `sup|e2|` is controlled by the **flux** of the map
  (section 3, Lemma F). So:
  - (c) holds if `N <= 1/(60 kappa + 60)`, `delta <= 1/(25 kappa)` and `M |Flux| / rho_min <= 1/40`
    (Lemma C, section 4).
  - (c) on a whole circle forces `M |Flux| / rho_min <= 0.28 kappa (1 + delta)` (section 5).
  - So, in this class, (c) holds **iff** `M |Flux| / rho_min` is small, up to the factor `11 kappa`.
    This is the corrected decision lemma (section 6).
  - For an **exact** map (zero flux) one gets `M sup|e2| <= 0.037 < 1/12` for free. The relative
    hypothesis of the task then holds, and no exponential smallness of `e` is needed for (a) to (c).
- `kappa = M/m` is **at most 5 for the model twist** `A (d j)^(-3/2)`, whatever `p`, `d`, `A`
  (shown, exact arithmetic). With a remainder of relative C^5 size `1/10` it is at most 6.
- Claim (d) (C^4) is **not** improved here. The twist-free C^4 bound is stated as an open sublemma
  with a sketch (section 8). The crude r2 bound `C4 M^32 ||e||_C4 <= 1/4` is still the only proved route.

## Joins by reading, and sources

- **r2-g3-shear-chart-c1-small.md**, sections 1 to 8. **Read in full.** Its chart (claims (a), (b))
  is used as written; those need only `N <= 1/100` and (A4), no `M`. Its formula for `F` (section 3)
  is used, and the derivatives of `F` are redone here term by term (section 4).
- **The first pass of this leaf** (same file name, overwritten). **Read in full.** Its findings are
  restated in section 1: the counterexamples, the error in the r2 section 7 model, Lemma S.
- **r3-k2-graph-exp-small-drift-in-nf-chart.md**, sections 1 to 8. **Read.** Its route (J-flux)
  gave `mean e2 = O(N^2)`. Lemma F here is stronger and also takes a non-constant density.
- **r3-k2-graph-shear-chart-relative-c1.md**, sections 1 and 6 (head). **Read in part.**
- **r2-g3-exact-return-on-graph-loops.md**: **read in part** (head, joins, section 1). Its theorem
  (integral of the primitive preserved on loops, for `|r| <= 3/2`) is the source of J-flux. That
  leaf is proved-conditional. Not re-checked.
- **r2-g4-density-one-sign.md**: **read in part** (the lines on the form). The invariant form is
  `2 pi p^2 (1 + eta) dt^dlambda`, `||eta||_C0 <= C p^J'`. Source of J-area. Not re-checked.
- **README.md** (round 1 index, gaps 2 and 4) and **ROUND2.md** (G3 rows): **read in part.**
- **Formula (5), note 185**: **quoted via the r2 leaf, not re-read.** Used only for the shape
  `omega0 = A (d j)^(-3/2)(1 + O(p^4))` of the twist.
- **Hand joins of this leaf (not shown, `sorry` in the program):**
  - **J-area.** The real return map in `(lambda, j)` preserves `rho dlambda^dj` with
    `delta := (max rho - min rho)/min rho <= 1/(25 kappa)`, uniformly in `d`.
  - **J-flux.** Zero flux through every circle `j = j0` of the band.
  - **J-twist.** `omega0 = A (d j)^(-3/2) + rest`, `|rest^(k)| <= m_model/10` for `k = 1..5`.
    This replaces the old J-size and J-ratio joins. The size `M ~ p^-3 d^(-3/2)` is no longer
    used anywhere in the C^1 decision.
- **Textbook, used from memory:** mean value theorem; chain rule; inverse function theorem;
  Stokes for the signed area between a circle and its image (the flux); `int_0^1 min(x, 1-x) dx = 1/4`
  (the number is checked; that it bounds the oscillation is the one-line argument of section 3).
- No paper is used. No float run is used as proof. The number 4.17 for `kappa_model` is a float
  run (evidence); the bound `<= 5` is exact.

## 1. What the first pass found (kept)

Notation of the r2 leaf: `G(lambda, j) = (lambda + omega0(j) + e1, j + e2)` on `U = S^1 x I0`,
`I0 = {|j - 7/2| <= 2/5}`; `r = omega0 + e1 - n - gamma0`; `Psi = (lambda, r)`;
`Psi G Psi^-1 = (lambda + gamma0 + r, r + phi)`; `phi = F o Psi^-1`,
`F = omega0(j + e2) - omega0(j) + e1(G) - e1`. Put

- `M = max_{1<=k<=5} sup|omega0^(k)|`, `m = min|omega0'| >= 11`, `kappa = M/m >= 1`;
- `N` = the largest of `sup|e_i|`, `sup|d_lambda e_i|`, `sup|d_j e_i|`, `i = 1, 2`.

1. **"If" is false for general maps.** `omega0 = 1000 j`, `e1 = 0`, `e2 = 10^-5 sin(2 pi 158 lambda)`:
   `M sup|e2| = 1/100`, but `|d_lambda phi|` reaches `9.9`
   (`without_area_preservation_sup_e2_does_not_bound_the_derivative`). This map is **not** area
   preserving. Section 4 shows that this is exactly why it works.
2. **"Only if" with the constant 12 is false.** `omega0 = 100 j`, constant drift `e2 = 1/600`:
   `phi = 1/6`, `D phi = 0`, so (c) holds, yet `sup|e2| > 1/1200` (`the_twelve_is_not_necessary`).
3. **The r2 section 7 model is not area preserving.** `(lambda + omega0(j), j + eps sin 2 pi lambda)`
   has determinant `1 - 2 pi eps omega0' cos`. The repair is constant drift `e2 = s`, which is area
   preserving and breaks (c) once `m s > 1/4`
   (`constant_drift_breaks_claim_c_when_m_s_exceeds_a_quarter`). Its **flux is `s`**, not zero
   (`constant_drift_is_area_preserving_with_flux_s`). This is the point the first pass did not use.
4. **Lemma S** (r2 sections 2 to 4 with `eps := N`): `N <= 1/100` and `M N <= 1/12` give (a), (b), (c).
   It is true but not sharp. Its `M` in front of `N` is removed below.

## 2. The idea

`M` enters `phi` in two ways: `omega0(j + e2) - omega0(j) ~ omega0' e2` (C^0), and
`omega0'(j + e2) d_lambda e2` (in `d_lambda phi`). Every `j`-derivative of `F` is divided by
`r_j ~ omega0'` in the chart, so it costs `M/m = kappa`, not `M`.

- **Area preservation** says `det DG = 1` (or near 1). Written out, `r_j e2_lambda` is a sum of
  first derivatives of `e`. So `e2_lambda = O(N/m)`, and `omega0' e2_lambda = O(kappa N)`.
- **The flux** fixes the mean of `e2` over a circle. Zero flux makes the mean `O((delta + N) sup|e2|)`.
  The oscillation of `e2` is at most `sup|e2_lambda|/4 = O(N/m)`. So `sup|e2| = O(N/m)` and
  `M sup|e2| = O(kappa N)`.

Sanity check. The exact map `(lambda + omega0(j'), j')`, `j' = j + eps sin 2 pi lambda` (standard map
type) has `e2 = eps sin` and `e1 = omega0(j') - omega0(j)`, of size `M eps`. So `N ~ M eps` and
`sup|e2| = eps ~ N/M`, as Lemma F says.

## 3. Lemma F: zero flux makes the drift small

**Hypotheses.** (A1') `e` is C^1 on `U` (C^5 for the chart), `N <= 1/100`. (A2') `omega0` is C^5,
`|omega0'| >= m >= 11`. (P) `G` preserves `mu = rho dlambda^dj`, `rho` continuous on `U`, scaled so
that `min rho = 1`, and `max rho <= 1 + delta`. Fix `j0` with `|j0 - 7/2| <= 0.26`; `C0 = {j = j0}`.
`Fl` = the signed `mu`-area between `C0` and `G(C0)`.

**Claim.** If `delta + N <= 1/2`, then with `E = sup_lambda |e2(lambda, j0)|`, `P = delta + 2N + N^2`:

    E <= 2 |Fl| + P / (2 (m - N)).

**Proof.**

1. *Jacobian.* `DG = [[1 + e1_l, omega0' + e1_j], [e2_l, 1 + e2_j]]`. `G*mu = mu` gives
   `rho(G) det DG = rho`, so `|det DG - 1| <= delta` (`a_near_constant_density_gives_a_jacobian_near_one`).
   Expanding the determinant: `r_j e2_l = (1 - det) + e1_l + e2_j + e1_l e2_j`
   (`the_jacobian_identity`, `r_j = omega0' + e1_j`). With `|r_j| >= m - N`:
   `|e2_l| <= P/(m - N) =: L` (`the_lambda_derivative_of_e2_is_order_n_over_m`).
2. *The image circle is a graph.* `h(lambda) = lambda + omega0(j0) + e1(lambda, j0)` has
   `h' = 1 + e1_l >= 0.99 > 0` and `h(lambda + 1) = h(lambda) + 1`. So `G(C0)` is the graph
   `j = g(lambda')`, `g(h(lambda)) = j0 + e2(lambda, j0)`, and it lies in `U` (`|e2| <= 1/100`).
3. *Flux.* With `f(lambda') = int_{j0}^{g(lambda')} rho dj`, `Fl = int_0^1 f` (Stokes, textbook; this is
   the definition of flux up to sign). `f` has the sign of `g - j0` and
   `|g - j0| <= |f| <= (1 + delta)|g - j0|`. Splitting into positive and negative parts gives
   `|int_0^1 (g - j0) dlambda'| <= |Fl| + delta E` (`the_signed_area_bounds_the_mean_displacement`).
4. *Change of variable.* `int_0^1 (g - j0) dlambda' = int_0^1 e2 (1 + e1_l) dlambda`. So
   `|mean e2| <= |Fl| + delta E + N E`.
5. *Oscillation.* For a 1-periodic `C^1` function, `|f(x) - mean f| <= int_0^1 |f(x) - f(y)| dy
   <= L int_0^1 dist(x, y) dy = L/4` (`the_mean_distance_to_a_point_of_the_circle_is_a_quarter`).
6. So `E <= |Fl| + (delta + N) E + L/4`, and with `delta + N <= 1/2`, `E <= 2|Fl| + L/2`
   (`the_sup_of_e2_is_flux_plus_derivative`). QED.

For general `rho_min`, divide `mu` by `rho_min`: the claim reads `E <= 2|Fl|/rho_min + P/(2(m-N))`.

Remark (textbook, not used): for a `mu`-preserving map the flux is the same for all circles of the
band, since the difference of two fluxes is `mu(G(A)) - mu(A) = 0` for the annulus `A` between them.

## 4. Lemma C: the C^1 bound with no `M` in front of `N`

**Hypotheses.** Those of Lemma F for every circle that meets the chart preimage
`U' = Psi^-1(|r| <= 2)`, (A4) of the r2 leaf, `M <= kappa m`, and

    N <= 1 / (60 kappa + 60),    delta <= 1 / (25 kappa),    phi_f := M |Fl| / rho_min <= 1/40.

**Claim.** (a), (b) of the r2 leaf, and `||phi||_C0 + ||d_r phi||_C0 + ||d_lambda phi||_C0 <= 1/4`.

**Proof.** (a), (b) are r2 sections 2 and 3 (read): they use `N <= 1/100` and (A4) only. Put
`q = M/(m - N)`. Then `q <= (1001/1000) kappa` (`q_is_at_most_a_thousandth_above_kappa`,
`q_times_m_minus_n_bound_gives_q_bound`; it uses `m >= 11`, `N <= 1/100`). Then
`X := qN <= 1001/60000`, `Y := q delta <= 1001/25000`, `N <= 1/120`, `delta <= 1/25`
(`the_products_are_small`). Note `delta + N <= 1/2`.

Let `E` be the largest `sup|e2|` over circles meeting `U'`. By Lemma F,
`M E <= 2 phi_f + q P/2 <= 2 phi_f + (Y + 2.01 X)/2` (`N^2 <= N/100`).

The chain rule (by hand, from `F` of r2 section 3), at a point `(lambda, j)` of `U'`:

    F_j = omega0'(j+e2)(1 + e2_j) - omega0'(j) + e1_l(G)(omega0' + e1_j) + e1_j(G)(1 + e2_j) - e1_j,
    F_l = omega0'(j+e2) e2_l + e1_l(G)(1 + e1_l) + e1_j(G) e2_l - e1_l,
    d_r phi = F_j / r_j,    d_lambda phi = F_l - (d_r phi) e1_l.

Note `e1_l(G)(omega0' + e1_j)/r_j = e1_l(G)` exactly. Term by term, with `m - N >= 10.99`:

- `|phi| <= |omega0(j + e2) - omega0(j)| + 2N <= M E + 2N`.
- `|d_r phi| <= M E/10.99 + q N + N + 2.01 N/10.99`. (The first term is
  `|omega0'(j+e2) - omega0'(j)|/|r_j|`, the second `omega0'(j+e2) e2_j / r_j`.)
- `|d_lambda phi| <= q P + 1.01 N + N P/10.99 + N + N |d_r phi|`. The first term is
  `omega0'(j+e2) e2_l`, bounded by step 1 of Lemma F. **This is where area preservation removes
  `M`.** Without (P), this term is `M sup|e2_l|`, which is the counterexample of section 1, item 1.

Adding, with the bounds on `X, Y, N, delta, phi_f`, the total is `<= 1/4`
(`the_c1_total_is_below_a_quarter`; the products `N (delta + 2.01 N)` and `N |d_r phi|` are bounded
by hand with `N <= 1/120`, `delta <= 1/25`, before the linear step). A float evaluation at the worst
corner gives about `0.229` (evidence only). QED.

**For an exact map** (`Fl = 0`): `M E <= (Y + 2.01 X)/2 <= 0.037 < 1/12`
(`the_relative_drift_is_automatic_for_exact_maps`). So the relative hypothesis of the task,
`sup|e2| <= 1/(12 M)`, **holds automatically**. It is a consequence, not an input.

## 5. Necessity

**In the class (P), the flux condition is necessary up to a constant.** Suppose (c) holds at every
point of a circle `C0` inside `U'`. At each point, `|phi| >= |omega0(j0 + e2) - omega0(j0)| - 2N >= m |e2| - 2N`
(mean value theorem). So `m E <= 1/4 + 2N`. And `|Fl| <= int |f| <= (1 + delta) int |g - j0| dlambda'
= (1 + delta) int |e2| (1 + e1_l) dlambda <= (1 + delta)(1 + N) E`. So
`m |Fl| <= 0.28` (with `N <= 1/120`, `delta <= 1/25`; `the_flux_is_necessary_up_to_a_factor`), and
`M |Fl| / rho_min <= 0.28 kappa (1 + delta)` in general units.

**Neither (P) nor the flux can be dropped.**

- Without (P): section 1, item 1. `sup|e2|` small does not bound `D phi`.
- Without zero flux: constant drift `e2 = s`. Area preserving, `||e||_C5 = s`, flux `s`, and
  (c) fails once `m s > 1/4`. With `m` as large as `exp(3a/(2 p^3))` times a power (at
  `d = exp(-a/p^3)`), no bound `||e|| <= K p^J` with fixed `J` saves it.

## 6. The corrected decision lemma

> **Lemma D (corrected).** Let `G` be as in section 1, with (A4), `N <= 1/(60 kappa + 60)`, and let
> `G` preserve `rho dlambda^dj` with `delta <= 1/(25 kappa)`. Let `Fl` be its flux through the circles
> of the band, and `phi_f = M |Fl| / rho_min`.
>
> (i) If `phi_f <= 1/40`, claims (a), (b), (c) hold. In particular, if `G` is exact, they hold, and
> `M sup|e2| <= 0.037`.
>
> (ii) If (c) holds on a whole circle, `phi_f <= 0.28 kappa (1 + delta)`.
>
> (iii) Neither the area hypothesis nor the flux hypothesis can be dropped (section 5).
>
> (iv) For (d): `C4 M^32 ||e||_C4 <= 1/4` is sufficient (r2 section 5, by reading). A twist-free
> sufficient condition is open (section 8).

In words: the "relative hypothesis" is on **one number, the flux**, not on the error `e`. For the
real map the flux is zero (J-flux), so the whole C^1 decision needs only **absolute** smallness:
`N <= 1/(60 kappa + 60)`, `delta <= 1/(25 kappa)`, `kappa` bounded.

**What this changes for the route.** The first pass asked for `N <= exp(-b0/p^3)` with
`b0 > 3a/2` for C^1. That is no longer needed. What is needed is the absolute bound
`N <= 1/(60 kappa + 60)` on the whole range. By the sibling leaf's accounting (read, not checked:
`N <= C p^-m d^-q' exp(-c0/p^3)` with a power loss `d^-q'`), this needs only `c0 > q' a` and not
`c0 > (q' + 3/2) a`. I did not redo the sibling's exponents. Its E2 (no drift in the normal form)
is replaced here by J-flux, which also covers the oscillating part of `e2`, not only its mean.

## 7. The twist ratio, and the `d`-floor

**kappa for the model twist.** `omega0 = A (d j)^(-3/2)` on `I0 = [3.1, 3.9]`.
`|omega0^(k)| = c_k A d^(-3/2) j^(-3/2-k)`, `c_k = (3/2)(5/2)...((2k+1)/2)`. The ratio
`sup|omega0^(k)| / min|omega0'|` does not depend on `A` or `d`. Its square is
`(c_k/(3/2))^2 (3.9)^5 / (3.1)^(3+2k)`, which is `<= 25` for `k = 1..5`
(`the_model_twist_ratio_is_below_five`, exact fractions). So `kappa_model <= 5` (about 4.17, at
`k = 5`, float). If the rest of `omega0` has `|rest^(k)| <= m_model/10` for `k = 1..5`, then
`kappa <= 6` (`a_small_relative_remainder_keeps_kappa_below_six`). That is J-twist. Then the
thresholds read `N <= 1/420`, `delta <= 1/150`.

The size of `M` itself (`p^-3 d^(-3/2)`) enters only through `phi_f`, which is 0 for exact maps.

**The `d`-floor.** `d >= p^s` misses `d = exp(-a/p^3)` once `s p^2 <= a`
(`the_d_floor_excludes_the_exponential_range`; `log x <= x`, textbook). So `d >= p^s` is not the
route for H6. The route is Lemma D with zero flux.

## 8. Open: the C^4 claim (d) without the twist

> **Sublemma C4 (open, `the_c4_norm_of_phi_is_free_of_the_twist`).** Under (P) with `rho` in C^4,
> zero flux, `kappa` bounded, and `||e||_C5` small, `||phi||_C4 <= C4(kappa) (||e||_C5 +
> ||rho/rho_min - 1||_C4)`.

Sketch, not a proof. (1) In the chart, `D^k j` is a sum of monomials of degree at most `2k - 1` in
derivatives of `r`, over `r_j^(2k-1)` (r2 section 5). Each derivative of `r` is at most `M + N` and
`|r_j| >= m - N`, so `||D^k Psi^-1|| <= C_k kappa^(2k-1)`, not `C_k M^(2k-1)`. The r2 bound dropped
the denominator. (2) Differentiating the Jacobian identity in `lambda` gives
`r_j d_l^i e2 = ` (lower terms), so every `lambda`-derivative of `e2` is `O(N/m)`. (3) `e1 o G o Psi^-1
= (e1 o Psi^-1) o (Psi G Psi^-1)`, and the outer map has derivatives `O(1 + ||phi||)`; the top order
of `phi` enters linearly with a factor `O(N)` and can be absorbed. Each step needs to be written
out. Until then the only proved route to (d) is the crude `C4 M^32 ||e||_C4 <= 1/4`, which needs
`||e||_C4 <= exp(-b0/p^3)` with `b0 > 48 a`.

## 9. Remaining joins and open items

`--sorries` lists five:

- `the_real_map_preserves_a_near_constant_density` (J-area). The density leaf gives
  `rho = 2 pi p^2 d (1 + eta)`, so `delta <= 2|eta|/(1 - |eta|)`; `|eta| <= C p^J'` with `C`
  uniform in `d` is open (README gap 2).
- `the_real_map_has_zero_flux_on_the_band` (J-flux). From r2-g3-exact-return-on-graph-loops, which
  gives it for loops in `|r| <= 3/2`. So, as things stand, Lemma C gives (c) on `|r| <= 3/2 - 1/240`
  (a circle meeting that set stays in `|r| <= 3/2`, as `r` moves by at most `N/2` along it), not on
  `|r| <= 2`. Extending the exactness to `|r| <= 2 + 1/240`, or using `|r| <= 3/2` downstream, is a
  join to settle in k2-graph.
- `the_twist_remainder_is_small_in_c5` (J-twist). Formula (5) gives the C^0 size of the remainder only.
- `the_real_error_is_small_in_c1_on_the_whole_range` (open). `||e||_C1 <= 1/(60 kappa + 60)` for the
  real map down to `d = exp(-a/p^3)`. This is now the C^1 content of k2-graph. It is absolute: no `M`.
- `the_c4_norm_of_phi_is_free_of_the_twist` (open, section 8).

Not claimed: anything about the real `phi` beyond the conditional Lemma C; Herman's theorem; that
the constants `1/40`, `0.28` are sharp.

Edits asked of other files (not made; I touched no other file): the r2 leaf, section 7, should use
constant drift (its model is not area preserving), and section 8's (A3') should become "zero flux"
plus the absolute bound of Lemma C. The sibling exp-small-drift leaf can drop the factor `M` from
its target `M ||e2|| <= 1/12` once J-area and J-flux are granted.

Run: `uv run chemlean three_bodies/leaves/r3-k2-graph-decision-relative-hypothesis.chem.py` prints
"not finished (24 theorems; resting 5 on sorry, 15 on assumptions)". No test suite was run.
