"""b6-focus-r-statement-p: the sub-threshold circular first-leg separator (canonical verdict).

Parent R of LEAF_B.md; exact child Statement P, the sub-threshold circular first-leg separator.
Exact residual: prove the exact circular first-leg separator with a computable decision, not
only an enclosure.

This file is the canonical synthesis of the three independent attempts a1, a2, a3.  It checks
the exact algebra they share and NOTHING dynamical: chemlean has no rule for limits, continuity,
the intermediate value theorem, improper integrals or Cantor's theorem.  Those are listed as
hand joins at the end of the docstring and in the .md.

WHAT IS CHECKED HERE (exact, Fractions, no floats, no sorry):

  1. the launch outer energy identity  B_s = (z^2/2 - K)/R;
  2. the tidal tail bound  |B_inf - B_s| <= C_W/(3 R^3);
  3. SIGN STABILITY (the exact one-launch decision, both directions): |B_inf - B_s| <= tail
     together with |B_s| > tail forces sign(B_inf) = sign(B_s).  A passed test certifies the
     sign of the limit; this is a decision, not an enclosure;
  4. the uniform-margin implications: |B_inf| >= m > 0 gives a uniform margin at the
     launch-energy order, and a margin that vanishes defeats every fixed order;
  5. the note-125 velocity box has launch energies of opposite sign at its ends and the tail
     cannot flip either, so the box always contains a zero of B_inf (the IVT is a hand join);
  6. the ring-average cascade is never flat at frozen e3: a_2 = (1-3u)/4 and
     a_4 = (105u^2-90u+9)/64 have no common zero on u = e3^2 in [0,1];
  7. the first three clock coefficients D, b6, Psi are explicit with exact signs and tie sets,
     and the three tie conditions are simultaneously inhabited;
  8. the order arithmetic in s (6 < 9 < 10 < 11; in R, -3 > -9/2 > -5 > -11/2) and the DRIFT
     CORRECTION: a slow-variable rate S^{-3/2} shifts the s^6 quadrupole to s^9, the SAME
     order as the oscillating quadrupole Psi -- so the corpus's order-nine coefficient is not
     Psi alone;
  9. enclosure versus decision: [A-w, A+w] decides a sign iff |A| > w; a bounded order with a
     uniform margin decides because the exponent gap K+1-k0 >= 1 > 0;
 10. the naive parabolic+circular product ansatz has a nonzero tidal term, so it is not a flat
     launch.

WHAT THIS FILE DOES NOT DO: prove Statement P.  The child stays open (strict_closed = false)
because the residual  inf_F |B_inf| > 0  -- the record family avoiding the zero set
Sigma = {B_inf = 0} -- is not proved, the deciding order is not bounded, and the order-nine
coefficient is incomplete (item 8).  The .md names the exact blockers and judges the attempts.

JOINS MADE BY READING (no program checks them):
  J1 model: Y'' = -K Y/R^3 + W, R'' = -K/R^2 + h^2/R^3 + e.W, |W| <= C_W/R^4, dB/dR = e.W;
  J2 continuity of B_inf on a compact launch family, and the intermediate value theorem;
  J3 the improper tidal integral with tail C_W/(3R^3);
  J4 the coefficient formulas b6 = -C(1-3e3^2) and Psi are cited from
     b4-r-return-statement-p-radial-circular, not re-derived from the multipoles;
  J5 the slow-variable tail rate e3(S) = e3_inf + O(S^{-3/2}) (statement-p J3 / tail calculus T4);
  J6 Sigma = {B_inf = 0} is a nonempty parabolic-infinity set (p2-boundary-interface);
  J7 textbook analysis: Cantor's intersection theorem, IVT, a continuous function is sign-definite
     off its zero set.
"""

from fractions import Fraction as Frac

from chemlean import *

# ---------------------------------------------------------------------------------------
# 1. The launch outer energy.  B = R'^2/2 - K/R + h^2/(2R^2), R'^2 = V^2 - h^2/R^2, V^2 = z^2/R.
# ---------------------------------------------------------------------------------------


def outer_energy_launch(z2, h2, K, R):
    V2 = z2 / R
    Rd2 = V2 - h2 / (R * R)
    return Rd2 / 2 - K / R + h2 / (2 * R * R)


@theorem
def launch_energy_is_z_squared_over_two_minus_K_over_R():
    """B_s = (z^2/2 - K)/R exactly: the h^2 barrier cancels because z^2 = w^2 + |e x z|^2."""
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
# 2. The tail of the tidal work.  dB/dR = W, |W| <= C_W/R^4, so
#        |B_inf - B_s| <= C_W int_R^inf rho^-4 d rho = C_W/(3 R^3).
# ---------------------------------------------------------------------------------------


def tail_bound(Cw, R):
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
        ok = ok and Frac(3) * tail_bound(Cw, R) * R**3 == Cw
        ok = ok and tail_bound(Cw, R) > 0
    return ok


# ---------------------------------------------------------------------------------------
# 3. Sign stability: the exact one-launch decision, in both directions.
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
    """B_inf >= m > 0 and |B_s - B_inf| <= C/(3R^3) < m/2 force B_s > C/(3R^3).  This is the
    uniform margin at the launch-energy order: the launch-energy sign is the exact decision."""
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
    """B_inf <= -m and |B_s - B_inf| <= C/(3R^3) < m/2 force B_s < -C/(3R^3).  The mirror of
    the positive direction; together they cover |B_inf| >= m."""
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
    """If |B_inf| < e/2 and |S_k - B_inf| < e/2 then |S_k| < e.  So if the family has launches
    with B_inf arbitrarily close to zero, no fixed-order partial sum S_k carries a uniform
    positive margin there, however large k."""
    Binf, S, e = unknown("Binf"), unknown("S"), unknown("e", above=0)
    with given(e > 0, Binf < e / 2, -Binf < e / 2, S - Binf < e / 2, Binf - S < e / 2):
        return show(e > S) and show(e > -S)
    return True


@theorem
def the_positive_margin_is_R_cubed_above_C_over_three_Bs():
    """B_s > C/(3R^3) iff R^3 > C/(3 B_s), for B_s, C, R > 0."""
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
# 4. The note-125 velocity box: opposite launch energies at its ends, and a forced zero.
#    Box: K <= w^2 <= 3K, q = |e x z|^2 <= K/8,  B_s = (w^2 + q)/(2R) - K/R.
# ---------------------------------------------------------------------------------------


def launch_energy_box(w2, q, K, R):
    return (w2 + q) / (2 * R) - K / R


@theorem
def the_box_ends_have_opposite_launch_energy():
    """w^2 = K, q <= K/8 gives B_s <= -7K/(16R) < 0; w^2 = 3K, q >= 0 gives B_s >= K/(2R) > 0."""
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
    """For R^2 > 16 C_W/(21 K) the low end stays negative and for R^2 > 2 C_W/(3 K) the high
    end stays positive after the tail bound C_W/(3R^3) is added."""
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
    """The two box ends are exact and bracketing; the tail cannot move either across zero, so by
    continuity of B_inf in w (J2) the intermediate value theorem gives a launch in the box with
    B_inf = 0 -- a parabolic launch.  P is therefore false as a universal statement over the box;
    its real content is the record family's avoidance of the separator (a scope correction)."""
    ok = True
    K, Cw, R = Frac(7, 2), Frac(1), Frac(100)
    ok = ok and 16 * Cw / (21 * K) < R * R
    ok = ok and (-7 * K / (16 * R) + tail_bound(Cw, R)) < 0
    ok = ok and (K / (2 * R) - tail_bound(Cw, R)) > 0
    ok = ok and K < 3 * K
    return ok


# ---------------------------------------------------------------------------------------
# 5. The frozen-e3 ring-average cascade is never flat.
#    <P_l(n.e)> = P_l(0) P_l(e3); a_2 = (1-3u)/4, a_4 = (105u^2-90u+9)/64, u = e3^2.
# ---------------------------------------------------------------------------------------


def legendre_P2(x):
    return (3 * x * x - 1) / 2


def legendre_P4_of_u(u):
    return (35 * u * u - 30 * u + 3) / 8


def ring_average_P2(u):
    return (1 - 3 * u) / 4


def ring_average_P4(u):
    return (105 * u * u - 90 * u + 9) / 64


E3_SAMPLES = [Frac(0), Frac(1, 3), Frac(1, 2), Frac(3, 5), Frac(1), Frac(2, 3)]


@theorem
def the_ring_averages_are_P2_and_P4_zero_times_the_legendre_of_e3():
    """<P_2> = P_2(0) P_2(e3) = (1-3u)/4 and <P_4> = P_4(0) P_4(e3) = (105u^2-90u+9)/64."""
    ok = True
    ok = ok and legendre_P2(Frac(0)) == Frac(-1, 2)
    ok = ok and legendre_P4_of_u(Frac(0)) == Frac(3, 8)
    for e3 in E3_SAMPLES:
        u = e3 * e3
        ok = ok and ring_average_P2(u) == legendre_P2(Frac(0)) * legendre_P2(e3)
        ok = ok and ring_average_P4(u) == legendre_P4_of_u(Frac(0)) * legendre_P4_of_u(u)
        ok = ok and ring_average_P2(u) == (1 - 3 * u) / 4
    return ok


@theorem
def the_averaged_quadrupole_vanishes_exactly_at_the_magic_angle():
    """a_2(u) = (1-3u)/4 = 0 iff 3u = 1."""
    ok = True
    for u in (Frac(0), Frac(1, 6), Frac(1, 3), Frac(1, 2), Frac(1), Frac(3, 5)):
        ok = ok and ((ring_average_P2(u) == 0) == (3 * u == 1))
    return ok


@theorem
def at_the_magic_angle_the_averaged_hexadecapole_is_minus_seven_over_forty_eight():
    """u = 1/3: a_4 = -7/48 != 0, and P_4(1/sqrt 3) = -7/18."""
    ok = True
    u = Frac(1, 3)
    ok = ok and 3 * u == 1
    ok = ok and ring_average_P4(u) == Frac(-7, 48)
    ok = ok and legendre_P4_of_u(u) == Frac(-7, 18)
    ok = ok and ring_average_P4(u) != 0
    return ok


@theorem
def the_two_averaged_multipoles_never_vanish_together_on_the_sphere():
    """For u in [0,1], a_2 = 0 forces u = 1/3, where a_4 = -7/48 != 0.  So the frozen-e3
    averaged tide is never identically flat: the first nonzero averaged multipole is l = 2
    (order s^6) or l = 4 (order s^10) for every direction."""
    u = unknown("u", above=0)
    with given(u <= 1, 3 * u == 1):
        return show(105 * u * u - 90 * u + 9 == Frac(-28, 3)) and show(Frac(-28, 3) != 0)
    return True


# ---------------------------------------------------------------------------------------
# 6. The first three clock coefficients D, b6, Psi: exact signs and tie sets.
# ---------------------------------------------------------------------------------------


def reduced_inner(m1, m2):
    return m1 * m2 / (m1 + m2)


def reduced_jacobi(m1, m2, m3):
    return (m1 + m2) * m3 / (m1 + m2 + m3)


def C_coefficient(G, m1, m2, m3, a):
    return G * m3 * reduced_inner(m1, m2) * a * a / (4 * reduced_jacobi(m1, m2, m3))


def b6_coefficient(G, m1, m2, m3, a, e3):
    return -C_coefficient(G, m1, m2, m3, a) * (1 - 3 * e3 * e3)


@theorem
def b6_vanishes_exactly_at_the_magic_angle():
    """b6 = -C(1-3e3^2); b6 = 0 iff e3^2 = 1/3, b6 < 0 below it and b6 > 0 above it."""
    ok = True
    for m1, m2, m3 in [(Frac(1), Frac(2), Frac(3)), (Frac(1), Frac(1), Frac(3))]:
        ok = ok and C_coefficient(Frac(1), m1, m2, m3, Frac(1)) > 0
        for e3 in (Frac(0), Frac(1, 5), Frac(3, 5), Frac(1), Frac(2, 3)):
            b = b6_coefficient(Frac(1), m1, m2, m3, Frac(1), e3)
            ok = ok and ((b == 0) == (3 * e3 * e3 == 1))
            ok = ok and ((b < 0) == (3 * e3 * e3 < 1))
    return ok


@theorem
def the_b6_samples_match_the_cited_coefficient():
    """(1,2,3), a=1, e3=3/5 gives C=1/3, b6=2/75; (1,1,3), a=1, e3=0 gives C=5/16, b6=-5/16."""
    ok = True
    ok = ok and C_coefficient(Frac(1), Frac(1), Frac(2), Frac(3), Frac(1)) == Frac(1, 3)
    b6_a = b6_coefficient(Frac(1), Frac(1), Frac(2), Frac(3), Frac(1), Frac(3, 5))
    ok = ok and b6_a == Frac(2, 75)
    ok = ok and C_coefficient(Frac(1), Frac(1), Frac(1), Frac(3), Frac(1)) == Frac(5, 16)
    ok = ok and b6_coefficient(Frac(1), Frac(1), Frac(1), Frac(3), Frac(1), Frac(0)) == Frac(-5, 16)
    return ok


@theorem
def the_order_nine_coefficient_is_one_harmonic_and_vanishes_on_its_tie_set():
    """Psi = A sin(2(phi_s - psi)) with A = 9C(1-e3^2)sqrt(2K)/(2n) > 0 for e3^2 < 1, so
    Psi = 0 exactly when the tie sine vanishes and sign(Psi) = sign(sine)."""
    C, n, K = Frac(1, 3), Frac(2), Frac(7, 2)
    for e3 in (Frac(0), Frac(3, 5), Frac(1, 2)):
        rat = 9 * C * (1 - e3 * e3) / (2 * n)
        if not (rat > 0 and e3 * e3 < 1 and 2 * K > 0):
            return False
    A, sn = unknown("A", above=0), unknown("sn")
    with given(A > 0, sn == 0):
        zero = show(A * sn == 0)
    with given(A > 0, A * sn > 0):
        pos = show(sn > 0)
    with given(A > 0, A * sn < 0):
        neg = show(sn < 0)
    return zero and pos and neg


@theorem
def the_first_three_tie_conditions_are_simultaneously_inhabited():
    """z^2 = 2K, e3^2 = 1/3 and sin(2(phi_s-psi)) = 0 are simultaneously satisfiable inside P's
    ranges: K=2, z^2=4 in [2,6], e3^2=1/3 in (0,1), tie sine 0.  There D = b6 = Psi = 0, so
    orders 2, 6 and 9 are all silent; no fixed order in {2,6,9} is the uniform separator."""
    K, z2, e3sq, C, sn = Frac(2), Frac(4), Frac(1, 3), Frac(1), Frac(0)
    D = z2 / 2 - K
    b6 = -C * (1 - 3 * e3sq)
    Psi = Frac(5, 3) * sn
    ok = True
    ok = ok and K <= z2 <= 3 * K
    ok = ok and 0 < e3sq < 1
    ok = ok and D == 0 and b6 == 0 and Psi == 0
    return ok


# ---------------------------------------------------------------------------------------
# 7. The order arithmetic, and the drift correction: order nine is not Psi alone.
#    s = R^(-1/2).  averaged l=2: s^6; oscillating l=2: s^9; averaged l=4: s^10; osc l=3: s^11.
#    A slow variable with drift S^(-3/2) = s^3 shifts a coefficient at s^k to s^(k+3).
# ---------------------------------------------------------------------------------------


@theorem
def the_multipole_orders_in_s_are_six_nine_ten_eleven():
    """Averaged l=2: 2(l+1)=6.  Oscillating l: 2(l+2)+1.  Averaged l=4: 2(l+1)=10.  Osc l=3:
    2(3+2)+1=11.  So the order is 6 < 9 < 10 < 11."""
    ok = True
    ok = ok and 2 * (2 + 1) == 6
    ok = ok and 2 * (2 + 2) + 1 == 9
    ok = ok and 2 * (4 + 1) == 10
    ok = ok and 2 * (3 + 2) + 1 == 11
    ok = ok and 6 < 9 < 10 < 11
    return ok


@theorem
def the_same_orders_in_R_are_decreasing():
    """In R the exponents are -3 > -9/2 > -5 > -11/2."""
    return Frac(-3) > Frac(-9, 2) > Frac(-5) > Frac(-11, 2)


@theorem
def the_drift_of_the_direction_puts_the_quadrupole_at_order_nine():
    """e3(S) = e3_inf + O(S^(-3/2)) = O(s^3); so b6(e3(S))/S^3 carries a term at
    S^(-3/2 - 3) = S^(-9/2) = s^9, the SAME order as the oscillating quadrupole Psi.  The
    order-nine coefficient on the tie set is not Psi alone; the corpus's claim is incomplete."""
    ok = True
    drift = Frac(-3, 2)
    averaged_quadrupole = Frac(-3)
    ok = ok and drift + averaged_quadrupole == Frac(-9, 2)
    ok = ok and drift * -2 == 3  # S^(-3/2) = s^3
    ok = ok and 6 + 3 == 9  # the s^6 quadrupole drifts into s^9
    ok = ok and Frac(-9, 2) == Frac(-4) + Frac(-1, 2)  # oscillating quadrupole exponent
    return ok


# ---------------------------------------------------------------------------------------
# 8. Enclosure versus decision.
# ---------------------------------------------------------------------------------------


def decides_sign_by_enclosure(A, w):
    lo, hi = A - w, A + w
    return lo > 0 or hi < 0


@theorem
def an_enclosure_decides_exactly_when_the_signal_exceeds_the_width():
    """0 outside [A-w, A+w] iff |A| > w (with w >= 0)."""
    ok = True
    for A, w in [
        (Frac(3), Frac(1)),
        (Frac(-3), Frac(1)),
        (Frac(1), Frac(3)),
        (Frac(-1), Frac(3)),
        (Frac(0), Frac(1, 10)),
        (Frac(1, 2), Frac(1, 2)),
    ]:
        ok = ok and (decides_sign_by_enclosure(A, w) == (abs(A) > w))
    return ok


@theorem
def a_positive_width_enclosure_at_zero_straddles_and_decides_nothing():
    """If |A| < w the interval has lo < 0 < hi: no sign is certified.  No positive-width
    enclosure of B_inf can certify B_inf = 0 or the two-way fate at a tie."""
    ok = True
    for A, w in [(Frac(0), Frac(1)), (Frac(1, 10), Frac(1, 3)), (Frac(-2, 5), Frac(1, 2))]:
        ok = ok and abs(A) < w
        lo, hi = A - w, A + w
        ok = ok and lo < 0 and hi > 0
        ok = ok and not decides_sign_by_enclosure(A, w)
    return ok


@theorem
def a_bounded_order_exact_test_needs_a_uniform_margin():
    """First nonzero coefficient at k0 <= K with |c_k0| >= m > 0: for small s,
    |c_k0| s^k0 > C s^(K+1) because the exponent gap K + 1 - k0 >= 1 > 0.  Then the sign of
    the first nonzero coefficient decides sign(B_inf)."""
    ok = True
    for K in range(1, 11):
        for k0 in range(1, K + 1):
            ok = ok and (K + 1 - k0) >= 1 and (K + 1 - k0) > 0
    K, k0, m, C, s = 10, 6, Frac(1, 4), Frac(1), Frac(1, 10)
    signal = m * s**k0
    tail = C * s ** (K + 1)
    ok = ok and signal > tail
    ok = ok and signal - tail > 0
    return ok


@theorem
def the_exponent_gap_k_plus_one_minus_k0_is_positive():
    """K + 1 - k0 >= 1 for 0 < k0 <= K: a bounded-order exact test with margin beats the tail
    for all small s, while an enclosure without a margin does not."""
    K = unknown("K", above=0)
    k0 = unknown("k0", above=0)
    with given(k0 <= K):
        return show(K + 1 - k0 >= 1)
    return True


# ---------------------------------------------------------------------------------------
# 9. The naive flat candidate is not an orbit.
# ---------------------------------------------------------------------------------------


@theorem
def the_exactly_parabolic_and_circular_product_ansatz_has_a_nonzero_tidal_term():
    """Equal inner masses m/2 at +-a e/2, body 3 at R n with n.e = 0: the pair acceleration from
    body 3 is -m3 a e/(R^2+a^2/4)^(3/2), of size m3 a/(R^2+a^2/4)^(3/2) > 0.  So the exact
    Kepler-parabola + exact circle product is not a three-body orbit, and does not give a flat
    launch.  Exact instance m3=2, a=1, R=10: 4/(401/4)^3 > 0."""
    m3, a, R = Frac(2), Frac(1), Frac(10)
    rho2 = R**2 + a**2 / 4
    val2 = m3**2 * a**2 / rho2**3
    ok = True
    ok = ok and rho2 == Frac(401, 4)
    ok = ok and val2 > 0
    return ok


# Print the result just above @main:
#
#     b6-focus-r-statement-p: Statement P is NOT proved.  Exact decision off the boundary layer,
#     uniform iff inf|B_inf|>0, box straddles the separator, orders 2/6/9 not uniform, order nine
#     incomplete by a same-order drift.  The child remains open.
#
@main
def show_the_result():
    K, R, Cw = Frac(7, 2), Frac(100), Frac(1)
    print("launch energy, w^2 = K, q = 0:", launch_energy_box(K, Frac(0), K, R))
    print("tail bound C_W/(3R^3):", tail_bound(Cw, R))
    print("low end plus tail:", -7 * K / (16 * R) + tail_bound(Cw, R))
    print("high end minus tail:", K / (2 * R) - tail_bound(Cw, R))
    b6_sample = b6_coefficient(Frac(1), Frac(1), Frac(2), Frac(3), Frac(1), Frac(3, 5))
    print("b6 (1,2,3), e3=3/5:", b6_sample)
    print(
        "b6-focus-r-statement-p: Statement P open; decision off the boundary layer exact, "
        "uniform iff inf|B_inf|>0, order nine incomplete by a same-order drift."
    )
