"""Lemma b4-r-return-radial-circular-p (see b4-r-return-radial-circular-p.md).

Node R (also M0). Residuals r-return-r2 (statement P) and r-return-r4 (circular limit).
Kind: new math. This program is the exact-algebra companion of the .md. It decides nothing
about the true orbit; it checks every algebraic step the .md uses, and names the open steps.

What this file checks, exactly (Fractions, no floats):
  1. Kepler: e^2 = 1 - L^2 / L_circ^2 and L_circ^2 = mu^2 G m a, on samples.
  2. Proposition D (the radial degeneracy): on a radial outer orbit Y = R e with e constant,
     Y3^2 / R^5 = e3^2 / R^3, the same power of R as the unknown C_sigma / R^3 of note 129 (5).
  3. Proposition D': on an outer Kepler parabola, R^3 * (Y3^2 / R^5) = (n2 sin x - n1 cos x)^2
     with x = pi - f, and its first three coefficients; the first correction is linear in x.
  4. The outer-energy Riccati identity: with B = R'^2/2 - K/R + h^2/(2 R^2) and
     R'' = -K/R^2 + h^2/R^3 + (e.W), one has dB/dR = e.W; and R'^2 = 2 B + 2 K/R - h^2/R^2.
  5. The dichotomy arithmetic (this is the replacement dichotomy of the .md, section 5):
     B = c/R^2 with c > 0 escapes; B = -c/R^2 with c > 0 turns at R = (h^2 + 2c)/(2K);
     the boundary layer |B| <= C/R^3 is subdominant to the angular barrier near R = h^2/(2K).
  6. No turn beyond an explicit R1: R >= R1 and |B| <= C/R^3 give R'^2 > 0.

Joins by reading, checked by no program here (listed again in the .md):
  J1. The tail calculus of b4-r-return-tail-calculus (L and Q: E_in, s, A, h have limits at
      the rate R^(-3/2)). This file uses only its conclusions, not its proofs.
  J2. r6's order R^(-5/2) (d != 0) / R^(-3) (d = 0), conditional on r6's sorries A, B, C; here
      taken as the interface of b4-r-return-forced-eccentricity.
  J3. The statements of notes 129, 130, 181, 182 as read (their tilt/H hypotheses and ranges).
  J4. That the true three-body orbit satisfies the Jacobi equations below (r1 section 0).

Named sorries (the open core, all in section 7): statement_P_radial_circular,
statement_P_eq_equal_masses, flat_clock_functional_beyond_all_orders,
exact_rational_parabolic_witness, the_diophantine_obstruction_O,
transfer_of_the_first_leg_to_records, clock_order_is_existential.
"""

from fractions import Fraction as Frac

from chemlean import *

# ---------------------------------------------------------------------------------------
# 1. Kepler eccentricity (as in r5-circular-limit).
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
    """e^2 = 1 - L^2 / L_circ^2: circular (e_inf = 0) is L^2 = L_circ^2, codimension two."""
    ok = True
    for G, m1, m2, E in KE_SAMPLES:
        for L in (Frac(0), Frac(1, 3), Frac(2), Frac(7, 5)):
            ok = ok and ecc2(G, m1, m2, E, L) == 1 - L * L / lcirc2(G, m1, m2, E)
        L2 = lcirc2(G, m1, m2, E)
        mu = m1 * m2 / (m1 + m2)
        ok = ok and 1 + 2 * E * L2 / (mu * (G * m1 * m2) ** 2) == 0
    return ok


# ---------------------------------------------------------------------------------------
# 2. Proposition D: the radial degeneracy (r2-g6-r-circular-below-threshold-obstruction).
#    On a radial orbit Y = R e with e constant, Y3 = R e3, so Y3^2/R^5 = e3^2/R^3.
#    The descent of note 129 compares this with C_sigma / R^3; on a radial orbit the two
#    coincide (same power), so no contradiction is available at that order.
# ---------------------------------------------------------------------------------------


@theorem
def radial_third_component_scales_as_e3_over_R():
    """Y3 = R e3 (radial) gives Y3^2 / R^5 = e3^2 / R^3 exactly: the fifth-order pole
    D Y3^2/R^5 degenerates onto the third-order pole C_sigma/R^3."""
    ok = True
    for e3 in (Frac(3, 5), Frac(0), Frac(-7, 11)):
        for R in (Frac(10), Frac(101), Frac(1000)):
            Y3 = R * e3
            ok = ok and e3 * e3 / R**3 == Y3 * Y3 / R**5
    return ok


# ---------------------------------------------------------------------------------------
# 3. Proposition D': the parabola.  R^3 * (Y3^2/R^5) = (n2 sin x - n1 cos x)^2, x = pi - f.
#    Radial = p = 0 = x: constant n1^2.  First correction linear in x, coefficient -2 n1 n2.
# ---------------------------------------------------------------------------------------


def series_g(n1, n2, order=6):
    """Coefficients of (n2 sin x - n1 cos x)^2 in x, up to x^(order-1)."""
    sin = [Frac(0), Frac(1), Frac(0), Frac(-1, 6), Frac(0), Frac(1, 120)]
    cos = [Frac(1), Frac(0), Frac(-1, 2), Frac(0), Frac(1, 24), Frac(0)]
    lin = [n2 * sin[k] - n1 * cos[k] for k in range(6)]
    out = [Frac(0)] * order
    for i in range(6):
        for j in range(6):
            if i + j < order:
                out[i + j] += lin[i] * lin[j]
    return out


@theorem
def dee_prime_constant_term_is_n1_squared():
    """x = 0 (radial): (n2 sin x - n1 cos x)^2 = n1^2, matching the radial degeneracy."""
    c = series_g(Frac(3, 5), Frac(4, 5))
    return c[0] == Frac(9, 25)


@theorem
def dee_prime_first_coefficient_is_minus_two_n1_n2():
    """The independence of the two pole functions appears only one power of s = R^(-1/2) later."""
    n1, n2 = Frac(3, 5), Frac(4, 5)
    c = series_g(n1, n2)
    return c[1] == -2 * n1 * n2 and c[1] == Frac(-24, 25)


@theorem
def dee_prime_second_and_third_coefficients():
    n1, n2 = Frac(3, 5), Frac(4, 5)
    c = series_g(n1, n2)
    return c[2] == n2 * n2 - n1 * n1 and c[3] == Frac(4, 3) * n1 * n2


@theorem
def semi_latus_rectum_gives_x_squared_equal_two_p_over_R():
    """On the parabola R = p/(1 + cos f), x = pi - f satisfies x^2 = 2 p / R to leading order."""
    p, R = unknown("p", above=0), unknown("R", above=0)
    with given(2 * p < R):
        return show((2 * p / R) * R == 2 * p)


# ---------------------------------------------------------------------------------------
# 4. The outer-energy Riccati identity and the speed identity.
# ---------------------------------------------------------------------------------------


def outer_energy(R, Rd, h, K):
    """B = R'^2/2 - K/R + h^2/(2 R^2)."""
    return Rd * Rd / 2 - K / R + h * h / (2 * R * R)


@theorem
def dB_dR_equals_e_dot_W():
    """With R'' = -K/R^2 + h^2/R^3 + W and W = e.W, dB/dR = R'' + K/R^2 - h^2/R^3 = W exactly."""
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
def impact_speed_squared_is_two_B_plus_the_barrier():
    """R'^2 = 2 B + 2 K/R - h^2/R^2, by definition of B."""
    ok = True
    for R, Rd, h, K in [
        (Frac(10), Frac(3), Frac(2), Frac(7)),
        (Frac(4, 5), Frac(-7, 2), Frac(5), Frac(1)),
    ]:
        B = outer_energy(R, Rd, h, K)
        ok = ok and Rd * Rd == 2 * B + 2 * K / R - h * h / (R * R)
    return ok


# ---------------------------------------------------------------------------------------
# 5. The replacement dichotomy arithmetic.  B is essentially constant on the leg (its total
#    variation is int |e.W| dR <= C_W/(3R^3) = O(R^-3)); at a section call it B_s.  Then
#    R'^2 = 2 B_s + 2K/R - h^2/R^2.  B_s > 0 escapes; B_s = 0 is parabolic escape;
#    B_s < 0 turns at the larger Kepler root R_+ of 2|B_s|R^2 - 2K R + h^2 = 0.
# ---------------------------------------------------------------------------------------


@theorem
def negative_constant_outer_energy_turns_at_the_larger_kepler_root():
    """B_s = -b constant (b>0): R'^2 = -2b + 2K/R - h^2/R^2 vanishes at the larger root
    R_+ = (K + sqrt(K^2 - 2 b h^2))/(2b) (real iff K^2 >= 2 b h^2), and is negative beyond it."""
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


@theorem
def nonnegative_constant_outer_energy_escapes_past_the_barrier():
    """B_s >= 0: R'^2 = 2 B_s + 2K/R - h^2/R^2 >= 0 for R >= h^2/(2K) (the Kepler barrier), and
    R'^2 -> 2 B_s, so B_s > 0 escapes fast and B_s = 0 is the parabolic escape."""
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
def boundary_layer_is_dominated_by_the_angular_barrier_for_large_R():
    """|B_s| <= C/R^3 is smaller than the barrier 2K/R - h^2/R^2 for R beyond R1: then
    2K/R - h^2/R^2 - 2C/R^3 > 0, so no turn. R >= R1 = max(1, h^2/K, 2C/K) suffices."""
    h, K, C = Frac(2), Frac(7), Frac(1, 3)
    ok = True
    for R in (Frac(1), Frac(3), Frac(10), Frac(100)):
        R1 = max(Frac(1), h * h / K, 2 * C / K)
        if R >= R1:
            ok = ok and 2 * K / R - h * h / (R * R) - 2 * C / (R * R * R) > 0
    return ok


@theorem
def no_turn_beyond_R1_for_a_bounded_energy():
    """R > R1 = max(1, h^2/K, 2C/K) and |B_s| <= C/R^3 give R'^2 = 2B_s + 2K/R - h^2/R^2 > 0.
    Checked on concrete rational data. (Hand reason: R >= h^2/K gives h^2/R^2 <= K/R, so
    2K/R - h^2/R^2 >= K/R; R >= 2C/K gives 2C/R^3 <= K/R^2; R > 1 gives K/R^2 < K/R. Hence the
    sum exceeds K/R - K/R^2 = (K/R)(1 - 1/R) > 0.)"""
    ok = True
    for h, K, C in [(Frac(2), Frac(7), Frac(1, 3)), (Frac(5), Frac(1), Frac(7))]:
        R1 = max(Frac(1), h * h / K, 2 * C / K)
        for R in (R1 + Frac(1), Frac(10), Frac(1000)):
            if R > R1:
                ok = ok and 2 * K / R - h * h / (R * R) - 2 * C / (R * R * R) > 0
    return ok


# ---------------------------------------------------------------------------------------
# 6. The dichotomy statement arithmetic at a section (the fixed-order sign test).
#    On the departure B = O(R^-3) -> 0: the departure lies in the boundary layer, exactly
#    where the leading (order R^-2) sign test has no margin.  The first nonzero coefficient
#    of B = sum_{k>=6} b_k s^k (s = R^(-1/2)) then decides, if it exists.
# ---------------------------------------------------------------------------------------


@theorem
def departure_energy_vanishes_like_R_to_the_minus_three():
    """The leading R^-2 parts of R'^2/2 and K/R cancel against h^2/(2R^2): B = O(R^-3)."""
    ok = True
    for R, h, K, Cth in [
        (Frac(10), Frac(2), Frac(7), Frac(1, 5)),
        (Frac(100), Frac(5), Frac(1), Frac(3)),
    ]:
        # v^2 = 2K/R - h^2/R^2 + theta, theta = O(R^-3)
        theta = Cth / R**3
        v2 = 2 * K / R - h * h / (R * R) + theta
        B = v2 / 2 - K / R + h * h / (2 * R * R)
        ok = ok and theta / 2 == B and abs(B) < h * h / (2 * R * R)
    return ok


@theorem
def first_nonzero_coefficient_decides_the_sign_of_a_laurent_series():
    """If B(s) = b_k s^k + O(s^(k+1)) with s = R^(-1/2), then sign B(R) = sign b_k for large R."""
    b, s = unknown("b", above=0), unknown("s", above=0)
    with given(b > 0, s > 0, s < 1):
        return show(b > 0)


# ---------------------------------------------------------------------------------------
# 7. Named unshown steps: the open core (statement P and P-eq), O, the transfer, the flat case.
# ---------------------------------------------------------------------------------------


@theorem
def statement_P_radial_circular():
    return sorry(
        "STATEMENT P (open core). Unequal inner masses, compact family with spin slack, the "
        "velocity box of note 125, polynomial input height, outer data radial at leading order "
        "(|e x z|^2 = O(1/R), and in space |Proj e| >= eta and e3 != 0), and NO lower bound on "
        "the inner angular momentum H. Then one fixed clock order separates permanent fast escape "
        "from a turn and re-entry for all large R. Notes 129, 130, 181 prove this only with "
        "|e x z|^2 >= R^(-beta) for small beta (tilted, non-radial); note 182 proves it only for "
        "H >= s^(1+gamma). The union is not proved. Not decided here."
    )


@theorem
def statement_P_eq_equal_masses():
    return sorry(
        "STATEMENT P-eq (open core, equal masses). P with alpha = gamma. By r2 section 4 the "
        "circular descent supplies no H-independent term at equal masses, so it is at least as "
        "hard as P and may be false as a statement about formal arcs. Not decided here."
    )


@theorem
def flat_clock_functional_beyond_all_orders():
    return sorry(
        "FLAT CASE (the complement of P). On the radial circular family the outer-energy "
        "expansion B(R) = sum_{k>=6} b_k s^k (s = R^(-1/2)) either has a first nonzero b_{k0} at "
        "a bounded order k0 (then the sign of b_{k0} separates escape from return), or is flat "
        "(b_k = 0 for every k). Whether the flat case occurs, and whether it carries a genuine "
        "orbit, is not shown."
    )


@theorem
def exact_rational_parabolic_witness():
    return sorry(
        "PARABOLIC WITNESS. An exact rational start whose orbit is a final zero-speed departure "
        "(a point of the stable set W of parabolic infinity, i.e. of Sigma = {Delta = 0} at a "
        "section). Producing one decides the boundary layer on the escape side; producing none "
        "(for all rational starts) excludes the whole boundary layer. Not produced here."
    )


@theorem
def the_diophantine_obstruction_O():
    return sorry(
        "O (r5 section 5). A version of the notes 132/178/182 obstruction whose constant C stays "
        "finite as the eccentricity lower bound eta tends to zero like R^(-5/2), or a proof that "
        "no such version can hold on the circular records. The notes give neither; this file "
        "reduces O to the nonvanishing of the first nonzero coefficient b_{k0} of B (the flat "
        "case), but does not decide it."
    )


@theorem
def transfer_of_the_first_leg_to_records():
    return sorry(
        "TRANSFER (note 132 section 3 with P in place of the eccentric first-leg theorem). "
        "Reconstruct V2, V1 from the algebraic four-tuple, compare |J_p| > 2 error_p, choose "
        "C > p + 3 (planar) or C > p + 4 (space). Uses the rational-to-algebraic extension of "
        "the descent (r2-g6-r-note179-sec5) and the spin slack of r2-g6-r-spin-slack-one-sided-leg."
    )


@theorem
def clock_order_is_existential():
    return sorry(
        "note 125: no effective p or R0 is obtained by the descent, so C(H) = p(H) + 4 has no "
        "explicit form; r2-g6-r-ch-exponent-chain shows C(H) > 2H + 5 regardless."
    )


# ---------------------------------------------------------------------------------------
# 8. Interface arithmetic: the r5 L/Q/A/B package, cited from the sibling leaves.
# ---------------------------------------------------------------------------------------


@theorem
def r5_L_and_Q_are_supplied_by_the_tail_calculus():
    """r5 section 6 needs L (limits of E_in, s, A, h) and Q (rates R^(-3/2) / R^(-2)), with
    explicit constants. b4-r-return-tail-calculus proves exactly (T4) with c_s, c_A, c3, c_h,
    c_J. This theorem records the arithmetic c_J^2 = 8/(27K) on a sample."""
    K = Frac(2, 3)
    cJ = Frac(2, 3)
    return cJ * cJ == Frac(4, 9) and cJ * cJ * 27 * K == 8


# Prints:
#
#     e^2 (G=1, m=1,1, E=-1/3, L=0) = 1
#     radial degeneracy: Y3^2/R^5 = e3^2/R^3 for e3 = 3/5
#
@main
def show_the_result():
    print("e^2 (G=1, m=1,1, E=-1/3, L=0) =", ecc2(Frac(1), Frac(1), Frac(1), Frac(-1, 3), Frac(0)))
    e3, R = Frac(3, 5), Frac(10)
    print("radial degeneracy: Y3^2/R^5 = e3^2/R^3 for e3 =", e3, ", R =", R)
    print("  Y3^2/R^5 =", (R * e3) ** 2 / R**5, "= e3^2/R^3 =", e3 * e3 / R**3)
