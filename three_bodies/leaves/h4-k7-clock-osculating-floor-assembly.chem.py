"""Scalar and algebraic checks for h4-k7-clock-osculating-floor-assembly (see the .md beside it).

The proof is in the markdown. This program checks the exact constants and the real-number
algebra of the assembly: the two clocks' forcing bound, clock error, time bound and minimum;
the exhaustiveness of the two spin cases; the note-95 anchor conversion (theta = 157 a lam
= 2512 g a^4 / R^3, the axis floor, the energy floor for every theta >= 0, the cubic bound
theta <= C0 p^3); eps' = u.T; the 19.9 drift with K3; the three-case inner-floor assembly;
and the rho B and I consequences.

The two clock lemmas C1 and C2 are the reduction of this leaf: each is a `sorry` naming its
statement, and nothing else is left open. The analytic steps (the lifted-angle derivative
bound, Wronskian/Duhamel, the polar-angle existence, the fundamental theorem of calculus)
are hand proofs in the markdown; chemlean has no derivative or integral of a function, so the
program cannot carry them. There is no float and no measurement anywhere.

Joins made only by reading (stated precisely in the markdown): J1 (the bootstrap on [0,7],
from h4-k7-clock-direct-first-exit), J2 (h12 (i), (ii) and note 89 (1)), and J3
(foundational calculus). No note, paper or sibling leaf is imported as a premise.
"""

from chemlean import *

C204 = exact("204/100")
PI_HI = exact("31416/10000")
LAM_MAX = exact("1/1000")
F392 = exact("392/10")
T653 = exact("653/100")
T681 = exact("681/100")
S1008 = exact("1008/1000")


# --------------------------------------------------------------- 0. exact constants
# The two-clock numbers: the forcing constant, the clock error, the two time bounds, and
# the two Greek constants (2512, 5024, 321536) of the anchor conversion.

assert 15 * C204 + C204**3 < F392, "15*2.04 + 2.04^3 = 39.089664 < 39.2"
assert 4 * F392 == exact("1568/10") and 4 * F392 <= 157, "4*39.2 = 156.8 <= 157"
assert 2 * PI_HI * (1 + F392 * LAM_MAX) < T653, "2*3.1416*(1 + 39.2/1000) < 6.53"
assert T653 < T681 and T681 < 7, "6.53 < 6.81 < 7"
assert 157 * 16 == 2512 and 2 * 157 * 16 == 5024 and 8 * 2512 * 16 == 321536
assert exact("2016/1000") * 7 == exact("14112/1000") and exact("14112/1000") < 15, "14.112 < 15"
assert exact("400/197") < C204, "2/.985 < 2.04"
assert exact("200/197") < S1008 * S1008, "1/.985 < 1.008^2"


# --------------------------------------------------------------- 1. the forcing bound

@theorem
def forcing_bound_upper():
    """J1: |1 - rho| <= 15 lam, 0 < r <= 2.04, |B| <= lam r^2 give f = (1-rho) r + r B <= 39.2 lam."""
    flam, rho, fr, Bf = (unknown(n) for n in ("flam", "rho", "fr", "Bf"))
    with given(flam >= 0, 1 - rho <= 15 * flam, rho - 1 <= 15 * flam, fr > 0, fr <= C204,
               Bf <= flam * fr**2, -Bf <= flam * fr**2):
        f = (1 - rho) * fr + fr * Bf
        return show(f <= F392 * flam,
                    using=[(15 * flam - (1 - rho)) * fr, (C204 - fr) * 15 * flam,
                           fr * (flam * fr**2 - Bf),
                           flam * (C204 - fr) * (C204**2 + C204 * fr + fr**2)])


@theorem
def forcing_bound_lower():
    """The same hypotheses give f >= -39.2 lam."""
    flam, rho, fr, Bf = (unknown(n) for n in ("flam", "rho", "fr", "Bf"))
    with given(flam >= 0, 1 - rho <= 15 * flam, rho - 1 <= 15 * flam, fr > 0, fr <= C204,
               Bf <= flam * fr**2, -Bf <= flam * fr**2):
        f = (1 - rho) * fr + fr * Bf
        return show(-f <= F392 * flam,
                    using=[(15 * flam - (rho - 1)) * fr, (C204 - fr) * 15 * flam,
                           fr * (flam * fr**2 + Bf),
                           flam * (C204 - fr) * (C204**2 + C204 * fr + fr**2)])


# --------------------------------------------------------------- 2. clock error and time bounds

@theorem
def error_of_clock_solution_is_at_most_157_lambda():
    """|delta| <= 39.2 lam * int_0^tau |sin| <= 39.2 lam * 4 = 156.8 lam <= 157 lam."""
    elam, Eerr = unknown("elam"), unknown("Eerr")
    with given(elam >= 0, Eerr >= 0, Eerr <= 4 * F392 * elam):
        return show(Eerr <= 157 * elam, using=[157 * elam - Eerr])


@theorem
def total_time_of_one_turn_is_below_6_53():
    """0 <= lam <= 1/1000 and pi < 3.1416 give 2 pi (1 + 39.2 lam) < 6.53."""
    tlam, tpi = unknown("tlam"), unknown("tpi")
    with given(tlam >= 0, tlam <= LAM_MAX, tpi > 0, tpi < PI_HI):
        return show(2 * tpi * (1 + F392 * tlam) < T653, using=[PI_HI - tpi])


@theorem
def clock_one_time_is_below_6_81():
    """C1's turn bound: (2 pi + .116)/.94 < 6.81, with pi < 3.1416 and 29 lam <= .029."""
    tpi = unknown("tpi")
    with given(tpi > 0, tpi < PI_HI):
        return show((2 * tpi + exact("116/1000")) / exact("94/100") < T681,
                    using=[PI_HI - tpi])


@theorem
def minimum_of_the_gap_within_one_turn():
    """r* = k* + delta* with k* = 1 - e0 and delta* <= 157 lam give r* <= 1 - e0 + 157 lam."""
    rstar, kstar, dstar, me0, mlam = (unknown(n) for n in ("rstar", "kstar", "dstar", "me0", "mlam"))
    with given(rstar == kstar + dstar, kstar == 1 - me0, dstar <= 157 * mlam):
        return show(rstar <= 1 - me0 + 157 * mlam)


@theorem
def hit_test_contrapositive_axis_units():
    """If every gap stays >= d then the pair gap at t_m is >= d, and it is <= 1 - e0 + 157 lam."""
    dhit, crstar, ce0, clam = (unknown(n) for n in ("dhit", "crstar", "ce0", "clam"))
    with given(dhit > 0, crstar >= dhit, crstar <= 1 - ce0 + 157 * clam):
        return show(dhit <= 1 - ce0 + 157 * clam)


# --------------------------------------------------------------- 3. the two spin cases

s2 = unknown("s2")


@theorem
def the_two_spin_cases_cover_every_state():
    """sigma^2 = |s0|^2 / a0^2 is either <= 1/2 (small spin, C1) or > 1/2 (bounded below, C2)."""
    if s2 <= exact("1/2"):
        return show(s2 <= exact("1/2"))
    return show(s2 > exact("1/2"))


# The two clock lemmas C1 and C2 are the reduction of this leaf. Their statements are exact;
# their analytic arguments (note 89 sections 3 and 4) are hand proofs in the markdown.

@theorem
def clock_one_lifted_eccentricity_angle():
    """C1: the lifted eccentricity-vector angle clock (note 89 section 3). Under J1 (bootstrap on
    [0,7]) and small spin (sigma^2 <= 1/2) there is t_m in [0, 681/100] with
    r(t_m) <= 1 - e0 + 157 lam, e0 = sqrt(1 - |s(0)|^2)."""
    return sorry("C1: note 89 section 3, the lifted eccentricity-vector angle clock (hand proof)")


@theorem
def clock_two_forced_binet():
    """C2: the forced Binet/angular clock (note 89 section 4). Under J1 and spin bounded below
    (sigma^2 > 1/2) there is t_m in [0, 653/100] with r(t_m) <= 1 - e0 + 157 lam."""
    return sorry("C2: note 89 section 4, the forced Binet/angular clock (hand proof)")


@theorem
def hit_test_from_the_two_clocks():
    """C1 (small spin) and C2 (bounded below) each give r_m <= 1 - e0 + 157 lam and t_m < 7.
    The two cases are exhaustive (section 1), so (3*) holds: r_m <= 1 - e0 + 157 lam and t_m < 7."""
    rmin, e0, lam, tm = (unknown(n) for n in ("rmin", "e0", "lam", "tm"))
    bound = rmin <= 1 - e0 + 157 * lam
    exit_time = tm < 7
    with given(lam >= 0, e0 >= 0, e0 <= 1, tm >= 0):
        if s2 <= exact("1/2"):
            with given(rmin <= 1 - e0 + 157 * lam, tm <= T681):
                return show(bound) and show(exit_time, using=[T681 - tm])
        with given(rmin <= 1 - e0 + 157 * lam, tm <= T653):
            return show(bound) and show(exit_time, using=[T653 - tm])


# --------------------------------------------------------------- 4. the note-95 anchor conversion

a = unknown("a")
w = unknown("w")
r0 = unknown("r0")
usq = unknown("usq")
x = unknown("x")
p = unknown("p")
c1 = unknown("c1")
C1 = unknown("C1")
R = unknown("R")
g = unknown("g")
lam = unknown("lam")
D = unknown("D")
Rax = unknown("Rax")
rax0 = unknown("rax0")
usqax = unknown("usqax")
s2n = unknown("s2n")
s2ax = unknown("s2ax")
rmax = unknown("rmax")
rm = unknown("rm")
e0 = unknown("e0")
e = unknown("e")
th = unknown("th")

_EX = [a == 1, w == exact("1/2"), r0 == 1, usq == 1, x == 0, p == exact("1/4"), c1 == 1, C1 == 1,
       R == 100, g == 1, lam == exact("1/62500"), D == 50, Rax == 100, rax0 == 1, usqax == 1,
       s2n == 1, s2ax == 1, rmax == 1, rm == 1, e0 == 0, e == 0, th == exact("157/62500")]


@theorem
def the_axis_is_at_least_one_half():
    """eps = |u|^2/2 - 1/r with r0 >= 1 and eps < 0 give w = -eps <= 1, so a = 1/(2w) >= 1/2."""
    with given(a > 0, w > 0, 2 * a * w == 1, r0 >= 1, usq >= 0, w * r0 + usq * r0 / 2 == 1,
               example=_EX):
        return show(a >= exact("1/2"), using=[w * (r0 - 1), a * (1 - w)])


@theorem
def the_axis_is_at_most_two():
    """h12 (ii): w >= 1/2 - x with x = C p^2 <= 1/4 gives w >= 1/4, so a <= 2."""
    with given(a > 0, 2 * a * w == 1, x >= 0, x <= exact("1/4"), w >= exact("1/2") - x,
               example=_EX):
        return show(a <= 2, using=[a * (w - exact("1/4"))])


@theorem
def the_rescaled_inverse_axis_is_one():
    """rho_ax = 2/rax - |uax|^2 = 1 (H0), written times rax: 2 - |uax|^2 rax = rax."""
    with given(a > 0, r0 > 0, rax0 * a == r0, usqax == a * usq,
               w * r0 + usq * r0 / 2 == 1, 2 * a * w == 1, example=_EX):
        return show(2 - usqax * rax0 == rax0)


@theorem
def the_tide_coefficient_in_95_units():
    """R = a Rax, D = Rax/2, lam D^3 = 2 g give lam R^3 = 16 g a^3."""
    with given(a > 0, Rax > 0, R == a * Rax, 2 * D == Rax, lam * D * D * D == 2 * g, example=_EX):
        return show(lam * R * R * R == 16 * g * a * a * a)


@theorem
def theta_is_157_a_lam():
    """theta = 2512 g a^4 / R^3 is 157 a lam, with R = 2 a D and lam D^3 = 2 g (2512 = 157*16)."""
    with given(a > 0, R > 0, D > 0, lam * D * D * D == 2 * g, 2 * D * a == R,
               th * R * R * R == 2512 * g * a * a * a * a, example=_EX):
        return show(th == 157 * a * lam, using=[a * a * a * D * D * D * (th - 157 * a * lam)])


@theorem
def periapsis_from_the_hit_test_in_95_units():
    """rm = a rmax >= 1 and rmax <= 1 - e0 + 157 lam, with theta = 157 a lam, give a (1 - e0) >= 1 - theta."""
    with given(a > 0, rm == a * rmax, rm >= 1, rmax <= 1 - e0 + 157 * lam, th == 157 * a * lam,
               example=_EX):
        return show(a * (1 - e0) >= 1 - th, using=[a * (1 - e0 + 157 * lam - rmax)])


@theorem
def the_axis_is_at_least_one_minus_theta():
    """a > 0, e0 >= 0 and a (1 - e0) >= 1 - th give a >= 1 - th. Only e0 >= 0 is used."""
    with given(a > 0, e0 >= 0, a * (1 - e0) >= 1 - th, example=_EX):
        return show(a >= 1 - th, using=[a * e0])


@theorem
def theta_is_not_negative():
    """th R^3 = 2512 g a^4 with g, a, R > 0 gives th >= 0."""
    with given(a > 0, R > 0, g > 0, th * R * R * R == 2512 * g * a * a * a * a, example=_EX):
        return show(th >= 0, using=[th * R * R * R])


@theorem
def the_energy_floor_from_the_axis_all_theta():
    """a >= 1/2, a >= 1 - th, 2 a w = 1, th >= 0 give w <= 1/2 + th, for every th >= 0.
    1/2 + th - w = w (a - 1 + th) + th w (2a - 1): no case split and no smallness of th."""
    with given(a > 0, w > 0, 2 * a * w == 1, a >= exact("1/2"), a >= 1 - th, th >= 0, example=_EX):
        return show(w <= exact("1/2") + th, using=[w * (a - 1 + th), th * w * (2 * a - 1)])


@theorem
def the_distance_to_the_third_body_is_half_the_scale():
    """h12 (ii) times p: p R >= c1 - 2 C1 p and 4 C1 p <= c1 give 2 p R >= c1."""
    with given(p > 0, C1 > 0, p * R >= c1 - 2 * C1 * p, 4 * C1 * p <= c1, example=_EX):
        return show(2 * p * R >= c1)


@theorem
def the_axis_to_the_fourth_is_at_most_sixteen():
    """0 < a <= 2 (from h12 (ii)) gives a^4 <= 16."""
    with given(a > 0, 2 * a * w == 1, x >= 0, x <= exact("1/4"), w >= exact("1/2") - x, example=_EX):
        return show(a * a * a * a <= 16,
                    using=[the_axis_is_at_most_two, (2 - a) * a * a * a, (2 - a) * a * a * 2,
                           (2 - a) * a * 4, (2 - a) * 8])


@theorem
def the_periapsis_defect_is_cubic_in_p():
    """th R^3 = 2512 g a^4, a^4 <= 16, 2 p R >= c1 > 0 give th c1^3 <= 321536 g p^3."""
    with given(a > 0, w > 0, 2 * a * w == 1, x >= 0, x <= exact("1/4"), w >= exact("1/2") - x,
               R > 0, g > 0, p > 0, c1 > 0, C1 > 0, p * R >= c1 - 2 * C1 * p, 4 * C1 * p <= c1,
               th * R * R * R == 2512 * g * a * a * a * a, example=_EX):
        return show(th * c1 * c1 * c1 <= 321536 * g * p * p * p,
                    using=[the_axis_to_the_fourth_is_at_most_sixteen,
                           the_distance_to_the_third_body_is_half_the_scale,
                           theta_is_not_negative,
                           (2 * p * R) * (2 * p * R) * (2 * p * R) >= c1 * c1 * c1,
                           th * ((2 * p * R) * (2 * p * R) * (2 * p * R) - c1 * c1 * c1),
                           g * p * p * p * (16 - a * a * a * a)])


@theorem
def the_floor_in_terms_of_c0():
    """c1^3 th <= 321536 g p^3 and w <= 1/2 + th give c1^3 (w - 1/2) <= 321536 g p^3."""
    with given(a > 0, w > 0, 2 * a * w == 1, x >= 0, x <= exact("1/4"), w >= exact("1/2") - x,
               th >= 0, a >= 1 - th, a >= exact("1/2"), R > 0, g > 0, p > 0, c1 > 0, C1 > 0,
               p * R >= c1 - 2 * C1 * p, 4 * C1 * p <= c1,
               th * R * R * R == 2512 * g * a * a * a * a, example=_EX):
        return show(c1 * c1 * c1 * (w - exact("1/2")) <= 321536 * g * p * p * p,
                    using=[the_periapsis_defect_is_cubic_in_p,
                           the_energy_floor_from_the_axis_all_theta,
                           c1 * c1 * c1 * (exact("1/2") + th - w)])


# --------------------------------------------------------------- 5. e = e0 (the osculating eccentricity)

qx, qy, qz, ux, uy, uz, rr = (unknown(n) for n in ("qx", "qy", "qz", "ux", "uy", "uz", "rr"))


@theorem
def the_eccentricity_vector_has_square_one_plus_two_eps_s_squared():
    """In 3 coordinates, mu = 1: s = q x u, A = u x s - q/r. Then |A|^2 = 1 + 2 eps |s|^2,
    written times r^2 to stay polynomial."""
    sx, sy, sz = qy * uz - qz * uy, qz * ux - qx * uz, qx * uy - qy * ux
    Ax = rr * (uy * sz - uz * sy) - qx
    Ay = rr * (uz * sx - ux * sz) - qy
    Az = rr * (ux * sy - uy * sx) - qz
    S2 = sx * sx + sy * sy + sz * sz
    U2 = ux * ux + uy * uy + uz * uz
    with given(rr > 0, rr * rr == qx * qx + qy * qy + qz * qz):
        return show(Ax * Ax + Ay * Ay + Az * Az == rr * rr + rr * rr * U2 * S2 - 2 * rr * S2)


@theorem
def the_osculating_eccentricity_is_e0():
    """e^2 = 1 - 2 w |s|^2, |s|^2 = a |sax|^2, 2 a w = 1, e0^2 = 1 - |sax|^2, e, e0 >= 0 give e = e0."""
    with given(a > 0, 2 * a * w == 1, s2n == a * s2ax, e >= 0, e0 >= 0,
               e * e == 1 - 2 * w * s2n, e0 * e0 == 1 - s2ax, example=_EX):
        return show(e == e0, using=[e * e == e0 * e0, (e - e0) * (e - e0), (e - e0) * (e + e0)])


# --------------------------------------------------------------- 6. eps' = u.T

@theorem
def the_kepler_terms_cancel_in_the_energy_rate():
    """q'' = -q/r^3 + T, rho = 2/r - |u|^2 with r = |q|: eps' = u.q'' + q.u/r^3 = u.T,
    the two Kepler terms -(u.q)/r^3 and (q.u)/r^3 cancelling."""
    q1, q2, q3, u1, u2, u3, T1, T2, T3, c = (unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3", "T1", "T2", "T3", "c"))
    # c = 1/r^3 > 0; q'' = -c q + T componentwise
    A1, A2, A3 = -c * q1 + T1, -c * q2 + T2, -c * q3 + T3
    epsrate = u1 * A1 + u2 * A2 + u3 * A3 + (q1 * u1 + q2 * u2 + q3 * u3) * c
    with given(c > 0):
        return show(epsrate == u1 * T1 + u2 * T2 + u3 * T3)


@theorem
def the_sign_flip_leaves_u_dot_tide_alone():
    """q -> -q, u -> -u, T -> -T leaves u.T unchanged."""
    q1, q2, q3, u1, u2, u3, T1, T2, T3 = (unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3", "T1", "T2", "T3"))
    return show((-u1) * (-T1) + (-u2) * (-T2) + (-u3) * (-T3) == u1 * T1 + u2 * T2 + u3 * T3)


# --------------------------------------------------------------- 7. the drift, and K3

@theorem
def lagrange_identity_for_three_components():
    """(u.T)^2 <= |u|^2 |T|^2, from |u|^2|T|^2 - (u.T)^2 = |u x T|^2 = sum of three squares >= 0."""
    u1, u2, u3, T1, T2, T3 = (unknown(n) for n in ("u1", "u2", "u3", "T1", "T2", "T3"))
    C1v = (u2 * T3 - u3 * T2)**2
    C2v = (u3 * T1 - u1 * T3)**2
    C3v = (u1 * T2 - u2 * T1)**2
    dot = u1 * T1 + u2 * T2 + u3 * T3
    return show((u1**2 + u2**2 + u3**2) * (T1**2 + T2**2 + T3**2) - dot * dot == C1v + C2v + C3v)


@theorem
def the_squared_bounds_multiply():
    """|u|^2 <= V^2 and |T|^2 <= M^2 (all >= 0) give |u|^2 |T|^2 <= V^2 M^2."""
    a, b, V, M = (unknown(n) for n in ("a", "b", "V", "M"))
    with given(a >= 0, b >= 0, a <= V * V, b <= M * M):
        return show(a * b <= V * V * M * M, using=[a * (M * M - b), b * (V * V - a), (V * V - a) * M * M])


@theorem
def the_rate_is_at_least_minus_speed_times_tide():
    """s = u.T, s^2 <= V^2 M^2, V >= 0, M >= 0 give s >= -V M. Here V = sqrt(2 kappa), M = K p^3."""
    s, V, M = unknown("s"), unknown("V"), unknown("M")
    with given(V >= 0, M >= 0, s * s <= V * V * M * M):
        return show(s >= -(V * M), using=[s + V * M, V * M - s])


@theorem
def the_drift_constant_is_k3_p_cubed():
    """K c1^3 = 128 g C1 and K3 c1^3 = 128 g C1 V with c1 > 0, V >= 0 give K3 = V K."""
    K, K3, c1v, g, C1v, V = (unknown(n) for n in ("K", "K3", "c1", "g", "C1", "V"))
    with given(c1v > 0, V >= 0, K * c1v**3 == 128 * g * C1v, K3 * c1v**3 == 128 * g * C1v * V):
        return show(K3 == V * K, using=[c1v**3 * (K3 - V * K)])


@theorem
def the_drift_over_at_most_nineteen_nine():
    """V M >= 0 and 0 <= t - t0 <= 199/10 give (t - t0) V M <= (199/10) V M."""
    dt, V, M = unknown("dt"), unknown("V"), unknown("M")
    with given(V >= 0, M >= 0, dt >= 0, dt <= exact("199/10")):
        return show(dt * V * M <= exact("199/10") * V * M, using=[(exact("199/10") - dt) * V * M])


# --------------------------------------------------------------- 8. the three-case assembly

@theorem
def the_window_is_below_19_9():
    """W = 7 a^(3/2) with 0 < a <= 2 gives W^2 = 49 a^3 <= 392 < 396.01 = 19.9^2."""
    av, Wv = unknown("av"), unknown("Wv")
    with given(av > 0, av * av <= 2, Wv * Wv == 49 * av * av * av, example=[av == 1, Wv == 7]):
        return show(Wv * Wv < exact("39601/100"), using=[(2 - av * av) * 49 * av])


@theorem
def the_floor_at_an_anchor():
    """From r_m <= 1 - e0 + 157 lam (so a >= 1 - th), theta >= 0 and 2 a w = 1, a e >= 0:
    eps(t0) = -w >= -1/2 - th, for every th >= 0."""
    av, wv, thv, ev = (unknown(n) for n in ("av", "wv", "thv", "ev"))
    with given(av > 0, wv > 0, 2 * av * wv == 1, av >= 1 - thv, av >= exact("1/2"), thv >= 0, ev >= 0,
               av * (1 - ev) >= 1 - thv):
        return show(wv <= exact("1/2") + thv, using=[wv * (av - 1 + thv), thv * wv * (2 * av - 1)])


@theorem
def the_three_cases_cover_every_time():
    """For 0 <= t <= T: either t + 19.9 <= T, or T >= 19.9 and t > T - 19.9, or T < 19.9."""
    t, T = unknown("t"), unknown("T")
    with given(t >= 0, t <= T):
        if t + exact("199/10") <= T:
            return show(t + exact("199/10") <= T)
        if T >= exact("199/10"):
            return show(T >= exact("199/10") and t > T - exact("199/10"))
        return show(T < exact("199/10"))


@theorem
def case_one_t_is_its_own_anchor():
    """Case 1 (t + 19.9 <= T): the anchor is t; eps(t) >= -1/2 - C0 p^3 >= -1/2 - C' p^2."""
    et, C0, eta, C, K3, p, Cp = (unknown(n) for n in ("et", "C0", "eta", "C", "K3", "p", "Cp"))
    with given(
        p > 0, p <= 1, C0 >= 0, eta >= 0, C >= 0, K3 >= 0,
        Cp == C0 + eta + C + exact("199/10") * K3,
        et >= -exact("1/2") - C0 * p * p * p,
        example=[et == 0, C0 == 0, eta == 0, C == 0, K3 == 0, p == 1, Cp == 0],
    ):
        return show(et >= -exact("1/2") - Cp * p * p,
                    using=[C0 * p * p * (1 - p), eta * p * p, C * p * p, K3 * p * p])


@theorem
def case_two_anchor_t_minus_19_9():
    """Case 2 (T >= 19.9, t > T-19.9): anchor t0 = T - 19.9 has eps(t0) >= -1/2 - C0 p^3,
    drift (A2) with 0 <= t - t0 <= 19.9 gives eps(t) >= -1/2 - (C0 + 19.9 K3) p^3 >= -1/2 - C' p^2."""
    et, e0, C0, eta, C, K3, p, Cp = (unknown(n) for n in ("et", "e0", "C0", "eta", "C", "K3", "p", "Cp"))
    with given(
        p > 0, p <= 1, C0 >= 0, eta >= 0, C >= 0, K3 >= 0,
        Cp == C0 + eta + C + exact("199/10") * K3,
        e0 >= -exact("1/2") - C0 * p * p * p,
        et >= e0 - exact("199/10") * K3 * p * p * p,
        example=[et == 0, e0 == 0, C0 == 0, eta == 0, C == 0, K3 == 0, p == 1, Cp == 0],
    ):
        return show(et >= -exact("1/2") - Cp * p * p,
                    using=[(C0 + exact("199/10") * K3) * p * p * (1 - p), eta * p * p, C * p * p])


@theorem
def case_three_short_prefix_anchor_zero():
    """Case 3 (T < 19.9): anchor t0 = 0. eps(0) = E - rho B + Psi >= -1/2 - (eta + C) p^2 (A4), then
    drift (A2): eps(t) >= -1/2 - (eta + C) p^2 - 19.9 K3 p^3 >= -1/2 - C' p^2 (C0 >= 0 is slack)."""
    et, e0, E, nrB, Psi, b0, C0, eta, C, K3, p, Cp = (
        unknown(n) for n in ("et", "e0", "E", "nrB", "Psi", "b0", "C0", "eta", "C", "K3", "p", "Cp")
    )
    with given(
        p > 0, p <= 1, b0 >= 0, C0 >= 0, eta >= 0, C >= 0, K3 >= 0,
        Cp == C0 + eta + C + exact("199/10") * K3,
        E >= -exact("1/2") - eta * p * p,
        nrB >= b0 * p * p,
        Psi >= -C * p * p,
        e0 == E + nrB + Psi,
        et >= e0 - exact("199/10") * K3 * p * p * p,
        example=[et == 0, e0 == 0, E == 0, nrB == 0, Psi == 0, b0 == 0, C0 == 0, eta == 0, C == 0, K3 == 0, p == 1, Cp == 0],
    ):
        return show(et >= -exact("1/2") - Cp * p * p,
                    using=[b0 * p * p, exact("199/10") * K3 * p * p * (1 - p), C0 * p * p])


# --------------------------------------------------------------- 9. rho B and I consequences

@theorem
def the_rho_times_B_bound():
    """E = eps + rho B - Psi, eps >= -1/2 - C' p^2, E <= -1/4, |Psi| <= C p^2 give
    rho B <= 1/4 + (C' + C) p^2."""
    rhoB, Ep, epsv, Psiv, Cp, pv = (unknown(n) for n in ("rhoB", "E", "eps", "Psi", "Cp", "p"))
    with given(Ep == epsv + rhoB - Psiv, epsv >= -exact("1/2") - Cp * pv**2,
               Psiv <= Cp * pv**2, Psiv >= -Cp * pv**2, Ep <= -exact("1/4"), pv > 0):
        return show(rhoB <= exact("1/4") + 2 * Cp * pv**2,
                    using=[-Ep - exact("1/4"), epsv + exact("1/2") + Cp * pv**2, Cp * pv**2 - Psiv])


@theorem
def the_I_bound():
    """a = -1/(2 eps), eps = -1/2 - d with 0 <= d <= D p^2 and D p^2 <= 1/4, give a <= 1 and
    a >= 1 - 2 D p^2, so I = sqrt(a) = 1 + O(p^2) in both directions."""
    av, epsv, d, D, pv = (unknown(n) for n in ("a", "eps", "d", "D", "p"))
    with given(epsv == -exact("1/2") - d, av * 2 * epsv == -1, d >= 0, d <= D * pv**2,
               D >= 0, pv > 0, D * pv**2 <= exact("1/4"),
               example=[d == 0, D == 0, pv == 1, epsv == -exact("1/2"), av == 1]):
        return show(av <= 1) and show(av >= 1 - 2 * D * pv**2,
                    using=[(d) * (1 + 2 * d), (D * pv**2 - d) * 2 * (1 + 2 * d)])


@theorem
def the_anchor_window_in_case_two_ends_before_T():
    """Case 2: t0 = T - 19.9 >= 0 and W(t0) < 19.9 give t0 + W < T. The anchor needs its own
    window, and it fits (strictly) inside [0,T]; that is the (3*) hypothesis at t0."""
    T, t0, W = unknown("T"), unknown("t0"), unknown("W")
    with given(T >= exact("199/10"), t0 == T - exact("199/10"), W >= 0, W < exact("199/10")):
        return show(t0 >= 0 and t0 + W < T)


@theorem
def p0_implies_the_five_conditions():
    """p0 = min of the five smallness conditions: p <= 1, p <= c1/(4 C1) (so p <= q1),
    C p^2 <= 1/4 and C0 p^3 <= 1/3 (each from p <= its own bound), p <= p00
    (hypothesis-check's p0). Shown: p <= min of the bounds gives each bound."""
    p, q1, b2, b3, p00 = (unknown(n) for n in ("p", "q1", "b2", "b3", "p00"))
    with given(p > 0, p < 1, p < q1, p < b2, p < b3, p < p00):
        return show(p <= 1 and p <= q1 and p <= b2 and p <= b3 and p <= p00)


@theorem
def p_bound_from_quadratic_condition():
    """C p^2 <= 1/4 holds for p <= b2 when C b2^2 <= 1/4, C >= 0, 0 < p <= b2."""
    p, b2, C = unknown("p"), unknown("b2"), unknown("C")
    with given(C >= 0, p > 0, p <= b2, C * b2 * b2 <= exact("1/4")):
        return show(C * p * p <= exact("1/4"), using=[C * (b2 - p) * (b2 + p)])


@theorem
def p_bound_from_cubic_condition():
    """C0 p^3 <= 1/3 holds for p <= b3 when C0 b3^3 <= 1/3, C0 >= 0, 0 < p <= b3."""
    p, b3, C0 = unknown("p"), unknown("b3"), unknown("C0")
    with given(C0 >= 0, p > 0, p <= b3, C0 * b3 * b3 * b3 <= exact("1/3")):
        return show(
            C0 * p * p * p <= exact("1/3"),
            using=[C0 * (b3 - p) * b3 * b3, C0 * (b3 - p) * b3 * p, C0 * (b3 - p) * p * p],
        )


# --------------------------------------------------------------- 10. the assembly

@theorem
def the_inner_floor_assembly():
    """The assembled inner floor. (3*) from the two clocks, the note-95 anchor bounds, eps' = u.T,
    the 19.9 drift with K3, and the three-case cover give eps(t) >= -1/2 - C' p^2 on [0,T], with
    C' = C0 + eta + C + (199/10) K3. The implication between the parts is by reading; the program
    checks each scalar step. The clock lemmas C1, C2 are the only gaps."""
    return (
        clock_one_lifted_eccentricity_angle()
        and clock_two_forced_binet()
        and the_two_spin_cases_cover_every_state()
        and hit_test_from_the_two_clocks()
        and forcing_bound_upper()
        and forcing_bound_lower()
        and error_of_clock_solution_is_at_most_157_lambda()
        and total_time_of_one_turn_is_below_6_53()
        and clock_one_time_is_below_6_81()
        and minimum_of_the_gap_within_one_turn()
        and the_axis_is_at_least_one_half()
        and the_axis_is_at_most_two()
        and the_rescaled_inverse_axis_is_one()
        and the_tide_coefficient_in_95_units()
        and theta_is_157_a_lam()
        and periapsis_from_the_hit_test_in_95_units()
        and the_axis_is_at_least_one_minus_theta()
        and theta_is_not_negative()
        and the_energy_floor_from_the_axis_all_theta()
        and the_distance_to_the_third_body_is_half_the_scale()
        and the_axis_to_the_fourth_is_at_most_sixteen()
        and the_periapsis_defect_is_cubic_in_p()
        and the_floor_in_terms_of_c0()
        and the_eccentricity_vector_has_square_one_plus_two_eps_s_squared()
        and the_osculating_eccentricity_is_e0()
        and the_kepler_terms_cancel_in_the_energy_rate()
        and the_sign_flip_leaves_u_dot_tide_alone()
        and lagrange_identity_for_three_components()
        and the_squared_bounds_multiply()
        and the_rate_is_at_least_minus_speed_times_tide()
        and the_drift_over_at_most_nineteen_nine()
        and the_drift_constant_is_k3_p_cubed()
        and the_window_is_below_19_9()
        and the_floor_at_an_anchor()
        and the_three_cases_cover_every_time()
        and case_one_t_is_its_own_anchor()
        and case_two_anchor_t_minus_19_9()
        and case_three_short_prefix_anchor_zero()
        and the_anchor_window_in_case_two_ends_before_T()
        and p0_implies_the_five_conditions()
        and p_bound_from_quadratic_condition()
        and p_bound_from_cubic_condition()
        and the_rho_times_B_bound()
        and the_I_bound()
    )


# Prints:
#
#     h4-k7-clock-osculating-floor-assembly: scalar assembly checks pass
#
@main
def main():
    print("h4-k7-clock-osculating-floor-assembly: scalar assembly checks pass")
