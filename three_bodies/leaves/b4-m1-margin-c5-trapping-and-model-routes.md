# Lemma b4-m1-margin-c5-trapping-and-model-routes (serves m1-margin, residuals r34-r37)

Status: **proved-conditional, with route (b) explicitly undecided.** This is a characterisation
leaf, not a closure. For each of the four reduced or refuted routes it states the corrected theorem
and its exact blocker. Routes (a), (c) and (d) have substantive **proved** content, and this version
derives more of it than the previous one: the planar-twist **sign** is now derived from the
derivative numerator instead of assumed, the two natural second integrals are shown to **differ** by
an exact computation, the membership sign-chain halves and the pole values of the floor are checked,
and the textbook sharpness fact J4 is dropped (it is used by no claim). Checks:
`b4-m1-margin-c5-trapping-and-model-routes.chem.py` (44 theorems; **4** named `sorry`; 25 claims rest
on `given` assumptions).

Inventory residual IDs covered: `m1-margin-r34` (Moser trapping), `m1-margin-r35` (spatial
integrability), `m1-margin-r36` (planar twist), `m1-margin-r37` (secular level floor). It supersedes
the four reported leaves `r2-g2-m1-moser-trapping-planar`, `r2-g2-m1-spatial-obstruction`,
`r2-g2-m1-twist-nondegeneracy` and `r2-g2-m1-secular-level-set-floor` only by stating them together
with their blockers. It edits no old leaf and touches no H file.

## Joins made by reading, and sources

Joins that no program checks:

- **J-arccos.** `d/dW arccos W = -1/sqrt(1 - W^2) < 0`. So if `W^2` decreases and `W > 0`, then
  `Dphi = 2 arccos W` increases. Elementary calculus; the prover has `sin`, `cos` and `sqrt` but not
  `arccos`, so this step is by hand.
- **J-deriv.** The exact derivative of the swept angle,
  `dDphi/dell = 2 Num / (M0^2 S sqrt(c0 S - y) (1 - d y))`, `Num = c0 (M0 S + y) - 2 M0 y`, from the
  Binet swept angle `Dphi = 2 arccos W`, `W = (1 - b y)/sqrt(1 - d y)`. The program derives the
  **sign** of `dDphi/dell` from `Num > 0` (`the_swept_angle_derivative_numerator_is_positive`,
  `the_swept_angle_increases_in_the_angular_momentum`); the derivative formula itself is the one
  hand step. The source `r2-g2-m1-twist-nondegeneracy` checks the closed form against a float ODE to
  11 digits (evidence only).
- **J-order.** Lemma B (a commuting family conserves each generator) is one line of Hamiltonian
  mechanics; the order-`tau^2` reading ("the `g`-part of `K_mu` must not depend on `mu`") is by hand.
  The program checks only the algebra of the bracket and of the `tau` bookkeeping.
- **J-levelsign.** `q(x) <= 0` with positive leading coefficient puts `x` between the two real roots,
  so `x >= r_-`. The program checks the level equation, `B - A = -q`, that a level point forces
  `q <= 0`, and the root factorisation.
- **J-membership.** The sign and order chain `r_- > kappa` iff `5 Theta > 3 kappa^2` and
  `F > F_low`. The program checks `q(kappa) = kappa (F - F_low)`, `3 r_- r_+ = 5 Theta`, and the two
  algebraic halves (`r_- r_+ > kappa^2` from `kappa` below both roots, and `kappa^2 > r_- r_+` from
  `kappa` above both); the case split joining them is by hand.
- **J-telescope.** The absolute-value combination in Lemma A/A4: one-step bounds telescope to a sum.
  The program checks the one-step identity, one sign, and the two-trip combinations; the `N`-step
  triangle inequality is by hand.
- **J-J8'.** The first-order reduced planar map is `g' -> g' - Dphi(G) + O(S^-3/2)`. Hand estimate
  of `r2-g2-m1-planar-slow-reduction` section 8, where it is marked "not proved". Named `sorry`.
- **J-model.** The averaged quadrupole flow of `m1o-quadrupole-secular-classification` is the model.
  Named `sorry`.
- **J-4d-sep.** A 2-dimensional invariant torus has codimension 2, and a closed connected
  codimension-2 set does not separate a connected 4-manifold; a one-parameter family would have
  dimension 3 but must close into a Jordan curve in the action plane avoiding every resonance. Hand
  argument, no source read. Named `sorry`.
- **J-NI.** The near-integrable compact-phase model of `r2-g2-m1-spatial-obstruction` is a
  hypothesis about a model, not the real map. Named `sorry`.

Sources.

| Source | Status |
| --- | --- |
| `r2-g2-m1-moser-trapping-planar.md` (all sections) | **read.** Counterexample, Lemma A, Lemma B, Theorem N, planar bracket. |
| `r2-g2-m1-spatial-obstruction.md` (all sections) | **read.** Count, `J.N = H`, Lemma A4, model NI, 4D separation, the quarter-turn model. |
| `r2-g2-m1-twist-nondegeneracy.md` (all sections) | **read.** Spatial twist, swept angle, `Dphi(ell)`, J8'. |
| `r2-g2-m1-secular-level-set-floor.md` (all sections) | **read.** Level equation, floor, membership, margin, pole values. |
| `r2-g2-m1-planar-slow-reduction.md` (sections 1, 2, 8, 9, 10) | **read.** Reduced map, hand sizes, box (K), J8'. |
| `m1o-quadrupole-secular-classification.md` (all sections) | **read.** Frozen-axis model, `Phi`, branches, poles. |
| `CORE-c2-m1.md`, `CORE-c1-drift.md`, `LEAF_B.md`, `CONTINUE.md`, `B-NONH-AUDIT.md` (section 6) | **read.** Core verdicts, tree, residual index. |
| `ROUND2.md` (head, status words, hard-core list) | read. |
| GMPS arXiv:2207.14351 | **not read.** Appears only through `CORE-c2-m1`; nothing here rests on it. |
| Moser twist theorem, Herman 1983, Arnold 1964, Nekhoroshev, Cheng-Wang, Alexander duality, Kozai/Lidov, Hairer-Lubich-Wanner | recalled, **not read.** Used only as consumer names inside named `sorry`s. Nothing rests on them. |

No float is used as proof. The float ODE and grid checks quoted from the source leaves are marked
there as evidence; nothing here rests on them.

## 0. The verdict in short

1. **(a) r34.** The abstract kick-then-shear family does exhaust trapping: for the twist-nondegenerate
   `H = G^2/2` it refutes "all trips" for every `O(S^-3)` remainder, with an orbit that leaves a
   strip in about `S^3` steps. The extra structure that is *proved* to trap for all trips is a
   **commuting family** (an exact common integral, Lemma B) or a **restriction on the sequence**
   `mu_n` making the kicks summable (Lemma A); the counterexample shows no shape-only structure can,
   but it does not prove these two are the only possible ones (section 2.2). Neither is a property of
   the class, and the real planar generators are not commuting at leading order (route (c)). This is
   the exact blocker for r34.
2. **(b) r35.** The spatial slow space is 4-dimensional, the identity `J.N = H` holds exactly at a
   crossing, a finite-horizon confinement (Lemma A4) is proved, and the two natural second integrals
   `H = J.N` and `K = |ell|` are shown to be **different functions of the state** (a quarter turn of
   the axis changes `H` by order one and fixes `|ell|`). **Integrability and Arnold diffusion of the
   real 4D return map are not decided.** The blockers are named: no exact second integral, `J-NI` is
   a model hypothesis, and 2-tori do not separate 4D.
3. **(c) r36.** The **fixed-axis** planar twist is proved, and the **sign** is now derived, not
   assumed: the exact swept angle `Dphi(ell)` is strictly increasing in `ell` (its derivative
   numerator `Num > 0`), so `dDphi/dG < 0` (size `S^-1/2`). The bridge to the true map, join J8', is
   a hand estimate and stays a named `sorry`.
4. **(d) r37.** The **fixed-axis** quadrupole secular floor is proved (level sign, `x >= r_-`, the
   pole values `r_- = T` at `Phi_p` and `r_- = min(1, 5 Theta/3)` at `Phi_s`, the membership test
   `5 Theta > 3 kappa^2` and `F > F_low`). How far the real three-body flow stays from this model is
   **not bounded here**: the floor is a target set for the drift, not a real-flow floor.

Strict closure fails: four named `sorry`s and the hand joins above remain, and route (b) is undecided.

## 1. Notation and the four corrected statements

Data as in `CORE-c2-m1.md` and `LEAF_B.md`: masses, gravity `G = 1`, hit distance `d > 0`, energy
`E < 0`, `NOHIT(d)`, far body at `R = |Y|`, turn `n` at radius `R_n`, margin `u_n = I(t_n) - E`. On
M1 the nearest pair is fixed; `u_n R_n / B` is sandwiched between positive constants, so M1 for one
orbit is `sup_n R_n < infinity`.

The four corrected statements, proved or blocked below:

- **A (r34).** For every `l` there is a family of exact area-preserving maps `T_n` of the annulus,
  each `exp(tau_n X_H) + O(S^-3)` in `C^l` with `H = G^2/2` twist-nondegenerate, and an orbit that
  leaves any `G`-strip of width `< 1/2` in about `S^3` steps; all-trip confinement needs a commuting
  family or a sequence restriction.
- **B (r35).** The real spatial slow space is 4D; `J.N = H` at a crossing; the finite horizon
  `|H_N - H_0| <= |J| sum delta_n + c N S^-5/2`; and `H = J.N` and `K = |ell|` differ as functions.
  Integrability/diffusion undecided.
- **C (r36).** The fixed-axis outer swept angle obeys `dDphi/dell > 0` under the box, hence
  `dDphi/dG < 0`; J8' is the unproved bridge to the true planar map.
- **D (r37).** On the fixed-axis model the level floor and its rational membership test hold; the
  real-flow distance to the model is not bounded here.

## 2. Route (a): the kick-then-shear family exhausts abstract trapping (r34)

### 2.1 The refutation (proved)

The setting is `T x [-2, 2]` with form `dG ^ dg`, `H = G^2/2` (twist `H'' = 1`), so the time-`tau`
map is the shear `phi(G, g) = (G, g + tau G)`. Let `chi` be a smooth cutoff equal to one on
`|G| <= 3/2`. Put `K_n(G, g) = chi(G) cos(g - theta_n)` and `T_n = phi o exp(tau^2 X_{K_n})`.

- **Exact and close.** Each `T_n` is exact area-preserving (a composition of Hamiltonian flows; the
  kick is `dG/dt = sin(g - theta_n)`, `dg/dt = 0` on the plateau). On `|G| <= 3/2` the difference
  from the shear is `(tau^2 s, tau^3 s)`, `s = sin(g - theta_n)`, so in `C^l` it is `O(tau^2) =
  O(S^-3)` (checked: `closeness_to_the_shear_is_order_tau_squared`).
- **The orbit.** Start at `(1/2, g0)` and choose `theta_n = g_n - pi/2`, so `sin = 1`. The recursion
  is `G_{n+1} = G_n + tau^2`, `g_{n+1} = g_n + tau G_{n+1}`, with closed forms
  `G_n = G0 + n tau^2`, `g_n = g0 + tau (n G0 + tau^2 n(n+1)/2)` (checked:
  `kick_then_shear_orbit_obeys_the_recursion`).
- **Energy.** `H(x_n) - H(x_0) = n tau^2 G0 + n^2 tau^4/2` (checked:
  `energy_change_along_the_orbit`). With `G0 = 1/2`, any `n` with `n tau^2 >= 1/2` has `G_n >= 1`
  (checked: `exit_step_count`). Since `tau = c_* S^-3/2`, that is `n ~ S^3`.
- **No common integral.** At the first such `n`, `H` has risen by at least `3/8` (checked:
  `no_common_conserved_quantity_within_a_sixteenth`). For any `F` with `|F - H| <= 1/16`, `F` has
  risen by at least `3/8 - 2/16 = 1/4` (checked:
  `a_function_within_a_sixteenth_of_H_rises_by_a_quarter`). So no `F` within `1/16` of `H` is
  conserved to `C S^-K` for any `K > 0`. One orbit is enough to refute "every orbit".

The convergent variant replaces `sin(g - theta_n)` by `a_n sin(g - theta_n)`, `a_n = (n+1)^-1/2`; it
still escapes, after about `S^6` steps. If `sum a_n < infinity` the drift is bounded. This is the
dichotomy used in 2.2; the program checks the one-step arithmetic of the convergent glide
(`a_summable_weight_keeps_the_orbit_in_a_strip`). Moser cannot repair it: the limit is the shear, which
has no isolated invariant curves, and the `T_n` are not iterates of any one map. (The limit-curve
statement is by hand; no source read.)

### 2.2 The characterisation: which extra structure traps (proved, with J-order)

Two mechanisms give "all trips" in this abstract class; nothing that depends only on the shape
`(H, size)` does. The two are sufficient (proved); the counterexample shows no shape-only structure
suffices, which is the content the task asks for. It does not prove the two are *necessary*: a
general non-commuting structure could also trap, and the question is not well-posed until "extra
structure" is defined. What the counterexample does establish is that any all-trip structure must be
extra to the shape `(H, size)`; the two mechanisms are the ones shown to work here.

**Mechanism 1, a commuting family (exact common integral).** If the step generators `A_mu` satisfy
`{A_mu, A_nu} = 0` for all `mu, nu`, then `F = A_{mu_0}` is conserved by every `T_mu`, hence by every
composition, for every sequence and every `N` (`d/dt F(exp(t X_{A_mu}) x) = {F, A_mu} = 0`). The
determinant form is checked: for `A_mu = F w + U v`, two generators commute iff the ratios `F/U`
agree (`bracket_of_two_combinations_is_a_determinant`). The order-`tau^2` condition is
`{H, K_nu - K_mu} = 0`: the `g`-dependent part of `K_mu` must not depend on `mu` (the `tau`
bookkeeping is checked, `leading_commutator_is_order_tau_cubed`; the reading and the vanishing step
`H'(G) d_g(K_nu - K_mu) = 0` when `d_g K` is `mu`-independent are J-order, checked in form by
`the_leading_commutator_vanishes_when_the_g_parts_agree`). A single fixed map (all `T_n` equal) is
the classical case in which the KAM circles of one map can trap; it is a one-element commuting
family, so mechanism 1 covers it.

**Mechanism 2, a restriction on the sequence (summable loss).** Write `T_n = phi_n o E_n` with
`|E_n x - x| <= delta_n`. If `H = H(G)` with `|H'| <= Lam`, then for an orbit in the region
`|H(x_N) - H(x_0)| <= Lam sum_{n<N} delta_n`. The one-step identity and one inequality are checked
(`one_degree_of_freedom_difference_of_energies`,
`one_step_energy_difference_is_at_most_Lam_times_step`); the two-trip combination is checked
(`the_telescoping_loss_over_two_trips`); the `N`-step triangle inequality is J-telescope. So if
`sum delta_n < infinity` the orbit is trapped with loss `Lam sum delta_n`; if the `mu_n` drift is
summable (J-A' in the source), that is the second mechanism.

**Nothing else works.** The counterexample keeps `H` and the `O(S^-3)` size fixed and still escapes,
so no structure depending only on `(H, size)` traps. The extra structure must constrain the
*sequence* (`mu_n` or the generator family), which is exactly what the abstract class leaves open.

**The exact blocker for r34.** In the real planar reduction the generators are *not* commuting at
leading order: the ratio of the two excursion integrals `U/F = 3S/(1 + 2 mu)` depends on `mu`
(route (c), and `r2-g2-m1-moser-trapping-planar` section 6). And `mu_n` is a function of the state
of the autonomous 4D return map, case (iii) of Q2, not an external structured sequence. So neither
mechanism is available, and the abstract trapping route cannot close M1. A proof of M1 must bound
the state-determined `mu_n` drift (route (b)) or find an exact integral of the real map.

## 3. Route (b): spatial integrability and diffusion (r35)

### 3.1 What is proved

- **The count.** Jacobi phase space is 12-dimensional. Fix `J` (3), quotient the stabiliser `SO(2)`
  of `J` (1), fix `E` (1), cut at `R = S` (1), remove the fast pair `(L, l)` (2):
  `12 - 3 - 1 - 1 - 1 - 2 = 4`. The planar slow space is `8 - 1 - 1 - 1 - 1 - 2 = 2`; the two extra
  dimensions are the out-of-plane spin `H = j.N` and its node `h` (checked:
  `spatial_slow_space_has_dimension_four`, `planar_slow_space_has_dimension_two`,
  `the_extra_two_dimensions_are_the_node_pair`). So the planar 2D map is the invariant slice
  `H = 0`, not a limit.
- **The exact identity.** At a crossing `N = Y/R` and `ell = mu_o Y x Y'` is perpendicular to `Y`,
  so `ell.N = 0` and `(G + ell).N = G.N`, that is `H = J.N` exactly (checked:
  `frozen_axis_integral_equals_total_spin_along_the_axis`).
- **The two candidate integrals differ (checked).** On the model of `r2-g2-m1-spatial-obstruction`
  section 4: `J = (0,0,jz)`, `ell/|ell| = (0,3/5,4/5)`, `N_0 = (1,0,0)`. A quarter turn of `N_0`
  about `ell` gives `N_1 = ell x N_0 = (0,4/5,-3/5)`, so `H = J.N` goes from `0` to `-(3/5) jz`
  while `|ell| = 1` is fixed (the turn is about `ell`). Thus `H = J.N` and `K = |ell|` are different
  functions of the same state (checked:
  `rotating_the_polar_axis_changes_the_frozen_axis_integral`). This is the exact statement that the
  frozen-axis integral and the averaged outer spin are not the same second integral.
- **The finite horizon (Lemma A4).** Suppose the leg map changes `H` by at most `c S^-5/2` and the
  peak axis moves by `|N_{n+1}^eff - N_n^eff| <= delta_n`. Then
  `|H_N - H_0| <= |J| sum_{n<N} delta_n + c N S^-5/2`. The step `|J.dN| <= |J| |dN|` is the Lagrange
  identity, checked exactly (`lagrange_identity_for_axis_drift`); the two-trip telescoping is checked
  (`the_axis_drift_over_two_trips_telescopes`); the `N`-step sum is J-telescope. So if
  `delta_n <= delta`, `H` moves by less than `eta` for `N <= eta/(|J| delta + c S^-5/2)` trips.

### 3.2 What is not decided, and why

**Integrability of the real 4D return map and Arnold diffusion are not decided.** The statement is
only partly well-posed; the exact blockers:

1. **No exact second integral.** There are two approximate integrals, `H = j.N_eff` (valid on one
   leg) and `K = |ell|` (valid after averaging over the apse angle). Section 3.1 shows them to be
   different functions (a quarter turn of the axis changes `H` by order one and leaves `|ell|`
   fixed). Which regime the real orbit is in is decided by the apse turn `beta_n` across the compact
   phase, which is node S2, open. Nothing in the repository bounds `beta_n`.
2. **KAM does not separate.** In 4D an invariant 2-torus has codimension 2, and a closed connected
   codimension-2 set does not separate a connected 4-manifold; a separating set needs dimension 3.
   A one-parameter family of tori has dimension 3, but it is a strip over a curve in the action
   plane, and to close up that curve would have to be a Jordan curve avoiding every resonance, which
   no such curve does. This is a hand argument (J-4d-sep, named `sorry`), not a checked theorem and
   without a reference read.
3. **The model is a hypothesis.** Model NI (`psi' = psi + Delta(K) + O(tau)`, a leg map analytic in
   `psi`) is `J-NI`, a hypothesis about a model, not the real map. The twist `Delta'(K) != 0` and
   the size of the error are unknown for the real compact phase.
4. **Diffusion unproved.** Arnold diffusion in 2-dof near-integrable maps is expected near
   resonances (recalled, not read). No mechanism is proved for this map, and no exact integral is
   proved to exist or not to exist.

So route (b) delivers the **weaker confinement statement** of 3.1 and nothing stronger. This is not
a reduction to a smaller open statement about the *real* map: it is the honest limit of the
perturbative method. Deciding integrability needs either an exact integral or a non-perturbative
mechanism; neither is in hand.

## 4. Route (c): the planar twist and J8' (r36)

### 4.1 The exact swept angle (proved from the fixed-axis model)

Per unit mass the outer relative orbit has `ell = (J-G)/mu_o > 0` (prograde; the retrograde case is
the mirror), energy `eps_o < 0`, gravity `M0`. Binet `u = 1/R` solves `u'' + u = M0/ell^2`, so
`u = (M0/ell^2)(1 + e cos(phi - omega))` with `e^2 = 1 + 2 eps_o ell^2/M0^2 = 1 - d y`, where
`y = ell^2`, `d = -2 eps_o/M0^2`. At the crossing `R = S`, `u = 1/S`, so `cos(phi_0 - omega) = -W`
with `W = (1 - b y)/sqrt(1 - d y)`, `b = 1/(M0 S)`. The swept angle out to apocentre is `arccos W`,
and out and back is

    Dphi(ell) = 2 arccos W,    W = (1 - b y)/sqrt(1 - d y),    y = ell^2.        (J-derive)

Also `c0 = 2 eps_o S + 2 M0 = c + ell^2/S` and `d = (2 M0 - c0)/(M0^2 S)` (checked:
`energy_and_crossing_speed_relation`).

### 4.2 The derivative sign (proved), derived not assumed

Differentiate `W^2 = (1 - b y)^2/(1 - d y)`:

    d(W^2)/dy = (1 - b y)[(d - 2b) + b d y]/(1 - d y)^2,
    M0^3 S^2 [(d - 2b) + b d y] = y (2 M0 - c0) - c0 M0 S.                       (checked:
    swept_angle_monotonicity_numerator)

So `d(W^2)/dy = -(1 - b y)(M0 S c0 - y(2 M0 - c0))/(M0^3 S^2 (1 - d y)^2)`. Under the box (K),
`c_- <= S R'^2 <= c_+ < M0`, and `c0 = c + ell^2/S > c_- > 0`. If `2 y < S c0` then
`y(2 M0 - c0) < 2 M0 y < M0 S c0` (checked:
`swept_angle_increases_while_ell_squared_is_small`). With `1 - b y > 0` (crossing inside apocentre,
true for `ell <= H_B` and `S` large), `d(W^2)/dy < 0`. Then `W > 0` decreases, so `arccos W`
increases (J-arccos), and `Dphi` increases in `y`, hence in `ell` (for `ell > 0`).

**The sign, from the derivative numerator (new).** Writing the derivative as
`dDphi/dell = 2 Num / (M0^2 S sqrt(c0 S - y) (1 - d y))` (J-deriv) with
`Num = c0 (M0 S + y) - 2 M0 y = M0 (c0 S - 2 y) + c0 y`, the numerator satisfies `Num > 0` under
the box (checked: `the_swept_angle_derivative_numerator_is_positive`); the denominator is positive
because `c0 S - y > 0` and `1 - d y > 0` (the hand hypothesis `Den > 0` of
`the_swept_angle_increases_in_the_angular_momentum`). Hence
`dDphi/dell > 0` (checked: `the_swept_angle_increases_in_the_angular_momentum`) and

    dDphi/dell > 0,    and    dDphi/dG = -(1/mu_o) dDphi/dell < 0.                (checked:
    planar_twist_derivative_is_negative)

The planar rotation-number derivative `d rho_pl/dG = -(1/(2 pi)) dDphi/dG = (1/(2 pi mu_o))
dDphi/dell` is positive (checked: `planar_rotation_number_derivative_is_positive`), of size
`S^-1/2`, against the kick of size `S^-3/2`; the ratio is `S^-1`. The only non-algebraic step left
is J-deriv itself.

### 4.3 The join J8' is replaced by a precise conditional

The statement "the true reduced planar map is `g' -> g' - Dphi(G) + O(S^-3/2)`" is J8', a hand
estimate of `r2-g2-m1-planar-slow-reduction` section 8, where it is explicitly "not proved". The
blocker is that `g' = arg(A) - arg(Y)`, and the pair's eccentricity direction `arg(A)` moves by
`O(S^-3/2)` over a leg (tide `O(S^-3)` times time `S^{3/2}`), which is the size of the kick, while
the identification of the reduced map's `g'` coordinate must also be carried through the compact
phase `C` (node S2). This leaf does **not** prove J8' and does not treat it as proved. It replaces
it with:

> **Conditional C'.** If the true first-order planar return map differs from the fixed-axis shift
> `g' -> g' - Dphi(G)` by `O(S^-3/2)` in the sense of section 8, then its rotation-number
> `G`-derivative is strictly positive of size `S^-1/2`, and the fixed-axis map is a positive twist.

So r36 is **proved for the fixed-axis model (including the sign) and open for the true planar map**;
the open part is J8' plus the compact-phase identification.

## 5. Route (d): the secular level-set floor (r37)

### 5.1 The floor on the fixed-axis model (proved)

Write `x = 1 - e^2`, `Theta = h^2`, `s = sin^2 omega`, and
`Phi = -5 + 6x - 3 Theta + 15(1-x)(1 - Theta/x) s`, with `Phi_p = 3 Theta - 5`,
`Phi_s = 1 - 3 Theta`, `S = 10 + 12 Theta - F`, `q(x) = 9x^2 - S x + 15 Theta`, roots
`r_{-,+} = (S +/- sqrt D)/18`, `D = S^2 - 540 Theta`.

- **Level equation.** Multiplying `Phi = F` by `x > 0` gives `x(Phi - F) = s B - A` with
  `B = 15(1-x)(x - Theta)`, `A = x(F + 5 + 3 Theta - 6x)`; and `B - A = -q(x)` (checked:
  `level_equation_is_s_B_minus_A`, `B_minus_A_is_minus_q`).
- **Sign.** On a level with `0 <= s <= 1` and `B > 0`, `A = sB` gives `B - A = (1-s)B >= 0`, so
  `q(x) <= 0` (checked: `point_on_level_forces_q_nonpositive`). With positive leading coefficient
  `x` lies between the real roots, so `x >= r_-` (J-levelsign). Since `e^2 = 1 - x`,
  `e^2 <= 1 - r_-`, that is `e <= e_max = sqrt(1 - r_-)`.
- **The floor.** Along the model orbit `a(1 - e) >= a(1 - e_max)`. The program checks
  `1 - x <= 1 - r_-` from `x >= r_-` (`floor_on_the_level_is_a_times_one_minus_emax`); the monotone
  step `e <= e_max => 1 - e >= 1 - e_max` is elementary.
- **Pole values (new).** At the coplanar level `F = Phi_p`, `q(x) = 9(x - Theta)(x - 5/3)`, so
  `r_- = Theta` (checked: `q_factorises_at_the_coplanar_level`). At the separatrix level
  `F = Phi_s`, `q(x) = 9(x - 1)(x - 5 Theta/3)`, so `r_- = min(1, 5 Theta/3)` (checked:
  `q_factorises_at_the_separatrix_level`). At the Kozai level `F = Phi_K` the product of roots gives
  `r_- = sqrt(5 Theta/3)`.

Note: the floor bound is a statement about the **level**, not about a single orbit, so it does not
need the textbook fact that a regular compact level component of a 1-dof flow is one orbit. That
fact would only give sharpness (that equality is attained), and nothing here rests on it.

### 5.2 The rational membership test and margin (proved)

The roots of `q` satisfy `9(r_- + r_+) = S` and `9 r_- r_+ = 15 Theta`, so `q(x) = 9(x-r_-)(x-r_+)`
(checked: `q_factors_with_its_roots`) and `3 r_- r_+ = 5 Theta` (checked:
`product_of_roots_is_three_kappa_squared_threshold`). Put `kappa = 1 - (1 - d/a)^2` and
`kappa F_low = 10 kappa - 9 kappa^2 + (12 kappa - 15) Theta`. Then

    q(kappa) = kappa (F - F_low).                                                 (checked:
    q_at_kappa_is_kappa_times_F_minus_Flow)

With `q(kappa) = 9(kappa - r_-)(kappa - r_+)`, the sign chain (J-membership) gives: the floor
`a(1 - e_max) > d` (i.e. `r_- > kappa`) holds iff

    5 Theta > 3 kappa^2    and    F > F_low(Theta).

The two algebraic halves of the chain are checked: `r_- r_+ > kappa^2` when `kappa` lies below both
roots (`product_of_two_factors_exceeds_the_square`, then
`kappa_below_both_roots_forces_five_T_above_three_kappa_squared`), and `kappa^2 > r_- r_+` when
`kappa` lies above both (`the_square_exceeds_the_product`, then
`kappa_above_both_roots_forces_five_T_below_three_kappa_squared`). Both tests are rational, with no
square root and no quantifier elimination. The margin `eta = a(1-e_max)-d` is positive exactly on
this set, and for a compact `K` inside it the minimum is positive. This is the floor as a statement
about the **model flow on each level**: `Theta`, `F`, `a` are conserved there.

### 5.3 How far the real flow stays from the model

**Not bounded here.** The model is the averaged quadrupole with frozen axis. The real three-body
flow differs by three effects, none controlled in this leaf:

1. the fast pair oscillation: an averaging remainder of order `eps/n` per orbit, not controlled
   (`m1o-quadrupole-secular-classification` section 8, item 2);
2. the slow motion of the axis `N` (the frozen-axis model fixes it; the real axis turns by
   `O(S^-1/2)` per excursion);
3. a drift of the semi-major axis `a` (the drift lemma DR), so the floor uses the current `a`, not a
   constant `a_0`.

So the correct reading is: the **model gap is a target** `a(1 - e_max)`, the true inner gap is at
least the model gap minus a tidal correction of order `eps`, and the correction is **not bounded in
this leaf**. The floor is not a real-flow floor. The exact blocker for r37 is join J-model (the
averaged flow *is* the model) plus an unbounded adiabatic remainder: DR must bound the move of
`(Theta, F, a)` per return before the membership test says anything about the real orbit.

## 6. What each route gives the parent, and what blocks it

| Residual | Corrected theorem | Proved part | Exact blocker |
| --- | --- | --- | --- |
| r34 Moser trapping | A: refutation + characterisation | counterexample orbit, energy, telescoping, commuting-family and sequence dichotomy | real planar generators do not commute at leading order; `mu_n` is state-determined (Q2 iii); needs r35 or an exact integral |
| r35 spatial integrability | B: count + `J.N=H` + Lemma A4 + integrals differ | 4D count, exact identity, finite horizon, quarter-turn difference | integrability/diffusion undecided: no exact integral, J-NI is a model hypothesis, 2-tori do not separate 4D, apse turn `beta_n` is S2 |
| r36 planar twist | C: fixed-axis swept-angle twist | `Dphi'(ell)>0` (sign derived), `dDphi/dG<0`, `rho_pl'(G)>0` | J8' (reduction accuracy) and the compact-phase identification of `g'` are hand, not proved; true-map twist open |
| r37 secular floor | D: fixed-axis level floor | level sign, `x>=r_-`, pole values, membership `5Theta>3kappa^2`, `F>F_low` | J-model plus unbounded adiabatic remainder: real-flow distance to the model not bounded; DR needed |

Cross-node dependencies. r34 and r36 both need the computed size `S^-1/2` of the swept angle, which
is fixed-axis here. r35 needs the apse turn `beta_n`, node S2. r37 needs DR and J1. None of these is
discharged here. Where an outside-H theorem needs H, this leaf states the interface only and touches
no H file.

## 7. Checks

`uv run chemlean b4-m1-margin-c5-trapping-and-model-routes.chem.py` runs 44 theorems and reports
`not finished (44 theorems; resting 4 on sorry, 25 on assumptions)` — "not finished" because of the
four named `sorry`s, not a failed theorem.

`uv run chemlean --sorries b4-m1-margin-c5-trapping-and-model-routes.chem.py` lists exactly four:

1. `invariant_two_tori_do_not_separate_four_space` (J-4d-sep);
2. `compact_phase_near_integrable_model` (J-NI);
3. `first_order_planar_map_shift_is_the_swept_angle` (J8');
4. `averaged_quadrupole_flow_is_the_model` (J-model).

No other file was edited. The owned program passes `ruff check` and `ruff format --check`. Full
tests, repo-wide ruff, and `--sorries` on `general_theorem.chem.py` were not run (they belong to
the final judge).

## Not done here

- Route (b) does not decide integrability or Arnold diffusion; it proves only the finite horizon and
  the exact difference of the two approximate integrals.
- J8' and the compact-phase identification of `g'` are not proved; the fixed-axis twist is.
- The distance of the real three-body flow from the averaged quadrupole model is not bounded.
- No rational start is placed in or out of M1 by this leaf. Nothing is joined into
  `general_theorem.chem.py`.
