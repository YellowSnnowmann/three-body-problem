# r2-g8-o-n39-explicit-const: an explicit constant for note 39 estimate 1

Serves `r2-g8-o` (node O3). Kind: new-math. Status: **proved-conditional** (adversarial review: scalar steps rechecked by hand; a8 arithmetic and S-condition constants repaired; Kepler constants, confinement, C^1 at beta=0 still unshown).
The assembly of the constant C and the whole outer-body argument are shown with explicit
inequalities. They rest on eight named `sorry`s (section 8). The largest is a finite statement about
the unforced Kepler flow. None is an O() statement.

## Joins made by reading, and sources

- **Read:** `notes/38-b-critical-time.md` sections 1 to 4 (the ascent, estimates (1) to (3)),
  `notes/39-b-reentry.md` sections 1 to 2, `notes/142-b-safe-matches.md` lines 1 to 90,
  `leaves/o4-derivative-or-sign-test-checkable.md` sections 1 to 3 and 7,
  `leaves/r2-g8-o-lam-boxes.md` sections 0 and 1 (the sibling that consumes C),
  `leaves/s1-tidal-force-and-potential-bounds-general.md` sections 1 to 4. No paper used.
- **Not read:** note 38 sections 5 and 6 (time to turn; not needed). Notes 92, 143.
- **Hand joins, no program checks them:**
  - J1. The tidal derivative bounds of section 2 follow from the norms of `DF` and `D^2F` proved by hand in
    the s1 leaf, section 2, by the parallelogram law (shown below).
  - J2. The leg a priori bounds (section 4) are a continuity argument. Named `sorry`.
  - J3. Kepler-flow derivative constants on a compact set (section 6). Named `sorry`.
  - J4. The inner pair stays in that compact set on the whole leg. Named `sorry`.
  - J5. `beta` is C^1 across `beta = 0` (note 38 section 4). Named `sorry`.
  - J6. Gronwall comparison for a 2x2 system; `int sqrt(s/(1-s)) = pi/2`. Textbook, named `sorry`s.
  - J7. The energy identity with the exact potential `Psi*`; time reversal for the incoming leg. Named `sorry`s.
- The program `r2-g8-o-n39-explicit-const.totum.py` checks scalar steps only (exponents, the barrier
  inequality, I_j, Gronwall numbers, closure of bootstraps, the final sum). It runs clean. `--sorries`
  lists the eight named `sorry`s above. No float run is used anywhere.
- The constants below are **explicit but astronomically pessimistic** (`2^171` appears). They prove that C
  is a computable rational. They are not usable numbers. See section 9.

## 0. What the statement needs, and what was ill-posed

1. **The norm must be pinned.** Note 39 measures `d(beta)` in a chart `(E, x, w, theta)` built from a
   transversal disk "after shrinking". That chart has no explicit constants. This leaf uses a **named
   explicit norm** on the tangent space of the section (section 1). A given chart is then handled by a
   Jacobian bound, as the sibling leaf `r2-g8-o-lam-boxes` already requires (its H-chart).
2. **C depends on the masses and on G**, not only on `(E, L, d)`. The notes fix them. So
   `C = C(masses; E, L, d)`. `L` enters only through `b_hi`, `E` through `rho_q`, `d` through the
   Kepler set (section 6).
3. **A band in x is needed**: `1 <= x <= 3/2`. Note 38 assumes `1 <= x <= 2`. On a state that returns
   (`beta > 0`) one has `x^2/2 < 1` up to a tiny term, so `3/2` holds. The lower bound `x >= 1` is used
   by the first-contact step (section 5).
4. **`beta` at an edge state (`beta = 0`) is a limit.** The ascent has no finite turn there. The
   estimate is proved at states with `beta > 0` with a constant that does not depend on the turn
   radius M. At `beta = 0` it is the limit, by J5 (section 7).
5. **The rate.** The statement asks for `C S^(-1/2)`. That is what is proved. Note 38 (1) claims
   `S^(-2)` for `F` in C^1 using a cancellation. It is not used and not claimed here.
6. **"Preceding leg"** (incoming section) is the outgoing leg of the time-reversed flow. Same constants
   (named `sorry`, `time_reversal_of_the_leg`).

## 1. Setting, units, norm

Units: `G * m_tot = 1`. Masses `m1, m2, m3`, `mu = m3`, `kappa = m1 + m2 = 1 - mu`,
`l1 = m2/kappa`, `l2 = m1/kappa`, `n = m1 m2/kappa`, `f = mu kappa`. Inner relative state
`y = (q, u)`, `q = x2 - x1`. Outer `Y = x3 - c`, `V = Y'`. Scaled variables on a leg:

    Y = S xi,    V = zeta / sqrt(S),    t = S^(3/2) tau,    r = |xi|,    p = dr/dtau,    h = xi ^ zeta.

With `F(z) = z/|z|^3` and `W_3 = Y'' + Y/R^3 = -[ l2 (F(Y+l1 q) - F(Y)) + l1 (F(Y-l2 q) - F(Y)) ]`
(s1 leaf section 1) the equations are

    xi' = zeta,      zeta' = -xi/r^3 + W,      W = S^2 W_3(q, S xi),
    q'' = -kappa q/|q|^3 + T(q, Y),            T = mu [ F(Y - l2 q) - F(Y + l1 q) ].

`B = |zeta|^2/2 - 1/r` satisfies `B' = zeta . W`. `h' = xi ^ W` (the Kepler part drops out).
`p' = -g/r^2` with `g = 1 - |h|^2/r - r xi.W` (checked in the program).

**Section state** at `R = S`: `xi = N` (unit), `zeta = x N + zeta_perp`, `zeta_perp . N = 0`,
`b = sqrt(S) zeta_perp`, inner state `y`. A tangent vector `v` of the section has parts
`dN` (with `N . dN = 0`), `dx = N . dzeta + zeta . dN`, `dzeta_perp = dzeta - dx N - x dN`, `dy = (dq, du)`.

**Norm** (Euclidean, scaled like the chart of note 39: `x` is `sqrt(S)` times the radial speed and
`b` is `S` times the transverse speed):

    ||v||^2 = |dN|^2 + dx^2 + S |dzeta_perp|^2 + |dq|^2 + |du|^2.

The cotangent norm is the dual norm. We bound the covector `Lam := d(beta) + x dx` on all section
tangent vectors. Its restriction to the fixed-E subspace has a smaller dual norm, so the bound holds
there too. Note `d(1 - x^2/2) = -x dx`.

**Hypotheses (H).** Let `S >= S_*` (section 8). A state is *admitted* if:
- (H1) `1 <= x <= 3/2`, and the ascent has a finite turn (`beta > 0`);
- (H2) `|b| <= b_hi`, with `b_hi = (|L| + n s_hi)/f`. Here `|b| = |Y ^ V|` is the outer angular
  momentum and `s_hi` bounds the inner spin `|q ^ u|`. (read: `L = n s + f h`);
- (H3) for all times on the leg, `|q| <= rho_q` and `y(t)` lies in the Kepler set `K` of section 6. Here
  `rho_q = kappa/|I|_min`, and `|I|_min` comes from `E` (the energy band is `I = E/n + O(1/S)`);
- (H4) `S >= 2 rho_q` (so `R >= 2|q|`, the `theta = 1/2` case of the s1 leaf).

(H3) is where "all gaps `>= d`" and "no hit" enter: the pair gap is `|q| >= d` on the leg, so the osculating
pericentre is `>= d/2`. This is the named `sorry` `inner_leg_stays_in_the_kepler_set`.

## 2. Derivative bounds for W and T (new, from the s1 norms)

From s1 section 2: `|D^2F(z)[h,h]| <= 6|h|^2/|z|^4` and `||DF(z)|| = 2/|z|^3`. **Polarisation.** For a
symmetric bilinear vector map `B` with `|B(h,h)| <= c|h|^2`:
`B(h,k) = (B(h+k,h+k) - B(h-k,h-k))/4`, so `|B(h,k)| <= c(|h+k|^2 + |h-k|^2)/4 = c(|h|^2+|k|^2)/2 <= c`
for unit `h, k`. So `||D^2F(z)|| <= 6/|z|^4` as an operator norm. No third derivative is used.

On `|q| <= R/2`, every point `Y + s q` with `|s| <= 1` has `|.| >= R/2` (s1 section 3). Then:

    D_q W_3 = -l1 l2 [DF(Y + l1 q) - DF(Y - l2 q)],
        ||D_q W_3|| <= l1 l2 * 6 |q| * 16/R^4 <= 24 |q|/R^4.
    D_Y W_3 = -[ l2 (DF(Y + l1 q) - DF(Y)) + l1 (DF(Y - l2 q) - DF(Y)) ],
        ||D_Y W_3|| <= 2 l1 l2 * 6 |q| * 16/R^4 <= 48 |q|/R^4.
    |W_3| <= 12 |q|^2/R^4                                  (s1 item 3 with C3 <= 12 at theta = 1/2)
    ||D_q T|| <= 2 mu * 8/R^3 = 16 mu/R^3,     ||D_Y T|| <= 6 mu |q| * 16/R^4 = 96 mu |q|/R^4,
    |T| <= 16 mu |q|/R^3                                   (s1 item 1)
    |T| |dq| etc. for  Psi*:   |grad_Y Psi*| <= 48 mu |q|^2/R^4   (s1 item 5).

(The numbers `12, 24, 48, 16, 96` are checked in `tidal_constants_at_theta_one_half`.) In scaled variables, with
`R = S r` and `|q| <= rho_q`:

    |W|     <= 12 rho_q^2 S^-2 r^-4,
    ||D_q W||  <= 24 rho_q S^-2 r^-4,
    ||D_xi W|| <= 48 rho_q S^-1 r^-4         (W = S^2 W_3, D_xi = S D_Y, so S^3/S^4).

The dependence on `xi` of `W` costs only `S^-1` here, not the `S^-2` of note 38. That is enough for the
`S^(-1/2)` target and avoids the cancellation and any third derivative.

## 3. The exact formula for the covector

Let the ascent have a finite turn at `tau = T`, radius `M = r(T)`. Then `F = B(T)` and `beta = -F`.
Write the fixed-time variation `delta` along the flow, and `u = delta xi`, `w = delta zeta`.

    F = B_0 + int_0^T zeta . W dtau,       B_0 = |zeta_0|^2/2 - 1   (|xi_0| = 1).
    delta F = delta B_0 + int_0^T delta(zeta . W) dtau + (zeta . W)(T) delta T.

`delta T` is the variation of the turn time. It is defined by `p(T) = 0`, with `p' = -g/r^2 < 0`.
`delta(zeta . W) = w . W + zeta . (D_xi W u + D_q W dq)`.

**The first term.** `delta B_0 = zeta . dzeta`. Insert `dzeta = dx N + x dN + dzeta_perp`, and use
`N . dN = 0`, `N . dzeta_perp = -zeta_perp . dN` (from `zeta_perp . N = 0`). The `dN` terms cancel
(checked in `derivative_of_B0_cancels_the_direction_term`):

    delta B_0 = x dx + zeta_perp . dzeta_perp,
    |delta B_0 - x dx| <= (b_hi S^(-1/2)) (S^(-1/2) ||v||) = b_hi S^-1 ||v||.       (T5)

Since `Lam = -dF + x dx`, `|Lam(v)| <= T5 + T1 + T2 + T3 + T4` where (all with `||v|| <= 1`):

    T1 = int |w| |W| dtau,                 T2 = int |zeta| ||D_xi W|| |u| dtau,
    T3 = int |zeta| ||D_q W|| |dq| dtau,   T4 = |zeta(T) . W(T)| |delta T|.

## 4. The leg a priori bounds (Lemma A; named `sorry`, argued here)

Let `h_hi = (b_hi + 1) S^(-1/2)` and `gamma = h_hi^2 + 12 rho_q^2 S^-2`. Condition (S-g):
`gamma <= 1/25` and `12 rho_q^2 I_3 <= S^(3/2)`, with `I_j` below. On `[0, T]`, for an admitted state:

- (a1) `r >= 1`, `p > 0`, `r` increases. `|h| <= h_hi`.
- (a2) `|g - 1| <= gamma <= 1/25`. Because `|h|^2/r <= h_hi^2` and `|r xi.W| <= r^2 |W| <= 12 rho_q^2 S^-2 r^-2`.
- (a3) `p^2/2 = int_r^M g(s)/s^2 ds` (integrate `d(p^2/2) = -g dr/r^2` from `r` to the turn). So
  `2(1-gamma)(1/r - 1/M) <= p^2 <= 2(1+gamma)(1/r - 1/M)`.
- (a4) `|zeta|^2 = p^2 + |h|^2/r^2 <= (9/4)/r`, so `|zeta| <= c_zeta r^(-1/2)`, `c_zeta = 3/2`.
- (a5) for `r <= M/16`: `r p^2 >= 2 (24/25)(15/16) = 9/5` (checked, equality), and
  `dtau = dr/p <= (3/4) r^(1/2) dr` (checked: `(3/4)^2 >= 5/9`).
- (a6) for `M/16 <= r <= M` (the whole leg if `M < 16`): `int dr/p <= (6/5) M^(3/2)`. This uses (a3), the
  substitution `r = M s`, and `int_0^1 sqrt(s/(1-s)) ds = pi/2`. Squared:
  `(pi^2/8)(25/24) <= 36/25` (checked with `pi <= 63/20`).
- (a7) **Integrals.** For `j > 3/2`: `int_0^T r^-j dtau <= I_j := (3/4)/(j - 3/2) + (6/5) 16^j`.
  First region: `(3/4) int_1^inf r^(1/2-j) dr`. Second: `(M/16)^-j (6/5) M^(3/2) <= (6/5) 16^j` for `M >= 1`.
  If `M < 16` the whole leg has duration `<= (6/5) 64 <= (6/5) 16^j`. Values (checked):
  `I_3 = 1/2 + (6/5) 4096`, `I_(13/4) = 3/7 + (6/5) 8192`, `I_(9/4) = 1 + (6/5) 512`, `I_(7/4) = 3 + (6/5) 128`.
- (a8) **Duration to radius r**: `tau(r) <= 77 r^(3/2)` (first region `<= r^(3/2)/2`; second: `tau(r)` is at
  most the whole leg, `<= (6/5) M^(3/2) <= (6/5) 64 r^(3/2) = 76.8 r^(3/2)` since `M <= 16 r`; the earlier
  sum `(1/2)(M/16)^(3/2) + (6/5) M^(3/2)` would give 77.3 and is not used). Not checked by the program.
- (a9) `h` closes: `|h(tau)| <= |h_0| + int r |W| <= b_hi S^(-1/2) + 12 rho_q^2 S^-2 I_3 <= h_hi`.

The circle (a2) uses `h_hi`, (a9) uses `I_3`, which uses (a2). It closes by continuity in the end time
of the leg. The strict slack is in (a9). This is the one `sorry` `leg_a_priori_bounds_by_continuity`.

## 5. The outer Jacobi bounds (Lemma V-out; shown, given the inner bound)

**Assumption (V-in).** For `||v|| <= 1`, along the leg, `|dq(t)| <= K_y (1 + t)` with `t = S^(3/2) tau`.
Section 6 gives `K_y`. By (a8), `1 + t <= 78 S^(3/2) r^(3/2)`, so

    |dq| <= 78 K_y S^(3/2) r^(3/2),    ||D_q W|| |dq| <= f_0 r^(-5/2),    f_0 := 1872 rho_q K_y S^(-1/2).

Condition (S-f): `f_0 <= 1`. The linearised outer equation is `u' = w`,
`w' = -D(xi/r^3) u + D_xi W u + D_q W dq`, with `||D(xi/r^3)|| = 2/r^3` (eigenvalues `1,1,-2` over `r^3`).
Condition (S-d): `48 rho_q S^-1 <= 1/20`, so `||D_xi W|| <= 0.05 r^-3`. Hence

    |w'| <= 2.05 r^-3 |u| + f_0 r^(-5/2).                                         (J)

**Initial data.** `|u_0| = |dN| <= 1`. `|w_0| <= |dx| + x|dN| + |dzeta_perp| <= 1 + 3/2 + 1 = 7/2`.

**Region I** (`r <= M/16`). Barrier `phi = r^k`, `k = 9/4`. Then `phi'' = r^(k-3)[k(k-1) r p^2 - k g]`.
With `r p^2 >= 9/5` and `g <= 26/25`:
`k(k-1)(9/5) - k (26/25) = 2178/800`, minus `2.05` is `538/800 = 0.6725`, and `2 * 0.6725 = 1.345 > 1 >= f_0`
(checked in `barrier_inequality_at_nine_quarters`). So with `A = 2`, `A phi'' > 2.05 r^-3 A phi + f_0 r^(-5/2)`
because `r^(-5/2) <= r^(-3/4)`.

*First contact.* Suppose `|u| = A phi` first at `tau*`. Since `u = u_0 + w_0 tau + int (tau - s) w'(s) ds`,
`|u(tau*)| <= |u_0| + |w_0| tau* + int (tau* - s) (2.05 r^-3 A phi + f_0 r^(-5/2)) ds
 < A phi(0) + A phi'(0) tau* + int (tau* - s) A phi'' ds = A phi(tau*)`.
This uses `|u_0| <= 1 <= 2 = A phi(0)` and `|w_0| = 7/2 <= 9/2 = A (9/4) x` for `x >= 1`. Contradiction. So

    |u| <= 2 r^(9/4)   on region I.

For `w`: `|w| <= 7/2 + int (2.05 r^-3 * 2 r^(9/4) + f_0 r^(-5/2)) dtau`. By (a5),
`int r^(-3/4) dtau <= r^(3/4) - 1` and `int r^(-5/2) dtau <= 3/4`. So
`|w| <= 7/2 + 4.1 (r^(3/4) - 1) + 3/4 <= 5 r^(3/4)` (checked, `first_region_zeta_bound`).

**Region II** (`M/16 <= r <= M`). Put `ubar = |u|/M^(9/4)`, `wbar = |w|/M^(3/4)`, `s = tau/M^(3/2)`. Then
`ubar' <= wbar` and `wbar' <= a ubar + c` with `a = 2.05 * 16^3 = 41984/5 <= 8400`, `c = 1024 f_0 <= 1024`
(use `(M/r)^3 <= 4096` and `r >= M/16`). Starting values: `ubar_1 <= 1`, `wbar_1 <= 7/2` (from the start of
the leg if `M < 16`, or from region I: `2/512` and `5/8`). Duration `s <= 6/5` by (a6). With `omega = 92`
(`92^2 = 8464 >= 8400`), the comparison solution gives

    ubar <= e^(omega s) (1 + 7/(2*92) + 1024/8400),    wbar <= e^(omega s) (92 + 7/2 + 1024/92).

`omega s <= 552/5 = 110.4 <= 111`, and `e^111 <= 2^161` (`111 * 1.4427 < 161`). Then `M^(9/4) <= 512 r^(9/4)`
and `M^(3/4) <= 8 r^(3/4)` since `M <= 16 r`. The checked numbers: `512 (1 + 7/184 + 1024/8400) <= 1024` and
`8 (92 + 7/2 + 1024/92) <= 1024`. So on the whole leg

    |u| <= K_xi r^(9/4),   |w| <= K_zeta r^(3/4),   K_xi = K_zeta = 2^171.

(`gronwall_comparison_two_by_two` is the named `sorry` for the comparison principle.)

## 6. The inner bound (Lemma V-in; reduced to Kepler constants)

**Kepler data (named `sorry` `kepler_flow_derivative_constants`).** Let `Phi(theta, y)` be the unforced
Kepler flow of the pair through a fraction `theta` of its period (period `1/omega(I)`). It is one-periodic in
`theta`. On the compact set `K = { y : I(y) in [I_lo, I_hi] with I_hi < 0, |q| >= d/2 on the orbit }` take
`kappa_0 >= ||D_y Phi||`, `kappa_1 >= |d_theta Phi|`, `kappa_2 >= ||D_y^2 Phi||`, `kappa_3 >= ||d_theta D_y Phi||`,
`omega_1 >= |omega'(I)|`. These are finite, explicit sup bounds of a smooth map on a compact set. Not shown here.

**Exact variation of constants.** Put `U = (0, T)`, `Theta(t) = int_0^t omega(I(y(s))) ds`. Then
`P(theta, t) = Phi(theta, y(t))` solves `(d_t - omega d_theta) P = D_y Phi(theta, y) U` because
`D_y Phi H = omega d_theta Phi` (commutation of `Phi` with the Kepler flow). Along the characteristic through
`(0, t)`:

    y(t) = Phi(Theta(t), y_0) + int_0^t D_y Phi(Theta(t) - Theta(s), y(s)) U(s) ds.

Vary it. With `delta Theta(t) = int_0^t omega'(I) delta I ds`:

    |dy(t)| <= kappa_0 + kappa_1 |dTheta(t)| + int [ kappa_3 |U| |dTheta(t) - dTheta(s)| + kappa_2 |dy||U| + kappa_0 |dU| ] ds.

**Energy.** (J7, named `sorry`.) `E = n (I - Psi*) + f B_phys`, so with `E` constant along the leg and `B = S B_phys`,

    dI(tau) = dI_0 - (f/(n S)) (dB(tau) - dB_0) + dPsi*(tau) - dPsi*(0).

`|dI_0| <= iota := u_hi + kappa/d^2` (`I = |u|^2/2 - kappa/|q|`, `|q| >= d`). By section 3 and the bounds T1 to T3,
`|dB(tau) - dB_0| <= Sigma := 12 rho_q^2 K_zeta I_(13/4) S^-2 + 72 rho_q K_xi I_(9/4) S^-1 + 2808 rho_q K_y I_3 S^(-1/2)`
(with the `K` of section 5; the three terms are T1, T2, T3 divided by nothing: they are the same integrals).
Also `|dPsi*| <= 1248 mu rho_q K_y S^(-3/2) + 48 mu rho_q^2 K_xi S^-3` (from `|T||dq|` and `|grad_Y Psi*||dY|`, `dY = S u`).
Condition (S-I): `(f/(nS)) Sigma + 2 (those) <= 1`. Then `|dI| <= iota + 1 =: dI_hi` and
`|dTheta(t)| <= omega_1 dI_hi t`.

**Perturbation sizes.** `|U| <= 16 mu rho_q S^-3 r^-3`, so `int |U| ds <= 16 mu rho_q I_3 S^(-3/2)`.
`|dU| <= 16 mu S^-3 r^-3 |dq| + 96 mu rho_q K_xi S^-3 r^(-7/4)`, so
`int |dU| ds <= 16 mu I_3 S^(-3/2) Y (1+t) + 96 mu rho_q K_xi I_(7/4) S^(-3/2)`, with `Y = sup_(s<=t) |dy(s)|/(1+s)`.
Using `|dy(s)| <= Y (1+s) <= Y (1+t)` for `s <= t` (no logarithm appears), divide by `1 + t`:

    Y <= kappa_0 + kappa_1 omega_1 dI_hi + kappa_3 omega_1 dI_hi 16 mu rho_q I_3 S^(-3/2)
         + 16 mu I_3 (kappa_2 rho_q + kappa_0) S^(-3/2) Y + 96 kappa_0 mu rho_q K_xi I_(7/4) S^(-3/2).

Condition (S-y): `16 mu I_3 (kappa_2 rho_q + kappa_0) S^(-3/2) <= 1/2`, `16 mu rho_q I_3 S^(-3/2) <= 1`,
`96 mu rho_q K_xi I_(7/4) S^(-3/2) <= 1`. By `energy_bootstrap_closes` (`Y <= a + bY`, `b <= 1/2` gives `Y <= 2a`):

    Y <= K_y := 2 [ 2 kappa_0 + omega_1 (iota + 1) (kappa_1 + kappa_3) ].

**Continuity.** Assume the three bounds with constants `(2^172, 2^172, 2 K_y)` up to some time. Sections 4 to 6
give them with `(2^171, 2^171, K_y)`, strictly smaller. At `tau = 0` they hold (`|dy_0| <= 1`). So they hold
on the whole leg. The S-conditions use only the assumed constants, so they are conditions on `S` alone.

## 7. The turn term and the assembly

**T4.** At the turn `p = 0`, so `dp = (u . zeta + xi . w)/r` and `|dp| <= K_xi M^(9/4) (h_hi/M)/M + K_zeta M^(3/4)
<= (K_zeta + K_xi h_hi) M^(3/4)`, using `|zeta(T)| = |h|/M`. Also `dT = r^2 dp/g`, `g >= 24/25`, so
`|dT| <= (25/24) M^2 |dp|`. With `|W(T)| <= 12 rho_q^2 S^-2 M^-4`:

    T4 <= 12 * (25/24) rho_q^2 S^-2 h_hi (K_zeta + K_xi h_hi) M^(-9/4) <= (25/2) rho_q^2 S^-2 h_hi (K_zeta + K_xi h_hi)

(power of `M`: `-1 - 4 + 2 + 3/4 = -9/4`, checked).

**T1 to T3** (section 3, integrals by (a7), exponents checked in `exponents_of_the_five_terms`):

    T1 <= K_zeta * 12 rho_q^2 S^-2 I_(13/4),
    T2 <= (3/2) * 48 rho_q S^-1 K_xi I_(9/4) = 72 rho_q K_xi I_(9/4) S^-1,
    T3 <= (3/2) * 24 rho_q S^-2 * 78 K_y S^(3/2) I_3 = 2808 rho_q K_y I_3 S^(-1/2).

**Theorem N (conditional).** Fix the masses, `E`, `L`, `d`. Let `rho_q, b_hi, iota, kappa_0..kappa_3, omega_1` be as above,
`K_xi = K_zeta = 2^171`, `K_y = 2[2 kappa_0 + omega_1(iota+1)(kappa_1+kappa_3)]`,
`I_3 = 1/2 + (6/5) 4096`, `I_(13/4) = 3/7 + (6/5) 8192`, `I_(9/4) = 1 + (6/5) 512`. Put

    C(E, L, d) := b_hi + 12 rho_q^2 K_zeta I_(13/4) + 72 rho_q K_xi I_(9/4) + 2808 rho_q K_y I_3
                  + (25/2) rho_q^2 (b_hi + 1) (K_zeta + K_xi (b_hi + 1)).

Take `S >= S_*`, the least `S` satisfying (H4), (S-g), (S-f), (S-d), (S-I), (S-y) (explicit inequalities in
the data above; the list is closed under `S -> larger`). Then for every admitted section state with
`beta > 0`, and every `v` with `||v|| <= 1`:

    | d(beta)(v) - d(1 - x^2/2)(v) | <= C S^(-1/2).

*Proof.* `Lam = -dF + x dx`, so `|Lam(v)| <= T5 + T1 + T2 + T3 + T4`. With `y = S^(-1/2) <= 1`:
`T5 <= b_hi y^2`, `T1 <= A1 y^4`, `T2 <= A2 y^2`, `T3 <= A3 y`, `T4 <= A4 y^5` (using `h_hi <= (b_hi+1)`),
and the sum is at most `(sum A) y` (checked in `the_five_terms_sum_to_C_over_root_S`). The `A`'s are the
coefficients in the five displays. Their sum is `C`. QED, given the named `sorry`s.

**At `beta = 0`** (edge states, the case O4 needs). Let `x_0` have `beta = 0`, and admissible after
enlarging the band slightly. By J5, `beta` is C^1 near `x_0`, and its covector is within `C S^(-1/2)` of `-x dx`, which is nonzero (`x >= 1`), so states with `beta > 0` accumulate at `x_0` inside the admitted box. The constant above does
not depend on `M`. The two covectors `d beta` and `x dx` are continuous. So the bound passes to the limit.

## 8. The `sorry`s, and the S-conditions

Named `sorry`s in the program (all listed by `--sorries`, none replaced by cases):

1. `leg_a_priori_bounds_by_continuity` (section 4). Hand. Closes for `S` large.
2. `kepler_flow_derivative_constants` (section 6). A finite sup statement on a compact set. The main
   open computation. Any computable constants (even from a validated numerical bound) work.
3. `inner_leg_stays_in_the_kepler_set` (H3). Includes why gaps `>= d` on a leg of many periods give
   osculating pericentre `>= d/2`.
4. `beta_is_C1_across_zero` (note 38 section 4).
5. `gronwall_comparison_two_by_two`, `beta_integral_is_half_pi`. Textbook.
6. `energy_identity_with_psi_star`. `Psi*(q,Y) = int_0^1 T(tq,Y).q dt`, `grad_q Psi* = T` (s1 item 6),
   and `E = n(I - Psi*) + f B_phys` from the split potential (checked by hand: `grad_q` of the interaction is `-n T`).
7. `time_reversal_of_the_leg`.

The S-conditions: (H4) `S >= 2 rho_q`; (S-g) `h_hi^2 + 12 rho_q^2 S^-2 <= 1/25` and
`12 rho_q^2 I_3 <= S^(3/2)`; (S-d) `S >= 960 rho_q`; (S-f) `1872 rho_q K_y S^(-1/2) <= 1`;
(S-I) and (S-y) as in section 6. Review note: the continuity argument of section 6 assumes the constants `(2^172, 2^172, 2 K_y)`, so
(S-g), (S-f), (S-d), (S-I), (S-y) must be evaluated with `K_xi = K_zeta = 2^172` and `2 K_y` in place of
`2^171` and `K_y`; the final `C` keeps `2^171` and `K_y`. The data `u_hi` (take `sqrt(2 kappa/d)`, from
`I < 0`, `|q| >= d`), `s_hi` (`<= rho_q u_hi`), `I_lo`, `I_hi` are not fixed in the text. All are monotone in `S`. So `S_*` is a computable rational.

## 9. What this does and does not give

- **Shown:** an explicit `C` as a closed formula in finitely many named data, with every step an explicit
  inequality, **given** eight named `sorry`s. The mechanism is: write `F = B_0 + int zeta.W`, bound the three
  Jacobi quantities (outer by a barrier plus a Gronwall step, inner by an exact variation-of-constants formula
  for the Kepler flow), and integrate the explicit tails.
- **Not shown:** the Kepler constants (J3), the inner confinement (J4), the continuity closures written as
  prose, C^1 at `beta = 0` (J5).
- **The constant is a witness of computability only.** `K_xi = 2^171` comes from a crude Gronwall step on
  `M/16 <= r <= M` with the worst-case coefficient. A variable-coefficient comparison on that region
  (the exponent `int sqrt(a(s)) ds` is about `4.3`, not `110`) would cut it to roughly `e^11`. It is not
  done. Even so `S_*` is astronomically large, so O4 cannot be run with this C. It needs a sharper
  validated bound. The point of this leaf is only that the single non-finite input of O4 is a computable
  rational once the Kepler constants are fixed.
- **Rate.** `S^(-1/2)` only. The `S^-2` of note 38 (1) needs the cancellation of note 38 section 4. Not used.
- **Interface to `r2-g8-o-lam-boxes`.** Its hypothesis H-C asks for a Euclidean bound in chart coordinates.
  Convert with a bound on the Jacobian of the chart map from this norm. That is its H-chart and is not
  supplied here.

## 10. Smaller statements left

1. Kepler constants `kappa_0..kappa_3, omega_1` on `K`, as explicit functions of `(kappa, I_lo, I_hi, d/2)`.
2. Inner confinement (H3) with explicit `rho_q` and the pericentre floor.
3. Leg a priori bounds written as an explicit continuity argument (section 4), with `S_*` computed.
4. A variable-coefficient Gronwall for region II to remove the `2^171`.
5. The chart Jacobian of `r2-g8-o-lam-boxes` (H-chart).
