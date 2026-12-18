"""Lemma b4-t-termination-validation-substrate (group t-termination; residuals r57, r62).

Status: proved-conditional.  This is the validated-enclosure substrate behind node T: the uniform
transversality bound on the exit of a *family* of launches, the exact propagation from a rational
start to the section (including boundary starts), and the P1 certified prefix (`CERT`).

This pass audits the previous pass (the same two files) and corrects four defects; it does not
repeat the previous assembly.

* *Defect 1 (width story).*  The previous pass machine-checked `w' = A w + b` with `A > 1` and the
  geometric closed form `w_k <= w_0 A^k + b (A^k - 1)/(A - 1)`, then read `A >= 2` as "the width
  halves each step".  That is backwards: `A > 1` makes the width **grow**.  The two claims are
  inconsistent, and neither is the true width recursion.  The decay of an enclosure width does
  **not** come from a constant factor `A`; it comes from the *guard* `w <= rho` bounding the
  interval-width coefficient (`G_k = A + kap w_k <= A + kap rho = E`) together with `b -> 0`.
  This leaf retracts the growth-as-decay remark (`a_growing_recursion_does_not_shrink_the_width`
  makes the direction exact) and replaces the width section with the corrected guarded recursion
  of `r2-g10-textbook-validated-enclosure-width` and
  `b4-t-termination-b4-exact-validation-substrate` (both read), whose discrete core is
  machine-checked here (`C4` group).
* *Defect 2 (citation).*  The previous markdown attributed `w_N <= exp(L T)(eps_0 + C h^p T)` as "a
  hand proof in `p1`".  The literal `exp(L T)` form is **refuted** (`r2-g10`, read), and `p1`'s own
  section 4.5 says the enclosure-width step is a gap, not a hand proof.  The corrected form carries
  the extra `kap rho` term.  This leaf cites both honestly.
* *Defect 3 (section identity).*  The previous hand join wrote "`D = r_k = |x_k - c_ij|`", which
  conflates the largest *pairwise* gap `D = max(r_12, r_13, r_23)` with the *Jacobi* radius
  `Phi_k = |x_k - c_ij|`.  These are different functions.  The exact relation, from
  `b4-m2-transfers-a9-exit-section` (read), is `Phi_k <= max(r_ik, r_jk) <= D` and
  `D <= Phi_k + r_ij`.  This leaf states it with that bookkeeping and does not identify the two.
* *Defect 4 (vacuous certificate).*  The previous "Proposition A'" ("a certificate lying in
  `(-inf, -v0] union [v0, inf)` IS such a floor") is a restatement of the floor it certifies.  The
  real content is whether a floor exists *uniformly* over a family of launches, and that is a
  coverage statement of the same shape as T3: it needs a non-grazing decision for a continuum.  This
  leaf states it as the precise obstruction (`A4`, `A5`, and section 3 of the markdown) and claims
  only a finite-cover check (A5), not existence.

What is *proved* here (machine-checked, no `sorry`, only `given` / case assumptions):

  A. The uniform transversality bound.
     A1. A certified interval lower bound `lo >= v0 > 0` for the section derivative `D'` at the
         exit forces `D' >= v0`.
     A2. `|dD| <= G` and `D' >= v0 > 0` give `|dD| / D' <= G / v0`: the exit-time response.
     A3. `dP = dPhi + dY * dtau`, `|dPhi| <= G`, `|dY| <= V`, `|dtau| <= T` give `|dP| <= G + V T`.
     A4. A model family with exit derivative `1/k` has `D' > 0` at every member and no positive
         uniform floor: uniform positivity over a family is a real hypothesis.
     A5. A finite cover, each box certified with a floor `>= v0 > 0`, carries one uniform floor
         `>= v0` (`repeats` on the running minimum): the certificate of A5 is finitely checkable.
  B. Exact propagation from the rational start to the section.
     B1. One coordinate of a relative position moves by at most twice the box radius.
     B2. A three-component relative displacement in a box of radius `delta` has `|w|^2 <= 12
         delta^2`, i.e. the gap moves by at most `2 sqrt(3) delta`.
     B3. The Picard box inclusion needs `eps + h F <= rho` (the start radius is spent).
     B4. A gap the enclosure leaves above `d` is a true gap above `d`.
     B5. `rho = |q|^2` has `rho' = 2 q.v` and `rho'' = 2(|v|^2 + q.a)`: a periapse is a polynomial
         sign condition.
     B6. With `rho'' > 0` throughout, `rho'` has at most one zero in the step (at most one pass).
     B7. At a boundary start (`R(0)^2 = S0^2`, so `R(0) > 0`) the direction `R'(0) = (Y.V)/R(0)`
         has the sign of the rational `Y.V`: outward, inward, or grazing, decided exactly.
  C. The P1 certified prefix (`CERT`).
     C1. The prefix floor: every step box above `d` keeps the true gap above `d` on `[0, T]`.
     C2. The pass counter advances by exactly one per certified periapse.
     C3. The bare growth recursion `w' = A w`, `A >= 2`, keeps `w >= w_0` (**retraction** of the
         "halving" remark; the direction is growth).
     C4. The corrected guarded width recursion (the extra interval-width term `kap w`): the
         invariant stays in the guard (`invariant_stays_in_the_guard`), the guard gives the growth
         factor (`the_guard_gives_the_growth_factor`), the recursion over all `n` steps
         (`guarded_width_recursion_up_to_n`), and rounding alone forces any fixed `n eps` to pass
         every bound (`rounding_alone_forces_n_eps`).
     C5. A run with step floor `h > 0` has at most `T / h + 1` steps.

Named `sorry`s (all textbook; hand proof or textbook name in the markdown):
  `validated_step_existence_and_inclusion` (Picard-Lindelof),
  `the_interval_extension_encloses_the_range` (interval analysis),
  `the_validated_step_width_has_the_guarded_order` (the corrected Gronwall / Taylor model form,
  *not* the refuted literal `exp(L T)` form),
  `the_flow_is_lipschitz_on_a_compact_collision_free_tube`,
  `the_analytic_implicit_function_theorem_gives_the_exit_map`,
  `spatial_kustaanheimo_stiefel_regularisation`.
Since 2026-12-17 `interval_newton_isolates_the_crossing_time` is no longer a sorry here: it calls
the theorem of the same name and claim in `p1-certified-prefix-crossing-time`, which calls
section 3 of `b4-f-foundations-validated-tracking` (checked) and that program's J2, J4 and J5
(named sorries there). So `--sorries` lists 9: the 6 above and those 3.

Joins made by reading (no program checks them; the markdown lists all of them): the label-free
section `D = max(r_12, r_13, r_23)` of `b4-m2-transfers-a9-exit-section` is continuous, so the
hysteresis jump intervals are empty (the label-free choice); the exit lies in a strict-far label
chamber where the fixed-binary Jacobi radius `Phi_k` is analytic and `D = Phi_k` up to the inner
gap `r_ij`; the transverse exit derivative `dtau.v = -(grad D . DPhi . v)/D'`; J-IN (2026-12-17):
the interval-Newton step here is the claim of `p1-certified-prefix-crossing-time`, with
g = rho - S0^2, rho = R^2, so g' = rho' (one function, two names), the certified positive sign of
g' is its enclosure bound lo > 0 on the step, and the crossing step is the one where the
enclosure of g changes sign (markdown section B).

Sources, read status: `LEAF_B.md`, `CONTINUE.md`, `CORE-c4-t3.md`, `three_bodies/leaves/README.md`,
`three_bodies/leaves/ROUND2.md`, `t2-dovetail-semidecision`, `t2-finite-checkability-of-witnesses`,
the leaves `p1-certified-prefix`, `a7-section-propagation`, `s2-transversal-exit-section`,
`b4-m2-transfers-a9-exit-section`, `r2-g10-textbook-validated-enclosure-width`, and
`b4-t-termination-b4-exact-validation-substrate`: read in full or in part as marked in the markdown.
Moore (Interval Analysis), Lohner 1987, Tucker 2011, Neumaier 1990, Hartman, Coddington-Levinson,
Kustaanheimo-Stiefel: **named, not read**.  Nothing here rests on their wording.  No float run is
used; no value here is a float guess.
"""

from totum import *

# The interval-Newton step (J-IN): the same claim as in this P1 program, which calls section 3 of
# b4-f-foundations-validated-tracking. Nothing uses this program, so this makes no `use` circle.
_crossing = use("p1-certified-prefix-crossing-time")

# ==================================================================================================
# A. The uniform transversality bound on the exit of a family of launches
# ==================================================================================================
# At an outward exit of the label-free section D = S0 the true derivative is D' > 0.  D' > 0 at one
# launch gives nothing uniform over a family: the infimum can be 0 (A4).  The usable statement is:
# a *certified* lower bound v0 > 0 forces D' >= v0 (A1); then the exit-time and exit-state maps are
# Lipschitz with the constants G / v0 and G + V G / v0 (A2, A3); and a finite cover carries one
# uniform floor (A5).  Whether such a cover exists for a continuum of launches is NOT claimed: it is
# the coverage obstruction of section 3 of the markdown (the same shape as T3).

lo, v0, Ddot = [unknown(n) for n in ("lo", "v0", "Ddot")]
dD, G, V, dP, dPhi, dY, dtau, T = [
    unknown(n) for n in ("dD", "G", "V", "dP", "dPhi", "dY", "dtau", "T")
]


@theorem
def a_certified_derivative_floor_is_a_lower_bound():
    """The interval enclosure of D' at the exit is [lo, hi] with lo >= v0 > 0.  The true D' lies in
    it, so D' >= v0: the derivative floor is certified, not assumed.  (Soundness of the interval
    lower bound; the range-enclosure property is the named step of section D.)"""
    with given(v0 > 0, lo >= v0, lo <= Ddot):
        return show(Ddot >= v0)


@theorem
def the_exit_time_response_is_the_flow_bound_over_the_derivative_floor():
    """|dD| <= G (D moves by at most G along a perturbation) and D' >= v0 > 0 give
    |dtau| = |dD| / D' <= G / v0.  This is the exit-time Lipschitz constant of the family.  D' > 0
    is the certified floor of A1 (no grazing)."""
    with given(v0 > 0, Ddot >= v0, abs(dD) <= G, G >= 0):
        return show(abs(dD) / Ddot <= G / v0)


@theorem
def the_exit_state_response_is_the_flow_bound_plus_the_time_response():
    """dP = dPhi + dY * dtau with |dPhi| <= G, |dY| <= V, |dtau| <= T gives
    |dP| <= G + V T.  With T = G / v0 (A2) this is the exit-state Lipschitz constant
    G + V G / v0 of the family.  (Triangle inequality for the composite, then the product bound;
    that the composite exit map is this sum is J-IFT.)"""
    with given(
        dP == dPhi + dY * dtau,
        abs(dPhi) <= G,
        abs(dY) <= V,
        abs(dtau) <= T,
        G >= 0,
        V >= 0,
        T >= 0,
    ):
        return show(
            abs(dP) <= G + V * T,
            using=[
                abs(dPhi + dY * dtau) <= abs(dPhi) + abs(dY * dtau),
                abs(dY * dtau) <= V * T,
            ],
        )


@theorem
def no_positive_number_is_a_floor_for_a_grazing_family():
    """A model family of launches whose exit derivative is 1/k (k = 1, 2, 3, ...) has D' = 1/k > 0
    at every member, but no v0 > 0 lies below every 1/k: v0 * k <= 1 all k would need k <= 1 / v0
    for all k.  So a uniform transversality bound over a family is a genuine hypothesis.  This is
    the correct reading of the D2 gap of s2-transversal-exit-section: positivity at each member of
    a family whose grazing points accumulate is not a uniform floor."""
    eps = unknown("eps")
    count = unknown("k", above=0)
    if eps > 0:
        return for_each_n(count, eps <= 0, each=[eps * count <= 1], large=[eps * count - 2 >= 0])
    return show(eps <= 0)


floork, fmin, fmin0 = [unknown(n) for n in ("floork", "fmin", "fmin0")]


@theorem
def a_finite_cover_carries_one_uniform_floor():
    """A family is covered by finitely many boxes; box k is certified with a floor
    floors_k >= v0 > 0.  The running minimum fmin of the floors is kept >= v0 (`repeats`).  So a
    finite cover carries a single uniform rational floor, checked in finitely many exact operations:
    this is the *checkable* half of the certificate.  That a cover with floors >= v0 exists is NOT
    shown (A4, section 3)."""
    with given(v0 > 0, fmin0 >= v0):
        return repeats(
            [(fmin, min(fmin, floork))],
            start=[(fmin, fmin0)],
            keeps=[fmin >= v0],
            new=[floork],
            each=[floork >= v0],
        )


# ==================================================================================================
# B. Exact propagation from the rational start to the section
# ==================================================================================================
# The state box has component radius delta; a relative position q_ij changes by at most 2 delta per
# component, so the gap r_ij = |q_ij| moves by at most 2 sqrt(3) delta (B1, B2).  The Picard box
# inclusion spends the start radius (B3).  The floor test is sound (B4).  A periapse is a zero of
# rho' with rho'' > 0, an exact polynomial condition (B5, B6).  Boundary starts are exact (B7).

a, ap, b, bp, delta = [unknown(n) for n in ("a", "ap", "b", "bp", "delta")]


@theorem
def one_coordinate_of_a_relative_position_moves_by_at_most_twice_the_box_radius():
    """A component of the state box moves by at most delta.  Then one coordinate of the relative
    position, (a - b) - (ap - bp) = (a - ap) - (b - bp), has absolute value at most 2 delta.
    This is the 1-dimensional core of the corrected gap loss; the 3-dimensional assembly is B2."""
    with given(abs(a - ap) <= delta, abs(b - bp) <= delta, delta >= 0):
        return show(
            abs((a - b) - (ap - bp)) <= 2 * delta,
            using=[abs((a - ap) - (b - bp)) <= abs(a - ap) + abs(b - bp)],
        )


w1, w2, w3 = [unknown(n) for n in ("w1", "w2", "w3")]


@theorem
def the_squared_relative_displacement_in_a_box_is_at_most_twelve_delta_squared():
    """With each component of the relative displacement bounded by 2 delta, the squared length is at
    most 3 (2 delta)^2 = 12 delta^2 = (2 sqrt(3) delta)^2.  So the gap moves by at most
    2 sqrt(3) delta: the corrected loss of p1-certified-prefix (the old 'delta^{3/2}' claim is
    withdrawn there)."""
    with given(
        w1**2 <= 4 * delta**2,
        w2**2 <= 4 * delta**2,
        w3**2 <= 4 * delta**2,
        delta >= 0,
    ):
        return show(w1**2 + w2**2 + w3**2 <= 12 * delta**2)


eps, rho, h, F = [unknown(n) for n in ("eps", "rho", "h", "F")]


@theorem
def a_box_that_picard_maps_into_itself_needs_the_start_radius_and_the_step_inside_the_box():
    """X_n has component radius eps and a point of it is the true state; |f| <= F on the box B of
    radius rho; B is invariant when eps + h F <= rho.  (With h F <= rho alone it can fail: the
    start box already uses up eps.  This is the corrected inclusion of p1-certified-prefix.)"""
    with given(
        F > 0,
        rho > 0,
        h > 0,
        eps >= 0,
        h * F <= rho - eps,
        example=[F == 1, rho == 2, h == 1, eps == 1],
    ):
        return show(eps + h * F <= rho)


glo, gtrue, dhit = [unknown(n) for n in ("glo", "gtrue", "dhit")]


@theorem
def a_gap_the_enclosure_keeps_above_d_is_a_true_gap_above_d():
    """The true gap g_true lies in the enclosure [glo, ghi]; glo > d > 0 gives g_true > d.  This is
    the soundness of the floor on one step (B4); the induction over the steps is C1."""
    with given(gtrue >= glo, glo > dhit, dhit > 0):
        return show(gtrue > dhit)


q1, q2, q3, v1, v2, v3, a1, a2, a3 = [
    unknown(n) for n in ("q1", "q2", "q3", "v1", "v2", "v3", "a1", "a2", "a3")
]


@theorem
def the_squared_gap_rate_is_twice_the_relative_momentum():
    """rho = |q|^2 with q_k' = v_k has rho' = 2 (q1 v1 + q2 v2 + q3 v3) = 2 q.v, a rational
    polynomial in the state.  So a periapse (rho' = 0) is an exact polynomial condition, and the
    radial-period count of the prefix is decided by polynomial signs (C2)."""
    q = [q1, q2, q3]
    v = [v1, v2, v3]
    rho_ff = sum(c * c for c in q)
    moves = [(q[k], v[k]) for k in range(3)]
    return show(change(rho_ff, moves) == 2 * (q1 * v1 + q2 * v2 + q3 * v3))


@theorem
def the_squared_gap_second_rate_is_twice_the_speed_squared_plus_the_pull():
    """rho'' = 2 (v1^2 + v2^2 + v3^2 + q.a).  A local minimum of the gap (a periapse) is a zero of
    rho' with rho'' > 0.  This is the radial-period letter: it counts minima of r, not angular
    revolutions (the corrected periapse count of p1-certified-prefix)."""
    q = [q1, q2, q3]
    v = [v1, v2, v3]
    acc = [a1, a2, a3]
    rdot = 2 * (q1 * v1 + q2 * v2 + q3 * v3)
    moves = [(q[k], v[k]) for k in range(3)] + [(v[k], acc[k]) for k in range(3)]
    return show(change(rdot, moves) == 2 * (v1**2 + v2**2 + v3**2 + q1 * a1 + q2 * a2 + q3 * a3))


cper = unknown("cper")
fp1, fp2, tp1, tp2 = [unknown(n) for n in ("fp1", "fp2", "tp1", "tp2")]


@theorem
def between_two_periapses_the_radial_rate_has_at_most_one_zero():
    """If rho'' >= cper > 0 on the step, then rho' is strictly increasing there, so
    rho'(t2) - rho'(t1) >= cper (t2 - t1) > 0 for t2 > t1.  Two zeros rho'(tp1) = rho'(tp2) = 0
    with tp1 < tp2 would give 0 >= cper (tp2 - tp1) > 0, a contradiction.  Hence a step on which
    rho'' > 0 is certified carries at most one periapse: the count is finite (C2)."""
    with given(
        cper > 0,
        tp2 > tp1,
        fp1 == 0,
        fp2 == 0,
        example=[cper == 1, tp1 == 0, tp2 == 1, fp1 == 0, fp2 == 0],
    ):
        return show(not (fp2 - fp1 >= cper * (tp2 - tp1)))


YV, R0, Rdot = [unknown(n) for n in ("YV", "R0", "Rdot")]


@theorem
def at_a_boundary_start_the_outward_direction_is_the_sign_of_the_rational_dot_product():
    """A boundary start is exactly on the radial section: R(0)^2 = S0^2, so R(0) = S0 > 0.  With
    R'(0) R(0) = Y.V (the rate of R^2 / 2) and Y.V > 0, the crossing is outward: R'(0) > 0.  Y.V is
    a rational number (the state is rational), so this is decided by exact rational arithmetic."""
    with given(R0 > 0, Rdot * R0 == YV, YV > 0):
        return show(Rdot > 0)


@theorem
def at_a_boundary_start_the_inward_direction_is_the_sign_of_the_rational_dot_product():
    """Y.V < 0 gives R'(0) < 0: the boundary start is crossed inward, and the first outward crossing
    is found later.  So the boundary start is not undecided: a7's gap is closed for the radial
    section by this exact test (the non-integral Omega-boundary of a7 remains open, H-bd)."""
    with given(R0 > 0, Rdot * R0 == YV, YV < 0):
        return show(Rdot < 0)


@theorem
def at_a_grazing_boundary_start_the_radial_rate_vanishes_exactly():
    """Y.V = 0 gives R'(0) = 0: a tangential (grazing) boundary start, the degenerate section.  The
    test *decides* it (Y.V is rational) but does not *resolve* it: no transversal crossing exists
    here, so the transversal machinery (B4, the interval-Newton step) does not apply.  It is routed
    to the separate dovetailed branch (S2 / M0); that branch is not built in this leaf, so this case
    is decided-but-not-resolved here."""
    with given(R0 > 0, Rdot * R0 == YV, YV == 0):
        return show(Rdot == 0)


# ==================================================================================================
# C. The P1 certified prefix (CERT): sound floor, exact count, and the corrected width recursion
# ==================================================================================================

w, w00, gmin, gstep, g0 = [unknown(n) for n in ("w", "w00", "gmin", "gstep", "g0")]


@theorem
def the_prefix_floor_holds_on_every_step():
    """The running minimum gmin of the certified step floors is kept above d: at each step
    gmin -> min(gmin, gstep) and the new step floor satisfies gstep > d, so min(gmin, gstep) > d.
    A `repeats` induction over the whole prefix: if the enclosure keeps a gap above d at every
    step of the prefix, the true gap is above d on the whole prefix.  (Soundness of CERT item 1;
    the enclosure property is B4.)"""
    with given(dhit > 0, g0 > dhit):
        return repeats(
            [(gmin, min(gmin, gstep))],
            start=[(gmin, g0)],
            keeps=[gmin > dhit],
            new=[gstep],
            each=[gstep > dhit],
        )


ncount, nper = [unknown(n) for n in ("ncount", "nper")]


@theorem
def the_pass_counter_advances_by_exactly_one_per_certified_periapse():
    """The prefix count n_k is the number of certified periapse roots found.  A `repeats` induction
    with `n -> n + 1`, `count -> count + 1` keeps `n == count`: the count is exact and finite, and
    no periapse is missed or double counted (CERT item 3)."""
    return repeats(
        [(ncount, ncount + 1), (nper, nper + 1)],
        start=[(ncount, 0), (nper, 0)],
        keeps=[ncount == nper],
    )


rA, rz = [unknown(n) for n in ("rA", "rz")]


@theorem
def a_growing_recursion_does_not_shrink_the_width():
    """RETRACTION.  The bare recursion w' = A w with A >= 2 keeps w >= w_0: an A > 1 is a *growth*
    factor, so the previous pass's remark "with A >= 2 the width halves each step" is read in the
    wrong direction and is withdrawn.  The width of an enclosure does not decay through a constant
    factor A; it decays through the guard and b -> 0 (the C4 group below).  This theorem makes the
    direction of the bare recursion exact so no reader repeats the mistake."""
    with given(rA >= 2, w00 >= 0):
        return repeats(
            [(w, rA * w), (rz, rA * rz)],
            start=[(w, w00), (rz, 1)],
            keeps=[w >= w00, w >= 0],
        )


# --- C4 group: the corrected guarded width recursion (extra interval-width term kap w) -----------
# From r2-g10-textbook-validated-enclosure-width and b4-t-termination-b4-exact-validation-substrate
# (both read): the one-step width map is w' = G w + b - sl with G = A + kap w (the interval-width
# coefficient kap times the box radius w), NOT a constant A.  With the guard w <= rho, G <= E =
# A + kap rho, and the recursion over all steps is w_k <= E^k (w0 + k b).  The decay to zero comes
# from b -> 0 at fixed guard, not from E.  The discrete core is machine-checked here; the fact that
# the *computed* enclosure has this guarded order is the named sorry C-D3.

gw, gw0, gb, gA, gkap, grho = [unknown(x) for x in ("gw", "gw0", "gb", "gA", "gkap", "grho")]
gQ, gR, gR1, gQN, gn, gN, gsl, gG, gE = [
    unknown(x) for x in ("gQ", "gR", "gR1", "gQN", "gn", "gN", "gsl", "gG", "gE")
]


@theorem
def invariant_stays_in_the_guard():
    """Keeps w <= Q (w0 + n b), Q <= QN, n <= N and QN (w0 + N b) <= rho give w <= rho: the
    invariant of the guarded recursion stays inside the guard box."""
    with given(
        gb >= 0,
        gw0 >= 0,
        gQ >= 0,
        gn >= 0,
        gN >= 0,
        gn <= gN,
        gQ <= gQN,
        gw <= gQ * (gw0 + gn * gb),
        gQN * (gw0 + gN * gb) <= grho,
    ):
        return show(
            gw <= grho,
            using=[
                gQ * (gw0 + gn * gb) <= gQ * (gw0 + gN * gb),
                gQ * (gw0 + gN * gb) <= gQN * (gw0 + gN * gb),
            ],
        )


@theorem
def the_guard_gives_the_growth_factor():
    """w <= rho gives G = A + kap w <= E, when E >= A + kap rho and kap, w >= 0: the guard bounds
    the interval-width coefficient, which is what keeps the growth factor finite."""
    with given(gkap >= 0, gw >= 0, gw <= grho, gA + gkap * grho <= gE):
        return show(gA + gkap * gw <= gE)


@theorem
def guarded_width_recursion_up_to_n():
    """w' = G w + b - sl with 0 <= G <= E, 0 <= sl <= G w + b, for k < N: w_k <= Q_k (w0 + k b),
    Q_k = E^k, R_k = E^(N-k), Q_k R_k = QN = E^N, Q_k <= QN.  The keeps at step k give the `each`
    at step k (J4); the guard is not assumed.  This is the corrected recursion of the markdown,
    carrying the extra term kap w (the interval-width term K rho) inside G.  (Discrete core only;
    the passage from the real enclosure to this `each` is the named sorry C-D3.)"""
    with given(
        gb >= 0,
        gw0 >= 0,
        grho >= 0,
        gE >= 1,
        gQN >= 1,
        gN >= 0,
        gQN * (gw0 + gN * gb) <= grho,
    ):
        return repeats(
            [(gw, gG * gw + gb - gsl), (gQ, gE * gQ), (gR, gR1), (gn, gn + 1)],
            start=[(gw, gw0), (gQ, 1), (gR, gQN), (gn, 0)],
            keeps=[
                gw >= 0,
                gQ >= 1,
                gR >= 1,
                gQ * gR == gQN,
                gn >= 0,
                gn <= gN,
                gQ <= gQN,
                gw <= gQ * (gw0 + gn * gb),
            ],
            new=[gsl, gR1, gG],
            each=[
                gG >= 0,
                gG <= gE,
                gsl >= 0,
                gsl <= gG * gw + gb,
                gn + 1 <= gN,
                gR1 >= 1,
                gE * gR1 == gR,
            ],
            example=[
                gb == 0,
                gw0 == 0,
                grho == 0,
                gE == 1,
                gQN == 1,
                gN == 1,
                gw == 0,
                gQ == 1,
                gR == 1,
                gn == 0,
                gsl == 0,
                gR1 == 1,
                gG == 1,
            ],
        )


@theorem
def rounding_alone_forces_n_eps():
    """If every step widens by at least e >= 0 then w_n >= w0 + n e: a fixed rounding error per step
    cannot be tolerated unless n eps -> 0.  With exact rationals eps = 0; with B-bit rounding
    eps = O(2^-B).  This is the reason the prefix runs in exact rationals (CERT; p1 section 4.5)."""
    e, wn = unknown("e"), unknown("wn")
    with given(e >= 0, gw0 >= 0):
        return repeats(
            [(wn, wn + e + gsl), (gn, gn + 1)],
            start=[(wn, gw0), (gn, 0)],
            keeps=[wn >= gw0 + gn * e],
            new=[gsl],
            each=[gsl >= 0],
        )


Ttot, hfl = [unknown(n) for n in ("Ttot", "hfl")]


@theorem
def every_certified_run_has_finitely_many_steps():
    """A step floor h > 0 covers [0, T] in at most T / h + 1 steps (the last step is truncated), so
    every accepted chain is a finite object: CERT is a finite certificate (T2 checkability)."""
    stp = unknown("stp")
    with given(
        hfl > 0,
        Ttot > 0,
        stp * hfl >= Ttot,
        (stp - 1) * hfl < Ttot,
        example=[hfl == 1, Ttot == 2, stp == 2],
    ):
        return show(stp < Ttot / hfl + 1)


# ==================================================================================================
# D. Named unshown steps (hand proofs / textbook names in the markdown file)
# ==================================================================================================


@theorem
def validated_step_existence_and_inclusion():
    """Picard-Lindelof on a box B with X_n + [0, h] f(B) inside B: a unique solution exists on
    [0, h] and stays in B.  Textbook.  This is the API of totum's own validated integrator
    (`reaches`), whose certificate checks soundness.  Hand proof in the markdown, section B."""
    return sorry("validated_step_existence_and_inclusion (Picard-Lindelof on a box)")


@theorem
def the_interval_extension_encloses_the_range():
    """The natural interval extension of a polynomial contains its range on the box (arbitrary
    signs).  Textbook interval analysis.  Hand proof in the markdown, section A/B."""
    return sorry("the_interval_extension_encloses_the_range (interval analysis)")


@theorem
def the_validated_step_width_has_the_guarded_order():
    """The enclosure width actually computed by a Taylor-model / Lohner integrator has the guarded
    order w_k <= E^k (w0 + k b) with E = exp(h L)(1 + D h^(p+1)) + kap rho and b = eps + C h^(p+1):
    no overestimation beyond a function of (L, D, K, h, p, rho).  This is *not* the literal
    exp(L T) (delta + N eps + C h^p T) inequality (refuted in r2-g10); the extra `kap rho` term is
    needed.  The discrete core is machine-checked (C4 group); the analytic passage and the claim
    about the computed enclosure are the gap.  Hand sketch in the markdown, section C."""
    return sorry("the_validated_step_width_has_the_guarded_order (guarded Gronwall form)")


@theorem
def interval_newton_isolates_the_crossing_time():
    """On a step with a certified positive sign of rho' (resp. g'), interval Newton gives one root
    in a shrinking box; the width halves each step.  Markdown section B/C.

    Since 2026-12-17 this is the theorem of the same name and claim in
    `p1-certified-prefix-crossing-time` (join J-IN): the root exists (J5), it is the only one, every
    Newton box contains it and the boxes halve (section 3 of validated-tracking, checked, with J2
    and J4).  It rests on that program's J2, J4 and J5 only."""
    return _crossing.interval_newton_isolates_the_crossing_time()


@theorem
def the_flow_is_lipschitz_on_a_compact_collision_free_tube():
    """The three-body field is locally Lipschitz (analytic off collisions); on a compact collision
    free tube the flow is Lipschitz with a finite constant G and the speeds are bounded by V.  These
    are the constants of A2 and A3.  Textbook.  Markdown section A."""
    return sorry("the_flow_is_lipschitz_on_a_compact_collision_free_tube (mean value / Gronwall)")


@theorem
def the_analytic_implicit_function_theorem_gives_the_exit_map():
    """At a transversal exit (D' != 0) the first-crossing time and exit state are analytic functions
    of the launch, with derivative dtau.v = -(grad D . DPhi . v) / D'.  Markdown A2/A3."""
    return sorry("the_analytic_implicit_function_theorem_gives_the_exit_map")


@theorem
def spatial_kustaanheimo_stiefel_regularisation():
    """The spatial pair collision is regularised by the Kustaanheimo-Stiefel map, so the step size
    does not shrink as a gap closes (only the step letter, not soundness).  Textbook.  Markdown."""
    return sorry("spatial_kustaanheimo_stiefel_regularisation (KS, spatial)")


# ==================================================================================================
# Assembly: `use` pulls in one program (the interval-Newton step, J-IN); the rest is here.  `@main`
# prints the count of checked theorems and the names of the open steps.
# ==================================================================================================


@main
def substrate_summary():
    print("b4-t-termination-validation-substrate: mechanical substrate checked")
