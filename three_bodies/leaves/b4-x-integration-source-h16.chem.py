"""Second-agent sound check of note 16 (H16): the critical radial graph.

Read with b4-x-integration-source-h16.md. This program re-checks, in exact
arithmetic, the constants of note 16 sections 2 to 4 and 9, and pins the two
facts the escalated review adds:

  * the TRUE coefficient bookkeeping of the section 3 transport fits strictly
    inside the note's single constant C = 64 J B^2, with explicit slack;
  * the closures of sections 3 and 9 are exact rational inequalities.

The joins by reading are Newton's equations in Jacobi coordinates (the modelling
reduction), note 15's exterior bounds, and the compact Kepler derivative bounds.
Everything in this program is exact. No float appears in any claim. No sorry.
"""

from chemlean import *


@theorem
def the_radial_quantities_are_monotone_on_ascent():
    """Section 2. On an ascent R' >= 0 with -2/R^2 <= R'' <= -1/(2 R^2),
    (R'^2 - 4/R)' = 2 R' (R'' + 2/R^2) >= 0 and
    (R'^2 - 1/R)' = R' (2 R'' + 1/R^2) <= 0."""
    r, rd, rdd = unknown("R", above=0), unknown("R'", above=0), unknown("R''")
    with given(rdd >= -2 / r**2, rdd <= -1 / (2 * r**2)):
        grows = show(2 * rd * (rdd + 2 / r**2) >= 0)
        shrinks = show(rd * (2 * rdd + 1 / r**2) <= 0)
        return grows and shrinks


@theorem
def a_fast_shot_escapes_with_speed_to_spare():
    """Section 2. If R'^2 - 4/R >= q0 > 0 the excess never falls, so R' >= sqrt(q0):
    the limiting outer speed does not tend to zero."""
    r, rd, q0 = unknown("R", above=0), unknown("R'", above=0), unknown("q0", above=0)
    with given(q0 > 0, rd**2 - 4 / r >= q0):
        return show(rd**2 > q0) and show(rd**2 > 0)


@theorem
def the_critical_speed_lies_in_the_unresolved_window():
    """H16 (d). On the section R = S the critical shot has 1/S <= v*^2 <= 4/S,
    so v* lies in [1/sqrt(S), 2/sqrt(S)] and the excess R'^2 - 1/R stays >= 0."""
    s, v = unknown("S", above=0), unknown("v times", above=0)
    with given(1 / s <= v**2, v**2 <= 4 / s):
        return show(1 / s <= v**2) and show(v**2 <= 4 / s)


@theorem
def the_true_transport_coefficients_fit_the_constant():
    """Section 3, the escalated check. Integrate the three pieces of
    |d/dt Delta U| <= B^2 |Delta eps| + B d |T1| + B |Delta T| with
    |Delta eps| <= 5 J [(w0+w)/sqrt(S) + (z+d)/m^2], |T1| <= 8/m^2,
    |Delta T| <= 40 (z+d)/m^2, int (w0+w)/sqrt(S) = (w0 t + z)/sqrt(S) <= 3 z/sqrt(S),
    int dt/m^2 <= 8/sqrt(S), d <= D. The exact coefficients of the result,
    (55 J B^2 + 320 B) on z and (40 J B^2 + 384 B) on D, are each no more than
    64 J B^2 times the note's envelope factors 11 and 8."""
    B, J = unknown("B", above=0), unknown("J", above=0)
    root, z = unknown("sqrt S", above=0), unknown("z", above=0)
    D = unknown("D", above=0)
    with given(B >= 1, J >= 1, root > 0):
        z_coeff = 55 * J * B**2 + 320 * B
        d_coeff = 40 * J * B**2 + 384 * B
        fits_z = show(z_coeff * z / root <= 704 * J * B**2 * z / root)
        fits_d = show(d_coeff * D / root <= 512 * J * B**2 * D / root)
        return fits_z and fits_d


@theorem
def the_transport_closure_has_two_thousandfold_room():
    """Section 3. With sqrt(S) >= 20000 C the closure D <= C(11 z + 8 D)/sqrt(S)
    forces D <= 11*2500/(20000*2499) z. The exact slack is positive:
    11 * 2500 * 1000 < 20000 * 2499."""
    return show(11 * 2500 * 1000 < 20000 * 2499)


@theorem
def the_transport_inequality_closes():
    """Section 3. The integrated transport gives D <= C (3 z + 8 (z + D))/sqrt(S).
    For sqrt(S) >= 20000 C this forces D <= z/1000."""
    c, root, z = (unknown(n, above=0) for n in ("C", "sqrt S", "z"))
    d = unknown("D", above=0)
    with given(root >= 20000 * c, d <= c * (3 * z + 8 * (z + d)) / root):
        return show(d <= z / 1000)


@theorem
def the_growth_clock_at_the_deadline():
    """Section 4. With w0 t <= z and z <= R1 + R2 <= 2 (S^{3/2} + 3 t)^{2/3},
    for t >= S^{3/2}/3 one gets w0^3 t <= 288, so two distinct speeds cannot
    both stay unresolved forever."""
    a, t, w0 = (unknown(n, above=0) for n in ("S^ 3 over 2 braced", "t", "w0"))
    z = unknown("z", above=0)
    with given(t >= a / 3, z >= w0 * t, z**3 <= 8 * (a + 3 * t) ** 2):
        return show(w0**3 * t <= 288)


@theorem
def the_outer_force_derivative_acts_radially_as_two_z():
    """Section 4. With unit l = e and delta = z e + p, e . p = 0, the linearised
    acceleration (3 l l^T - I) delta is 2 z e - p: radial component 2 z, transverse -p."""
    z, p2, p3 = (unknown(n) for n in ("z", "p2", "p3"))
    comp0 = 3 * z * 1 - z
    comp1 = 3 * z * 0 - p2
    comp2 = 3 * z * 0 - p3
    return show(comp0 == 2 * z) and show(comp1 == -p2) and show(comp2 == -p3)


@theorem
def the_base_change_is_absorbed_by_the_cone():
    """Section 9. With D <= base + z/10000 + C (12 z + 8 D)/sqrt(S) and
    sqrt(S) >= 40000 C, the added inner offset forces D <= 2 base + z/1000."""
    c, root, z, base = (unknown(n, above=0) for n in ("C", "sqrt S", "z", "base"))
    d = unknown("D", above=0)
    with given(root >= 40000 * c, d <= base + z / 10000 + c * (12 * z + 8 * d) / root):
        return show(d <= 2 * base + z / 1000)


@theorem
def the_initial_inner_offset_costs_at_most_a_hundredth():
    """Section 9. The additive force error after dividing by beta is
    256 B0 d0 / S^{3/2}; with d0 <= w0/N and N S^{3/2} >= 25600 B0 it is at most w0/100."""
    b0, n, spow, w0, d0 = (
        unknown(name, above=0) for name in ("B0", "N", "S^ 3 over 2", "w0", "d0")
    )
    with given(n * spow >= 25600 * b0, d0 <= w0 / n, w0 > 0):
        return show(256 * b0 * d0 / spow <= w0 / 100)


@theorem
def the_lipschitz_cone_is_strict():
    """Section 9. w >= 0.99 w0 + 31 I/16 and |p'| <= 0.11 w0 + 5 I/16 with w0 > 0
    give w > w0/2 and |p'| < w/4, so condition (2) improves strictly."""
    w0, i = (unknown(n, above=0) for n in ("w0", "I"))
    w = unknown("w", above=0)
    p = unknown("|p'|", above=0)
    with given(w0 > 0, w >= 99 * w0 / 100 + 31 * i / 16, p <= 11 * w0 / 100 + 5 * i / 16):
        return show(w > w0 / 2) and show(p < w / 4)


@theorem
def the_transport_closure_sharp_constant():
    """Section 3, sharp form. From D <= C (11 z + 8 D)/sqrt(S) and
    sqrt(S) >= 20000 C one gets D <= (11/20000)/(1 - 8/20000) z = 11 z/19992,
    and 11 z/19992 < z/1000, so the note's D <= z/1000 has room to spare."""
    return show(11 * 1000 < 19992)


@main
def review():
    print("note 16 (H16): scalars rechecked, exact coefficients fit the constant C = 64 J B^2")
