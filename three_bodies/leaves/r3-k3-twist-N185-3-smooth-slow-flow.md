# r3-k3: N185-3, the smooth slow flow

Lemma `r3-k3-twist-N185-3-smooth-slow-flow` (serves k3-twist, kind new-math).
Checks: [r3-k3-twist-N185-3-smooth-slow-flow.totum.py](r3-k3-twist-N185-3-smooth-slow-flow.totum.py).

**Status: proved-conditional.** The input that the last attempt called EXT is no longer
assumed. Section 3 derives it from statements already in the tree. They are read, not proved
here: note 185 (1) (U-A), the chart (CHART), the rate table of h62 (RATES) and the exact
kinematics of h22 (KIN). The analysis that remains is textbook, written out by hand (FLOW).
N185-4 is not used: the one place that needed it gets the root identity directly (section 6).
Two pieces of the statement need repair:

* EXT as the last attempt wrote it, with `z' = p^3 g_z`, is **false**. The spin variable
  `v` of `z` moves at rate `p`.
* The previous answers on the size of `delta`, and on the frame term in the longitude, were
  wrong. Here `delta = -Delta phi` exactly. In the band it is `O(p^4)` in `C^8` and `O(p^5)` at
  `C^0`. The frame longitude error is `O(p^6 xi^3)`, as the statement says. It is not
  `O(p^7 xi^2)`.

See section 1.

## Sources, and joins made by reading

* [Note 185](../notes/185-b-shrinking-band.md) sections 2 to 4: **read** in this pass. Its
  (1), (3) and its sentences on `db/dchi`, `dC/dchi` and "the v rate is O(p)" are taken
  as written.
* [Note 184](../notes/184-b-polar-band.md) section 3 (the section coordinates
  `z = (u1, u2, phi, v)`): **read**.
* [r2-g6c-h62-perturbation-rates-xi3](r2-g6c-h62-perturbation-rates-xi3.md): **read** in full
  this pass. It is proved-conditional, on its J1 to J5. I use its table and its explicit
  quotient formulas.
* [h22-spin-rate-and-frame-lock](h22-spin-rate-and-frame-lock.md) sections 1, 4, 5, 6, 7:
  **read**. I use E1, E3, the `phi'` formula, (Om), the `c` identity of section 5, and (L).
  That leaf is proved-conditional. Its derivations are not redone here.
* [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md) sections 0, 1, 7 to 9:
  **read**. Its joins U-A and CHART are the inputs here, in the same words. Its FLOW join is
  N185-3 (a), which is shown below without N185-4. So nothing is circular.
* [r2-g6c-h63-long-period-twist](r2-g6c-h63-long-period-twist.md) sections 0 to 3: **read**.
  I1 to I3 come from there.
* [r3-k3-twist-frame-term](r3-k3-twist-frame-term.md) lines 1 to 40: **read**. Used only
  for section 8.
* Gronwall, the Faa di Bruno formula, the implicit and inverse function theorems: textbook.
  No paper is used.

Joins that no program checks (each is a named `sorry` in the chem file):

* **U-A (read).** With `F` omitted, `U = p^6 xi^3 u`, where `u` is smooth with `C^10` bounds
  free of `p` and `d`, through `xi = 0`. `U` has no inner longitude, and `-<Psi>` has no
  outer velocity. Source: note 185 (1) and the U-A join of the N185-4 leaf.
* **CHART (read).** `q0` and the frame `(f, g, m)` are smooth in the slow state while
  `|c| <= 1/2`. `|s| = 1 + O(p^2)`. `L = s + rho h` is conserved.
* **RATES (read).** The h62 table with its explicit quotients. Section 3 differentiates them
  (by hand).
* **KIN (read).** h22 E1, E3 and `phi' = (X A'.g - Y1 A'.f)/e^2 - Omega`, all exact.
* **LOCK (read).** h22 (L), `Delta phi = 2 pi a0 p^5 v + O(p^6)` on one circuit. This is used
  only for the `C^0` remark on `delta`. Nothing else rests on it.
* **FLOW (by hand).** The Gronwall lemma with mixed rates, and the inverse function step
  (section 4).
* **FRAME-LON (by hand, added in the adversarial check).** In section 5 (d): the longitude
  "measured from `g` in the inner plane" is the canonical mean longitude plus an angle
  `beta(k, g)` of the directions alone, so that its extra rate is `D beta . (k_dot, g_dot)`. This
  is the one step of (d) that no source states. It needs the canonical inner longitude of
  note 52 to be a plain mean longitude, measured from a direction fixed by the chart. It is
  not read and not checked here. (d) rests on it.

## 0. Notation

`F` is omitted. `0 < p < p0`. The band is `d <= t <= 6d`, with `6 d0 <= t1` as in the N185-4
leaf, and `j = t/d`. `chi` is the outer angle, with `dchi/dtime = H/R^2`. `' = d/dchi`. The
frame is `(f, g, m)` of h22. `theta` is the angle of `N`, `phi` the angle of `A`, and
`psi = theta - phi`. `e = |A|`, `W = 1 + e cos psi`, `q0 = p^2 H^2/K`, `xi = W/q0`. The spin
cosine is `c`, and `C = c + O(p^3)` (h22 section 5). `v = (C - sigma p)/p^2` and
`u = b/p^2`. Section data `(j, z)`, `z = (u1, u2, phi, v)`, sit at `theta = theta_s`, with
`theta_s = 0` (alignment) or `pi` (opposition). The slow state is
`S = (t, u, v, X, Y1, theta)`, where `(X, Y1)` are the frame components of `A`. `H` and `q0`
are functions of `v` through `C(H) = sigma p + p^2 v`, with `dC/dH` bounded away from zero
(note 184). `e` at the section comes from the energy root.

## 1. The statement, and what had to be repaired

The items of N185-3:

* **(a)** smooth in `(j, z)` at fixed `psi`, with derivatives to order 8 bounded free of `p` and `d`;
* **(b)** `q0 - q_f = O(p^4)` in `C^8`;
* **(c)** `dpsi/dchi = 1 + O(p^4)` for `c = O(p)`, with the frame terms cancelling in `psi`;
* **(d)** the frame longitude rate is `1/(2 pi I^3) + O(p^6 xi^3)`, and `t` is exactly conserved;
* **(e)** the `psi` range over one circuit is `2 pi + delta` with `||delta||_{C^8} <= C p^4`, and `W_f >= 1` at both ends.

**The corrected statement (what is proved below).** Fix `V0, U0` and `0 < beta < pi/2`. Take
section data with `|v| <= V0` and `|u| <= U0` (the band of note 184), `d` in `(0, d0]`, and
`j` in `[1, 6]`. Then for `p < p0(V0, U0, beta)`:

* (a), (b), (c) and (d) hold as written, with all constants free of `p` and `d`. In (c) the
  error is `O(p^4)` for every `|c| <= 1/2`. The condition `c = O(p)` is needed only for `theta'`.
* (e) holds with `delta = -Delta phi` exactly. Here `||delta||_{C^8} <= C p^4`, and
  `|delta| <= C p^5` at `C^0` (LOCK). The claim `W_f >= 1` at both ends holds when the section
  satisfies `|psi_0| <= beta` (C2 below). At the far end `cos psi` is then at least
  `cos beta - C p^4`.

Two remarks on the hypotheses.

**C1 (`c = O(p)`).** This is not an extra hypothesis inside the band. On one circuit, `v`
moves by `O(p)` (section 3, item 2). So `|v| <= V0` at the section gives `|v| <= V0 + Cp`
on the circuit, and `c = sigma p + O(p^2)` throughout. For `c` of order one, (e) is false:
the mean of `Omega` is `-a0 p^3 c`, and `delta` has exact order `p^3` (chem
`a_circuit_with_c_of_size_one_costs_p_cubed_not_p_fourth`). This is outside the band, so
nothing in H is affected.

**C2 (`W_f >= 1` at the ends).** This is a condition on where the section sits. It is not a
consequence of the flow. The section is at `theta_s`, and `psi_0 = theta_s - phi_0`. Near the
fixed points of note 184 (1), `phi_0` is near `theta_s` (`phi = 0` or `pi`), so `psi_0` is
near `0`. "The signed neighbourhood" of note 185 must be taken with `|phi_0 - theta_s| <= beta`.
The h63 proofs use only `W_f >= 1/2` at the ends.

**What was wrong before.**

1. *EXT as written (`z' = p^3 g_z`) is false.* By note 185 and h22 section 7,
   `dC/dchi = O(p^3)`. In fact the main part is `H' = (3 K^2 nu a^2 W/(2 H^3)) l^2 x y`, not
   zero, and `dC/dH ~ -rho`. Then `v' = C'/p^2 = O(p)`, of exact order `p` pointwise. Its
   circuit mean is smaller, but the pointwise rate is not. Chem:
   `the_spin_cosine_rate_p3_is_a_v_rate_p`. The previous FLOW-C8 lemma, `Y' = p^3 G`, does not
   apply to `v`. The fix is in section 4: one Gronwall lemma with rate `p`, and a second
   estimate for each row that is smaller. No claim of N185-3 is hurt. `v` only has to stay
   bounded, and the rows that must move by `p^3` or `p^4` (`q0`, `X`, `Y1`, `phi`) do.
2. *"`delta` has exact size `p^4` in the band" was wrong.* Over a `theta`-circuit `theta` gains
   exactly `2 pi`, so the `psi` range is `2 pi - Delta phi` (chem
   `the_psi_range_defect_is_minus_the_apse_increment`). The `p^4` means of `a` and `Omega`
   cancel: `mean(a - Omega) = a0 p^5 v` (chem `in_the_band_the_p4_means_..._cancel`, from
   h22). This is the frame lock of h22. So `delta = O(p^5)` at `C^0`. In `C^8` I show only
   `O(p^4)`, which is what (e) asks.
3. *"The frame longitude error has a second piece `O(p^7 xi^2)`" was wrong.* That bound
   dropped the factor `W` in `Omega = -2 a0 p^3 c W x^2 + ...`. Every frame rate per unit
   `chi` is `p^3 xi` times a smooth function. So in physical time it is `p^6 xi^3` times a
   smooth function, and (d) holds as stated (section 5, chem
   `a_rate_per_chi_of_size_p3_xi_is_a_rate_per_time_of_size_p6_xi_cubed`).
4. *"The weak point is the energy root at `W` of order `d`" was wrong.* The slope of the root
   equation is `2e + O(p^4)` at every `psi` (section 6). Also, the flow in `S` uses `A`
   itself, so the root is needed only at the section, where `W >= 1`.

## 2. Exact identities used (KIN, and one checked here)

* `dchi/dtime = sqrt(K q0) p^3 xi^2`. This is exact, because `H/R^2` with `R = 1/(p^2 xi)`
  (chem `the_outer_angle_rate_is_exactly_s_p3_xi_squared`).
* E3 with the canonical velocity. `theta' = 1 - Omega + kappa`, where
  `kappa = R (n . dY')/H` comes from the part of `U` that depends on `V`. By U-A, `-<Psi>` has
  no `V`. Only the `O(p^12 xi^3)` remainder may have one, so `dY' = p^11 xi^3 y` by RATES and
  `kappa = p^10 xi^2 y/s` (chem `the_canonical_velocity_correction_...`). This settles the J5
  caveat of h62 at the order needed. E1 is exact with the canonical `V`, since it uses only
  `h = Y x V`.
* `phi' = a - Omega`, with `a = (X A'.g - Y1 A'.f)/e^2` (KIN). So
  **`psi' = 1 - a + kappa`, and `Omega` cancels exactly** (chem
  `the_frame_term_cancels_in_psi_exactly`). By the Lagrange identity, `|a| <= |A'_plane|/e`
  (chem `the_psi_rate_defect_...`).
* The conic identity `|A|^2 = 1 + 2 H^2 B/K^2` is checked as a polynomial identity (chem
  `the_conic_identity_in_the_outer_plane`). With `rho B = -p^2 D - U` it gives note 185 (3),
  and then `e - e0 = p^4 W^3 g` with `g = -2 u/(rho K q0^2 (e + e0))` (chem
  `the_energy_gives_note_185_three_and_the_root_form`).

## 3. The vector field (what EXT should have said), derived

In `chi`, with `F` omitted, on the domain
`D = {|v| <= 2 V0, |u| <= 2 U0, e in [1/2, 1 + r0], |t| <= t1}`, through `xi = 0`, the
following hold. Each `g` below is a `C^9` function of `S` with norm free of `p` and `d`:

1. `t' = 0`.
2. `u' = p g_u` and `v' = p g_v`. (Note 185 says `u' = O(p^3)`. That is true but not needed.)
3. `q0' = p^4 g_q`.
4. `X' = p^4 g_X + Omega Y1` and `Y1' = p^4 g_Y - Omega X`, where `p^4 (g_X, g_Y)` is the
   in-plane inertial `A'`.
5. `Omega = p^4 g_Omega`. This uses `c = sigma p + p^2 v + O(p^3)`, which holds on `D`.
6. `theta' = 1 - Omega + kappa`, with `kappa = p^10 g_kappa`.

**Derivation.** The steps are by hand from the reads.

*Rates per unit time.* U-A writes `U = M xi^3 u` with `M = p^6`. RATES writes each extra
physical-time rate as an explicit expression in `u`, `du`, `xi`, `N` and the chart variables.
For example `dG/dY = M p^2 xi^4 [-(3u + xi u_xi) N + u_N (I - N N^T)]`. Each bracket is a
polynomial in `u` and its first derivatives, times smooth chart factors. So when `u` is in
`C^10`, each quotient is in `C^9`, with norms bounded by those of `u`. That is the product
and chain rules, nothing more. The quotients are: inner elements and `h`, `M xi^3`; `A`,
`p M xi^3`; the extra `N` rate, `p M xi^4`.

*Division by the clock.* Divide by `sqrt(K q0) p^3 xi^2`. `q0` is bounded below, because
`q0 = 1 + O(p)` (CHART). Per unit `chi` the rates are: inner and `h`, `p^3 xi`; `A`,
`p^4 xi`. Each is `xi` times a `C^9` function.

*Substitution.* The chart variables are smooth functions of `S`:

* `xi = W/q0`;
* `N = cos(theta) f + sin(theta) g`;
* `zeta = sqrt(K/q0) m x (A + N)` (h22 E2);
* inner elements from `I = I_inf + p^2 t` and `b = p^2 u`;
* the frame from `(C, |s|)` by the spin triangle (CHART).

So the per-`chi` rates are `C^9` in `S`, with `p`- and `d`-free norms. The `d` enters only
through `t = d j` in the data, and `d <= d0`.

*Item by item.* (1) `dI/dtime = -dU/dlambda = 0` by U-A, and `E` is conserved (chem `t_is_exactly_conserved_...`). (2) `b' = O(p^3)`, so `u' = O(p)`. `C' = (dC/dH) H'`
and `H' = m.h' = O(p^3)`, so `v' = O(p)` (section 1, item 1). (3)
`q0' = 2 p (pH) H'/K = p^4 g_q`, because `pH` is bounded (h22 section 5). (4) is KIN together
with the `A` rate `p^4 xi`. (5) h22 section 4 gives
`Omega = (g.k' - c g.m')/l` and `g.k' = g.s'/|s| = -rho g.h'/|s|`. The quadrupole part of
`g.h'` is `c` times `p^3 W l x^2` times a smooth function. This is because the circular
quadrupole depends on `k` only through `k.N`, and `g.(k x N) = c x`. The eccentric quadrupole
(`|b|^2 = O(p^4)`), the octupole (`|b| p^8 xi^4`) and the U-A remainder are
`O(p^5)` per `chi`, each a smooth function. With `c = p(sigma + p v + O(p^2))` this gives
`Omega = p^4 g_Omega`. The term `c g.m'/l` is `O(p^6)`. (6) is section 2.

Only (5) uses the band. (4) gives `|A'_plane| <= C p^4` for every `|c| <= 1/2`.

## 4. The flow lemma with mixed rates (FLOW, by hand)

**Lemma.** Let `S' = e_theta + G1(S, chi)` on `0 <= chi <= 4 pi`. Suppose every derivative of
`G1` of order at most 9 is bounded by `p M` on a domain `D'`, and `G1` is `2 pi`-periodic in
`theta`. Suppose also that `S0` lies in `D` and `dist(D, complement of D') > 4 pi p M`. Then:

* (i) The flow `Phi(chi, S0)` stays in `D'`, and `||D^k_{S0}(Phi - S0 - chi e_theta)|| <= C_k p`
  for `1 <= k <= 8`, with `C_k = C_k(M)`.
* (ii) If one row has all its derivatives to order 9 bounded by `p^m M`, then for that row
  `||D^k_{S0}(Phi_i - S0_i - chi delta_{i, theta})|| <= C_k p^m`, for `0 <= k <= 8`.

*Proof.* First (i) at `k = 0`. `|Phi - S0 - chi e_theta| <= 4 pi p M`, so the flow stays in `D'`.

Next `k = 1`. `V = D Phi` solves `V' = DG1(Phi) V` with `V(0) = Id`. So
`|V| <= exp(4 pi p M)` and `|V - Id| <= 4 pi p M exp(4 pi p M)`.

Now `k >= 2`. `D^k Phi` solves `(D^k Phi)' = DG1 . D^k Phi + Q_k`. Here `Q_k` is the Faa di
Bruno sum of the terms `D^r G1 (D^{m_1} Phi, ..., D^{m_r} Phi)` with `r >= 2` and all `m < k`.
By induction each `D^m Phi` is bounded, so `|Q_k| <= C p M`. `D^k Phi(0) = 0`, so Gronwall
gives `|D^k Phi| <= C_k p`.

For (ii), `Phi_i - S0_i - chi delta = int_0^chi G1_i(Phi) dchi`. By Faa di Bruno,
`D^k[G1_i o Phi]` is a sum of terms `D^r G1_i` (each bounded by `p^m M`) times products of
`D^{m_j} Phi` (bounded by (i)). So the bound is `C_k p^m`. QED.

**Application.** By section 3 all rows of `G1` are `O(p)`. The `q0` row is `O(p^4)`. The
`X, Y1` rows, and so `phi' = a - Omega`, are `O(p^4)` on `D`. `theta' - 1` is
`-Omega + kappa = O(p^4)`. `t` is constant. On one circuit `v` moves by at most `4 pi p M`, so
the flow stays in `D` (C1).

**Inverse function step.** `psi(chi; S0) = psi_0 + chi - p^4 Lambda(chi, S0)`, where
`Lambda = int (a - kappa)/p^4`. By (ii), `Lambda` is in `C^8` with a `p`-free bound, and
`dpsi/dchi >= 1/2`. So `chi(psi; S0)` is `C^8` in `(psi, S0)`, by the inverse function theorem.
Its derivatives come from those of `psi` and the lower bound `1/2` (Faa di Bruno for an
inverse), and `chi - (psi - psi_0) = O(p^4)` in `C^8`. The same holds for the `theta`-circuit
end `chi*`, where `theta(chi*) = theta_s + 2 pi`: `chi* - 2 pi = O(p^4)` in `C^8`.

**Section data.** `(j, z)` maps to `S0` by `t = d j`, `u`, `v`, `phi` and `e`. The value of `e`
is the energy root at `psi_0`, which is `C^9` with `p`-free bounds (section 6). A derivative
in `j` is `d` times a derivative in `t`, and `d <= d0 <= 1`.

## 5. The five items

**(a).** `S(psi; j, z) = Phi(chi(psi; S0(j, z)), S0(j, z))` is a composition of `C^8` maps
with `p`- and `d`-free bounds. So (a) holds.

There is one caution, carried over from the last attempt and still true. `psi_0` depends on
`z` (through `phi_0`). At fixed *absolute* `psi`, `z`-derivatives of a function of
`psi - psi_0` pick up that dependence. For the main term `1/W_f^2` this would cost
`d^(-1/2)` near apocentre. The h63 leaf avoids this: it integrates the frozen `m(psi)` over a
full period in absolute `psi`, so the shift goes into the endpoint term. That is how I1 must
be read.

**(b).** By the `q0` row (`p^4`) and FLOW (ii), `||q0(chi) - q_f||_{C^8} <= C p^4` on
`0 <= chi <= 4 pi`. Composing with `chi(psi)` keeps this bound. (Chem
`the_drift_of_q0_...` gives the same at `C^0` from `H` directly.)

**(c).** `psi' = 1 - a + kappa`, with `|a| <= |A'_plane|/e <= 2 C p^4` and
`kappa = O(p^10)`. Both are in `C^8` along the flow, by FLOW (ii). So `dpsi/dchi = 1 + O(p^4)`
in `C^8`. `Omega` cancels exactly, and no condition on `c` is used beyond `|c| <= 1/2`.

**(d).** The second half is section 3, item 1. For the first half:

* The canonical longitude rate is `dE/dI = I^-3 + dU/dI = I^-3 + p^6 xi^3 du/dI` (U-A). So its
  error is `p^6 xi^3` times a `C^9` function.
* The longitude used in note 184 is measured from `g`, in the inner plane. It differs from the
  canonical mean longitude by an angle `beta(k, g)` that does not depend on `lambda` or `b`.
  (Both are mean longitudes. A change of reference direction in the plane adds a function of
  the directions only.) **This is the hand join FRAME-LON, not a read.** So the frame correction to the rate is `D beta . (k_dot, g_dot)`.
* `k_dot` comes from `s_dot = -rho h_dot` and is `p^6 xi^3` times a smooth function (RATES). The
  same holds for `m_dot`. The rate `g_dot` is a smooth combination of `k_dot`, `m_dot` and
  `c_dot`, divided by `l >= sqrt(3)/2`.
* Equivalently, the per-`chi` frame rates are `p^3 xi` times a smooth function, and
  `dchi/dtime = s p^3 xi^2`. The product is `p^6 s xi^3` times that function. The quadrupole
  `Omega`, of size `p^4 W` with `W = q0 xi`, gives `p^7 s q0 xi^3` (chem
  `a_rate_per_chi_..._p6_xi_cubed`).

So the frame longitude rate in turns is `1/(2 pi I^3) + p^6 xi^3 g_l`, with `g_l` in `C^9`.
This is the statement exactly, with no `xi^2` piece. (The previous attempt's `O(p^7 xi^2)`
came from `|Omega| <= C p^4` with the factor `W` dropped.)

**(e).** Over a `theta`-circuit, `delta = -Delta phi` exactly (section 1, item 2).
`Delta phi = int_0^{chi*} (a - Omega) dchi`. By FLOW (ii) and the inverse step,
`||delta||_{C^8} <= C p^4`. This uses the band for `Omega`. At `C^0`, LOCK gives
`delta = -2 pi a0 p^5 v + O(p^6)`. That is one order better, and it rests on h22 (L) (read).
I did not prove the `C^8` form of this.

For the endpoints: `psi_end = psi_0 + 2 pi + delta`, so
`cos psi_end >= cos psi_0 - |delta| >= cos beta - C p^4 >= 0` for small `p`. With `e_f >= 0`
this gives `W_f >= 1` at both ends. Under the weaker `cos psi_0 >= -1/2 + C p^4`, `W_f >= 1/2`
(chem `the_endpoint_weight_...`).

## 6. The energy root, at the section and everywhere

Write (3) of note 185 as `G(e) = e^2 - e0^2 + p^4 W^3 w = 0`, where
`w = 2 u/(rho K q0^2)` and `W = 1 + e cos psi`. Here `u` depends on `e` through `xi` and
`zeta`, smoothly by U-A.

Then `G_e = 2e + p^4 r`, with `|r| <= M` for every `psi`. This is because `W <= 2` and `u` is
in `C^1`. So `G_e >= 1/2` once `e >= 1/2` and `p^4 M <= 1/2` (chem
`the_root_slope_is_bounded_below_everywhere_...`). The implicit function theorem then gives
a `C^9` root with bounds free of `p` and `d`. Nothing degenerates at `W` of order `d`.

Along the flow, `E` is conserved and `t` is fixed. So the identity
`e - e0 = p^4 W^3 g`, `g = -2u/(rho K q0^2 (e + e0))` holds at every point of the circuit
(chem `the_energy_gives_note_185_three_...`). It is `C^8` in `(psi; j, z)` by (a). This is
N185-4 in its circuit form. It agrees with the pointwise form of the N185-4 leaf, and is
derived here directly. So I1's replacement `W -> W_f` (step 6 of the last attempt, kept below)
rests on U-A, CHART and FLOW, not on a separate N185-4 input.

**I1, given the above.** The rate per unit `psi` is
`q0^(3/2)(1 + p^6 I^3 xi^3 g_l)/(2 pi p^3 sqrt K I^3 W^2 (1 - a + kappa))`. Chem
`the_frozen_integrand_...` checks the exact form. Then:

* `q0 -> q_f` costs a relative `O(p^4)` in `C^8`, by (b).
* `W -> W_f` costs the same, because `W - W_f = (e - e_f) cos psi` and
  `e - e_f = (e - e0) + (e0 - e_f)`.
* `|e - e0| <= C p^4 W^3`, from the identity above.
* `|e0 - e_f| <= C p^4 d`, from (b) and `D = O(d)`.
* `W_f >= c d` and `W <= 2 W_f` (h63 step 3a).
* Derivatives are handled by h63 steps 3b and 3c (read).

So I1 holds. I2 is (e) with C2. I3 (the zero `z_*(t)`) is not part of N185-3.

## 7. What is left, and how big it is

None of the following is a statement about the flow. Each is upstream of N185-3.

* **U-A, CHART.** Read from note 185 (1) and from notes 52 and 185, through the N185-4 leaf.
  If U-A fails, every leaf of H63 fails with it. The one place to check is note 185's change
  to the first two steps of note 52 ("all bounds retain `xi^3`").
* **RATES.** The h62 leaf is proved-conditional on its J1 to J5. Its J5 caveat is settled
  above, at relative order `p^10`.
* **KIN.** Exact kinematics in h22 (E1, E3, `phi'`), read. The `Omega` count in section 3,
  item 5, follows h22 section 4 and adds the size of the non-quadrupole terms by hand.
* **FLOW.** Textbook. Written out in section 4, with the constants not typeset.
* **LOCK** is used only for the `C^0` remark `delta = O(p^5)`.

## 8. The frame-term question

The `p^3 d^(-1/2)` term of contract (C0) comes from `Delta phi` bounded with the crude
`|Omega| <= C_Omega p^3` (h41, `|c| <= 1/2`). Now `delta = -Delta phi` exactly. In the band
`Delta phi = O(p^4)` in `C^8`, so that term becomes `p^4 d^(-1/2) <= p^4/d`. That is inside the
`p^4/d` term (C0) already has. At `C^0` it is even `O(p^5 d^(-1/2))` (LOCK). So the frame term
**does not appear at order `p^3`** in the band.

This needs `|v| <= V0` at each section used. On one circuit that is automatic (C1). Over
many circuits it is the band hypothesis of note 184 section 2, which h22 says is assumed and
not proved. For `c` of order one the `p^3` term is real.

## 9. Checks run

`uv run totum three_bodies/leaves/r3-k3-twist-N185-3-smooth-slow-flow.totum.py` prints
"not finished (18 theorems; resting 1 on sorry, 17 on assumptions)". No theorem failed.
`--sorries` lists five: U-A + CHART, RATES, KIN, FLOW, FRAME-LON. The first three are reads. FLOW is
textbook analysis by hand. FRAME-LON is a hand step with no source. The chem file checks scalar and polynomial identities and bounds only. It proves no
dynamics. No float runs. As instructed, I did not run the full test suite, ruff, or
`--sorries` on `general_theorem.totum.py`. No other file was edited.
