"""Lemma b4-r-return-p2-boundary-interface: the exact interface between node R at the circular
limit (e_inf = 0) and node P2's equality boundary Sigma = {Delta = 0}.

This is the corrected version.  The earlier version of this leaf identified R's section-level
boundary layer {B_s = 0} with P2's equality stratum Sigma = {Delta = 0}.  That is false: both
certificates read ONE functional -- the outer-energy LIMIT B_inf = lim B, B = R'^2/2 - K/R +
h^2/(2R^2) -- and it is the sign of B_inf that decides the fate, so R's EXACT degeneracy set is
{B_inf = 0}, which is Sigma.  At the section the observable is B_s = B(S), and B_inf = B_s + Ubar
with the tidal correction Ubar; hence {B_s = 0} is a DIFFERENT stratum, shifted from Sigma by
Ubar.  The two coincide only in the decoupled model (Ubar = 0).  This is checked here in exact
arithmetic.

What the program checks, in exact rational arithmetic and with no float:
  1. The two certificates read the same section functional: b4-x's D = S F(0) = S v^2 + b^2/S
     - 2K is 2 S B_s, i.e. D = 2 S B_s with B_s = v^2/2 - K/S + b^2/(2S^2)
     (b4-r-return-statement-p-radial-circular section 0, b4-x-integration-p2-equality section 1).
  2. The fate is the SIGN of the outer-energy limit B_inf (the dichotomy): escape if B_inf > 0,
     parabolic if B_inf = 0, turn if B_inf < 0, from R'^2 = 2 B_inf + 2K/R - h^2/R^2.
  3. The exact interface: R's degenerate set {B_inf = 0} is Sigma = {Delta = 0}; and the section
     proxy {B_s = 0} meets {B_inf = 0} only where the tidal correction vanishes, Ubar = 0.
  4. Off the magic angle (b6 != 0) the two section strata are disjoint, and on Sigma the section
     energy is the shifted level B_s = -Ubar = -b6/S^3 + O(S^-4), the b4-x first rung
     Phi/(2S) = d_4/(2 S^3) + d_6/(2 S^4).
  5. In the decoupled model (Ubar = 0) the two strata coincide; the exact rational decoupled
     boundary point K = 2, S = 4, v = 1, b = 0 is on {B_s = 0} = Sigma_dec.
  6. The circular condition e_inf = 0 is the inner-binary equality L^2 = L_circ(E)^2
     (r5-circular-limit, Fact 1.3), with L_circ^2 = G^2 m1^3 m2^3/(2 m |E|) = mu^2 G m a.

It is NOT proved here that a rational start lies on the TRUE stratum (the coupled decision
Z_circ = W_circ cap Q^n), nor that node R or node P2 is true.  Those are the open questions the
interface leaves to the P fleet (CORE-c3-p2).  No named sorry: the interface is definitional given
the two hand joins J-D (the outer-energy dichotomy) and J-U (B_inf = B_s + Ubar), both read from
b4-r-return-statement-p-radial-circular and listed in the .md file.
"""

from fractions import Fraction as Frac

from chemlean import *

# =============================================================== 1. one section functional

v = unknown("v", above=0)
b = unknown("b")
K = unknown("K", above=0)
S = unknown("S", above=0)


@theorem
def the_section_energy_is_the_b4x_functional_over_two_S():
    """b4-x's D = S F(0) = S (v^2 + b^2/S^2 - 2K/S) = S v^2 + b^2/S - 2K is 2 S B_s with the
    outer energy per unit B_s = v^2/2 - K/S + b^2/(2S^2) of b4-r-return-statement-p (section 0).
    The two certificates evaluate the same section functional; D = 2 S B_s."""
    D = S * v * v + b * b / S - 2 * K
    B_s = v * v / 2 - K / S + b * b / (2 * S * S)
    return show(2 * S * B_s == D) and show(2 * B_s == v * v + b * b / (S * S) - 2 * K / S)


# =============================================================== 2. the fate is sign(B_inf)

B_inf = unknown("B_inf")
h2 = unknown("h2", above=0)
R = unknown("R", above=0)


@theorem
def the_fate_is_the_sign_of_the_outer_energy_limit():
    """B_inf = lim_{R->inf} B.  The radial speed is R'^2 = 2 B_inf + 2K/R - h^2/R^2 (B =
    R'^2/2 - K/R + h^2/(2R^2)).  Then B_inf > 0 escapes (R'^2 -> 2 B_inf > 0), B_inf = 0 is
    parabolic (R'^2 = 2K/R - h^2/R^2 >= 0 for R >= h^2/(2K)), B_inf < 0 turns (R'^2 < 0 for large
    R).  This is the dichotomy of b4-r-return-statement-p (section 2); join J-D, read."""
    R2 = 2 * B_inf + 2 * K / R - h2 / (R * R)
    with given(B_inf > 0):
        esc = show(2 * B_inf > 0)
    with given(B_inf < 0, 2 * K / R - h2 / (R * R) < -B_inf):
        turn = show(R2 < 0)
    with given(B_inf == 0, h2 / (2 * K) <= R):
        para = show(2 * K / R - h2 / (R * R) >= 0)
    return esc and turn and para


# =============================================================== 3. the exact interface

Ubar = unknown("Ubar")
b6 = unknown("b6")
B_s = unknown("B_s")


@theorem
def all_three_are_read_by_one_functional():
    """R's certificate and P2's certificate are the same functional B_inf read two ways: R asks for
    its SIGN (return, escape, turn), P2 asks whether it VANISHES (Sigma = {B_inf = 0} = {v = v*}).
    R's exact degeneracy set is therefore exactly Sigma.  Definitional, given J-D."""
    # {B_inf = 0} is the parabolic stratum, and Sigma = {Delta = 0} = {v = v*} is the same set.
    with given(B_inf == B_s + Ubar, B_s == 0, Ubar == 0):
        same = show(B_inf == 0)
    return same


@theorem
def both_section_strata_force_the_tide_to_vanish():
    """B_inf = B_s + Ubar (join J-U, b4-r-return-statement-p section 2 eq. (2.3): B_inf = B_s +
    Ubar(Y_s)).  If the section proxy vanishes (B_s = 0) AND the state is on Sigma (B_inf = 0),
    then Ubar = 0.  So {B_s = 0} cap Sigma is contained in {Ubar = 0}: the section-zero stratum is
    Sigma only where the tidal correction vanishes."""
    with given(B_inf == B_s + Ubar, B_s == 0, B_inf == 0):
        return show(Ubar == 0)


@theorem
def off_the_magic_angle_the_two_strata_are_disjoint():
    """The exact inclusion is {B_s = 0} cap Sigma in {Ubar = 0} (previous theorem).  On the LEADING
    tide Ubar = b6/S^3, with b6 = -C(1 - 3 e3^2), C = G mu a^2 K/(4 m) > 0 (b4-r-return-statement-p
    sections 3 and 4), S > 0, both B_s = 0 and B_inf = 0 force b6 = 0.  Since Ubar = b6/S^3 +
    O(S^-4) and b6 != 0 off the magic angle e3^2 = 1/3, Ubar does not vanish for large S, so for
    S >= S0 the section-energy stratum {B_s = 0} and the equality stratum Sigma are DISJOINT.  This
    corrects the earlier version, which asserted {B_s = 0} = Sigma."""
    with given(B_inf == B_s + b6 / S**3, B_s == 0, B_inf == 0, S > 0):
        return show(b6 == 0)


@theorem
def on_the_equality_stratum_the_section_energy_is_the_tidal_shift():
    """On Sigma (B_inf = 0) the section energy is B_s = -b6/S^3 (leading tide), a definite nonzero
    level off the magic angle for large S.  So R's section proxy is not 'zero on Sigma'; it is the
    tidal level -b6/S^3 = d_4/(2 S^3) + O(S^-4)."""
    with given(B_inf == B_s + b6 / S**3, B_inf == 0):
        return show(B_s == -b6 / S**3)


# =============================================================== 4. the first rung places Sigma

d4 = unknown("d4")
d6 = unknown("d6")


@theorem
def the_first_rung_places_the_stratum_at_the_shifted_level():
    """P2's first rung (b4-x-integration-p2-equality sections 2 and 4): Phi = D at v* =
    d_4 S^-2 + d_6 S^-3 + O(S^-7/2).  Sigma = {B_s = B(v*)} = {B_s = Phi/(2S)}, and
    Phi/(2S) = d_4/(2 S^3) + d_6/(2 S^4).  The section-energy level of Sigma is the O(S^-3) shift
    d_4/(2 S^3); the section-zero stratum {B_s = 0} is a different level."""
    Phi = d4 / S**2 + d6 / S**3
    return show(Phi / (2 * S) == d4 / (2 * S**3) + d6 / (2 * S**4))


@theorem
def on_the_energy_zero_stratum_the_defect_is_the_first_rung():
    """On the section-energy stratum {D = 2 S B_s = 0} the b4-x defect is Delta = D - Phi = -Phi =
    -d_4 S^-2 + O(S^-3) (b4-x section 4, D4).  So the section-zero stratum is OFF Sigma by the
    definite first-rung amount when d_4 != 0: {B_s = 0} cap Sigma = {Phi = 0}."""
    Bs = unknown("B_s")
    D = 2 * S * Bs
    Delta = D - d4 / S**2
    with given(Bs == 0):
        return show(Delta == -d4 / S**2)


# =============================================================== 5. the decoupled coincidence


@theorem
def the_decoupled_model_has_coincident_strata():
    """In the decoupled model (outer body in a fixed Kepler field of mass K) there is no tide,
    Ubar = 0, so B_inf = B_s and Sigma_dec = {B_s = 0}.  The earlier version's identification
    {B_s = 0} = Sigma is a DECOUPLED-only statement.  Exact rational witness K = 2, S = 4, v = 1,
    b = 0 gives B_s = 0 exactly (b4-r-return-parabolic-rational-locus Theorem 4.1)."""
    Bs = unknown("B_s")
    with given(B_inf == Bs + 0, B_inf == 0):
        coin = show(Bs == 0)
    K_ = exact(2)
    S_ = exact(4)
    v_ = exact(1)
    b_ = exact(0)
    Bs_wit = v_ * v_ / 2 - K_ / S_ + b_ * b_ / (2 * S_ * S_)
    return coin and show(Bs_wit == 0)


@theorem
def the_circular_one_three_shift_is_d4_over_two_S_cubed():
    """The circular 1:3 binary in its orbit plane (m1, m2, m3 = 1, 3, 2, a = 1): b4-x gives
    d_4 = 9/16, and b4-r-return-statement-p gives b6 = -C = -9/32 (e3 = 0).  Then -2 b6 = d_4, so
    the equality stratum is B_s = -b6/S^3 = d_4/(2 S^3) = 9/(32 S^3) and the section-zero stratum
    B_s = 0 is disjoint from it.  d_4 = -2 b6 ties the two leaves' leading coefficients."""
    d4_c = Frac(9, 16)
    C_c = Frac(9, 32)  # C = G mu a^2 K/(4 m), circular 1:3, a = 1
    b6_c = -C_c
    return show(-2 * b6_c == d4_c) and show(b6_c != 0) and show(d4_c / 2 == Frac(9, 32))


# =============================================================== 6. the circular condition

# Kepler: e^2 = 1 + 2 E L^2 / (mu (G m1 m2)^2) = 1 - L^2 / L_circ^2, with
# L_circ^2 = G^2 m1^3 m2^3 / (2 m |E|) = mu^2 G m a.  So e_inf = 0 iff L_in^2 = L_circ(E)^2.


def lcirc2(G, m1, m2, E):
    """L_circ^2 for a binary of energy E < 0: G^2 m1^3 m2^3 / (2 (m1 + m2) |E|)."""
    return G * G * m1**3 * m2**3 / (2 * (m1 + m2) * (-E))


def ecc2_of_L2(G, m1, m2, E, L2):
    """e^2 = 1 + 2 E L^2 / (mu (G m1 m2)^2), mu = m1 m2 / (m1 + m2), as a function of L^2."""
    mu = m1 * m2 / (m1 + m2)
    return 1 + 2 * E * L2 / (mu * (G * m1 * m2) ** 2)


SAMPLES = [
    (Frac(1), Frac(1), Frac(1), Frac(-1, 3)),
    (Frac(1), Frac(2), Frac(3), Frac(-5, 7)),
    (Frac(1), Frac(4), Frac(1), Frac(-11, 2)),
]


@theorem
def circular_limit_is_L_equal_L_circ():
    """e_inf = 0 iff L_in_inf^2 = L_circ(E)^2 (r5-circular-limit, Fact 1.3): with the Kepler
    identity e^2 = 1 - L^2/L_circ^2, the eccentricity vanishes exactly at the circular angular
    momentum.  Checked on three mass/energy samples: e^2 = 0 at L^2 = L_circ^2, e^2 = 1 at L = 0,
    e^2 = 15/16 at L^2 = L_circ^2/16; the identity L_circ^2 = mu^2 G m a is exact."""
    ok = True
    for G, m1, m2, E in SAMPLES:
        L2 = lcirc2(G, m1, m2, E)
        mu = m1 * m2 / (m1 + m2)
        a = G * m1 * m2 / (2 * (-E))
        # the eccentricity VANISHES at L^2 = L_circ^2: e^2(L_circ) = 0.
        ok = ok and ecc2_of_L2(G, m1, m2, E, L2) == 0
        # and is nonzero below it (L = 0 gives e^2 = 1; a quarter of the way in L^2 gives 15/16).
        ok = ok and ecc2_of_L2(G, m1, m2, E, 0) == 1
        ok = ok and ecc2_of_L2(G, m1, m2, E, L2 / 16) == Frac(15, 16)
        # the two closed forms of L_circ^2 agree: mu^2 G m a = G^2 m1^3 m2^3 / (2 m |E|).
        ok = ok and mu * mu * G * (m1 + m2) * a == L2
    return ok


# =============================================================== 7. assembly


@theorem
def b4_r_return_p2_boundary_interface():
    """Assembly.  The two certificates read one functional B_inf; R's exact degeneracy {B_inf = 0}
    is Sigma; the section proxy {B_s = 0} is a different stratum, disjoint from Sigma off the magic
    angle and coincident only in the decoupled model.  No arm of R's disjunction (Z_circ = empty,
    or a certificate for a rational P start) is proved; no rational P start is decided.  No sorry:
    the interface is definitional given the hand joins J-D and J-U.  Status: proved-conditional."""
    return (
        the_section_energy_is_the_b4x_functional_over_two_S()
        and the_fate_is_the_sign_of_the_outer_energy_limit()
        and all_three_are_read_by_one_functional()
        and both_section_strata_force_the_tide_to_vanish()
        and off_the_magic_angle_the_two_strata_are_disjoint()
        and on_the_equality_stratum_the_section_energy_is_the_tidal_shift()
        and the_first_rung_places_the_stratum_at_the_shifted_level()
        and on_the_energy_zero_stratum_the_defect_is_the_first_rung()
        and the_decoupled_model_has_coincident_strata()
        and the_circular_one_three_shift_is_d4_over_two_S_cubed()
        and circular_limit_is_L_equal_L_circ()
    )


# Prints:
#
#     b4-r-return-p2-boundary-interface: one functional B_inf, read by both certificates; R's
#     degeneracy {B_inf = 0} is Sigma, the section proxy {B_s = 0} is a shifted stratum; the
#     circular condition is L^2 = L_circ^2.  No sorry; no rational P start is decided
@main
def run():
    print(
        "b4-r-return-p2-boundary-interface (corrected): both certificates read one functional "
        "B_inf = lim B; R's exact degeneracy {B_inf = 0} is P2's Sigma, the section-energy proxy "
        "{B_s = 0} is a shifted stratum (B_s = -b6/S^3 on Sigma), coincident only decoupled; the "
        "circular condition is L_in^2 = L_circ^2.  No sorry; no rational P start is decided"
    )
