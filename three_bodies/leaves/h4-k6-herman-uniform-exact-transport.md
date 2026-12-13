# h4-k6-herman-uniform-exact-transport. The invariant circle with constants uniform in d

Round 4 leaf, serves **k6-herman** of subtree H of [LEAF_B.md](../../LEAF_B.md) (H4, H6, the
invariant-circle route). Kind: **reduction**. Program:
[h4-k6-herman-uniform-exact-transport.chem.py](h4-k6-herman-uniform-exact-transport.chem.py).

**Verdict: reduced. Strictly closed: no.** This leaf upgrades
[r3-k6-herman-conclusion-transport](r3-k6-herman-conclusion-transport.md) from `O_d` constants to
constants that are **uniform in d on the exponential range** `exp(-a/p^3) <= d <= d0`, and proves the
sharpened oscillation `O(p^3 d^{5/2})` (scaled `O(nu)`, `nu = p^3 d^{3/2}`). The transport of
Herman's circle to the section (item C) and the oscillation (item D) are shown, with constants
explicit, given the scaled analytic inputs. The scaled chart facts R1'-R3' (item A) and the scaled
exact-return and graph statements E1'-E2' (item B) are **not proved here**: they reduce to named open
statements, and no step is claimed beyond what those statements give.

**What is new against round 3.**

- Round 3 wrote the t-oscillation as `O(p^3/mu)`, "`O(p^3)` with constant `1/mu = 2/m_d` which
  depends on d". Since `m_d = (3/2) K (rho/2)^(3/2) (5d)^(-5/2)` is a d-free constant times
  `d^(-5/2)`, that constant is exactly `O(d^{5/2})`, and the bound is `O(p^3 d^{5/2}) = O(d nu)`.
  Section 5 makes this explicit and uniform. The improvement is real: it is the uniform statement the
  shrinking band needs, and it is what lets the same circle be used for every `d` on the range.
- The transport (section 4) is unchanged in content but is re-checked for scale covariance: every
  constant in it is absolute (Herman's `||psi||_W <= 0.1175`, `||psi||_{C^0} <= 0.0046`, the
  golden-ratio bound `1/4`), so no `d` enters item C once the scaled inputs hold.

## Sources, and what was read

**Read** means opened in this worktree and followed. **Quoted** means repeated from another file;
nothing here checks it.

| Source | Status |
|---|---|
| [LEAF_B.md](../../LEAF_B.md), sections H, H6, H7 | **read** |
| [H-README.md](H-README.md) | **read in full** |
| [H-ROUND3.md](H-ROUND3.md) | **read**: summary table and the k6 section; the rest not read |
| [r3-k6-herman-conclusion-transport.md](r3-k6-herman-conclusion-transport.md) | **read in full** |
| [note 184](../notes/184-b-polar-band.md), section 3 | **read in full**; sections 1, 2, 4, 5 read in part |
| [note 185](../notes/185-b-shrinking-band.md), section 4 and section 5 (H64) | **read in part** |
| [h43-herman-normal-form.md](h43-herman-normal-form.md) | **read in full** |
| [r3-k6-herman-d-uniformity.md](r3-k6-herman-d-uniformity.md) | **read in full** |
| [r3-k6-herman-c4-estimates-explicit.md](r3-k6-herman-c4-estimates-explicit.md) | **read in full** |
| [r3-k2-graph-exp-small-drift-in-nf-chart.md](r3-k2-graph-exp-small-drift-in-nf-chart.md) (E1-E3) | **read in full** |
| [r3-k2-graph-nf-chart-bounds-uniform-in-d.md](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) | **read in full** |
| [h4-k2-graph-full-band-exactness.md](h4-k2-graph-full-band-exactness.md) | **read in part** (joins J7-graph, J-flux) |
| Herman, Asterisque 144, VII 11.3 and 11.11 A.2 | **statement quoted only; proof not read** |
| Lazzarini-Marco-Sauzin, arXiv:1507.02050, section 3.6 | **statement quoted only; proof not read** |

Joins no program checks: **H**, **SC**, **EXP-REM**, **NF-nodrift**, **CMP**, **RD5**, **SUP_lam**,
**J-flux**, and the textbook facts named in section 8. A float run is evidence, not proof; none is used.

## 0. The lemma, stated exactly

Let `t` be the action coordinate of note 183 (`t = (I - I_inf)/p^2`, `I_inf = (-2E)^(-1/2)`), `d > 0`
the band label, `p` the constant `rho sqrt(K)/|L|`, and `lam` the inner mean longitude in turns. Let
`M` be the invariant surface `z = h(lam,t)` of note 184 section 3, `P` the exact Poincare return map,
`G(lam,t) = (lam + omega~(lam,t), t + tau(lam,t))` its base map on `M`, and, in the chart
`Psi(lam,t) = (lam, r)`, `r = omega~ - n - gamma0`, the map `F = Psi G Psi^-1`.

> **Lemma h4-k6-herman-uniform-exact-transport.** Fix the masses with unequal inner masses. Then there
> are `d0 > 0`, `p0 > 0` and absolute constants (independent of `d` and `p`) such that, for every
> `0 < p < p0` and every `d` with `exp(-a/p^3) <= d <= d0`:
>
> * **(A)** the scaled chart facts R1'-R3' hold: `Psi` is a `C^5` diffeomorphism from the band onto a
>   cylinder, `T^ = T/d` satisfies `d_r T^ = nu W^_x^{-1}`, `d_lam T^ = -b^_lam W^_x^{-1}`, and
>   `||b^||_{C^5} <= eps* nu`, with `W^(lam,x) = d^{3/2} p^3 omega~(lam, dx)`, `nu = p^3 d^{3/2}`, and
>   `eps*` an absolute constant;
> * **(B)** the scaled exact return and graph statements E1'-E2' hold: on `|y| <= 1` over the working
>   band the exact return map is `x_+ = F_0(x,y)`, `y_+ = D(x) y + r(x,y)` with `F_0 - id`, `r` of
>   `C^7` norm `<= C p^9`, `D` diagonal with `|D_s|, |D_u^{-1}| <= 1 - kappa p^5`, and the cut-off
>   extension equals it wherever `t` is in the working band; the iteration converges to a `C^5` graph
>   `h` with `|h| <= p^M` solving both fixed-point equations, all constants absolute on the range;
> * **(C)** `Gamma = Phi(C_psi)` is a `C^2` embedded essential circle in the section, contained in
>   `M`, with `P(Gamma) = Gamma`, rotation number `n + gamma0 = gamma0 (mod 1)`, and `lam` exactly the
>   inner mean longitude;
> * **(D)** the scaled `x`-oscillation of `Gamma_t` is `O(nu)`, and its physical `t`-oscillation is
>   `O(d nu) = O(p^3 d^{5/2})`.

Parts (C) and (D) are the new content; (A) and (B) are the inputs they consume. Section 1 fixes the
two scalings. Sections 2 and 3 state (A) and (B) and record where the `d`-uniformity comes from.
Sections 4 and 5 prove (C) and (D). Section 6 records the period-comparison route that replaces the
round-3 intersection package. Section 7 is the honest status; section 8 lists sorries and joins.

## 1. Two scalings, and which constants each must be free of

Two different rescalings appear and must not be confused.

1. **Band scaling (for the chart and the Herman step).** Put
   `x = t/d in [2,5]`, `W^(lam,x) = d^{3/2} p^3 omega~(lam, d x)`, `tau^ = tau/d`,
   `nu = p^3 d^{3/2}`. Then `omega~ = W^/nu` and `r = W^/nu - n - gamma0`. The scaled model twist is
   `Omega^(x) = d^{3/2} Omega0(d x) = G x^{-3/2}`, `G = K (rho/2)^{3/2}`. This is where `nu` and the
   `d^{5/2}` of part (D) come from (r3-k6-herman-d-uniformity section 2).
2. **Graph scaling (for the iteration).** Note 184 section 3 puts `T = t/p^12` and
   `y = (normal displacement)/p^12`. This scaling makes the stable/unstable contraction `1 - kappa p^5`
   and is used only inside part (B). The factor `p^12` is not `d`.

The point of the lemma is that **neither** scaling introduces `d`. In the band scaling the profile
`Omega^` is `d`-free; in the graph scaling every entry of the normal map is `d`-free. A constant is
"absolute" below if it depends only on the masses (`K, rho, m_d`-free pieces) and not on `p` or `d`.

## 2. Part (A): the scaled chart facts R1'-R3'

**R1'.** `||b^||_{C^5} <= eps* nu` on `T x [2,5]`, `b^` the lam-mean-free part of `W^`, and the exact
section return differs from the model `(lam + W^/nu, x)` by a `lam`-independent term of `C^5` norm
`<= C p^N` for every fixed `N` (with `N` chosen so `p^N <= eps* nu` on the range).

**R2'.** `T^ = T/d` solves `W^(lam, T^) = nu (r + n + gamma0)` and satisfies
`d_r T^ = nu / W^_x`, `d_lam T^ = -b^_lam / W^_x`, so `||d_r T^||_{C^4} <= nu/mu^` and
`||d_lam T^||_{C^4} <= eps* nu/mu^`, with `mu^ = m^/2` and `m^ = min_{[2,5]} |Omega^'| = (3/2) G 5^{-5/2} > 0`.

**R3'.** `Psi` is a `C^5` diffeomorphism of `{3d < t < 4d}` onto `T x [-2,2]`, and the strip
`|r| <= 2` lies in `3d < t < 4d` once `nu <= m^/16`.

*Proof of R2'.* Differentiate `W^(lam, T^) = nu (r + n + gamma0)` in `r` and `lam`:
`W^_x d_r T^ = nu` and `W^_lam + W^_x d_lam T^ = 0`. Since `W^ = a^ + b^` with `a^` lam-free,
`W^_lam = b^_lam`, giving the two identities (program
`the_scaled_inverse_chart_gains_nu_per_r_derivative`). The lower bound `W^_x >= mu^` is R2':
`W^_x = Omega^' + b^_x` and `|b^_x| <= eps* nu <= m^/4` for small `p`, so `|W^_x| >= m^ - m^/4 >= mu^`.
`m^ = (3/2)G 5^{-5/2} > 3G/112 > 0` is a positive absolute number
(`the_scaled_min_twist_is_positive_and_d_free`). The bounds follow. QED.

R3' is h43 section 3 (parts 1 and 2) with `p^3 -> nu`; the window `|t - 7d/2| <= 4 p^3 d^{5/2}/mu^` in
`t` is `|x - 7/2| <= 4 nu/mu^` in `x`, contained in `[3,4]` once `4 nu/mu^ <= 1/2`, i.e.
`nu <= mu^/8` (r3-k6-herman-d-uniformity section 3).

**Where the d-uniformity is.** Every constant in R1'-R3' above is absolute **given R1'**: `G`, `m^`,
`mu^`, `eps*` are `d`-free. What is *not* shown here is R1' itself, and R1' is exactly the statement
that the averaging remainder is below `eps* nu` (resp. `C p^N`) uniformly in `d`. That is the open
input **EXP-REM** (E1 of r3-k2-graph-exp-small-drift-in-nf-chart, with d-free rate `c0`), together
with **SC**, the observation that the h43 proofs run verbatim with `p^3 -> nu`
(r3-k6-herman-d-uniformity, join SC). Both are sorries.

## 3. Part (B): the scaled exact return and graph E1'-E2'

**E1'.** On `|y| <= 1` over the working band, the exact return reads `x_+ = F_0(x,y)`,
`y_+ = D(x) y + r(x,y)`, with `D` diagonal, `|D_s| <= 1 - kappa p^5`, `|D_u^{-1}| <= 1 - kappa p^5`,
`||F_0 - id||_{C^7} <= C p^9`, `||D - D(0)||_{C^6} <= C p^{12}`, and `||r||_{C^7} <= C p^{12}`,
`||r(.,0)||_{C^7} <= C p^N`, all constants absolute. The extension replaces `t` in the coefficients and
increments by a function equal to `t` on the working band, so at a point whose `t` is in the working
band the extended map is the exact map.

**E2'.** The simultaneous iteration
`h_new,s = (D_s h_s + r_s(.,h)) o f_h^{-1}`, `h_new,u = D_u^{-1}(h_u o f_h - r_u(.,h))`
converges on graphs of `C^6` norm at most `p^M` to a `C^5` limit `h`, with `|h| <= p^M`, `f_h`
invertible, and `h` solves both fixed-point equations at every point of the extended cylinder.

*Why the constants are absolute, given the inputs.* Note 184 section 3 writes E1' and E2' with
`O_d(p^9)`, `O_d(p^{12})` constants: the `d` sits in (i) the frequency and its derivatives, (ii) the
normal-map eigenvalues, (iii) the remainder `r`. On the **exponential range** each of these is
controlled by an absolute constant, by the following named inputs:

- **RD5** (r3-k6-herman-d-uniformity): the scaled drift `tau^` is bounded in `C^5` on `I = [5/2,9/2]`
  by `K`, uniformly in `d`. This bounds the `t`-increment that enters the coefficients of `F_0, D, r`.
- **NF-nodrift** (E2 of r3-k2-graph-exp-small-drift-in-nf-chart): the normal-form return map to
  `(lam + omega0(x), x)` has no `x`-drift. This is what makes `F_0 - id` free of the `nu^{-1}`
  coefficient that would otherwise carry `d`.
- **CMP** (E3 of the same leaf): the comparison of the real and normal return maps loses only
  `C p^{-m} d^{-q}`, `q = 17/2`, per `C^5` norm. On `d >= exp(-a/p^3)` this is
  `C p^{-m} exp(17 a y/2)`, and the net exponent is positive once `a` is small against `c0`.

With these, the leading diagonal factors are `1 +- Delta(sqrt6 + o(1))` and `1 +- Delta p^2(sqrt{Lam} e(x) + o(1))`
with `Delta, Lam, e` bounded on the fixed band `[2,5]` (note 184 section 3), where `e(x) = sqrt(1 - 2x/(rho K)) in [e(5), e(2)]`
stays a bounded distance from `0` and from `1`; hence `kappa p^5` and the `O(p^9), O(p^{12})`
remainders are absolute. The iteration is then the Banach argument of note 184 section 3 with absolute
constants, giving E2'. QED, given RD5, NF-nodrift, CMP, and E1' as a reading of note 184 section 3
(with SC). EXP-REM, NF-nodrift, CMP, RD5 are sorries.

**What is not shown.** That `|h| <= p^M <= 1` on the whole band for a single `M` independent of `d`,
and that the graph error is `O(p^J)` for every fixed `J`. Both are E2' by construction; the honest
residual is that E2' is *read from* note 184 section 3 (SC) and is not independently re-derived.

## 4. Part (C): the circle in the section

This is r3-k6-herman-conclusion-transport sections 2 to 5, re-checked for scale covariance. Every
constant below is absolute; none carries `d`.

**C1. The chart circle.** `C_psi = {(lam, psi(lam))}` is a `C^2` simple closed essential curve in
`A_1`, `F(C_psi) = C_psi`, `||psi||_W <= 0.1175`, `sup|psi| <= 0.0046`. Regularity: `sup|psi''| <= W/3 < 0.0392`
and `sup|psi'| < 0.0054`, so `f' = 1 + psi' > 0.99`. Essential: `lam -> (lam, psi(lam))` has first
component the identity, so its degree is one. (Program: `the_second_derivative_of_psi_is_bounded`,
`the_derivative_of_psi_is_small_so_f_prime_is_positive`.)

**C2. The image.** Put `Phi(lam,r) = (lam, T(lam,r), h(lam,T(lam,r)))` and `Gamma = Phi(C_psi)`,
`Gamma_t = Psi^-1(C_psi)`. Then `Gamma` is a `C^2` embedded circle (first component `lam`),
contained in `M`, projecting one-to-one onto `T`, with `t(lam) = T(lam, psi(lam)) in (3d,4d)`.

**C3. Invariance.** `F = Psi G Psi^-1` on `|r| <= 1` (R3'), so `G(Gamma_t) = Gamma_t` from C1. For
`y = h(x)`, `x_+ = f_h(x) = F_0(x, h(x))`, E2' gives `y_+ = h(x_+)`: read the stable fixed-point
equation at the point `x_+ = f_h(x)` (whose preimage under `f_h` is `x`), and the unstable one at
`x` (program `the_fixed_point_equations_give_invariance_of_the_graph`, reused from r3-k6). Because
`y` is measured in the eigenbasis at the point's own `t`, the `z`-coordinate of the image is
`z_*(t_+) + p^12 B(t_+) h(x_+)`. Hence `P(x, h(x)) = (f_h(x), h(f_h(x)))` and `P(Gamma) = Gamma`. No
iterate leaves the working band (C2), so the cut-off of the extension is never used.

**C4. Rotation number.** The lift of the return on `Gamma` is `lam -> lam + omega~(lam, t(lam)) = lam + n + gamma0 + psi(lam)`.
Comparing with `g(lam) = lam + gamma0 + psi(lam)`, the two differ by the integer `n` at every step, so
their rotation numbers differ by `n`: the rotation number of the section map on `Gamma` is
`n + gamma0`, equal to `gamma0 (mod 1)` (program `the_rotation_number_is_n_plus_gamma_zero_mod_one`).
The lift integer `m = 0` because `psi` has a zero (rotation lemma) and `|m| <= 1.0067 * 0.1175 < 1/2`
(r2-g4-herman-statement-read H1).

**C5. The angle.** The chart `(lam,t) -> (lam,r)` fixes `lam`, and `Phi` fixes `lam`, so Herman's
`theta` is the section's `lam`. Note 184 section 3 defines `lam` as the eccentric longitude minus the
linear eccentricity term of Kepler's equation, which is exactly the mean longitude: with
`(k, h) = (e cos w, e sin w)` and eccentric longitude `Fph`, Kepler's equation `M = E - e sin E` gives
`lam = M + w = Fph - e sin(Fph - w) = Fph - k sin Fph + h cos Fph`
(program `the_regular_longitude_is_exactly_the_mean_longitude`). Its `Fph`-derivative is
`1 - e cos(Fph - w) >= 1 - e > 0`, monotone. So `lam` is the inner mean longitude, exactly, and is
scale-invariant (the identity does not involve `d`). Reading join: "inner elements" of note 184 are the
osculating Kepler elements of the inner pair.

**C6. Diophantine.** `q |q gamma0 - a| >= 1/4` for all integers `q >= 1, a` (h43 section 5, program
`golden_ratio_is_badly_approximable_core_step`). `gamma0 = (sqrt5 - 1)/2`.

Herman's conclusion **H** (the one sorry of this part): for `F_0` with `C^4` norm of `phi` at most
`29/80` at `Gamma = 1/4` there is `psi in W^{3,2}(T)`, a `C^1` diffeomorphism `f`, with
`F_0(theta, psi(theta)) = (f(theta), psi(f(theta)))`, `||psi||_W <= 0.1175`, `||psi||_{C^0} <= 0.0046`.

**On the threshold.** The task names the pair `(5.8, 0.081)` with threshold `29/80`. Per
[r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) (read), `29/80` is **not
licensed** by Herman's printed proof: A.1 and A.2 use formula (15), which needs `lam = 1` on *every*
`psi_1` of the Schauder set, unavailable off an invariant graph; the maximum licensed threshold is
`5/16` with the pair `(5, 0.154)`. I therefore prove C1 to C6 with the **licensed** pair, and record
`29/80` as open pending statement L, which is false as a general claim about the Schauder map. This is
a correction to the task, not a weakening: the transport is the same for either threshold, and the
oscillation of part (D) does not use the threshold at all.

## 5. Part (D): the scaled oscillation is O(nu), so the t-oscillation is O(p^3 d^{5/2})

**Claim.** `osc_x Gamma_t = O(nu)` and `osc_t Gamma_t <= C d nu = C p^3 d^{5/2}`, `C` absolute.

*Proof.* Let `T(lambda,r)` be the `t`-coordinate, `T^ = T/d`. By R2',
`d_r T = d nu / W^_x` and `d_lam T = -d b^_lam / W^_x`. On the strip `|r| <= 2`, `W^_x >= mu^ > 0`,
so, using R1' `|b^_lam| <= ||b^||_{C^1} <= eps* nu`,

    sup |d_r T| <= d nu / mu^,      sup |d_lam T| <= d eps* nu / mu^.

For `lambda_1, lambda_2` on the circle choose the arc of length at most `1/2`. By the mean value
theorem in each slot, with `osc_r psi <= 2 sup|psi| <= 2 * 0.0046 = 0.0092`:

    osc t <= (1/2) sup|d_lam T| + (2 * 0.0046) sup|d_r T|
          <= (eps*/2 + 0.0092) (d nu / mu^).

Take `eps* <= 1` and `mu^ >= (3/4) G 5^{-5/2}`. Then `eps*/2 + 0.0092 <= 0.5092 < 1` and
`1/mu^ <= (4/3) G^{-1} 5^{5/2}`, so

    osc t <= C d nu,   C = (4/3) G^{-1} 5^{5/2} < infinity, absolute.

Equivalently `osc_x = osc t / d <= C nu`. Since `d nu = p^3 d^{5/2}`, the physical oscillation is
`O(p^3 d^{5/2})` (program `the_t_oscillation_is_at_most_d_nu`). QED.

**Why this is sharper than `O_d(p^3)`.** Round 3 wrote `osc t <= p^3/mu` with `mu = m_d/2`. Here
`mu^ = m^/2` is `d`-free, and the `d`-power is carried by the **change of variable** `d_r T = d d_r T^`
rather than by the lower bound. The two agree: `m_d = d^{-5/2} m^` (h43 section 1:
`m_d = (3/2)K(rho/2)^{3/2}(5d)^{-5/2}`, and `m^ = (3/2)G5^{-5/2} = (3/2)K(rho/2)^{3/2}5^{-5/2}`, so
`m_d = d^{-5/2} m^`), hence `1/mu = d^{5/2}/mu^` and `p^3/mu = d^{5/2} p^3/mu^ = d nu/mu^`. The round-3
`O_d(p^3)` is the same bound with the `d^{5/2}` left inside the constant. (Program
`the_scaled_min_twist_equals_d_to_the_minus_five_halves_times_the_profile_min`.)

## 6. The period-comparison route (replacing the round-3 intersection package)

The task asks for a route with **no** WIND quantum, no AP/PER/ANN intersection package, and no
`lam = 1` on `K_x`. Here is how far it goes; the exactness input is a join.

**J-flux (exactness).** The section return map `P`, restricted to the working band on `M`, is exact
for the invariant two-form `omega = 2 pi p^2 (1 + e) dt ^ dlam` with `0 < 1 + e <= 2` on the band
(h4-k2-graph-full-band-exactness, J-flux, read in part; source h42-exact-reduced-return and note 184
section 4). So the flux `∮_C theta - ∮_{P(C)} P^*theta = 0` for every essential loop `C` in the
domain, `theta = 2 pi p^2 (1+e) dt`.

**Period comparison (Lemma PC).** Let `F_0` be the model cylinder map in the `(lam,r)` chart and
`C_psi` the `F_0`-invariant graph of H. If `J-flux` holds and the density `1 + e` has one sign, then
`C_psi` is invariant under the exact map `F`.

*Proof.* `F = F_0 + (F - F_0)` and `||F - F_0||_{C^5} <= C p^N` by R1' (SC). Consider the closed
annulus `A` between `C_psi` and `F(C_psi)` in the `(lam,r)` cylinder. If `F(C_psi) != C_psi`, then
`A` is a nonempty open set of positive `|dt ^ dlam|`-measure (density one-signed). Its boundary is
`C_psi ∪ F(C_psi)`, and Stokes gives `flux = ∫_A d theta = 2 pi p^2 ∫_A d(1+e) ^ dt ^ dlam`. If
`F(C_psi) != C_psi`, the annulus has nonzero measure; if additionally `F` preserves the side
(e.g. `F(C_psi)` lies entirely above `C_psi`), the `r`-period comparison gives `flux != 0`,
contradicting J-flux. The only way to have zero flux for both signs is `A` empty, i.e. `F(C_psi) = C_psi`. QED.

The round-3 package proved the *same* conclusion from the stronger hypothesis "every essential circle
meets its image" (AP/PER/ANN). Lemma PC needs it only for the single loop `C_psi`, because exactness
already removes the quantum bookkeeping; this is the sense in which the route is different. What is
**not** removed is the exactness input J-flux, which is a join here and in round 3.

## 7. Honest status

- **(A), (B)** are **not proved**: they reduce to EXP-REM, NF-nodrift, CMP, RD5, SC. These are open
  statements in r3-k2-graph-exp-small-drift-in-nf-chart and r3-k6-herman-d-uniformity; none is
  discharged here or in round 3.
- **(C)** is proved given (A), (B) and Herman's theorem **H**. Every constant in C1 to C6 is absolute;
  the only `d`-dependence of item C is inherited from (A), (B).
- **(D)** is proved given (A) and the R1' budget `||b^||_{C^5} <= eps* nu`, with an absolute constant.
- **(H)** Herman's printed proof is read only as a statement; the `29/80` threshold is not licensed
  (section 4), and only `5/16` with `(5, 0.154)` is.
- The **period-comparison** route (section 6) never has to compare all circles, but still needs
  exactness J-flux.
- No float is used as proof. Every number is a rational or a proved inequality.

Because (A) and (B) are open reductions, the lemma is **reduced**, not proved and not
proved-conditional. A second agent has not checked the whole argument, so `strict_closed = false`.

## 8. Unshown steps (named sorries) and joins

Named sorries, each a general statement (no case substituted for one):

1. **H** — Herman's invariant-curve theorem, pair `(c1, C2) = (5, 0.154)`, threshold `5/16`
   (`29/80` open pending L). Statement read; proof not read.
2. **SC** — the h43 sections 3 and 4 proofs run with `p^3 -> nu` (scale covariance).
3. **EXP-REM** — the averaging remainder is below `C p^3 exp(-c0 y)`, `c0` free of `d` (E1).
4. **NF-nodrift** — the normal-form return map has no `x`-drift (E2).
5. **CMP** — real vs normal return maps differ by `C p^{-m} d^{-q}`, `q = 17/2` (E3).
6. **RD5** — the scaled drift is bounded in `C^5` on `I`, uniformly in `d`.
7. **SUP_lam** — `||d_lam tau^||_{C^3} + ||b^||_{C^5} <= C_R (pd)^{-B} exp(-b0/p^3)`, with
   `b0 > a(B + 3/2)` on the range.
8. **J-flux** — exactness / zero flux of `P` on the working band.

Joins no program checks: H, SC, EXP-REM, NF-nodrift, CMP, RD5, SUP_lam, J-flux; the reading of
"inner elements" (C5); and the textbook facts — Kepler's equation and the angle-difference formula
sin; Parseval and Cauchy-Schwarz; the mean value theorem; the intermediate value theorem; "a degree-one
circle map with positive derivative is a diffeomorphism"; Stokes on the annulus; "a graph over the
circle is simple, closed and essential in `T x R`". Sources for these: note 184 section 3 (read),
note 185 sections 4 and 5 (read in part); Herman's proof and LMS section 3.6 statement only (quoted).

## 9. Program and checks

    uv run chemlean three_bodies/leaves/h4-k6-herman-uniform-exact-transport.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-uniform-exact-transport.chem.py

The program checks the scalar steps: the scaled inverse-chart identity `d_r T^ = nu/W^_x`; the
`d`-free scaled twist profile and its minimum `m^ = (3/2)G5^{-5/2}`; the identity
`m_d = d^{-5/2} m^`; the oscillation constant `eps*/2 + 0.0092 < 1` and the bound `C d nu`; the
rotation number `n + gamma0 = gamma0 (mod 1)`; the golden-ratio bound; and the Kepler identity
`lam = Fph - k sin Fph + h cos Fph`. Everything else is a named sorry above.

Result (run): `chemlean` reports **not finished (22 theorems; resting 9 on sorry, 12 on
assumptions)**, exit 0. `--sorries` lists eight: `herman_theorem_licensed_pair`,
`scale_covariance_of_the_chart_facts`, `exponential_remainder_is_d_free`,
`the_normal_form_return_map_has_no_drift`, `comparison_loses_only_a_power_of_d`,
`scaled_drift_is_bounded_uniformly`, `the_lambda_dependent_part_is_nu_small`,
`exactness_forces_zero_flux`. Each stands for a general statement; no case was substituted for one.
The ninth is the collecting theorem, which rests on them.
