# r2-g2. The joint regime d = p^s: for which s does the corrected H41 survive?

Lemma `r2-g2-joint-regime-d-equals-p-to-s` (serves G2-H41chart, kind impossibility). Second attempt.
Checks: [r2-g2-joint-regime-d-equals-p-to-s.totum.py](r2-g2-joint-regime-d-equals-p-to-s.totum.py).

**Status: reduced, and much sharper than the first attempt.** The first attempt left s_max = 1/beta1
with beta1 open. This attempt computes the slope from the two leaves that now exist
([explicit averaging](r2-g2-one-frequency-averaging-explicit.md) and
[arc field bounds](r2-g2-arc-field-bounds-chi-clock.md)). The answer depends on the clock:

* **In the chi clock**, as h41 S4a is posed, the explicit lemma gives one-step ratio
  `n^2 p^3 d^(-3)`. So b1 = 1 and **s_max = 1** (section 3). Shown, given those two leaves.
* **In the lambda clock** (time = inner mean longitude, that is physical time up to a d-free factor),
  all data are free of d. The ratio is `240 (m+1) n delta` with `delta ~ p^3`. So **b1 = 0** for the
  remainder of the vector field. The remainder can even be made `exp(-c/p^3)` with c free of d
  (section 4). Shown by hand, given those leaves.
* The d-loss moves into the comparison over one arc. If the normal-form drift is an **f-multiple**
  (section 5), the comparison costs only a fixed power `d^(-5/2-k)` in C^k (section 6). Then
  **b1 = 0 for (D'), and every s is covered** by the normal-form mechanism. Without the module
  property, the existing lemma still gives **every s <= 6/5** (section 6).
* What still bounds s is (B) of h41 (`s < 4`). It is an artefact of the physical `t_B`, the same point
  as CHART-centering (section 7).

The key idea: **the bad frequency `R^2/H ~ p^-3 u^-2` is a lambda-independent scalar factor.** Divide
it out before averaging. Then it only multiplies the forced lambda row. It never enters the averaging.

Nothing here is a float run. The program checks algebra and exponents only.

## Sources, and joins made by reading

* [r2-g2-one-frequency-averaging-explicit.md](r2-g2-one-frequency-averaging-explicit.md): **read in full.**
  I reuse its sections 2 to 5, specialised to omega = 1 (section 4). Its three sorries are inherited (AVG).
* [r2-g2-arc-field-bounds-chi-clock.md](r2-g2-arc-field-bounds-chi-clock.md): **read in full.** Bounds
  (i), (ii), (iii), and the chart hypothesis CH (named sorry here). Not rederived.
* [h41-section-chart-uniform.md](h41-section-chart-uniform.md) sections 5 to 8: **read.** The set-up of
  S4a in the chi clock, the section theta = 0 with dtheta/dchi in [1 - Cp^3, 1 + Cp^3], (B), the
  comparison lemma and the bookkeeping n = N + 27, mu^-9. Hand join J4 there.
* [r2-g2-p0-ledger-h41-h43.md](r2-g2-p0-ledger-h41-h43.md) sections 1 to 5: **read.** It withdraws the 5/8
  ceiling (chart `T = t/ell`) and names S-cart and CL-fixed. This leaf gives a second route to both.
* [r2-g2-scaled-secular-d-powers.md](r2-g2-scaled-secular-d-powers.md): **lines 1 to 60 read.** It finds that
  the relative `p^4/d` of the twist is an artefact of an osculating chart. It cancels when e is anchored
  to energy. So the twist gives no ceiling in the right chart (given its sorries N185-3, N185-4).
* [r2-g2-normal-form-domain-contains-arc.md](r2-g2-normal-form-domain-contains-arc.md): header and the
  triangular Gronwall (lines 250 to 285) **read.** It already keeps the lambda row out of the exponent.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 4: **read in this attempt.** Formulas (1),
  (2), (5), (6), and the remark that bounds "retain xi^3" (from note 52 section 4). Not rederived.
  Note 52 itself: **not read**, only quoted through note 185.
* [h5-hyperbolic-max-step.md](h5-hyperbolic-max-step.md): lines with "p^5" **read** (grep, lines 67 to 198).
* The first attempt of this leaf: read. Sections 1, 2, 5 of its arithmetic are kept.
* Neishtadt 1984: **not read.** Nothing rests on it. Section 4 gets the exponential rate from the
  explicit lemma instead.
* Cauchy, Gronwall, Faa di Bruno, the integral of `(d + y^2)^(-k)`: standard, by hand, not looked up.

Joins that no program checks: J1 to J5 in the program header, and the named sorries **CH, AVG,
MOD-est, CMP-k, CHART-centering, NF-ham** (section 9).

## 0. Corrections to the premises of the task

1. **The averaging lemma now exists** (it did not in the first attempt). It is the Newton-type
   [explicit lemma](r2-g2-one-frequency-averaging-explicit.md), not a Lie scheme.
2. **"delta = p^6 d^(-a), b1 = a/6" is the wrong reading of that lemma.** The ratio `|Z_osc|/lambda' ~ p^6`
   (arc-field section 6) is the size of the oscillation. The lemma's delta is `M/(omega0 sigma)` with M the
   size of the **whole** slow field, drift included (its J7). In the chi clock the drift is `theta' = 1`. So
   delta is `p^3/sigma`, not `p^6`. Section 3 gives the real numbers.
3. **The twist row `p^4/d` (slope 1/4, s_max 4) of the first attempt is withdrawn.** It was never a slope
   of the remainder. scaled-secular now shows it is an osculating-chart artefact.
4. **The 8/5 ceiling is withdrawn.** The ledger shows it is the price of the chart `T = t/p^12` only.
5. **H6 is not a function d(p).** It asks every `exp(-a/p^3) <= d <= d0` (note 185 section 1).
6. **"No statement of type (D) holds" is too strong.** Beyond s_max the bound is empty, not false.
7. **The p^5 in h5** is the slow rate `gamma = c p^5` and the radius r0 of the nonlinear neighbourhood.
   It is neither d nor the width of an invariant circle.

## 1. Exponent arithmetic. Shown.

(D') says: error `<= C_N d^(-B_N) p^N`, `B_N = b0 + b1 N`. With `d = p^s` the exponent of p is
`E = N (1 - s b1) - s b0` (`the_exponent_of_p_in_the_error_is_n_times_one_minus_s_b1_minus_s_b0`).

* `s b1 < 1`: E > 0 once `N (1 - s b1) > s b0`.
* `s b1 >= 1`: E never grows with N, and `E <= -s b0`. The bound is empty.
* `b1 = 0`: every s > 0 is covered, with `N > s b0` (`with_slope_zero_every_power_regime_is_covered`).
* A larger d is covered once `d = p^s` is.

## 2. b1 is the slope of the remainder. Shown.

h41 section 6: `n = N + 27` and a factor `d^(-18)`. They give `B_N = (beta0 + 27 beta1 + 18) + beta1 N`.
So b1 = beta1. mu^-9 and the C^8 cost move b0 only. If each averaging step gains `p^g` and loses
`d^(-a)`, then `b1 = a/g` (`a_ratio_per_step_of_p_to_the_g_over_d_to_the_a_gives_slope_a_over_g`).

## 3. The explicit lemma in the chi clock: b1 = 1, s_max = 1

Feed the lemma the chi-clock field of h41 section 6. Fast phase lambda, slow `x = (theta, t, z)`.

* `omega = lambda'`. By arc-field (i): `c1 p^-3 <= omega <= C p^-3 d^-2`. So `omega0 = c1 p^-3` and
  `L = sup/inf = C d^-2`. The lemma's L is global on the tube. It cannot be localised as stated.
* The x-strip. omega is analytic only on `|Im t| < sigma0 d` (arc-field (iii), `a0 = 1`). The lemma
  uses one width for all of x, so `sigma = sigma0 d`.
* M. The drift `theta' = 1` counts in `|F| <= 2M` (J7 of the lemma). So `M ~ 1`.
* tau. lambda enters only the tide, on a d-free strip: `tau = sigma0`.

So `delta = M/(omega0 sigma) = C p^3 d^-1` and `Theta = 9000 m^2 L n^2 delta / tau = C n^2 p^3 d^(-3)`
(`in_the_chi_clock_the_explicit_lemma_has_ratio_p_cubed_over_d_cubed`). Then `(g, a) = (3, 3)`,
**b1 = 1, s_max = 1**. This is what S4a as posed in h41 would get from the existing lemma.

Where the d comes from: two of the three factors come from omega alone. L is `d^-2` because omega
varies from pericentre to apocentre. sigma is d because omega has a pole at distance about d. The
oscillating field itself costs no d (arc-field (ii), `b_k = 0`).

## 4. The missing idea: average in the lambda clock

**The factorisation.** By arc-field sections 1 and 2, `lambda' = (R^2/H)(n(a) + delta_l)` in the chi
clock. Here `R^2/H = H^3/(K^2 u^2)`, `u = 1 + e cos(theta - phi)`, and `(R^2/H) delta_l` is a tide term,
d-free and `O(p^3)`. So `delta_l = (H/R^2)` times a d-free term, and `|delta_l| <= C p^6`. Put

    f := K^2 u^2 / (H^3 n(a)),        Ghat := X_x / (1 + delta_l / n(a)).

Then `1/lambda' = f / (1 + delta_l/n)`. f depends on `(theta, t, z)` only, **not on lambda**. Divide
the field by lambda'. This keeps every orbit, so it keeps the return map to `theta = 0`. In the new time:

    lambda' = 1,        x' = G(lambda, x) = f(x) Ghat(lambda, x).

By CH, and since `u^2` is a trigonometric polynomial in theta, f and Ghat are analytic on a strip of
mass-only width sigma0 in every variable. `|f| <= C p^3` (`1/H <= 2p/sqrt K`). `|Ghat| <= 2` (theta row
`1 + O(p^3)`). Nowhere is f divided by. The lambda clock is physical time times `n(a) + delta_l`. So it is
note 185's clock, with d-free domains (note 185 (1)).

**The lemma with omega = 1.** Now `omega = 1`, `L = 1`, `g1 = 0`, `sigma = tau = sigma0`, `M = C p^3`,
`delta = C p^3/sigma0`. **There is no d.** Also omega is constant, so the proof of the lemma simplifies.
In its section 4: `S = Omega_y u = 0`, so `v = 0`. `T^mu = 0` and `Q^mu = 0`. The lambda row stays exactly 1
at every step (`in_the_lambda_clock_the_lambda_row_stays_one`). Only the second bracket of kappa is left:

    kappa <= 4 pi M q/d + 2 q + 4 pi m M/d,    M/d = 4 n delta,   q0 = 8 pi n delta,

so `kappa <= 128 pi^2 (n delta)^2 + 16 pi (m+1) n delta`. Put

    Theta_l := 240 (m+1) n delta.

If `Theta_l <= 1/32`, then `kappa <= 52 (m+1) n delta`, `e_{j+1} <= 4 kappa e_j <= Theta_l e_j`. Also
`N q0 <= 1/2` and `4.2 kappa <= 1`, so hypothesis (a) persists
(`in_the_lambda_clock_the_one_step_ratio_is_240_m_plus_1_n_delta`, pi at both ends of its interval).
The rest of the lemma's section 5 goes through word for word:

    |R_n^x| <= 2 M Theta_l^n,    R_n^lambda = 0,    on U_{sigma0/2},    C^k on U_{sigma0/4}: k! (4/sigma0)^k times that.

**The ratio is linear in n, not quadratic.** The n^2 of the lemma came from terms with the lambda margin
`e = tau/(2n)`. With `v = 0` they are gone. Take `n` with `7680 (m+1) n delta <= 1` maximal. Then
`Theta_l <= 1/32` and

    |R_n| <= 2 M 32^(-n) <= C p^3 exp(-c0/p^3),    c0 = sigma0 log 32 / (7680 (m+1) C),

with c0 free of d (`a_ratio_linear_in_n_gives_an_exponentially_small_remainder`). This is the
exponential smallness of note 185 (1), now derived from the explicit lemma, given CH and AVG. The general
lemma (ratio `n^2 delta`) would give only `exp(-c p^(-3/2))`. That is too weak at the smallest d of H6
(`a_ratio_quadratic_in_n_is_too_weak_for_the_smallest_d_of_h6`).

## 5. The f-module

The comparison in section 6 needs more than a small remainder. It needs the normal-form drift `F_n` to
keep the factor f. Call `f Y`, with Y analytic and d-free on the strip, an **f-multiple**.

**Algebra (shown).**

* `[fA, fB] = f (f [A, B] + A(f) B - B(f) A)` (`a_lie_bracket_of_two_f_multiples_is_an_f_multiple`).
* `{fA, fB} = f (f {A, B} + A {f, B} + B {A, f})` (`a_poisson_bracket_of_two_f_multiples_is_an_f_multiple`).
* If `u = f w`, then `g(y + u) - g(y)` and `g(y + u) - g(y) - g'(y) u` are f-multiples
  (`a_shift_by_an_f_multiple_changes_a_function_by_an_f_multiple`, polynomial model). In general,
  `g(y + f w) - g(y) = f w . int_0^1 Dg(y + s f w) ds`.
* `<f Y> = f <Y>`, as f does not depend on lambda.

**The Newton step keeps the module (hand).** Suppose `P^y = f Phat` and `F = f Fhat`. Then
`u = K(P^y) = f K(Phat)`. Every term of `Q^y` is an f-multiple: `T^y`, the shift `P^y o Phi - P^y`,
`F_y u`, `u_y F`, by the identities above. `(D Phi)^-1 = [[1, 0], [*, (I + u_y)^-1]]` has d-free entries
and `Q^mu = 0`. So `E^y` and `<E^y>` are f-multiples too. By induction, `F_n = f Fhat_n` and `R_n = f Rhat_n`.

**Cofactor bounds (MOD-est, sketched, not shown).** Each cofactor is the lemma's term with one f
replaced by `f`, `Df . w`, or `D^2 f . w^2`. For example, `T^y/f` is
`[(f(y+u) - f - f_y u)/f] Fhat(y+u) + f_y w (Fhat(y+u) - Fhat) + (Fhat(y+u) - Fhat - Fhat_y u)`. Each piece
is bounded by Cauchy on the d-free strip. So the cofactors obey the same recursion with
`Theta_l` replaced by `C_f Theta_l`, where `C_f` depends on `sup |f/p^3|, |Df/p^3|, |D^2 f/p^3|` (mass
constants). I have not written the constants. This is the vector-field form of note 185's "all bounds
retain xi^3", which is quoted from note 52 section 4 (since `xi ~ u`).

## 6. The comparison over one arc

**The tau clock.** On the real arc f > 0, since `u >= d/(8 rho K)`. Along each orbit put `dtau = f dlambda`.
In normal-form coordinates the exact field is

    lambda' = 1/f(x),       x' = Fhat_n(x) + Rhat_n(lambda, x)       (tau clock),

and the normal-form field drops `Rhat_n`. Since `dtau = f lambda' dchi = (1 + delta_l/n) dchi`, the arc
has tau-length about 4 pi. `Fhat_n` is d-free analytic with Lipschitz constant O(1).

* **x rows.** Gronwall over a d-free time with a d-free Lipschitz constant: `|D^j delta x| <= C_{n,j} p^(3n)`
  for `j <= k`, all free of d. This is h41's comparison lemma with a d-free M. There is no `exp(d^-B')`.
* **lambda row.** It is forced and does not feed back. `delta lambda = int [1/f(x) - 1/f(xbar)] dtau`.
  `|D^j (1/f)| <= C p^-3 u^(-2-j)` (Faa di Bruno, as in arc-field (iii)). Along the arc
  `u >= c (d + y^2)`, with y the angle from apocentre. So `int u^(-2-j) dtau <= C d^(3/2 - 2 - j)`
  (`the_integral_of_u_to_the_minus_k_scales_as_d_to_the_half_minus_k`). The C^k error of lambda at
  return is at most `C_{n,k} p^(3n-3) d^(-5/2-k)`. The change of return time adds
  `(1/f) delta tau <= C p^-3 d^-2 |delta x|`, which is no worse. This needs `|delta x| <= c d`, a fixed-power
  condition.
* **The way back.** `Phi_n` is d-free and near the identity (`|u| <= 6.5 sigma0 delta`) and keeps lambda.
  The section `Phi_n^-1 {theta = 0}` is crossed at a rate `1 + O(p^3)`. Its lambda-wiggle has
  `d/dtau` of size `p^6 u^2 / f ~ p^3`. So the change of section costs d-free factors, plus the same lambda
  row powers.

**Result (given CH, AVG, MOD-est, CMP-k).** In C^k the error is `C_{n,k} p^(3n-3) d^(-5/2-k)`. For k = 8
that is `d^(-21/2)`. So in (D'), `N = 3n - 3`, `b0 = 21/2`, **b1 = 0**
(`the_lambda_row_error_has_a_d_power_that_does_not_grow_with_n`). Every `d = p^s` is covered by
`3n > 3 + s (5/2 + k)`. This settles the ledger's CL-fixed, with `e_cmp = 0`, and the old
CL-triangular, on this route. Both are conditional on the named sorries.

**Without the module (only what is shown elsewhere).** The lemma gives `F_n = f Fhat_1 + E_n` with
`|E_n| <= 4.2 kappa M <= C n p^6`, d-free. The first mean `<G> = f <Ghat>` is an f-multiple, so only `E_n` is
not. In the tau clock `E_n/f` has Lipschitz constant about `n p^3 u^-3`. Its integral over the arc is
`n p^3 d^(-5/2)`. So the Gronwall exponent is `n p^(3 - 5s/2)`. It is bounded iff **s <= 6/5**
(`without_the_module_the_gronwall_exponent_is_bounded_only_for_s_up_to_six_fifths`) and grows for s > 6/5.
So, given CH, AVG and CMP-k but not MOD-est, the corrected H41 survives for **every d >= p^s, s <= 6/5**.
This is the explicit **s_max >= 6/5 > 0** of option (a). It is a ceiling of the crude Gronwall only, not a
proved obstruction.

## 7. Ceilings that do not come from b1

* **(B) of h41: `2 C_B p^4 <= d`, so s < 4.** This is the same line as the crude `p0 <= c d^(1/4)`
  (`the_ceiling_from_p_to_the_fourth_below_d_is_s_below_four`). It comes from the drift of the physical
  `rho B` relative to a margin d. In the centred action t (the normal-form action), the drift over an arc is
  only the remainder, `C_n p^(3n)` or `exp(-c0/p^3)`. Then (B) becomes a fixed-power condition, absorbed by n.
  This is CHART-centering. Note 185 (2) says `D(t) = -rho B_phys/p^2 + O(p^4 xi^3)`, with `xi = 1` at
  periapsis. So for `d < p^4` the physical band is narrower than the offset, and the chart **must** change.
  Read from note 185, not rederived.
* **Twist sign (ledger ii-b).** It is exponent 0 if note 185 (5) holds. scaled-secular supports this at
  first order, given N185-3 and N185-4.
* **Graph transform.** Exponent 0 in the ledger's `ell` chart, given P-free and K-unif. Not reopened here.

**Covered region, as far as the tree now knows.** Given CH, AVG, CMP-k: every `s <= 6/5`. Adding MOD-est:
every `s < 4`, the line (B). Adding CHART-centering: every s, so the order "masses, then d, then n, then
p0(d) = c_n d^(e)" works with one power law. The open joins of the ledger (P-free, K-unif) stay.

## 8. H6

**H6 lies beyond every power of p. Shown.** If `a q^2 > s` (q = 1/p), then `d_min = exp(-a q^3) < p^s`
(`the_smallest_d_of_h6_is_below_every_power_of_p`). Any bound (D') with `b1 > 0` and `b0 > 0` is larger
than its constant there, for every N
(`a_bound_of_type_D_prime_with_positive_slope_is_huge_at_the_smallest_d_of_h6`). So the chi-clock route
(b1 = 1) is useless for H6. A polynomial remainder with `b1 = 0` is also useless: `d^(-b0)` is
`exp(a b0 q^3)`, and no fixed power `p^N` beats it.

**What H6 needs, and what is now derived.**

1. *An exponentially small remainder with a d-free rate.* Section 4 derives `C p^3 exp(-c0/p^3)` from the
   explicit lemma in the lambda clock, given CH and AVG. This is note 185 (1), without reading note 52.
2. *A comparison with only power losses.* Section 6 gives C^k error `C_k p^-3 d^(-5/2-k)` times the
   remainder, given MOD-est and CMP-k. This is the shape of note 185 (6), `C eps^(-B) exp(-b0/p^3)`. Note 185
   argues it the same way: theta as clock, the lambda row forced, powers of 1/d only from W >= c d.
   Without MOD-est the Gronwall factor is `exp(C n p^3 d^(-5/2))`. At `d = exp(-a/p^3)` that is a double
   exponential, so H6 **needs** the module property.
3. *Arithmetic.* If `a b < c0`, with `b = 5/2 + k + (p-powers)`, the error is
   `exp(-(c0 - a b)/(2p^3))`. That is small on the whole H6 range
   (`an_exponential_remainder_with_a_d_free_rate_covers_h6_when_a_b_is_below_c`). It matches note 185
   section 5, `a (B + J + 10) < b0` (`note_185_section_5_arithmetic_...`).
4. *The chart.* CHART-centering, and CH for every `d` in `(0, d0]`. In arc-field, d enters CH only through
   `e >= 0.64`, which gets easier as d shrinks. I did not check the rest of CH_strip for small d.

**The unrepaired Gronwall.** h41's comparison in the t chart has the constant `exp(C d^(-B'))`. With
`d = p^s` this beats every `p^N`
(`a_gronwall_constant_of_the_form_exp_c_d_to_the_minus_b_prime_defeats_every_power_regime`). So in that
form it covers no power regime. Section 6 replaces it. It is no longer the binding issue.

## 9. Open statements, smaller and precise

* **CH** (from arc-field). The chart and its inverse are tame on a mass-only complex strip, and the rates
  have the shape `Phi F/H`. Needed for every d in `(0, d0]` for H6.
* **AVG** (from the explicit lemma). The kernel K, the Cauchy and Neumann steps, and injectivity and composition.
* **MOD-est.** The cofactor recursion of section 5 with explicit `C_f`. The algebra is shown.
* **CMP-k.** The tau-clock comparison of section 6 in C^k, including the change of section and the way back
  through `Phi_n`. Sketched, with exponents checked.
* **CHART-centering.** State the band and (B) in the centred, normal-form action. This is needed for s >= 4
  and for H6.
* **NF-ham.** h41 and later leaves use a normal form with `t' = 0`. The Newton scheme here gives some
  lambda-free drift `Fhat_n`, not necessarily with `t' = 0`. That does not matter for (D'), which only compares
  maps. A Lie scheme for `K = (H - E) f/(1 + delta_l/n)` on `{K = 0}` (Poincare's trick) would give `t' = 0`.
  Its module identity is the Poisson one above. Its estimates are not written.

## 10. Answer

* **The mechanism is right, the premise on delta is not.** (D') is small for large N iff `s b1 < 1`, with
  `b1` the slope of the remainder (sections 1, 2, shown). The task's `delta = p^6 d^(-a)` mixes the oscillation
  size with the lemma's delta, which includes the drift.
* **The slope depends on the clock** (computed, given the two r2 leaves).
  * chi clock, as h41 poses S4a: ratio `n^2 p^3 d^-3`, so **b1 = 1, s_max = 1**.
  * lambda clock: ratio `240 (m+1) n delta`, `delta ~ p^3`, so **b1 = 0**. There is also an exponentially
    small remainder `exp(-c0/p^3)` with c0 free of d.
* **Explicit s_max > 0, option (a).** Given CH, AVG and CMP-k: every `d >= p^s` with `s <= 6/5` is covered.
  Adding MOD-est: every `s < 4`. Adding CHART-centering: every s. The crude `p0 <= c d^(1/4)` is the (B)
  line `s < 4`. It is a chart artefact, not a limit of the normal form.
* **Option (b), H6.** H6's d lies beyond every power of p. So a polynomial-remainder route, of any slope,
  cannot reach it. The extra input is an exponentially small remainder with a d-free rate. That is
  derived here from the explicit lemma (section 4), **not** from Neishtadt, which I did not read. A
  power-loss comparison is also needed, through the f-module (MOD-est, CMP-k). This turns note 185 (1) and
  (6) from read claims into the named sorries above.
* **"d first, then p"** is enough for H1 to H5 at fixed d. For any regime with `d(p) -> 0`, the
  d-dependence must be tracked. In the lambda clock with the module, that tracking is a fixed power of 1/d
  per derivative, and it is never paid once per averaging step. The same holds for H6, with an
  exponential remainder.
* **Status: reduced.** Not proved, since CH, AVG, MOD-est, CMP-k, CHART-centering and NF-ham are open.

Run `uv run totum three_bodies/leaves/r2-g2-joint-regime-d-equals-p-to-s.totum.py`. It prints
"not finished (29 theorems; resting 1 on sorry, 23 on assumptions)". `--sorries` lists CH, AVG, MOD-est,
CMP-k, CHART-centering and NF-ham. No test suite and no ruff were run, as instructed.
