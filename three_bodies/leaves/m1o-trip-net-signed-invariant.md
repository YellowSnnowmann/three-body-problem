# Lemma m1o-trip-net-signed-invariant (node M1, kind new-math)

Status: **reduced, and the statement as given is corrected.** Alternative (A) is false for the
osculating quantity and (B) is true. Both are proved in the circular coplanar model at first
order in the outer mass. The claim for the normalized (mean) action is not proved and is split
into smaller statements (section 6). Checks: `m1o-trip-net-signed-invariant.chem.py`.

## Joins made by reading, and sources

Joins that no program checks:

- **J1.** The quadrupole tide on the relative vector q of the pair, per unit reduced mass, is
  `U = -c a^2 P2(cos g) / R^3`, with c the outer mass, R the outer distance and g the angle
  between q and the outer direction N. The pair energy `eps = |u|^2/2 - m/r` obeys
  `eps' = -u . grad U`. Textbook. The shares alpha, beta drop out at this order, so equal masses
  are covered.
- **J2.** First order in c: the inner path is the unperturbed circle, the outer path is the
  unperturbed Kepler leg. The `O(c^2)` remainder is not bounded here.
- **J3.** The size of the boundary term (section 4, named `sorry` `boundary_term_dominates`).
- **J4.** Adiabatic invariance with exponentially small error (named `sorry`).
- **J5.** "Leaf 1 trip map T0_2" was not opened. The model here is the one in note 105 sec 1
  (tide `T2`), restricted to circular, coplanar inner motion. No claim is made about the full T0_2.

Sources:

| Source | Status |
| --- | --- |
| Note 108 sec 5 (no sign for the net work over a return) | read |
| Note 105 (net change on draw 1965, torque, `M2`) | read, first half only (sections 1 and 2) |
| Note 109, note 18 | NOT read |
| Neishtadt 1981/84, Landau and Lifshitz sec 49 | recalled, NOT read. Nothing rests on them except the two named `sorry`s. |

A float run is evidence. The one in section 5 is marked as such.

## 1. What is wrong with the statement as given

1. **The osculating `sqrt a` does not telescope.** Over one trip it changes by a boundary term
   of order `S^-3`, not by zero (section 3). So (A) fails for the quantity measured at the two
   crossings. It can hold only for a *normalized* action (the osculating one plus a
   near-identity correction), and that is a different quantity.
2. **A definite sign on K minus Z is impossible at first order.** The first order net change is
   `-K Im(e^(2 i phi0) Z)`, with phi0 the inner phase at launch. Its mean over phi0 is zero
   (section 2). So for every launch where it is not zero, a launch with the other sign exists
   at the same outer data. "A definite sign on K minus Z" is false unless the phase is
   fixed by the set K.
3. **"Exponentially small" is not available at the section.** The adiabatic theorem needs the
   perturbation to switch on and off slowly. A trip starts and ends at the finite radius S where
   the tide is `~ S^-3`, not zero. The exponential statement is about the normal form variable
   only (section 6, part (ii)).
4. **Theta is frame dependent.** With N the moving direction to the outer body, `j . N` changes
   by `j . (N_f - N_i)` at order zero in c, which is geometry and not dynamics. With the outer
   orbit normal as axis, Theta changes by the torque, and for the circular coplanar model the
   first order change of spin is the energy change over n (section 2, item 4). Only that is used.

## 2. The model and the exact first order formula

Circular inner orbit of radius a, mean motion n, in the outer plane. Outer path `(R(t), psi(t))`
on `[0, T]`, `R(0) = R(T) = S`. Inner phase `phi = n t + phi0`, `g = phi - psi`.

    P2(cos g) = (1 + 3 cos 2g)/4                      (checked, exact)
    U = -(c a^2 / (4 R^3)) (1 + 3 cos 2g)
    eps' = -u . grad U = -n dU/dphi = -(3 c a^2 n / (2 R^3)) sin 2g     (J1, circular orbit)

First order in c (J2):

    Delta eps = -(3 c a^2 n / 2) Im( e^(2 i phi0) Z ),    Z = integral_0^T R^-3 e^(i (2 n t - 2 psi)) dt.

Consequences, all proved from this formula:

1. **Zero mean.** The mean over phi0 of Delta eps is zero.
2. **Both signs.** If `Z != 0`, Delta eps equals `-K |Z| sin(2 phi0 + arg Z)`, positive on half of
   the phases and negative on the other half. If `Z = 0` it vanishes for every phase.
   (Chemlean `a_sign_change_needs_only_Z_nonzero`, exact: the linear form takes `+(X^2+Y^2)` and
   `-(X^2+Y^2)` at `(Y, X)` and `(-Y, -X)`.)
3. **sqrt a.** `eps = -m/(2a)` gives `d sqrt a = a^(3/2) d eps / m` (checked), so Delta sqrt a has
   the sign of Delta eps.
4. **Spin.** For a circular orbit `u = n z x q`, hence `u . F = n (q x F)_z` and `eps' = n j_z'`
   (checked). So `Delta j_z = Delta eps / n`: the signs of the energy and the spin changes agree
   at first order, and the Jacobi-like combination `eps - n j_z` is constant to first order.

## 3. Time reversal factorization

The outward and inward legs of an outer Kepler orbit are mirror images about the apocenter.
Put `t = T/2 + tau`, `R(-tau) = R(tau)`, `psi = psi_m + dpsi(tau)` with dpsi odd. Then

    Z = e^(i (n T - 2 psi_m)) * W,     W = 2 integral_0^(T/2) R^-3 cos(2 n tau - 2 dpsi) dtau  (real),

because the integrand over `(-T/2, T/2)` has an even modulus and an odd phase, so the imaginary
part cancels. Hence

    Delta eps = -(3 c a^2 n / 2) W sin(2 g_apo),     g_apo = phi0 + n T/2 - psi_m.

The sign is the product of two factors. W depends on the outer path and n only. `sin 2 g_apo` is
the inner phase at apocenter. So the net change is odd under reversing the phase at apocenter.
It cannot be a Lyapunov function. It does not telescope either, when `W != 0`.

## 4. Size of W (a hand step, J3)

Write `f = R^-3`, `theta = 2 n tau - 2 dpsi`, `theta' = 2 (n - psi') > 0`, `theta(0) = 0`. One
integration by parts gives

    W = 2 f(T/2) sin(theta_f) / theta'_f - 2 integral (f/theta')' sin(theta) dtau
      = 2 S^-3 sin(theta_f) / theta'_f  +  E.

A second integration by parts gives `|E| <= C S^-3 rho` with
`rho = sup (|f'|/f + |theta''|/theta')/theta'`, of the order of the ratio of the inner to the
outer angular rate at the section. The constant is not written out here (`sorry`
`boundary_term_dominates`). This also shows the cause: `Delta eps` is the difference of the
oscillating part `+(3 c a^2 /(4 R^3)) cos 2g` (primitive of `eps'`) between the two ends.

Exact identity behind it (checked, `product_rule_for_the_boundary_term`):

    n rho^3 sin 2g = -(1/2) d/dt(rho^3 cos 2g) - (3/2) rho^4 R' cos 2g + psi' rho^3 sin 2g,   rho = 1/R.

The first term is the boundary term. The other two are smaller by the factor `(rate)/n`.

Consequence, conditional on J3: `W` has the sign of `sin(theta_f)` where
`theta_f = n T - 2 (psi_f - psi_m)`, whenever `|sin theta_f|` exceeds `C rho`. As the trip
duration T changes (through the apocenter radius), `sin theta_f` changes sign, so **both signs of
W occur**, and both signs of Delta eps occur at a fixed inner phase. `W = 0` is possible near
`theta_f = k pi`. This is the exceptional set Z of the statement, but it is not a
rational-start set: it is a codimension one analytic set in the launch data.

## 5. Float evidence (not proof)

Outer Kepler orbit with pericenter 4 and apocenter Rmax, section S = 10, inner a = 1, n = 1.
W by adaptive quadrature against the leading term of section 4 (floats, scratch script, not in
the repo):

    Rmax    W           leading term    sin(theta_f)
     30   -1.02e-03     -1.02e-03        -0.996
     40   +9.92e-04     +9.82e-04        +0.955
     50   -1.45e-04     -0.98e-04        -0.095
     60   +7.14e-04     +7.50e-04        +0.730
     80   -9.90e-04     -9.78e-04        -0.951
    100   -5.28e-04     -4.84e-04        -0.470
    150   +6.01e-04     +6.45e-04        +0.627

W changes sign with Rmax and tracks the leading term. This is evidence for section 4 and
nothing more. It uses the first order formula, not an integration of the three body flow.

## 6. Corrected statement and what is left

**Theorem 1 (proved in the model, given J1, J2).** For the circular coplanar inner orbit and any
outer path, Delta eps and Delta sqrt a at first order in c are `-K Im(e^(2 i phi0) Z)` times a
positive constant. They have zero mean over the inner phase. They are identically zero, or take
both signs on every set of launches closed under `phi0 -> phi0 + pi/2`. A definite sign on a
set of launches is false unless that set fixes the phase. For symmetric legs they are
proportional to `W sin(2 g_apo)`.

**(B) holds.** Take `phi0` and `phi0 + pi/2` at the same outer path with `W != 0`.

**(A) as stated is false.** For osculating `sqrt a` the first value is `O(c a^2 / S^3)` and not
zero, when `W != 0`. It is not exponentially small (it is a boundary term).

Smaller precise statements left, none proved here:

- **(i) Boundary size.** `|E| <= C S^-3 rho` with explicit C (section 4).
- **(ii) Normalized action.** Let `J_K` be the action after K steps of the averaging
  transformation (osculating plus near-identity correction, vanishing in the mean). Then
  `J_K` is constant to all formal orders (the averaged tide has no mean-anomaly dependence, so
  `a' = 0` in the secular system) and `|J_K(T) - J_K(0)| <= C exp(-c T_out/T_in)` is the
  claim of the statement. It is not proved, because the cited theorem needs a perturbation
  that is slowly switched, and the section has size `S^-3`. Open.
- **(iii) Eccentric and non-coplanar inner orbits.** The Fourier sum over the harmonics k then
  replaces the single frequency `2n`; the structure `Im(e^(i k phi0) Z_k)` persists. Not
  carried out.
- **(iv) Second order.** Whether a phase-independent second order drift exists is open. The
  secular quadrupole system conserves a, so such a drift can only come from the boundary and
  from the backreaction on the outer motion.

Hence the answer to the question "propagate by a sum or by a monotone quantity": at the level of
the osculating action neither works. The invariant to use is the normalized one, and its
statement (ii) is the next target.

## 7. Check

`uv run chemlean three_bodies/leaves/m1o-trip-net-signed-invariant.chem.py` passes with two
sorries: `boundary_term_dominates` and
`normalised_action_net_change_is_exponentially_small`.
