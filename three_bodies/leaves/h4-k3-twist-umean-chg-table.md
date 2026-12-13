# h4-k3-twist-umean-chg-table: U-A and CHG, with the analytic majorant derived

Lemma `h4-k3-twist-umean-chg-table` (serves the core k3-twist, kind new-math).
Checks: [h4-k3-twist-umean-chg-table.chem.py](h4-k3-twist-umean-chg-table.chem.py).

**Status: proved; not strictly closed — conditional on the two §7.1 read joins.** This pass proves
the two reads that chart-split, band-recentering and shift-order name as their residual:

* **U-A.** `U = p^6 xi^3 u + O(p^12 xi^3)`, `U` independent of the inner longitude `lambda`, `u`
  holomorphic on a fixed tube with `C^10` bounds free of `p, d`; and the defect
  `F = exp(-b0/p^3) xi^3 f` with `f` `C^11`-bounded on that tube.
* **CHG.** The net chart displacement of the inner entries is `O(p^6 xi^3)`, of `N` and `zeta`
  `O(p^7 xi^4)`, of `xi` `O(p^7 xi^5)`, forward and backward alike, `p0` free of `d`.

What moves over the previous pass: (1) **the analytic majorant is derived, not read** — §7 replaces
the one `sorry` (`TUBE`: note 52 s.1–3's fixed tube, Kepler action, Cauchy and averaging constants),
so `--sorries` lists nothing. (2) **The chart `p`-powers are derived** (`b = O(p^3)`, and
`d_seed := ||D_initial|| = O(p^6)`; §5). (3) **An honest correction, carried:** Corollary 4.4's
`u = u_0 + O(p^6)` was false; the inner eccentricity `e_inner = O(p^2)` makes it `u = u_0 + O(p^4)`
(§3). The lemma is unaffected (`u` absorbs the eccentric part). **Second repair:** §7.1 now builds the
tube in the full phase space as a product (self-contained), Theorem 2.6's k3 obligation-(1)
attribution is corrected, and the seed norm is renamed `d_seed` to separate it from the band width
`d`. Nothing is weakened, widened or dropped.

## Sources, and read/quoted status

* [Note 52](../notes/52-b-averaging.md) s.1–4. **Read** for the chart, the exterior brackets and the
  averaging/halving construction. What it asserts (tensor weights, `t^3` divisibility, averaging
  constants) is **re-derived** here — §1, §2, §7; nothing rests on note 52 as a premise.
* [Note 95](../notes/95-b-forced-pair.md) s.1 and [note 183](../notes/183-b-polar-torque.md) s.1.
  **Read.** Definitions: `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]`, `alpha+beta=1`,
  `nu=alpha beta`, `lambda=gamma/nu`, `rho=gamma/(K nu)`, `B=|V|^2/2-K/R`; and the energy identity
  `E = -1/(2I^2) + rho B + U + F` with `U` inner-longitude-free.
* [Note 185](../notes/185-b-shrinking-band.md) s.1 to 4, (1), (2). **Read.** Its (1) is the target
  U-A and its s.2 displacement sentence is the target CHG; its s.2 "why the first error in (1)
  starts at twelve" and `|b| = O(p^2)` guide sections 4 and 3.
* [h14-inner-eccentricity-band](h14-inner-eccentricity-band.md) **read** for §3 (noted in §7.1). Its
  `e_inner <= 15 d p^2` and energy band `|E_i+1/2| <= 8 d p^2` hold only when `kappa1 p^4 <= d`.
  In §7.1 the **load-bearing** inner compactness instead uses note 185 s.2 (`|E_i+1/2| = O(p)`,
  `|b| = O(p^2)`); these are open read joins, not free hypotheses. The siblings
  [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md) and
  [h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md) **read** as an
  independent cross-check of §7 and the pivot, not a premise; their corrected Leibniz/pullback forms
  are re-derived in §7.5.
* No paper is used. No float run is made. All numeric-looking claims below are exact or are bounds
  written as inequalities.

## 0. Notation and the grading

Note-52 exterior chart 1: `xi = 1/(p^2 R)` (its `t_52 = S/R`), `N = Y/R`, `zeta = Pi/(rho p) = V/p`,
with `S = 1/p^2`, `eps = p`, `R = |Y|`, `Y` the third body from the pair centre, `Pi = rho V` its
canonical momentum, `rho` a fixed scale. The Hamiltonian is `H = H_i + f B + U_full`, `U_full = -f Psi`;
after the recursion `H = H_i + f B + U + F` (`U` the slow mean, `F` the exponentially small defect).
The charts agree term by term: `t_52 = xi`, `e = N`, `eps = p`.

**Grading.** Assign `deg xi = 1`, `deg p = deg N = deg zeta = 0`, and write
`W_k = {xi^3 g : g analytic on the fixed tube with bounded C^k quotient}` for the ideal. `W_k`
records the `xi`-powers only; the `p`-power of a member is not constrained (the whole point, §7). The
program's reduced one-direction model `(xi, N, zeta)` carries exactly the two non-zero tensor rows
below; the sphere/momentum rows are identical with `delta_kj - N_k N_j` for `1 - N^2`.

## 1. The exterior tensor, derived from the canonical pair

**Lemma 1.1 (tensor entries).** With `xi = 1/(p^2 R)`, `N = Y/R`, `zeta_j = Pi_j/(rho p)`, the
canonical bracket `{Y_i, Pi_j} = delta_ij` gives

    {xi, zeta_j}  = (1/(rho p)) d xi / d Y_j = -(p/rho) xi^2 N_j              (weight two),
    {N_k, zeta_j} = (1/(rho p)) d N_k / d Y_j = (p/rho) xi (delta_kj - N_k N_j) (weight one),

and `{xi, N_k} = 0`, `{xi, xi} = {N_k, N_l} = {zeta_i, zeta_j} = 0`.

*Proof.* `d xi/d Y_j = -xi N_j / R = -p^2 xi^2 N_j` (since `1/R = p^2 xi`);
`d N_k/d Y_j = (delta_kj - N_k N_j)/R = p^2 xi (delta_kj - N_k N_j)`. Multiplying by `1/(rho p)`
gives the rows. Both are obtained by differentiating the chart, **not** read from note 52; the
program differentiates `1/(p^2 sqrt(Y.Y))` and `Y_k/sqrt(Y.Y)` symbolically and checks the entries. QED.

**Lemma 1.2 (fixed weights, Jacobi).** The `xi` row has weight two and the sphere and
scaled-momentum rows weight one; the tensor satisfies the Jacobi identity, so it is a genuine
Poisson tensor (the push-forward of the canonical bracket under the chart), not a weight
bookkeeping. (`the_exterior_tensor_has_fixed_xi_weights_two_and_one`,
`the_exterior_tensor_satisfies_jacobi`.)

**Corollary 1.3 (field weights).** For any `G`, `X_G = J dG` has
`X_G^xi = -c xi^2 N d_zeta G = O(xi^2)`, `X_G^N = c xi (1-N^2) d_zeta G = O(xi)`,
`X_G^zeta = c xi^2 N d_xi G - c xi (1-N^2) d_N G = O(xi)`, `c = p/rho`. The `xi` row carries one
extra power over the sphere/momentum rows; this asymmetry is the whole mechanism.
(`the_hamiltonian_field_weights_are_two_one_one`.)

## 2. The class `W_3` is preserved by the recursion (the pivot)

**Lemma 2.1 (bracket).** If `F = xi^3 f in W_3` and `G` is analytic, then `{F, G} in W_3`; the
exterior part is in fact `xi^4`-divisible, the inner block keeps exactly `xi^3`.

*Proof.* `F_xi = xi^2(3f + xi f_xi)`, `F_N = xi^3 f_N`, `F_zeta = xi^3 f_zeta`. With weights two and
one (Lemma 1.1) each exterior term carries `xi^3` (in fact `xi^4`) and the result factors as
`{F,G} = xi^3 q` with `q` analytic; the inner block has coefficient `O(1)` and derivative
`xi^3 d_w f`, of weight exactly three. No term carries a negative power of `xi`.
(`the_bracket_of_a_xi_cubed_function_with_anything_is_xi_cubed`,
`the_inner_block_keeps_exactly_xi_cubed`.) QED. Corollary 2.2: `{analytic, xi^3 g} in W_4 subset
W_3`, so the unweighted outer energy `rho B` enters only through `xi^3`-divisible brackets
(`the_bracket_of_an_analytic_function_with_a_xi_cubed_one_gains_a_power`).

**Lemma 2.3 (inner average and generator).** Since `H_i` depends on the inner state alone,
`X_{H_i}` has only inner components (the cross block vanishes, §1), so the inner Kepler flow `g_s`
(period `2 pi`) fixes `(xi, N, zeta)` exactly. Hence for `F = xi^3 f in W_3`, `F o g_s = xi^3 (f o g_s)`,
`A F = xi^3 A f`, and `chi_F = (1/omega) A[(s-pi) F o g_s] = xi^3 c`, with `A f, c` analytic; so
`A F, chi_F in W_3`. The generator `chi_1 = (1/omega) A[(s-pi) D o g_s]` is a nonzero-frequency
Fourier series in `lambda`, so `A chi_1 = 0` (`the_zero_mean_generator_kills_the_outer_bracket_mean`;
the flow fixing `(xi, N, zeta)` and `1/omega` bounded are section 7).

**Lemma 2.4 (Lie pullback).** If `chi = xi^3 c in W_3` and `Phi_v` is the time-`v` flow of `X_chi`,
then `X_chi^xi = O(xi^5)`, so `xi(Phi_v x) = xi (1 + xi^4 s)` for a holomorphic `s`, and
`(xi^3 f) o Phi_v = xi^3 [(1 + xi^4 s)^3 f(Phi_v)] in W_3`; no division by `xi` occurs.
(`the_field_of_a_xi_cubed_generator_has_weights_five_four_three`,
`the_pullback_multiplies_xi_by_an_analytic_factor`.)

**Lemma 2.5 (halving step).** The step of note 52 s.3,
`D' = (P-1)(F+Z) + (P-1)D - integral_0^1 (P_v-1)(D - A D) dv`, `Z -> Z + A D`, lands in `W_3` when
`D, Z in W_3` and `F = f B` is analytic: `A D in W_3` (2.3), `(P-1)G = integral_0^1 {G, chi} o
Phi_s ds in W_3` for `G in W_3` and for `G = f B` (2.2, 2.4), and `D - A D = {chi_D, H_i} in W_3`.
A sum of ideal members is an ideal member (`the_halving_step_preserves_the_xi_cubed_class`).

**Theorem 2.6 (no negative power of `xi`).** The seed `U_full = -f Psi` is `xi^3`-divisible (the
multipole expansion of section 3: monopole and dipole cancel, the quadrupole has weight three,
every higher term weight at least three). By Lemmas 2.1–2.5 every mean, generator, defect and
pullback of the recursion is `xi^3`-divisible. Hence no operation produces `xi^(-1)`, and no
`1/W = 1/(q0 xi)` pole is created **in the averaging recursion**. This is the U-A/CHG half of k3
obligation (1); the differentiated return-integral half — a `1/W` pole in N185-3, N185-4 or
ETA_SMOOTH — is carried by
[h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md) §§11–12, which
consumes U-A/CHG as SIZE-MAJORANT. Obligation (1) is **shared, not settled here**.

## 3. U-A: base divisibility and the leading mean

**Theorem 3.1 (base).** `U_bare = -f Psi = p^6 xi^3 u_bare`, with `u_bare` holomorphic on the fixed
tube with `C^10` bounds free of `p` and `d`. `u_bare` still carries the inner phase; it is its inner
mean `A_i u_bare` that is `lambda`-free (the accumulated `U` is built from inner means, §3, §4).

*Proof.* `1/|Y + s q| = (1/R) sum_n s^n P_n` with `P_0 = 1`, `P_1 = -(q.N)/R`,
`P_2 = (3(q.N)^2 - |q|^2)/(2 R^2)`. The coefficient of `|q|^n` in
`G = alpha/|e + beta q/R| + beta/|e - alpha q/R|` is `alpha beta^n + beta(-alpha)^n`: at `n = 0` it is
`alpha + beta = 1` (kills the monopole `1/R`), at `n = 1` it is `alpha beta - beta alpha = 0` (**the
dipole cancels**), at `n = 2` it is `alpha beta^2 + beta alpha^2 = nu`. So `G - 1 = |q|^2/R^2 h`,
`h` analytic in `(q/R, N)`, and

    Psi = lambda r^2/R^3 h = lambda r^2 p^6 xi^3 h,      R^{-3} = (p^2 xi)^3 = p^6 xi^3.

On the band `|q|/R = p^2 xi |q|/r -> 0` uniformly, so `h(p^2 xi q/r, N)` is analytic on a fixed disc
`|xi| <= xi_1`. Thus `U_bare = p^6 xi^3 u_bare`, `u_bare = -f lambda r^2 h(p^2 xi q/r, N)`,
holomorphic and bounded (with bounded derivatives) free of `p, d` (`r`, `lambda`, `f` are constants,
`h` bounded on the fixed set). `u_bare` carries the inner phase through `q = q(lambda)`; the
`lambda`-free object is its inner mean `A_i u_bare`.
(`the_leading_mean_is_p6_xi3_times_the_angle_coefficient`.) QED.

**Theorem 3.2 (leading mean).** The inner-longitude mean is `A_i U_bare = p^6 xi^3 u_0 (1 + O(p^4))` with
`u_0 = f gamma a^2 (2 - 3 c_s^2)/4` at the section `x = cos theta = +-1`, independent of `lambda`,
holomorphic, bounded free of `d`.

*Proof.* `u_0` is the value of `A_i u_bare` for the circular inner orbit.
`Psi = gamma r^2 P2(N.q/r) /R^3 (1 + O(r/R))` with `P2 = (3(N.q/r)^2 - 1)/2`. The inner time-average
of `r^2 P2` for a circle of radius `a` in the plane with normal `k` is `(a^2/4)(1 - 3(k.N)^2)`:
over the circle `mean((qhat.N)^2) = (1/2)(1 - (k.N)^2)`, so `mean(P2) = (1 - 3(k.N)^2)/4`. At the
section `k.N = l x`, `x^2 = 1`, `l^2 = 1 - c_s^2`, so `1 - 3 l^2 = -(2 - 3 c_s^2)`, and
`-<Psi> = f gamma a^2 (2 - 3 c_s^2)/(4 R^3) = p^6 xi^3 u_0`. Since `-<Psi>` is an inner mean it is
`lambda`-free, and `a, c_s` are bounded, so `u_0` is holomorphic and bounded free of `d`.
(`the_leading_mean_is_p6_xi3_times_the_angle_coefficient`.) The `O(p^4)` factor is §3. QED.

**Eccentric correction: `u = u_0 + O(p^4)`, not `O(p^6)`.** The inner eccentricity is nonzero and
enters *inside* `-<Psi>`, i.e. inside `u`; this is where Corollary 4.4 was too strong.

**Theorem 3.3 (eccentric correction).** The inner mean of `r^2 P2(qhat.N)` over a Kepler ellipse of
semimajor axis `a` and eccentricity `e` is

    (a^2/4)[ 1 - 3(k.N)^2 + e^2 K_2 + O(e^4) ],     K_2 = 12 A^2 - 3 B^2 - 3,

where `A = e_1.N`, `B = e_2.N` are the components of `N` along the periapsis and the transverse
in-plane axis. `K_2` is **generically nonzero** (e.g. `9` at `A=1, B=0`; `3/2` at `A=B=1/sqrt 2`).

*Proof.* Time-average over the orbit `= integral f r^2 d nu / integral r^2 d nu` (since
`dt = (r^2/h) d nu`). With `r = a(1-e^2)/(1+e cos nu)`, both are `nu`-averages of `r^4(qhat.N)^2`
and `r^2`, polynomials in `e^2` by the evenness of `cos`, `sin`; expanding `(1+e cos nu)^(-n)` to
`O(e^2)` and using `mean_nu(cos^2) = 1/2`, `mean_nu(cos^4) = 3/8`, `mean_nu(cos^2 sin^2) = 1/8`,
`mean_nu(cos^3) = mean_nu(cos sin) = mean_nu(cos^3 sin) = 0` gives
`<r^2 P2> = (a^2/4)[(1-3(k.N)^2) + e^2 K_2]`, `K_2 = 12 A^2 - 3 B^2 - 3`. The program checks the
signed value at the sample geometries (`the_eccentric_quadrupole_coefficient_is_nonzero`). QED.

**Corollary 3.4.** With the inner eccentricity `e_inner = |b|`,
`<r^2 P2> = (a^2/4)(1 - 3(k.N)^2)(1 + O(e_inner^2))`, so `u = u_0 (1 + O(e_inner^2))`. By note 185
s.2 `e_inner = O(p^2)`, so `u = u_0 + O(p^4)`; by [h14](h14-inner-eccentricity-band.md), when
`kappa1 p^4 <= d`, `e_inner <= 15 d p^2`, so `u = u_0 + O(d^2 p^4)`. Therefore, on the band,

    U = p^6 xi^3 u_0 + O(p^10 xi^3)     (eccentric),      and      U = p^6 xi^3 u + O(p^12 xi^3)

is the correct pair — `u` absorbs the eccentric `O(p^4)`; the previous pass's
`U = p^6 xi^3 u_0 + O(p^12 xi^3)` and `u = u_0 + O(p^6)` are **not** justified (they need `K_2 = 0` or
`e_inner = O(p^3)`, neither of which holds). (`the_eccentric_correction_is_order_p_fourth_not_p_sixth`,
`the_mean_part_is_p6_xi3_lead_plus_p12_xi3_remainder`.)

The lemma's U-A is unaffected: it is stated with the free holomorphic `u`, and the eccentric part is
already inside `-<Psi>`; only the extra identification of `u`'s leading correction changes.

## 4. U-A: the `p^12` mean defect (AVG-P12)

The mean `U` is `A_i U_full = -<Psi>` plus the corrections `A D` added at each halving step; this
section shows the corrections start at `p^12`, not `p^9`.

**Lemma 4.1 (zero-mean bracket).** If `F` is inner-independent, `A{F, chi} = {F, A chi}`. Hence
`A chi = 0` kills the inner mean of `{F, chi}`.

*Proof.* `{F, chi}` has outer-bracket coefficients `{x, chi}` (inner-dependent) times `d_x F`
(inner-independent). Averaging over the inner angle is linear and commutes with the outer
derivatives `d_x`, so `A{F, chi} = sum_x {x, A chi} d_x F = {F, A chi}`
(`the_zero_mean_generator_kills_the_outer_bracket_mean`). QED.

**Lemma 4.2 (first correction).** For `F = f B` and `Z` inner-independent,
`A[(P-1)(F+Z)] = 0` to the order that matters: the `O(p^9)` bracket `{f B, chi_1}` has zero inner
mean by Lemma 4.1 (`A chi_1 = 0`). The surviving mean defect is `A{U_full, chi_1}`, of order
`p^6 . p^6 = p^12`: through the `O(1)` inner block `{U_full, chi_1}_in = xi^6 p^12 (du.h_1)`, which
lies in `p^12 xi^3` since `xi <= 1`; the outer block carries one extra `p` and is `p^13`.
(`the_first_mean_defect_is_zero_and_the_next_starts_at_p_twelve`.)

Here `chi_1 = O(p^6 xi^3)` because `{chi_1, H_i} = U_full - A U_full = O(p^6 xi^3)` and `omega` is
bounded below on the fixed tube (section 7, Lemma 7.4) — where the analytic majorant enters the
size; the arithmetic is chem-checked. This matches note 185 s.2: "the first remainder is the bracket
of `rho B` with the first generator, of order nine, ... zero inner mean since the generator does. The
second operation therefore adds only `O(p^12)` to the mean."

**Lemma 4.3 (geometric summation).** The recursion runs `N = floor(1/(4 mu))` steps with each
defect at most `mu <= 1/2` times the last. So the accumulated mean defect is at most
`(1 + mu + mu^2 + ...)` times the first one, i.e. `O(p^12)`, **not** `N . p^12 = p^9`. (The
geometric ratio identity `1/2 + 1/4 + ... = 1` is checked;
`the_recursion_mean_defect_sums_geometrically`.) The contraction that gives "each step at least
halves" is Lemma 7.6.

**Corollary 4.4 (corrected).** `U = p^6 xi^3 u + O(p^12 xi^3)` with
`u = U/(p^6 xi^3) = u_0 + O(p^4)`, holomorphic and bounded free of `p, d`. The `O(p^12 xi^3)` is the
**averaging** defect; the `O(p^4)` in `u` is the eccentric part of §3. (The previous
pass's `u = u_0 + O(p^6)` conflated the two and is corrected.)
(`the_mean_part_is_p6_xi3_lead_plus_p12_xi3_remainder`.)

## 5. U-A: the exponential defect (EXP-DEF), and the chart `p`-powers

**Lemma 5.1 (chart `p`-powers).** In note-52 chart 1, `B = eps^2(|zeta|^2/2 - K xi) = p^2(|zeta|^2/2
- K xi)`, and the field `X_{fB}` has rows

    X_{fB}^xi = {xi, fB} = -c xi^2 N . (f p^2 zeta) = O(p^3 xi^2),
    X_{fB}^N  = c xi (delta - N N) . (f p^2 zeta)   = O(p^3 xi),
    X_{fB}^zeta = c xi^2 N d_xi(fB) = O(p^3 xi^2),

so `b := m(f B) = O(p^3)` (each row `<= C p^3` for `xi <= 1`). The seed norm
`d_seed := ||D_initial|| = ||U_full|| = O(p^6 xi^3) <= C p^6`, its field likewise `O(p^6)`. These are
note 52's `b = O(eps^3)` and its `d = O(eps^6)` (written `d_seed` here to keep it apart from the
band width `d`), derived here from the chart (`the_chart_field_of_rho_B_is_order_p_cubed`,
`the_seed_norm_is_order_p_sixth`).

**Lemma 5.2 (EXP-DEF).** The final defect is `F = exp(-b0/p^3) xi^3 f`, `b0 > 0`, `f` bounded on
the tube.

*Proof.* Note 52 s.3 gives the defect `2 mu d_seed 2^(-N)` with `mu = K M_a [b + (2+3 M_a) d_seed]`,
`N = floor(1/(4 mu))`. By Lemma 5.1 `b = O(p^3)`, `d_seed = O(p^6)`, so `mu = O(p^3)` and
`mu d_seed = O(p^9)`.
Since `2^(-N) <= 2 exp(-ln 2/(4 mu))` and `1/(4 mu) >= c/p^3`, the defect is `O(p^9) exp(-c/p^3)`,
inside `O(p^6) exp(-b0/p^3)`. The `xi^3` factor is Theorem 2.6. (`the_halving_parameter_is_order_p_cubed`,
`the_exponential_defect_arithmetic`, `the_defect_is_xi_cubed_times_a_bounded_factor`.) QED. The
halving itself is the contraction estimate Lemma 7.6.

## 6. CHG: the displacement table

Let `Phi` be the **composite** canonical change of note 52 (the product of the recursion's pullbacks
`P_v`). Its generators `chi_k` shrink by the factor `mu` each step (Lemma 4.3), so the net
displacement of a coordinate `y` is at most `(1 + mu + mu^2 + ...)` times the first generator's:
dominated by the first, with no factor `N = O(p^{-3})` and no inverse power of the band width `d`. Write the first
generator `chi = p^6 xi^3 h` (the largest; Theorem 2.6).

**Lemma 6.1 (geometric dominance).** The net displacement is
`sum_k (v_k {y, chi_k} + O(v_k^2 {{y, chi_k}, chi_k}))`, and `chi_k = O(mu^{k-1}) chi_1` with
`mu <= 1/2`, so the sum is `O({y, chi_1})`. `p0` and all constants are free of `d`. (The ratio
identity is checked; `the_composite_displacement_sums_geometrically_and_is_d_free`.)

**The table** (per first generator; forward and backward alike, since the inverse flow is the flow
of `-X_chi` with the same constants on the fixed tube):

* **Inner entries.** `{I, chi} = -d chi/d lambda = -p^6 xi^3 h_lambda` and `{lambda, chi} =
  d chi/d I = p^6 xi^3 h_I` (`I` conjugate to `lambda`; `chi` is zero-mean, not `lambda`-free). Both
  carry exactly `p^6 xi^3`, so the inner entries move by `O(p^6 xi^3)`
  (`the_change_of_inner_entries_is_order_p6_xi3`).
* **N.** `{N_k, chi} = c xi (delta_kj - N_k N_j) d chi/d zeta_j = (p^7 xi^4)(1 - N^2) h_zeta /rho`,
  i.e. `O(p^7 xi^4)` (`the_change_of_the_direction_is_order_p7_xi4`).
* **zeta.** `{zeta, chi} = -c xi (1-N^2) d chi/dN + c xi^2 N d chi/d xi`; with `d chi/dN = p^6 xi^3
  h_N` and `d chi/d xi = p^6 xi^2 (3h + xi h_xi)`, both terms are `p^7 xi^4` times a bounded factor
  (`the_change_of_the_velocity_is_order_p7_xi4`).
* **xi.** `{xi, chi} = -c xi^2 N d chi/d zeta = (p^7 xi^5)(-N) h_zeta`, one power of `xi` above the
  direction change (`the_change_of_xi_is_order_p7_xi5`).
* **Higher orders.** The second-order term gains `p^6 xi^4` over the leading one (`O(p^13 xi^8)`,
  below `O(p^7 xi^4)` for `xi, p <= 1`); the inverse flow has the same constants on the fixed tube;
  the coefficients `h` and their derivatives are bounded on the fixed tube free of `p, d`, so `p0` is
  `d`-free (`the_second_order_displacement_is_below_the_leading_order`).

This is CHG exactly. **Hand join.** The "composite = geometric sum, dominated by the first
generator" is Lemma 6.1; the chem checks only the ratio identity and the per-generator brackets.

## 7. The analytic majorant, derived (the former `TUBE`)

The previous pass read note 52 sections 1–3 for a fixed complex tube, the uniform inner Kepler
circle action, Cauchy's estimate and the averaging/Lie-pullback constants. This section derives all
of it (subsections 7.1, 7.3–7.5, 7.7; some subsection numbers are merged, hence the gaps). The
sibling [h4-k3-twist-fixed-tube-majorant] proves the same, and Lemmas 7.5, 7.6 are its corrected forms.

### 7.1 The inner Kepler family, the collision floor, and the full product tube

Fix the inner masses; in the units of note 95 the inner relative Hamiltonian is
`H_i(q,u) = |u|^2/2 - 1/|q|`, so the Kepler parameter is one, `a = -1/(2E_i)` and `omega = a^(-3/2)`
depends only on `E_i = H_i`. On the safe prefix note 185 s.2 gives the physical inner energy
`-1 <= E_i <= -1/2 + O(p)` and `|b| = O(p^2)` (a read join, via note 89 (3); not derived here). For
`p` small, `a in [1/2, 2]`, and `L = |q x u| = a sqrt(1 - e^2) >= l_0 > 0`. Thus the inner states
range over a **compact family `K` of nonradial Kepler ellipses** (energy in a compact subinterval of
`(-inf,0)`, angular momentum bounded below), a union of full inner orbits, fixed and independent of
`p, d`. The d-explicit band `|E_i+1/2| <= 8 d p^2`, `e <= 15 d p^2` of [h14] holds only when
`kappa1 p^4 <= d`; it sharpens §3 but is not used to build `K`.

**The full tube is a product.** Every `D, G` below also depends on the outer variables `(xi,N,zeta)`;
by §1 the cross block vanishes, so `g_s` is the identity on them. Let `K_out` be a fixed compact
polydisc covering the band (note 185 s.2: `xi`, `|N|`, `zeta` are bounded; choose fixed domains with
room). Put `K_full = K x K_out` and build `D_*` and every tube as `D_inner x D_out`. All suprema are
over the product, finite and `p,d`-free. Section 7 is thus self-contained in the full chart;
nothing is delegated to [h4-k3-twist-fixed-tube-majorant] (an independent inner proof).

**Lemma 7.1 (ellipse invariant, floor).** `1 - e^2 = L^2/a` and the periapsis distance is
`r_min = a(1-e) >= a_min l_0^2/(2 a_max) =: r_0 > 0`; so `K` avoids the collision variety `{q=0}`
by a fixed distance. (`the_collision_floor_is_positive`.)

Since `K_full` is compact and disjoint from `{q = 0}` with `H_i(K)` in a compact subinterval of
`(-inf, 0)`, there is a bounded open `D_* supset K_full` in the complex phase space with `q != 0` on
`D_*`, `H_i(D_*)` in a fixed disc avoiding `0` (so `omega`, `1/omega` are holomorphic), and
`L^2 = |q x u|^2` avoiding `0`. `D_*` and the bounds `B_0 = sup_{D_*}|X_{H_i}| < inf`,
`sup_{D_*}|1/omega| < inf`, `sup_{D_*}|X_I| < inf` depend only on `K`, `K_out` and the masses, not
on `p` or `d`.

### 7.3 The uniform flow over a period

**Lemma 7.3 (Picard).** For holomorphic `Z` bounded by `M` on `B(z_0, rho)`, the flow exists on
`B(z_0, rho/4)` for `|tau| <= rho/(4M)`, is holomorphic in `(z, tau)`, and the integral-equation map
is a `1/2`-contraction on the complete space of holomorphic maps into `B(z_0, rho/4)` (Cauchy on
`B(z_0, rho/2)` gives `|DZ| <= 2M/rho`); the variational equation gives `|D_z Phi - I| <= (1/2)
e^{1/2} < 1`. (`the_picard_map_is_a_half_contraction`, `the_local_flow_keeps_the_variation_bounded`.)

**Lemma 7.4 (uniform complex flow, circle action).** Let `T_* = 4 pi/omega_min + 1`. There is an
open `U = U_inner x K_out` with `K_full subset U subset D_*`, and constants `C_k < inf`, such that
for `z in U`, `|tau| <= T_*` the flow `Phi_tau(z)` exists, is holomorphic in `(z, tau)` and in the
outer variables, stays in `D_*`, and obeys `|D^k_z Phi_tau| <= C_k`; all free of `p, d`.

*Proof.* `Theta`, the domain of the complex flow, is open and `Phi` holomorphic there (Picard +
gluing + Weierstrass). `K_* = Phi_{[0,T_*]}(K_full)` is compact and disjoint from `{q=0}`. If
`Theta != C^{2n} x C`, `rho_* = dist(K_* x [0,T_*], Theta^c) > 0`, else `rho_* = 1`; set
`eta = rho_*/2`. Uniform continuity on the compact `K_full x [0,T_*]` gives `rho_0 in (0,eta)` with
`Phi_tau((K + B(0,rho_0)) x K_out) subset K_* + B(0,eta) subset D_*` for all `|tau| <= T_*`; put
`U = (K + B(0,rho_0)) x K_out`. Cauchy on a fixed fraction of the distance to `D_*`'s boundary gives
the `C_k`, and `|d_tau Phi_tau| <= B_0`.
(`one_period_is_covered_by_finitely_many_steps`, `the_composition_is_uniform_in_p_and_d`.)

Then `g_s := Phi_{s/omega}` is a holomorphic free `S^1` action of period `2 pi`: `g_{2 pi} = id`
because it is the identity on the real elliptic set (an open full-dimensional piece of `U`), which
the identity theorem for several complex variables extends (the naive "limit-point" form is false
and is not used); the group law holds because `omega` is constant along the flow; freedom because a
common fixed point would be a critical point of `H_i`, impossible off `{q=0}`
(`a_full_turn_is_the_identity_on_each_mode`). Since `dI/dH_i = 1/omega`, `X_I = (1/omega) X_{H_i}`
is the generator, bounded on `U`; `1/omega`, `I`, `X_I` are `p, d`-free.

### 7.4 The invariant tube (no domain loss)

Put `phi(z) = sup_{s in [0,2pi]} dist(g_s z, K_full)` and `T = T_r = {z in U : phi(z) < r}`.

**Lemma 7.4' (invariant tube).** For every small `r > 0`, `T_r` is an open neighbourhood of `K_full`
with `T_r subset {dist < r} subset U`, and `g_s(T_r) = T_r` for every real `s`; `g` is holomorphic on
`T_r`.

*Proof.* `T_r` is open (`phi` continuous), contains `K_full` (`phi = 0`), and lies in `U` for small
`r`. Take `z in T_r`, `s in [0,2pi]`: for all `t`, `dist(g_t z, K_full) <= phi(z) < r`, so the orbit
lies in `U`; using `g_{2pi} = id` and periodicity,
`phi(g_s z) = sup_{t in [0,2pi]} dist(g_{t+s} z, K_full) = sup_{u in [0,2pi]} dist(g_u z, K_full) =
phi(z) < r`. Hence `g_s(T_r) = T_r`.
(`the_invariant_tube_is_carried_to_itself`, `the_two_period_range_contains_the_folded_window`.)

### 7.5 The average, the primitive, the bounds, and the Lie pullback (no domain loss)

On the invariant product tube `T` define, for `D` holomorphic on `T` (it may depend on both factors;
`A, chi` act only on the inner one),
`A D = (2 pi)^{-1} int_0^{2 pi} D o g_s ds`, `W = (2 pi)^{-1} int_0^{2 pi}(s - pi) D o g_s ds`,
`chi_D = (1/omega) W`.

**Lemma 7.5 (homological identity and bounds).** `{chi_D, H_i} = D - A D`; and there is a fixed
`M_a >= 1` with `||A D||, ||chi_D|| <= M_a ||D||`, on the same tube.

*Proof.* `omega` is constant along `g`, so
`chi_D(g_t z) = (1/omega(z)) (2 pi)^{-1} int_t^{2 pi+t}(u - t - pi) D(g_u z) du`; differentiating in
`t` (Leibniz, moving endpoints; `D o g` is `2 pi`-periodic) the boundary terms cancel to
`pi D(g_t z)` and the interior is `-int D(g_u z) du`, so `d/dt chi_D(g_t z) = (1/omega)(D(g_t z) -
A D(z))`; at `t = 0`, `X_{H_i}(chi_D) = omega X_I(chi_D) = D - A D`. Bounds: `g_s(T) = T` gives
`sup_T |D o g_s| = sup_T |D|`, so `|A D| <= ||D||_inf`; `X_{A D} = (2 pi)^{-1} int X_{D o g_s} ds`
and `X_{D o g_s}(z) = (D_z g_s)^{-1} X_D(g_s z)` with `|(D_z g_s)^{-1}| <= C_1` (Lemma 7.4), so
`|X_{A D}| <= C_1 m(D)`. For `chi_D = (1/omega) W` the field obeys the **Leibniz rule**
`X_{chi_D} = (1/omega) X_W + W X_{1/omega}` (the term the sibling dropped); `|X_W| <= C_1 m(D)`,
`|W| <= pi ||D||_inf`, `X_{1/omega}` holomorphic on `T` bounded by a fixed `C_f`. Hence each term is
`<= max(pi/omega_min, C_1/omega_min, pi C_f) ||D||` and `||chi_D|| <= M_a ||D||`, `M_a` fixed and
`p, d`-free. (`the_average_is_bounded_by_the_function_itself`,
`the_field_of_a_product_needs_the_leibniz_term`, `the_primitive_field_bound_survives_the_product_term`.)
No derivative of `D` and the same tube `T`: no Cauchy loss, no domain loss. QED.

**The Lie pullback (one inverse width).** Let `chi = chi_D`, `X_chi` its field, `Phi^chi_v` its flow,
`P_v G = G o Phi^chi_v`, `|v| <= 1`, `||G|| = max(||G||_inf, m(G))`, `m(G) = ||X_G||_inf`. Work on
the `delta`-shrunk tube `T_delta = {z in T : dist(z, T^c) > delta}`, `0 < delta <= 1`.

**Lemma 7.6 (contraction).** There is a fixed `K >= 1` such that whenever `K ||chi|| <= delta`,
`||P_v G - G|| <= (K/delta) ||chi|| m(G)` for all `|v| <= 1`.

*Proof.* `|Phi^chi_v(z) - z| <= ||chi|| <= delta`, so `Phi^chi_v` maps `T_delta` into `T`.
*Function:* `P_v G - G = int_0^v {G, chi}(Phi^chi_s) ds` and `|{G,chi}| <= C_J ||chi|| m(G)`.
*Field:* `Phi^chi_v` is canonical, so `X_{G o Phi^chi_v} = (Phi^chi_v)^* X_G`, and
`X_{P_v G - G} = int_0^v (Phi^chi_s)^* X_{{G,chi}} ds` (the correct form, not `(D Phi^chi_v - I) X_G`);
Cauchy on `T_delta` gives `sup_{T_delta} |d{G,chi}| <= (1/delta) sup_T |{G,chi}|`, so
`|X_{P_v G - G}| <= (C_J^2/delta) ||chi|| m(G)`. Combined, `||P_v G - G|| <= (K/delta) ||chi|| m(G)`
with `K = max(C_J, C_J^2)` (`delta <= 1`). All constants fixed, `p, d`-free.
(`the_pullback_condition_keeps_the_flow_in_the_domain`, `the_pullback_bound_has_one_inverse_width`,
`the_pullback_field_is_the_inverse_jacobian`.) QED.

### 7.7 Cauchy on a nested tube, the recursion bookkeeping, and the standard analysis used

**Corollary 7.7 (Cauchy).** A function holomorphic on `T` and bounded by `N` has `|d^alpha f| <=
alpha! N / r^{|alpha|}` on a nested tube of nesting `r`, so its `C^k` norm on the inner tube is
`<= C_k N / r^k` with `C_k` fixed. (Cauchy's integral formula on a polydisc.)

**Bookkeeping.** With `mu = K M_a [b + (2+3 M_a) d_seed] <= 1/8` and `N = floor(1/(4 mu))`, take one
loss `delta_1 = 1/2` and `N` losses `delta_j = 1/(2N)`; total loss `1/2 + N/(2N) = 1`, fixed. A step
with `||D|| <= r`, `||Z|| <= 2 M_a d_seed` leaves a defect
`<= (K M_a r/delta)[b + 2 M_a d_seed + d_seed + (1+M_a) d_seed] = mu r/delta <= r/2`, so the norm at
least halves and `K ||chi|| <= delta` holds at every step; the
fields stay bounded by `||D_0||`, so each flow exists on the current tube. Hence the composite
pullback, the accumulated mean and the chain of generators are holomorphic on a fixed residual tube
`T''`. The `||.||`-norm controls a fixed first order of derivatives and does not degrade with `N`, so
any fixed `C^k` bound is extracted once by Corollary 7.7 at a cost independent of `N, p, d`
(`the_contraction_estimate_uses_one_inverse_width`, `the_halving_arithmetic_leaves_a_fixed_tube_loss`).

**Standard analysis used** (textbook, nothing problem-specific resting on them): contraction (7.3);
Weierstrass; Cauchy's formula (7.7, 7.4–7.6); the identity theorem on a connected domain (the
several-variable "limit-point" form is false and is not used); uniqueness for a holomorphic ODE.

## 8. Holomorphy and the `C^k` bounds

The quotient `u = U/(p^6 xi^3)` is holomorphic on the fixed tube: `U` is `xi^3`-divisible so the
quotient is analytic (removable at `xi = 0` by the maximum principle on a fixed small disc about
zero, division elsewhere). Extracting the `xi^3` factor at constant cost and Cauchy on a fixed tube
of radius `r` give `|d^alpha u| <= alpha! C r^{-|alpha|}`, a `C^10` bound free of `p, d`; likewise
`F` gives a `C^11` bound on `f`. A `j`-derivative is `d` times a `t`-derivative, `d <= d0`, so
`(j,z)` derivatives are bounded free of `d`; and `U` is `lambda`-free because `-<Psi>` (§3) and the
mean defect (§4) are. **Hand join:** the removable-singularity extraction.

## 9. What is proved, the hand joins, and what U-A/CHG feed

* **Proved here by hand and chemlean:** Lemmas 1.1–1.2, Corollary 1.3 (the derived tensor and its
  weights); Lemmas 2.1–2.5, Theorem 2.6 (the class `W_3` and the pivot — the U-A/CHG half of
  obligation (1)); Theorems
  3.1–3.3, Corollary 3.4 (base, leading mean, the **corrected** eccentric correction); Lemmas
  4.1–4.3, Corollary 4.4 (U-A); Lemmas 5.1–5.2 (chart powers and EXP-DEF); Lemma 6.1 and the CHG
  table; section 7 in full (the analytic majorant, formerly `TUBE`); section 8 (the `C^k` bounds).
* **Named `sorry`: none.** `--sorries` lists nothing.
* **Read joins still open (load-bearing, not proved here):** the §7.1 inner energy band and
  eccentricity (`|E_i+1/2| = O(p)`, `|b| = O(p^2)`, note 185 s.2 via note 89 (3)); they place the
  state in `K`. The d-explicit h14 forms are used only in §3 under `kappa1 p^4 <= d`.
* **Hand joins that no program checks** (proved by hand above): multipole cancellation and inner-orbit
  mean of 3.1; eccentric coefficient of 3.3; leading-mean-defect and geometric summation of 4.2–4.3;
  chart `p`-powers of 5.1; halving arithmetic/exponential bound of 5.2; composite/geometric dominance
  of 6.1; the whole of §7; Cauchy extraction of §8.
* **What it feeds.** `U, F` give the slow field `C^9` through `W=0`, `p,d`-free (N185-3 SLOW); the
  divided energy root never divides by `W0` (N185-4); `D^k(1/W_f)=O(1/W_f)` gives the centred `C^8`
  twist and return time, constants free of `p,d` for `0<d<=d0`; and the physical-vs-chart term
  `rho(B-B_phys)/p^6 = O(p^3)` uses CHG's `d(zeta),d(xi)`. The differentiated error `O(p^4+p^2 d)`
  (centred) vs `O(p^4/d)` (physical) is settled as a chart dichotomy in
  [centred-return-integral](h4-k3-twist-centred-return-integral.md) and
  [chart-split](r3-k3-twist-chart-split.md); this leaf does not differentiate the singular return integral.

**Scope.** This leaf proves the two joins U-A and CHG of note 185 (1), (2); it supplies, but does not
settle, k3 obligation (1) (see Theorem 2.6). It does not re-base the parents on the centred chart and
makes no claim about a specific real orbit.

## 10. Checks run

    uv run chemlean three_bodies/leaves/h4-k3-twist-umean-chg-table.chem.py
    -> ok (46 theorems; resting 11 on assumptions).  No theorem failed.
    uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-umean-chg-table.chem.py
    -> ok (46 theorems; resting 11 on assumptions); no `sorry` is listed.
    uv run ruff check ...        -> All checks passed!
    uv run ruff format --check ... -> 1 file already formatted

The `11 on assumptions` are genuine hypotheses (`x^2=1`, `l^2=1-c_s^2`, `iR=p^2 xi`; `A chi=0`; band
bounds `0<p,xi<=1` or `0<p<=1`; `d^2<=1`; the field bounds of
`the_primitive_field_bound_survives_the_product_term`), not unproven steps. The program checks
scalar/polynomial identities only; the ODE/complex analysis is the §7 hand proof and §9 hand joins.
Machine-checked here: the tensor rows derived from the canonical pair; `K_2=9 != 0` (sample); the
eccentric order; `b=O(p^3)`, `d_seed=O(p^6)`, `mu=O(p^3)`; and the §7 scalar corroborations. No full
test suite, no `general_theorem --sorries`, no float, no paper; only the two owned files written.
