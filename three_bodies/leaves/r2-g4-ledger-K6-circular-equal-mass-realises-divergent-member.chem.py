"""Checks for the lemma r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.

The leaf asks whether the true turn-to-turn margin of the equal-mass circular-launch family realises a divergent
member of the free-sign class A of m1o-no-summable-shortcut. The answer here has two parts.

Part 1 (any masses, any launch, every trip): at an apocentre turn of the outer body with R >= 8 r, the margin u
lies between 2325/4802 and 345/343 times B/R (B = G m3 (m1 + m2)). So u > 0 at every such turn. No true sequence
of far apocentre turns of one pair is a member of A that reaches u <= 0, and margin and turn radius bound each
other. The realisability gap `a_real_orbit_realises_a_divergent_member` is false in its divergent form.
Part 2 (one launch, four trips): validated signs of d_1..d_4 alternate, so d_n has no fixed sign in the family.

What this program checks:
  * Part 1: every linear and polynomial step, for every case (given/show), from four stated inputs.
    Three inputs are named sorries: the Jacobi split and the tide bound T1 (both from m2-turn-margin-formula,
    sorries there too) and the third-derivative bound of 1/|x| (textbook, hand proof in the md, section 2).
    The fourth, the radial identity R R'' = |Y'|^2 + Y.Y'' at R' = 0, is a hand join (one line of calculus).
  * the exact data of the validated launch, and the signs of d_1..d_4 from the stored ball enclosures;
  * that the ball enclosures of u_n, R_n, r_n at the five turns satisfy R_n >= 8 r_n and the sandwich;
  * finite exact instances of the hand lemmas O (tide telescopes) and M (monotone run has summable radii),
    the exit of the harmonic member of class A at a finite trip, and a member of the coupled class that loses its
    margin slowly with a finite radii sum.

Joins by reading, and joins no program here checks:
  J-val. The ball enclosures are the output of `drive_r.py` over `val_clean.py` (python-flint 0.9.0, 192-bit balls,
         Taylor order 18, step 1/16, Lohner QR), stored below as text and NOT run by chemlean.
  J-eq.  The Jacobi form of the equations of motion (md section 4).
  J-def. The margin u and the turn are those of LEAF_B.md and m2-turn-margin-formula (read). A turn here is an
         apocentre: R' = 0 and R'' <= 0.
  J-turn. At R' = 0, R R'' = |Y'|^2 + Y.Y'' (differentiate R^2 = Y.Y twice). Hand, one line.
No float is used in a claim. Floats appear only in the md, labelled as guesses.
"""

from fractions import Fraction as Q

from chemlean import *

# =========================================================================================================
# Part 1. The turn sandwich, for every case.
# Notation (m2-turn-margin-formula): M_p = m1 + m2, M = M_p + m3, n = m1 m2 / M_p, f = m3 M_p / M,
# alpha = m2 / M_p, beta = m1 / M_p, rho = max(alpha, beta), B = G m3 M_p, w = B / R, x = r / R.
# Exact split at a turn:  u = w - motion + tide,  motion = f h^2 / (2 R^2).
# =========================================================================================================
_u = unknown("u equals E_pair minus E")
_w = unknown("w equals B over R", above=0)
_motion = unknown("f h^2 over 2 R^2")
_tide = unknown("tide")
_push = unknown("P equals f R |a_tide| over 2")
_t1 = unknown("T1 equals G m3 n r^2 over R minus rho r ^3")
_f = unknown("f", above=0)
_k2 = unknown("h^2 over R^2")
_g = unknown("G M over R", above=0)
_ya = unknown("Y dot a_tide")
_ra = unknown("R |a_tide|")
_x = unknown("x equals r over R")
_rho = unknown("rho")
_ab = unknown("alpha beta")
_y = unknown("1 minus rho x")


@theorem
def jacobi_split_of_m2():
    """u = B/R - f h^2/(2R^2) + tide at every turn (formula F). Proved by hand in m2-turn-margin-formula, sec. 1."""
    return sorry("formula F of m2-turn-margin-formula: the Jacobi energy split at R' = 0 (sorry `jacobi_split` there)")


@theorem
def tide_bound_T1_of_m2():
    """|tide| <= T1 = G m3 n r^2 / (R - rho r)^3 = w alpha beta x^2 / (1 - rho x)^3. m2, section 2."""
    return sorry("bound T1 of m2-turn-margin-formula: Taylor remainder of 1/|x|, Hessian norm 2/|x|^3 (`tide_is_small`)")


@theorem
def tide_acceleration_bound():
    """Y'' = -G M Y / R^3 + a_tide with |a_tide| <= 3 G M alpha beta r^2 / (R - rho r)^4.

    So P = f R |a_tide| / 2 <= (3/2) w alpha beta x^2 / (1 - rho x)^4, since f G M = B. Hand proof in the md,
    section 2: the first-order terms cancel as in T1, and the second derivative of x/|x|^3 is at most 6/|x|^4
    (Legendre bound |P_3| <= 1 and the norm of a symmetric trilinear form, textbook)."""
    return sorry("|D^2 (x/|x|^3)| <= 6/|x|^4 (third derivative of 1/|x|, Legendre |P_3| <= 1, symmetric-form norm)")


@theorem
def at_an_apocentre_the_outer_motion_is_at_most_half_the_kepler_term_plus_the_push():
    """J-turn: at R' = 0, R R'' = h^2/R^2 - G M/R + Y.a_tide. R'' <= 0 and |Y.a_tide| <= R |a_tide| give
    h^2/R^2 <= G M/R + R|a_tide|. Times f/2 (with f G M = B): motion <= w/2 + P."""
    with given(_k2 >= 0, _k2 - _g + _ya <= 0, _ya >= -_ra):
        return show(_f * _k2 / 2 <= _f * _g / 2 + _f * _ra / 2)


@theorem
def far_means_one_minus_rho_x_at_least_seven_eighths():
    """x = r/R <= 1/8 and 0 <= rho <= 1."""
    with given(_x >= 0, _x <= 1 / 8, _rho >= 0, _rho <= 1):
        return show(1 - _rho * _x >= 7 / 8)


@theorem
def far_tide_is_at_most_2_over_343_of_w():
    """T1 (1 - rho x)^3 = w alpha beta x^2, alpha beta <= 1/4, x <= 1/8: T1 <= 2 w / 343."""
    with given(_y >= 7 / 8, _x >= 0, _x <= 1 / 8, _ab >= 0, _ab <= 1 / 4, _t1 >= 0, _t1 * _y**3 <= _w * _ab * _x**2):
        return show(_t1 <= 2 * _w / 343)


@theorem
def far_push_is_at_most_24_over_2401_of_w():
    """P (1 - rho x)^4 <= (3/2) w alpha beta x^2, alpha beta <= 1/4, x <= 1/8: P <= 24 w / 2401."""
    with given(
        _y >= 7 / 8, _x >= 0, _x <= 1 / 8, _ab >= 0, _ab <= 1 / 4, _push >= 0, _push * _y**4 <= 3 * _w * _ab * _x**2 / 2
    ):
        return show(_push <= 24 * _w / 2401)


@theorem
def at_every_far_apocentre_the_margin_is_at_least_2325_over_4802_of_B_over_R():
    """Sandwich, lower side: u >= (1/2 - 2/343 - 24/2401) w = 2325 w / 4802 > 0.48 w. No hypothesis on h."""
    inputs = jacobi_split_of_m2() and tide_bound_T1_of_m2() and tide_acceleration_bound()
    with given(
        _u == _w - _motion + _tide,
        _motion <= _w / 2 + _push,
        _push <= 24 * _w / 2401,
        _tide >= -2 * _w / 343,
    ):
        return inputs and show(_u >= 2325 * _w / 4802)


@theorem
def at_every_far_turn_the_margin_is_at_most_345_over_343_of_B_over_R():
    """Sandwich, upper side: motion >= 0 and tide <= 2 w / 343. Holds at every turn, apocentre or not."""
    inputs = jacobi_split_of_m2() and tide_bound_T1_of_m2()
    with given(_u == _w - _motion + _tide, _motion >= 0 * _w, _tide <= 2 * _w / 343):
        return inputs and show(_u <= 345 * _w / 343)


@theorem
def no_far_apocentre_turn_has_a_margin_at_or_below_zero():
    """u >= 2325 w / 4802 and w = B/R > 0 give u > 0. The margin is never used up at a far apocentre."""
    with given(_u >= 2325 * _w / 4802):
        return at_every_far_apocentre_the_margin_is_at_least_2325_over_4802_of_B_over_R() and show(_u > 0)


_e = unknown("e", above=0)
_far = unknown("R", above=0)
_big = unknown("B", above=0)
_cap = unknown("S", above=0)


@theorem
def a_common_margin_bounds_every_far_turn_radius():
    """u >= e at a far turn gives e <= 345 B / (343 R), that is R <= 345 B / (343 e)."""
    with given(_w * _far == _big, _u <= 345 * _w / 343, _u >= _e):
        return at_every_far_turn_the_margin_is_at_most_345_over_343_of_B_over_R() and show(
            _e * _far <= 345 * _big / 343, using=[_e * _far <= 345 * _w * _far / 343]
        )


@theorem
def a_bound_on_far_apocentre_radii_gives_a_common_margin():
    """R <= S at a far apocentre gives u >= 2325 B / (4802 S)."""
    with given(_w * _far == _big, _u >= 2325 * _w / 4802, _far <= _cap):
        return at_every_far_apocentre_the_margin_is_at_least_2325_over_4802_of_B_over_R() and show(
            _u * _cap >= 2325 * _big / 4802, using=[_u * _cap >= _u * _far]
        )


# =========================================================================================================
# Part 1, consequences for the class A of m1o-no-summable-shortcut (exact finite instances).
# =========================================================================================================
G = Q(1)
M1 = M2 = M3 = Q(1, 2)
MP = M1 + M2
MTOT = MP + M3
NRED = M1 * M2 / MP  # reduced mass of the pair
FRED = M3 * MP / MTOT  # reduced mass of the outer motion
B_K = G * M3 * MP  # B = G m3 M_p = 1/2
K_LO, K_HI = Q(2325, 4802), Q(345, 343)


@theorem
def the_sandwich_constants_are_what_the_md_says():
    """1/2 - 2/343 - 24/2401 = 2325/4802 and 1 + 2/343 = 345/343; 2325/4802 > 48/100."""
    return Q(1, 2) - Q(2, 343) - Q(24, 2401) == K_LO and 1 + Q(2, 343) == K_HI and K_LO > Q(48, 100)


@theorem
def the_harmonic_member_of_class_A_reaches_a_negative_margin_at_trip_276():
    """Shortcut, section 2: R_n^3 = n + n0, d_n = -C / R_n^3. Take n0 = 874 (R_0 = 9.56), C = 1/8 (= B alpha beta r^2
    at r = 1, the size of T1 here) and u_0 = the launch margin of the instance below. Exact: u_276 < 0 <= u_275.
    Every true far apocentre has u > 0 (theorem above), so no true sequence of far apocentres is this member.
    It already leaves the sandwich at trip 70: u_70^3 R_70^3 < (2325 B / 4802)^3 there, first time."""
    c, n0 = Q(1, 8), 874
    u0 = Q(1, 4) * 1 / 2 - G * M1 * M2 + Q(139937, 878592)  # E_pair(launch) - E0, see U0 below
    us = [u0]
    for n in range(300):
        us.append(us[-1] - c / (n + n0))
    first_neg = next(n for n, u in enumerate(us) if u < 0)
    first_out = next(n for n, u in enumerate(us) if u**3 * (n + n0) < (K_LO * B_K) ** 3)
    return first_neg == 276 and first_out == 70 and us[275] >= 0


@theorem
def a_coupled_member_can_lose_its_margin_slowly_with_a_finite_radii_sum():
    """The coupled class still contains a slow loss: u_{n+1} = u_n - kappa u_n^3, R_n = (3/4) B / u_n. Then u_n
    sits inside the sandwich (u_n = (3/4) B / R_n), |d_n| = kappa (3B/4)^3 / R_n^3 <= C R_n^-3 for C >= kappa (3B/4)^3,
    u_n decreases and stays positive, and sum_{n<N} R_n^-3 = (u_0 - u_N) / (kappa (3B/4)^3) exactly: finite.
    So in the coupled class the radii sum is not what decides the margin; the radius bound is."""
    kappa, u0 = Q(3), Q(1, 30)
    lam = (Q(3, 4) * B_K) ** 3
    us = [u0]
    for _ in range(6):
        us.append(us[-1] - kappa * us[-1] ** 3)
    radii = [Q(3, 4) * B_K / u for u in us]
    inside = all(K_LO * B_K / R <= u <= K_HI * B_K / R for u, R in zip(us, radii))
    falling = all(0 < us[i + 1] < us[i] for i in range(len(us) - 1))
    rsum = sum(1 / R**3 for R in radii[:-1])
    return inside and falling and rsum == (us[0] - us[-1]) / (kappa * lam)


# =========================================================================================================
# Part 2. The validated instance. Equal masses 1/2, G = 1, planar, Jacobi coordinates:
#   q = x2 - x1, Y = x3 - (m1 x1 + m2 x2)/(m1 + m2).  Launch: inner circle, third body outward.
# =========================================================================================================
Q0, QD0 = (Q(1), Q(0)), (Q(0), Q(1))
Y0, YD0 = (Q(6), Q(0)), (Q(1, 8), Q(17, 32))


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


EXACT_E0 = (
    NRED * dot(QD0, QD0) / 2
    - G * M1 * M2 / 1
    + FRED * dot(YD0, YD0) / 2
    - G * M3 * (M1 / Q(13, 2) + M2 / Q(11, 2))
)  # |q| = 1, |D1| = 13/2, |D2| = 11/2: all three distances are rational, so E0 is rational.
E_PAIR_0 = NRED * dot(QD0, QD0) / 2 - G * M1 * M2 / 1
U0 = E_PAIR_0 - EXACT_E0

# Enclosures at the apocentres n = 0..4 from the ball run, as (mid, rad). Radii rounded up by 1 percent.
# u_n: the margin on the bracket [t_n, t_n + 2^-10]; R_n = |Y| and r_n = |q| on that bracket.
_UP = Q(101, 100)
BALLS = [
    (Q("0.0336884"), Q("4.03e-8") * _UP),
    (Q("0.0336879"), Q("6.21e-8") * _UP),
    (Q("0.0336907"), Q("4.41e-8") * _UP),
    (Q("0.0336899"), Q("6.51e-8") * _UP),
    (Q("0.0336933"), Q("5.32e-8") * _UP),
]
R_BALLS = [
    (Q("9.560"), Q("1.52e-4") * _UP),
    (Q("9.560"), Q("1.47e-4") * _UP),
    (Q("9.560"), Q("1.62e-4") * _UP),
    (Q("9.560"), Q("1.55e-4") * _UP),
    (Q("9.560"), Q("1.69e-4") * _UP),
]
r_BALLS = [
    (Q("0.992"), Q("5.35e-4") * _UP),
    (Q("1.002"), Q("6.39e-4") * _UP),
    (Q("0.992"), Q("5.26e-4") * _UP),
    (Q("1.002"), Q("4.13e-4") * _UP),
    (Q("0.992"), Q("4.64e-4") * _UP),
]


def d_interval(n):
    """Enclosure of d_n = u_n - u_{n-1}, n = 1..4: difference of the two balls."""
    (m1, r1), (m0, r0) = BALLS[n], BALLS[n - 1]
    return (m1 - m0 - r1 - r0, m1 - m0 + r1 + r0)


def sign_of(interval):
    lo, hi = interval
    if hi < 0:
        return -1
    if lo > 0:
        return 1
    return 0


@theorem
def the_start_is_exact_rational_data_on_a_circular_inner_binary():
    """q = (1,0), q' = (0,1): |q'|^2 = G (m1 + m2) / |q| and q.q' = 0, so the inner orbit is exactly circular.
    The third body is at Y = (6,0), moving outward (Y.Y' = 3/4 > 0)."""
    return dot(QD0, QD0) == G * MP / 1 and dot(Q0, QD0) == 0 and dot(Y0, YD0) == Q(3, 4) > 0


@theorem
def the_total_energy_is_exactly_negative_and_matches_the_ball_value():
    """E0 is rational. It agrees with the 57-digit ball -0.15927415683275058275... printed by the run to 1e-55."""
    printed = Q("-0.159274156832750582750582750582750582750582750582750582751")
    return EXACT_E0 < 0 and abs(EXACT_E0 - printed) < Q(1, 10**55)


@theorem
def the_margin_at_launch_is_positive_and_the_tide_bound_T1_holds_exactly_there():
    """u = G m3 (m1/d1 + m2/d2) - (f/2)|Y'|^2 at the launch (energy split, exactly), and |tau| <= T1 at R = 6, r = 1."""
    pot = G * M3 * (M1 / Q(13, 2) + M2 / Q(11, 2))
    split = pot - FRED * dot(YD0, YD0) / 2
    tau = pot - G * M3 * MP / 6
    t1 = G * M3 * NRED * 1 / (Q(6) - Q(1, 2)) ** 3
    return U0 > 0 and split == U0 and abs(tau) <= t1


@theorem
def the_ball_arithmetic_run_is_sound():
    """J-val. The enclosures come from val_clean.py and drive_r.py (stored below), run in python-flint."""
    return sorry("J-val: soundness of the stored validated Taylor/Lohner program and of arb; not re-run by chemlean")


@theorem
def the_five_enclosures_fix_the_signs_of_d_1_to_d_4():
    """Interval difference of balls. d_1 < 0, d_2 > 0, d_3 < 0, d_4 > 0."""
    return the_ball_arithmetic_run_is_sound() and [sign_of(d_interval(n)) for n in (1, 2, 3, 4)] == [-1, 1, -1, 1]


@theorem
def one_validated_launch_refutes_a_fixed_sign_in_the_family():
    """Form (i) of the task says d_n has a fixed sign. Here consecutive d_n differ, for this launch."""
    s = [sign_of(d_interval(n)) for n in (1, 2, 3, 4)]
    return the_five_enclosures_fix_the_signs_of_d_1_to_d_4() and s[0] != 0 and all(s[i] != s[i + 1] for i in range(3))


@theorem
def the_validated_turns_are_far_and_inside_the_sandwich():
    """At each of the five turns: R_n >= 8 r_n (ball bounds), and the ball of u_n lies inside
    [2325 B / (4802 R), 345 B / (343 R)] for every R in the ball of R_n. A consistency check of Part 1 on real data."""
    ok = the_ball_arithmetic_run_is_sound()
    for (um, ur), (Rm, Rr), (rm, rr) in zip(BALLS, R_BALLS, r_BALLS):
        far = Rm - Rr >= 8 * (rm + rr)
        low = um - ur >= K_LO * B_K / (Rm - Rr)
        high = um + ur <= K_HI * B_K / (Rm + Rr)
        ok = ok and far and low and high
    return ok


@theorem
def the_oscillation_is_larger_than_the_net_change_on_the_window():
    """Sum of lower bounds of |d_n| exceeds the upper bound of |u_4 - u_0|."""
    lows = [min(abs(d_interval(n)[0]), abs(d_interval(n)[1])) for n in (1, 2, 3, 4)]
    net_hi = abs(BALLS[4][0] - BALLS[0][0]) + BALLS[4][1] + BALLS[0][1]
    return the_ball_arithmetic_run_is_sound() and sum(lows) > net_hi


# =========================================================================================================
# Hand lemmas O and M (md section 6): exact finite instances.
# =========================================================================================================
def monotone_closure(u0, c, steps):
    """Closure R = 1/u (formula F with the tide and the h^2 term dropped). d_n = -c u_n^3 = -c R_n^-3."""
    us = [Q(u0)]
    for _ in range(steps):
        us.append(us[-1] - Q(c) * us[-1] ** 3)
    return us


@theorem
def a_monotone_run_with_the_floor_c_R_minus_3_has_exactly_telescoping_radii_sum():
    """Lemma M instance: sum_{n<N} R_n^-3 = sum u_n^3 = (u_0 - u_N)/c exactly, below u_0/c."""
    for u0, c in ((Q(1, 20), Q(1)), (Q(1, 30), Q(1, 2)), (Q(1, 4), Q(3))):
        us = monotone_closure(u0, c, 6)
        total = sum(u**3 for u in us[:-1])
        if total != (us[0] - us[-1]) / c or total >= us[0] / c:
            return False
    return True


@theorem
def the_oscillating_part_telescopes_in_the_exact_turn_formula():
    """Lemma O instance: u_n = L_n + tau_n gives sum_{n<N} d_n = L_N - L_0 + tau_N - tau_0 (random exact data)."""
    import random

    rnd = random.Random(7)
    Ls = [Q(rnd.randint(1, 10**6), 10**8) for _ in range(40)]
    ts = [Q(rnd.randint(-(10**4), 10**4), 10**9) for _ in range(40)]
    us = [a + b for a, b in zip(Ls, ts)]
    return all(sum(us[n + 1] - us[n] for n in range(N)) == Ls[N] - Ls[0] + ts[N] - ts[0] for N in range(1, 40))


# =========================================================================================================
# What is open. One precise statement.
# =========================================================================================================
@theorem
def the_far_apocentre_radii_of_one_orbit_stay_bounded():
    """By Part 1, a common margin at far apocentres is EQUIVALENT to sup_n R_n < infinity over them. So the
    corrected K6 core is: for a launch of the equal-mass circular-launch family (same pair, every turn far),
    sup_n R_n < infinity. That is: the orbit is not of type O and has no last outward leg (LEAF_B nodes O, R).
    No sign or summability property of d_n is needed or enough for it."""
    return sorry("sup_n R_n < infinity over the far apocentres of one launch of the family, for all n (nodes R and O)")


@theorem
def the_margin_of_the_family_is_kept_iff_its_radii_are_bounded():
    """Corrected K6, as a reduction: the common margin (K, M1) for this family follows from the open radius bound,
    through the sandwich. Rests on the open sorry above and on the textbook inputs of Part 1."""
    return the_far_apocentre_radii_of_one_orbit_stay_bounded() and a_bound_on_far_apocentre_radii_gives_a_common_margin()


VALIDATED_INTEGRATOR_SOURCE = r'''
"""Validated Taylor/Lohner integrator for the planar Jacobi three-body system, masses 1/2,1/2,1/2.
Everything is arb ball arithmetic (python-flint). Used to certify trip-margin changes."""
import sys, time
import numpy as np
from flint import arb, arb_series, arb_mat, ctx, fmpq
ctx.prec = 192
NV = 8
HALF = arb(1) / 2
# masses: m1=m2=m3=1/2, Mp=1, alpha=m2/Mp=1/2, beta=m1/Mp=1/2, G=1
M1 = M2 = M3 = HALF
MP = arb(1)
FAC = 1 + M3 / MP   # 3/2

class DS:
    __slots__ = ("v", "t")
    def __init__(self, v, t=None):
        self.v = v; self.t = t
    def __add__(a, b):
        t = None
        if a.t is not None or b.t is not None:
            n = NV
            t = [ (a.t[j] if a.t is not None else 0) + (b.t[j] if b.t is not None else 0) for j in range(n)]
        return DS(a.v + b.v, t)
    def __sub__(a, b):
        t = None
        if a.t is not None or b.t is not None:
            t = [ (a.t[j] if a.t is not None else 0) - (b.t[j] if b.t is not None else 0) for j in range(NV)]
        return DS(a.v - b.v, t)
    def sc(a, c):
        return DS(a.v * c, None if a.t is None else [x * c for x in a.t])
    def __mul__(a, b):
        v = a.v * b.v
        if a.t is None and b.t is None:
            return DS(v, None)
        t = []
        for j in range(NV):
            s = None
            if a.t is not None:
                s = a.t[j] * b.v
            if b.t is not None:
                u = a.v * b.t[j]
                s = u if s is None else s + u
            t.append(s)
        return DS(v, t)

def pow_m32(s):
    r = s.v.rsqrt()
    w = r * r * r          # s^{-3/2}
    if s.t is None:
        return DS(w, None)
    f = w * s.v.inv()      # s^{-5/2}
    c = arb(-3) / 2
    return DS(w, [ (f * x) * c for x in s.t ])

def rhs_series(x):
    q0, q1, Y0, Y1, p0, p1, P0, P1 = x   # p = q', P = Y'
    r2 = q0 * q0 + q1 * q1
    w = pow_m32(r2)
    D10 = Y0 + q0.sc(HALF); D11 = Y1 + q1.sc(HALF)
    D20 = Y0 - q0.sc(HALF); D21 = Y1 - q1.sc(HALF)
    w1 = pow_m32(D10 * D10 + D11 * D11)
    w2 = pow_m32(D20 * D20 + D21 * D21)
    # aq = -Mp q w + m3 (D2 w2 - D1 w1)
    aq0 = (q0 * w).sc(-MP) + (D20 * w2 - D10 * w1).sc(M3)
    aq1 = (q1 * w).sc(-MP) + (D21 * w2 - D11 * w1).sc(M3)
    # aY = -(1+m3/Mp)(m1 D1 w1 + m2 D2 w2)
    aY0 = (D10 * w1).sc(M1) + (D20 * w2).sc(M2)
    aY1 = (D11 * w1).sc(M1) + (D21 * w2).sc(M2)
    aY0 = aY0.sc(-FAC); aY1 = aY1.sc(-FAC)
    return [p0, p1, P0, P1, aq0, aq1, aY0, aY1]

def taylor_pass(x0, order, duals):
    cur = []
    for i in range(NV):
        ctx.cap = 2
        v = arb_series([x0[i]])
        t = None
        if duals:
            t = [arb_series([1 if k == i else 0]) for k in range(NV)]
        cur.append(DS(v, t))
    for it in range(1, order + 1):
        ctx.cap = it + 1
        f = rhs_series(cur)
        new = []
        for i in range(NV):
            v = arb_series([x0[i]]) + f[i].v.integral()
            t = None
            if duals:
                t = [arb_series([1 if k == i else 0]) + f[i].t[k].integral() for k in range(NV)]
            new.append(DS(v, t))
        cur = new
    def co(s):
        c = s.coeffs()
        return list(c) + [arb(0)] * (order + 1 - len(c))
    X = [[None] * NV for _ in range(order + 1)]
    T = [ [[None] * NV for _ in range(NV)] for _ in range(order + 1)] if duals else None
    for i in range(NV):
        c = co(cur[i].v)
        for j in range(order + 1): X[j][i] = c[j]
        if duals:
            for k in range(NV):
                c = co(cur[i].t[k])
                for j in range(order + 1): T[j][i][k] = c[j]
    return X, T

def rhs_num(x):
    ctx.cap = 1
    out = rhs_series([DS(arb_series([xi]), None) for xi in x])
    return [o.v.coeffs()[0] if o.v.length() > 0 else arb(0) for o in out]

def energy_total(x):
    q0, q1, Y0, Y1, p0, p1, P0, P1 = x
    n = M1 * M2 / MP; f = M3 * MP / (MP + M3)
    r = (q0 * q0 + q1 * q1).sqrt()
    d1 = ((Y0 + q0 * HALF) ** 2 + (Y1 + q1 * HALF) ** 2).sqrt()
    d2 = ((Y0 - q0 * HALF) ** 2 + (Y1 - q1 * HALF) ** 2).sqrt()
    return n * (p0 * p0 + p1 * p1) / 2 - M1 * M2 / r + f * (P0 * P0 + P1 * P1) / 2 - M3 * (M1 / d1 + M2 / d2)

def energy_pair(x):
    q0, q1, Y0, Y1, p0, p1, P0, P1 = x
    n = M1 * M2 / MP
    r = (q0 * q0 + q1 * q1).sqrt()
    return n * (p0 * p0 + p1 * p1) / 2 - M1 * M2 / r

def pair_rate(x):
    # d E_pair / dt = n p . tide,  tide = m3 (D2 w2 - D1 w1)
    q0, q1, Y0, Y1, p0, p1, P0, P1 = x
    n = M1 * M2 / MP
    D10 = Y0 + q0 * HALF; D11 = Y1 + q1 * HALF; D20 = Y0 - q0 * HALF; D21 = Y1 - q1 * HALF
    s1 = D10 * D10 + D11 * D11; s2 = D20 * D20 + D21 * D21
    w1 = 1 / (s1 * s1.sqrt()); w2 = 1 / (s2 * s2.sqrt())
    return n * M3 * (p0 * (D20 * w2 - D10 * w1) + p1 * (D21 * w2 - D11 * w1))

def gR(x):   # Y . Y'
    return x[2] * x[6] + x[3] * x[7]

def dgR(x):  # d/dt (Y.Y') = |Y'|^2 + Y.Y''
    a = rhs_num(x)
    return x[6] * x[6] + x[7] * x[7] + x[2] * a[6] + x[3] * a[7]

def poly_eval(coefs, s, hi):
    """sum_{j<=hi} coefs[j][i] s^j for s an arb ball; returns list"""
    out = []
    for i in range(NV):
        acc = arb(0)
        for j in range(hi, -1, -1):
            acc = acc * s + coefs[j][i]
        out.append(acc)
    return out

def matvec(Mt, v):
    return [sum((Mt[i][k] * v[k] for k in range(NV)), arb(0)) for i in range(NV)]

class Lohner:
    def __init__(self, x0, K=24, hmax=fmpq(3, 4)):
        self.K = K; self.hmax = hmax
        self.xc = [arb(c) for c in x0]
        self.A = arb_mat(NV, NV, [1 if i == j else 0 for i in range(NV) for j in range(NV)])
        self.r = [arb(0)] * NV
        self.t = fmpq(0)
        self.eta = arb(2) ** -80
        self.nsteps = 0
    def hullbox(self):
        Ar = self.A * arb_mat(NV, 1, self.r)
        return [self.xc[i] + Ar[i, 0] for i in range(NV)]
    def enclose_interval(self, h):
        """validated enclosure B of x(s), s in [0,h], from the current set (hull). Also returns pieces."""
        K = self.K
        H0 = self.hullbox()
        Xh, Th = taylor_pass(H0, K, True)
        harb = arb(h.p) / arb(h.q)
        sball = arb(0).union(harb)
        P = poly_eval(Xh, sball, K)
        etas = [arb(2) ** -150] * NV
        for attempt in range(12):
            B = [P[i] + arb(0).union(etas[i]) + arb(0).union(-etas[i]) for i in range(NV)]
            XB, _ = taylor_pass(B, K + 1, False)
            pw = sball ** (K + 1)
            Bn = [P[i] + pw * XB[K + 1][i] for i in range(NV)]
            if all(B[i].contains(Bn[i]) for i in range(NV)):
                return H0, Xh, Th, B, Bn
            etas = [ (2 * (pw * XB[K + 1][i]).abs_upper()) + arb(2) ** -150 for i in range(NV)]
        raise RuntimeError("no a priori enclosure")
    def step(self, h):
        K = self.K
        H0, Xh, Th, B, Bn = self.enclose_interval(h)
        harb = arb(h.p) / arb(h.q)
        XB, TB = taylor_pass(B, K + 1, True)
        hp = harb ** (K + 1)
        Z = [hp * XB[K + 1][i] for i in range(NV)]
        # a priori enclosure W of V over [0,h]
        sball = arb(0).union(harb)
        PV = [[None] * NV for _ in range(NV)]
        for i in range(NV):
            for k in range(NV):
                acc = arb(0)
                for j in range(K, -1, -1):
                    acc = acc * sball + Th[j][i][k]
                PV[i][k] = acc
        JB = arb_mat(NV, NV, [TB[K + 1][i][k] for i in range(NV) for k in range(NV)])
        pw = sball ** (K + 1)
        eps = arb(2) ** -100
        for attempt in range(40):
            W = arb_mat(NV, NV, [PV[i][k] + arb(0).union(eps) + arb(0).union(-eps) for i in range(NV) for k in range(NV)])
            Wn = arb_mat(NV, NV, [PV[i][k] for i in range(NV) for k in range(NV)]) + (JB * W) * pw
            ok = True
            for i in range(NV):
                for k in range(NV):
                    if not W[i, k].contains(Wn[i, k]): ok = False; break
                if not ok: break
            if ok: break
            eps = eps * 8
        else:
            raise RuntimeError("no V enclosure")
        # center step
        Xc, _ = taylor_pass(self.xc, K, False)
        xs = [arb(0)] * NV
        for i in range(NV):
            acc = arb(0)
            for j in range(K, -1, -1):
                acc = acc * harb + Xc[j][i]
            xs[i] = acc
        # flow jacobian over hull
        Jl = [[None] * NV for _ in range(NV)]
        for i in range(NV):
            for k in range(NV):
                acc = arb(0)
                for j in range(K, -1, -1):
                    acc = acc * harb + Th[j][i][k]
                Jl[i][k] = acc
        Jflow = arb_mat(NV, NV, [Jl[i][k] for i in range(NV) for k in range(NV)]) + (JB * W) * hp
        # new centre and error
        xcn = [arb(xs[i].mid()) for i in range(NV)]
        e0 = [xs[i] - xcn[i] + Z[i] for i in range(NV)]
        Jm = arb_mat(NV, NV, [arb(Jflow[i, k].mid()) for i in range(NV) for k in range(NV)])
        Jerr = Jflow - Jm
        Ar = self.A * arb_mat(NV, 1, self.r)
        # Lohner QR on midpoint of Jm*A
        Mball = Jm * self.A
        Mf = np.array([[float(Mball[i, k].mid()) for k in range(NV)] for i in range(NV)])
        # no column pivoting: pivoting made the boxes grow like e^(0.9 t)
        perm = np.arange(NV)
        Q, Rr = np.linalg.qr(Mf[:, perm])
        Qa = arb_mat(NV, NV, [arb(float(Q[i, k])) for i in range(NV) for k in range(NV)])
        Qinv = Qa.inv()
        # new r: Qinv * (Mball * r + Jerr*(A r) + e0)
        S = Qinv * Mball
        rn = S * arb_mat(NV, 1, self.r) + Qinv * (Jerr * Ar + arb_mat(NV, 1, e0))
        self.xc = xcn; self.A = Qa; self.r = [rn[i, 0] for i in range(NV)]
        self.t = self.t + h
        self.nsteps += 1
    def advance_to(self, T):
        T = fmpq(T)
        while self.t < T:
            h = min(self.hmax, T - self.t)
            self.step(h)
'''

DRIVER_SOURCE = r'''
import sys, time, json
from val_clean import *
vt_n, vt_d = int(sys.argv[1]), int(sys.argv[2])     # tangential speed vt = vt_n/vt_d
vr_n, vr_d = int(sys.argv[3]), int(sys.argv[4])
turns = [float(x) for x in sys.argv[5].split(',')]
K = 18; H = fmpq(1, 16)
x0 = [arb(1), arb(0), arb(6), arb(0), arb(0), arb(1), arb(vr_n) / vr_d, arb(vt_n) / vt_d]
E0 = energy_total(x0)
print('E0', E0, flush=True)
L = Lohner(x0, K=K, hmax=H)
res = []
t0 = time.time()
ev = fmpq(1, 2048)   # half-width of bracket: 2^-11
for n, tf in enumerate(turns):
    t1 = fmpq(int(tf * 4096) - 2, 4096)      # about tf - 2^-11
    h_ev = fmpq(4, 4096)                     # bracket length 2^-10
    L.advance_to(t1)
    H1 = L.hullbox()
    g1 = gR(H1)
    Bev = L.enclose_interval(h_ev)[3]
    dg = dgR(Bev)
    u = energy_pair(H1) + arb(0).union(arb(h_ev.p) / arb(h_ev.q)) * pair_rate(Bev) - E0
    Rb = (Bev[2] * Bev[2] + Bev[3] * Bev[3]).sqrt()
    L.advance_to(t1 + h_ev)
    H2 = L.hullbox()
    g2 = gR(H2)
    dE = energy_total(H2) - E0
    ok = (g1 > 0) and (g2 < 0) and (dg < 0)
    print(json.dumps(dict(turn=n, t1=float(t1), width=float(h_ev), g1=str(g1), g2=str(g2), dg=str(dg),
        bracket_ok=bool(ok), u=u.str(30), R=Rb.str(15), r=((Bev[0]*Bev[0]+Bev[1]*Bev[1]).sqrt()).str(15), rmax=float(((Bev[0]*Bev[0]+Bev[1]*Bev[1]).sqrt()).upper()), Rmin=float(Rb.lower()), Rmax=float(Rb.upper()), ulo=float(u.lower()), uhi=float(u.upper()), dE=dE.str(5), maxrad='%.2e' % max(float(h.rad()) for h in H2),
        steps=L.nsteps, cpu=round(time.time() - t0))), flush=True)
    res.append(u)
for n in range(1, len(res)):
    d = res[n] - res[n - 1]
    print('d_%d =' % n, d.str(10), 'sign', ('NEG' if d.upper() < 0 else 'POS' if d.lower() > 0 else 'UNDECIDED'), flush=True)
'''
