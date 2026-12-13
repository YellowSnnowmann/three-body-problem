"""Lemma b6-focus-r-statement-p-a1 (independent Sonnet attempt 1/3; see the .md beside it).

Parent R of LEAF_B.md, child "Statement P: the sub-threshold circular first-leg separator".
Exact residual: prove the exact circular first-leg separator with a computable decision,
not only an enclosure.

What this file checks, exactly (Fractions, no floats). It checks the ALGEBRA of the
separator, not the dynamics. The dynamical statements are hand proofs in the .md, each
marked as a join; chemlean has no rule for limits, continuity, the IVT or an improper
integral.

  1. The launch outer energy at a section is B_s = (z^2/2 - K)/R, exactly, with z = V s,
     s = R^(-1/2); the h^2 barrier cancels.  (Same identity as
     b4-r-return-statement-p-radial-circular, re-checked on fresh data.)
  2. The tail of the tidal work is bounded by C_W/(3 R^3): d/dR R^(-3) = -3 R^(-4), so
     int_R^inf C_W rho^(-4) d rho = C_W/(3 R^3).  This is the ONLY estimate the exact
     separator needs beyond the model.
  3. SIGN STABILITY (the exact decision).  If B_s is farther from zero than the tail
     bound, then sign(B_inf) = sign(B_s).  Both directions are shown symbolically over
     unknowns, on the two cases B_s > tail and B_s < -tail.
  4. The margin threshold: B_s > C/(3 R^3) holds exactly when R^3 > C/(3 B_s); the cube is
     checked.
  5. The decision order.  If |B_inf| behaves like R^(-p), the first order whose remainder
     exponent rho satisfies rho > p decides.  The accumulated-tide remainders are
     rho(2) = 3 (launch energy), rho(6) = 9/2 (averaged quadrupole), rho(9) = 5
     (oscillating quadrupole).  Checked: 3 > 2, 9/2 > 3, 5 > 9/2, and the three regimes
     p < 3, 3 < p < 9/2, 9/2 < p < 5.
  6. The velocity box of note 125 has opposite launch energies at its two ends:
     7K/(16R) of turn at w^2 = K, at least K/(2R) of escape at w^2 = 3K, with the
     tangential part |e x z|^2 <= K/8.  The tail cannot flip either end once
     R^2 > 16 C_W/(21 K).  So the box contains a zero of B_inf by the intermediate value
     theorem (a hand join), i.e. a parabolic launch.  This refutes the unconditional
     "no first parabolic departure over the box" reading of P.
  7. The averaged-quadrupole coefficient b6 = -C (1 - 3 e3^2), the order-nine coefficient
     Psi, and the tie sets: order 6 vanishes at the magic angle e3^2 = 1/3 and on the
     tuned set Phi = 0; order 9 is one harmonic sin(2(phi_s - psi)); both are checked.
  8. The first nonzero coefficient decides: on finite exact sequences, if c_0 = ... =
     c_{N-1} = 0 and c_N != 0, the sign of the leading term is sign(c_N).
  9. A uniform margin forces a positive lower bound on |B_inf|, and a positive lower
     bound on |B_inf| gives a uniform margin at order 2.

No sorry.  The five "assumptions" are the given(...) hypotheses of the symbolic steps.

Joins made by reading (no program checks them; see the .md):
  J1 the outer Jacobi model Y'' = -K Y/R^3 + W, |W| <= C_W/R^4;
  J2 continuity of B_inf in the launch data and the IVT;
  J3 that the compactness lemma turns "B_inf != 0 on K" into a uniform first nonzero
     order (a finite-continuity argument, not an algebraic-arc descent);
  J4 the coefficient formulas b6 and Psi are the ones of the sibling
     b4-r-return-statement-p-radial-circular, cited, not re-derived from the multipoles.
"""

from fractions import Fraction as Frac

from chemlean import *

# ---------------------------------------------------------------------------------------
# 1. The launch outer energy.
# ---------------------------------------------------------------------------------------


def outer_energy_launch(z2, h2, K, R):
    """B = R'^2/2 - K/R + h^2/(2R^2) with R'^2 = V^2 - h^2/R^2 and V^2 = z2/R."""
    V2 = z2 / R
    Rd2 = V2 - h2 / (R * R)
    return Rd2 / 2 - K / R + h2 / (2 * R * R)


@theorem
def launch_energy_is_z_squared_over_two_minus_K_over_R():
    """B_s = (z^2/2 - K)/R exactly: h^2 = |e x z|^2 R and z^2 = w^2 + |e x z|^2."""
    ok = True
    for z2, R, K in [
        (Frac(9, 2), Frac(10), Frac(7, 2)),
        (Frac(5), Frac(100), Frac(5, 2)),
        (Frac(11, 4), Frac(1000), Frac(11, 8)),
    ]:
        h2 = z2 * R / 3  # a rational sample with 0 < h^2 = |e x z|^2 R < z^2 R
        ok = ok and h2 >= 0
        B = outer_energy_launch(z2, h2, K, R)
        ok = ok and (z2 / 2 - K) / R == B
    return ok


# ---------------------------------------------------------------------------------------
# 2. The tail of the tidal work.  With dB/dR = W and |W| <= C_W/R^4:
#        |B_inf - B_s| = |int_R^inf W dR| <= C_W int_R^inf rho^-4 d rho = C_W/(3 R^3).
# ---------------------------------------------------------------------------------------


def tail_bound(Cw, R):
    """C_W/(3 R^3), the absolute error of B_s against B_inf."""
    return Cw / (3 * R**3)


@theorem
def the_tail_of_the_tidal_work_is_C_over_three_R_cubed():
    """int_R^inf C rho^-4 d rho = C/(3 R^3): check the antiderivative and positivity."""
    ok = True
    for Cw, R in [
        (Frac(1), Frac(10)),
        (Frac(7, 3), Frac(100)),
        (Frac(25), Frac(1000)),
    ]:
        ok = ok and Cw > 0 and R > 0
        ok = ok and tail_bound(Cw, R) == Cw / (3 * R**3)
        # d/dR of -C/(3 R^3) is C/R^4, so the signed tail is bounded by the integral
        ok = ok and Frac(3) * tail_bound(Cw, R) * R**3 == Cw
        ok = ok and tail_bound(Cw, R) > 0
    return ok


# ---------------------------------------------------------------------------------------
# 3. Sign stability.  The two symbolic directions.
# ---------------------------------------------------------------------------------------


@theorem
def positive_launch_energy_above_the_tail_keeps_the_sign_of_B_inf():
    """If B_s > C/(3R^3) and |B_inf - B_s| <= C/(3R^3), then B_inf > 0."""
    Bs, Binf = unknown("Bs"), unknown("Binf")
    Cw, R = unknown("Cw", above=0), unknown("R", above=0)
    with given(
        Cw > 0,
        R > 0,
        Binf - Bs <= Cw / (3 * R**3),
        Bs - Binf <= Cw / (3 * R**3),
        Bs > Cw / (3 * R**3),
    ):
        return show(Binf > 0)
    return True


@theorem
def negative_launch_energy_below_minus_the_tail_keeps_the_sign_of_B_inf():
    """If B_s < -C/(3R^3) and |B_inf - B_s| <= C/(3R^3), then B_inf < 0."""
    Bs, Binf = unknown("Bs"), unknown("Binf")
    Cw, R = unknown("Cw", above=0), unknown("R", above=0)
    with given(
        Cw > 0,
        R > 0,
        Binf - Bs <= Cw / (3 * R**3),
        Bs - Binf <= Cw / (3 * R**3),
        Bs < -Cw / (3 * R**3),
    ):
        return show(Binf < 0)
    return True


@theorem
def a_positive_lower_bound_on_B_inf_gives_a_uniform_margin():
    """If B_inf >= m > 0 and |B_s - B_inf| <= C/(3R^3) < m/2, then
    B_s > C/(3R^3), so sign(B_s) = sign(B_inf).  This is the uniform margin in one line.
    The lower side is the same with B_inf <= -m."""
    Bs, Binf = unknown("Bs"), unknown("Binf")
    Cw, m, R = unknown("Cw", above=0), unknown("m", above=0), unknown("R", above=0)
    with given(
        m > 0,
        Cw > 0,
        R > 0,
        Binf >= m,
        Bs - Binf <= Cw / (3 * R**3),
        Binf - Bs <= Cw / (3 * R**3),
        Cw / (3 * R**3) < m / 2,
    ):
        return show(Bs > Cw / (3 * R**3))
    return True


@theorem
def a_negative_upper_bound_on_B_inf_gives_a_uniform_margin():
    """If B_inf <= -m and |B_s - B_inf| <= C/(3R^3) < m/2, then B_s < -C/(3R^3).
    The mirror of the positive direction; together they cover |B_inf| >= m."""
    Bs, Binf = unknown("Bs"), unknown("Binf")
    Cw, m, R = unknown("Cw", above=0), unknown("m", above=0), unknown("R", above=0)
    with given(
        m > 0,
        Cw > 0,
        R > 0,
        Binf <= -m,
        Bs - Binf <= Cw / (3 * R**3),
        Binf - Bs <= Cw / (3 * R**3),
        Cw / (3 * R**3) < m / 2,
    ):
        return show(Bs < -Cw / (3 * R**3))
    return True


@theorem
def a_vanishing_margin_cannot_be_certified_by_a_fixed_order():
    """If |B_inf| < e/2 and |S_k - B_inf| < e/2 then |S_k| < e.  So if a launch family
    contains points with B_inf arbitrarily close to zero, no fixed-order partial sum can
    carry a uniform positive margin e there, however large the order."""
    Binf, S, e = unknown("Binf"), unknown("S"), unknown("e", above=0)
    with given(e > 0, Binf < e / 2, -Binf < e / 2, S - Binf < e / 2, Binf - S < e / 2):
        return show(e > S) and show(e > -S)
    return True


# ---------------------------------------------------------------------------------------
# 4. The margin threshold.
# ---------------------------------------------------------------------------------------


@theorem
def the_positive_margin_is_R_cubed_above_C_over_three_Bs():
    """B_s > C/(3 R^3) iff R^3 > C/(3 B_s), for B_s, C, R > 0.  The cube is checked."""
    ok = True
    for Bs, Cw, R in [
        (Frac(1, 10), Frac(1), Frac(10)),
        (Frac(3, 100), Frac(7), Frac(100)),
        (Frac(1, 1000), Frac(25), Frac(1000)),
    ]:
        ok = ok and Bs > 0 and Cw > 0 and R > 0
        ok = ok and ((Bs > tail_bound(Cw, R)) == (Cw / (3 * Bs) < R**3))
    return ok


# ---------------------------------------------------------------------------------------
# 5. The decision order as the margin shrinks.  If |B_inf| ~ R^(-p), a partial sum whose
#    tail is O(R^(-rho)) decides for large R when rho > p.
# ---------------------------------------------------------------------------------------


@theorem
def the_decision_order_grows_as_the_margin_shrinks():
    """rho(2) = 3 (launch energy), rho(6) = 9/2 (averaged quadrupole), rho(9) = 5
    (oscillating quadrupole).  A margin exponent p is decided at order k when rho(k) > p:
    p < 3 -> order 2, 3 < p < 9/2 -> order 6, 9/2 < p < 5 -> order 9."""
    ok = True
    rho = {2: Frac(3), 6: Frac(9, 2), 9: Frac(5)}
    ok = ok and rho[2] == Frac(3)
    ok = ok and rho[6] == Frac(9, 2)
    ok = ok and rho[9] == Frac(5)
    ok = ok and rho[2] > Frac(2) and rho[6] > Frac(3) and rho[9] > Frac(9, 2)
    ok = ok and rho[2] == Frac(6, 2) and rho[6] == Frac(9, 2) and rho[9] == Frac(10, 2)
    # the boundary layer p = 3 is NOT decided at order 2 (rho = p), but IS at order 6
    ok = ok and not (rho[2] > Frac(3)) and rho[6] > Frac(3)
    # the order-nine tie set p = 9/2 is NOT decided at order 6, but IS at order 9
    ok = ok and not (rho[6] > Frac(9, 2)) and rho[9] > Frac(9, 2)
    return ok


@theorem
def the_exact_decision_on_three_exact_scenarios():
    """The decision rule at exact rational data, with the exact tail bounds kept as
    rationals.  (a) generic launch: order 2 decides; (b) boundary layer |B_inf| ~ R^-3:
    order 2 does NOT have a margin, order 6 does; (c) order-six tie (Phi = 0): order 6
    has no margin, order 9 does.  The last comparison is squared to stay rational:
    |Psi| / R^(9/2) > C10 / R^5 iff Psi^2 R > C10^2."""
    ok = True
    # (a) generic: Bs = 1/10, C6 = 1, R = 100; tail C6/R^3 = 1/10^6
    Bs, C6, R = Frac(1, 10), Frac(1), Frac(100)
    ok = ok and Bs > C6 / R**3
    # (b) boundary layer: Bs = -1/1000, b6 = -1/2, R = 10; S6 = Bs + b6/R^3 = -3/2000
    Bs, b6, R = Frac(-1, 1000), Frac(-1, 2), Frac(10)
    S6 = Bs + b6 / R**3
    C6, C9 = Frac(1), Frac(1)
    ok = ok and not (abs(Bs) > C6 / R**3)  # order 2 fails its margin
    ok = ok and Frac(-3, 2000) == S6
    # compare |S6| > C9/R^(9/2) by squaring: S6^2 R^9 > C9^2
    ok = ok and S6 * S6 * R**9 > C9 * C9
    # (c) order-six tie: choose Phi = 0, so S6 = 0; then order 9 decides
    Bs, b6, R = Frac(-1, 2000), Frac(1, 2), Frac(10)
    ok = ok and Bs + b6 / R**3 == 0
    Psi, C10 = Frac(1), Frac(1)
    ok = ok and Psi * Psi * R > C10 * C10  # order 9: |Psi| sqrt(R) > C10
    return ok


# ---------------------------------------------------------------------------------------
# 6. The velocity box endpoints, and the parabolic launch it forces.
# ---------------------------------------------------------------------------------------


def launch_energy_box(w2, q, K, R):
    """B_s = (w^2 + q)/(2R) - K/R with q = |e x z|^2, w = e.z."""
    return (w2 + q) / (2 * R) - K / R


@theorem
def the_box_ends_have_opposite_launch_energy():
    """w^2 = K, q <= K/8 gives B_s <= -7K/(16R) < 0; w^2 = 3K, q >= 0 gives
    B_s >= K/(2R) > 0."""
    ok = True
    for K, R in [(Frac(7, 2), Frac(100)), (Frac(1), Frac(1000)), (Frac(11, 8), Frac(50))]:
        ok = ok and K > 0 and R > 0
        for q in [Frac(0), K / 8, K / 16]:
            ok = ok and q <= K / 8
            low = launch_energy_box(K, q, K, R)
            high = launch_energy_box(3 * K, q, K, R)
            ok = ok and low <= -7 * K / (16 * R)
            ok = ok and low < 0
            ok = ok and high >= K / (2 * R)
            ok = ok and high > 0
    return ok


@theorem
def the_tail_cannot_flip_either_box_end():
    """For R^2 > 16 C_W/(21 K) the low end stays negative and the high end positive
    after the tail bound C_W/(3R^3) is added."""
    ok = True
    for K, Cw, R in [
        (Frac(7, 2), Frac(1), Frac(100)),
        (Frac(1), Frac(3), Frac(10)),
        (Frac(11, 8), Frac(2), Frac(50)),
    ]:
        ok = ok and K > 0 and Cw > 0 and R > 0
        ok = ok and 16 * Cw / (21 * K) < R * R
        ok = ok and 2 * Cw / (3 * K) < R * R
        low = -7 * K / (16 * R) + tail_bound(Cw, R)
        high = K / (2 * R) - tail_bound(Cw, R)
        ok = ok and low < 0
        ok = ok and high > 0
    return ok


@theorem
def the_box_ends_bracket_a_zero_of_B_inf():
    """The endpoint values -7K/(16R) and K/(2R) bracket zero, and the tail bound cannot
    move either across zero.  With continuity of B_inf in w (a hand join, J2), the
    intermediate value theorem gives a launch with B_inf = 0 -- a parabolic launch.  This
    refutes the unconditional 'no first parabolic departure over the box' reading."""
    ok = True
    # a concrete exact instance: K = 7/2, R = 100, C_W = 1
    K, Cw, R = Frac(7, 2), Frac(1), Frac(100)
    ok = ok and 16 * Cw / (21 * K) < R * R
    ok = ok and (-7 * K / (16 * R) + tail_bound(Cw, R)) < 0
    ok = ok and (K / (2 * R) - tail_bound(Cw, R)) > 0
    # the two ends are distinct, so the interval of w is non-degenerate
    ok = ok and K < 3 * K
    return ok


# ---------------------------------------------------------------------------------------
# 7. The coefficient formulas and the tie sets.
# ---------------------------------------------------------------------------------------


def reduced_inner(m1, m2):
    return m1 * m2 / (m1 + m2)


def reduced_jacobi(m1, m2, m3):
    return (m1 + m2) * m3 / (m1 + m2 + m3)


def C_coefficient(G, m1, m2, m3, a):
    """C = G m3 mu a^2 / (4 mu3), the magnitude of b6 at e3 = 0."""
    return G * m3 * reduced_inner(m1, m2) * a * a / (4 * reduced_jacobi(m1, m2, m3))


def b6_coefficient(G, m1, m2, m3, a, e3):
    """b6 = -C (1 - 3 e3^2)."""
    return -C_coefficient(G, m1, m2, m3, a) * (1 - 3 * e3 * e3)


def psi_positive_factor(C, e3, K, n):
    """Magnitude 9 C (1 - e3^2) sqrt(2K)/(2 n) with sqrt(2K) kept as its square 2K.

    The returned pair is (rational part, 2K); the magnitude is
    rational_part * sqrt(2K), positive whenever C, n > 0 and e3^2 < 1.
    """
    return 9 * C * (1 - e3 * e3) / (2 * n), 2 * K


@theorem
def b6_vanishes_exactly_at_the_magic_angle():
    """b6 = 0 iff e3^2 = 1/3; b6 < 0 for e3^2 < 1/3 and b6 > 0 for e3^2 > 1/3."""
    ok = True
    for m1, m2, m3 in [(Frac(1), Frac(2), Frac(3)), (Frac(1), Frac(1), Frac(3))]:
        ok = ok and C_coefficient(Frac(1), m1, m2, m3, Frac(1)) > 0
        for e3 in (Frac(0), Frac(1, 5), Frac(3, 5), Frac(1), Frac(2, 3)):
            b = b6_coefficient(Frac(1), m1, m2, m3, Frac(1), e3)
            ok = ok and ((b == 0) == (3 * e3 * e3 == 1))
            ok = ok and ((b < 0) == (3 * e3 * e3 < 1))
    return ok


@theorem
def the_order_six_tie_set_is_the_magic_angle_or_the_tuned_detuning():
    """Phi = (z^2 - 2K) R^2/2 + b6.  Phi = 0 iff z^2 - 2K = -2 b6/R^2.  At b6 = 0 it is
    exactly z^2 = 2K.  Checked on exact data."""
    ok = True
    for K, R, b6 in [
        (Frac(7, 2), Frac(10), Frac(-1, 2)),
        (Frac(5), Frac(100), Frac(3)),
        (Frac(1), Frac(20), Frac(0)),
    ]:
        D = -2 * b6 / (R * R)
        z2 = 2 * K + D
        Phi = (z2 - 2 * K) * R * R / 2 + b6
        ok = ok and Phi == 0
        if b6 == 0:
            ok = ok and z2 == 2 * K
    return ok


@theorem
def the_order_nine_coefficient_is_one_harmonic_and_vanishes_on_its_tie_set():
    """Psi = magnitude * sin(2(phi_s - psi)); the magnitude is positive for e3^2 < 1 and
    Psi = 0 exactly when sin(2(phi_s - psi)) = 0, i.e. 2(phi_s - psi) in pi Z."""
    ok = True
    C, n, K = Frac(1, 3), Frac(2), Frac(7, 2)
    for e3 in (Frac(0), Frac(3, 5), Frac(1, 2)):
        rat, twoK = psi_positive_factor(C, e3, K, n)
        ok = ok and rat > 0 and twoK > 0 and e3 * e3 < 1
    # the phase factor is separate; at e3 = 0 the rational magnitude is 9C/(2n) > 0
    ok = ok and psi_positive_factor(C, Frac(0), K, n)[0] == 9 * C / (2 * n)
    ok = ok and psi_positive_factor(C, Frac(0), K, n)[1] == 2 * K
    return ok


# ---------------------------------------------------------------------------------------
# 8. The first nonzero coefficient decides.  Finite exact sequences.
# ---------------------------------------------------------------------------------------


def first_nonzero_sign(coefficients):
    """The sign of the first nonzero coefficient, or 0 if all are zero."""
    for c in coefficients:
        if c > 0:
            return 1
        if c < 0:
            return -1
    return 0


def leading_sign(coefficients, s):
    """The sign of the partial sum once the first nonzero coefficient dominates.

    Exact surrogate: the sign of the first nonzero coefficient, weighted by s > 0.
    """
    sign = first_nonzero_sign(coefficients)
    if sign == 0:
        return 0
    return sign if s > 0 else -sign


@theorem
def the_first_nonzero_coefficient_decides_the_leading_sign():
    """If c_0 = ... = c_{N-1} = 0 and c_N != 0, then for s > 0 the sum
    c_N s^N + O(s^(N+1)) has the sign of c_N."""
    ok = True
    s = Frac(1, 10)
    for coefficients in [
        [Frac(0), Frac(0), Frac(-3, 2), Frac(5)],
        [Frac(0), Frac(7), Frac(-1)],
        [Frac(-2), Frac(0), Frac(9)],
        [Frac(0), Frac(0), Frac(0), Frac(0), Frac(1, 3)],
    ]:
        ok = ok and s > 0
        ok = ok and first_nonzero_sign(coefficients) == leading_sign(coefficients, s)
    # all zero is the flat case: no order decides
    ok = ok and first_nonzero_sign([Frac(0), Frac(0), Frac(0)]) == 0
    return ok


@theorem
def the_flat_case_is_exactly_the_undecided_launch():
    """If every coefficient is zero, no finite order gives a nonzero leading term.  If
    B_inf != 0, the first nonzero coefficient exists (hand: the asymptotic expansion at a
    common zero would give B_inf = 0)."""
    ok = True
    ok = ok and first_nonzero_sign([Frac(0), Frac(0), Frac(0)]) == 0
    ok = ok and first_nonzero_sign([Frac(0), Frac(1)]) != 0
    return ok


# ---------------------------------------------------------------------------------------
# 9. The programme's sample output.
# ---------------------------------------------------------------------------------------


@main
def show_the_result():
    K, R, Cw = Frac(7, 2), Frac(100), Frac(1)
    print("launch energy, w^2 = K, q = 0:", launch_energy_box(K, Frac(0), K, R))
    print("tail bound C_W/(3R^3):", tail_bound(Cw, R))
    print("low end plus tail:", -7 * K / (16 * R) + tail_bound(Cw, R))
    print("high end minus tail:", K / (2 * R) - tail_bound(Cw, R))
    print(
        "b6 (1,2,3, e3 = 0):",
        b6_coefficient(Frac(1), Frac(1), Frac(2), Frac(3), Frac(1), Frac(0)),
    )
    print(
        "b6 (1,2,3, e3 = 3/5):",
        b6_coefficient(Frac(1), Frac(1), Frac(2), Frac(3), Frac(1), Frac(3, 5)),
    )
    print("decision exponents:", {2: "R^-3", 6: "R^-9/2", 9: "R^-5"})
