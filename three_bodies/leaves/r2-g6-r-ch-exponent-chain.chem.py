from chemlean import *

# Lemma r2-g6-r-ch-exponent-chain.  See r2-g6-r-ch-exponent-chain.md.
#
# Joins by reading, not checked here (the same list is at the top of the .md):
#  J1. Notes 125, 131, 132, 122 were read.  The statement "C > p + 3 (planar), C > p + 4 (space)"
#      is note 132 section 3; "error_p >= c0 R^(-(p-2)/2)" is note 132 section 3 and note 122 (4).
#  J2. The leading term of the clock is s^2 (A/m)(z^2/2 - K) (note 122 (2)).  Read.
#  J3. The Lipschitz bound for J_p in the four numbers X (named sorry below) is by hand.
#  J4. Liouville's inequality and the Weil-height rules are quoted (Bombieri-Gubler ch. 1, not read).
#  J5. The order p in note 125 is existential (a diagonal sequence).  No bound on it is given there.
# What this file checks: the exponent bookkeeping, that is, the real arithmetic of the three steps
# (grid forces p, p forces C, C beats H) and the constants of the arithmetic exponent.

# 1. The grid forces the clock order.  Put x = log R, g = H - a with a = (p-2)/2, and
# N = log(c1/(2 c0)).  The claim "2 c0 R^-a < c1 R^-H for all large R" is "g x < N".
x = unknown("x", above=0)
g = unknown("g", above=0)
N = unknown("N")
w = unknown("w")


@theorem
def a_positive_gap_fails_at_a_large_radius():
    """If H - a = g > 0, then g x >= N as soon as x >= N/g, so g x < N fails."""
    with given(x >= N / g):
        return show(g * x >= N)


@theorem
def hence_the_clock_order_is_at_least_two_h_plus_two():
    """The claim needs g <= 0, that is (p-2)/2 >= H, that is p >= 2H + 2."""
    p, H = unknown("p"), unknown("H")
    with given(H - (p - 2) / 2 <= 0):
        return show(p >= 2 * H + 2)


# 2. The clock order forces the exponent C of note 132.
@theorem
def planar_exponent_is_more_than_two_h_plus_five():
    p, H, C = unknown("p"), unknown("H", above=0), unknown("C")
    with given(p >= 2 * H + 2, C > p + 3):
        a = show(C > 2 * H + 5)
        b = show(C > H)
        c = show(C - H > H + 5)
        return a and b and c


@theorem
def spatial_exponent_is_more_than_two_h_plus_six():
    p, H, C = unknown("p"), unknown("H", above=0), unknown("C")
    with given(p >= 2 * H + 2, C > p + 4):
        return show(C > 2 * H + 6) and show(C > H)


@theorem
def small_height_exponents_exceed_h_with_no_grid_argument():
    """Order p >= 5 (note 125, note 131) gives C > 8 planar, C > 9 spatial, so C > H for H <= 8."""
    p, H, C = unknown("p"), unknown("H", above=0), unknown("C")
    with given(p >= 5, C > p + 3, H <= 8):
        return show(C > 8) and show(C > H)


@theorem
def an_affine_bound_must_have_slope_at_least_two():
    """If C(H) <= a H + b for all H > 0 and C(H) > 2H + 5, then (a-2) H + (b-5) > 0 for all H.
    At H = (b - 5)/(2 - a) with a < 2 the sum is negative.  Checked in the case a < 2."""
    a, b, t = unknown("a"), unknown("b"), unknown("t", above=0)
    with given(a < 2, (2 - a) * t >= b - 5):
        return show(not ((a - 2) * t + (b - 5) > 0))


# 3. The arithmetic (Liouville) exponent.  delta <= 2^6 D^4 d_F, tuple slope S <= 101 T + 9 rho + const,
# C_a = 2 delta (101 H + 9) + eps.  The per-coordinate T-slopes (hand table, md section 4):
# multiplicity of each row: q1,q2 (2 coordinates), u1,u2 (2), |q| (1), v1,v2 (2), z1, z2, g, 1/g (1 each).
slopes = {"q": 2 * 2, "u": 2 * 2, "r": 2, "v": 4 * 2, "z1": 9, "z2": 4, "g": 35, "1/g": 35}


@theorem
def slope_sum_is_one_hundred_one():
    return sum(slopes.values()) == 101


@theorem
def arithmetic_exponent_exceeds_eighteen():
    """delta >= 1, H > 0: C_a = 2 delta (101 H + 9) > 18."""
    delta, H, Ca = unknown("delta", above=0), unknown("H", above=0), unknown("Ca")
    with given(delta >= 1, Ca == 2 * delta * (101 * H + 9)):
        return show(Ca > 18)


@theorem
def exact_constants_for_a_sample_field():
    """D = 2, d_F = 2: delta <= 2^6 * 2^4 * 2 = 2048, and C_a = 2 * 2048 * (101 H + 9)."""
    delta = 2**6 * 2**4 * 2
    return delta == 2048 and 2 * delta * 101 == 413696 and 2 * delta * 9 == 36864


# 4. Named unshown steps.
@theorem
def j_p_has_a_zero_in_the_family():
    return sorry(
        "IVT: at e_in = E the scaled outer speed gives z^2 = 2K(1 + O(1/R)); moving e_in by +-eps/R "
        "changes z^2/2 - K by -+eps/f, so J_p = s^2 (A/m)(z^2/2-K) + O(s^4) changes sign on a segment in "
        "X-space inside the family, for every large integer R"
    )


@theorem
def j_p_is_lipschitz_with_constant_order_one_in_x():
    return sorry(
        "dXi = O(delta) (r3 section 5), dz = sqrt(R) dV1 = O(R delta), dJ_p = (A/(mR)) z dz = O(delta); "
        "the dependence of J_p on q,u directly is O(delta/R)"
    )


@theorem
def clock_order_is_not_effective_in_note_125():
    return sorry(
        "note 125 states: 'No effective p or R0 is obtained by the descent'.  The diagonal sequence of "
        "section 1 of note 125 takes p to infinity, so p is existential.  Hence no upper bound C(H) <= alpha H + beta "
        "can be read from notes 125, 131, 132"
    )


@theorem
def liouville_and_weil_height_rules_quoted():
    return sorry("|beta| >= exp(-delta h(beta)) for beta != 0 in a field of degree delta; h(a+b), h(ab), h(1/a), h(sqrt a); "
                 "M(P) <= sqrt(d+1) H(P) (Bombieri-Gubler ch.1 / Mahler: quoted, not read)")


@theorem
def square_root_count_in_the_reconstruction():
    return sorry("generators beyond the four entries and F=Q(E,L): |q|, v1, v2, V1, s=R^(-1/2), sqrt(lambda): six")


@theorem
def exponent_chain_summary():
    return (
        a_positive_gap_fails_at_a_large_radius()
        and hence_the_clock_order_is_at_least_two_h_plus_two()
        and planar_exponent_is_more_than_two_h_plus_five()
        and spatial_exponent_is_more_than_two_h_plus_six()
        and small_height_exponents_exceed_h_with_no_grid_argument()
        and slope_sum_is_one_hundred_one()
        and arithmetic_exponent_exceeds_eighteen()
        and exact_constants_for_a_sample_field()
        and j_p_has_a_zero_in_the_family()
        and j_p_is_lipschitz_with_constant_order_one_in_x()
        and clock_order_is_not_effective_in_note_125()
    )
