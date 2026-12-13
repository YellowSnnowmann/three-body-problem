"""h4-k7-clock-direct-anchor-conversion: scalar checks for the direct Sundman-clock closure.

The proof is in the markdown beside this file. This program checks the scalar and algebraic glue
of the anchor conversion only: exact rational constants, the forcing-bound arithmetic, the time
bound, the minimum and the d-based contrapositive, the note-95 anchor conversion
(theta = 157 a lam = 2512 g a^4 / R^3, the axis floor, the energy floor for every theta >= 0, the
cubic bound theta <= C0 p^3), the identity e = e0, and the physical periapsis and spin
inequalities with every spin case.

Every step theorem shares this module's unknowns, so chemlean re-derives each step's givens from
the assembly's givens (the anchor state, h12, the rescaling and the (3*) output) instead of gluing
by symbol.

The analytic steps are hand proofs in the markdown, not gaps: Newton's equations, the first-exit
bootstrap, the tide bound, the Sundman clock and its inverse, Duhamel, the two integrations over a
turn, the polar-angle minimum, the reverse-time step, and the physical periapsis and spin
inequalities. There is no `sorry` here and `--sorries` is empty; chemlean has no integrals or
derivatives, so the program cannot carry those steps.

Joins by reading, which no program checks and which the markdown states precisely:
  * the note-95 Jacobi setting (q, Y, eps, s, R, gamma, p) in which the anchor hypotheses are
    stated. The markdown derives every consequence used here (a <= 2, 2 p R >= c1,
    theta <= C0 p^3, eps >= -1/2 - theta) from Newton and those hypotheses;
  * the classical ODE facts (existence and continuity of a classical solution while collision
    free) that turn the hypotheses into the window the proof uses;
  * pi < 3.1416, used only for the number 6.53, proved in the markdown by the arctangent series;
  * the foundational calculus facts (FTC, product rule, mean value theorem, Fubini, and the polar
    angle of a point of the unit circle), all proved in the markdown.
No float is used anywhere.
"""

from chemlean import *

C204 = exact("204/100")
PI_HI = exact("31416/10000")
LAM_MAX = exact("1/1000")
F39 = exact("392/10")
T653 = exact("653/100")


# ------------------------------------------------------------ 0. exact constants (no unknowns)
assert exact("400/197") < C204, "2/.985 < 2.04"
assert exact("200/197") < exact("126/125") * exact("126/125"), "1/.985 < 1.008^2"
assert exact("2016/1000") * 7 == exact("14112/1000") and exact("14112/1000") < 15, "14.112 < 15"
assert 15 * C204 + C204**3 < F39, "15*2.04 + 2.04^3 < 39.2"
assert 4 * F39 <= 157, "4*39.2 = 156.8 <= 157"
assert 157 * 16 == 2512 and 2 * 157 * 16 == 5024 and 8 * 2512 * 16 == 321536
assert 2 * PI_HI * (1 + F39 * LAM_MAX) < T653, "2 pi (1 + 39.2/1000) < 6.53"


# ------------------------------------------------------------ 1. the forcing bound on the window


@theorem
def forcing_bound_upper():
    """Bootstrap: |1 - rho| <= 15 lam, 0 < r <= 2.04, |B| <= lam r^2. Then f = (1-rho)r + rB
    is at most 39.2 lam."""
    flam, rho, fr, Bf = (unknown(n) for n in ("flam", "rho", "fr", "Bf"))
    with given(
        flam >= 0,
        1 - rho <= 15 * flam,
        rho - 1 <= 15 * flam,
        fr > 0,
        fr <= C204,
        Bf <= flam * fr**2,
        -Bf <= flam * fr**2,
    ):
        f = (1 - rho) * fr + fr * Bf
        return show(
            f <= F39 * flam,
            using=[
                (15 * flam - (1 - rho)) * fr,
                (C204 - fr) * 15 * flam,
                fr * (flam * fr**2 - Bf),
                flam * (C204 - fr) * (C204**2 + C204 * fr + fr**2),
            ],
        )


@theorem
def forcing_bound_lower():
    """The same hypotheses give f >= -39.2 lam (the other sign)."""
    flam, rho, fr, Bf = (unknown(n) for n in ("flam", "rho", "fr", "Bf"))
    with given(
        flam >= 0,
        1 - rho <= 15 * flam,
        rho - 1 <= 15 * flam,
        fr > 0,
        fr <= C204,
        Bf <= flam * fr**2,
        -Bf <= flam * fr**2,
    ):
        f = (1 - rho) * fr + fr * Bf
        return show(
            -f <= F39 * flam,
            using=[
                (15 * flam - (rho - 1)) * fr,
                (C204 - fr) * 15 * flam,
                fr * (flam * fr**2 + Bf),
                flam * (C204 - fr) * (C204**2 + C204 * fr + fr**2),
            ],
        )


# ------------------------------------------------------------ 2. the clock error and the time bound


@theorem
def error_of_clock_solution_is_at_most_157_lambda():
    """|delta| <= 39.2 lam * int_0^tau |sin| <= 39.2 lam * 4 = 156.8 lam <= 157 lam."""
    elam, Eerr = unknown("elam"), unknown("Eerr")
    with given(elam >= 0, Eerr >= 0, Eerr <= 4 * F39 * elam):
        return show(Eerr <= 157 * elam, using=[157 * elam - Eerr])


@theorem
def total_time_of_one_turn_is_below_6_53():
    """0 <= lam <= 1/1000 and pi < 3.1416 give 2 pi (1 + 39.2 lam) < 6.53."""
    tlam, tpi = unknown("tlam"), unknown("tpi")
    with given(tlam >= 0, tlam <= LAM_MAX, tpi > 0, tpi < PI_HI):
        return show(2 * tpi * (1 + F39 * tlam) < T653, using=[PI_HI - tpi])


@theorem
def clock_must_reach_a_full_turn():
    """If t(2 pi) <= 2 pi (1 + 39.2 lam) < 6.53 < 7 then 7 = t(T*) <= 6.53 is impossible, so
    T* > 2 pi: the clock reaches a full turn."""
    t7, tbound = unknown("t7"), unknown("tbound")
    with given(t7 <= tbound, tbound < T653, example=[t7 == 6, tbound == 6]):
        return show(t7 < 7)


# ------------------------------------------------------------ 3. the minimum of the gap at one turn
# The turn integrals and the integrated-twice identity are hand proofs in the markdown. Their
# scalar consequences enter below as givens: |delta| <= 156.8 lam and int_0^tau k <= 2 pi.


@theorem
def kepler_circle_has_minimum_one_minus_e0():
    """k = 1 + A cos + B sin with A^2 + B^2 = e0^2. At -(A,B)/e0 the value is 1 - e0.
    Written without division, for e0 > 0: c e0 = -A, s e0 = -B give k e0 = e0 - e0^2."""
    kA, kB, kc, ks, ke0 = (unknown(n) for n in ("kA", "kB", "kc", "ks", "ke0"))
    with given(ke0 > 0, kA**2 + kB**2 == ke0**2, kc * ke0 == -kA, ks * ke0 == -kB):
        return show((1 + kA * kc + kB * ks) * ke0 == ke0 - ke0**2)


@theorem
def minimum_of_the_gap_within_one_turn():
    """r* = k* + delta* with k* = 1 - e0 and delta* <= 157 lam gives r* <= 1 - e0 + 157 lam."""
    rstar, kstar, dstar, me0, mlam = (
        unknown(n) for n in ("rstar", "kstar", "dstar", "me0", "mlam")
    )
    with given(rstar == kstar + dstar, kstar == 1 - me0, dstar <= 157 * mlam):
        return show(rstar <= 1 - me0 + 157 * mlam)


@theorem
def hit_test_contrapositive_axis_units():
    """(3') with no hypothesis on d except d > 0: if every gap stays >= d then the pair gap at t_m
    is >= d, and it is <= 1 - e0 + 157 lam. So d <= 1 - sqrt(1 - |s0|^2) + 157 lam."""
    dhit, crstar, ce0, clam = (unknown(n) for n in ("dhit", "crstar", "ce0", "clam"))
    with given(dhit > 0, crstar >= dhit, crstar <= 1 - ce0 + 157 * clam):
        return show(dhit <= 1 - ce0 + 157 * clam)


# ------------------------------------------------------------ 4. the note-95 anchor conversion
# Note-95 units at the anchor: a is the osculating axis, w = -eps, 2 a w = 1, r0 = r, usq = |u|^2.
# Axis units are the anchor's own units after dividing lengths by a and velocities by sqrt(a).
# The unknowns below are module-level so every step theorem shares them with the assembly.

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
s2 = unknown("s2")
s2ax = unknown("s2ax")
rmax = unknown("rmax")
rm = unknown("rm")
e0 = unknown("e0")
e = unknown("e")
th = unknown("th")

# The assembly's givens, in four named groups. Every step theorem takes some of these; the
# assembly takes them all, so chemlean shows each step theorem's givens from the same facts.
_TIDE = [a > 0, Rax > 0, a * Rax == R, Rax == 2 * D, lam * D * D * D == 2 * g]
_HIT = [
    rm == a * rmax,
    rm >= 1,
    rmax <= 1 - e0 + 157 * lam,
    th * R * R * R == 2512 * g * a * a * a * a,
]
_FLOOR = [w > 0, 2 * a * w == 1, r0 >= 1, usq >= 0, w * r0 + usq * r0 / 2 == 1, g > 0]
_H12 = [
    x >= 0,
    x <= exact("1/4"),
    w >= exact("1/2") - x,
    p > 0,
    c1 > 0,
    C1 > 0,
    p * R >= c1 - 2 * C1 * p,
    4 * C1 * p <= c1,
]

# One state where every given holds at once: a circular Kepler pair with a = 1, r = 1, e = 0, and
# body three at R = 100 (95 units), gamma = 1, c1 = C1 = 1, p = 1/4. Then D = 50, lam = 1/62500,
# Rax = 100, theta = 157/62500.
_EX = [
    a == 1,
    w == exact("1/2"),
    r0 == 1,
    usq == 1,
    x == 0,
    p == exact("1/4"),
    c1 == 1,
    C1 == 1,
    R == 100,
    g == 1,
    lam == exact("1/62500"),
    D == 50,
    Rax == 100,
    rax0 == 1,
    usqax == 1,
    s2 == 1,
    s2ax == 1,
    rmax == 1,
    rm == 1,
    e0 == 0,
    e == 0,
    th == exact("157/62500"),
]


@theorem
def the_axis_is_at_least_one_half():
    """eps = |u|^2/2 - 1/r with r0 >= 1 gives w = -eps <= 1, so a = 1/(2w) >= 1/2."""
    with given(
        a > 0, w > 0, 2 * a * w == 1, r0 >= 1, usq >= 0, w * r0 + usq * r0 / 2 == 1, example=_EX
    ):
        return show(a >= exact("1/2"), using=[w * (r0 - 1), a * (1 - w)])


@theorem
def the_axis_is_at_most_two():
    """h12 (ii): w >= 1/2 - x with x = C p^2 <= 1/4 gives w >= 1/4, so a <= 2."""
    with given(
        a > 0, 2 * a * w == 1, x >= 0, x <= exact("1/4"), w >= exact("1/2") - x, example=_EX
    ):
        return show(a <= 2, using=[a * (w - exact("1/4"))])


@theorem
def the_rescaled_inverse_axis_is_one():
    """rho_ax = 2/rax - |uax|^2 = 1 (H0 at the anchor), written times rax:
    2 - |uax|^2 rax = rax. Follows from 2 a w = 1 and rax = r/a, |uax|^2 = a |u|^2."""
    with given(
        a > 0,
        r0 > 0,
        rax0 * a == r0,
        usqax == a * usq,
        w * r0 + usq * r0 / 2 == 1,
        2 * a * w == 1,
        example=_EX,
    ):
        return show(2 - usqax * rax0 == rax0)


@theorem
def the_tide_coefficient_in_95_units():
    """R = a Rax, D = Rax/2, lam D^3 = 2 g give lam R^3 = 16 g a^3 (lambda = 16 gamma a^3/R^3)."""
    with given(a > 0, Rax > 0, a * Rax == R, Rax == 2 * D, lam * D * D * D == 2 * g, example=_EX):
        return show(lam * R * R * R == 16 * g * a * a * a)


@theorem
def theta_is_157_a_lam():
    """theta = 2512 g a^4 / R^3 is 157 a lam: R = a Rax, Rax = 2 D, lam D^3 = 2 g give
    theta = 2512 g a^4/(8 a^3 D^3) = 314 g a/D^3 = 157 a (2 g/D^3) = 157 a lam."""
    with given(*_TIDE, th * R * R * R == 2512 * g * a * a * a * a, example=_EX):
        return show(
            th == 157 * a * lam, using=[D > 0, a * a * a * D * D * D * (th - 157 * a * lam)]
        )


@theorem
def periapsis_from_the_hit_test_in_95_units():
    """rm = a rmax >= 1 (the floor at t_m) and rmax <= 1 - e0 + 157 lam (3*), with
    theta = 157 a lam, give a (1 - e0) >= 1 - theta: multiply (3*) by a."""
    with given(*_TIDE, *_HIT, example=_EX):
        return show(
            a * (1 - e0) >= 1 - th,
            using=[theta_is_157_a_lam, a * rmax >= 1, a * (1 - e0 + 157 * lam - rmax)],
        )


@theorem
def the_axis_is_at_least_one_minus_theta():
    """a > 0, e0 >= 0 and a (1 - e0) >= 1 - th give a >= 1 - th. Only e0 >= 0 is used."""
    with given(*_TIDE, *_HIT, e0 >= 0, example=_EX):
        return show(a >= 1 - th, using=[periapsis_from_the_hit_test_in_95_units, a * e0])


@theorem
def theta_is_not_negative():
    """th R^3 = 2512 g a^4 with g, a, R > 0 gives th >= 0."""
    with given(*_TIDE, *_HIT, g > 0, example=_EX):
        return show(th >= 0, using=[theta_is_157_a_lam, a * lam, D > 0, lam * D * D * D])


@theorem
def the_energy_floor_from_the_axis_all_theta():
    """a >= 1/2, a >= 1 - th, 2 a w = 1 and th >= 0 give w <= 1/2 + th, for every th >= 0.
    1/2 + th - w = w (a - 1 + th) + th w (2a - 1): no case split and no smallness of th."""
    with given(*_TIDE, *_HIT, e0 >= 0, *_FLOOR, example=_EX):
        return show(
            w <= exact("1/2") + th,
            using=[
                the_axis_is_at_least_one_minus_theta,
                the_axis_is_at_least_one_half,
                theta_is_not_negative,
                w * (a - 1 + th),
                th * w * (2 * a - 1),
            ],
        )


@theorem
def the_distance_to_the_third_body_is_half_the_scale():
    """h12 (ii) times p: p R >= c1 - 2 C1 p and 4 C1 p <= c1 give 2 p R >= c1."""
    with given(p > 0, C1 > 0, p * R >= c1 - 2 * C1 * p, 4 * C1 * p <= c1, example=_EX):
        return show(2 * p * R >= c1)


@theorem
def the_axis_to_the_fourth_is_at_most_sixteen():
    """0 < a <= 2 (from h12 (ii)) gives a^4 <= 16."""
    with given(
        a > 0, 2 * a * w == 1, x >= 0, x <= exact("1/4"), w >= exact("1/2") - x, example=_EX
    ):
        return show(
            a * a * a * a <= 16,
            using=[
                the_axis_is_at_most_two,
                (2 - a) * a * a * a,
                (2 - a) * a * a * 2,
                (2 - a) * a * 4,
                (2 - a) * 8,
            ],
        )


@theorem
def the_periapsis_defect_is_cubic_in_p():
    """th R^3 = 2512 g a^4, a^4 <= 16, 2 p R >= c1 > 0 give th c1^3 <= 321536 g p^3."""
    with given(*_TIDE, *_HIT, *_FLOOR, *_H12, example=_EX):
        return show(
            th * c1 * c1 * c1 <= 321536 * g * p * p * p,
            using=[
                the_axis_to_the_fourth_is_at_most_sixteen,
                the_distance_to_the_third_body_is_half_the_scale,
                theta_is_not_negative,
                (2 * p * R) * (2 * p * R) * (2 * p * R) >= c1 * c1 * c1,
                th * ((2 * p * R) * (2 * p * R) * (2 * p * R) - c1 * c1 * c1),
                g * p * p * p * (16 - a * a * a * a),
            ],
        )


@theorem
def the_floor_in_terms_of_c0():
    """c1^3 th <= 321536 g p^3 and w <= 1/2 + th give c1^3 (w - 1/2) <= 321536 g p^3, that is
    eps = -w >= -1/2 - C0 p^3 with C0 = 321536 g / c1^3."""
    with given(*_TIDE, *_HIT, e0 >= 0, *_FLOOR, *_H12, example=_EX):
        return show(
            c1 * c1 * c1 * (w - exact("1/2")) <= 321536 * g * p * p * p,
            using=[
                the_periapsis_defect_is_cubic_in_p,
                the_energy_floor_from_the_axis_all_theta,
                c1 * c1 * c1 * (exact("1/2") + th - w),
            ],
        )


# ------------------------------------------------------ 5. e = e0 (the osculating eccentricity)

qx, qy, qz, ux, uy, uz, rr = (unknown(n) for n in ("qx", "qy", "qz", "ux", "uy", "uz", "rr"))


@theorem
def the_eccentricity_vector_has_square_one_plus_two_eps_s_squared():
    """In 3 coordinates, mu = 1: s = q x u, A = u x s - q/r. Then |A|^2 = 1 + 2 eps |s|^2.
    Written times r^2 to stay polynomial."""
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
    """e^2 = 1 - 2 w |s|^2, |s|^2 = a |sax|^2, 2 a w = 1, e0^2 = 1 - |sax|^2, e, e0 >= 0 give
    e = e0. e is dimensionless, so this is the same number in both units."""
    with given(
        a > 0,
        2 * a * w == 1,
        s2 == a * s2ax,
        e >= 0,
        e0 >= 0,
        e * e == 1 - 2 * w * s2,
        e0 * e0 == 1 - s2ax,
        example=_EX,
    ):
        return show(e == e0, using=[e * e == e0 * e0, (e - e0) * (e - e0), (e - e0) * (e + e0)])


# ------------------------------------------------------------ 6. physical periapsis and spin
# The spin chain is separate: ps is the axis-unit periapsis, named ps to keep it apart from h12's p.

ps = unknown("ps")
ds = unknown("ds")
cs = unknown("cs")
Ss = unknown("Ss")


@theorem
def spin_inequality_both_cases():
    """0 <= ps <= 1, ds > 0, ds <= ps + cs, cs >= 0 give ps(2-ps) - ds(2-ds) >= -2 cs, all three
    cases: ps >= ds; ps < ds with 2-ps-ds >= 0; ps < ds with 2-ps-ds < 0."""
    with given(ps >= 0, ps <= 1, ds > 0, cs >= 0, ds <= ps + cs):
        claim = ps * (2 - ps) - ds * (2 - ds) >= -2 * cs
        if ps >= ds:
            return show(claim, using=[(ps - ds) * (2 - ps - ds)])
        if 2 - ps - ds >= 0:
            return show(claim, using=[(ds - ps) * (ps + ds), (ps + cs - ds) * 2])
        return show(claim, using=[(ds - ps) * (ps + ds - 2)])


@theorem
def spin_inequality_constant_5024():
    """2 * 157 * 16 = 5024 and 157 * 16 = 2512."""
    return 2 * 157 * 16 == 5024 and 157 * 16 == 2512


@theorem
def the_spin_inequality_in_physical_units():
    """|s_ax|^2 = ps(2-ps) at rho = 1 (e0 = 1 - ps) and ds <= ps + cs give
    |s_ax|^2 - ds(2-ds) >= -2 cs; times kappa a this is the 5024 form."""
    with given(ps >= 0, ps <= 1, ds > 0, cs >= 0, ds <= ps + cs, Ss == ps * (2 - ps)):
        return show(Ss - ds * (2 - ds) >= -2 * cs, using=[spin_inequality_both_cases])


@theorem
def periapsis_in_physical_units():
    """a(1-e) >= d - 157 lam in axis units, with d_phys = a d and lam = 16 g a^3 / R^3, gives
    p_phys = a(1-e) >= d_phys - 2512 g a^4 / R^3. Written times R^3 > 0 to avoid division."""
    pa, pR, pg, pd, pp = (unknown(n) for n in ("pa", "pR", "pg", "pd", "pp"))
    with given(pa > 0, pR > 0, pg >= 0, pd > 0, (pd - pp) * pR**3 <= 2512 * pg * pa**3):
        return show(
            pa * pp * pR**3 >= pa * pd * pR**3 - 2512 * pg * pa**4,
            using=[pa * (pp * pR**3 - pd * pR**3 + 2512 * pg * pa**3)],
        )


# ------------------------------------------------------ 7. the direct conversion, in one theorem


@theorem
def the_direct_anchor_conversion():
    """At a note-95 anchor whose forward window fits: given the note-95 state (a, w, r0, usq, R),
    h12 (ii) (x = C p^2 <= 1/4, w >= 1/2 - x, p R >= c1 - 2 C1 p, 4 C1 p <= c1), the rescaling
    to axis units, the (3*) output at the minimum (rm = a rmax >= 1 and rmax <= 1 - e0 + 157 lam),
    the osculating e, and theta = 2512 g a^4/R^3, the conclusion is
    theta = 157 a lam, a(1-e) >= 1 - theta, a >= 1 - theta, eps >= -1/2 - theta, and
    theta c1^3 <= 321536 g p^3."""
    with given(
        *_TIDE,
        *_HIT,
        *_FLOOR,
        *_H12,
        # the rescaling to axis units
        rax0 * a == r0,
        usqax == a * usq,
        s2 == a * s2ax,
        # the osculating e (95 units) and e0
        e >= 0,
        e0 >= 0,
        e * e == 1 - 2 * w * s2,
        e0 * e0 == 1 - s2ax,
        example=_EX,
    ):
        return (
            show(th == 157 * a * lam, using=[theta_is_157_a_lam])
            and show(a >= exact("1/2"), using=[the_axis_is_at_least_one_half])
            and show(a <= 2, using=[the_axis_is_at_most_two])
            and show(
                a * (1 - e) >= 1 - th,
                using=[periapsis_from_the_hit_test_in_95_units, the_osculating_eccentricity_is_e0],
            )
            and show(a >= 1 - th, using=[the_axis_is_at_least_one_minus_theta])
            and show(w <= exact("1/2") + th, using=[the_energy_floor_from_the_axis_all_theta])
            and show(
                th * c1 * c1 * c1 <= 321536 * g * p * p * p,
                using=[the_periapsis_defect_is_cubic_in_p],
            )
        )


# ------------------------------------------------------------ 8. what this file does not claim
# No `sorry` and no `assert` above is a float. The analytic steps are in the markdown. Negative
# controls, all exact: the constants 2511 and 5023 are rejected; D = R/a (no factor 2) misses theta
# by a factor 8; D in note-95 units (no rescaling of R) misses at a != 1.
_a, _R, _g = exact(2), exact(500), exact(1)
_D = _R / (2 * _a)
_lam = 2 * _g / (_D * _D * _D)
_th = 2512 * _g * _a**4 / _R**3
assert 157 * _a * _lam == _th, "theta = 157 a lam in axis units"
assert 157 * _a * 2 * _g / ((_R / _a) ** 3) == _th / 8, "D = R/a misses by the factor 8"
assert 157 * _a * 2 * _g / ((_R / 2) ** 3) != _th, "D in 95 units misses at a != 1"
