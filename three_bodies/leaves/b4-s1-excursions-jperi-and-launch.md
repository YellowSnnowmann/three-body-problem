# b4-s1-excursions-jperi-and-launch: J-peri and the launch margin J, with the q_p < d case

Integration leaf for node S1. Carries residuals **s1-excursions-r25** (the c1-a1 launch margin J from
a strict gap floor) and **s1-excursions-r26** (the c1-a2 J-peri step) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 3. It proves two estimates about one inner period after a
launch, gives explicit constants, mechanises the tide bound and the scalar part of the Volterra
comparison, resolves the previously uncovered `q_p < d` alternative (c1-a1 section 2, correction 1),
and states the START(S) hypothesis (c1-a2 section 1) for the initial leg.

Program: [b4-s1-excursions-jperi-and-launch.chem.py](b4-s1-excursions-jperi-and-launch.chem.py).

## Status

**proved-conditional.** The two estimates are proved by hand in sections 3 to 7, every algebraic step
is checked in the program, and the four analytic steps are named `sorry`s (section 9). The `q_p < d`
alternative is **resolved** (section 6): not dropped, not refuted, but shown **vacuous** at the
corrected `S_0(delta)`, with the sharp two-factor form recorded for the complementary regime. Nothing
here closes node S1, and no step depends on subtree H. **`strict_closed = false`.**

## Joins made by reading, and sources

No program checks these; the program checks scalar statements about the named quantities.

* **J-set.** Equations of motion `q'' = -kappa q/r^3 + T`, `T = m_k[F(Y-l_2 q) - F(Y+l_1 q)]`,
  `Y'' = -m_tot[l_2 F(Y+l_1 q) + l_1 F(Y-l_2 q)]`, and the Jacobi split
  `E = E_pair + (mu_o/2)|Y'|^2 - m_k[m_i/d_i + m_j/d_j]`. From
  [s1-tidal-force-and-potential-bounds-general](s1-tidal-force-and-potential-bounds-general.md)
  sections 1 and 2, and [c2-m1-a1](c2-m1-a1-margin-iff-bounded-apocentres.md) section 3.1.
* **J-op.** `||DF(z)|| = 2/|z|^3` (eigenvalues `1, 1, -2`). The operator norm, not a scalar inequality.
  [s1-tidal](s1-tidal-force-and-potential-bounds-general.md) section 2.
* **J-kepler.** Textbook: `r_K <= Q = a(1+e)`, `min` over a period of `r_K` is `q_p = a(1-e)`,
  `|s|^2 = kappa a(1-e^2)`, period `T_in = 2 pi sqrt(a^3/kappa)`.
* **J-osc.** The true gap lies on the osculating ellipse: `r(t) <= a(1+e) <= 2 a_hi`.
* **J-pair.** On a trip the nearest pair `{i,j}` does not change when `S > P/e + d`
  ([c1-a2](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md) join 2). Used only to say the
  quantity `J` above is the one of the same pair.
* **J-far.** The far-gap form is `d <= a`, not `d <= 2a`
  ([s1-far-gaps-and-pair-identity](s1-far-gaps-and-pair-identity.md); CONTINUE.md correction).
* **J-instantiate.** chemlean does not link the unknowns of different theorems; the assemblies join
  with `and`.

| Source | Read status |
| --- | --- |
| `s1-tidal-force-and-potential-bounds-general.md` sections 1, 2 | read |
| `c1-a1-launch-J-from-strict-gap-floor.md` sections 1 to 6 | read |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` sections 1, 4 | read |
| `r2-g1-drift-uniform-S-star.md` (`J`, (O1) to (O4)) | read |
| `m1o-reentry-same-pair-gap-floor.md` sections 1 to 3 | read (setting, launch convention `R' > 0`) |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` section 3 | read (Jacobi split, tide bound T1) |
| `s1-far-gaps-and-pair-identity.md`, `LEAF_B.md`, `B-NONH-AUDIT.md` section 3, `ROUND2.md` | read |
| GMPS, Chazy, Herman, KAM | quoted by the sources, **not used**; nothing rests on them |
| Textbook Kepler, Gronwall/Volterra, mean value inequality | recalled, named `sorry`s (section 9) |

No float run is used. The program is exact.

## 1. Setting

`G = 1`. Pair `(i, j)` is the inner pair, body `k` the far one. `kappa = m_i + m_j`, `m_tot = kappa + m_k`,
`mu_o = kappa m_k/m_tot`, `m_red = m_i m_j/kappa`. `q = x_j - x_i`, `r = |q|`; `Y` = third body minus the
pair centre, `R = |Y|`. Hit distance `d > 0`. Fix `a_lo, a_hi` with `d <= a_lo <= a_hi`.

At a **launch** `t0`: `R(t0) = S`, `R'(t0) >= 0`. Osculating elements of the pair at `t0`: `a in [a_lo, a_hi]`,
`e in [0, 1)`, `q_p = a(1-e)`, `Q = a(1+e)`, `|s|^2 = kappa a(1-e^2)`, inner period
`T_in = 2 pi sqrt(a^3/kappa) <= T_m = 2 pi sqrt(a_hi^3/kappa)`. Launch margin

    J = |s|^2 - 2 kappa d + kappa d^2/a.

Constants (fixed once, independent of the trip index):

    L = 2 kappa/d^3,   z = sqrt(L) T_m = 2 pi sqrt2 (a_hi/d)^(3/2),
    C_T = (512/9) m_k a_hi d^3 (cosh z - 1)/kappa,
    eps = min(delta/2, a_hi),   V = 2 sqrt(m_i m_j/(mu_o d)),   S_1 = 4 m_k kappa d/(m_i m_j),
    S_0(delta) = max( 12 a_hi, (2 C_T/eps)^(1/3), 2 V T_m, S_1 ).

## 2. The two statements

**J-peri.** Let `t0` be a launch with the data of section 1. Suppose the motion exists on
`[t0, t0 + T_in]`, that `R(t) >= S/2` there, and that every pair gap on `[t0, t0 + T_in]` is `>= d + delta`
(`delta > 0`). Then

    min_{[t0, t0+T_in]} r(t)  <=  q_p + eta(S),   eta(S) = C_T S^-3.

`C_T` depends on `m_k, kappa, a_hi, d` only. It does not depend on `a_lo`, `delta`, `R'(t0)`, the
angular momentum, the turn radius, or the trip index.

**Launch margin.** Let `t0` be a launch, `S >= S_0(delta)`, and suppose every pair gap on
`[t0, t0 + T_in]` is `>= d + delta`. Then

    J(t0)  >=  kappa (1 - d/a_lo)(delta - C_T S^-3)  >=  (3/4) kappa (1 - d/a_lo) delta  >  0.

**Revised statement (`R >= S/2` removed).** The hypothesis `R(t) >= S/2` in J-peri is supplied either by
the speed bound (`S >= 2 V T_in`, section 5, route a) or by the outer-acceleration bound
(`S^3 >= 32 m_tot T_m^2`, section 5, route b). With either, J-peri and the launch margin hold with no
extra hypothesis beyond the launch data and the strict floor.

## 3. The exact factorisation (program: `J_factorisation`, `J_is_also_the_pericentre_form`)

With `q_p = a(1-e)`, `Q = a(1+e)`: `q_p Q = a^2(1-e^2)`, `q_p + Q = 2a`. Hence

    (kappa/a)(q_p - d)(Q - d) = (kappa/a)(a^2(1-e^2) - 2 a d + d^2)
                              = kappa a(1-e^2) - 2 kappa d + kappa d^2/a = J.      (F)

This is exact, with no use of the flow. Since `a >= a_lo >= d` and `e >= 0`, `Q - d >= a - d >= 0`
(`the_apocentre_clears_d_when_the_pericentre_does`). So the sign of `J` is the sign of `q_p - d`, and
`J > 0` iff `q_p > d`. The rest of the lemma finds `q_p - d` from the floor.

## 4. The tide bound and the Volterra comparison over one period

Let `x_K(t)` be the Kepler solution of `x'' = -kappa x/|x|^3` with `x_K(t0) = q(t0)`, `x_K'(t0) = q'(t0)`;
its osculating elements are `a, e`. Put `err(t) = |q(t) - x_K(t)|`. Fix `t in I_0 := [t0, t0 + T_in]`,
`T_in <= T_m`.

**Bootstrap.** Let `I` be the set of `t in I_0` such that `x_K` exists on `[t0, t]` and, on `[t0, t]`,
(i) `err <= eps`, (ii) `R >= S/2`. `t0 in I` (`err = 0`, `R = S`).

**Step 0, geometry.** `r_K <= Q <= 2 a_hi`, so `r <= r_K + err <= 3 a_hi`. With `S >= 12 a_hi` and
`R >= S/2`: `r <= S/4 <= R/2`. So `|Y + s q| >= R - r >= R/2` for `|s| <= 1`
(program: `pair_stays_inside_the_cone`).

**Step 1, the tide** (re-proved; item 1 of [s1-tidal](s1-tidal-force-and-potential-bounds-general.md)).
`T = -m_k int_{-l_2}^{l_1} DF(Y + s q) q ds`, an interval of length one, and `||DF(z)|| = 2/|z|^3`
(J-op). So `|T| <= m_k * 2 * r/(R/2)^3 = 16 m_k r/R^3` (program: `tide_bound_scalar_chain`).

**Step 2, the far body stays far.** By step 4 below, `R >= 3 S/4`. With `r <= 3 a_hi`:

    |T| <= 16 m_k (3 a_hi)/(3 S/4)^3 = (1024/9) m_k a_hi/S^3 =: tau_0.

(program: `tide_constant_at_three_quarters_S`).

**Step 3, comparison.** Put `E = q - x_K`, `f(x) = -kappa x/|x|^3`. Then `E'' = f(q) - f(x_K) + T`,
`E(t0) = E'(t0) = 0`. The segment from `x_K` to `q` has norm at least `|q| - err >= d + delta - eps >= d +
delta/2 > d` (floor hypothesis; `eps <= delta/2`). So `x_K` has no collision on `[t0, t]`, and
`||Df|| = 2 kappa/|x|^3 <= 2 kappa/d^3 = L`. The mean value inequality gives `|E''| <= L |E| + tau_0`
(named `sorry` `o_kepler_comparison_existence`).

**Step 4, Volterra comparison** (named `sorry` `volterra_comparison`). Let `w = |E|`. From
`E(t) = int (t-s) E''(s) ds`, `w(t) <= int_{t0}^t (t-s)(L w(s) + tau_0) ds`. Let `u` solve
`u'' = L u + tau_0`, `u(t0) = u'(t0) = 0`, i.e. `u = tau_0 (cosh(sqrt L (t-t0)) - 1)/L`. Then `D = w - u`
obeys `D <= int (t-s) L D ds`, and induction on `n` gives `D_+(t) <= M L^n (t-t0)^{2n}/(2n)! -> 0`, so
`D_+ = 0` and `w <= u`. At `t - t0 <= T_m`, `sqrt(L) T_m = z`, so

    err(t) <= tau_0 (cosh z - 1)/L = C_T S^-3.        (G)

Here `L T_m^2 = (2 kappa/d^3)(4 pi^2 a_hi^3/kappa) = 8 pi^2 (a_hi/d)^3`, i.e. `sqrt(L) T_m = z`
(program: `hyperbolic_argument_of_cosh`, `tide_error_constant`).

**Step 5, closing.** `S >= (2 C_T/eps)^(1/3)` gives `C_T S^-3 <= eps/2 < eps`, and step 4 of section 5
gives `R >= 3 S/4 > S/2`. So on `I` both (i) and (ii) hold with room. `I` is closed and open in `I_0`,
which is connected, so `I = I_0`: (G) holds on all of `I_0`.

**J-peri.** `x_K` runs through a full period on `I_0`, so some `t_p in I_0` has `r_K(t_p) = q_p`. The
floor gives `r(t_p) >= d + delta`, and (G) gives `|r(t_p) - r_K(t_p)| <= C_T S^-3`. Hence

    q_p >= d + delta - C_T S^-3,   and   min_{I_0} r <= r(t_p) <= q_p + C_T S^-3.       (H)

The second inequality is J-peri with `eta(S) = C_T S^-3` (program:
`the_period_minimum_is_at_most_the_osculating_pericentre_plus_the_error`,
`the_strict_floor_becomes_a_pericentre_gap`). QED.

## 5. Supplying `R >= S/2` over the period

**Route a, a speed bound (uses the energy; condition `S >= 2 V T_in`).** The Jacobi split (J-set) at any
time with the floor `r >= d` reads `(mu_o/2)|Y'|^2 = E - E_pair + m_k[m_i/d_i + m_j/d_j]`, and
`E_pair = (1/2) m_red|q'|^2 - m_i m_j/r >= -m_i m_j/d`, while `E = -e < 0`. With `R >= S/2` and
`r <= 2 a_hi`, `d_i, d_j >= R - r >= S/2 - 2 a_hi >= S/4` (as `S >= 8 a_hi`). So

    (mu_o/2)|Y'|^2 <= -e + m_i m_j/d + m_k kappa/(S/4) <= m_i m_j/d + 4 m_k kappa/S <= 2 m_i m_j/d,

once `S >= S_1 = 4 m_k kappa d/(m_i m_j)`. Hence `|Y'| <= V = 2 sqrt(m_i m_j/(mu_o d))` (program:
`launch_speed_bound_from_the_energy`). Energy conservation makes the same bound hold at every time of the
window where `R >= S/2`, so `R(t) >= R(t0) - V(t - t0) >= S - V T_in >= S/2` once `S >= 2 V T_in`
(program: `far_body_stays_at_half_S_from_the_launch_speed`). The bootstrap of section 4 closes it.

**Route b, the outer acceleration (c1-a1's route; condition `S^3 >= 32 m_tot T_m^2`).** Item 3 of
[s1-tidal](s1-tidal-force-and-potential-bounds-general.md) gives `|Y''| <= 16 m_tot/S^2` while
`R >= S/2`, so `R'' = N.Y'' + (|Y'|^2 - R'^2)/R >= -|Y''| >= -16 m_tot/S^2`. With `R'(t0) >= 0`:
`R'(t) >= -16 m_tot(t-t0)/S^2` and `R(t) >= S - 8 m_tot T_m^2/S^2 >= 3 S/4` once `S^3 >= 32 m_tot T_m^2`
(program: `far_body_stays_far_from_the_outer_acceleration`). Since `3S/4 > S/2`, this also closes the
bootstrap.

Either route replaces the hypothesis `R >= S/2` in section 4. Route a is the one the task names
(`S >= 2 V T_in`); route b is the c1-a1 form.

## 6. The launch margin, and the `q_p < d` alternative

Take a launch with the floor `r >= d + delta` on `[t0, t0 + T_in]` and `S >= S_0(delta)`.

**The floor becomes a positive pericentre gap.** By section 4, `q_p >= d + delta - C_T S^-3 =: d + eta`.
The corrected `S_0` gives `C_T S^-3 <= eps/2 <= delta/4`, so `eta >= 3 delta/4 > 0` and `q_p > d`
(program: `at_S0_the_comparison_error_is_below_a_quarter_delta`, `eta_positive_regime_applies`). Then `q_p -
d >= eta >= 0` and, from section 3, `(Q - d)/a >= 1 - d/a >= 1 - d/a_lo >= 0`. Multiplying the two
nonnegative lower bounds in (F):

    J = kappa (q_p - d)(Q - d)/a >= kappa (1 - d/a_lo) eta >= (3/4) kappa (1 - d/a_lo) delta > 0.

(program: `two_factor_bound_positive_regime`, `the_apocentre_factor_is_at_least_one_minus_d_over_a_lo`,
`the_strict_floor_gives_the_launch_margin`). Every step is algebra; the only dynamical input is (H).

**The `q_p < d` alternative, resolved.** The two-factor identity (F) has a second regime. If `q_p < d`,
then `q_p - d < 0` and `Q - d >= 0`, so `J <= 0` (program:
`a_pericentre_below_d_makes_the_margin_nonpositive`). The exact two-factor bound there is
`J = kappa (q_p - d)(Q - d)/a >= kappa eta (Q - d)/a`, and with `(Q - d)/a <= 2 a_hi/a_lo` (section 3) this
is `J >= kappa eta (2 a_hi/a_lo)`. For `eta < 0` this is **weaker** (more negative) than the claimed
`kappa (1 - d/a_lo) eta`, so the claimed simple bound is **not** implied by the factorisation in this
regime. Concrete numbers: `kappa = 1`, `d = 1`, `a_lo = 2`, `a_hi = 4`, `a = 3`, `e = 9/10` give
`q_p = 3/10 < d`, `Q = 57/10`, `eta = q_p - d = -7/10`; the claimed right side is
`(1 - 1/2)(-7/10) = -7/20`, while `J = (1/3)(-7/10)(47/10) = -329/300 < -7/20`. So the claim is false
by the same argument alone (program: `two_factor_bound_negative_regime`,
`the_apocentre_factor_is_at_most_two_a_hi_over_a_lo`).

**Resolution.** The regime is **vacuous at `S >= S_0(delta)`**: by (H) and the corrected `S_0`,
`q_p >= d + eta` with `eta >= 3 delta/4 > 0`, so `q_p > d` (program:
`vacuity_of_the_pericentre_below_d_alternative`). The necessary hypothesis is exactly `C_T S^-3 < delta`,
which `S >= S_0(delta)` supplies. So the launch-margin statement is true with its stated constant, and it
is neither weakened nor dropped: the alternative is excluded, and the sharp two-factor form is recorded
for the complementary regime where it would be needed. This makes precise c1-a1 section 2, correction 1
("the proof does not reach that case; I do not know a counterexample").

## 7. START(S) and the initial partial trip (program: `start_below_S_...`, `every_time_...`)

**Hypothesis START(S): `R(0) <= S`.** At `t = 0`, either `R(0) < S` (a compact phase) or `R(0) = S` (a
crossing of the section). A crossing with `R'(0) >= 0` is a launch; a crossing with `R'(0) < 0` is the
first instant of a compact phase. In every case no time before the first launch has `R > S`. Hence,
under START(S), every `t >= 0` lies in a compact phase `{R <= S}` or inside a maximal trip `{R > S}` that
begins at an outward crossing (a launch). The launch estimates of sections 4 to 6 therefore apply to
**every** trip, and the compact phases are the only part they do not control.

A start with `R(0) > S` is not a launch and is not a compact phase: it lies in an **initial partial
trip** `{R > S}` that began before `t = 0`. NOHIT then allows a gap equal to `d` at `t = 0`, so the
launch estimate does not reach it (c1-a2 section 1). START(S) is exactly the hypothesis that rules this
out; the alternative is to apply the same estimate at `t = 0` with `R(0)` in place of `S` (not carried
here). This is the "initial partial trip" the task asks for.

## 8. Inputs from the other S1 leaves, and the interfaces

* **Pair identity (J-pair).** On a trip `{R > S}` with `S > P/e + d` the nearest pair `{i,j}` is constant,
  so `J` above is the margin of the launch pair and the far-gap estimate `R - r >= d` is the same pair's
  ([c1-a2](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md) join 2). Used only to fix the labels.
* **Far-gap form.** The floor used is the corrected `d <= a` ([s1-far-gaps-and-pair-identity](s1-far-gaps-and-pair-identity.md)),
  not `d <= 2a`.
* **Interface to node S2 (compact phase).** The lemma does not control the compact phase. In the
  assembly of S1 it supplies: at every launch, a fresh `J >= (3/4) kappa (1 - d/a_lo) delta` from a floor
  `delta` on the following period (this is (i-b) of
  [c1-a2](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md)). The floor on the compact phase is
  (i-c), node S2, still open. No sum over trips is used: each launch carries the same `S_0(delta)` and the
  same constant.
* **Interface to subtree H.** None. Node S1 is outside H; nothing here uses the polar band, and no
  hypothesis of H enters.

## 9. Sorries and joins

`--sorries` lists exactly four named steps; two assemblies inherit them.

1. `volterra_comparison` — the Volterra/Gronwall comparison `w <= tau_0 (cosh(sqrt L t) - 1)/L`
   (section 4, step 4). Shown by hand there; not mechanised (chemlean has `gronwall` only for a scalar
   first-order `g' <= K g + c`, and this is a second-order/Volterra comparison).
2. `tide_bound_from_s1` — the operator-norm fact `||DF(z)|| = 2/|z|^3` and the length-one interval
   integral (section 4, step 1). Re-proved by hand in [s1-tidal](s1-tidal-force-and-potential-bounds-general.md)
   section 2; the scalar reduction `2/(R/2)^3 = 16/R^3` is mechanised (`tide_bound_scalar_chain`).
3. `o_kepler_comparison_existence` — existence/continuation of the true and Kepler motions on the period
   and `||Df|| <= 2 kappa/d^3` (mean value inequality) (section 4, step 3).
4. `jacobi_split_of_the_energy` — the Jacobi split used for the speed bound (section 5, route a);
   read from [c2-m1-a1](c2-m1-a1-margin-iff-bounded-apocentres.md) section 3.1.

Joins by reading (no program checks them): J-set, J-op, J-kepler, J-osc, J-pair, J-far, J-instantiate
(the table above). The program checks the algebra of sections 3, 4 (scalar parts), 5, 6 and 7.

## 10. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-jperi-and-launch.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-jperi-and-launch.chem.py
```

Result, recorded exactly:

* `uv run chemlean`: `not finished (32 theorems; resting 6 on sorry, 26 on assumptions)`. No false claim.
* `--sorries`: lists the four named steps of section 9 (`volterra_comparison`, `tide_bound_from_s1`,
  `o_kepler_comparison_existence`, `jacobi_split_of_the_energy`); no other step rests on one.
* `uv run ruff check` and `uv run ruff format --check`: pass on this file.
* No float run. The general-theorem check `--sorries three_bodies/general_theorem.chem.py` was not run:
  no file there was changed. No node closes; **`strict_closed = false`**.

## 11. What this leaf does not do

* It does not decide any rational start, and it does not close node S1 (the compact-phase floor and the
  uniform-in-`n` floor are elsewhere, nodes S2 and M1).
* It does not turn the `q_p < d` case into a counterexample orbit — it shows the case is never reached at
  the corrected `S_0(delta)`, and records the sharp two-factor form for the regime above it.
* It adds no rule to chemlean and does not make the checker laxer. It edits only its two owned files.
