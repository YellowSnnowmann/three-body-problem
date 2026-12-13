# b4-p-parabolic-a9-strict-clearance-hypotheses

Serves node **P3** of [LEAF_B.md](../../../LEAF_B.md) (certify future clearance of the remaining
binary). Covers the inventory residuals `p-parabolic-r33` (H_conv), `p-parabolic-r34` (H_R) and
`p-parabolic-r36` (H_prefix), the three analytic / reduction inputs of
[p3-strict-limit-clearance](p3-strict-limit-clearance.md). Program:
[b4-p-parabolic-a9-strict-clearance-hypotheses.chem.py](b4-p-parabolic-a9-strict-clearance-hypotheses.chem.py).

**Status: reduced.** Of the three claimed hypotheses only **H_conv** is proved (conditional on the
read join J1). **H_R** and **H_prefix** are reduced to open inputs, not proved:

* **H_conv** is proved from [b4-p-parabolic-a7](b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md)
  (J1), a complete hand proof of the P3a limit binary under H1 to H5 that itself carries **no
  sorry**; the only extra steps are the bound-pair inequality (J4) and exact-rational arithmetic.
  The rate constant is corrected in section 3: a7 bounds `eps` at `R^-3` with `c_V = 8 m3 a_max^2`,
  not at `R^(-3/2)` with a constant of the `c_eps` form; since `R >= 1`, `R^-3 <= R^(-3/2)` supplies
  the uniform `R^(-3/2)` constant, defined in section 1.
* **H_R is NOT proved from H1 to H5.** It *is* the last-crossing clause of H2: H2 says `t_c` is the
  last crossing of `S0`, and H_R says `R >= S0` for `t >= t_c`. The genuine content of section 2 is
  Lemma 2.1 — `R -> infinity` with `R` continuous makes the crossings of `S0` finite and bounded
  above, so **a** last crossing exists — but it does **not** show that the parent's `t_c` (the
  crossing P1 locates) is that last crossing. That identification is open: [b4-p-parabolic-a10]
  section 3 says explicitly "`B_k` is not shown to be the **last** outward crossing: that is P2/P3
  or node Z, not this lemma". So H_R reduces to a hypothesis about which crossing `t_c` is, not to
  a7, a2 or a3.
* **H_prefix is NOT proved from A2/A3 alone.** A3 (J3) returns a `CERT` only under a margin
  "every true gap `>= d + delta` on `[0, T_tail]`". On the prefix that margin is a strengthened
  form of H_prefix's own conclusion. Section 4 proves the implication *margin => floor* and
  correctly uses A2 (soundness) to pass from `CERT` to the floor, but the margin is an unnamed
  hypothesis that A2/A3 do not supply.

`strict_closed` is **false**: the joins **J1, J2, J3** are made by reading; two of the three
conclusions (H_R, H_prefix) are open; the standing hypothesis of the node is **H1 to H5** (the
zero-speed escape, node P2, external hypothesis H16); and the effectiveness of locating the last
crossing is P1 / T1. No new `sorry` is added; the program carries none. The leaf is parked as a
*reduction*, not a proof, of H_R and H_prefix.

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
   certifies the floor `min gap > d` on `[0, T]`. Its program carries exactly **one** named
   textbook `sorry`, `completeness_of_the_real_numbers`; the Banach fixed point theorem, the mean
   value theorem, the intermediate value theorem and the Newton isolation of the crossing time are
   **derived** from it (`--sorries` on a2 lists only `completeness_of_the_real_numbers`, with those
   five theorems waiting on it). No H16 dependency. (The earlier "three textbook sorries" of this
   leaf's first version was wrong; a10 section 7 records the correction.)
3. **J3 (A3).** [b4-p-parabolic-a3](b4-p-parabolic-a3-prefix-completeness.md), **read in full**.
   Completeness under a margin and transversality: with the corrected weight recursion (its Route
   A) or the interval-Picard width (its Route B), and named textbook analysis, `CERT` is returned.
   It **removes** the older method hypothesis H-width, which it found false for the plain
   mean-value form. Its `--sorries` lists **seven** named textbook gaps
   (`the_picard_inclusion_on_a_box`, `the_interval_extension_width_bound`,
   `the_interval_value_contains_the_range`, `the_interval_newton_isolates_the_root`,
   `the_corrected_taylor_step_recursion`, `the_taylor_remainder_decays_with_order`,
   `the_exponential_domination`). Its **margin** hypothesis (all true gaps `>= d + delta`) is not
   removed by a3 and is not supplied by a2; section 4 names it as the open input of H_prefix.
4. **J4 (bound pair and last crossing).** The Jacobi split of the total energy
   ([b4-a-admission-p3-limit-clearance-total](b4-a-admission-p3-limit-clearance-total.md), Part IV;
   a7 section 3.2), and the elementary real-analysis fact of section 2 that `R -> infinity` with
   `R` continuous makes the set of crossings of a fixed level finite and bounded above. The split
   is textbook; the last-crossing argument uses continuity and the intermediate value theorem.
5. **J5 (H_prefix interface).** H_prefix's A2/A3 interface at the single horizon `T_tail`: the
   effective value of `T_tail` (and of `t_c`) is an effectivity question left to P1 / T1. This
   join supplies the interface only; the prefix **margin** it needs is an open hypothesis, not a
   product of A2/A3 (section 4).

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
whose only non-textbook inputs are the standing hypotheses. This version proves **H_conv** and is
honest that it does not prove the other two: **H_R** is the last-crossing clause of H2 itself
(section 2), and **H_prefix** is conditional on a prefix margin that a2/a3 do not supply
(section 4). The first version reduced H_conv to A7, H_prefix to A2/A3 and H_R to "A7's H2 first
clause"; H2's first clause **is** H_R, so that last line was a restatement. This version keeps the
restatement but no longer calls it a proof.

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
`c_V = 8 m3 a_max^2`, `c_eps = (3/2) sqrt(K) c_V`, `c_s = 19 m3 a_max^2`,
`c_A = 38 m3 a_max^(3/2)/sqrt(m)`, `c_max = max(c_eps, c_A)`, `L_rho = m/(2 E2^2) + a_max`,
`beta = (9K/2)^(1/3)`, and
`S0 >= max{16 a_max, (8/3) m3 m/|E|, 8 H^2/K, (4 c_s/(3 sigma sqrt K))^(2/3)}` as in A7. These
are computable reals, not rationals: `a_max`, `c_eps` and `H` carry `|E|` and square roots. The
parent's word "rational" is loose; only the values and their signs matter for correctness. Note
`c_eps` is **not** the first version's `10 m3 sqrt(m a_max)`, which a7 never uses: the energy rate
is `R^-3` with `c_V` (a7 (d)), and multiplying by `(3/2) sqrt(K)` fits it into the common
`(2/(3 sqrt K)) R^(-3/2)` form used below, so `c_max (2/(3 sqrt K)) R^(-3/2)` really bounds
`|eps - eps_inf|` as well as `|A - A_inf|`.

**The three conclusions** (H_conv is proved below; H_R and H_prefix are reduced to open inputs).
Put `rho_inf = a_inf(1 - e_inf)`,
`K_conv = L_rho c_max (2/(3 sqrt K))(4/(3 sqrt K)) = 8 L_rho c_max/(9 K)`, `T0 = 2 t_c`.

* **H_conv.** For all `t >= T0`: `a(t) > 0`, `0 <= e(t) < 1`, `a(t) <= a_hi`, and
  `|rho(t) - rho_inf| <= K_conv / t`.
* **H_R.** `R(t) >= S0` for all `t >= t_c`, with `S0 >= d + 2 a_hi`.
* **H_prefix.** The floor `min gap > d` on `[0, T_tail]`, `T_tail = max(T0, 2 K_conv/delta)`, is
  certified.

## 2. H_R reduces to the last-crossing clause of H2 (residual r34)

**What is genuine.** Lemma 2.1 below is a real theorem: it shows that a last crossing of `S0`
exists and that after it the radius stays above `S0`. **What is not genuine** is the claim that
this proves H_R for the parent's `t_c`. The parent's `t_c` is the crossing P1 locates; nothing in
H1 to H5, a7, a2 or a3 shows it is the last crossing. H2's third clause ("`t_c` is the last
crossing") *assumes* that. Under that clause H_R is immediate — it is a restatement, not a
reduction to independent facts. a10 section 3 states the same gap from the other side:
"`B_k` is not shown to be the **last** outward crossing: that is P2/P3 or node Z, not this lemma."
So H_R is **open**, and its missing input is the identification of the parent's crossing as the
last one.

**Lemma 2.1 (the crossings of a level are finite).** Let `R: [t_0, inf) -> (0, inf)` be
continuous with `R(t) -> infinity` as `t -> infinity`. Then for every `S0 > 0` the set
`Z = {t >= t_0 : R(t) = S0}` is bounded above; if nonempty it has a maximum `t_c`, and `R(t) > S0`
for every `t > t_c`.

*Proof.* `R -> infinity` gives `T` with `R(t) > S0` for all `t > T`, so `Z` is contained in the
compact `[t_0, T]`. On it `R - S0` is continuous, so `Z` is closed, hence compact, hence attains a
maximum `t_c`. Fix `t > t_c`: `t` is not in `Z`, so `R(t) != S0`; the image of the connected set
`(t_c, inf)` under the continuous `R` is connected, so it lies on one side of `S0`. Since
`R(t) > S0` for large `t`, it lies above: `R > S0` on `(t_c, inf)`. QED.

**Proposition 2.2 (H_R under the last-crossing clause).** Under H2 with `t_c` the last crossing,
`R(t) >= S0` for all `t >= t_c`. Moreover `t_c` is an outward crossing, `R'(t_c) > 0`.

*Proof.* The first claim is Lemma 2.1 applied with the maximum assumed to be the parent's `t_c`
— i.e. it is H2's third clause, not a consequence of the other hypotheses. For the second:
`R(t_c) = S0` while `R(t) > S0` for `t > t_c`, so `R'(t_c) >= 0`. If `R'(t_c) = 0`, then the
estimate `R''(t_c) <= -3K/(4 S0^2) < 0` gives `R < S0` just after `t_c`, contradicting
`R > S0` on `(t_c, inf)`. Hence `R'(t_c) > 0`. QED

The `R''` estimate is a7 (3.3), but it is used only at the **single point** `t_c`, where
`R(t_c) = S0 >= max{16 a_max, 8 H^2/K}` and H3 gives `r(t_c) <= S0/4`: the derivation of (3.3)
needs `R >= 8H^2/K` and `R >= 16 a_max` at that point only, so this step is **not** circular in
H_R. It is the only place a pointwise estimate enters, and only to say the last crossing is
**outward**; the *value* `R >= S0` needs nothing but continuity and the clause itself. Checked
scalar cores: `the_radius_stays_above_the_level_after_the_last_crossing` (the level inequality),
`a_level_crossing_with_negative_curvature_is_outward` (a tangential crossing with `R'' < 0` has
`R <= S0 - c h^2/2 < S0` just after).

**Why the identification is open.** For an *arbitrary* crossing `t_c` H_R is false: after an
earlier outward crossing the orbit may return below `S0`, and that return forces a **later**
outward crossing (checked: `a_return_after_a_crossing_forces_a_later_outward_crossing`, the scalar
core `R(t_1) < S0 < R(t_2)`). Lemma 2.1 says a last crossing exists somewhere; it does not say the
crossing P1 finds is that one. Proving the latter is the last-outward-leg problem of node P and is
open here (a10 section 3; node P2/P3 or node Z). Effectivity of locating `t_c` is a separate,
also-open question (P1 / T1).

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

**(iv) The rate, the conversion.** A7 (d) gives `|eps - eps_inf| <= c_V R^-3` (the leading tide
`|W~| <= c_V R^-3`; the `O(R^-3)` remainder is absorbed in `c_V`, which is legitimate since only a
uniform constant is needed). Since `R >= S0 >= 1`, `R^-3 <= R^(-3/2)`, so
`|eps - eps_inf| <= c_V R^(-3/2) = c_eps (2/(3 sqrt K)) R^(-3/2)` with
`c_eps = (3/2) sqrt(K) c_V`. A7 (e) gives `|A - A_inf| <= c_A (2/(3 sqrt K)) R^(-3/2)`. Hence
`max(|eps - eps_inf|, |A - A_inf|) <= c_max (2/(3 sqrt K)) R^(-3/2)` with
`c_max = max(c_eps, c_A)`. A7 (b) gives `R' >= sqrt(K) R^(-1/2)`, so `d(R^(3/2))/dt >=
(3/2) sqrt(K)`, i.e. `R^(3/2)(t) >= (3/2) sqrt(K)(t - t_c) + S0^(3/2) >= (3/4) sqrt(K) t` for
`t >= 2 t_c = T0`. Hence `R^(-3/2) <= (4/(3 sqrt K))/t` and

    |rho - rho_inf| <= L_rho c_max (2/(3 sqrt K))(4/(3 sqrt K)) / t = K_conv / t,

for `t >= T0`. Checked: `the_R_minus_three_halves_rate_is_the_inverse_time_rate`,
`the_growth_clock_gives_an_explicit_inverse_time_constant`,
`the_tail_constant_is_the_product_of_the_rate_and_the_time_law`.

The limit periapse clears the spin floor, `rho_inf >= sigma^2/(8m)`, from A7 (e) (checked:
`the_limit_periapse_clears_the_spin_floor`). This is H_conv. The only non-textbook input is A7
(J1). QED

## 4. H_prefix reduces to a prefix margin (residual r36)

**Claim.** *If* the true orbit has every gap `>= d + delta` on `[0, T_tail]` for some `delta > 0`
(the **margin**), then A3 (J3) returns `CERT(T_tail)` and A2 (J2) turns it into the floor
`min gap > d` on `[0, T_tail]`.

*Proof.* `T_tail = max(T0, 2 K_conv/delta)` is a computable real once `T0, K_conv, delta` are, and
`T_tail >= T0 = 2 t_c >= t_c`, so the interval `[0, T_tail]` is finite and contains the crossing
(checked: `the_tail_time_is_finite_and_after_the_crossing`). (The parent calls `K_conv` rational;
strictly it is a computable real, since `E`, `a_max`, `c_eps`, `c_A` carry square roots. Only its
value and positivity matter for correctness; an implementation runs P1 to a rational `T >=
T_tail`, which is an effectivity matter, T1.) With the margin and transversality, A3 (J3) returns
`CERT(T_tail)`; the margin implies the floor directly (checked:
`a_margin_on_the_prefix_makes_the_floor_certifiable`), and A2 (J2) makes the `CERT` correct, so
the floor holds on `[0, T_tail]` (checked: `a_certified_enclosure_above_d_is_a_real_floor_above_d`).
It inherits A2's single sorry `completeness_of_the_real_numbers` (on which its Banach, mean-value,
intermediate-value and Newton-isolation theorems rest) and A3's seven textbook sorries; this leaf
re-proves neither. QED

**What this does not do.** The margin is *not* supplied by A2 or A3. It is a strengthened form of
H_prefix's own conclusion: if the true prefix already has every gap `> d`, compactness gives a
`delta > 0` with every gap `>= d + delta`. So the derivation "the true prefix floor => margin =>
A3 certificate => true prefix floor" is a circle. H_prefix is therefore **open**, conditional on
the prefix margin, exactly as the parent already records ("H_prefix is a hypothesis, not a
result", `p3-strict-limit-clearance.md` section "Sources and read status"). What this leaf adds is
the precise statement of the missing input and the reduction of A3's output to the floor; it does
not close H_prefix.

## 5. Assembly, and what remains

With H_conv (section 3) proved and H_R, H_prefix **not** proved but reduced to named open inputs,
the parent `p3-strict-limit-clearance` still has these inputs open:

* **H_R**: the identification of the parent's crossing `t_c` as the **last** crossing of `S0`
  (the last-outward-leg problem, node P2/P3 or node Z; a10 section 3). H2's third clause assumes
  it; section 2 does not derive it from the other hypotheses.
* **H_prefix**: a margin on `[0, T_tail]`, i.e. a rational `delta > 0` with every true gap
  `>= d + delta`. A2/A3 do not supply it (section 4); it is a strengthened form of the floor.
* **H1 to H5** (the zero-speed escape). This is node P2; its external input is H16, and its typing
  to the critical shot is [b4-p-parabolic-a10](b4-p-parabolic-a10-ledgers-and-h16-interface.md)
  interface I2. This leaf does not reach it.
* **A7** (J1) and **A2/A3** (J2, J3), read joins resting on a complete hand proof (a7) and named
  textbook analysis (a2/a3).
* The parent's fourth `sorry`, the far-gap triangle inequality, is textbook and is checked in
  [b4-p-parabolic-a8](b4-p-parabolic-a8-periapse-floor-and-sign.md) (`the_far_gap_is_at_least_R_minus_r`).

So the chain is: H1-H5 plus the last-crossing identification plus the prefix margin -> {A7,
A2/A3} -> {H_conv, H_R, H_prefix} -> the parent clearance. Only **H_conv** is established here
(conditional on the a7 read join). Nothing in this leaf is a `sorry`; two of its three claims are
open reductions.

**What remains open.**
* H_R for the parent's `t_c`: the identification of that crossing as the last one (P2/P3, node Z).
* H_prefix: the prefix margin (`delta > 0` with every true gap `>= d + delta`), which A2/A3 do not
  provide. This is the parent's own recorded gap (`p3-strict-limit-clearance.md`: "H_prefix is a
  hypothesis, not a result").
* H1-H5 themselves, i.e. the existence of a zero-speed departure (P2), and the H16 interface. The
  equality face `rho_inf = d` (P2) is not touched here.
* Locating the last crossing `t_c` effectively (P1 / T1) and running P1 to a rational
  `T >= T_tail`: effectivity, not correctness.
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
* **No proof that H_R holds for the parent's `t_c`.** H_R holds for the last crossing (Lemma 2.1),
  but that the crossing P1 locates is the last one is open (a10 section 3; P2/P3, node Z). The
  earlier-crossing counter-scenario (a return forces a later crossing) is stated in section 2.
* **No proof of H_prefix.** It is conditional on a prefix margin that A2/A3 do not supply; the
  derivation *floor => margin => certificate => floor* is a circle (section 4).
* No claim about the equality face `rho_inf = d` (P2), the `G = 0` / `D = 0` tail, or `e_inf = 0`.
* No effectivity claim for `t_c` or `T_tail`; they exist (Lemma 2.1), and are named as such.
* No float run is used as proof.
