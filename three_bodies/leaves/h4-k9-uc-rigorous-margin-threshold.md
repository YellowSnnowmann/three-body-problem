# h4-k9-uc-rigorous-margin-threshold: the energy enclosure at the true power `P^-3`, the eccentricity law of the deficit, and what a finite enclosure cannot decide

Leaf `h4-k9-uc-rigorous-margin-threshold` (serves core k9-uc, kind computation, tractability 3/5).
Program: [h4-k9-uc-rigorous-margin-threshold.chem.py](h4-k9-uc-rigorous-margin-threshold.chem.py).

**Status: reduced.** The lemma asks for a certified (interval or Taylor-model) enclosure that
*decides* whether the first pericentre pass and one further inner period keep every pair distance
above one and the inner energy above the launch-relative floor, for an explicit threshold
`P0(mu, S, sense)`, with `P0 -> infinity` as the floor margin `mu -> 0`, and no-certificate facts
at grazing and tangential launches. This pass does not close it, and it does **not** repeat the
round-3 reduction. Three things are new.

1. **(proved) The energy enclosure has the true power `P^-3`, not `P^-3/2`.** The inner energy is a
   total time derivative plus an explicit time derivative, `eps' = -dPhi/dt + d_t Phi` (sec 3); the
   boundary term is `O(gamma/P^3)` and the explicit term integrates over the pass with the
   `R^(-9/2)` flux, also `O(gamma/P^3)`. So `|deps| <= C_e gamma P^-3`, `C_e = 2663248` (sec 3),
   replacing the round-3 `|deps| <= 18688 gamma P^(-3/2)/sqrt K`. The energy-floor threshold
   therefore diverges like `mu_e^(-1/3)`, not `mu_e^(-2/3)` (sec 6). This is a **correction** to the
   round-3 leaf, whose sec 9 asserts the power `P^(-3/2)` is the a priori one for the energy.
2. **(proved identity, evidence for the consequence) The inner angular momentum is also an explicit
   derivative, `s' = -d_theta Phi` (sec 4),** so the inner torque is the theta-gradient of the tidal
   potential; its orbit average is proportional to the inner eccentricity squared. This is the
   mechanism behind the measured law of the periapsis deficit: at inner eccentricity `e_in = 0` the
   deficit is `~ gamma P^-3`, while for `e_in` bounded away from zero it is `~ gamma P^(-3/2)`
   (sec 5, evidence only). So the round-3 leaf's a priori **periapsis** power `P^(-3/2)` is correct
   for `e_in` bounded below; the deficit vanishes one power faster as `e_in -> 0`.
3. **(precise obstruction) Near-circular inner orbits.** The chart `(eps, s)` in which the periapsis
   is a function of two scalars is singular at `e_in = 0` (`dq/deps = -a^2(1-e)^2/e -> -infinity`,
   sec 5), so the energy and angular-momentum enclosures do **not** bound the periapsis there; a
   rigorous `P^-3` periapsis bound at small `e_in` needs a bound on the eccentricity-*vector* drift
   `|delta A|`, equivalently on the orbit-averaged torque, and that is the open step (sec 7).

What is carried over unchanged from round 3, and is not re-proved here: the one-sided deficit
enclosure `|dq| <= 3072 m3 I3 <= 1794048 m3 P^(-3/2)/sqrt K` (its power is unchanged — see sec 5),
the upper bound `E(mu) <= P0(mu)` on the true edge, and the no-certificate Propositions at grazing
and tangential launches. Nothing here is a float proof; the float runs of sec 5 are labelled
evidence.

## Joins made by reading (no program checks them)

1. **(J1, read) Units and symbols.** `G(m1+m2) = 1`, inner relative position `x` (`r = |x|`),
   velocity `u`, third body `Y` about the pair centre, `R = |Y|`, `gamma = m3`, `K = 1 + gamma`,
   `nu = m1 m2`, hit size one, `P = S T/K`, `|Y x V|^2 = S T`. Read through
   [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md) sec 1; not re-derived.
2. **(J2, read — the only condition) The fall-tracking estimates of
   [r3-k9-uc-uc-fall-tracks-kepler](r3-k9-uc-uc-fall-tracks-kepler.md)** (also used by
   [h4-k9-uc-kepler-fall-corrected](h4-k9-uc-kepler-fall-corrected.md)): on the first pass,
   `R(t) >= 0.4 P`, `a_inner(t)` in `[4/9, 4]`, `r <= 8`, `|u| r <= 2`, and the four flux integrals
   `I3 = int R^-3 dt <= 584 P^(-3/2) K^(-1/2)`, `J = int R^(-9/2) dt <= 2310 P^-3 K^(-1/2)`,
   `I4 <= 1460 P^(-5/2) K^(-1/2)`, `I7 <= 922 P^-2 K^(-1/2)`, for `P >= 3*10^4`, `S >= P^3` and the
   mass condition, `|V| <= 1.5 sqrt(K/R)`. Read in full from the kepler-fall leaf; that leaf is
   itself proved-conditional on its own joins. **Read join; the only condition.** **New in this
   pass: the `J` integral is used (round 3 used only `I3`).**
3. **(J3, proved by hand) The tidal potential and `a_tide = -grad_x Phi`.** In Jacobi coordinates the
   inner relative acceleration is `x'' = -x/|x|^3 + a_tide` with `a_tide = -grad_x Phi`,
   `Phi = (gamma/nu)(sum_i m_i/|Y - x_i| - 1/|Y|)` (the interaction minus its monopole, divided by
   the reduced mass `nu` so that `grad_x Phi` is the acceleration, not the force; this is the `Psi`
   of kepler-fall (1.2), with `x_1 = -m2 x`, `x_2 = m1 x`). Proved by hand in sec 3 from the exact
   Jacobi reduction of kepler-fall sec 1; this is the premise of every identity below, and the
   round-3 leaf did not name it.
4. **(J4, proved by hand) The multipole remainder.** `|Phi| <= 2 gamma r^2/R^3` and
   `|grad_Y Phi| <= 12 gamma r^2/R^4` for `r <= R/2`. Proved by hand from the derivative bounds
   `|a^T D^2(1/|y|) a| <= 2|a|^2/|y|^3` and `|D^3(1/|y|)| <= 6/|y|^4` (kepler-fall (1.3)) and the
   cancellation of the first-order term (`sum_i m_i x_i = 0`, `sum_i m_i x_i x_i^T = nu x x^T`):
   the quadrupole contributes `gamma r^2/R^3` and the Taylor remainder `16 gamma r^3/R^4`, which is
   at most `(16/1500) gamma r^2/R^3` since `r/R <= 1/1500` on the pass (sec 3), so the total is
   below `2 gamma r^2/R^3`. The same Taylor step on `grad_Y Phi` (the first-order term cancels
   because `sum_i m_i x_i = 0`) gives `(9/2) gamma r^2/R^4 (1-r/R)^(-4) < 12 gamma r^2/R^4`. No
   longer a read join.
5. **(J5, proved by hand) The Laplace-Runge-Lenz identity `A' = a_tide x L + u x (x x a_tide)`** and
   the scalar consequences `|de| <= |dA| <= 512 m3 I3`, `|da| <= 1024 m3 I3`. Carried from round 3
   (sec 2 there; verified by an independent sympy check). Used in sec 5.
6. **(J6, read convention) NOHIT** means every pair distance exceeds one on the window; a pass is
   certified hit-free when a proved bound gives `min r > 1`.
7. **(J7, textbook) Sound enclosures** and the CLEAR/HIT tests `lo > 1`, `hi < 1`; used only in the
   carried no-certificate facts (sec 8).
8. **(J8, textbook) Continuity** of the least distance on a finite horizon; used only in the carried
   existence half of the grazing proposition (sec 8).

**Sources and read status.** Read in full: [r3-k9-uc-uc-fall-tracks-kepler](r3-k9-uc-uc-fall-tracks-kepler.md),
[h4-k9-uc-kepler-fall-corrected](h4-k9-uc-kepler-fall-corrected.md),
[r3-k9-uc-uc-p0-threshold-computation](r3-k9-uc-uc-p0-threshold-computation.md),
[r3-k9-uc-uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md),
[r3-k9-uc-uc-kick-formula-and-sign](r3-k9-uc-uc-kick-formula-and-sign.md),
[r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md) sec 0–3, [CORE-H-k9-uc](CORE-H-k9-uc.md),
[H-README.md](H-README.md), [H-ROUND3.md](H-ROUND3.md) section k9, [LEAF_B.md](../../LEAF_B.md)
sections H/H6/H7, and chemlean `docs/specs/language.md`. **Not read**: notes 183–187, 89, 95, 100,
185, 186; the escape and exit-trapping leaves. Quoted only; nothing rests on them. No outside paper
was read. The float runs of sec 5 are **evidence only**, never a premise.

## 1. Setting, and the deficit

Inner relative motion of a bound pair (units J1): `eps = |u|^2/2 - 1/r`, `s = |x x u|`,
`a = -1/(2 eps)`, `e^2 = 1 + 2 eps s^2`, `q = a(1-e)`, `Q = a(1+e)`, and `q = s^2/(1+e)` exactly.
The **inner periapsis margin** is `mu := q(0) - 1 > 0`. The third body at `Y`, `R = |Y|`, launches at
an outer apocentre `R(0) = S`, `Y.V = 0`, `P = S T/K`, `0 < T < 2K`. The **first pass** is
`[0, t1 + W]`, `t1` the third body's first outer pericentre transit (the fall-tracks time: the first
`t > 0` with `R'(t) = 0`), `W` one inner period. The **deficit** is
`delta := sup_{t in pass} |q(t) - q(0)|`; `delta < mu` gives a hit-free pass (round-3 sec 1,
`a_deficit_below_the_margin_keeps_the_pair_clear`, carried).

## 2. The exact periapsis identities (carried, symbolically checked in round 3)

`q(1+e) = s^2`, `2 eps r^2 + 2r - s^2 = 2 eps (r-q)(r-Q)` (so `q <= r <= Q`), `|u|^2 r^2 = a - (r-a)^2/a`
(so `|u| r <= 2`), and the LRL identity J5. These are the program's Part 1/2 theorems, unchanged.

## 3. The energy is a boundary term plus an explicit time derivative (new, proved)

**(3.1) The identity.** `eps = |u|^2/2 - 1/r`, so `eps' = u . a_tide` (the Kepler parts cancel).
With `a_tide = -grad_x Phi` (J3), `u . a_tide = -u . grad_x Phi = -(dPhi/dt - d_t Phi)`, i.e.

    (3.1)   eps' = -dPhi/dt + d_t Phi,

where `dPhi/dt` is the total derivative along the orbit and `d_t Phi = grad_Y Phi . V` is the
derivative through `Y(t)` at fixed `x`. Hence **exactly**

    (3.2)   eps(t) - eps(0) = -(Phi(t) - Phi(0)) + int_0^t d_t Phi ds.

This is the energy analogue of the total-derivative step that the round-3 leaf used only for the
*r3 kick leaf*'s energy bookkeeping (its sec 3), applied here to the inner pair's own energy. The
scalar step "a sum of a boundary term and an explicit term obeys the triangle bound" is
`an_energy_change_is_a_boundary_term_plus_an_explicit_term`.

**(3.3) The two pieces are `O(gamma P^-3)`.** By J4, `|Phi| <= 2 gamma r^2/R^3`. At `t = 0`,
`R = S >= P^3` and `r <= 8`, so `|Phi(0)| <= 128 gamma/P^9 <= 128 gamma/P^3`. On the pass
`R >= 2P/5`, `r <= 8`, so `|Phi(t)| <= 128 gamma/R^3 <= 128 * 125/(8 P^3) = 2000 gamma/P^3`. Thus
the boundary term obeys `|Phi(t) - Phi(0)| <= 2128 gamma P^-3`
(`the_boundary_term_is_of_order_gamma_over_P_cubed`). And

    |d_t Phi| = |grad_Y Phi . V| <= 12 gamma r^2/R^4 * 1.5 sqrt(K/R) = 18 gamma r^2 sqrt(K) R^(-9/2),

using J4 and `|V| <= 1.5 sqrt(K/R)` (J2). With `r <= 8` and the flux estimate `J = int R^(-9/2) dt
<= 2310 P^-3 K^(-1/2)` (J2),

    (3.4)   |int_0^t d_t Phi ds| <= 18 * 64 * 2310 gamma P^-3 = 2661120 gamma P^-3.

(The scalar constants `18 = 12 * 3/2`, `64 = 8^2`, and the product `18*64*2310 = 2661120` are
`the_explicit_term_has_the_flux_power` and `the_energy_enclosure_constant_is_2663248`.)

**(3.5) The energy enclosure at power `P^-3` (proved).** Adding (3.3) and (3.4),

    (3.5)   |deps| <= C_e gamma P^-3,   C_e = 2128 + 2661120 = 2663248,

on every pass satisfying J2 (`the_energy_enclosure_has_power_minus_three`). **This replaces the
round-3 sec 9 bound `|deps| <= 32 m3 I3 <= 18688 m3 P^(-3/2)/sqrt K`.** The power improves from
`P^(-3/2)` to `P^-3`; the constant is comparable, so the new bound is smaller by the factor
`(18688/2663248) P^(3/2)`, about `3.6*10^4` at `P = 3*10^4` and growing with `P`
(`the_new_energy_bound_beats_the_old_at_large_P`).

**Why the round-3 energy bound was loose.** The round-3 route bounded `|deps| <= int |u| |a_tide| dt`
with `|a_tide| <= 128 m3/R^3` (an `L^infinity` tide) and `I3 = int R^-3 dt ~ P^(-3/2)`. The
integrand `R^-3` is the *wrong* flux: because `eps'` is a total derivative (3.1), the naive integral
over-counts by a factor `~ R^(3/2)`; the correct flux is `R^(-9/2)` (the `d_t Phi` term), whose
integral is `P^-3`. The round-3 leaf's claim that "its power `P^(-3/2)` is the correct a priori
power" (its sec 5) is therefore false for the energy.

## 4. The angular momentum is an explicit derivative (new, proved)

**(4.1) `s' = -d_theta Phi`.** `s = x x u`, so `s' = x x x'' = x x a_tide = -x x grad_x Phi`. In
polar coordinates `x = r(cos theta, sin theta)`, the scalar `(x x grad Phi)_z = d_theta Phi`. Hence

    (4.1)   s' = -d_theta Phi      (exact),

with `d_theta Phi = -(3 gamma/2) r^2 R^-3 sin 2(Delta) + (higher multipoles)`, `Delta = theta - Theta`
(the quadrupole term of the tidal potential; kepler-fall sec 7 gives the force, whose tangential
action has the same `sin 2 Delta` structure with the opposite sign). The scalar core is
`the_angular_momentum_rate_is_minus_the_angular_gradient`.

**(4.2) The orbit average is proportional to `e^2`.** Averaging (4.1) over one inner orbit at frozen
slow data, `<d_theta Phi> = -(3 gamma/2) R^-3 <r^2 sin 2 Delta>`, and the standard second harmonics
give `<r^2> = a^2(1 + 3e^2/2)`, `<r^2 cos 2 Delta> = (5/2) e^2 a^2 cos 2(varpi - Theta)` (kepler-fall
sec 7), `<r^2 sin 2 theta> = (5/2) e^2 a^2 sin 2 varpi`, `<r^2 cos 2 theta> = (5/2) e^2 a^2 cos 2 varpi`.
So `<r^2 sin 2 Delta> = (5/2) e^2 a^2 sin 2(varpi - Theta)` **vanishes at `e = 0`** and is
`O(e^2)` (`the_second_harmonic_vanishes_at_zero_eccentricity`). This is why the deficit's law
changes at `e = 0` (sec 5): the *secular* torque, hence the `int d_theta Phi dt` part of `delta s`,
scales as `e^2`, while the *oscillating* part of `d_theta Phi` integrates to `O(gamma r^2/R^3 / n)`.

**(4.3) The trivial (unchanged) bound.** `|d_theta Phi| <= C gamma r^2/R^3` (multipole), so
`|delta s| <= C gamma r^2 I3 <= C gamma 64 * 584 P^(-3/2)` — the **same** power `P^(-3/2)` as round 3.
The oscillation split of (4.2) is what would improve this for `e = 0`, and it is not carried out
(sec 7).

## 5. The periapsis deficit: the two powers, and the chart singularity

**(5.1) The periapsis is a function of `(eps, s)` only.** `q = a(1-e) = q(eps, s)` with the osculating
elements instantaneous. Its first-order variation is

    (5.1)   dq = -a^2(1-e)^2/e * deps + (s/e) * ds,      dq/deps = -a^2(1-e)^2/e,

(derived by hand: `d q/d eps = a_eps(1-e) - a e_eps`, `a_eps = 2a^2`, `e_eps = s^2/e`, `s^2 = a(1-e^2)`).
So the carried periapsis enclosure is `|dq| <= (1-e)|da| + a|de| <= 3072 m3 I3 <= 1794048 m3
P^(-3/2)/sqrt K` (round-3 sec 5, unchanged). **Its power `P^(-3/2)` is not improved by the energy
result of sec 3**, because (5.1) shows `dq` also needs `ds`, and `ds` is only known at `P^(-3/2)`
(sec 4.3), not `P^-3`. For `e_in` bounded below, `P^(-3/2)` is in fact the true power (5.3).

**(5.2) The chart is singular at `e = 0`.** `dq/deps = -a^2(1-e)^2/e -> -infinity` as `e -> 0`
(`the_periapsis_slope_in_the_energy_blows_up_at_zero_eccentricity`). The point is a genuine
degeneracy of the `(eps, s)` chart, not of `q`: `q` is a smooth function of the state `(x, u)`, but
the map `(eps, s) -> orbit` loses the apsidal direction at `e = 0`. So the energy enclosure `|deps|`
of sec 3 does **not** bound `dq` near-circularly; a bound there needs `|dA|` (the eccentricity-vector
drift), i.e. the orbit-averaged torque (sec 7).

**(5.3) Evidence for the two-term law (float, not proof).** A restricted numerical integration of
the full (not quadrupole) inner equation `x'' = -x/r^3 + gamma [f(Y-x) - f(X)]` against a third body
on an exact prograde parabola (`scipy` DOP853, `rtol 1e-10`, script in `/tmp`, not kept), masses
`m1+m2 = 1`, `gamma = 0.01`, window `R <= 5 r_p`, gives, over the tested `P = 12..64`:

| `e_in` | observed law | scaled quantity |
|---|---|---|
| `0`    | `deficit ~ 53 gamma P^-3` | `deficit P^3/gamma ~ 50..65`, flat in `P` |
| `0.3`  | `deficit ~ 1.4 gamma P^(-3/2)` | `deficit P^(3/2)/gamma ~ 1.4`, constant to `P = 48` |

So the deficit is **first order in `gamma`** (checked at `gamma = 0.002, 0.005, 0.01, 0.02`: `dq/gamma`
constant to a few percent), has power `~P^(-3)` at `e_in = 0`, and power `~P^(-3/2)` for `e_in`
bounded away from zero. The `e_in = 0.3` coefficient is `~1.4 gamma`; a scan over `e_in` at fixed
`P` shows the `P^(-3/2)` coefficient rising with `e_in` (roughly as `e_in^2` at small `e_in`, but the
launch phase confounds a clean power of `e`; sec 7). **Float evidence only.** A two-term model
`deficit ~ gamma (c_0 P^-3 + c_2(e) P^(-3/2))` with `c_2(0) = 0` fits both rows
(`the_two_term_deficit_crossover` gives the crossover `P* = (c_0/c_2)^(2/3)` above which the
`P^(-3/2)` term dominates).

**Consequence for the round-3 threshold.** The round-3 leaf's a priori **periapsis** power
`P^(-3/2)` is therefore **correct** for inner eccentricity bounded away from zero, and the
periapsis threshold keeps the form `P0 ~ (C gamma/mu)^(2/3)`; what is exposed by (5.3) is that its
constant carries the inner eccentricity, and that a large `L^infinity` constant is not the physical
one (the actual coefficient is `~1.4` at `e_in = 0.3`, against the round-3 `1.8*10^6`). The
**energy**-floor threshold, by contrast, genuinely improves in power, to `mu_e^(-1/3)` (sec 6).

## 6. The improved energy-floor threshold (proved)

By (3.5), the pass-energy enclosure is `[eps(0) - C_e gamma P^-3, eps(0) + C_e gamma P^-3]` with
`C_e = 2663248`. The absolute test `ENERGY(slack)`: `eps > -1/4 - slack` on the pass. With
`mu_e := eps(0) + 1/4 + slack`, the test holds whenever `C_e gamma P^-3 < mu_e`, i.e. for

    (6.1)   P >= P_e(mu_e) := max( 3*10^4, P_mass, (C_e gamma / mu_e)^(1/3) ),
            P_mass := (2.1*10^7 gamma/nu + 7*10^4 gamma)^(1/3).

`P_mass` is J2's mass condition of the fall-tracking leaf (sec 2 there); it bounds `P` from below
independently of `mu_e`, so it does not affect the divergence in `mu_e` at fixed masses. This
diverges like `mu_e^(-1/3)`, not the round-3 `mu_e^(-2/3)`
(`the_energy_floor_threshold_diverges_like_the_inverse_cube_root`): for every bound `B > 0` and
every `mu_e^3 B < C_e gamma`, `P_e > B` (at fixed masses `gamma`, `nu`). So the round-3 energy-floor
exponent `2/3` becomes `1/3`. The `max` carries J2's floor and mass condition; at `mu_e` not small
the floor dominates, and the improvement shows for small `mu_e`.

The **periapsis** threshold is unchanged in this pass: the carried `P0(mu) = max(3*10^4, P_mass,
(C1 gamma/(mu sqrt K))^(2/3))` with `C1 = 1794048` stands, together with the edge upper bound
`E(mu) <= P0(mu)` (round-3 Prop 7.1, carried). The mass lower bound `P_mass` is part of the stated
threshold, as J2 requires it.

## 7. The sharpened open step: the orbit-averaged torque, and the `e -> 0` obstruction

The round-3 named sorry `the_deficit_has_a_uniform_power_law_lower_bound` ("a lower bound `c P^-k`
uniform in the floor margin `mu`") is here **sharpened to a precise, checkable statement**, and the
energy route's failure to supply it is pinned.

**(7.1) Sharpened statement (open).** *Prove: for inner eccentricity `e_in >= e_min > 0`, there is
`c > 0` with `delta >= c gamma P^(-3/2)` for all admissible launches at large `P`, uniform in the
floor margin `mu` and in the launch phase.* By sec 4.2 the mechanism is the secular torque:
`<s'> = (3 gamma/2) R^-3 (5/2) e^2 a^2 sin 2(varpi - Theta)`, whose integral over the pass is the
finite-time Fourier integral `(15 gamma/4) a^2 e^2 int R(t)^-3 sin 2(varpi - Theta(t)) dt` (the
same `G`-type object as the kick leaf computes, at the *slow* outer frequency `2 Theta_dot`, so it is
algebraic, `~ C P^(-3/2)`, not exponentially small). A lower bound on its modulus for some phase
`varpi` gives (7.1) through (5.1). **Open: the sign and nondegeneracy of this integral.** This is the
sense in which the round-3 sorry is a *lower* bound on the deficit, not on the energy.

**(7.2) Why the energy and angular-momentum enclosures do not give it.** Bounding `delta q` by
(5.1) needs `|deps|` and `|ds|` at a **common** power, because the singular coefficient `1/e` in
`dq/deps` is balanced only when `deps` and `ds` are correlated as the tide drives them. At `e_in`
bounded below the `P^(-3/2)` `ds` term dominates and `P^(-3/2)` is the answer; at `e_in -> 0` the
energy term `P^-3` is not enough (5.2), and there the deficit needs `|dA|` at `P^-3`, i.e. the
*nonzero-average-free* part of the torque. **Named sorry** `a_rigorous_eccentricity_vector_bound_at_power_minus_three`.

**(7.3) The obstruction, precisely.** The `e_in -> 0` case is not a small-constant nuisance but a
change of the leading power (`P^-3` against `P^(-3/2)`), and it coincides with the singular chart of
(5.2): the naive total-derivative route fails there because at `e = 0` the orbit average of `d_theta Phi`
vanishes (4.2), so `delta s` is the oscillating integral `~ C gamma r^2/R^3 / n ~ gamma P^-3`,
whose constant `C` the flux bound does not control. A certified `P^-3` periapsis enclosure at small
`e_in` needs a rigorous bound on that oscillating integral (the analogue of a normal-form remainder),
which is the same Neishtadt-type object the kick leaf leaves open. This is a precise boundary, not a
gap in the algebra.

## 8. No-certificate facts (carried, unchanged)

The two round-3 Propositions hold verbatim and are not re-proved: at a grazing launch (`D_N = 1`) no
sound enclosure certifies CLEAR or HIT (round-3 Prop 10.1), and at a tangential tangent-to-section
launch no finite computation certifies a transverse return (round-3 Prop 11.1). Their scalar cores
are the program's Part 7, kept (`a_sound_enclosure_of_a_grazing_distance_certifies_neither_side`,
`a_quadratic_tangency_is_nonnegative`, `a_quadratic_tangency_vanishes_only_at_the_touch`). The
existence half of Prop 10.1 still carries the sorry `witness_hit_and_clear_launches_are_not_certified`.

## 9. What is proved, what is not, and the checks

**Proved in this pass** (by hand, scalar steps in the program, conditional only on J2/J3/J4/J5):

* The identity (3.1) `eps' = -dPhi/dt + d_t Phi` and its integrated form (3.2), from `a_tide = -grad Phi` (J3).
* The bounds (3.3)–(3.5): `|deps| <= C_e gamma P^-3`, `C_e = 2663248`, power `P^-3` (sec 3).
* The identity (4.1) `s' = -d_theta Phi` and the `e^2` law (4.2) of its orbit average.
* The improved energy-floor threshold (6.1), power `mu_e^(-1/3)`.

**Not proved (named sorry, five):**

1. `fall_tracking_estimates_are_taken_from_the_r3_leaf` — J2 (the only condition).
2. `the_deficit_has_a_uniform_power_law_lower_bound` — the sharpened (7.1): a periapsis-deficit lower
   bound `c gamma P^(-3/2)` for `e_in >= e_min`, uniform in the margin. **Open.**
3. `a_rigorous_eccentricity_vector_bound_at_power_minus_three` — the bound `|dA| <= C gamma P^-3`
   needed to carry the sec 3 energy power over to the periapsis at small `e_in` (7.2/7.3). **Open.**
4. `the_certified_threshold_is_not_the_true_threshold` — the periapsis threshold's constant still
   carries the crude `1.8*10^6` (sec 5.3); sharpness open.
5. `witness_hit_and_clear_launches_are_not_certified` — the existence half of the grazing Prop.

(The previous attempt's sorry `a_sharp_interval_enclosure_is_not_carried_out`, for a sharp validated
enclosure of the first-pass deficit, is folded into items 2/3: the sharper quantitative enclosure is
exactly what items 2/3 would supply. It is not a separate sorry in this pass's program.)

**Repairs this pass (no claim changed).** The potential was normalised correctly: `Phi` is
`(gamma/nu)(sum_i m_i/|Y-x_i| - 1/|Y|)`, the `Psi` of kepler-fall (1.2), so that `a_tide =
-grad_x Phi` rather than the force; the bound is `|Phi| <= 2 gamma r^2/R^3` (was `8 nu gamma`, an
inconsistent normalisation). The second-harmonic averages now carry the sign of kepler-fall sec 7:
`<r^2 sin 2 Delta> = +(5/2) e^2 a^2 sin 2(varpi - Theta)` and `<s'> = +(15 gamma/4) ...` (both were
written with the opposite sign). The thresholds now include J2's mass floor `P_mass`. None of these
changes any constant, power, hypothesis or conclusion of the stated results.

**Strict closure: no.** A read-only join (J2, itself proved-conditional), the periapsis enclosure's
power not improved for generic `e_in`, an open eccentricity-vector bound for small `e_in`, and no
second-agent check.

**Program result and checks.**

    uv run chemlean three_bodies/leaves/h4-k9-uc-rigorous-margin-threshold.chem.py
    -> h4-k9-uc-rigorous-margin-threshold.chem.py: not finished (40 theorems; resting 5 on
       sorry, 27 on assumptions)
    uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-rigorous-margin-threshold.chem.py
    -> the same line, then the five named sorries:
       fall_tracking_estimates_are_taken_from_the_r3_leaf,
       the_deficit_has_a_uniform_power_law_lower_bound,
       a_rigorous_eccentricity_vector_bound_at_power_minus_three,
       the_certified_threshold_is_not_the_true_threshold,
       witness_hit_and_clear_launches_are_not_certified.

The program checks scalar algebra only: the periapsis and LRL identities (carried), the new
total-derivative bookkeeping, the constants `18, 64, 2310, 2661120, 2128, 2663248`, the power
comparison with the old energy bound, the `mu_e^(-1/3)` divergence, the chart singularity
`dq/deps -> -infinity`, the `e^2` harmonic law, and the two-term crossover. It checks no analysis
and no dynamics; those are J1–J8. The float runs of sec 5 are evidence, not proof, and were not
used as premises.
