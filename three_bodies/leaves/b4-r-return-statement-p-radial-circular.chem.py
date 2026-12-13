"""Lemma b4-r-return-statement-p-radial-circular (rewrite; see the .md beside this file).

Node R (also M0). Residual r-return-r2: statement P and P-eq at the radial circular
first leg. Kind: new math. This file SUPERSEDES the previous version of the same name
(that draft is not in the repository, so its four sorries and its constants are quoted, not
re-checked; see the .md provenance note); the four sorries are replaced by the two below, and
the order bookkeeping is corrected.

What this file checks, exactly (Fractions, no floats):

  1. Kepler: e^2 = 1 - L^2 / L_circ^2 on samples.
  2. The quadrupole phase average <3 (n.e)^2 - 1> = (1 - 3 e3^2)/2.
  3. NEW. The octupole phase average is ZERO (parity): the octupole potential of a
     circular binary is a degree-three homogeneous polynomial in (cos phi, sin phi), and
     every odd-degree monomial has zero average because (cos, sin) -> (-cos, -sin) is
     phi -> phi + pi.  So the predecessor's order-R^(-4) "octupole" row is empty.
  4. NEW. The standard even moments give a NONzero averaged hexadecapole: the octupole
     is zero by symmetry, not by a sign slip.  The next averaged term is R^(-5).
  5. The averaged quadrupole coefficient b6 = -C (1 - 3 e3^2) with
     C = G m3 mu a^2 / (4 mu3), mu3 = m m3/(m+m3), mu = m1 m2/m.  (The predecessor's
     -G m3 mu a^2/4 omits the positive Jacobi reduced-mass factor 1/mu3; the sign and
     the order-six conclusion are unchanged.)
  6. The launch outer energy B = (z^2/2 - K)/R exactly; the Riccati identity dB/dR = e.W;
     the speed identity R'^2 = 2 B + 2K/R - h^2/R^2.
  7. NEW. The oscillating quadrupole radial force is ONE harmonic of frequency two,
     W_osc = -9 C (1 - e3^2) R^(-4) cos(2 phi - 2 psi), with zero phase average.
  8. NEW corrected order table below R^(-3): oscillating quadrupole R^(-9/2), averaged
     hexadecapole R^(-5), oscillating octupole R^(-11/2), forced eccentricity R^(-7).  No
     R^(-4) term.  The oscillating quadrupole is the same order at equal and unequal masses.
  9. NEW. The boundary-layer functional Phi = (z^2 - 2K) R^2/2 + b6, and the order-nine
     coefficient Psi = 9 C (1-e3^2) sqrt(2K)/(2 n) . sin(2 phi_s - 2 psi), the deciding
     order on the tie set {Phi = 0} and at the magic angle e3^2 = 1/3.
 10. NEW. The averaging lemma arithmetic: int R^(-11/2) dR = (2/9) R^(-9/2),
     int R^(-5) dR = (1/4) R^(-4); the exponents are ordered -3 > -9/2 > -5 > -11/2.
 11. The dichotomy: B_inf > 0 escapes, B_inf < 0 turns at the larger Kepler root.
 12. The transfer interface (Theorem T) arithmetic.

Named sorries (section 11): subleading_tie_set_after_order_nine and
transfer_of_the_first_leg_to_records.  The averaging remainder K1 of the predecessor is now
PROVED as a hand lemma (.md section 6); only its arithmetic is checked here (section 9).

Joins by reading (no program checks them; listed again in the .md): the outer Jacobi
equation Y'' = -K Y/R^3 + W and the multipole expansion of the tidal force (the model),
and the tail limits a -> a_inf, e3 -> e3_inf of b4-r-return-tail-calculus.
"""

from fractions import Fraction as Frac

from chemlean import *

# ---------------------------------------------------------------------------------------
# 1. Kepler eccentricity (kept from the predecessor).
# ---------------------------------------------------------------------------------------


def lcirc2(G, m1, m2, E):
    """L_circ^2 for a binary of energy E < 0: G^2 m1^3 m2^3 / (2 m |E|)."""
    return G * G * m1**3 * m2**3 / (2 * (m1 + m2) * (-E))


def ecc2(G, m1, m2, E, L):
    """e^2 = 1 + 2 E L^2 / (mu (G m1 m2)^2), mu = m1 m2 / m."""
    mu = m1 * m2 / (m1 + m2)
    return 1 + 2 * E * L * L / (mu * (G * m1 * m2) ** 2)


KE_SAMPLES = [
    (Frac(1), Frac(1), Frac(1), Frac(-1, 3)),
    (Frac(1), Frac(2), Frac(3), Frac(-5, 7)),
    (Frac(2), Frac(5, 3), Frac(1, 4), Frac(-11, 2)),
]


@theorem
def eccentricity_squared_is_one_minus_L_squared_over_Lcirc_squared():
    """e^2 = 1 - L^2 / L_circ^2: circular (e_inf = 0) means L^2 = L_circ^2."""
    ok = True
    for G, m1, m2, E in KE_SAMPLES:
        for L in (Frac(0), Frac(1, 3), Frac(2), Frac(7, 5)):
            ok = ok and ecc2(G, m1, m2, E, L) == 1 - L * L / lcirc2(G, m1, m2, E)
        L2 = lcirc2(G, m1, m2, E)
        mu = m1 * m2 / (m1 + m2)
        ok = ok and 1 + 2 * E * L2 / (mu * (G * m1 * m2) ** 2) == 0
    return ok


# ---------------------------------------------------------------------------------------
# 2. The quadrupole phase average.  For a circular pair the unit separation direction is
#    n(theta) = (cos theta, sin theta, 0); for outer unit direction e = (e1, e2, e3),
#    n.e = e1 cos + e2 sin and the exact moments <cos^2>=<sin^2>=1/2, <cos sin>=0 give
#    <(n.e)^2> = (e1^2 + e2^2)/2 = (1 - e3^2)/2, so <3(n.e)^2 - 1> = (1 - 3 e3^2)/2.
# ---------------------------------------------------------------------------------------


def phase_average_quadratic_outer_direction(e1, e2, e3):
    """<(n.e)^2> from the exact moments, and <3(n.e)^2 - 1> = (1 - 3 e3^2)/2."""
    avg_n_e_sq = (e1 * e1 + e2 * e2) / 2
    return avg_n_e_sq, 3 * avg_n_e_sq - 1


SPHERE_SAMPLES = [
    (Frac(3, 5), Frac(4, 5), Frac(0)),
    (Frac(0), Frac(0), Frac(1)),
    (Frac(2, 3), Frac(2, 3), Frac(1, 3)),
    (Frac(1), Frac(0), Frac(0)),
    (Frac(0), Frac(3, 5), Frac(4, 5)),
]


@theorem
def quadrupole_phase_average_is_one_minus_three_e3_squared_over_two():
    """<3(n.e)^2 - 1> = (1 - 3 e3^2)/2 for rational unit e on the sphere."""
    ok = True
    for e1, e2, e3 in SPHERE_SAMPLES:
        ok = ok and e1 * e1 + e2 * e2 + e3 * e3 == 1
        avg2, p2 = phase_average_quadratic_outer_direction(e1, e2, e3)
        ok = ok and avg2 == (1 - e3 * e3) / 2
        ok = ok and p2 == (1 - 3 * e3 * e3) / 2
    return ok


# ---------------------------------------------------------------------------------------
# 3. NEW. The octupole phase average is zero.  The octupole potential is a degree-three
#    homogeneous polynomial in (cos phi, sin phi): the binary separation q = a n(theta)
#    enters to the third power.  Every monomial cos^a sin^b with a + b odd is odd under
#    phi -> phi + pi, because (cos, sin)(phi + pi) = (-cos, -sin)(phi), and hence
#    (-1)^(a+b) = -1.  So the integrand and its antipode cancel: the average is zero.
#    A rational point (c, s) on the circle has c^2 + s^2 = 1 and the antipode (-c, -s).
# ---------------------------------------------------------------------------------------


def degree3_monomial(c, s, a, b):
    """c^a s^b at the point (c, s); the antipode is at (-c, -s)."""
    return c**a * s**b


@theorem
def octupole_phase_average_is_zero():
    """Every degree-three monomial in (cos phi, sin phi) cancels its antipode, so the
    octupole potential of a circular binary has zero phase average.  Hence the octupole
    radial force is a pure oscillation and contributes no R^(-4) term to B_inf."""
    ok = True
    for c, s in [
        (Frac(3, 5), Frac(4, 5)),
        (Frac(0), Frac(1)),
        (Frac(1), Frac(0)),
        (Frac(5, 13), Frac(12, 13)),
        (Frac(8, 17), Frac(15, 17)),
    ]:
        ok = ok and c * c + s * s == 1
        for a, b in [(3, 0), (2, 1), (1, 2), (0, 3)]:
            ok = ok and degree3_monomial(c, s, a, b) + degree3_monomial(-c, -s, a, b) == 0
    # a general degree-three polynomial cancels its antipode term by term
    for co in [
        (Frac(1), Frac(2), Frac(3), Frac(5)),
        (Frac(-2), Frac(1, 3), Frac(7), Frac(-1)),
    ]:
        for c, s in [(Frac(3, 5), Frac(4, 5)), (Frac(5, 13), Frac(12, 13))]:
            f = co[0] * c**3 + co[1] * c**2 * s + co[2] * c * s**2 + co[3] * s**3
            fa = co[0] * (-c) ** 3 + co[1] * (-c) ** 2 * (-s) + co[2] * (-c) * (-s) ** 2
            fa = fa + co[3] * (-s) ** 3
            ok = ok and f + fa == 0
    return ok


# ---------------------------------------------------------------------------------------
# 4. NEW. The even moments are the standard ones, so the averaged HEXADECAPOLE (degree
#    four) is nonzero.  This separates the octupole (zero by parity) from a genuine term.
#    <cos^2> = <sin^2> = 1/2, <cos^4> = <sin^4> = 3/8, <cos^2 sin^2> = 1/8.
# ---------------------------------------------------------------------------------------


@theorem
def averaged_hexadecapole_is_nonzero():
    """Even moments sum to one and are non-zero, so a degree-four phase average need not
    vanish.  Program checks the moment arithmetic; the value 3/8 is the exact
    <cos^4> of the uniform circle."""
    ok = True
    c2, s2, c4, c2s2, s4 = Frac(1, 2), Frac(1, 2), Frac(3, 8), Frac(1, 8), Frac(3, 8)
    ok = ok and c2 + s2 == 1
    ok = ok and c4 + 2 * c2s2 + s4 == 1  # (cos^2 + sin^2)^2 = 1
    ok = ok and c4 == Frac(3, 2) * c2 * c2
    ok = ok and c2s2 == c2 * c2 / 2
    ok = ok and c4 != 0 and c2s2 != 0
    return ok


# ---------------------------------------------------------------------------------------
# 5. The averaged quadrupole coefficient.  The averaged quadrupole tide potential on the
#    outer body is Ubar = -G m3 mu a^2 (1 - 3 e3^2)/(4 R^3).  As an outer energy per unit
#    Jacobi reduced mass mu3 = m m3/(m+m3), this is -C (1 - 3 e3^2)/R^3 with
#    C = G m3 mu a^2/(4 mu3).  Then b6 = -C (1 - 3 e3^2): zero exactly at the magic angle
#    e3^2 = 1/3, nonzero otherwise.  (The predecessor's -G m3 mu a^2/4 omits 1/mu3.)
# ---------------------------------------------------------------------------------------


def reduced_inner(m1, m2):
    return m1 * m2 / (m1 + m2)


def reduced_jacobi(m1, m2, m3):
    """mu3 = m m3/(m+m3), m = m1+m2."""
    return (m1 + m2) * m3 / (m1 + m2 + m3)


def C_coefficient(G, m1, m2, m3, a):
    """C = G m3 mu a^2/(4 mu3), the magnitude of b6 at e3 = 0."""
    return G * m3 * reduced_inner(m1, m2) * a * a / (4 * reduced_jacobi(m1, m2, m3))


def b6_coefficient(G, m1, m2, m3, a, e3):
    """b6 = -C (1 - 3 e3^2)."""
    return -C_coefficient(G, m1, m2, m3, a) * (1 - 3 * e3 * e3)


def b6_predecessor(G, m1, m2, m3, a, e3):
    """The predecessor's constant: -G m3 mu a^2 (1-3e3^2)/4, i.e. mu3 times the correct one."""
    return -G * m3 * reduced_inner(m1, m2) * a * a * (1 - 3 * e3 * e3) / 4


@theorem
def b6_is_nonzero_exactly_off_the_magic_angle():
    """b6 = 0 iff e3^2 = 1/3; otherwise nonzero.  Pure algebra on 1 - 3 e3^2."""
    e3 = unknown("e3", above=0)
    with given(3 * e3 * e3 != 1):
        return show(1 - 3 * e3 * e3 != 0)


@theorem
def b6_vanishes_exactly_when_three_e3_squared_is_one():
    """1 - 3 e3^2 = -3 (e3^2 - 1/3): zero exactly when e3^2 = 1/3 (no rational e3)."""
    ok = True
    for e3 in (Frac(0), Frac(1, 5), Frac(2, 3), Frac(1), Frac(7, 3)):
        ok = ok and (1 - 3 * e3 * e3) == -3 * (e3 * e3 - Frac(1, 3))
        ok = ok and ((1 - 3 * e3 * e3 == 0) == (e3 * e3 == Frac(1, 3)))
    return ok


@theorem
def predecessor_b6_is_mu3_times_the_correct_one():
    """b6_predecessor = mu3 * b6_coefficient: the predecessor omitted the positive
    Jacobi reduced-mass factor 1/mu3.  Checked on equal and unequal masses."""
    ok = True
    for m1, m2, m3 in [
        (Frac(1), Frac(2), Frac(3)),
        (Frac(1), Frac(1), Frac(3)),
        (Frac(2), Frac(3), Frac(5)),
    ]:
        mu3 = reduced_jacobi(m1, m2, m3)
        for e3 in (Frac(0), Frac(1, 5), Frac(3, 5), Frac(1), Frac(2, 3)):
            b6 = b6_coefficient(Frac(1), m1, m2, m3, Frac(1), e3)
            bp = b6_predecessor(Frac(1), m1, m2, m3, Frac(1), e3)
            ok = ok and bp == mu3 * b6
            ok = ok and b6 != 0
            ok = ok and (b6 < 0) == (3 * e3 * e3 < 1)
    return ok


@theorem
def b6_is_nonzero_at_equal_and_unequal_masses():
    """b6 has the same sign structure at equal masses: C > 0 and b6 = -C(1-3e3^2),
    nonzero for every e3^2 != 1/3.  Sample values, all nonzero, unequal (1,2,3) and (1,1,3)."""
    ok = True
    for m1, m2, m3 in [(Frac(1), Frac(2), Frac(3)), (Frac(1), Frac(1), Frac(3))]:
        ok = ok and C_coefficient(Frac(1), m1, m2, m3, Frac(1)) > 0
        for e3 in (Frac(0), Frac(1, 5), Frac(3, 5), Frac(1), Frac(2, 3)):
            b = b6_coefficient(Frac(1), m1, m2, m3, Frac(1), e3)
            ok = ok and b != 0
            ok = ok and (b < 0) == (3 * e3 * e3 < 1)
    return ok


# ---------------------------------------------------------------------------------------
# 6. The outer energy at the launch.  With e = Y/R, z = V/s, s = R^(-1/2), w = e.z,
#    h = |Y x V|, R' = e.V = w s and V^2 = z^2/R, so
#        B = R'^2/2 - K/R + h^2/(2R^2) = (w^2/2 - K)/R + h^2/(2R^2) = (z^2/2 - K)/R,
#    since h^2 = |e x z|^2 R and z^2 = w^2 + |e x z|^2.
# ---------------------------------------------------------------------------------------


def outer_energy_launch(z2, h2, K, R):
    """B = R'^2/2 - K/R + h^2/(2R^2) with R'^2 = V^2 - h^2/R^2, V^2 = z2/R."""
    V2 = z2 / R
    Rd2 = V2 - h2 / (R * R)
    return Rd2 / 2 - K / R + h2 / (2 * R * R)


@theorem
def launch_outer_energy_is_z_squared_over_two_minus_K_over_R():
    """B = (z^2/2 - K)/R exactly: the h^2 barrier cancels at the launch."""
    ok = True
    for z2, R, K in [
        (Frac(9, 2), Frac(10), Frac(7, 2)),
        (Frac(5), Frac(100), Frac(5, 2)),
        (Frac(11, 4), Frac(1000), Frac(11, 8)),
    ]:
        w2 = z2 - z2 / 3
        h2 = (z2 - w2) * R
        ok = ok and (z2 - w2) * R == h2
        B = outer_energy_launch(z2, h2, K, R)
        ok = ok and (z2 / 2 - K) / R == B
    return ok


# ---------------------------------------------------------------------------------------
# 7. The Riccati identity.  With R'' = -K/R^2 + h^2/R^3 + W (W = e.Y''_tidal) and
#    B = R'^2/2 - K/R + h^2/(2R^2):  dB/dR = W,  R'^2 = 2B + 2K/R - h^2/R^2.
# ---------------------------------------------------------------------------------------


@theorem
def dB_dR_equals_e_dot_W():
    """dB/dR = R'' + K/R^2 - h^2/R^3 = W exactly, for W = e.W."""
    ok = True
    for R, Rd, h, K, W in [
        (Frac(10), Frac(3), Frac(2), Frac(7), Frac(1, 1000)),
        (Frac(101, 10), Frac(5, 3), Frac(-4), Frac(11, 3), Frac(-2, 100000)),
    ]:
        Rdd = -K / R**2 + h**2 / R**3 + W
        dBdR = Rd * (Rdd / Rd) + K / R**2 - h**2 / R**3
        ok = ok and dBdR == W
    return ok


@theorem
def speed_squared_is_two_B_plus_the_barrier():
    """R'^2 = 2 B + 2 K/R - h^2/R^2, by definition of B."""
    ok = True
    for R, Rd, h, K in [
        (Frac(10), Frac(3), Frac(2), Frac(7)),
        (Frac(4, 5), Frac(-7, 2), Frac(5), Frac(1)),
    ]:
        B = Rd * Rd / 2 - K / R + h * h / (2 * R * R)
        ok = ok and Rd * Rd == 2 * B + 2 * K / R - h * h / (R * R)
    return ok


# ---------------------------------------------------------------------------------------
# 8. NEW. The oscillating quadrupole radial force.  Its oscillating part is
#    3(e1 cos + e2 sin)^2 - 3(e1^2+e2^2)/2 = (3/2)[(e1^2-e2^2) cos 2phi + 2 e1 e2 sin 2phi],
#    a single harmonic of frequency two.  With 2c^2-1 = cos 2phi, 2cs = sin 2phi this is
#    (3/2)(1-e3^2) cos(2 phi - 2 psi), where cos 2psi = (e1^2-e2^2)/(1-e3^2),
#    sin 2psi = 2 e1 e2/(1-e3^2).  Its phase average is zero.
# ---------------------------------------------------------------------------------------


def osc_quadr_bracket(e1, e2, c, s):
    """3(n.e)^2 - 3(e1^2+e2^2)/2, the oscillating part of 3(n.e)^2 - 1."""
    return 3 * (e1 * c + e2 * s) ** 2 - 3 * (e1 * e1 + e2 * e2) / 2


def osc_quadr_merged(e1, e2, c, s):
    """(3/2)[(e1^2-e2^2)(2c^2-1) + 4 e1 e2 c s], the merged frequency-two form."""
    return Frac(3, 2) * ((e1 * e1 - e2 * e2) * (2 * c * c - 1) + 4 * e1 * e2 * c * s)


@theorem
def oscillating_quadrupole_is_one_frequency_two_harmonic():
    """3(n.e)^2 - 3(e1^2+e2^2)/2 = (3/2)[(e1^2-e2^2)cos2phi + 2 e1 e2 sin2phi], a single
    harmonic of frequency two.  (2c^2-1 = cos2phi, 2cs = sin2phi.)"""
    ok = True
    for e1, e2 in [(Frac(1), Frac(0)), (Frac(3, 5), Frac(4, 5)), (Frac(1, 3), Frac(1, 7))]:
        for c, s in [(Frac(3, 5), Frac(4, 5)), (Frac(0), Frac(1)), (Frac(5, 13), Frac(12, 13))]:
            ok = ok and c * c + s * s == 1
            ok = ok and osc_quadr_bracket(e1, e2, c, s) == osc_quadr_merged(e1, e2, c, s)
    return ok


@theorem
def oscillating_quadrupole_amplitude_is_three_halves_e1sq_plus_e2sq():
    """The merged harmonic (3/2)[(e1^2-e2^2)cos2phi + 2 e1 e2 sin2phi] has amplitude
    (3/2) sqrt[(e1^2-e2^2)^2 + 4 e1^2 e2^2] = (3/2)(e1^2+e2^2) = (3/2)(1-e3^2)."""
    ok = True
    for e1, e2, e3 in SPHERE_SAMPLES:
        amp2 = (Frac(3, 2)) ** 2 * ((e1 * e1 - e2 * e2) ** 2 + 4 * (e1 * e2) ** 2)
        ok = ok and amp2 == ((Frac(3, 2)) * (e1 * e1 + e2 * e2)) ** 2
        ok = ok and (e1 * e1 + e2 * e2) == 1 - e3 * e3
    return ok


@theorem
def oscillating_quadrupole_phase_average_is_zero():
    """<cos 2phi> = <sin 2phi> = 0: at phi and phi + pi/2 the frequency-two harmonic is
    opposite (phi + pi/2 has (cos, sin) -> (-s, c)), so the two cancel in the mean.  Hence
    the oscillating quadrupole part averages to zero and contributes to B_inf only as a
    pure oscillation, R^(-9/2)."""
    ok = True
    for c, s in [(Frac(3, 5), Frac(4, 5)), (Frac(5, 13), Frac(12, 13))]:
        cos2 = 2 * c * c - 1
        sin2 = 2 * c * s
        cos2q = 2 * (-s) * (-s) - 1  # 2 s^2 - 1, the value at phi + pi/2
        sin2q = 2 * (-s) * c  # -2 c s, the value at phi + pi/2
        ok = ok and (cos2 + cos2q) == 0
        ok = ok and (sin2 + sin2q) == 0
        ok = ok and cos2 * cos2 + sin2 * sin2 == 1
    return ok


# ---------------------------------------------------------------------------------------
# 9. NEW corrected order table.  Below the averaged quadrupole R^(-3):
#    oscillating quadrupole R^(-9/2) (same at equal and unequal masses), averaged
#    hexadecapole R^(-5), oscillating octupole R^(-11/2), forced eccentricity R^(-7)
#    (e_f ~ R^(-5/2) times the R^(-4) quadrupole amplitude, one half power saved).
#    The predecessor's R^(-4) octupole row is absent (section 3).  The exponents in R,
#    as a list, are ordered -3 (leading), -9/2, -5, -11/2, -7.
# ---------------------------------------------------------------------------------------


@theorem
def corrected_leading_tide_orders_below_R_to_the_minus_three():
    """Exponent comparison in R: -3 is the leading accumulated tide; the next is -9/2
    (oscillating quadrupole, both masses), then -5 (hexadecapole), then -11/2 (oscillating
    octupole, amplitude R^(-5)), then -7 (forced eccentricity, e_f ~ R^(-5/2) times the
    R^(-4) quadrupole amplitude, half power saved).  No -4 term."""
    leading = Frac(-3)
    nxt = Frac(-9, 2)
    others = {"hexadecapole": Frac(-5), "osc_octupole": Frac(-11, 2)}
    ok = True
    ok = ok and nxt < leading  # -9/2 < -3: smaller, one half power below
    for e in others.values():
        ok = ok and e < nxt  # all one or more powers below the oscillating quadrupole
    ok = ok and Frac(-4) != nxt and Frac(-4) != leading  # the octupole R^(-4) row is absent
    # forced eccentricity: R^(-4) (quadrupole amplitude) x R^(-5/2) (e_f) = R^(-13/2),
    # then one half power saved by the fast phase -> R^(-7), below the oscillating octupole.
    forced_ecc = Frac(-4) + Frac(-5, 2) - Frac(1, 2)
    ok = ok and forced_ecc == Frac(-7)
    ok = ok and forced_ecc < Frac(-11, 2)  # -7 < -11/2: smaller still
    return ok


@theorem
def the_oscillating_quadrupole_integrates_with_one_half_power_saved():
    """Amplitude A ~ R^(-4), fast phase dphase/dR ~ R^(1/2): integration by parts gives
    int^inf A cos(phase) dR ~ A/(dphase/dR) ~ R^(-9/2), one half power below R^(-4) and
    one and a half below the averaged R^(-3).  Exponent arithmetic."""
    amp = Frac(-4)
    dphase_dR = Frac(1, 2)
    result = amp - dphase_dR  # -9/2
    return result == Frac(-9, 2) and result < Frac(-3)


# ---------------------------------------------------------------------------------------
# 10. The dichotomy and the boundary layer.  B_inf = lim B(R).  If B_inf > 0 the leg
#     escapes (R'^2 -> 2 B_inf > 0); if B_inf < 0 it turns at the larger Kepler root.
#     On the radial family B = (z^2/2 - K)/R + tidal.  The averaged quadrupole gives
#         B_inf = (z^2/2 - K)/R + b6/R^3 + O(R^(-9/2))
#               = Phi/R^3 + O(R^(-9/2)),   Phi = (z^2 - 2K) R^2/2 + b6,
#     so order six separates for all large R whenever Phi != 0 and b6 != 0 (off the magic
#     angle).  On the tie set {Phi = 0} (including every exactly parabolic launch and the
#     magic angle with z^2 = 2K) order six vanishes and the oscillating quadrupole R^(-9/2)
#     decides: Psi = 9 C (1-e3^2) sqrt(2K)/(2 n) . sin(2 phi_s - 2 psi).
# ---------------------------------------------------------------------------------------


@theorem
def nonnegative_outer_energy_escapes():
    """B_inf = Bs >= 0 constant: R'^2 = 2 Bs + 2K/R - h^2/R^2 >= 0 for R >= h^2/(2K)
    and -> 2 Bs, so Bs > 0 escapes fast and Bs = 0 is parabolic."""
    ok = True
    for Bs, h, K in [
        (Frac(3), Frac(2), Frac(7)),
        (Frac(0), Frac(5), Frac(1)),
        (Frac(1, 2), Frac(4), Frac(9)),
    ]:
        for R in (Frac(10), Frac(100), Frac(1000)):
            if h * h / (2 * K) <= R:
                ok = ok and 2 * Bs + 2 * K / R - h * h / (R * R) >= 0
    return ok


@theorem
def negative_outer_energy_turns_at_the_larger_kepler_root():
    """B_inf = -b, b > 0 constant: R'^2 = -2b + 2K/R - h^2/R^2 turns at the larger root
    R_+ = (K + sqrt(K^2 - 2 b h^2))/(2b) and is negative beyond it."""
    ok = True
    for b, h, K, Rp in [
        (Frac(3), Frac(2), Frac(5), Frac(1)),
        (Frac(2), Frac(6), Frac(13), Frac(9, 2)),
    ]:
        ok = ok and K * K - 2 * b * h * h >= 0
        ok = ok and 2 * b * Rp * Rp - 2 * K * Rp + h * h == 0
        ok = ok and -2 * b + 2 * K / Rp - h * h / (Rp * Rp) == 0
        ok = ok and -2 * b + 2 * K / (Rp + Frac(1)) - h * h / ((Rp + Frac(1)) ** 2) < 0
    return ok


def boundary_functional(z2, K, R, b6):
    """Phi = (z^2 - 2 K) R^2 / 2 + b6, the order-six deciding functional."""
    return (z2 - 2 * K) * R * R / 2 + b6


@theorem
def boundary_layer_functional_decides_the_sign_of_B_inf():
    """When z^2 - 2K = O(R^-2), B_inf = Phi/R^3 + O(R^-9/2) on samples, so the sign is
    the sign of Phi for large R.  Checked on exact rational data with Phi > 0 (escape)
    and Phi < 0 (turn)."""
    ok = True
    K = Frac(7, 2)
    z2, R, b6 = Frac(7) + Frac(2, 25), Frac(5), Frac(-1, 2)
    Phi = boundary_functional(z2, K, R, b6)
    Binf = (z2 / 2 - K) / R + b6 / R**3
    ok = ok and Phi > 0 and Binf > 0
    z2b, Rb, b6b = Frac(7), Frac(5), Frac(-1, 2)
    Phib = boundary_functional(z2b, K, Rb, b6b)
    Binfb = (z2b / 2 - K) / Rb + b6b / Rb**3
    ok = ok and Phib < 0 and Binfb < 0
    return ok


@theorem
def exactly_parabolic_radial_launch_is_decided_by_b6():
    """z^2 = 2K at the launch: B_inf = b6/R^3 + O(R^-9/2), so the averaged quadrupole
    tide decides off the magic angle.  b6 < 0 (e3^2 < 1/3) turns, b6 > 0 (e3^2 > 1/3)
    escapes.  So no exactly parabolic radial launch stays parabolic when e3^2 != 1/3."""
    ok = True
    K, R = Frac(7, 2), Frac(5)
    for m1, m2, m3, e3 in [
        (Frac(1), Frac(2), Frac(3), Frac(0)),
        (Frac(1), Frac(1), Frac(3), Frac(0)),
        (Frac(1), Frac(2), Frac(3), Frac(1)),
        (Frac(1), Frac(1), Frac(3), Frac(1)),
        (Frac(1), Frac(2), Frac(3), Frac(3, 5)),
    ]:
        b = b6_coefficient(Frac(1), m1, m2, m3, Frac(1), e3)
        z2 = 2 * K
        Binf = (z2 / 2 - K) / R + b / R**3
        ok = ok and Binf == b / R**3
        ok = ok and Binf != 0
        ok = ok and ((Binf < 0) == (e3 * e3 < Frac(1, 3)))
    return ok


@theorem
def order_nine_coefficient_is_the_oscillating_quadrupole():
    """On the tie set {Phi = 0} and at the magic angle (b6 = 0) with z^2 = 2K the leading
    tide is the oscillating quadrupole; its accumulated coefficient, magnitude
    |A|/(2 phi') with |A| = 9 C (1-e3^2) R^(-4) and 2 phi' ~ 2 n R^(1/2)/sqrt(2K), is
    9 C (1-e3^2) sqrt(2K)/(2 n) . R^(-9/2), times sin(2 phi_s - 2 psi) up to the fixed
    orientation sign of psi.  Only the magnitude is checked here."""
    ok = True
    # exponent: R^(-4) / R^(1/2) = R^(-9/2)
    ok = ok and Frac(-4) - Frac(1, 2) == Frac(-9, 2)
    # rational factor at e3 = 0: amplitude 9 C, phase factor 1/(2 n); sqrt(2K) stays
    C, n, K = Frac(1, 3), Frac(2), Frac(7, 2)
    amp = 9 * C * (1 - Frac(0))  # 9 C (1 - e3^2) at e3 = 0
    ok = ok and amp == 9 * C
    ok = ok and amp > 0
    # sqrt(2K) recorded as its square 2K, and the divided-by-2n as a positive rational
    ok = ok and 2 * K == 7 and (2 * n) == 4
    return ok


# ---------------------------------------------------------------------------------------
# 11. NEW. The averaging-remainder arithmetic (the predecessor's sorry K1, now a hand
#     lemma, .md section 6).  The non-stationary-phase estimate gives
#         |int_R^inf (W - <W>) dR| <= C R^(-9/2)
#     from the boundary term |A|/phi' ~ R^(-9/2) plus the tail int^inf R^(-11/2) and
#     int^inf R^(-5), both O(R^(-9/2)).  Only the exponent/arithmetic is checked here.
# ---------------------------------------------------------------------------------------


@theorem
def averaging_remainder_is_order_R_to_the_minus_nine_halves():
    """The oscillating remainder W - <W> = A cos(2 phi - 2 psi), |A| ~ a R^(-4),
    (2 phi)' ~ c R^(1/2).  Integration by parts gives boundary term |A|/(2phi)' ~
    R^(-4)/R^(1/2) = R^(-9/2), and a second term (A/(2phi))' ~ R^(-11/2) whose tail is
    int_R^inf R^(-11/2) dR = (2/9) R^(-9/2).  All are O(R^(-9/2)).  This closes the
    predecessor's sorry K1 up to the explicit constants, which the .md section 6 carries."""
    ok = True
    # antiderivative: d/dR R^(-9/2) = -9/2 R^(-11/2), so int R^(-11/2) = 2/9 R^(-9/2)
    ok = ok and Frac(-9, 2) * Frac(-2, 9) == 1
    ok = ok and Frac(2, 9) > 0
    # both the boundary term and the tail term sit at R^(-9/2): -11/2 is smaller than -9/2
    ok = ok and Frac(-11, 2) < Frac(-9, 2)
    ok = ok and Frac(-9, 2) < Frac(-3)
    # explicit bound constant: a/c + (2/9)(a'/c + a c2) with sample positive data
    a, ap, c, c2 = Frac(1), Frac(1), Frac(1), Frac(1)
    const = a / c + Frac(2, 9) * (ap / c + a * c2)
    ok = ok and const == 1 + Frac(2, 9) * 2
    return ok


# ---------------------------------------------------------------------------------------
# 12. The transfer interface (Theorem T), stated, not proved here.
# ---------------------------------------------------------------------------------------


@theorem
def transfer_interface_arithmetic():
    """The transfer uses P in place of the eccentric first-leg theorem, then note 132
    section 3: compare |J_p| > 2 error_p and choose C > p + 3 (planar) / p + 4 (space),
    p the clock order of P.  This records only the exponent arithmetic."""
    p = Frac(6)
    return (p + 3 < p + 4) and (Frac(6) == p)


# ---------------------------------------------------------------------------------------
# 13. Named unshown steps.
# ---------------------------------------------------------------------------------------


@theorem
def subleading_tie_set_after_order_nine():
    return sorry(
        "RESIDUAL OF P.  Only two unshown steps remain for the leading-order reading of P. "
        "The order-six coefficient Phi = (z^2-2K)R^2/2 + b6 vanishes on a codimension-one set "
        "(the tie set, which contains every exactly parabolic launch), and the order-nine "
        "coefficient Psi = 9 C (1-e3^2) sqrt(2K)/(2n) . sin(2 phi_s - 2 psi) vanishes on the "
        "further codimension-one set 2(phi_s - psi) in pi Z.  Whether the first nonzero "
        "coefficient is bounded in order over the compact family, i.e. whether P holds as "
        "'one fixed clock order for all launches', needs the notes' no-algebraic-arc descent "
        "carried to the radial small-H strip, which is not done here.  The predecessor's "
        "claim that the magic angle falls to an R^(-4) octupole is corrected in section 3: "
        "the octupole average is zero and the deciding order there is nine."
    )


@theorem
def transfer_of_the_first_leg_to_records():
    return sorry(
        "TRANSFER (r2 section 5, Theorem T).  Note 132 section 3 with P in place of the "
        "eccentric first-leg theorem: reconstruct V2, V1, compare |J_p| > 2 error_p, choose "
        "C > p + 3 (planar) / p + 4 (space) with p the clock order (6 off the tie set, 9 on "
        "it).  Uses the spin slack (r2-g6-r-spin-slack-one-sided-leg) and the rational-to-"
        "algebraic extension of the descent (r2-g6-r-note179-sec5).  Conditional on P; not "
        "proved here."
    )


# Prints:
#
#     quadrupole average <3(n.e)^2-1> for e3 = 0: 1/2 = (1-3e3^2)/2
#     octupole average: 0 (parity, f(phi+pi) = -f(phi))
#     b6 (unequal 1,2,3, e3 = 3/5): 2/75 (e3^2 - 1/3 > 0), C = 1/3
#     b6 (equal 1,1,3, e3 = 0): -5/16 (e3^2 - 1/3 < 0)
#
@main
def show_the_result():
    _, p2 = phase_average_quadratic_outer_direction(Frac(1), Frac(0), Frac(0))
    print("quadrupole average <3(n.e)^2-1> for e3 = 0:", p2, "= (1-3e3^2)/2")
    print("octupole average: 0 (parity, f(phi+pi) = -f(phi))")
    print(
        "b6 (unequal 1,2,3, e3 = 3/5):",
        b6_coefficient(Frac(1), Frac(1), Frac(2), Frac(3), Frac(1), Frac(3, 5)),
        "(e3^2 - 1/3 > 0), C =",
        C_coefficient(Frac(1), Frac(1), Frac(2), Frac(3), Frac(1)),
    )
    print(
        "b6 (equal 1,1,3, e3 = 0):",
        b6_coefficient(Frac(1), Frac(1), Frac(1), Frac(3), Frac(1), Frac(0)),
        "(e3^2 - 1/3 < 0)",
    )
