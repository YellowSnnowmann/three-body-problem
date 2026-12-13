# h4-k3-twist-eccentric-anomaly-integrand: the exact density, the pole criterion, and its sharpness

Leaf `h4-k3-twist-eccentric-anomaly-integrand` (serves k3-twist, kind new-math). Third pass.
Checks: [h4-k3-twist-eccentric-anomaly-integrand.chem.py](h4-k3-twist-eccentric-anomaly-integrand.chem.py).

**Status: the stated formula is refuted; the corrected core is proved-conditional, and the pivot is
reduced to `U-A` (not decided independently).** The second pass refuted the stated prefactor and left
the "`1/W` pole" as an obstruction it could not decide. This pass does three new things.

1. It gives the **exact pole criterion**: the relative advance density is, at each anomaly, an exact
   function of the eccentricity shift `delta = e - e_f`; the negative power of `W` is `W^{s-1}` when
   `delta = O(W^s)`. So "no `1/W`" holds **iff `s >= 1`** (the shift vanishes at apocentre at least
   linearly). This is an identity, not an estimate.
2. It proves **sufficiency**. The conic identity `e^2 - e0^2 = -2 q0 U/(rho K p^2)` together with
   `U = p^6 xi^3 u` gives `e - e0 = O(p^4 W^3)` (`s = 3`); with the `q0`-drift `e0 - e_f = O(p^4 d)`
   this makes `s >= 1` and the relative error `O(p^4)`, with constants free of `d`. **The route is the
   energy root of `r3-k3-twist-N185-3-smooth-slow-flow` section 6; it does not use note 185 section 3.**
   The answer is no-pole, conditional on `U-A` and `N185-3` (both named sorries) and on the upstream
   reads those two carry (`CHART`, `RATES`, `KIN`, `FLOW`, `IFT`, `SLOW`, `ETA-SMOOTH`, `G6`, `CHG`;
   section 8). It reduces the pivot to `U-A`; it does not prove `U-A`.
3. It records **sharpness**, labelled as a remark rather than a second theorem. If the
   perturbation-induced shift did **not** vanish at apocentre (`s = 0`, e.g. `U` only `O(p^6)` with no
   `xi`-power), the apocentre relative error is at least `(3/2) delta / w_ap`, a genuine `1/W = 1/d`.
   So the `xi`-power of `U` is load-bearing: **no-pole for the `U`-induced piece iff `U` is divisible
   by `xi`.** The `<=` is section 3; the `=>` is its contrapositive under the explicit hypothesis that
   the `xi^0` coefficient of `U` is nonzero (if it vanishes, `U` is already divisible and `s >= 1`).
   The `xi^3` is then reduced to the elementary multipole fact `1/R^3 = p^6 xi^3` plus one read
   (section 6).

No step is strictly closed: `U-A` and `N185-3` are read, and the route through them inherits the
reads `CHART`, `RATES`, `KIN`, `FLOW`, `IFT`, `SLOW`, `ETA-SMOOTH`, `G6` and `CHG`, so
`strict_closed = false`.

## Sources, and joins made by reading

* **Standard Kepler relations (classical; no paper read for them).** `r = a(1-e cos E)`,
  `cos psi = (cos E - e)/(1-e cos E)`, `d psi/dE = sqrt(1-e^2)/(1-e cos E)`, `dt/dE = a^{3/2}(1-e cos E)/sqrt K`,
  `W = 1 + e cos psi = (1-e^2)/(1-e cos E)`, `d psi/dE = W/sqrt(1-e^2)`, and the elliptic integral
  `int_0^{2 pi}(1-e cos E) dE = 2 pi`. Derived by hand; the algebraic ones are chem-checked. **No paper read.**
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 4. **Read.** The centred variable `t`,
  `D(t)`, `q0`, the band `d <= t <= 6d`, `(1)`, `(3)`, `(4)`, `(5)`. Its section 3 ("division by the
  chi rate leaves a factor `xi` in every perturbation") is the claim this leaf tests and, unlike the
  second pass, replaces.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md), section 6 ("I1, given
  the above"). **Read.** This is the independent route: `e - e0 = p^4 W^3 g` and `e0 - e_f = O(p^4 d)`
  give I1 with no pole, from `U-A`, `CHART`, `RATES`, `KIN`, `FLOW` - **not** from note 185 section 3.
  Its `FLOW` is textbook analysis; its first three are reads.
* [r2-g6c-h63-long-period-twist](r2-g6c-h63-long-period-twist.md), steps 3a to 3c. **Read.** Step 3b
  (every positive-order `(j,z)`-derivative of `e_f` is `O(d)`) and step 3c (every derivative of
  `1/W_f` is `O(1/W_f)`) are the `t`-derivative bookkeeping used in section 3. The previous pass cited
  these steps in the text but omitted them from this list.
* [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md). **Read.** Its `(P)`: the root
  `e = e0 + p^4 W^3 g_P(psi,t,Y)` with `||d^alpha g_P|| <= C` through order 8, from the energy root.
  Its `U-A` (the `xi^3` divisibility of `U`) is the load-bearing dynamical input; `N185-3`
  supplies the separate `q0` drift.
* [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md). **Read.** The two charts, the exact shift
  `D_B - D = p^4 Theta`, `Theta = gamma W0^3/(2q0)(1+O(p^2))`, the benchmark factor `c = I^{-3}(t/D)^{3/2}`,
  the squeeze, the derivative bookkeeping.
* [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md). **Read.** The `psi`-density
  factors `F1` to `F4`, `R_psi = O(p^4)`, `||Rem||_{C^8} <= C p^4 d^{-19/2}`, and the explicit list of
  `sorries` it leaves.
* [r3-k3-twist-band-recentering](r3-k3-twist-band-recentering.md), [r3-k3-twist-shift-order-p4](r3-k3-twist-shift-order-p4.md),
  [r3-k3-twist-frame-term](r3-k3-twist-frame-term.md). **Read.** The shift is a translation at fixed `z`;
  `D_B - D = (gamma/2) p^4 W0^3 (1+O(p^2))` is strictly positive and attained; the frame term is below
  `p^4/d`.
* [r2-g2-corrected-interface-contract](r2-g2-corrected-interface-contract.md) section 3. **Read.** `(C0)`.
* **Upstream reads inherited through the cited leaves (not resolved here).** `CHART` (note 185
  section 3; h62 J3) and `RATES`, `KIN`, `FLOW`, `IFT` through the two `r3` leaves above; `SLOW`,
  `ETA-SMOOTH`, `G6` through [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md);
  `CHG` (note 185 section 2). These are the true conditional base of the route. The previous pass named
  only `U-A` and `N185-3`.
* Notes 95 and 183: **not read directly.** Their `Psi`, `B`, `rho`, `q0` reach this leaf only through
  the leaves above. The multipole form of `Psi` (section 6) is re-derived here from its definition in
  note 95 as quoted by `r3-k3-twist-band-recentering` section 2.

Joins that no program checks:

* **J-READ (read).** Note 185 (1), (3), (4), (5) and section 4, and note 52 through them, as the named
  sorries `U-A`, `N185-3`; plus the upstream reads listed above (`CHART`, `RATES`, `KIN`, `FLOW`,
  `IFT`, `SLOW`, `ETA-SMOOTH`, `G6`, `CHG`), none of which is derived in this leaf.
* **J-KEPLER (standard).** The Kepler relations; classical, no paper read, chem-checked.
* **J-HAND (by hand).** Sections 3 to 6: the exact pole criterion, the `d`-power bookkeeping, the chart
  squeeze, the multipole reduction of the `xi^3`.
* **J-FILE (by hand).** The orbit is a genuine ellipse (`0 <= e < 1`), on the band where
  `1-e^2 = 2 q0 D/(rho K) ~ d`; `W_f >= c d` and `W0 >= c' d`.

## 0. Notation

Units of note 185. `p = rho sqrt(K)/|L|`, `I_inf = (-2E)^{-1/2}`, `I = I_inf + p^2 t`,
`D(t) = t(I+I_inf)/(2 I^2 I_inf^2)`, `j = t/d` on the band `d <= t <= 6d`, `q0 = p^2 H^2/K`,
`xi = W/q0`. The outer Kepler problem has semimajor axis `a`, eccentricity `e`, true anomaly `psi`,
eccentric anomaly `E`, angular momentum `H`, gravitational parameter `K`. `W = 1 + e cos psi`,
`1-e^2 = 2 q0 D/(rho K)`, `H^2 = K a(1-e^2) = q0/p^2`. Frozen (section) values carry subscript `f`;
`e0` is the energy-anchored eccentricity `e0^2 = 1 - 2 q0 D/(rho K)`. `P(D) = K I^{-3}(rho/(2D))^{3/2}`,
`Omega_0(s) = K(rho/(2s))^{3/2}`. Constants are free of `p` and `d` unless written.

## 1. The exact densities, and the refutation of the stated prefactor

Kepler, read (J-KEPLER) and chem-checked:

    r = a(1 - e cos E),   cos psi = (cos E - e)/(1 - e cos E),   W = (1-e^2)/(1 - e cos E),   (K1)
    d psi/dE = sqrt(1-e^2)/(1-e cos E) = W/sqrt(1-e^2),   dt/dE = a^{3/2}(1-e cos E)/sqrt K.    (K2)

Since `0 <= e < 1` and `-1 <= cos E <= 1`, `1 - e cos E >= 1 - e > 0`: **no zero of `1/W` on an ellipse**
(chem `one_minus_e_cos_E_has_no_zero`). Substitute `a` from `H^2 = K a(1-e^2) = q0/p^2` and
`1-e^2 = 2 q0 D/(rho K)`:

    p^2 a = q0/(1-e^2) = rho K/(2D),                                                          (1.1)
    p^3 dt/dE = (1 - e cos E)(p^2 a)^{3/2}/sqrt K = K (rho/(2D))^{3/2}(1 - e cos E).           (1.2)

(chem `the_exact_E_density_is_not_the_stated_prefactor`, cleared of the half-power as
`p^6 a^3 (8 D^3) = K^3 rho^3`.) Equivalently, with `1-e^2 ~ d`,

    p^3 dt/dE = q0^{3/2} K^{-1/2} (1-e^2)^{-3/2} (1 - e cos E) ~ d^{-3/2},                     (1.3)

a **negative** power of `d` (chem `the_d_power_of_the_density_is_minus_three_halves`). Integrating,
`int_0^{2 pi}(1-e cos E)dE = 2 pi`, so `p^3 T = 2 pi K(rho/(2D))^{3/2} = 2 pi Omega_0(D)`. The `psi`-density
is the same clock with the Jacobian (K2): `p^3 dt/d psi = q0^{3/2}/(sqrt K W^2)`.

**The stated lemma's second conclusion.** The integrand (1.2) is analytic in `E` on the ellipse, since
`1 - e cos E >= 1 - e > 0`; and the return time `p^3 T = 2 pi K(rho/(2D))^{3/2}` is analytic in `D` on
`D > 0`. It is **not** regular through `D = 0`: `K(rho/(2D))^{3/2}` has a `d^{-3/2}` branch point
there. So "the exact return integral is analytic in the band" is true for each fixed `d > 0` on the
open band `[d, 6d]` (equivalently, the integrand is analytic in `E`), but it is not uniform
analyticity down to `d = 0`. The exact identity (1.2) shows the `d`-singularity is the fixed factor
`K(rho/(2D))^{3/2}` times the analytic `(1 - e cos E)`; the `1 + O(p^4)` correction of note 185 (5)
is relative to that factor.

**The stated form is false.** The lemma says `p^3 dT/dE = K^{1/2}(1-e^2)^{1/2}(1+O(p^4))` with
`(1-e^2)^{1/2} ~ d^{1/2}` "a positive power of `d`". Compare with (1.2)-(1.3): the `d`-power is `-3/2`,
the `K`-power is `K^{-1/2}` with an extra `q0^{3/2}`, and the density has the manifestly `E`-dependent
factor `(1 - e cos E)`. The factor `(1-e^2)^{1/2}` the task found is the numerator of the true-anomaly
Jacobian `d psi/dE` (K2), not the density prefactor. This is the same finding as the second pass; it is
re-checked here and not softened.

## 2. The exact pole criterion

Fix `psi`. Against a reference with frozen eccentricity `e_f` (`W_f = 1 + e_f cos psi`) the exact ratio of
`psi`-densities is

    (dt/d psi)/(dt/d psi)_f = (q0/q_f)^{3/2} (W_f/W)^2,   W = 1 + e cos psi.                    (2.1)

Let `delta := e - e_f` and `c := cos psi`. The eccentricity factor, cleared, is exact:

    W_f^2 - (1 + e c)^2 = -c (2 W_f delta + delta^2 c).                                         (2.2)

(chem `the_psi_density_relative_error_is_exact_in_delta`.) At **apocentre** (`c = -1`, so
`W_f = 1 - e_f =: w` and `1 - e = w - delta`) this is

    W_f^2/W^2 - 1 = (w^2 - (w - delta)^2)/(w - delta)^2 = delta (2 w - delta)/(w - delta)^2.     (2.3)

(chem `the_apocentre_error_is_the_shift_over_the_width`, an identity of polynomials, resting on nothing.)
Hence:

* If `delta = O(W^s)` then (2.3) is `O(W^{s-1})` at apocentre. It is **bounded only if `s >= 1`**.
  With `s = 3` (section 3) it is `O(p^4 d^2)`; at periapsis (`W ~ 1`) (2.1) is `O(p^4)`.
* If `delta` has a `psi`-independent part `delta_0 > 0` (`s = 0`) then, with `0 <= delta_0 <= w/2`,
  `delta(2w-delta)/(w-delta)^2 >= (3/2) delta_0/w`. With `w <= c d` this is `>= (3/2) delta_0/(c d)`:
  a genuine `1/W = 1/d`. (chem `a_uniform_shift_gives_a_one_over_width_pole`.)

So the "`1/W` pole" is **exactly** the statement that the eccentricity shift vanishes at apocentre at
least linearly. This is the precise form the second pass asserted without proof.

## 3. Sufficiency: `xi^3` in `U` gives `delta = O(p^4 W^3)`, hence no pole

The conic identity of the osculating outer ellipse (algebra; the `J-E` join of
[r3-k3-twist-shift-order-p4](r3-k3-twist-shift-order-p4.md), where the coefficient is also cross-checked
against note 183's flow). Note 185 (3):

    e^2 - e0^2 = -2 q0 U/(rho K p^2).                                                           (3.1)

(`U` is the inner-mean perturbation of note 185 (1); the identity is cleared of `p` in chem
`the_conic_identity_shifts_e_by_U_over_p_squared`.) `U-A` gives `U = p^6 xi^3 u` with `xi q0 = W` and `u`
smooth. Substituting into (3.1) and using `xi q0 = W`:

    (e^2 - e0^2) rho K q0^2 = -2 p^4 W^3 u,   so   e - e0 = -2 p^4 W^3 u /((e+e0) rho K q0^2).   (3.2)

(chem `xi_cubed_in_U_is_the_cubic_eccentricity_shift`.) With `e + e0 >= 1`, this is `e - e0 = O(p^4 W^3)`,
the `s = 3` of section 2 and the `g_P` of `N185-4`. Separately, `N185-3` gives `q0 - q_f = O(p^4)` over a
circuit, so `e0 - e_f = O(p^4 d)` (the two `e0^2` differ by `2(q_f-q0)D/(rho K)` with `D = O(d)`). Hence

    delta = (e - e0) + (e0 - e_f) = O(p^4 W^3) + O(p^4 d).                                      (3.3)

Each piece is bounded by `C p^4` in the relative factor (2.1): the first gives `O(p^4 W^2) <= C p^4`
(`W <= 2`), the second gives `O(p^4 d/W)` and `W = 1 + e cos psi >= 1 - e >= (1-e^2)/2 >= c d` (J-FILE),
so `d/W <= 1/c`. The remaining
factors are `(q0/q_f)^{3/2} = 1 + O(p^4)` (from `q0-q_f = O(p^4)`) and `(W_f/W0)^2 = 1 + O(p^4 W0^2)`
(`N185-4`'s `W = W0(1+p^4 W0^2 h)`; no division by `W`). So

    (dt/d psi)/(dt/d psi)_f = 1 + O(p^4),   with constants free of d, and no negative power of W. (3.4)

**This is the no-pole result.** It is proved-conditional on `U-A` and `N185-3` and on the upstream
reads those two carry (section 8). Its route is the energy root of `r3-k3-twist-N185-3` section 6;
note 185 section 3's chi-rate bracket estimates are **not** used.
The C8 leaf's factor list (`F1` to `F4`, each `1 + O(p^4)`) is the same statement in the `chi` clock; (3.3)
is what forces the pole-free case.

**The differentiated form.** The relative error (3.4) and its derivatives are `O(p^4)` with constants free
of `d`. A `j`-derivative is `d · d_t`. The only `d`-dependent `t`-derivative in (3.3) is
`d_t(e0 - e_f) = O(p^4)` (one derivative of an `O(p^4 d)` quantity); so `d_t X = O(p^4)/W_f = O(p^4/d)` and
`d_j X = d · O(p^4/d) = O(p^4)` (chem `the_frozen_shift_over_the_width_is_relative_p4`). The factor `1/W_f^2`
has `t`-derivatives `O(1/W_f^2)` (r2-g6c-h63-long-period-twist step 3c, read). So no `d`-power survives
after differentiating; the
`||Rem||_{C^8} <= C p^4 d^{-19/2}` of the C8 leaf is the `t`-norm of a `p^4` relative error times the
absolute density `~ d^{-3/2}`. This is the note "every `d`-dependent derivative": there is exactly one,
`d_t = d^{-1} d_j`, and it cancels.

## 4. Sharpness: the `xi`-power in `U` is load-bearing

By (3.1), the eccentricity shift is proportional to `U`. **Sharpness remark.** If `U` were only
`O(p^6)` with **no** `xi`-power (so `delta = O(p^4)` with no power of `W`), then by (2.3) the
apocentre relative error would be `O(p^4/w_ap) = O(p^4/d)`: a `1/W`. This gives the one-sided
statement

    no 1/W  ==>  U divisible by xi   (given (3.1), J-FILE, and U(xi=0) != 0).

The hypothesis `U(xi=0) != 0` is exactly the case not already covered by the `s >= 1` sufficiency
(`<=`) of section 3: if `U(xi=0) = 0` then `U` is divisible by `xi` and there is no pole. So
`no 1/W  <=>  U divisible by xi^s, s >= 1` holds, but the `==>` is the contrapositive sharpness
argument under that explicit hypothesis, not a second analytic theorem.

The boundary is `s = 1`; `U-A`'s actual `s = 3` is comfortably on the safe side. The upper bound of
section 3 and the lower bound of section 4 together pin the pivot to this single `xi`-divisibility.

This also refines what the second pass left open. Its section 8(iii) said the "pole question **is**
the `xi`-factor estimate, ... cannot be decided without the read". Sections 3 and 4 show the question
is **reduced to the read**: it equals the `xi`-divisibility of `U`, whose proof needs only `U-A`,
`N185-3` and the elementary conic identity (3.1), none of which is note 185 section 3. It does not
decide `U-A` itself.

## 5. Chart and benchmark bookkeeping (settles I2)

Let `omega` be the turns in one circuit and `T` the return time, at data `(t,z)` in the band.

**(a) Centred chart `t`, exact benchmark `P(D(t))`.** `p^3 omega = P(D(t))(1 + r)`, `||r||_{C^8(j,z)} <= C p^4`
(note 185 (5); section 3 above is its integrand). Since `F` is omitted, `I` (hence `t`) is exactly
conserved, `dI/dt = -dH_0/dlambda = 0`, so `j` does not drift inside the circuit. This holds for every
`d in (0,d0]`.

**(b) Centred chart, cruder benchmark `Omega_0(t)`.** The exact ratio is
`P(D(t))/Omega_0(t) = c(t) = I^{-3}(t/D)^{3/2} = I_inf^{3/2}(1 + p^2 t/(2 I_inf))^{-3/2} = 1 + O(p^2(d+eta))`,
so `p^3 omega = Omega_0(t)(1 + O(p^4 + p^2(d+eta)))`. This is the source of the `p^2 d`.

**(c) Physical chart `t_B = D_B = -rho B_phys/p^2`.** `D_B = D(t) + p^4 Theta` exactly (note 185 (1));
at the section `Theta = (gamma/2) W0^3(1+O(p^2)) = O(1)`. Put `x = p^4 Theta/D`. Then exactly
`p^3 omega = P(D_B)(1+x)^{3/2}(1+r)` with the squeeze `1 + (3/2)x <= (1+x)^{3/2} <= 1 + (3/2)x + (3/8)x^2`
(chem `the_chart_squeeze`), so the relative error against `P(D_B)` is `O(x) = O(p^4/d)`, and it is
**attained**: `(1+x)^{3/2} >= 1 + (3/2)x` (chem `the_model_mismatch_is_at_least_three_halves_x`). The
`O(p^4/d)` is the chart defect: the shift `D_B - D = p^4 Theta` is **absolute** with `Theta = O(1)` on a
variable of size `d`. The centred chart absorbs it into `t`.

**Why the three leaves "disagreed".** (a) and (b) are note 185 (5); (c) is the contract's `(C0)` and the
`p0`-ledger. They are one fact in three (chart, benchmark) pairs, and the passage among them used only the
exact identities (1.1), `D_B - D = p^4 Theta`, and the squeeze - no dynamics. The band-recentering and
shift-order-p4 leaves show the shift is a **translation in `t` at fixed `z`** (`t_{B*} = t + O(p^4 d + p^7)`),
so at fixed `z` the twist itself loses only `O(p^4)`; the `p^4/d` is the mismatch from reading the model at
`t_B`. The physical chart is a chart on the centred band only for `d >= C p^4`; below that the physical band
sits at centred `t < 0`.

## 6. Reducing `U-A`'s `xi^3` content

`U = -<Psi> + O(p^12 xi^3)`, where `Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]` (note 95,
quoted by `r3-k3-twist-band-recentering` section 2). Expanding `1/|Y+s q|` in `r/R` (`r = |q|`, `R = |Y|`)
and using `alpha + beta = 1`, the monopole and dipole cancel, and the leading term is the quadrupole:

    Psi = gamma r^2 P2(q.N/r)/R^3 + O(r^3/R^4) = p^6 xi^3 u,   xi = 1/(p^2 R) = W/q0,              (6.1)

with `u = gamma r^2 P2 (1 + O(r/R))` smooth, since `r/R = O(p^2)`. The factor `1/R^3 = p^6 xi^3` **is** the
`xi^3` divisibility of `U`'s leading term (chem-checked only as scalar algebra; the expansion itself is
J-HAND). So `U-A`'s `xi^3` is the elementary multipole fact that the tidal coupling begins at `1/R^3`. What
remains read is that the normal-form change of note 52 (used to define `U` and the centred `t`) preserves
this divisibility and the smoothness of `u` - note 185 (1) as written, and its "all bounds retain `xi^3`".
This is a strictly smaller read than "note 185 section 3" and is named `U-A` below.

## 7. Consequences for the parent

* **k3 obligation (1)** ("no negative power of `xi` in any correction") is **reduced to `U-A`**, not
  independently settled: sections 3 and 4 show it follows from `U-A` and `N185-3`, and the route
  (`r3-k3-twist-N185-3` section 6) does not use note 185 section 3. `H-ROUND3.md` still lists the
  obligation open, and `h4-k3-twist-band-dichotomy` section 8 says the eccentric-anomaly route cannot
  decide `U-A`; this leaf agrees. The true conditional base is `U-A`, `N185-3` and their upstream
  reads (`CHART`, `RATES`, `KIN`, `FLOW`, `IFT`, `SLOW`, `ETA-SMOOTH`, `G6`, `CHG`; section 8).
* **Use.** The centred `O(p^4)` of (a) and (3.4), free of `d`, is available to k3/H64 for every `d`.
  H64 uses the centred `j`, so the `d <= p^4` branch is not taken.
* **Do not use.** The stated prefactor `K^{1/2}(1-e^2)^{1/2}` and "positive power `d^{1/2}`"; the corrected
  form is `K(rho/(2D))^{3/2}`, `d`-power `-3/2`.
* **Re-base, do not relabel.** h41 (B), the contract `C0`/`REM_C8`, the `p0` ledger (i)/(ii-b), `TWIST-ERR`
  and `H64` are stated in `t_B` with `p^4 <= M d`; for `exp(-a/p^3) <= d < C p^4` their band is at centred
  `t < 0`. The line list is `r3-k3-twist-leaf-edit-list.md`. This leaf supplies only the corrected
  `p^4` centred error; it does not edit those files.

## 8. What was checked, and what is not shown

**By chemlean.** `uv run chemlean three_bodies/leaves/h4-k3-twist-eccentric-anomaly-integrand.chem.py`
prints `not finished (14 theorems; resting 1 on sorry, 12 on assumptions)`, exit 0. `--sorries` lists
exactly `U-A` and `N185-3`. The 12 on assumptions are the conditional statements (each `given` its
relations and one consistency example); `the_apocentre_error_is_the_shift_over_the_width` rests on
nothing but its own numbers. The program checks scalar and polynomial algebra only; it proves no
dynamics.

**By ruff.** `uv run ruff check three_bodies/leaves/h4-k3-twist-eccentric-anomaly-integrand.chem.py`
-> `All checks passed!`, and `uv run ruff format --check` on the same file is clean. This pass fixed
the file's 11 earlier `E501`/`SIM300` findings (line lengths and yoda conditions only; no proof
changed). The rest of the repository has a large pre-existing ruff baseline, which is not this leaf's
bar.

**Named sorries (what is not shown).**

* **`U-A`.** Note 185 (1) / note 52, read: `U = p^6 xi^3 u`, `u` smooth with bounded derivatives through
  `xi = 0`; `U` is the inner mean of the quadrupole. Section 6 reduces its `xi^3` to the multipole
  `1/R^3`, so the residual read is the normal-form preservation. This is the load-bearing dynamical
  input; `N185-3` supplies the separate `q0` drift.
* **`N185-3`.** Note 185 section 4 (H63), **read**, as established in the leaf
  [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md) section 5(b): `q0 - q_f = O(p^4)`
  over a circuit, smooth in `(t,z)`, bounded `t`-derivatives. This drives `e0 - e_f = O(p^4 d)`. (The label is the
  leaf's name; the statement is note 185 **section 4**, not section 3. Note 185 section 3's chi-rate sentence is only
  the claim this leaf tests and replaces; nothing in sections 3 to 7 rests on it.)
* **Upstream reads inherited (not resolved here).** `CHART`, `RATES`, `KIN`, `FLOW` through
  `r3-k3-twist-N185-3` (whose `--sorries` are `U-A`/`CHART`, `RATES`, `KIN`, `FLOW`, `FRAME-LON`);
  `IFT`/`CHART` through `r3-k3-twist-N185-4` (whose `--sorries` are `U-A`, `CHART`, `IFT`, `FLOW`);
  `SLOW`, `N185_4`, `ETA-SMOOTH`, `G6` through `r3-k3-twist-C8-centred-return-time`; and `CHG` through
  note 185 section 2. These are the reads the two named sorries carry; this leaf derives none of them.
  They are the true conditional base.

**By hand (J-HAND).** Sections 2 to 6. The chem file checks the scalar algebra; the order counts, the
smoothness through `W = 0`, and the `C^8` differencing are hand arguments, resting on the reads above and
on the standard Kepler relations.

**Not run:** the test suite and `general_theorem.chem.py --sorries` (reserved for the final judge).
No float run was made and none is used as proof. No round-1/2/3 leaf was edited; only these two files.
