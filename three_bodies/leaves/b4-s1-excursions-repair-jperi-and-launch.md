# b4-s1-excursions-repair-jperi-and-launch: J-peri and the launch margin, repaired

Node S1 of `LEAF_B.md` (group `s1-excursions`). Inventory residuals covered:
**s1-excursions-r25** (the c1-a1 launch margin `J` from a strict gap floor) and
**s1-excursions-r26** (the c1-a2 J-peri step), with the two corrections of c1-a1
(`S_0` must depend on `delta`; an outbound launch `R'(t0) >= 0`). Kind: textbook plus
explicit constants.

The leaf repairs [`b4-s1-excursions-jperi-and-launch`](b4-s1-excursions-jperi-and-launch.md)
(the first pass), which left four program `sorry`s and stated J-peri with `R >= S/2` but the
tide constant of `R >= 3 S/4`. **This version also repairs its own round-3 draft**, whose
audit found three defects, all fixed here and named:

* **(A) the tide constant.** The draft used `tau_0 = (1024/9) m_k a_hi S^-3` with the
  hypothesis `R >= S/2`. That constant belongs to `R >= 3 S/4`; for `R >= S/2` the honest
  constant is `tau_0 = 384 m_k a_hi S^-3`, so `C_T = 192 m_k a_hi d^3 (cosh z - 1)/kappa`,
  **not** `(512/9) ...` (the two differ by `27/8`). The sharper pair is true under `R >= 3 S/4`
  (route b, or route a with the larger threshold `4 V T_m`); both pairs are recorded.
* **(B) the Volterra kernel.** The draft wrote the iterated kernel as `(t-s)^{2N}/(2N)!`. After
  `N` applications of `Phi_L` it is `L^N (t-s)^{2N-1}/(2N-1)!`, and the bound is
  `D_+ <= M L^N (t-t0)^{2N}/(2N)!`. The final bound in the draft was right; the identity is
  corrected (the sibling [b4-s1-excursions-b4-compact-j-peri](b4-s1-excursions-b4-compact-j-peri.md)
  uses the same correct form).
* **(C) the route-a room.** The draft claimed the speed route gives `R >= 3 S/4`; `S >= 2 V T_in`
  gives only `R >= S/2`. The bootstrap still closes, because the speed bound gives
  `R(s) > S/2` *strictly* for every `s < t0 + T_in` (section 5).

**Status: proved-conditional.** The two estimates are proved by hand in sections 3 to 8,
every algebraic step is checked by the program, and the three analytic inputs that no scalar
prover can form are named `sorry`s (section 12). The `q_p < d` alternative is **resolved**
(section 8): not dropped, not refuted, but shown **vacuous** at the corrected `S_0(delta)`,
with the sharp two-factor form recorded for the complementary regime. Nothing here closes node
S1 and nothing depends on subtree H. **`strict_closed = false`**, with the obstruction stated
in section 11. Program
[`b4-s1-excursions-repair-jperi-and-launch.chem.py`](b4-s1-excursions-repair-jperi-and-launch.chem.py):
`uv run chemlean` reports `not finished (45 theorems; resting 5 on sorry, 38 on assumptions)`;
`--sorries` lists exactly the three named steps. No float run is used.

## 1. Sources, with read status

| Source | Status |
| --- | --- |
| [`c1-a1-launch-J-from-strict-gap-floor`](c1-a1-launch-J-from-strict-gap-floor.md) sections 1 to 6 | **read in full.** The statement, the factorisation, the tide bound and the Volterra comparison; its two named `sorry`s are the content of sections 3 and 4 here. |
| [`c1-a2-uniform-margin-iff-bounded-with-strict-floor`](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md) sections 1, 4, 6 | **read in full.** J-peri is its join 7 (`actual_gap_reaches_the_osculating_periapsis`); START(S) is section 1; the a2 use of J-peri is section 4. |
| [`s1-tidal-force-and-potential-bounds-general`](s1-tidal-force-and-potential-bounds-general.md) sections 1 to 4 | **read in full.** The equations of motion (J1), `T = -m3 int DF q ds`, `\|\|DF\|\| = 2/rho^3`, `\|\|Y'' + m_tot N/R^2\|\| <= 12 m_tot r^2/R^4`. |
| [`b4-s1-excursions-b4-compact-j-peri`](b4-s1-excursions-b4-compact-j-peri.md) and its `.chem.py` | **read in full.** The NOHIT sibling. Its mechanised operator-norm direction bound is reused here; its corrected Volterra kernel confirms defect (B). |
| [`b4-s1-excursions-b4-compact-launch-j-from-floor`](b4-s1-excursions-b4-compact-launch-j-from-floor.md) | **read.** The other leaf with the mechanised direction bound. |
| [`s1-far-gaps-and-pair-identity`](s1-far-gaps-and-pair-identity.md) | **read.** The far-gap form is `d <= a`, not `d <= 2a`. |
| [`c2-m1-a1-margin-iff-bounded-apocentres`](c2-m1-a1-margin-iff-bounded-apocentres.md) section 3 | **read.** The Jacobi split of the energy (J7). |
| [`b4-s1-excursions-jperi-and-launch`](b4-s1-excursions-jperi-and-launch.md) sections 1 to 11 | **read in full.** The first pass this supersedes. |
| `B-NONH-AUDIT.md` section 3, `CORE-c1-drift.md` section 2, `LEAF_B.md` (node S1), `CONTINUE.md`, `ROUND2.md` | **read.** The residuals r25, r26 and the S1 obligations. |
| `chemlean/docs/specs/language.md`, `every-case.md` | **read.** The proof language and its limits (section 11). |
| GMPS, Chazy, Herman, KAM | quoted by the sources, **not used**; nothing rests on them. |
| Textbook Kepler, Taylor with remainder, mean value inequality, Volterra/Gronwall | recalled, listed as classical inputs (section 12). |

No paper was read and none is quoted. No float run is used; every number below is exact.

## 2. Setting, constants and the two statements

`G = 1`. Pair `(i, j)` is the inner pair, body `k` the far one. `kappa = m_i + m_j`,
`m_tot = kappa + m_k`, `mu_o = kappa m_k/m_tot`, `m_red = m_i m_j/kappa`. `q = x_j - x_i`,
`r = |q|`; `Y` = third body minus the pair centre, `R = |Y|`. Hit distance `d > 0`. Fix
`a_lo, a_hi` with `d <= a_lo <= a_hi`.

At a **launch** `t0`: `R(t0) = S`, `R'(t0) >= 0`. Osculating elements of the pair at `t0`:
`a in [a_lo, a_hi]`, `e in [0, 1)`, `q_p = a(1-e)`, `Q = a(1+e)`, `|s|^2 = kappa a(1-e^2)`,
inner period `T_in = 2 pi sqrt(a^3/kappa) <= T_m = 2 pi sqrt(a_hi^3/kappa)`. Launch margin

    J = |s|^2 - 2 kappa d + kappa d^2/a.

Constants, fixed once, independent of the trip index (the strict floor sets `L = 2 kappa/d^3`
whatever the lower bound on `R`; the `R`-bound only enters `tau_0`):

    L = 2 kappa/d^3,   z = sqrt(L) T_m = 2 pi sqrt2 (a_hi/d)^(3/2),
    tau_0 = 384 m_k a_hi / S^3,   C_T = tau_0 (cosh z - 1)/L = 192 m_k a_hi d^3 (cosh z - 1)/kappa,
    eps = min(delta/2, a_hi),   V = 2 sqrt(m_i m_j/(mu_o d)),   S_1 = 4 m_k kappa d/(m_i m_j),
    S_0(delta) = max( 12 a_hi, (2 C_T/eps)^(1/3), 2 V T_m, (32 m_tot T_m^2)^(1/3), S_1 ).

**J-peri (strict-floor form).** Let `t0` be a launch with the data above and `S >= S_0(delta)`.
Suppose the motion exists on `[t0, t0 + T_in]`, that `R(t) >= S/2` there, and that every pair
gap on `[t0, t0 + T_in]` is `>= d + delta` (`delta > 0`). Then there is `t_p in [t0, t0 + T_in]`
with `r_K(t_p) = q_p` and

    |r(t_p) - q_p| <= C_T S^-3,   so   min_{[t0,t0+T_in]} r <= q_p + C_T S^-3
                                        and  q_p >= d + delta - C_T S^-3.

`C_T` depends on `m_k, kappa, a_hi, d` only. It does not depend on `a_lo`, `delta`, `R'(t0)`,
the angular momentum, the turn radius, or the trip index.

**Launch margin.** Let `t0` be a launch, `S >= S_0(delta)`, and suppose every pair gap on
`[t0, t0 + T_in]` is `>= d + delta`. Then

    J(t0) >= kappa (1 - d/a_lo) (delta - C_T S^-3) >= (3/4) kappa (1 - d/a_lo) delta > 0.

**The `R >= S/2` hypothesis is not extra.** It is supplied either by route a
(`S >= 2 V T_m >= 2 V T_in`, section 5) or by route b (`S^3 >= 32 m_tot T_m^2` and
`R'(t0) >= 0`, section 5); both thresholds are in `S_0(delta)`. So J-peri and the launch margin
hold from the launch data, `S >= S_0(delta)`, and the strict floor alone.

**Correction (A), the constant.** `|T| <= 16 m_k r/R^3` with `r <= 3 a_hi`. If `R >= S/2` the
bound is `tau_0 = 16 * 3 a_hi/(1/2)^3 = 384` times `m_k a_hi/S^3`; if `R >= 3 S/4` it is
`(1024/9) m_k a_hi/S^3 = (8/27) tau_0`. The draft used the `R >= 3 S/4` number with the
`R >= S/2` hypothesis. The honest constant for the stated hypothesis is `384`, so
`C_T = 192 m_k a_hi d^3 (cosh z - 1)/kappa`; the sharper `(512/9) ...` is correct under
`R >= 3 S/4` (route b, or route a with `S >= 4 V T_m`, section 5). The factor `27/8` is exact
(`the_sharper_constant_needs_three_quarters_S`, `the_tide_constant_at_half_S`,
`the_comparison_error_constant`). `S_0` uses the larger, honest `C_T`, so it is valid on both
routes. `S_0` depends on `delta` (c1-a1 correction 1).

## 3. The tide bound over one period

`F(z) = z/|z|^3 = -grad(1/|z|)`. `DF(z) = (Id - 3 n n^T)/|z|^3`, `n = z/|z|`, with eigenvalues
`1, 1, -2` over `|z|^3`, so `||DF(z)|| = 2/|z|^3`. With `l_1 = m_j/kappa`, `l_2 = m_i/kappa`,
`l_1 + l_2 = 1` and `x_k - x_i = Y + l_1 q`, `x_k - x_j = Y - l_2 q`,

    T = m_k [ F(Y - l_2 q) - F(Y + l_1 q) ] = -m_k int_{-l_2}^{l_1} DF(Y + s q) q ds,

an interval of length `l_1 + l_2 = 1`. So `|T| <= m_k * (2/rho_min^3) * r`, `rho_min =
min_{|s|<=1} |Y + s q|`. The **direction bound** `|DF(z) h| <= 2|h|/|z|^3` is mechanised
(`cauchy_schwarz_from_a_unit_vector`, `df_direction_norm_at_most_two`,
`operator_norm_reduces_to_the_direction_bound`); the interval integral and the cone are the
named `sorry` `tide_bound_from_s1` (section 12).

**Geometry.** `r <= r_K + err <= Q + eps <= 2 a_hi + a_hi = 3 a_hi`. With `S >= 12 a_hi` and
`R >= S/2`: `r <= S/4 <= R/2`, so `|Y + s q| >= R - |s| r >= R - r >= R/2`. Hence
`rho_min >= R/2` and

    |T| <= 16 m_k r/R^3 <= tau_0 = 384 m_k a_hi/S^3.        (T)

The scalar chains `2/(R/2)^3 = 16/R^3` and `16*3 a_hi/(S/2)^3 = 384 a_hi/S^3` are checked
(`tide_bound_scalar_chain`, `the_pair_stays_inside_the_cone`, `the_tide_constant_at_half_S`).

## 4. The comparison over one period, and the Volterra correction

Let `x_K(t)` be the Kepler solution of `x'' = -kappa x/|x|^3` with `x_K(t0) = q(t0)`,
`x_K'(t0) = q'(t0)`; its osculating elements are `a, e`. **Classical input (Kepler arc):** `x_K`
exists for all time, `r_K <= Q`, `r_K = q_p` once per period, `T_in = 2 pi sqrt(a^3/kappa)`.
This is the `sorry` `the_osculating_kepler_arc_reaches_the_pericentre` (section 12). Put
`E = q - x_K`, `w = |E|`, `f(x) = -kappa x/|x|^3`. Then `E'' = f(q) - f(x_K) + T`,
`E(t0) = E'(t0) = 0`.

**The Lipschitz constant.** Suppose `err <= delta/2` on `[t0, t]`. A point of the segment from
`x_K(t)` to `q(t)` is `z_s = x_K(t) + s(q(t) - x_K(t))`, and

    |z_s| >= |q(t)| - (1-s) err >= (d + delta) - err >= d + delta/2 > d,

using the strict floor `|q| >= d + delta` and `err <= delta/2`. So `x_K` has no collision on
`[t0, t]`, and `||Df|| = 2 kappa/|z|^3 <= 2 kappa/d^3 = L` along the segment. The mean value
inequality gives `|E''| <= L |E| + tau_0` (checked: `the_segment_stays_at_least_half_delta_from_the_origin`,
`the_lipschitz_constant_on_the_period`).

**The Volterra comparison.** Since `E(t0) = E'(t0) = 0`, `E(t) = int_{t0}^t (t-s) E''(s) ds`.
Taking norms and using `|E''| <= L w + tau_0`:

    w(t) <= int_{t0}^t (t-s)(L w(s) + tau_0) ds =: Phi[w](t).        (C)

Let `u(t) = tau_0 (cosh(sqrt L (t-t0)) - 1)/L`. Then `u'' = L u + tau_0`,
`u(t0) = u'(t0) = 0`, i.e. `u = Phi[u]`; `u >= 0` and `u` is increasing on `[t0, t0+T_in]`
(`t-t0 <= T_in <= T_m` and `u` is a positive multiple of `cosh - 1`). Put `D = w - u`.
Subtracting the fixed-point equation from (C),

    D(t) <= int_{t0}^t (t-s) L D(s) ds =: Phi_L[D](t).

`Phi_L` is linear and **positive**. With `D_+ = max(D, 0)` and `M = sup_{[t0,t]} D_+` (finite),
`D <= Phi_L[D] <= Phi_L[D_+]`, and since `Phi_L[D_+] >= 0`, also `D_+ <= Phi_L[D_+]`. Iterating
`N` times, the iterated kernel is

    Phi_L^N[D_+](t) = L^N int_{t0}^t (t-s)^{2N-1}/(2N-1)! D_+(s) ds        (K)

(a standard convolution: the single kernel `(t-s)` convolved `N` times gives exponent
`2N-1`; **this is correction (B)**), so `D_+(t) <= M L^N (t-t0)^{2N}/(2N)!`, the `N`-th term of
`M cosh(sqrt L (t-t0))`, which tends to `0`. Hence `D_+ = 0`, `D <= 0`, `w <= u`. At
`t - t0 <= T_m`, `sqrt L (t-t0) <= sqrt L T_m = z` and `cosh` is increasing, so

    err(t) = w(t) <= tau_0 (cosh z - 1)/L = C_T S^-3.        (G)

The last equality is exact (`the_cosh_of_the_hyperbolic_argument_is_at_least_one`,
`the_hyperbolic_argument_of_cosh`, `the_comparison_error_constant`).

## 5. Supplying `R >= S/2` over the period

**Bootstrap.** Let `I` be the set of `t in I_0 := [t0, t0 + T_in]` such that `x_K` exists on
`[t0, t]` and, on `[t0, t]`, (i) `err <= eps`, (ii) `R >= S/2`. `t0 in I`. On `I` the estimates
of sections 3 and 4 hold, so `err <= C_T S^-3 <= eps/2 < eps`; and, on the route that supplies
(ii), `R > S/2` with room at every interior point. So `I` is open in `I_0` and closed in `I_0`;
`I_0` is connected, so `I = I_0` and (G) holds on all of `I_0`. It remains to show (ii), and the
room at the interior, from the launch data.

**Route a, a speed bound (uses `S >= 2 V T_m`, `S >= S_1`; closes (ii) and gives the room).**
The Jacobi split at any time with `R >= S/2` reads `(mu_o/2)|Y'|^2 = E - E_pair +
m_k[m_i/d_i + m_j/d_j]`, with `E = -e < 0`, `E_pair >= -m_i m_j/d`, and `d_i, d_j >= R - r >=
S/2 - 3 a_hi >= S/4` (as `S >= 12 a_hi`). So

    (mu_o/2)|Y'|^2 <= -e + m_i m_j/d + 4 m_k kappa/S <= 2 m_i m_j/d

once `S >= S_1 = 4 m_k kappa d/(m_i m_j)`. Hence `|Y'| <= V = 2 sqrt(m_i m_j/(mu_o d))`, so
`R(t) >= R(t0) - V(t-t0) >= S - V T_in >= S/2` once `S >= 2 V T_in`
(`launch_speed_bound_from_the_energy`, `the_speed_constant`,
`far_body_stays_at_half_S_from_the_launch_speed`). **The room (correction (C)):** for `0 <= tau <
T_in`, `S >= 2 V T_m >= 2 V T_in` gives `V tau < V T_in <= S/2`, hence `R > S/2` *strictly*
(`the_speed_route_keeps_strict_room_before_the_period_ends`). So the bootstrap closes on route a
without the draft's false claim `R >= 3 S/4`.

**Route b, the outer acceleration (uses `S^3 >= 32 m_tot T_m^2` and `R'(t0) >= 0`).** Item 3 of
[s1-tidal](s1-tidal-force-and-potential-bounds-general.md) gives `|Y'' + m_tot N/R^2| <=
12 m_tot r^2/R^4`, so `|Y''| <= m_tot/R^2 + 12 m_tot r^2/R^4 <= 16 m_tot/S^2` while `R >= S/2`,
`r <= 3 a_hi`, `S >= 12 a_hi`. `R'' = N.Y'' + (|Y'|^2 - R'^2)/R >= -|Y''|`. With `R'(t0) >= 0`:
`R'(t) >= -16 m_tot(t-t0)/S^2`, so `R(t) >= S - 8 m_tot T_m^2/S^2 >= 3 S/4` once
`S^3 >= 32 m_tot T_m^2` (`far_body_stays_far_from_the_outer_acceleration`). Since `3 S/4 > S/2`,
the bootstrap closes with room.

Both routes are inside `S_0(delta)`. Route a is the one the task names (`S >= 2 V T_in`); route b
is the c1-a1 form and uses the outbound hypothesis `R'(t0) >= 0` (c1-a1 correction 2). **With the
larger threshold `S >= 4 V T_m`** route a also reaches `R >= 3 S/4`
(`far_body_reaches_three_quarters_S_from_the_launch_speed`), at which point the sharper tide
constant `(1024/9)` and `C_T^* = (512/9) ...` apply — this is the regime the draft implicitly used.

## 6. J-peri, closed

`x_K` runs through a full period on `I_0`, so there is `t_p in I_0` with `r_K(t_p) = q_p`
(Kepler arc). The floor gives `r(t_p) >= d + delta`, and (G) gives `|r(t_p) - q_p| <=
err(t_p) <= C_T S^-3` (reverse triangle inequality). Hence

    q_p >= r(t_p) - err(t_p) >= d + delta - C_T S^-3,   and
    min_{I_0} r <= r(t_p) <= r_K(t_p) + err(t_p) <= q_p + C_T S^-3.

That is J-peri with `eta(S) = C_T S^-3` (checked: `the_true_gap_meets_the_osculating_pericentre`,
`the_period_minimum_is_at_most_the_osculating_pericentre_plus_the_error`,
`the_strict_floor_becomes_a_pericentre_gap`). QED.

**The sibling's NOHIT route.** [`b4-s1-excursions-b4-compact-j-peri`](b4-s1-excursions-b4-compact-j-peri.md)
runs the same comparison with only the NOHIT floor `r >= d`, keeping the segment at distance
`>= d/2`, hence `L = 16 kappa/d^3`, `z = 8 pi (a_hi/d)^(3/2)`, `C = 24 m_k a_hi d^3 (cosh z -
1)/kappa`, and `q_p >= d - C S^-3`. The strict floor here gives a tighter `L = 2 kappa/d^3` and
the `delta` form a2 uses, at the cost of assuming the strict floor. Both are correct.

## 7. Interfaces

* **To node S2 (compact phase).** The lemma does not control the compact phase. In the assembly
  of S1 it supplies, at every launch, a fresh `J >= (3/4) kappa (1 - d/a_lo) delta` from a floor
  `delta` on the following period (this is (i-b) of
  [c1-a2](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md)). The floor on the compact
  phase is (i-c), node S2, still open. No sum over trips is used.
* **To c1.** The lemma turns a strict floor over one period into a fresh launch margin with no
  trip index; it does not produce the floor (`inf_n delta_n > 0`), which is the open content of
  c1 (see [CORE-c1-drift](CORE-c1-drift.md)).
* **To subtree H.** None. Node S1 is outside H; nothing here uses the polar band.

## 8. The launch margin, and the `q_p < d` alternative

**The exact factorisation.** With `q_p = a(1-e)`, `Q = a(1+e)`: `q_p Q = a^2(1-e^2)`,
`q_p + Q = 2a`, so

    (kappa/a)(q_p - d)(Q - d) = kappa a(1-e^2) - 2 kappa d + kappa d^2/a = J.        (F)

Since `a >= a_lo >= d` and `e >= 0`, `Q - d >= a - d >= 0`, so the sign of `J` is the sign of
`q_p - d` (`J_factorisation`, `J_is_also_the_pericentre_form`,
`the_apocentre_clears_d_when_the_pericentre_does`).

**The floor gives a positive pericentre gap.** By section 6, `q_p >= d + delta - C_T S^-3
=: d + eta`. `S >= S_0(delta)` gives `C_T S^-3 <= eps/2 <= delta/4`, so `eta >= 3 delta/4 > 0`
(`at_S0_the_comparison_error_is_below_a_quarter_delta`, `eta_positive_regime_applies`).
Multiplying the two nonnegative lower bounds in (F), with `(Q - d)/a >= 1 - d/a >= 1 - d/a_lo >= 0`
(`the_apocentre_factor_is_at_least_one_minus_d_over_a_lo`):

    J = kappa (q_p - d)(Q - d)/a >= kappa (1 - d/a_lo) eta >= (3/4) kappa (1 - d/a_lo) delta.

The assembly is `the_strict_floor_gives_the_launch_margin`. Every step is algebra; the only
dynamical input is section 6. The alternative quadratic form `J >= kappa (delta/2)^2/a_hi`
(a2's `j_*`) follows from `Q >= q_p >= d + delta/2` and `a <= a_hi`
(`the_pericentre_gap_gives_the_launch_margin_quadratic`).

**The `q_p < d` alternative, resolved.** The two-factor identity (F) has a second regime. If
`q_p < d` then `q_p - d < 0` and `Q - d >= 0`, so `J <= 0`
(`a_pericentre_below_d_makes_the_margin_nonpositive`). The exact two-factor bound there is
`J = kappa (q_p - d)(Q - d)/a >= kappa eta (Q - d)/a`, and with `(Q - d)/a <= Q/a <= 2 a_hi/a_lo`
this is `J >= kappa eta (2 a_hi/a_lo)`; for `eta < 0` this is **weaker** (more negative) than the
claimed `kappa (1 - d/a_lo) eta`, so the claimed simple bound is **not** implied by the
factorisation in this regime (`two_factor_bound_negative_regime`,
`the_apocentre_factor_is_at_most_two_a_hi_over_a_lo`). Concrete numbers: `kappa = 1`, `d = 1`,
`a_lo = 2`, `a_hi = 4`, `a = 3`, `e = 9/10` give `q_p = 3/10 < d`, `Q = 57/10`,
`eta = q_p - d = -7/10`; the claimed right side is `(1 - 1/2)(-7/10) = -7/20`, while
`J = (1/3)(-7/10)(47/10) = -329/300 < -7/20`. So the claim fails by the factorisation alone.

**Resolution.** The regime is **vacuous at `S >= S_0(delta)`**: by section 6 and the corrected
`S_0`, `q_p >= d + eta` with `eta >= 3 delta/4 > 0`, so `q_p > d`
(`vacuity_of_the_pericentre_below_d_alternative`). The necessary hypothesis is exactly
`C_T S^-3 < delta`, which `S >= S_0(delta)` supplies. So the launch-margin statement is true with
its stated constant; it is neither weakened nor dropped, and the sharp two-factor form is recorded
for the complementary regime. This makes precise c1-a1 section 2, correction 1 ("the proof does
not reach that case; I do not know a counterexample").

## 9. START(S) and the initial partial trip

**Hypothesis START(S): `R(0) <= S`.** At `t = 0`, either `R(0) < S` (a compact phase) or
`R(0) = S` (a crossing). A crossing with `R'(0) >= 0` is a launch; a crossing with `R'(0) < 0`
is the first instant of a compact phase. In every case no time before the first launch has
`R > S`. Hence, under START(S), every `t >= 0` lies in a compact phase `{R <= S}` or inside a
maximal trip `{R > S}` that begins at an outward crossing (a launch)
(`start_below_S_puts_the_start_in_a_compact_phase_or_at_a_crossing`,
`a_crossing_is_outward_or_inward`, `every_time_is_in_a_compact_phase_or_inside_a_trip`). The
launch estimates of sections 3 to 8 therefore apply to **every** trip, and the compact phases are
the only part they do not control.

A start with `R(0) > S` is not a launch and not a compact phase: it lies in an **initial partial
trip** `{R > S}` that began before `t = 0`. NOHIT then allows a gap equal to `d` at `t = 0`, so
the launch estimate does not reach it (c1-a2 section 1). START(S) is exactly the hypothesis that
rules this out; the alternative is to apply the same estimate at `t = 0` with `R(0)` in place of
`S` (not carried here).

## 10. Program and exact results

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run ruff check three_bodies/leaves/b4-s1-excursions-repair-jperi-and-launch.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-repair-jperi-and-launch.chem.py
uv run chemlean three_bodies/leaves/b4-s1-excursions-repair-jperi-and-launch.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-repair-jperi-and-launch.chem.py
```

Recorded exactly:

* `ruff check` / `ruff format --check`: **clean** (`All checks passed!`, `1 file already formatted`).
* `chemlean`: `not finished (45 theorems; resting 5 on sorry, 38 on assumptions)`. No false claim.
* `--sorries`: lists exactly the three named steps of section 12
  (`tide_bound_from_s1`, `volterra_comparison`, `the_osculating_kepler_arc_reaches_the_pericentre`);
  the two assemblies `J_peri_assembly` and `whole_leaf` inherit them. No other step rests on one.
* **Negative controls** (temp copies, not kept). `384 -> 383` in `the_tide_constant_at_half_S`:
  chemlean reports it *cannot show* `(- 16 m_k r + R^3 tau_0)/R^3 >= 0` for every case.
  `192 -> 191` in `the_comparison_error_constant`: chemlean reports the identity **does not hold
  in every case** and prints a counterexample. `27/8 -> 28/8` in
  `the_sharper_constant_needs_three_quarters_S`: chemlean reports the theorem **is false**. So the
  corrected constants and the `27/8` factor are load-bearing.
* No float run. The general-theorem check `--sorries three_bodies/general_theorem.chem.py` was not
  run: no file there was changed. No node closes; **`strict_closed = false`**.

## 11. A precise obstruction to strict closure

The three named steps are the leaf's whole analytic edge; each resists every mechanism the
language offers, so **no refinement of this leaf can close it inside chemlean**. Precisely:

1. **No vectors.** `unknown` is a scalar with a unit. The unknowns `q, Y, x_K` and the maps
   `F(z) = z/|z|^3`, `DF(z) = (Id - 3 n n^T)/|z|^3` are vector- and matrix-valued; the equations
   of motion and the operator norm cannot even be *stated* (`language.md`; the mechanised
   direction bound is a scalar polynomial identity only *because* the components are named one by
   one).
2. **No integrals.** `T = -m_k int_{-l_2}^{l_1} DF(Y + s q) q ds` and `E(t) = int_{t0}^t
   (t-s) E''(s) ds` are integrals; the language has none.
3. **No `cosh` of an unknown.** The comparison bound is `tau_0 (cosh z - 1)/L` with `z` an
   unknown combination of `kappa, a_hi, d`. `every-case.md` says `exp` and `log` of an unknown are
   not in the language, and `cosh` is not a library operation on unknowns at all.
4. **No second-order comparison rule.** The only comparison rule is `gronwall`
   (`prover.py::gronwall`), for a scalar *first-order* `g' <= K g + c` on a concrete rate system;
   the needed step is the second-order Volterra inequality `w <= Phi[w]` for an arbitrary
   continuous `w = |E|` with the zero initial datum, which no rule covers.

So the leaf is correctly **proved-conditional**: the argument is complete by hand, but the missing
steps are the *language's*, not the argument's. Discharging them needs a new proof rule (a scalar
Volterra/`cosh` comparison, or a vector-ODE comparison), which per the repository rules belongs in
chemlean with its part in `certificates.py`, its tests and an ADR, **as a separate pull request** —
never a relaxation of the checker, and never part of a leaf.

## 12. Joins no program checks, and the named sorries

The three named `sorry`s, each with a complete hand proof at the section named:

1. `tide_bound_from_s1` — the length-one interval integral `T = -m_k int DF(Y + s q) q ds` and the
   cone `|Y + s q| >= R/2` giving `|T| <= 16 m_k r/R^3` (section 3). Its operator-norm direction
   bound is **mechanised** (Part A of the program).
2. `volterra_comparison` — the second-order comparison `w <= tau_0 (cosh(sqrt L (t-t0)) - 1)/L`
   (section 4). Shown in full, with the corrected kernel (correction (B)).
3. `the_osculating_kepler_arc_reaches_the_pericentre` — the Kepler arc exists, `r_K <= Q`,
   `r_K = q_p` once per period, `T_in <= T_m` (section 4). Textbook Kepler; M has one zero per
   `2 pi`.

**Classical inputs** (standard facts, hand-applied, no source read for their content): the
equations of motion from Newton's law (J-set, section 3); the mean value inequality and Taylor
with integral remainder (section 4); the Jacobi split of the energy
(`E = E_pair + (mu_o/2)|Y'|^2 - m_k[m_i/d_i + m_j/d_j]`, J7, section 5); the standard convolution
identity for the iterated kernel (section 4); the outer-acceleration bound
`|Y'' + m_tot N/R^2| <= 12 m_tot r^2/R^4` from [s1-tidal](s1-tidal-force-and-potential-bounds-general.md)
item 3. The program's 38 "assumptions" are the `given(...)` hypotheses of the scalar steps (such as
`eps <= delta/2`, `2 C_T/eps <= S^3`), not unproved mathematics.

## 13. What this leaf does not do

* It does not decide any rational start, and it does not close node S1 (the compact-phase floor is
  node S2, the uniform-in-`n` floor is node M1).
* It does not turn the `q_p < d` case into a counterexample orbit; it shows the case is never
  reached at the corrected `S_0(delta)` and records the sharp two-factor form above it.
* It adds no rule to chemlean and does not make the checker laxer. It edits only its two owned
  files and supersedes [`b4-s1-excursions-jperi-and-launch`](b4-s1-excursions-jperi-and-launch.md)
  (keeping its constants, removing its four program `sorry`s down to the three irreducible ones,
  and repairing its J-peri statement).
