# b4-o-oscillatory-b2-explicit-const-chart: exact tail integrals, a sharp periodic-integral Kepler exponent, and the obstruction to a usable `C`

Serves node **O3** of `LEAF_B.md`. Kind: sharpening plus construction plus obstruction. Status:
**proved-conditional**.

The lemma asks for two objects:

1. an **explicit finite `C`** in the note-39 estimate 1, in a well-posed norm with the mass
   dependence written out, **small enough to be usable in interval arithmetic** — the sibling
   `r2-g8-o-n39-explicit-const` produces a computable but astronomically large one (`~2^171`);
2. an **explicit transverse-disk chart** with `gamma`, `chi` interval-evaluable and a Jacobian
   factor `kappa`.

The previous attempt on this leaf replaced the region-II constant-coefficient Gronwall (`2^171`) by
a variable-coefficient comparison and sketched the chart. The checked value of that comparison is
`K_xi <= 2^26`, `K_zeta <= 2^21` (`cycle-n39` section 3, reused by `b3`); the draft's `2^11` is not
reproducible from this route and is dropped. **This pass does not repeat that reduction.** It adds
two new exact sharpenings and one precise obstruction:

* **(N1) the region-II tail integrals, exact closed form.** The sibling bounds `int_0^T r^{-j} dtau`
  by `I_j = (3/4)/(j-3/2) + (6/5) 16^j`; the second term is the region-II worst case
  `max(r^{-j}) x duration` and is huge (`I_3 = 4915.5`). The exact integral replaces `16^j` by an
  `O(1)` closed form: for `j = 3` it is exactly `12 sqrt15`, and the four constants used drop from
  `4096, 512, 8192, 128` to `< 47, < 18, < 138, < 8`.
* **(N2) the Kepler constant `kappa_0`, sharp periodic-integral exponent.** The sibling and
  `b4-o-oscillatory-b3-n39-steps` bound `||D_y Phi||` by a field-Gronwall with exponent
  `||DF|| P = 1609`, giving `10^700`. The correct periodic integral of the linearised field is
  `2 kappa int_0^P dt/r^3 = 4 pi kappa^2/ell^3`, giving exponent `< 205` and `kappa_0 < 10^90`.
* **(N3) the obstruction.** Even `10^90` is not usable. `kappa_0` is a sup of a smooth function on a
  compact set; its true value is bounded by an explicit rational, but chemlean has no numerics to
  take the sup, and every chemlean-expressible route is exponential. A usable `C` is exactly one
  validated-numerics computation (the `b1` substrate), outside the pure-scalar framework. This is
  named.

Nothing here weakens a hypothesis, widens a bound, or drops a case. The chart is constructed with
`kappa` finite and interval-evaluable, `kappa` reducing to the same Kepler constants `C` rests on.

## Joins made by reading, and sources

- **Read in full:** `leaves/r2-g8-o-n39-explicit-const.md` and `.chem.py`; `notes/39-b-reentry.md`
  (sections 1–6); `leaves/b4-o-oscillatory-b3-n39-steps.md`; `leaves/b4-o-oscillatory-cycle-n39.md`;
  `leaves/r2-g8-o-lam-boxes.md` (sections 0–2, the consumer of `C`); `leaves/o4-derivative-or-sign-test-checkable.md`
  (sections 1–3); `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`; chemlean `docs/specs/language.md`.
- **Read in part:** `notes/38-b-critical-time.md` (sections 1–4) — the `C^1`-at-`beta=0` step (S4);
  `s1-tidal-force-and-potential-bounds-general.md` (sections 1, 2, 5).
- **Not read:** `notes/142`, `notes/143` — cited only. No external paper was used. The classical
  Kepler period integral of `J-Kepler-integral` is **quoted from memory, not read** (a standard table
  entry); nothing else rests on any book.
- **Hand joins, no program checks them.** `J1` the scalar reduction of the outer linearised system
  (sibling n39 section 5, read); `J2` the two-by-two comparison (now a chemlean theorem, see `b3`);
  `J3` the Kepler profile `p^2/2 = int_r^M g/s^2 ds` and the duration bound (leg a priori bounds);
  `J4` the inner confinement (S3); `J-Kepler-integral`, `J-linearised-field`, `J-element-identity`,
  `J-obs` below.
- A float run is evidence, not proof. This leaf runs none: every number in the program is an exact
  fraction, an integer, or a bounded `sqrt`/`exp`/`pi`.

## 1. What is carried from the previous attempt, and from the siblings

* **The norm (well-posed, explicit mass dependence).** On a section tangent vector
  `v = (dN, dx, dzeta_perp, dq, du)` the previous attempt's
  `||v||_star^2 = |dN|^2 + dx^2 + S |dzeta_perp|^2 + n |dq|^2 + n^{-1} |du|^2` is positive
  definite, real-analytic in the masses, and equivalent to the sibling's unweighted norm with
  constants `min(n,1/n) <= ||v||_star^2/||v||_sib^2 <= max(n,1/n)`. Carried unchanged.
* **The region-II comparison.** The constant-coefficient exponent `omega s = 110.4` (`2^171`) is
  replaced by the variable-coefficient `int sqrt(a) ds < 4.42`, giving `K_xi <= 2^26`,
  `K_zeta <= 2^21` (`cycle-n39` section 3); `b4-o-oscillatory-b3-n39-steps` proves the same
  comparison by chemlean's own `gronwall` rule on the actual system. Carried:
  `K_xi <= 2^26`, `K_zeta <= 2^21`. (The draft's `2^11` is not reproducible from this route: the
  assembly gives `512 * (18562/25) * e^{4.42} < 2^26`, and no smaller factor is available.)
* **The eight note-39 steps.** (S5) is closed by `b3`; (S1)'s `h`-circle is broken by
  angular-momentum conservation; (S2) is closed modulo the definitional join `J-E`, crudely, at
  `kappa_0 = 10^700`; (S6)–(S8) are named obstructions (no integration / flow rule in chemlean);
  (S3) and (S4) are genuine analysis gaps. This leaf **supersedes `b3`'s and `cycle-n39`'s crude
  `kappa_0` and region-II constants**; it keeps their step analysis.

The rest of this file is the new content.

## 2. (N1) The region-II tail integrals, exact closed form

Region II is `M/16 <= r <= M`; region I is `r <= M/16`. The sibling bounds each `int r^{-j} dtau` by
`I_j = (3/4)/(j-3/2) + (6/5) 16^j`: the first piece is region I, the second is region II
(`(M/16)^{-j} x (6/5) M^{3/2} = (6/5) 16^j M^{3/2-j} <= (6/5)16^j`, using `M >= 1`).

From the leg a priori bound (a3), `p^2 = 2 int_r^M g(s)/s^2 ds` with `1-gamma <= g <= 1+gamma`,
`gamma <= 1/25`, so `p >= sqrt(2(1-gamma)(1/r-1/M))`. Substituting `r = M u`, `u in [1/16,1]`:

    int_{M/16}^M r^{-j} dtau  =  int r^{-j} dr/p
      <=  (1/sqrt(2(1-gamma))) M^{3/2-j} int_{1/16}^1 u^{1/2-j}(1-u)^{-1/2} du
      =:  (1/sqrt(2(1-gamma))) M^{3/2-j} J_j.

The trig substitution `u = cos^2 t` (`du = -2 cos t sin t dt`, `cos t_0 = 1/4`) gives the exact
closed form

    J_j = 2 int_0^{t0} cos^{2-2j} t dt,     cos t0 = 1/4,  tan t0 = sqrt15.

* **`j = 3`.** `J_3 = 2 int_0^{t0} cos^{-4} t dt = 2[tan t + tan^3 t/3]_0^{t0} = 2(sqrt15 + 5 sqrt15)
  = 12 sqrt15` **exactly** (`< 47`).
* **`j = 9/4`.** `cos^{-5/2} <= cos^{-3}`, so `J_{9/4} <= 2[ (1/2)(sec t tan t + ln(sec t + tan t)) ]_{t0}
  = 4 sqrt15 + ln(4+sqrt15) < 4 sqrt15 + 21/10 < 18` (`ln(4+sqrt15) < ln 8 < 21/10`, as
  `sqrt15 < 4`).
* **`j = 13/4`.** `cos^{-9/2} <= cos^{-5}`, so
  `J_{13/4} <= 2[ (1/4) sec^3 t tan t + (3/8)(sec t tan t + ln(sec t + tan t)) ]_{t0}
  = 2[16 sqrt15 + (3/8)(4 sqrt15 + ln(4+sqrt15))] < 2[16 sqrt15 + (3/8)(4 sqrt15 + 21/10)] < 138`.
* **`j = 7/4`.** `cos^{-3/2} <= cos^{-2}`, so `J_{7/4} <= 2 tan t0 = 2 sqrt15 < 8`.

The mass factor is `1/sqrt(2(1-gamma)) <= 5/sqrt48 = 5/(4 sqrt3) < 0.722`. So the **sharpened tail
integrals** are

    I_j^* = (3/4)/(j-3/2) + (1/sqrt(2(1-gamma))) J_j:
    I_3^* < 35,   I_{9/4}^* < 15,   I_{13/4}^* < 101,   I_{7/4}^* < 9,

against the sibling's `4915.5, 615.4, 9830.8, 156.6` — factors `> 140, > 40, > 90, > 17`. All
checked in the program (`region_two_substitution_powers` … `the_sharpening_ratio_of_the_tail_constants`).
The remaining `sorry` inside `(a3)` is the leg a priori bound itself (`J3`).

## 3. (N2) The Kepler constant, sharp periodic-integral exponent

The inner bound of the sibling (its Lemma V-in) needs the derivative constants of the **unforced
Kepler flow** `Phi(theta, y)` on the compact set
`K = { I in [I_lo, I_hi], I_hi < 0, pericentre >= d/2 }`: `kappa_0 >= ||D_y Phi||`,
`kappa_1 >= |d_theta Phi|`, `kappa_2 >= ||D_y^2 Phi||`, `kappa_3 >= ||d_theta D_y Phi||`,
`omega_1 >= |omega'(I)|`. `b3` closed these with a **field-Gronwall**: `||D_y Phi|| <= e^{||DF|| P}`,
i.e. `e^{(22/7)512} = e^{11264/7} < 10^700`.

**The field integral, not its maximum.** The linearised Kepler field is `d_t D_y Phi = M(t) D_y Phi`
with `M = [[0, 1],[A, 0]]`, `A = D^2(-kappa q/|q|^3)`. The operator `I - 3 qhat qhat^T` has
eigenvalues `1, 1, -2`, so `||A(t)|| = 2 kappa / r(t)^3` and `||M(t)|| = max(1, ||A(t)||)
<= 1 + ||A(t)||`. Hence

    ||D_y Phi||  <=  exp( int_0^P ||M|| dt )  <=  exp( P + 2 kappa int_0^P dt/r^3 ),

and the **classical Kepler integral** (`J-Kepler-integral`: with `r = a(1-e cos E)`,
`dt = (1-e cos E)/n dE`, the substitution gives `(1/(n a^3)) int_0^{2pi} dE/(1-e cos E)^2 =
2 pi/(n a^3 (1-e^2)^{3/2})`) together with `ell^2 = kappa a (1-e^2)` (`J-element-identity`, so
`n a^3 (1-e^2)^{3/2} = ell^3/kappa`) gives the **exact** periodic integral

    int_0^P dt/r^3  =  2 pi kappa / ell^3,     so    2 kappa int_0^P dt/r^3 = 4 pi kappa^2/ell^3.

This replaces the maximum `L = 512` by the integral of the field over a period. On the instance
`kappa = 1/2, I in [-1,-1/2], d = 1/4`: the pericentre floor `a(1-e) >= d/2` gives
`ell^2 = kappa a (1-e)(1+e) >= kappa (d/2) = 1/16`, i.e. `ell >= 1/4`, so

    4 pi kappa^2 / ell^3  <=  4 pi (1/4) / (1/4)^3  =  64 pi,   and   P + 64 pi <= 22/7 + 64 pi < 205.

So **`kappa_0 < e^205 < 10^90`** (against `10^700`): the exponent drops from `11264/7 = 1609` to
`< 205`, a factor `> e^1404`. The companion constants sharpen similarly:
`kappa_1 = P sqrt(|u|^2 + (kappa/|q|^2)^2) <= (22/7) sqrt(8 + 32^2) = (22/7) sqrt(1032) < 101`
(`|u| < 2 sqrt(kappa/d) = 2 sqrt2`, so `|u|^2 < 8`; `kappa/|q|^2 <= kappa/(d/2)^2 = 32`); `kappa_3 = P ||M D_y Phi|| <= (22/7) 513 kappa_0 < 2 10^93`;
`omega_1 <= 9`. Hence the inner Jacobi constant

    K_y = 2[2 kappa_0 + omega_1 (iota+1)(kappa_1 + kappa_3)] < 2[2 10^90 + 9*11*(101 + 2 10^93)]
        < 4 10^95,

against `~2 10^705` with `b3`'s crude `kappa_0 = 10^700, kappa_3 = 10^703`. All checked
(`the_linearised_field_norm` … `the_sharpened_inner_constant_K_y`).

## 4. The sharpened constant `C^*`

Keeping the sibling's assembly with `K_xi <= 2^26, K_zeta <= 2^21` (carried from `cycle-n39`/`b3`):

    C^*(E,L,d) = b_hi + 12 rho_q^2 K_zeta I_{13/4}^* + 72 rho_q K_xi I_{9/4}^* + 2808 rho_q K_y I_3^*
                 + (25/2) rho_q^2 (b_hi+1)(K_zeta + K_xi (b_hi+1)),

with `b_hi = (|L| + n s_hi)/f`, `rho_q = kappa/|I|_min`, `iota = u_hi + kappa/d^2`. Every symbol is
now an explicit rational in the masses, `E, L, d`, and the Kepler constants of section 3. The
dominant term

    T3 = 2808 rho_q K_y I_3^*  <  2808 rho_q (4 10^95) (35)  <  4 10^100 rho_q

against the sibling's `~10^707 rho_q` — a drop of `~10^600`. The other terms are negligible:
`T2 = 72 rho_q K_xi I_{9/4}^* < 72 (2^26) 15 rho_q ~ 8 10^10 rho_q`. All checked
(`the_sharpened_C_dominant_term`, `the_C_sharpening_total`).

**Honest reading.** `C^* ~ 10^100 rho_q` is smaller than `10^707 rho_q` by `~10^600`, and it is now
dominated by the single number `kappa_0`, not by an accidental `2^171` nor by the region-II integrals.
It is **still not usable in interval arithmetic** — and section 6 shows why no chemlean-expressible
route can make it so.

## 5. The explicit transverse chart

The section `Sigma = {|Y| = S}` is 7-dimensional (planar, centre of mass removed). Use coordinates
`c = (E, x, z, phi, b, theta)`:

* **Outer position.** `N = (cos phi, sin phi)`, `Y = S N`, `phi in S^1`.
* **Outer velocity.** `zeta = sqrt(S) V = x N + b N^perp`, `N^perp = (-sin phi, cos phi)`; `x` is the
  radial speed (`p_0 = sigma x`, `sigma = +/-1`), `b` the transverse momentum. `(Y,V)` is recovered
  exactly and smoothly.
* **Inner disk.** `z` = the two inner orbital elements at fixed inner angular momentum — the
  eccentricity vector — plus the inner energy `I`; `theta in S^1` is the inner phase in turns.
* **Inner state.** `(q,u) = Phi_K(I, ell, theta)`, the unforced Kepler flow through a fraction
  `theta` of the period: `a_K = kappa/(2|I|)`, `e = sqrt(1 - 2|I| ell^2/kappa^2)`, the eccentric
  anomaly solves `E_ecc - e sin E_ecc = 2 pi theta`, and `q, u` are the standard explicit
  trigonometric expressions in `E_ecc`; smooth for `0 <= e < 1` and `I < 0`.
* **Energy.** `E = n (I - Psi*) + f B_phys` is the total energy; the root for `I` at fixed
  `(E, x, z, phi, b, theta)` is one interval-Newton contraction (note 39 section 2: `u = 1 - x^2/2`
  plus a `C^1` correction of derivative norm `< 1/2`).

**`gamma`:** `c mapsto` the state built from `(N, zeta, Phi_K)` with `I` the root above.
**`chi`:** the left inverse — read `phi`, `b`, `x = sqrt(S) V_rad`, `E`, and `(I, ell, theta)` from
the inner state by the inverse Kepler map. Both are smooth and interval-evaluable.

**`kappa`, the Jacobian factor.** In the weighted norm `||v||^2 = |dN|^2 + dx^2 + S|dzeta_perp|^2 +
|dq|^2 + |du|^2`, the outer partials have weighted norm `1, 1, <= 2` (`d_x gamma`, `d_b gamma`,
`d_phi gamma` with `|x| <= 3/2`), and the `(E, z, theta)` partials contribute the Kepler constants:

    kappa = sup_D ||d gamma||_*  <=  4 + kappa_0 + kappa_1 + kappa_2 + kappa_3 + omega_1.

So `kappa` is finite exactly when the section-3 constants are — one open input, shared with `C`
(the `H-chart` of `r2-g8-o-lam-boxes`). With section 3, `kappa` is dominated by `kappa_3 < 2 10^93`
and is interval-evaluable once `kappa_0..kappa_3, omega_1` are. **Completeness at fixed `S` is not
claimed** and is impossible (the `r2-g8-o-lam-boxes` section-0 point 3: at fixed `S` the box for
`d(beta)` has irreducible half-width `C S^{-1/2}`); the chart refuses rather than guesses.

## 6. (N3) The obstruction to a usable `C`

`C^*` from section 4 is `~10^100 rho_q`, dominated by `K_y`, hence by `kappa_0`. Two routes were
tried and both stop at the same object.

* **No polynomial Gronwall exists.** Every linear-system bound `||D_y Phi|| <= exp(int ||M||)` is
  exponential in the field integral. `b3` used `exp(1609) = 10^700`; the sharp periodic integral of
  section 3 improves the exponent to `< 205` (`10^90`) but cannot remove it: the true `int ||M|| dt`
  is genuinely `O(1)` on `K`, but `exp(O(1))` is still the wrong shape.
* **The true constant is polynomial, but chemlean cannot take it.** In Delaunay/action-angle
  variables the Kepler flow is a rigid translation, so `D_y Phi = J_{elem->y}(M + 2 pi theta)
  J_{y->elem}(M)` is a product of two bounded outer Jacobians — polynomially bounded in the data and
  finite on `K` (`Phi` is a diffeomorphism of the shrunk disk times circle, note 39 section 1). But
  `kappa_0` is a **sup of an explicit smooth function on a compact set**: chemlean has no numerics to
  evaluate it, and no non-exponential algebraic identity replaces it. The element route also
  degenerates at `e = 0` (the periapsis angle is undefined), so it is not a uniform scalar bound.

Hence: **a usable `C` is exactly one validated-numerics computation — the b1 substrate** (a validated
enclosure of `D_y Phi` on `K`). This is the honest obstruction, not an analytic gap in the note-39
argument. The region-II integrals of section 2 and the exponent of section 3 remove the two largest
*scalar* losses; the residual is numerical, not algebraic.

## 7. Status, `sorry`s, checks

* **Shown (new).** The region-II tail integrals have exact closed forms and the constants `I_j^*`
  (section 2); `kappa_0` drops from `10^700` to `< 10^90` via the exact periodic integral
  `int_0^P dt/r^3 = 2 pi kappa/ell^3` (section 3); `C` drops from `~10^707 rho_q` to
  `< 4 10^100 rho_q` (section 4). The chart with `kappa` interval-evaluable is constructed (section 5).
* **Named `sorry`s (the program lists exactly these four).**
    `the_classical_kepler_period_integral` — `J-Kepler-integral`, textbook, quoted not read;
    `kepler_derivative_sup_is_the_obstruction` — `J-obs`, the sup is a validated-numerics
    computation;
    `inner_leg_stays_in_the_kepler_set` — (S3), the perturbed-pair confinement and pericentre floor;
    `beta_is_C1_across_zero` — (S4), the uniform `C^1` extension of `beta`.
  With these, `C^*` is a formula in finitely many explicit rationals; without the first two it is not
  evaluated. No `sorry` is an `O()` statement and none is replaced by cases.
* **Carried hand joins:** `J1` (scalar reduction), `J3` (Kepler profile / duration), `J-E`
  (`D_y Phi` is the variational fundamental matrix), and the `b3` step analysis.
* **`--sorries` (exact).** `uv run chemlean <file>` reports
  `not finished (24 theorems; resting 4 on sorry)`; `--sorries` lists the four above. No false
  theorem, no float literal.
* **Status.** **proved-conditional**, `strict_closed = false`. The residuals `o-oscillatory-r27`
  (`C`) and `o-oscillatory-r28` (the chart) are sharper: `C` is `10^600` smaller and the chart is
  explicit, but a **usable** `C` is exactly the validated-numerics sup of section 6, which is the b1
  substrate and not this leaf. Strict closure of O3 is not reached here.

## 8. Smaller statements left

1. The validated enclosure of `sup_K ||D_y Phi||` (and `kappa_1..kappa_3, omega_1`) — the b1
   substrate; this alone turns `C^*` into an explicit modest rational.
2. (S3) the perturbed-pair confinement and the gap-floor-to-pericentre implication.
3. (S4) the uniform `C^1` extension of `beta` across zero.
4. The chart transpose: convert `C^*` from `||.||_star` to the Cartesian Jacobi coordinates of the
   flow solver of `o4` T4 by the explicit `kappa` of section 5.
