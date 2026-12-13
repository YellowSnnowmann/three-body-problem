"""Lemma b4-o-oscillatory-c2-matched-limits: two parabolic legs joined through a passage (the two
halves of one high visit, equivalently of one infinite excursion edge) have the same Z = (e,h,s,A),
the same energy E and angular momentum L, and a weakly clear limiting binary, so the passage is a
genuine return.

Units of note 41: G times total mass is 1, centre frame, relative Jacobi coordinates (q,u) inner
pair and (Y,V) outer body, R = |Y|, e = Y/R, v = R', s = q x u (inner specific spin), h = Y x V
(outer specific spin), L = n s + f h with n, f the two reduced masses, kappa = G times the pair
mass, A = u x s - kappa q/r (Laplace vector of the inner pair), Z = (e,h,s,A). Ibin is the specific
binary energy, so Ibin = -kappa/(2 a) for the limiting Kepler ellipse of semi-major axis a.

Shown here, exactly (identities and inequalities only; no calculus, no limits):

  - matching (s,h) matches L = n s + f h (linear);
  - the limiting pericentre p* = a(1-e) = (kappa - |A|)/(2 |Ibin|), and matching (A, Ibin, kappa)
    matches p*; weak clearance p* >= d is the inequality kappa - |A| >= 2 |Ibin| d;
  - the Z-discrepancy above radius B: |dZ| <= K integral(dt/R^2) <= 8 K/sqrt(B) for the e part,
    and one power sharper for the h, s, A parts;
  - the four slow rates of note 41 section 2, each DERIVED from the two tidal force bounds, the
    uniform bounds (J3), and the frame identities e' = (V - e(e.V))/R, h' = Y x W, s' = q x U,
    A' = U x s + u x (q x U):
      |e'|^2 = h^2/R^4 <= H^2/R^4,   |h'|^2 = |Y x W|^2 <= R^2 |W|^2 <= C^2/R^6,
      |s'|^2 <= a^2 |U|^2 <= (16 a^2/R^3)^2,   |A'| <= |U| (|s| + |u| |q|) <= 32 a^2 V0/R^3;
  - the winding scaling of note 142 section 2: with B = beta^(3/2) (the scaled winding rate),
    3 B A = 4 c and A = m give B = 4c/(3m) and beta^3 = (4c/(3m))^2, and beta is unique for a
    given winding integer m;
  - the phase count of the obstruction: a leg-pair at fixed data Z carries two free phases (one on
    each leg), a 2-torus, on which a genuine connection is ONE equation, so the connecting set is
    1-dimensional and does not fill the torus: same Z is not sufficient for a return.

Joins made by reading (each a named sorry below; none shown in this program):

 J1 force_bounds. Note 41 section 1: on a visit, Y'' = -e/R^2 + W with |W| <= C/R^4, and
      q'' = -kappa q/r^3 + U with |U| <= 16 a/R^3 (W from note 37's pair-centre expansion, U by
      integrating the third body's field along the pair). With J3 and the frame identities above,
      J1 gives the four rates of note 41 section 2, which are therefore NOT a separate join.
 J2 radial_and_integral. Note 41 sections 1-2: on a returning visit -2/R^2 <= v' <= -1/(2R^2),
      hence v^2 <= 4/R, and between the two crossings of a radius B >= S the integral of dt/R^2 is
      at most 8/sqrt(B). One integration; not expressible as algebra.
 J3 uniform_bounds. Note 41 section 1: on a visit r <= a, |u| < V0, |h| < H, |V| < V0, |s| <= a V0.
      From energy conservation; computed, not shown here.
 J4 leg_limit. Each parabolic leg has a limiting Z at infinity (the J1 rates integrable against the
      growth R >= c t^(2/3)). Standard; used, not re-derived.
 J5 z_match. Note 41 section 3: the two legs' limiting Z agree (the J2 integral bound makes the
      change across the excursion above B at most O(1/sqrt(B)); B -> infinity).
 J6 same_E_L. Note 41 section 3: the two complete motions lie on the same level, so E and L agree.
      The L half is algebra (shown); the E half is read.
 J7 weak_clearance. Note 41 section 3: the limiting binary Kepler motion respects the floor d
      (shift toward infinity, tide O(R^-3) -> 0, complete Kepler limit, non-radial). Read.
 J8 compactness. Arzela-Ascoli / diagonal extraction of the two legs and their section states, and
      the limit argument of note 41 section 3 with the cutoff field. Standard; used.
 J9 note39_phase. Note 39 section 4: the re-entry phase is fixed by alpha_+ = alpha_- (mod 1),
      with exactly one solution, not by Z. Read in part.
 J10 note142_edge. Note 142 sections 2 and 4: a genuine finite trip is exactly a solution of the
      winding condition A(beta,z,theta,psi) = m an integer; and every infinite edge is a limit of
      actual strictly safe finite excursions on the same (E,L). This is the correct sufficiency.
 J11 laplace_magnitude. |A| = kappa e for a Kepler conic (the Laplace vector has magnitude kappa
      times the eccentricity). Standard; not shown here.

Sources read for this file: notes 41, 142, 143 (all read in this repository); note 39 section 4
(read in part); note 92 section 1 (read in part); o8 (read). No outside source is used and nothing
rests on one. No float run is used.
"""

from chemlean import *


def must(claim: bool) -> bool:
    """A plain arithmetic or count fact, resting on nothing but its own numbers."""
    if not claim:
        raise AssertionError("claim is false")
    return True


# --- names for the checked algebra (one module-level name each) --------------------------------

kappa, a, e = (unknown(v, above=0) for v in ("kappa", "a", "e"))
Ibin, Av, n, f = (unknown(v) for v in ("Ibin", "Av", "n", "f"))
s, h, s2, h2 = (unknown(v) for v in ("s", "h", "s2", "h2"))
K, I2int, uint, dZ, B = (unknown(v) for v in ("K", "I2int", "uint", "dZ", "B"))
pstar, d = unknown("pstar"), unknown("d", above=0)

Y1, Y2, V1, V2, R, Hh, hvec = (unknown(v) for v in ("Y1", "Y2", "V1", "V2", "R", "Hh", "hvec"))
C, W1, W2 = unknown("C"), unknown("W1"), unknown("W2")
q1, q2, U1, U2 = (unknown(v) for v in ("q1", "q2", "U1", "U2"))
Umag, Smag, umag, qmag = (unknown(v) for v in ("Umag", "Smag", "umag", "qmag"))
Adot, V0 = unknown("Adot"), unknown("V0", above=0)
cwind, mwind, Bwind, beta3, Aw = (unknown(v) for v in ("cwind", "mwind", "Bwind", "beta3", "Aw"))
b1, b2 = unknown("b1"), unknown("b2")


# --- the matched limits: L, pericentre, weak clearance, the Z-discrepancy -----------------------


@theorem
def matched_spins_give_matched_L():
    """L = n s + f h is linear in the two specific spins, so matching (s,h) matches L exactly.

    This is the algebraic half of J6; the equality of energy is the other half and stays a join.
    """
    with given(s == s2, h == h2):
        return show(n * s + f * h == n * s2 + f * h2)


@theorem
def pericentre_from_laplace():
    """The limiting pericentre p* = a(1-e) = (kappa - |A|)/(2|Ibin|), given |A| = kappa e, Ibin < 0.

    A Kepler conic has Laplace magnitude |A| = kappa e (J11) and specific energy Ibin = -kappa/(2a),
    so a(1-e) = -kappa/(2 Ibin) - |A|/(2 Ibin), arranged as (kappa - |A|)/(2(-Ibin)).
    """
    with given(kappa * e == Av, Ibin == -kappa / (2 * a), a > 0, kappa > 0):
        return show((kappa - Av) / (2 * (-Ibin)) == a * (1 - e))


@theorem
def matched_data_gives_matched_pericentre():
    """If two legs share |A|, Ibin and kappa then they share p*, so a matched pair has one p*."""
    Av2, Ibin2 = unknown("Av2"), unknown("Ibin2")
    with given(Av == Av2, Ibin == Ibin2, Ibin < 0, Ibin2 < 0):
        return show((kappa - Av) / (2 * (-Ibin)) == (kappa - Av2) / (2 * (-Ibin2)))


@theorem
def weak_clearance_is_the_pericentre_inequality():
    """Weak clearance p* >= d, with p* = (kappa - |A|)/(2|Ibin|), is kappa - |A| >= 2 |Ibin| d.

    Multiply by the positive factor 2(-Ibin). This is the exact form of note 41 section 3's
    statement that the limiting binary's minimum distance is at least d; the shift-and-limit
    argument itself is the join J7.
    """
    with given(
        2 * (-Ibin) * pstar == kappa - Av,
        Ibin < 0,
        pstar >= d,
        example=[kappa == 3, Av == 1, Ibin == -1, d == 1, pstar == 1],
    ):
        return show(kappa - Av >= 2 * (-Ibin) * d, using=[2 * (-Ibin) * pstar == kappa - Av])


@theorem
def z_discrepancy_from_the_integral_bound():
    """From |dZ| <= K * integral(dt/R^2) (J1) and integral(dt/R^2) <= 8 u (J2): dZ <= 8 K u.

    So the Z-change across the excursion above radius B is at most 8 K/sqrt(B). As B increases
    this is O(1/sqrt(B)); the vanishing itself is the join J5.
    """
    with given(
        dZ <= K * I2int,
        I2int <= 8 * uint,
        K > 0,
        uint > 0,
        example=[K == 1, I2int == 1, uint == 1, dZ == 1],
    ):
        return show(dZ <= 8 * K * uint, using=[dZ <= K * I2int])


@theorem
def higher_rate_discrepancy():
    """The 1/R^3 rates (h, s, A) give a smaller change: integral(dt/R^3) * B <= int(dt/R^2).

    The factor is 1/R <= 1/B on R >= B, so with integral(dt/R^2) <= 8 u the change is at most
    8 u / B: one power sharper than the e part. Together with z_discrepancy_... this is note 41 (2).
    """
    I3int = unknown("I3int")
    with given(
        I3int * B <= I2int,
        I2int <= 8 * uint,
        B > 0,
        uint > 0,
        example=[I3int == 1, B == 1, I2int == 1, uint == 1],
    ):
        return show(I3int * B <= 8 * uint, using=[I3int * B <= I2int, I2int <= 8 * uint])


# --- the four slow rates of note 41 section 2, derived from the force bounds --------------------


@theorem
def e_dot_squared_is_h_over_R_fourth():
    """e = Y/R, e' = (V - e (e.V))/R, and |e'|^2 = |h|^2 / R^4 with h = Y x V.

    The component of V across Y is what turns the outer direction e; its size is |h|/R. So the
    squared turn rate is h^2/R^4 exactly (2-D; the 3-D form is identical per plane)."""
    with given(
        R > 0,
        R * R == Y1**2 + Y2**2,
        hvec == Y1 * V2 - Y2 * V1,
        example=[Y1 == 3, Y2 == 4, R == 5, V1 == 1, V2 == 0, hvec == -4],
    ):
        edot1 = V1 / R - Y1 * (Y1 * V1 + Y2 * V2) / (R**3)
        edot2 = V2 / R - Y2 * (Y1 * V1 + Y2 * V2) / (R**3)
        return show(edot1**2 + edot2**2 == hvec**2 / R**4)


@theorem
def e_rate_bounded_by_H_over_R_squared():
    """J1-J3 give the e rate. From |e'|^2 = h^2/R^4 and |h| <= H (J3): |e'| <= H/R^2."""
    with given(
        R > 0,
        R * R == Y1**2 + Y2**2,
        hvec**2 <= Hh**2,
        hvec == Y1 * V2 - Y2 * V1,
        example=[Y1 == 3, Y2 == 4, R == 5, V1 == 1, V2 == 0, hvec == -4, Hh == 5],
    ):
        edot1 = V1 / R - Y1 * (Y1 * V1 + Y2 * V2) / (R**3)
        edot2 = V2 / R - Y2 * (Y1 * V1 + Y2 * V2) / (R**3)
        return show(edot1**2 + edot2**2 <= Hh**2 / R**4)


@theorem
def lagrange_identity_for_the_outer_spin_rate():
    """h = Y x V, so h' = Y x V' = Y x W (the central term Y x (-e/R^2) vanishes), and
    (Y x W)^2 <= |Y|^2 |W|^2: a Cauchy-Schwarz (Lagrange) identity in the plane."""
    with given(R * R == Y1**2 + Y2**2, example=[Y1 == 3, Y2 == 4, R == 5, W1 == 1, W2 == 0]):
        cross = Y1 * W2 - Y2 * W1
        return show(cross**2 <= (Y1**2 + Y2**2) * (W1**2 + W2**2))


@theorem
def h_rate_bounded_by_C_over_R_cubed():
    """J1-J3 give the h rate. From |h'|^2 = |Y x W|^2 <= R^2 |W|^2 and |W| <= C/R^4 (J1): C/R^3."""
    with given(
        R > 0,
        R * R == Y1**2 + Y2**2,
        (W1**2 + W2**2) * R**8 <= C**2,
        C > 0,
        example=[Y1 == 3, Y2 == 4, R == 5, W1 == 0, W2 == 0, C == 1],
    ):
        cross = Y1 * W2 - Y2 * W1
        return show(cross**2 * R**6 <= C**2)


@theorem
def s_rate_is_q_cross_U_bounded_by_a_times_U():
    """s = q x u, so s' = q x U (the central term q x (-kappa q/r^3) vanishes), and
    (q x U)^2 <= |q|^2 |U|^2 <= a^2 |U|^2 by |q| = r <= a (J3)."""
    with given(
        q1**2 + q2**2 <= a**2,
        a > 0,
        example=[q1 == 0, q2 == 0, U1 == 1, U2 == 0, a == 1],
    ):
        cross = q1 * U2 - q2 * U1
        return show(cross**2 <= a**2 * (U1**2 + U2**2))


@theorem
def s_rate_bounded_by_sixteen_a_squared_over_R_cubed():
    """J1-J3 give the s rate. With |q| <= a and |U| <= 16 a/R^3 (J1): |s'| <= 16 a^2/R^3."""
    with given(
        R > 0,
        q1**2 + q2**2 <= a**2,
        (16 * a) ** 2 >= (U1**2 + U2**2) * R**6,
        a > 0,
        example=[q1 == 0, q2 == 0, U1 == 0, U2 == 0, a == 1, R == 1],
    ):
        cross = q1 * U2 - q2 * U1
        return show(cross**2 * R**6 <= (16 * a**2) ** 2)


@theorem
def A_rate_bounded_by_the_triangle_estimate():
    """J1-J3 give the A rate. A' = U x s + u x (q x U), so |A'| <= |U| (|s| + |u| |q|); with
    |s| <= a V0, |u| <= V0, |q| <= a (J3) and |U| <= 16 a/R^3 (J1) this is 32 a^2 V0/R^3."""
    with given(
        Umag >= 0,
        Smag >= 0,
        umag >= 0,
        qmag >= 0,
        R > 0,
        a > 0,
        V0 > 0,
        Umag * R**3 <= 16 * a,
        Smag <= a * V0,
        umag <= V0,
        qmag <= a,
        Adot <= Umag * Smag + umag * qmag * Umag,
        example=[Umag == 0, Smag == 0, umag == 0, qmag == 0, a == 1, V0 == 1, R == 1, Adot == 0],
    ):
        return show(Adot * R**3 <= 32 * a**2 * V0)


# --- the winding scaling and the phase count (note 142 section 2, the obstruction) --------------


@theorem
def winding_scaling_solves_for_the_binding():
    """Note 142 section 2: A(beta,z,theta,psi) = alpha_+ - alpha_- is an integer m for a real trip.

    With B = beta^(3/2) the scaled winding rate, note 142 (3) gives 3 B A -> 4 c(E); on fixing the
    winding integer A = m, B = 4c/(3m) and beta^3 = B^2 = (4c/(3m))^2 (note 142 (4))."""
    with given(
        Bwind * Aw * 3 == 4 * cwind,
        Aw == mwind,
        beta3 == Bwind * Bwind,
        cwind > 0,
        mwind > 0,
        example=[cwind == 3, mwind == 4, Bwind == 1, beta3 == 1, Aw == 4],
    ):
        return show(beta3 == (4 * cwind / (3 * mwind)) ** 2)


@theorem
def the_binding_is_unique_for_a_fixed_winding_number():
    """beta -> beta^3 is strictly increasing on beta > 0, so the binding is a function of the
    winding integer m: the phase is pinned by m together with the data, not by the data alone."""
    with given(b1 > 0, b2 > 0, b1**2 * b1 == b2**2 * b2, example=[b1 == 1, b2 == 1]):
        return show(b1 == b2)


@theorem
def the_phase_connection_is_one_equation_on_a_two_torus():
    """The obstruction to reading a return off Z alone.

    A leg-pair at a fixed data value Z has two free phases (theta_out on the outgoing leg, psi_in on
    the incoming leg): a 2-torus. A genuine connection imposes the winding equation
    A(beta,z,theta,psi) = m, ONE scalar equation (J9, J10). One equation on a 2-torus leaves a
    1-dimensional solution set, a proper subset of the torus. So there are equal-Z leg-pairs on no
    common orbit: same Z is necessary but not sufficient for a return."""
    phases = 1 + 1
    connection_equations = 1
    connecting_dim = phases - connection_equations
    return must(phases == 2) and must(connecting_dim == 1) and must(connecting_dim < phases)


# --- joins made by reading: the analysis and the standard facts, none shown ---------------------


@theorem
def force_bounds():
    """J1. Note 41 section 1: Y'' = -e/R^2 + W, |W| <= C/R^4; q'' = -kappa q/r^3 + U,
    |U| <= 16a/R^3."""
    return sorry("note 41 section 1: the tidal force bounds |W| <= C/R^4 and |U| <= 16a/R^3")


@theorem
def radial_and_integral():
    """J2. Note 41 sections 1-2: radial bound -2/R^2 <= v' <= -1/(2R^2), v^2 <= 4/R, and the
    integral bound integral(dt/R^2) <= 8/sqrt(B)."""
    return sorry("note 41 sections 1-2: the radial bound and the integral bound 8/sqrt(B)")


@theorem
def uniform_bounds():
    """J3. Note 41 section 1: on a visit r <= a, |u| < V0, |h| < H, |V| < V0, |s| <= a V0."""
    return sorry("note 41 section 1: the energy bounds r <= a, |u| < V0, |h| < H, |s| <= a V0")


@theorem
def leg_limit():
    """J4. Each parabolic leg has a limiting Z at infinity (rates integrable, R >= c t^(2/3))."""
    return sorry("a parabolic leg has a limiting Z at infinity")


@theorem
def z_match():
    """J5. Note 41 section 3: the two legs' limiting Z agree (J2 gives O(1/sqrt(B)) change)."""
    return sorry("note 41 section 3: the two parabolic legs' limiting Z agree")


@theorem
def same_E_L():
    """J6. Note 41 section 3: the two complete motions lie on the same level, so E and L agree."""
    return sorry("note 41 section 3: same E and L for the two complete motions")


@theorem
def weak_clearance():
    """J7. Note 41 section 3: the limiting binary's minimum pair distance is at least d."""
    return sorry("note 41 section 3: the limiting binary respects the floor d")


@theorem
def compactness():
    """J8. Arzela-Ascoli / diagonal extraction of the legs and their section states."""
    return sorry("diagonal extraction of the two parabolic legs and the cutoff limit argument")


@theorem
def note39_phase():
    """J9. Note 39 section 4: the re-entry phase is fixed by alpha_+ = alpha_- (mod 1), not Z."""
    return sorry("note 39 section 4: the re-entry phase equation, with exactly one solution")


@theorem
def note142_edge():
    """J10. Note 142 sections 2 and 4: a trip is exactly A = m; every edge is a limit of trips."""
    return sorry("note 142 sections 2 and 4: the winding condition, and the edge as a limit")


@theorem
def laplace_magnitude():
    """J11. |A| = kappa e for a Kepler conic (Laplace vector magnitude). Standard; not shown."""
    return sorry("Laplace vector magnitude |A| = kappa e")


@theorem
def the_whole_lemma():
    """The checked content of the matched-limits lemma, up to the named read joins J1 to J11."""
    return (
        matched_spins_give_matched_L()
        and pericentre_from_laplace()
        and matched_data_gives_matched_pericentre()
        and weak_clearance_is_the_pericentre_inequality()
        and z_discrepancy_from_the_integral_bound()
        and higher_rate_discrepancy()
        and e_dot_squared_is_h_over_R_fourth()
        and e_rate_bounded_by_H_over_R_squared()
        and lagrange_identity_for_the_outer_spin_rate()
        and h_rate_bounded_by_C_over_R_cubed()
        and s_rate_is_q_cross_U_bounded_by_a_times_U()
        and s_rate_bounded_by_sixteen_a_squared_over_R_cubed()
        and A_rate_bounded_by_the_triangle_estimate()
        and winding_scaling_solves_for_the_binding()
        and the_binding_is_unique_for_a_fixed_winding_number()
        and the_phase_connection_is_one_equation_on_a_two_torus()
    )
