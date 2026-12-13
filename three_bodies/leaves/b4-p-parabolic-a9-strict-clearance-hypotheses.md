# b4-p-parabolic-a9-strict-clearance-hypotheses

Serves node **P3** of [LEAF_B.md](../../../LEAF_B.md) (certify future clearance of the remaining
binary). Covers the inventory residuals `p-parabolic-r33` (H_conv), `p-parabolic-r34` (H_R) and
`p-parabolic-r36` (H_prefix), the three analytic / reduction inputs of
[p3-strict-limit-clearance](p3-strict-limit-clearance.md). Program:
[b4-p-parabolic-a9-strict-clearance-hypotheses.chem.py](b4-p-parabolic-a9-strict-clearance-hypotheses.chem.py).

**Status: proved-conditional.** All three hypotheses are now *proved*, not reduced:

* **H_conv** is proved from [b4-p-parabolic-a7](b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md)
  (J1), a complete hand proof of the P3a limit binary under H1 to H5 that itself carries **no
  sorry**; the only extra steps are the bound-pair inequality (J4) and exact-rational arithmetic.
* **H_R** is proved, and it is not a dynamical estimate at all: once `t_c` is the **last** crossing
  of `S0` — which `R -> infinity` supplies — the radius is above `S0` for all `t >= t_c`
  (section 2). The first version of this leaf reduced H_R *circularly* to "H2's first clause"; the
  point of section 2 is that the first clause is not needed.
* **H_prefix** is proved from [b4-p-parabolic-a2](b4-p-parabolic-a2-validated-prefix-soundness.md)
  (soundness, J2) and [b4-p-parabolic-a3](b4-p-parabolic-a3-prefix-completeness.md) (completeness,
  J3), which rest on named textbook analysis only.

`strict_closed` is **false**: the joins **J1, J2, J3** are made by reading, the standing hypothesis
of the node is **H1 to H5** (the zero-speed escape, which is node P2 and the external hypothesis
H16), and the effectiveness of locating the last crossing is P1 / T1. No new `sorry` is added; the
program carries none.

## Joins made by reading (no program checks these)

1. **J1 (A7).** [b4-p-parabolic-a7](b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md),
   sections 3 to 5, **read in full**. Under H1 to H5 and the size of `S0`: (a) for `t >= t_c`,
   `r <= 2 a_max <= R/8`, `eps <= -E2`, `|s| <= 2 sqrt(m a_max)`, `|h| <= H`; (b) `R' > 0` and
   `sqrt(K) R^(-1/2) <= R' <= sqrt(5K/2) R^(-1/2)`; (c) `R = beta t^(2/3)(1 + O(t^(-2/3)))`,
   `beta = (9K/2)^(1/3)`; (d) `|X - X_inf| <= c_X (2/(3 sqrt K)) R^(-3/2)` for
   `X in {eps, s, A}`; (e) `e_inf < 1` and `rho_inf >= sigma^2/(8m)`; (f) `|N - N_inf| <=
   2 H K^(-1/2) R^(-1/2)`. That leaf proves this by hand and carries **no sorry**. Cited, not
   re-proved; it is the source of every limit and rate below.
2. **J2 (A2).** [b4-p-parabolic-a2](b4-p-parabolic-a2-validated-prefix-soundness.md), **read in
   full**. Soundness of the validated prefix: every `CERT` is correct, so a returned `CERT`
   certifies the floor `min gap > d` on `[0, T]`. Proved from Banach's fixed point theorem, the
   mean value theorem and the intermediate value theorem, which are its three named textbook
   `sorry`s. No H16 dependency.
3. **J3 (A3).** [b4-p-parabolic-a3](b4-p-parabolic-a3-prefix-completeness.md), **read in full**.
   Completeness under a margin and transversality: with the corrected weight recursion (its Route
   A) or the interval-Picard width (its Route B), and named textbook analysis, `CERT` is returned.
   It **removes** the older method hypothesis H-width, which it found false for the plain
   mean-value form.
4. **J4 (bound pair and last crossing).** The Jacobi split of the total energy
   ([b4-a-admission-p3-limit-clearance-total](b4-a-admission-p3-limit-clearance-total.md), Part IV;
   a7 section 3.2), and the elementary real-analysis fact of section 2 that `R -> infinity` with
   `R` continuous makes the set of crossings of a fixed level finite and bounded above. The split
   is textbook; the last-crossing argument uses continuity and the intermediate value theorem.
5. **J5 (H_prefix interface).** H_prefix is A2/A3 read at the single horizon `T_tail`; the
   effective value of `T_tail` (and of `t_c`) is an effectivity question left to P1 / T1, not a
   correctness gap here.

## Sources and read status

* [b4-p-parabolic-a7](b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md),
  [b4-p-parabolic-a2](b4-p-parabolic-a2-validated-prefix-soundness.md),
  [b4-p-parabolic-a3](b4-p-parabolic-a3-prefix-completeness.md),
  [b4-p-parabolic-a8](b4-p-parabolic-a8-periapse-floor-and-sign.md),
  [b4-p-parabolic-a10](b4-p-parabolic-a10-ledgers-and-h16-interface.md),
  [b4-a-admission-p3-limit-clearance-total](b4-a-admission-p3-limit-clearance-total.md),
  [p3-strict-limit-clearance](p3-strict-limit-clearance.md): **read in full.**
* [p1-certified-prefix](p1-certified-prefix.md), [CORE-c3-p2](CORE-c3-p2.md),
  [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8, [LEAF_B.md](../../../LEAF_B.md),
  [CONTINUE.md](../../../CONTINUE.md): **read** the relevant sections.
* Notes 15, 16, 101, 108, 132: **not read here.** Their load-bearing claims are the `sorry`s of the
  leaves above; nothing here rests on a note I did not read, because this leaf uses none.
* No external paper was read; the leaf needs none (it is arithmetic, the Jacobi split, and one
  elementary covering argument). No float run is used as proof. Every number below is exact.

## 0. What the lemma asks, and what changes against the first version

The lemma asks to turn the three conditional inputs of `p3-strict-limit-clearance` into theorems
whose only non-textbook inputs are the standing hypotheses. The first version *reduced* H_conv to a
named input A7, H_prefix to a named input A2/A3, and H_R to "A7's H2 first clause" — and since H2's
first clause **is** H_R, that last line was a restatement, not a reduction. This version proves the
three, and states the one correction to the parent's framing.

**The correction.** The parent writes H_conv with the rate `K/t`. A7 supplies the rate in the
**radius** `R`, not the time: `|X - X_inf| <= c_X (2/(3 sqrt K)) R^(-3/2)`. The conversion to `K/t`
is not free; it uses `R^(3/2) >= (3/4) sqrt(K) t`, which follows from A7 (b) at `t >= 2 t_c`.
Section 3 makes the constant explicit and checks it. This is the only place where H_conv is more
than a restatement of A7.

## 1. Setting and the exact interfaces

`G = 1`. Bodies 1, 2 form the inner pair, body 3 the third. `m = m1 + m2`, `K = m + m3`,
`M_in = m1 m2/m`, `M_out = m m3/K`, `nu = m1 m2/m^2`. Inner variables `q = x2 - x1`, `u = q'`,
`r = |q|`, `eps = |u|^2/2 - m/r`, `s = q x u`, `A = u x s/m - q/r`, `a = m/(2|eps|)`, `e = |A|`,
`rho = a(1-e)`. Outer `Y`, `R = |Y|`, `N = Y/R`, `h = Y x Y'`, `K = m + m3`. Total energy `E < 0`.

The standing hypotheses H1 to H5 of the escape from crossing time `t_c`:

* **H1.** `E < 0`.
* **H2.** `R(t) -> infinity`, `R'(t) -> 0`, and `t_c` is the **last** crossing of `S0`:
  `R(t_c) = S0` and `R(t) > S0` for `t > t_c`.
* **H3.** `r(t_c) <= R(t_c)/4`.
* **H4.** `|s(t_c)| >= sigma > 0`.
* **H5.** The motion is a classical solution on `[t_c, inf)`.

The first clause of the parent's H2 ("`R(t) >= S0` for all `t >= t_c`") is **not** assumed; it is
proved in section 2 from `R -> infinity` and the last-crossing reading of `t_c`.

Constants, computable from `(m1, m2, m3, E, |L|, sigma)`: `a_max = m1 m2/|E|`,
`E2 = |E|/(2 M_in)`, `a_hi = m/(2 E2) = a_max`, `H = (|L| + 2 M_in sqrt(m a_max))/M_out`,
`c_eps = 10 m3 sqrt(m a_max)`, `c_s = 19 m3 a_max^2`, `c_A = 38 m3 a_max^(3/2)/sqrt(m)`,
`c_max = max(c_eps, c_A)`, `L_rho = m/(2 E2^2) + a_max`, `beta = (9K/2)^(1/3)`, and
`S0 >= max{16 a_max, (8/3) m3 m/|E|, 8 H^2/K, (4 c_s/(3 sigma sqrt K))^(2/3)}` as in A7. These
are computable reals, not rationals: `a_max`, `c_eps` and `H` carry `|E|` and square roots. The
parent's word "rational" is loose; only the values and their signs matter for correctness.

**The three conclusions to be proved.** Put `rho_inf = a_inf(1 - e_inf)`,
`K_conv = L_rho c_max (2/(3 sqrt K))(4/(3 sqrt K)) = 8 L_rho c_max/(9 K)`, `T0 = 2 t_c`.

* **H_conv.** For all `t >= T0`: `a(t) > 0`, `0 <= e(t) < 1`, `a(t) <= a_hi`, and
  `|rho(t) - rho_inf| <= K_conv / t`.
* **H_R.** `R(t) >= S0` for all `t >= t_c`, with `S0 >= d + 2 a_hi`.
* **H_prefix.** The floor `min gap > d` on `[0, T_tail]`, `T_tail = max(T0, 2 K_conv/delta)`, is
  certified.

## 2. H_R is a theorem, not an estimate (residual r34)

**Lemma 2.1 (the crossings of a level are finite).** Let `R: [t_0, inf) -> (0, inf)` be
continuous with `R(t) -> infinity` as `t -> infinity`. Then for every `S0 > 0` the set
`Z = {t >= t_0 : R(t) = S0}` is bounded above; if nonempty it has a maximum `t_c`, and `R(t) > S0`
for every `t > t_c`.

*Proof.* `R -> infinity` gives `T` with `R(t) > S0` for all `t > T`, so `Z` is contained in the
compact `[t_0, T]`. On it `R - S0` is continuous, so `Z` is closed, hence compact, hence attains a
maximum `t_c`. Fix `t > t_c`: `t` is not in `Z`, so `R(t) != S0`; the image of the connected set
`(t_c, inf)` under the continuous `R` is connected, so it lies on one side of `S0`. Since
`R(t) > S0` for large `t`, it lies above: `R > S0` on `(t_c, inf)`. QED.

**Proposition 2.2 (H_R).** Under H2 with `t_c` the last crossing, `R(t) >= S0` for all `t >= t_c`.
Moreover `t_c` is an outward crossing, `R'(t_c) > 0`.

*Proof.* The first claim is Lemma 2.1 at `t = t_c`. For the second: `R(t_c) = S0` while
`R(t) > S0` for `t > t_c`, so `R'(t_c) >= 0`. If `R'(t_c) = 0`, then the estimate `R''(t_c) <=
-3K/(4 S0^2) < 0` (A7 (b), valid at `t_c` by H3 and the size of `S0`) gives `R < S0` just after
`t_c`, contradicting `R > S0` on `(t_c, inf)`. Hence `R'(t_c) > 0`. QED

The last step is the only place the pointwise estimate of A7 enters, and only to say the last
crossing is **outward**; the *value* `R >= S0` needs nothing but continuity. Checked scalar cores:
`the_radius_stays_above_the_level_after_the_last_crossing` (the level inequality),
`a_level_crossing_with_negative_curvature_is_outward` (a tangential crossing with `R'' < 0` has
`R <= S0 - c h^2/2 < S0` just after).

**Why the first version's restraint was misplaced.** The first version said H_R is "not a
consequence of the pointwise estimates" and reduced it to H2's first clause. That is true *for an
arbitrary crossing `t_c`*: after an earlier outward crossing the orbit may return below `S0`, and
that return forces a **later** outward crossing (checked: `a_return_after_a_crossing_forces_a_later_
outward_crossing`, the scalar core `R(t_1) < S0 < R(t_2)`). But the reading is fixed: P3 is the
clearance of the **final** leg, so `t_c` is the **last** crossing, and then H_R is immediate. The
"obstruction" was a statement about the wrong `t_c`. What remains a genuine question is only
*effectivity*: producing `t_c` by a finite search is P1 / T1, not a mathematical hypothesis.

## 3. H_conv is proved from A7 (residual r33)

**Claim.** Under H1 to H5 and the size of `S0`, H_conv holds with the constants of section 1.

*Proof.*

**(i) The pair stays bound and `a <= a_hi`.** A7 (a) gives `eps(t) <= -E2 < 0` for all `t >= t_c`.
Then `a(t) = m/(2|eps(t)|) <= m/(2 E2) = a_hi` and `a(t) > 0`
(checked: `a_bound_pair_has_a_semi_major_axis_at_most_the_maximum`).

**(ii) `0 <= e < 1`.** A7 (a) gives `|s(t)| <= 2 sqrt(m a_max)`; A7 (e) and the last term in `S0`
give `|s(t)| >= sigma/2` for all `t` (the change of `s` is at most
`c_s (2/(3 sqrt K)) S0^(-3/2) <= sigma/2`). With `e(t)^2 = 1 + 2 eps(t)|s(t)|^2/m^2`,
`eps <= -E2` and `|s|^2 >= sigma^2/4`,

    e(t)^2 <= 1 - 2 E2 (sigma^2/4)/m^2 = 1 - E2 sigma^2/(2 m^2) < 1,

so `0 <= e(t) < 1` (checked: `the_bound_pair_eccentricity_stays_below_one`).

**(iii) The rate, first the mean-value bound.** `a = m/(2|eps|)` has `|a - a_inf| =
(m/2)|ae_inf - ae|/(ae ae_inf)` with `ae = |eps|, ae_inf = |eps_inf| >= E2`. The mean value bound
`|a - a_inf| <= m |eps - eps_inf|/(2 E2^2)` is an exact inequality (checked:
`the_semi_major_axis_error_is_bounded_by_the_energy_error`). The periapse expansion
`rho - rho_inf = (a - a_inf)(1 - e_inf) - a (e - e_inf)` then gives
`|rho - rho_inf| <= (1 - e_inf)|a - a_inf| + a |e - e_inf| <= L_rho max(|eps - eps_inf|,
|A - A_inf|)`, with `L_rho = m/(2 E2^2) + a_max` and `|e - e_inf| <= |A - A_inf|` (checked:
`the_periapse_error_is_bounded_by_the_element_errors`).

**(iv) The rate, the conversion.** A7 (d) gives `max(|eps - eps_inf|, |A - A_inf|) <=
c_max (2/(3 sqrt K)) R^(-3/2)`. A7 (b) gives `R' >= sqrt(K) R^(-1/2)`, so `d(R^(3/2))/dt >=
(3/2) sqrt(K)`, i.e. `R^(3/2)(t) >= (3/2) sqrt(K)(t - t_c) + S0^(3/2) >= (3/4) sqrt(K) t` for
`t >= 2 t_c = T0`. Hence `R^(-3/2) <= (4/(3 sqrt K))/t` and

    |rho - rho_inf| <= L_rho c_max (2/(3 sqrt K))(4/(3 sqrt K)) / t = K_conv / t,

for `t >= T0`. Checked: `the_R_minus_three_halves_rate_is_the_inverse_time_rate`,
`the_growth_clock_gives_an_explicit_inverse_time_constant`,
`the_tail_constant_is_the_product_of_the_rate_and_the_time_law`.

The limit periapse clears the spin floor, `rho_inf >= sigma^2/(8m)`, from A7 (e) (checked:
`the_limit_periapse_clears_the_spin_floor`). This is H_conv. The only non-textbook input is A7
(J1). QED

## 4. H_prefix is proved from A2/A3 (residual r36)

**Claim.** Under A2/A3, the floor `min gap > d` on `[0, T_tail]` is certified.

*Proof.* `T_tail = max(T0, 2 K_conv/delta)` is a computable real once `T0, K_conv, delta` are, and
`T_tail >= T0 = 2 t_c >= t_c`, so the interval `[0, T_tail]` is finite and contains the crossing
(checked: `the_tail_time_is_finite_and_after_the_crossing`). (The parent calls `K_conv` rational;
strictly it is a computable real, since `E`, `a_max`, `c_eps`, `c_A` carry square roots. Only its
value and positivity matter for correctness; an implementation runs P1 to a rational `T >=
T_tail`, which is an effectivity matter, T1.)

In the clearance branch the true orbit has every gap `> d` on the compact `[0, T_tail]`; the
minimum is attained, so a rational `delta > 0` exists with every gap `>= d + delta` (the margin);
checked: `a_margin_on_the_prefix_makes_the_floor_certifiable`. With the margin and transversality,
A3 (J3) returns `CERT(T_tail)`. By A2 (J2) every `CERT` is correct, so the floor holds on
`[0, T_tail]`; checked: `a_certified_enclosure_above_d_is_a_real_floor_above_d`. This is
H_prefix. It inherits A2's three textbook sorries and A3's seven; this leaf re-proves neither.
QED

## 5. Assembly, and what remains

With H_conv (section 3), H_R (section 2) and H_prefix (section 4), the parent
`p3-strict-limit-clearance` has **no** inputs left except the standing hypotheses:

* **H1 to H5** (the zero-speed escape). This is node P2; its external input is H16, and its typing
  to the critical shot is [b4-p-parabolic-a10](b4-p-parabolic-a10-ledgers-and-h16-interface.md)
  interface I2. This leaf does not reach it.
* **A2/A3** (J2, J3), the validated prefix, which rest on named textbook analysis only and on no
  H16 clause.
* The parent's fourth `sorry`, the far-gap triangle inequality, is textbook and is checked in
  [b4-p-parabolic-a8](b4-p-parabolic-a8-periapse-floor-and-sign.md) (`the_far_gap_is_at_least_R_minus_r`).

So the chain of the group is: H1-H5 -> {A7, A2/A3} -> {H_conv, H_R, H_prefix} -> the parent
clearance. The only non-textbook external input is H16 (through H1-H5, i.e. node P2); the rest are
a complete hand proof (a7) and named textbook analysis (a2/a3). Nothing in this leaf is a `sorry`.

**What remains open.**
* H1-H5 themselves, i.e. the existence of a zero-speed departure (P2), and the H16 interface. The
  equality face `rho_inf = d` (P2) is not touched here.
* Locating the last crossing `t_c` effectively (P1 / T1): the argument shows it exists; producing
  it in finitely many exact operations from a rational start is the effectivity question, not a
  correctness gap in H_R.
* The `G = 0` / `D = 0` tail coefficients and the circular case `e_inf = 0`, which belong to
  [b4-p-parabolic-a8](b4-p-parabolic-a8-periapse-floor-and-sign.md), not here.

## 6. Checks

`uv run chemlean three_bodies/leaves/b4-p-parabolic-a9-strict-clearance-hypotheses.chem.py` gives
`ok (14 theorems; resting 14 on assumptions)`. `--sorries` on the same file lists **nothing** (the
same line, no `sorry`). The 14 assumptions are the `given` hypotheses of the `show` steps
(positivity, the element bounds, the mean-value data), not sorries. `ruff check` and
`ruff format --check` both pass.

The checked content is exactly: the H_R level inequality; the no-return interval core; the
negative-curvature crossing; the rate conversion `r^3 >= b^3 s^3`; the growth-clock constant
`(2/(3 sk))(4/(3 sk)) = 8/(9 K)`; the tail-constant product; `0 < a <= a_hi`; the semi-major-axis
mean-value bound; `e^2 < 1`; the periapse Lipschitz expansion; the limit periapse spin floor; the
finiteness of `T_tail`; the margin-to-floor and enclosure-to-floor steps. **Not** checked by the
program: A7 (J1), A2/A3 (J2, J3), the bound-pair Jacobi split (J4), and Lemma 2.1 (the last-crossing
argument, hand). No float run.

## 7. What is not claimed

* No proof of H1-H5 (the zero-speed departure, P2) or of the H16 interface.
* No claim that H_R holds for an **arbitrary** crossing: it holds for the last crossing, and section
  2 states the earlier-crossing counter-scenario (the return forces a later crossing).
* No claim about the equality face `rho_inf = d` (P2), the `G = 0` / `D = 0` tail, or `e_inf = 0`.
* No effectivity claim for `t_c` or `T_tail`; they exist, and are named as such.
* No float run is used as proof.
