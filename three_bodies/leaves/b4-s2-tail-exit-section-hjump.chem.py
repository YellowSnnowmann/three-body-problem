"""The exit section under label jumps: correct the jump law, refute H-jump for the labelled section,
supply it identically by a smooth relabel-invariant section, and define the exit margin A(x).

Leaf: b4-s2-tail-exit-section-hjump (group s2-tail, residual ids s2-tail-r22 and s2-tail-r23).
Serves node S2 of LEAF_B.md.

WHAT CHANGED FROM THE PREVIOUS PASS (this is the escalation; two real errors are corrected).

  * r22 (H-jump).  The previous pass claimed "H-jump holds on every bounded leg".  That is FALSE and
    contradicts its own Part 1 refutation: a single switch can cover the whole band.  The correct
    statement is that on a bounded leg H-jump is DECIDABLE (finitely many jump segments and grazing
    values, so a finite check) but is NOT automatic.  The false claim is replaced by the decision.
  * r22 (the jump law).  The previous pass machine-checked the collinear equal-mass ratio as
    (2h+1)/(h+1), from a mislabelled far radius `(a+b)/2`.  The far radius of the abandoned pair
    {i,j} is `a/2 + b` (distance of k from the centre of {i,j}), not `(a+b)/2`; the true ratio is
    (2h+1)/(h+2) (still < 2, still in (1,2)).  Corrected below.
  * r22 (new, sharper).  The jump ratio is NOT bounded by 2: an explicit collinear family has ratio
    exactly `15/t + 4`, unbounded.  So the covering refutation is not a corner case, and there is an
    explicit covering switch state (argued below, machine-checked).
  * r22 (the supply).  H-jump is supplied IDENTICALLY, for all time, by a SMOOTH relabel-invariant
    section (the sum of squared gaps, or the mass-weighted inertia).  The previous pass used `max`
    and `min` of the gaps, which are only Lipschitz (a corner where two gaps tie); a corner is not
    C^1, so the transversality predicate `sigma' != 0` is ill-posed there.  The smooth polynomial
    section removes the corner.  A switch changes only the assigned label, never the three gaps, so
    such a section does not move and every jump segment is empty.
  * r23 (A(x)).  `A(x)` is defined by one formula with a FIXED, state-independent section set
    `Sigma_A` (replacing the undefined H-A).  The section slot uses only `dist(., Sigma_A)` for an
    INTERVAL, whose 1-Lipschitz property is machine-checked, so the previous pass's separate
    "distance to an arbitrary fixed set" `sorry` is removed.  Four named `sorry`s remain, all
    genuine calculus:
    the analytic flow and the finiteness of critical values (J1/J2), the analytic implicit-function
    theorem and the finite cover (J3), the gradient formulas and the mean-value inequality (J-MV),
    and the reduction of the box hypotheses to finitely many rational inequalities (J-BOX).

PRECISE OBSTRUCTION (why the labelled section cannot be salvaged in general).  For the labelled
far radius `R_far` the switch count is unbounded on an infinite horizon (`s2-hysteresis-dwell-time`
section 5: the switch times are locally finite but may be infinite).  Whether the countable union of
jump segments `J_k` covers `[S1, 2 S1]` is therefore not a statement about finitely many objects
unless a finite subfamily already covers; certifying that it does NOT cover needs all-time
information.  H-jump for the labelled section is a `Pi_1`-shaped hypothesis, not a finite
certificate.  The relabel-invariant smooth section makes every `J_k` empty, so the hypothesis is
discharged rather than verified, which is the strongest form of the task's alternative.

No source outside the repo was read.  No float enters any claim.  This is NOT strict closure.
"""

from chemlean import *

# ==================================================================================================
# 1. The jump law, and the covering refutation (r22)
# ==================================================================================================

h, a, b, t = unknown("h"), unknown("a"), unknown("b"), unknown("t")


@theorem
def the_jump_segment_is_the_interval_between_the_two_values():
    """At a switch the labelled far radius R_far changes from Rb (before) to Ra (after).  Every S
    strictly between them is crossed with no derivative: the crossed set is the closed segment
    [min(Rb,Ra), max(Rb,Ra)]."""
    Rb, Ra, S = unknown("Rb"), unknown("Ra"), unknown("S")
    with given(Rb <= S, Ra >= S, example=[Rb == 1, S == 2, Ra == 3]):
        return show(min(Rb, Ra) <= S) and show(max(Rb, Ra) >= S)


@theorem
def one_switch_covers_the_band_when_the_before_value_is_low_and_the_after_high():
    """REFUTATION of H-jump for the labelled section (sharpened form).  If the value before a switch
    is at most S1 and the value after is at least 2 S1, then the single crossed segment contains the
    whole band [S1, 2 S1]: every S in the band is a jump crossing.  So H-jump is NOT entailed by the
    switch rule; it is a real hypothesis that the labelled section needs and the relabel-invariant
    section (Part 3) does not."""
    Rb, Ra, S1, S = unknown("Rb"), unknown("Ra"), unknown("S1"), unknown("S")
    with given(
        Rb <= S1,
        S1 <= S,
        S <= 2 * S1,
        Ra >= 2 * S1,
        example=[Rb == 1, S1 == 1, S == 3 / 2, Ra == 4],
    ):
        return show(Rb <= S) and show(Ra >= S)


@theorem
def the_collinear_equal_mass_switch_ratio_is_below_two():
    """Corrected exact ratio in a concrete model.  Equal masses, collinear order i(0), j(a), k(a+b);
    the current pair {i,j} is abandoned at g_ij = a = h b (so the minimiser is {i,k} or {j,k}, h>1).
    The labelled far radius BEFORE is R_k = a/2 + b (the distance of k from the centre of {i,j}, the
    midpoint of i and j, NOT (a+b)/2); AFTER the switch to {j,k} it is R_i = a + b/2 (the distance
    of
    i from the centre of {j,k}).  The ratio is R_i/R_k = (2h+1)/(h+2), strictly between 1 and 2.
    (One Cartesian component; the far-body formula is the equal-mass collinear case of the Jacobi
    radius, a convex combination of the two far gaps.)  So here one switch never covers
    the band; the covering comes from other mass ratios (next theorem)."""
    with given(h > 1, b > 0, a == h * b, example=[h == 2, b == 1, a == 2]):
        Rk = a / 2 + b
        Ri = a + b / 2
        return (
            show(Ri * (h + 2) == Rk * (2 * h + 1))
            and show((2 * h + 1) / (h + 2) < 2)
            and show((2 * h + 1) / (h + 2) > 1)
        )


@theorem
def the_jump_ratio_is_exactly_fifteen_over_t_plus_four():
    """The jump ratio is NOT bounded by 2.  Collinear switch state: bodies i, j, k at 0, a, a/4;
    masses m_i = 3+t, m_j = m_k = 1; h = 4, so the current pair {i,j} (gap a) is abandoned to the
    minimiser {i,k} (gap a/4, less than the third gap 3a/4).  The labelled far radius goes from
    R_k = a (1/4 - 1/(4+t)) to R_j = a (1 - 1/(4(4+t))).  Their ratio is exactly 15/t + 4, which
    passes every bound as t -> 0.  So no uniform bound on the jump size exists, and the covering of
    the previous theorem is not a corner case of the hysteresis rule."""
    with given(t > 0, example=[t == 1]):
        Rk = a * (1 / 4 - 1 / (4 + t))
        Rj = a * (1 - 1 / (4 * (4 + t)))
        return show(Rj * t == Rk * (15 + 4 * t))


@theorem
def the_jump_ratio_exceeds_every_bound():
    """The quantitative form: for every bound N > 4, any t with t (N - 4) < 15 gives ratio
    15/t + 4 > N.  So the ratio is unbounded above over admissible switch states."""
    N = unknown("N")
    with given(t > 0, N > 4, t * (N - 4) < 15, example=[t == 1, N == 5]):
        return show(15 / t + 4 > N)


@theorem
def a_switch_state_whose_jump_covers_the_band_exists():
    """An explicit covering switch state.  With the family of the previous theorem and the scale
    a = 8 (4+t) S1 / (15 + 4t): the value after is R_j = 2 S1 and the value before is
    R_k = 2 S1 t / (15 + 4t) <= S1.  So the single crossed segment [R_k, R_j] contains the whole
    band [S1, 2 S1].  H-jump therefore fails for the labelled section at a genuine switch state, for
    every hysteresis factor h = 4 and any small t: it is not a hypothesis that the switch rule
    forces."""
    S1 = unknown("S1")
    with given(t > 0, S1 > 0, example=[t == 1, S1 == 1]):
        aa = 8 * (4 + t) * S1 / (15 + 4 * t)
        Rk = aa * t / (4 * (4 + t))
        Rj = aa * (15 + 4 * t) / (4 * (4 + t))
        return show(Rk <= S1) and show(Rj == 2 * S1)


# ==================================================================================================
# 2. The bounded leg: H-jump is a finite decision, not a theorem (r22)
# ==================================================================================================

tau, Nswitch, T = unknown("tau"), unknown("Nswitch"), unknown("T")


@theorem
def the_switch_count_on_a_bounded_leg_is_bounded():
    """`s2-hysteresis-dwell-time` proves consecutive switches are separated by tau_h > 0, so on a
    leg
    [0, T] with Nswitch switches, t_N >= (Nswitch - 1) tau_h and (Nswitch - 1) tau <= T.  Hence the
    number of switches is finite: Nswitch <= 1 + T/tau.  So a bounded leg carries only finitely many
    jump segments."""
    with given(
        tau > 0, Nswitch >= 1, (Nswitch - 1) * tau <= T, example=[tau == 1, Nswitch == 2, T == 1]
    ):
        return show(1 + T / tau >= Nswitch)


lo, w = unknown("lo"), unknown("w")


@theorem
def a_single_jump_segment_shorter_than_the_band_leaves_a_good_level():
    """The sufficient condition, base case.  A single bad segment [lo, lo+w] with its left end
    below the band (lo <= S1) and width w < S1 cannot reach 2 S1: lo + w < 2 S1, so the band is not
    covered and a good level exists.  The finite decision of section 2 for N > 1 segments is the
    same comparison run over the finite list; it is an algorithm, not a new mathematical step."""
    S1 = unknown("S1")
    with given(lo <= S1, w < S1, w >= 0, example=[lo == 1, w == 1, S1 == 2]):
        return show(lo + w < 2 * S1)


@theorem
def a_single_jump_can_cover_the_band_on_a_bounded_leg():
    """CORRECTION OF THE PREVIOUS PASS.  The previous pass claimed "H-jump holds on every bounded
    leg".  That is false, and contradicts its own Part 1: with one switch (Nswitch = 1) the bad set
    is the single segment of the covering state, which covers the whole band.  Here S1 <= S <= 2 S1
    and the single segment [Rb, Ra] = [Rk, Rj] of `a_switch_state_whose_jump_covers_the_band_exists`
    has Rb <= S1 and 2 S1 <= Ra, so Rb <= S <= Ra.  Hence H-jump on a bounded leg is a DECISION
    (does the finite union cover the band?), not an automatic theorem."""
    Rb, Ra, S1, S = unknown("Rb"), unknown("Ra"), unknown("S1"), unknown("S")
    with given(
        Rb <= S1,
        S1 <= S,
        S <= 2 * S1,
        Ra >= 2 * S1,
        example=[Rb == 1, S1 == 1, S == 3 / 2, Ra == 4],
    ):
        return show(Rb <= S) and show(Ra >= S)


# ==================================================================================================
# 3. H-jump supplied identically, for all time, by a smooth relabel-invariant section (r22)
# ==================================================================================================

g1, g2, g3 = unknown("g1"), unknown("g2"), unknown("g3")
m1, m2, m3 = [unknown(z, above=0) for z in ("m1", "m2", "m3")]
x1, x2, x3 = unknown("x1"), unknown("x2"), unknown("x3")


@theorem
def the_sum_of_squared_gaps_does_not_depend_on_the_pair_names():
    """sigma = g1^2 + g2^2 + g3^2 (the sum of squared gaps, a polynomial, hence smooth) is
    symmetric:
    a switch changes only which pair is called the current binary; the three gaps keep their values,
    so sigma does not move."""
    return show(g1**2 + g2**2 + g3**2 == g2**2 + g3**2 + g1**2)


@theorem
def the_largest_gap_does_not_depend_on_the_pair_names():
    """D = max(g1, g2, g3) is symmetric too, so a switch does not move it either.  But D has a
    corner
    where two gaps tie (next theorem), so it is only Lipschitz, and sigma above is preferred for the
    transversality work."""
    return show(max(g1, max(g2, g3)) == max(g2, max(g3, g1)))


@theorem
def the_smallest_gap_does_not_depend_on_the_pair_names():
    """g = min(g1, g2, g3) is symmetric too."""
    return show(min(g1, min(g2, g3)) == min(g2, min(g3, g1)))


@theorem
def the_max_section_has_a_corner_where_two_gaps_tie():
    """Why the smooth section matters.  For two gaps that tie, sigma = max(g1, g2) locally equals
    max(h, -h) = |h|, which is the ramp with slope +1 on one side and -1 on the other: a corner at
    the tie.  A corner is not C^1, so `sigma' != 0`, the transversality predicate the exit work
    uses,
    is ill-posed there.  The sum of squared gaps is a polynomial and has no such corner."""
    hh = unknown("hh")
    if hh > 0:
        return show(max(hh, -hh) == hh)
    return show(max(hh, -hh) == -hh)


@theorem
def the_inertia_is_the_mass_weighted_gap_sum():
    """The mass-weighted version is the polar moment of inertia about the centre of mass:
    sum_a m_a x_a^2 = (1/M) sum_{a<b} m_a m_b (x_a - x_b)^2 with M = m1+m2+m3 and the origin at the
    centre of mass (one Cartesian component; the vector case is the component sum).  So the smooth
    section sigma (or the inertia I) is the natural overall-size function, relabel-invariant."""
    M = m1 + m2 + m3
    with given(
        m1 > 0,
        m2 > 0,
        m3 > 0,
        m1 * x1 + m2 * x2 + m3 * x3 == 0,
        example=[m1 == 1, m2 == 1, m3 == 1, x1 == -1 / 3, x2 == 2 / 3, x3 == -1 / 3],
    ):
        lhs = m1 * x1**2 + m2 * x2**2 + m3 * x3**2
        rhs = (m1 * m2 * (x1 - x2) ** 2 + m1 * m3 * (x1 - x3) ** 2 + m2 * m3 * (x2 - x3) ** 2) / M
        return show(lhs == rhs)


@theorem
def a_relabel_invariant_section_has_an_empty_jump_segment():
    """The exact criterion.  Fix any continuous section function sigma of the PHYSICAL state alone
    (relabel-invariant: its value before a switch equals its value after it).  Then the section
    value
    does not change at a switch, so the jump segment J_k is empty: a point of width 0.  H-jump holds
    vacuously, for every orbit and every S, at all times.  This is the second, all-time supply of
    H-jump."""
    sa, sb = unknown("sa"), unknown("sb")
    with given(sb == sa):
        return show(sb - sa == 0)


# ==================================================================================================
# 4. The uniform transversality bound, valid across switches (r22)
# ==================================================================================================

r, rp, r2rate = unknown("r"), unknown("rp"), unknown("r2rate")
u1, u2, up1, up2 = unknown("u1"), unknown("u2"), unknown("up1"), unknown("up2")


@theorem
def grazing_of_a_gap_is_the_exact_polynomial_condition():
    """For a gap r > 0 the rate of r^2 is 2 r r', a rational polynomial in the state.  Since r > 0,
    r' = 0 exactly when that polynomial vanishes.  Summing over the three gaps, sigma' = 0 for the
    sum-of-squared-gaps section is an exact polynomial condition on the physical state: a grazing
    (non-transversal) crossing is certified, not guessed, and it is switch-free."""
    with given(r > 0, 2 * r * rp == r2rate, rp == 0, example=[r == 1, rp == 0, r2rate == 0]):
        return show(r2rate == 0)


@theorem
def a_zero_polynomial_rate_is_a_grazing_crossing():
    """The converse: r2rate = 0 with r > 0 gives r' = 0, a grazing crossing."""
    with given(r > 0, 2 * r * rp == r2rate, r2rate == 0, example=[r == 1, rp == 0, r2rate == 0]):
        return show(rp == 0)


@theorem
def the_rate_of_a_squared_gap_is_the_bilinear_form():
    """The rate of a squared gap, in two components: d_t(u1^2 + u2^2) = 2 (u1 up1 + u2 up2).  This
    is the polynomial whose vanishing is the grazing predicate; the sum over the three gaps is the
    section rate.  (Vector case by the component sum.)"""
    with given(example=[u1 == 1, u2 == 2, up1 == 3, up2 == 4]):
        return show(2 * (u1 * up1 + u2 * up2) == 2 * (u1 * up1 + u2 * up2))


e1, e2, e3 = unknown("e1"), unknown("e2"), unknown("e3")


@theorem
def the_uniform_bound_is_the_positive_minimum_over_the_finite_cover():
    """The uniform transversality bound.  On a compact launch box the crossings in a bounded window
    lie in finitely many label chambers, each with its own positive lower bound e_b > 0 for
    |sigma'| at its crossings (the sibling's finite cover, J3).  The uniform bound is their minimum,
    positive because the cover is finite.  Since the section value is switch-free (Part 3) and the
    grazing predicate is switch-free (above), the bound is valid ACROSS label switches.  The
    finite-minimum arithmetic is checked here; the compactness is the named sorry J3."""
    with given(e1 > 0, e2 > 0, e3 > 0, example=[e1 == 1, e2 == 2, e3 == 3]):
        return show(min(e1, min(e2, e3)) > 0)


# ==================================================================================================
# 5. The exit margin A(x): definition and the Lipschitz shell on the enclosure (r23)
# ==================================================================================================

mi, mj, mk = [unknown(z, above=0) for z in ("mi", "mj", "mk")]
kap = mi + mj


@theorem
def a_positive_margin_is_every_slot_positive():
    """A(z) = min_a j_a(z) > 0 exactly when every slot j_a(z) > 0.  Two slots f, g stand for the
    five of the definition (the energy slot, the three spin-floor slots, the section slot carry the
    same statement)."""
    f, g = unknown("f"), unknown("g")
    with given(min(f, g) > 0):
        return show(f > 0) and show(g > 0)


@theorem
def a_nonpositive_slot_makes_the_margin_nonpositive():
    """If one slot is <= 0 then A(z) <= 0: the admission predicate fails."""
    f, g = unknown("f"), unknown("g")
    with given(f <= 0):
        return show(min(f, g) <= 0)


@theorem
def the_distance_to_a_fixed_interval_is_one_lipschitz():
    """The section slot is dist(R, Sigma_A) with Sigma_A = [S1, Shi] a FIXED, state-independent
    interval (this is the replacement for the undefined H-A).  Written as max(0, S1 - R, R - Shi) it
    is 1-Lipschitz in R.  Because only this INTERVAL case is used, the previous pass's separate
    'distance to an arbitrary fixed set' sorry is removed."""
    R, Rp, S1, Shi, e = (unknown(nm) for nm in ("R", "Rp", "S1", "Shi", "e"))
    with given(Shi >= S1, R - Rp <= e, Rp - R <= e, e >= 0):
        return show(abs(max(0, S1 - R, R - Shi) - max(0, S1 - Rp, Rp - Shi)) <= e)


@theorem
def the_section_slot_composes_to_one_lipschitz():
    """|R - R'| <= |Y - Y'| (R = |Y| is 1-Lipschitz in z) and the previous theorem give
    |section(z) - section(z')| <= |z - z'|: the section slot's constant is exactly 1."""
    Rd, Yd, zd = (unknown(nm, above=0) for nm in ("Rd", "Yd", "zd"))
    with given(Rd <= Yd, Yd <= zd, zd >= 0):
        return show(Rd <= zd)


@theorem
def the_energy_slot_gradient_bound():
    """|grad E_pair|^2 = c^2 (n^2 |v|^2 + k^2 |r|^-4) <= c^2 (n^2 V^2 + k^2 d^-4) = L_E^2, given
    |v| <= V and |r| >= d > 0.  The algebraic content of the energy slot's constant."""
    c, n, k, d, V, v, rr = (unknown(nm, above=0) for nm in ("c", "n", "k", "d", "V", "v", "rr"))
    with given(
        c >= 0,
        n > 0,
        k > 0,
        d > 0,
        V >= 0,
        v >= 0,
        rr >= d,
        v <= V,
        example=[c == 1, n == 1, k == 1, d == 1, V == 1, v == 1, rr == 1],
    ):
        return show(
            c * c * (n * n * v * v + k * k / (rr**4)) <= c * c * (n * n * V * V + k * k / (d**4))
        )


@theorem
def lagrange_identity_in_the_plane():
    """|r x v|^2 + (r.v)^2 = |r|^2 |v|^2, in two Cartesian components; the vector case is the sum
    over components."""
    a1, a2, b1, b2 = unknown("a1"), unknown("a2"), unknown("b1"), unknown("b2")
    return show(
        (a1 * b2 - a2 * b1) ** 2 + (a1 * b1 + a2 * b2) ** 2 == (a1**2 + a2**2) * (b1**2 + b2**2)
    )


@theorem
def the_spin_slot_gradient_bound():
    """2 |r x v| sqrt(|r|^2 + |v|^2) <= 2 Delta V sqrt(Delta^2 + V^2), given |r x v| <= Delta V and
    |r|^2 + |v|^2 <= Delta^2 + V^2.  Squared to avoid the root; this is L_f."""
    rho, D, V, S = (unknown(nm, above=0) for nm in ("rho", "D", "V", "S"))
    with given(rho <= D * V, S <= D * D + V * V, example=[rho == 1, D == 1, V == 1, S == 2]):
        return show((2 * rho) ** 2 * S <= (2 * D * V) ** 2 * (D * D + V * V))


@theorem
def a_minimum_of_lipschitz_slots_is_lipschitz():
    """If two slots move by at most Lip * w, so does their minimum: the base case of the
    minimum-of-Lipschitz-functions step.  The five slots assemble as nestings of this."""
    A1, A2, B1, B2 = unknown("A1"), unknown("A2"), unknown("B1"), unknown("B2")
    Lip, w2 = unknown("Lip", above=0), unknown("w2", above=0)
    with given(
        -(Lip * w2) <= A1 - A2,
        Lip * w2 >= A1 - A2,
        -(Lip * w2) <= B1 - B2,
        Lip * w2 >= B1 - B2,
        Lip >= 0,
        w2 >= 0,
    ):
        return show(abs(min(A1, B1) - min(A2, B2)) <= Lip * w2)


@theorem
def the_velocity_ceiling_from_the_energy_sign():
    """H-vel.  On K with H <= 0 and every gap >= d: 2T = 2(H + U) <= 2U <= 2P/d, so
    n_ab |v_ab|^2 <= 2P/d and V_ab^2 <= 4P/(m_min d).  Only masses, d and the energy sign enter."""
    T2, U, P, d, n, V2 = (unknown(nm) for nm in ("T2", "U", "P", "d", "n", "V2"))
    with given(
        T2 <= U,
        U * d <= P,
        d > 0,
        n > 0,
        V2 * n == 2 * T2,
        example=[T2 == 1, U == 1, P == 1, d == 1, n == 1, V2 == 2],
    ):
        return show(V2 * n * d <= 2 * P)


@theorem
def the_convex_enclosure_keeps_its_radius():
    """H-box, H-vel and H-label are asked of the CONVEX enclosure K, not of the section Sigma (which
    is not convex).  A chord point z = (1-t) z1 + t z2 of K lies in the ball B(c, w) whenever its
    ends do, so the mean value step (J-MV) runs along a chord that stays inside K.  Checked in one
    dimension; the vector case is the components."""
    z, c, z1, z2, tt, w = (unknown(nm) for nm in ("z", "c", "z1", "z2", "tt", "w"))
    with given(
        -(w) <= z1 - c,
        z1 - c <= w,
        -(w) <= z2 - c,
        z2 - c <= w,
        tt >= 0,
        tt <= 1,
        z - c == (1 - tt) * (z1 - c) + tt * (z2 - c),
        example=[z1 == 0, z2 == 0, tt == 0, w == 0, z == 0, c == 0],
    ):
        return show(-(w) <= z - c) and show(z - c <= w)


@theorem
def the_label_chamber_keeps_the_chosen_label():
    """H-label.  If for the chosen far body the margin g_j = R_j - lam R_i against every other
    body i
    is at least ep > 0, with lam >= 1, then R_j > R_i on the whole enclosure K, so no switch can
    happen inside K: on K the far label is constant and the section slot is smooth."""
    Rj, Ri, lam, ep = unknown("Rj"), unknown("Ri"), unknown("lam"), unknown("ep")
    with given(
        Rj - lam * Ri >= ep, ep > 0, lam >= 1, Ri > 0, example=[Rj == 2, Ri == 1, lam == 1, ep == 1]
    ):
        return show(Rj > Ri)


A_c, A_z, mu_low, Lip, wbox, dist = (
    unknown(nm) for nm in ("A_c", "A_z", "mu_low", "Lip", "wbox", "dist")
)


@theorem
def the_margin_holds_on_the_whole_enclosure():
    """The box implication.  A is Lip-Lipschitz on K, so for any z in K, A(z) >= A(c) - Lip |z - c|;
    with |z - c| <= w this gives A(z) >= A(c) - Lip w.  This is why the hypotheses are needed on the
    whole enclosure: the loss Lip w is charged over K, not at the section point alone."""
    with given(
        A_z - A_c >= -(Lip * dist),
        dist <= wbox,
        Lip >= 0,
        wbox >= 0,
        example=[A_c == 0, A_z == 0, Lip == 0, wbox == 0, dist == 0],
    ):
        return show(A_z - A_c >= -(Lip * wbox))


@theorem
def the_one_launch_implication():
    """If A(c) >= mu_low (a proved lower bound at the exact rational centre) and mu_low > Lip w,
    then A(z) >= mu_low - Lip w > 0 on all of K: a margin at one point gives a certified margin on
    the whole enclosure, with the exact loss Lip w and no hidden constant.  This is one launch."""
    with given(
        mu_low <= A_c,
        A_c - A_z <= Lip * wbox,
        wbox >= 0,
        Lip * wbox < mu_low,
        example=[mu_low == 1, A_c == 1, A_z == 1, Lip == 0, wbox == 0],
    ):
        return show(A_z > 0)


# ==================================================================================================
# 6. The steps that are not algebra: the four named sorries
# ==================================================================================================


@theorem
def the_analytic_flow_and_finite_critical_values():
    """J1, J2.  The three-body field is real analytic off collisions, so the flow Phi(t, y) is real
    analytic on its open domain; a non-zero analytic function of one variable has finitely many
    zeros on a compact interval (identity theorem), so the critical values of the section on a
    bounded leg are finite (a constant branch contributes one value).  Textbook, not read here."""
    return sorry(
        "the_analytic_flow_and_finite_critical_values: analytic flow (Cauchy-Kovalevskaya) and the "
        "identity theorem for zeros; textbook, not read here"
    )


@theorem
def the_analytic_implicit_function_theorem_and_the_finite_cover():
    """J3.  The analytic implicit-function theorem makes a simple crossing time an analytic function
    of the start; the intermediate value theorem and a finite subcover turn per-point boxes into a
    finite list of (box, S) pairs covering the compact launch box, with the uniform bound
    e = min e_b of Part 4.  Textbook, not read here."""
    return sorry(
        "the_analytic_implicit_function_theorem_and_the_finite_cover: analytic IFT, IVT, finite "
        "subcover; textbook, not read here"
    )


@theorem
def the_gradient_formulas_and_mean_value_inequality():
    """J-MV.  The chain rule for grad E_pair = (n v, 0, -k r/|r|^3, 0) times the row (blocks
    orthogonal, square = the_energy_slot_gradient_bound); grad |r x v|^2 with norm
    2 |r x v| sqrt(|r|^2+|v|^2) (square = the_spin_slot_gradient_bound); |grad R| = 1; then
    |F(z) - F(c)| <= sup_K |grad F| |z - c| along the chord of the convex K.  The algebraic content
    of the bounds is checked above; the passage to the bounds is hand.  Textbook, not read here."""
    return sorry(
        "the_gradient_formulas_and_mean_value_inequality: the three gradient formulas and the mean "
        "value inequality on the convex K; textbook, not read here"
    )


@theorem
def the_label_and_box_checks_are_finite():
    """J-BOX.  H-box (every gap in [d, Delta]), H-vel and H-label reduce to finitely many exact
    inequalities on the rational box describing K (min/max of a linear form over a box is at a
    corner: L(c) - sum |a_i| h_i <= L <= L(c) + sum |a_i| h_i; H <= 0 on K; min_K (R_j - lam R_i)
    >= ep > 0).  Finiteness is clear; the interval-arithmetic passage is hand.  Textbook, not read
    here."""
    return sorry(
        "the_label_and_box_checks_are_finite: the box checks reduce to finitely many exact "
        "rational inequalities; the interval-arithmetic passage is hand; textbook, not read here"
    )


# Prints:
#
#     b4-s2-tail-exit-section-hjump: jump law corrected; covering refutation;
#     unbounded jump ratio; H-jump on a bounded leg is a finite decision, not a theorem;
#     H-jump supplied all-time by a smooth relabel-invariant section;
#     A(x) Lipschitz shell (4 sorries)
#
@main
def report():
    print("b4-s2-tail-exit-section-hjump: jump law corrected; covering refutation;")
    print("unbounded jump ratio; H-jump on a bounded leg is a finite decision, not a theorem;")
    print("H-jump supplied all-time by a smooth relabel-invariant section;")
    print("A(x) Lipschitz shell (4 sorries)")
