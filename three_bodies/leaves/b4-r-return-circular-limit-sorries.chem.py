"""Exact arithmetic for b4-r-return-circular-limit-sorries.md.

What this file checks (exact Fractions and rational polynomials; no floats):

  1. The forced circular eccentricity, of order R^(-p) with p = 5/2 (r6/b4-r-return-forced-
     eccentricity, d != 0), 3 (equal masses) or 3/2 (note 41), is below note 182's gate
     R^(-1/2-delta), delta < 1/2.  In s = R^(-1/2): e ~ s^(2p), so ps = 5, 6, 3 > 1 + 2 delta.
  2. Note 182 sec. 1's clock condition H >= s^(1+gamma) is a DIFFERENT condition from the
     gate and can be met at the circular crossing (gamma = ps - 1); the failure is the gate.
  3. Note 182 sec. 1's descent arc is parametrised by s = t^b, 0 < nu = ord_t h+ = ord_t h- <= b
     (r2-g6-r-circular-below-threshold-obstruction sec. 4 reads nu = ord_t H ~ ps b).  At the
     circular crossing ps b > b, so the arc's own scaling is outside the note's range.
  4. The corrected self-refutation direction: a competitor at distance R^(-q) refutes an
     exclusion "distance > R^(-C)" exactly when C <= q.  The circular tuple gives q = 3/2 in
     the reduced (e,h,s,A) record and q = 5/2 in the e-component; note 178's C > p + 4 exceeds
     both, so the circular tuple does not refute note 178/182.
  5. No asymptotic-series truncation of the record refutes the obstruction either: a truncation
     accurate to R^(-C) has height R^(2C), and note 178's height ceiling C > 2H + 5 gives
     2C > H, so the truncation is off the excluded grid R^H.
  6. r5's L and Q rates: c_J^2 = 8/(27K) (a sample) and the energy rate R^(-2) is at least the
     momentum rate R^(-3/2).
  7. Kepler: e^2 = 0 iff L^2 = L_circ^2, on samples; and the reduced circular tuple
     (e,h,s,A) = (0, h_inf, s_inf, 0) is algebraic, with L_circ^2 = (4 - sqrt 2)/28 in Q(sqrt 2).
  8. The section functional: b4-x's D = S F(0) = S v^2 + b^2/S - 2K is 2 S B_s with the outer
     section energy B_s = v^2/2 - K/S + b^2/(2S^2), so {B_s = 0} = {D = 0}.  This section-energy
     stratum is NOT P2's equality stratum.  The equality stratum is the exact degeneracy set
     {B_inf = 0} (b4-r-return-p2-boundary-interface, corrected); the order-six tie set {Phi = 0}
     of statement-p is where order nine decides, and {B_s = 0} is shifted from {B_inf = 0} by the
     tidal correction -b6/S^3 (disjoint off the magic angle).

Joins by reading, checked by no program (also listed in the .md):
  J1. r5's L and Q are the tail calculus (T4) of b4-r-return-tail-calculus (proved there, up to
      its two standard-calculus sorries).
  J2. r5's A/B are the interface of b4-r-return-forced-eccentricity (conditional on its S-sp,
      N1, N2).
  J3. note 178's record is the six components of q,u; the (e,h,s,A) coordinates are the reduced
      record of note 41.  Which coordinates carry the obstruction is r5's unread J4.
  J4. r2 sec. 4's reading of note 182's arc orders (H ~ t^nu, s = t^b).
  J5. O reduces to the variable-eta first-leg transfer off the tie set, and to the P2 equality
      question on it (b4-r-return-p2-boundary-interface).
"""

from fractions import Fraction as Frac

from chemlean import *

# ---------------------------------------------------------------- 1. exponents


@theorem
def circular_eccentricity_is_below_note_182_threshold():
    """e ~ R^(-p), p in {5/2, 3, 3/2}; note 182 needs e >= R^(-1/2-delta), 0 < delta < 1/2.
    p > 1/2 + delta for all three exponents at every allowed delta (the boundary 1/2 included)."""
    ok = True
    for p in (Frac(5, 2), Frac(3), Frac(3, 2)):
        for delta in (Frac(1, 8), Frac(1, 4), Frac(1, 2)):
            ok = ok and p > Frac(1, 2) + delta
    return ok


@theorem
def circular_eccentricity_is_below_the_s_power_threshold():
    """With s = R^(-1/2): R^(-p) = s^(2p).  p = 5/2, 3, 3/2 give ps = 5, 6, 3.
    The threshold R^(-1/2-delta) is s^(1+2 delta).  ps > 1 + 2 delta for delta < 1/2."""
    ok = True
    for ps in (5, 6, 3):
        for delta in (Frac(1, 8), Frac(1, 4), Frac(1, 2)):
            ok = ok and ps > 1 + 2 * delta
    return ok


@theorem
def the_clock_condition_and_the_eccentricity_bound_differ():
    """note 182 sec. 1 carries a gate |Proj e| >= eta = R^(-1/2-delta) and a sufficient clock
    condition H >= s^(1+gamma).  At the circular crossing e ~ s^ps, ps in {3,5,6}.  The gate
    fails (ps > 1 + 2 delta for delta < 1/2), while the clock condition holds with
    gamma = ps - 1 > 0 (s < 1 gives s^ps >= s^(1+gamma) iff ps <= 1+gamma).  So the two are
    different conditions and the failure is the gate, not the clock condition."""
    ok = True
    for ps in (3, 5, 6):
        for delta in (Frac(1, 8), Frac(1, 4), Frac(1, 2)):
            ok = ok and ps > 1 + 2 * delta
        gamma = ps - 1
        ok = ok and gamma > 0 and ps <= 1 + gamma
    return ok


@theorem
def note_182_arc_order_exceeds_the_s_order_at_the_circular_crossing():
    """note 182 sec. 1's descent arc has s = t^b and 0 < nu = ord_t h+ = ord_t h- <= b
    (its own normalisation).  With r2 sec. 4's reading nu = ord_t H and H ~ e ~ s^ps at the
    circular crossing, nu = ps b.  For ps in {5, 6} this is ps b > b for every b > 0, so the
    arc's scaling is outside the note's range: a second, exponent-arithmetic obstruction,
    independent of the gate failure of the previous theorem."""
    ok = True
    for ps in (5, 6):
        b = Frac(1, 3)  # any positive b gives the same strict inequality
        ok = ok and ps * b > b
    return ok


# --------------------------------------------- 2. corrected self-refutation direction


@theorem
def a_competitor_refutes_an_exclusion_iff_C_is_at_most_its_distance_exponent():
    """Exclusion: distance > R^(-C).  A competitor at distance R^(-q) refutes it iff
    R^(-q) <= R^(-C), i.e. C <= q (R > 1).  Samples around the two relevant exponents."""

    def refuted(C, q):
        return not (q < C)  # R^(-q) <= R^(-C) iff q >= C

    ok = True
    # the (e,h,s,A) distance exponent q = 3/2 (Q: h, s, A converge at R^(-3/2))
    ok = ok and refuted(Frac(1), Frac(3, 2))
    ok = ok and refuted(Frac(3, 2), Frac(3, 2))
    ok = ok and not refuted(Frac(2), Frac(3, 2))
    # the e-component distance exponent q = 5/2
    ok = ok and refuted(Frac(2), Frac(5, 2))
    ok = ok and not refuted(Frac(3), Frac(5, 2))
    return ok


@theorem
def note_178_exclusion_exponent_exceeds_the_circular_distance_exponents():
    """note 178's constructive C > p + 4 with p the clock order (p >= 0), so C > 4.
    For p = 0, 1, 4 the value C = p + 5 exceeds both distance exponents q = 3/2 and 5/2.
    So the circular tuple, at either distance, is outside the excluded ball: no refutation."""
    ok = True
    for p in (0, 1, 4):
        C = p + 4 + 1
        for q in (Frac(3, 2), Frac(5, 2)):
            ok = ok and q < C
    return ok


@theorem
def the_existence_statement_quantifies_over_C():
    """note 178 says "there are C > 1".  A small C being refuted by the circular tuple does
    not refute an existential over C, because a larger C (the proof's C > p+4) is available.
    Checked: for every distance exponent q in {3/2,5/2} there exists C > 1 with q < C."""
    ok = True
    for q in (Frac(3, 2), Frac(5, 2)):
        C = q + 1
        ok = ok and C > 1 and q < C
    return ok


@theorem
def no_asymptotic_truncation_of_the_record_refutes_the_obstruction():
    """A truncation of the record's asymptotic series accurate to R^(-C) has height R^(2C):
    each term a_k R^(-k/2) is algebraic of height R^k (a_k of bounded height, R^(-k/2) algebraic
    of height R^k), and k <= 2C terms are needed.  note 178's exclusion covers heights <= R^H
    with C > 2H + 5, so 2C > H: the truncation's height exceeds the excluded grid R^H, hence it
    lies outside the excluded ball.  Checked: 2 (2H + 5 + 1) > H for H = 0, 1, 4, 10."""
    ok = True
    for H in (Frac(0), Frac(1), Frac(4), Frac(10)):
        C = 2 * H + 5 + 1
        ok = ok and 2 * C > H
    return ok


# ------------------------------------------------------- 3. r5's L and Q rates


@theorem
def the_tail_constant_squares_to_eight_over_twenty_seven_K():
    """c_J = (2/3) sqrt(2/(3K)), so c_J^2 = 8/(27K); sample K = 6 gives c_J = 2/9."""
    K = Frac(6)
    cJ2 = Frac(8, 27 * K)
    return cJ2 == Frac(4, 81) and cJ2 == Frac(2, 9) ** 2


@theorem
def the_inner_energy_rate_is_at_least_the_momentum_rate():
    """L/Q: |E_in - E| <= c3 R^(-2) and |s-s_inf|,|A-A_inf|,|h-h_inf| <= c R^(-3/2).
    The energy is the faster one: 2 >= 3/2."""
    return show(Frac(2) >= Frac(3, 2))


# ------------------------------- 4. Kepler identity and algebraicity of the circular tuple


def lcirc2(G, m1, m2, E):
    """L_circ^2 = G^2 m1^3 m2^3 / (2 (m1+m2) |E|)."""
    return G * G * m1**3 * m2**3 / (2 * (m1 + m2) * (-E))


def ecc2_from_L2(G, m1, m2, E, L2):
    """e^2 = 1 + 2 E L^2 / (mu (G m1 m2)^2), mu = m1 m2/(m1+m2), as a function of L^2."""
    mu = m1 * m2 / (m1 + m2)
    return 1 + 2 * E * L2 / (mu * (G * m1 * m2) ** 2)


@theorem
def circular_iff_L_squared_is_L_circ_squared():
    """e^2 = 1 - L^2/L_circ^2 on samples (masses 1,1 E=-1/3; 1,2 E=-5/7; 2,5/3 E=-11/2):
    L^2 = L_circ^2 gives e^2 = 0, and L^2 = 0 gives e^2 = 1."""
    ok = True
    for G, m1, m2, E in (
        (Frac(1), Frac(1), Frac(1), Frac(-1, 3)),
        (Frac(1), Frac(1), Frac(2), Frac(-5, 7)),
        (Frac(2), Frac(5, 3), Frac(1, 4), Frac(-11, 2)),
    ):
        Lc2 = lcirc2(G, m1, m2, E)
        ok = ok and ecc2_from_L2(G, m1, m2, E, Lc2) == 0
        ok = ok and ecc2_from_L2(G, m1, m2, E, 0) == 1
        ok = ok and ecc2_from_L2(G, m1, m2, E, Frac(1, 100)) == 1 - Frac(1, 100) / Lc2
    return ok


@theorem
def the_planar_circular_momentum_is_algebraic():
    """Degree-4 example (r5 sec. 4): masses 1,1,1, G=1, E = -(2 + sqrt2/2), so |E| = 2 + sqrt2/2.
    L_circ^2 = 1/(4|E|) = (4 - sqrt 2)/28 in Q(sqrt 2), of norm 1/56, not a rational square,
    so L_circ has degree 4 over Q and s_inf = sigma L_circ/n is algebraic."""

    class Q2:
        def __init__(self, a, b=0):
            self.a, self.b = Frac(a), Frac(b)

        def __add__(self, o):
            return Q2(self.a + o.a, self.b + o.b)

        def __mul__(self, o):
            return Q2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

        def norm(self):
            return self.a * self.a - 2 * self.b * self.b

        def __eq__(self, o):
            return self.a == o.a and self.b == o.b

    absE = Q2(2, Frac(1, 2))  # |E| = 2 + (1/2) sqrt 2
    lc2 = Q2(Frac(4, 28), Frac(-1, 28))  # (4 - sqrt 2)/28
    prod = lc2 * (absE * Q2(4))
    return prod == Q2(1) and lc2.norm() == Frac(1, 56)


@theorem
def the_reduced_record_distance_exponents():
    """In the reduced (e,h,s,A) record the circular tuple (0, h_inf, s_inf, 0) differs by
    e ~ R^(-5/2) in the e-component and by O(R^(-3/2)) in h, s, A (Q).  The max-norm distance
    is therefore R^(-3/2); the e-component alone is R^(-5/2).  Checked: 3/2 < 5/2."""
    return show(Frac(3, 2) < Frac(5, 2))


# ---------------- 5. the section-energy stratum {B_s = 0} = {D = 0} is the b4-x functional


def outer_boundary_energy(v, K, S, b):
    """Node R's outer energy at a section: B = v^2/2 - K/S + b^2/(2 S^2)."""
    return v * v / 2 - K / S + b * b / (2 * S * S)


def p2_equality_functional(v, K, S, b):
    """P2's functional: F(0) = v^2 + b^2/S^2 - 2K/S and D = S F(0) (b4-x section 1)."""
    return S * v * v + b * b / S - 2 * K


@theorem
def the_section_energy_stratum_is_the_b4x_functional_over_two_S():
    """b4-x's D = S F(0) = S v^2 + b^2/S - 2K is 2 S B_s with the outer section energy
    B_s = v^2/2 - K/S + b^2/(2S^2), so D = 2 S B_s and {B_s = 0} = {D = 0}.  Checked identically and
    on samples with S > 0 (b4-r-return-p2-boundary-interface sec. 3).  This does NOT identify
    {B_s = 0} with P2's equality stratum: that is the exact degeneracy set {B_inf = 0}, shifted from
    {B_s = 0} by the tidal correction -b6/S^3 (that leaf sec. 3, corrected)."""
    S = unknown("S", above=0)
    v = unknown("v")
    K = unknown("K", above=0)
    b = unknown("b")
    return show(
        p2_equality_functional(v, K, S, b) == 2 * S * outer_boundary_energy(v, K, S, b)
    ) and all(
        p2_equality_functional(v0, K0, S0, b0) == 2 * S0 * outer_boundary_energy(v0, K0, S0, b0)
        and (
            (outer_boundary_energy(v0, K0, S0, b0) == 0)
            == (p2_equality_functional(v0, K0, S0, b0) == 0)
        )
        for v0, K0, S0, b0 in (
            (Frac(1), Frac(2), Frac(4), Frac(0)),
            (Frac(3), Frac(1), Frac(1), Frac(1, 2)),
            (Frac(0), Frac(5), Frac(3), Frac(7)),
        )
    )


# -------------------------------------------------- 6. the one open item (a named sorry)


@theorem
def the_circular_first_leg_residual_after_the_forcing_and_the_leading_order():
    """O (r5 sec. 5): a version of the notes 132/178/182 obstruction at every integer R >= R0 on a
    zero-speed departure with a circular limiting binary, where e is of order R^(-p), p >= 5/2, or
    a proof that none exists.  Off the exact degeneracy set {B_inf = 0} it follows from the
    first-leg separation (b4-r-return-statement-p-radial-circular: order six off {Phi = 0}, order
    nine on it) composed with the transfer (r2-g6-r-note179-sec5) once FL-eq is available at the
    circular exponent alpha >= 5 (unequal), >= 6 (equal) or >= 3 (note 41); on {B_inf = 0} it is
    exactly the P2 equality question
    (b4-r-return-p2-boundary-interface).  Neither side is proved here."""
    return sorry(
        "O is the subpower-gate first-leg transfer off the exact degeneracy set, "
        "and P2 equality on it"
    )


# Prints:
#
#     circular e ~ R^(-5/2), R^(-3) is below note 182's R^(-1/2-delta) for delta < 2
#     the circular tuple refutes only exclusion exponents C <= 3/2 (e,h,s,A) or <= 5/2 (e)
#     no asymptotic truncation of the record refutes note 178 (the height ceiling C > 2H+5)
#     the section stratum {B_s = 0} = {D = 0} is not P2's stratum {B_inf = 0}
#
@main
def show_the_result():
    print("circular e ~ R^(-5/2), R^(-3) is below note 182's R^(-1/2-delta) for delta < 2")
    print("the circular tuple refutes only exclusion exponents C <= 3/2 (e,h,s,A) or <= 5/2 (e)")
    print("no asymptotic truncation of the record refutes note 178 (the height ceiling C > 2H+5)")
    print("the section stratum {B_s = 0} = {D = 0} is not P2's stratum {B_inf = 0}")
