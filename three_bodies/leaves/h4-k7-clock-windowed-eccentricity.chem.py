"""h4-k7-clock-windowed-eccentricity: scalar checks for the windowed eccentricity form.

The proof is in the markdown beside this file.  This program checks the scalar and algebraic glue
of this leaf, including the glue of the anchor hit test that the markdown re-derives in sections 3
to 6:

  * exact constants of the bootstrap, the clock and the time bound (2/.985 < 2.04,
    1/.985 < 1.008^2, 7*2.016 = 14.112 < 15, 15*2.04 + 2.04^3 < 39.2, 4*39.2 <= 157,
    2 pi (1 + 39.2/1000) < 6.53 with pi < 3.1416, 157*16 = 2512, 8*2512*16 = 321536);
  * the forcing bound (|f| <= 39.2 lam, both signs), the clock error (<= 157 lam), the time of one
    turn (< 6.53) and the fact that the clock reaches a full turn (T* > 2 pi);
  * the periapsis conversion at the anchor (theta = 157 a lam = 2512 g a^4 / R^3 and
    a (1 - e0) >= 1 - theta from the floor and the hit test), with the osculating e = e0;
  * the two elementary vector identities behind the circle identity and `e = e0` (section 6 of
    the markdown): the Lagrange identity `|q x u|^2 + (q.u)^2 = |q|^2 |u|^2`, and the eccentricity
    identity `|u x s - q/r|^2 = 1 + 2 eps |s|^2` (s = q x u, eps = |u|^2/2 - 1/r, r = |q|);
  * the time-reversal conservation identities in coordinates (s = q x u flips sign, b = u x s - q/r
    is kept, |u|^2 and r,R,gaps are kept, w_y = Y.V/R flips sign);
  * the two-sided hypothesis-(1) form in the size of w (the -7|w| shape gives both the forward and
    the backward sign), and the exact witness that the min(0,w) form misses the reversed side;
  * the periapsis-to-eccentricity arithmetic (a >= 1 - theta, a >= 2/3, e <= (3/2)(4 C p^2 + theta),
    theta <= C0 p^3), and the final quadratic form e <= (3/2)(4 C + C0) p^2;
  * the window coverage: the exact no-window region { t : T - W(t) < t < W(t) }, the fact that
    T >= 2 sup W gives every time a window, and the two thresholds 39.8 and 20;
  * the final assembly from the anchor conclusion and the h12 data.

The analytic steps (Newton's equations, the bootstrap, the Sundman clock and its inverse, Duhamel,
the two integrations over a turn, the polar-angle minimum, the time reversal) are hand proofs in
the markdown, not gaps.  There is no `sorry` here and `--sorries` is empty; chemlean has no
integrals or derivatives, so the program cannot carry those steps.  No float is used anywhere and
every number is exact.
"""

from chemlean import *

C204 = exact("204/100")  # 2.04
W_HI = exact("199/10")  # 19.9
TWO_W_HI = exact("398/10")  # 39.8
A_126 = exact("126/100")  # 1.26
F39 = exact("392/10")  # 39.2
PI_HI = exact("31416/10000")
LAM_MAX = exact("1/1000")
T653 = exact("653/100")


# ------------------------------------------------------------ 0. exact constants (no unknowns)
assert exact("400/197") < C204, "2/.985 < 2.04"
assert exact("200/197") < exact("126/125") * exact("126/125"), "1/.985 < 1.008^2"
assert exact("2016/1000") * 7 == exact("14112/1000") and exact("14112/1000") < 15, "14.112 < 15"
assert 15 * C204 + C204**3 < F39, "15*2.04 + 2.04^3 < 39.2"
assert 4 * F39 <= 157, "4*39.2 = 156.8 <= 157"
assert 157 * 16 == 2512 and 8 * 2512 * 16 == 321536
assert 2 * PI_HI * (1 + F39 * LAM_MAX) < T653, "2 pi (1 + 39.2/1000) < 6.53"
assert 49 * 8 == 392 and exact("39601/100") > 392, "49*8 = 392 < 19.9^2"
assert exact("98.018424") == 49 * A_126**3 and 49 * A_126**3 < 100, "49*1.26^3 = 98.018424 < 100"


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
    """With tau1 = min(T*, 2 pi) the clock analysis runs on [0, tau1] (inside [0, T*]), giving
    t(tau1) <= 2 pi (1 + 39.2 lam) < 6.53 < 7 = t(T*); t increasing then gives tau1 < T*, so
    tau1 = 2 pi and T* > 2 pi: the clock reaches a full turn.  (The scalar end shown here is
    t(tau1) < 7.)"""
    t7, tbound = unknown("t7"), unknown("tbound")
    with given(t7 <= tbound, tbound < T653, example=[t7 == 6, tbound == 6]):
        return show(t7 < 7)


# ------------------------------------------------------------ 3. the periapsis floor at the anchor
# R = a Rax, Rax = 2 D, lam D^3 = 2 g, th R^3 = 2512 g a^4 (axis units, section 6 of the markdown).
a = unknown("a")
R = unknown("R")
g = unknown("g")
lam = unknown("lam")
D = unknown("D")
Rax = unknown("Rax")
rmax = unknown("rmax")
rm = unknown("rm")
e0 = unknown("e0")
th = unknown("th")

_TIDE = [a > 0, Rax > 0, a * Rax == R, Rax == 2 * D, lam * D * D * D == 2 * g]
_HIT = [rm == a * rmax, rm >= 1, rmax <= 1 - e0 + 157 * lam, th * R * R * R == 2512 * g * a**4]
_EX = [
    a == 1,
    R == 100,
    g == 1,
    lam == exact("1/62500"),
    D == 50,
    Rax == 100,
    rmax == 1,
    rm == 1,
    e0 == 0,
    th == exact("157/62500"),
]


@theorem
def theta_is_157_a_lam():
    """R = a Rax, Rax = 2 D, lam D^3 = 2 g, th R^3 = 2512 g a^4 give th = 157 a lam, that is
    theta = 2512 g a^4 / R^3 = 157 a (2 g / D^3) = 157 a lam."""
    with given(*_TIDE, _HIT[-1], example=_EX):
        return show(
            th == 157 * a * lam,
            using=[D > 0, a * a * a * D * D * D * (th - 157 * a * lam)],
        )


@theorem
def periapsis_from_the_hit_test():
    """rm = a rmax >= 1 (the floor at t_m) and rmax <= 1 - e0 + 157 lam, with theta = 157 a lam,
    give a (1 - e0) >= 1 - theta: multiply by a."""
    with given(*_TIDE, *_HIT, example=_EX):
        return show(
            a * (1 - e0) >= 1 - th,
            using=[theta_is_157_a_lam, a * rmax >= 1, a * (1 - e0 + 157 * lam - rmax)],
        )


# ------------------------------------------------------- the vector identities behind e = e0
# The circle identity and `e = e0` of the markdown (section 6) rest on two elementary vector
# identities, checked here in coordinates.  The second follows from the first (and u.s = 0) by
# the algebra recorded in the markdown:
#   Lagrange:     |q x u|^2 + (q.u)^2 = |q|^2 |u|^2;
#   eccentricity: |u x s - q/r|^2 = 1 + 2 eps |s|^2,  s = q x u, eps = |u|^2/2 - 1/r, r = |q|.


@theorem
def lagrange_identity_in_coordinates():
    """|q x u|^2 + (q.u)^2 = |q|^2 |u|^2, in coordinates."""
    qx, qy, qz, ux, uy, uz = (unknown(n) for n in ("qx", "qy", "qz", "ux", "uy", "uz"))
    sx = qy * uz - qz * uy
    sy = qz * ux - qx * uz
    sz = qx * uy - qy * ux
    with given(example=[qx == 1, qy == 0, qz == 0, ux == 0, uy == 1, uz == 0]):
        return show(
            sx * sx + sy * sy + sz * sz + (qx * ux + qy * uy + qz * uz) ** 2
            == (qx * qx + qy * qy + qz * qz) * (ux * ux + uy * uy + uz * uz)
        )


@theorem
def eccentricity_vector_identity_in_coordinates():
    """r^2 |u x s - q/r|^2 = r^2 (1 + 2 eps |s|^2) with s = q x u, eps = |u|^2/2 - 1/r, r = |q|,
    written r-free by multiplying by r^2 (r^2 = |q|^2).  Same identity as `e = e0`, section 6."""
    qx, qy, qz, ux, uy, uz, rr = (unknown(n) for n in ("qx", "qy", "qz", "ux", "uy", "uz", "rr"))
    sx = qy * uz - qz * uy
    sy = qz * ux - qx * uz
    sz = qx * uy - qy * ux
    uxs_x = uy * sz - uz * sy
    uxs_y = uz * sx - ux * sz
    uxs_z = ux * sy - uy * sx
    ss = sx * sx + sy * sy + sz * sz
    uu = ux * ux + uy * uy + uz * uz
    qq = qx * qx + qy * qy + qz * qz
    with given(
        rr * rr == qq,
        example=[qx == 1, qy == 0, qz == 0, ux == 0, uy == 1, uz == 0, rr == 1],
    ):
        return show(
            (rr * uxs_x - qx) ** 2 + (rr * uxs_y - qy) ** 2 + (rr * uxs_z - qz) ** 2
            == rr * rr + 2 * (rr * rr * uu / 2 - rr) * ss
        )


# ---------------------------------------------------------------- time reversal in coordinates
# Under reversal (q, u, Y, V) -> (q, -u, Y, -V).  The pair angular momentum s = q x u flips sign
# and the eccentricity vector b = u x s - q / r is kept, so |s| and e = |b| are kept.  The forces
# of Newton's law depend on positions only, so the reversed curve is again a solution: that step is
# the hand proof in the markdown, section 8, and is not a program step.


@theorem
def cross_product_of_double_negation():
    """(-u) x (-s) = u x s in coordinates, so b = u x s - q/r is kept when u and s both flip."""
    ux, uy, uz, sx, sy, sz = (unknown(n) for n in ("ux", "uy", "uz", "sx", "sy", "sz"))
    with given(example=[ux == 1, uy == 0, uz == 0, sx == 0, sy == 1, sz == 0]):
        return (
            show((-uy) * (-sz) - (-uz) * (-sy) == uy * sz - uz * sy)
            and show((-uz) * (-sx) - (-ux) * (-sz) == uz * sx - ux * sz)
            and show((-ux) * (-sy) - (-uy) * (-sx) == ux * sy - uy * sx)
        )


@theorem
def the_angular_momentum_is_kept_in_length_under_reversal():
    """s = q x u; with u -> -u the components all flip sign, so |s|^2 is kept."""
    qx, qy, qz, ux, uy, uz = (unknown(n) for n in ("qx", "qy", "qz", "ux", "uy", "uz"))
    sx, sy, sz = qy * uz - qz * uy, qz * ux - qx * uz, qx * uy - qy * ux
    with given(example=[qx == 1, qy == 0, qz == 0, ux == 0, uy == 1, uz == 0]):
        return show(
            (qy * (-uz) - qz * (-uy)) ** 2
            + (qz * (-ux) - qx * (-uz)) ** 2
            + (qx * (-uy) - qy * (-ux)) ** 2
            == sx * sx + sy * sy + sz * sz
        )


@theorem
def the_speed_squared_is_kept_under_reversal():
    """|(-u)|^2 = |u|^2, so eps = |u|^2/2 - 1/r and a = -1/(2 eps) are kept."""
    ux, uy, uz = unknown("ux"), unknown("uy"), unknown("uz")
    with given(example=[ux == 1, uy == 0, uz == 0]):
        return show(ux * ux + uy * uy + uz * uz == (-ux) * (-ux) + (-uy) * (-uy) + (-uz) * (-uz))


@theorem
def the_radial_velocity_flips_sign_under_reversal():
    """w_y = Y.V/R; with V -> -V, w_y -> -w_y.  Written as (Y.(-V)) = -(Y.V)."""
    Y1, Y2, V1, V2 = (unknown(n) for n in ("Y1", "Y2", "V1", "V2"))
    with given(example=[Y1 == 1, Y2 == 0, V1 == 0, V2 == 1]):
        return show(Y1 * (-V1) + Y2 * (-V2) == -(Y1 * V1 + Y2 * V2))


# ---------------------------------------------------------------- hypothesis (1) in the -7|w| form
# The anchor theorem's window runs in one direction.  For the past window we run the reversed
# solution, which has w0 replaced by -w0.  The min(0, w0) form of (1) does NOT cover the reversed
# side; the -7|w| form does, because 7 min(0, +-w0) >= -7 aw for every aw >= |w0|.


@theorem
def the_size_of_w_form_gives_both_directions():
    """If R0 - 7 aw - 2.04 c > D + G with aw >= w and aw >= -w, then (1) holds for w0 = w and -w."""
    R0, w, c, Dg, G, aw = (unknown(n) for n in ("R0", "w", "c", "Dg", "G", "aw"))
    gap = C204 * c
    with given(
        aw >= w,
        aw >= -w,
        R0 - 7 * aw - gap > Dg + G,
        example=[R0 == 100, w == 1, c == 1, Dg == 10, G == 1, aw == 1],
    ):
        return show(R0 + 7 * min(0, w) - gap > Dg + G) and show(R0 + 7 * min(0, -w) - gap > Dg + G)


@theorem
def the_min_form_does_not_cover_the_reversed_side():
    """Exact witness: gamma = 1, c = 1/2, D = 20, R0 = 22, w0 = 1.  (1) reads 20.98 > 20.1225
    (true), while the reversed (1) reads 13.98, not > 20.1225.  So min(0, w0) is not enough."""
    c = exact("1/2")
    Dm = exact("20")
    R0 = exact("22")
    w0 = exact("1")
    G = 49 * (1 + 1) / (2 * Dm**2)  # 98/(2*400) = 0.1225
    forward = R0 + 7 * min(0, w0) - C204 * c > Dm + G
    reversed = R0 + 7 * min(0, -w0) - C204 * c > Dm + G
    return forward and not reversed


# ---------------------------------------------------------------- from the periapsis to e
# These are the arithmetic steps of the markdown, section 7.  The anchor theorem supplies
# a(1-e) >= 1 - theta at the anchor; everything below is exact real arithmetic.


@theorem
def the_axis_is_at_least_the_periapsis():
    """a > 0, e >= 0 and a(1-e) >= 1 - theta give a >= 1 - theta.  Only e >= 0 is used."""
    av, ev, thv = unknown("av"), unknown("ev"), unknown("thv")
    with given(av > 0, ev >= 0, av * (1 - ev) >= 1 - thv, example=[av == 1, ev == 0, thv == 0]):
        return show(av >= 1 - thv, using=[av * ev])


@theorem
def the_axis_is_at_least_two_thirds():
    """a >= 1 - theta and theta <= 1/3 give a >= 2/3."""
    av, thv = unknown("av"), unknown("thv")
    with given(av >= 1 - thv, thv <= exact("1/3"), example=[av == 1, thv == 0]):
        return show(av >= exact("2/3"))


@theorem
def the_eccentricity_bound_from_the_periapsis():
    """a e <= a - 1 + th, a >= 1 - th, th <= 1/3, a - 1 <= 4 x, e >= 0 give e <= (3/2)(4 x + th)."""
    av, ev, thv, xv = (unknown(n) for n in ("av", "ev", "thv", "xv"))
    with given(
        ev >= 0,
        thv >= 0,
        thv <= exact("1/3"),
        xv >= 0,
        av >= 1 - thv,
        av - 1 <= 4 * xv,
        av * ev <= av - 1 + thv,
        example=[av == 1, ev == 0, thv == 0, xv == 0],
    ):
        return show(ev <= exact("3/2") * (4 * xv + thv), using=[(av - exact("2/3")) * ev])


@theorem
def the_periapsis_defect_is_cubic_in_p():
    """th R^3 = 2512 g a4, a4 <= 16 and 2 p R >= c1 > 0 give th c1^3 <= 321536 g p^3, that is
    th <= C0 p^3 with C0 = 321536 g / c1^3."""
    thv, Rv, gv, a4, pv, c1v = (unknown(n) for n in ("thv", "Rv", "gv", "a4", "pv", "c1v"))
    with given(
        gv > 0,
        a4 > 0,
        a4 <= 16,
        Rv > 0,
        pv > 0,
        c1v > 0,
        2 * pv * Rv >= c1v,
        thv >= 0,
        thv * Rv**3 == 2512 * gv * a4,
        example=[thv == 2512, Rv == 1, gv == 1, a4 == 1, pv == exact("1/2"), c1v == 1],
    ):
        return show(
            thv * c1v**3 <= 321536 * gv * pv**3,
            using=[thv * ((2 * pv * Rv) ** 3 - c1v**3), 20096 * gv * pv**3 * (16 - a4)],
        )


@theorem
def the_distance_to_the_third_body_is_half_the_scale():
    """m = c1/p >= 4 C1 and R >= m - 2 C1 give R >= m/2, that is 2 p R >= c1 (m = c1/p)."""
    m, C1, Rv = unknown("m"), unknown("C1"), unknown("Rv")
    with given(C1 > 0, m >= 4 * C1, m - 2 * C1 <= Rv, example=[m == 4, C1 == 1, Rv == 3]):
        return show(m / 2 <= Rv)


@theorem
def e_at_most_three_halves_of_four_x_plus_theta_with_the_theta_cubic():
    """e <= (3/2)(4 x + th) and th <= C0 p^3 <= C0 p^2 (p <= 1), x = C p^2 give
    e <= (3/2)(4 C + C0) p^2."""
    ev, C, C0, pv, thv = (unknown(n) for n in ("ev", "C", "C0", "pv", "thv"))
    with given(
        pv > 0,
        pv <= 1,
        C >= 0,
        C0 >= 0,
        thv >= 0,
        thv <= C0 * pv**3,
        ev <= exact("3/2") * (4 * C * pv**2 + thv),
        example=[ev == 0, C == 0, C0 == 0, pv == 1, thv == 0],
    ):
        return show(ev <= exact("3/2") * (4 * C + C0) * pv**2, using=[C0 * pv**2 * (1 - pv)])


# ---------------------------------------------------------------- the window coverage
# W(t) = 7 a(t)^(3/2).  The no-window region is { t : T - W(t) < t < W(t) }; with W fixed it is the
# open interval (T - W, W), empty iff T >= 2 W.  With sup W < 19.9 this gives T >= 39.8; with
# a <= 1.26 (that is C p^2 <= 13/200) sup W < 10, giving T >= 20.


@theorem
def the_window_is_below_19_9():
    """W >= 0, W^2 = 49 a^3, 0 < a <= 2 give W < 199/10.  (49 * 8 = 392 < 396.01 = (199/10)^2.)"""
    W, av = unknown("W"), unknown("av")
    with given(W >= 0, av > 0, av <= 2, 49 * av * av * av == W * W, example=[W == 7, av == 1]):
        return show(
            W < W_HI,
            using=[(2 - av) * av * av, (2 - av) * av, (2 - av), (W - W_HI) * (W + W_HI)],
        )


@theorem
def the_window_is_below_10_when_the_axis_is_at_most_1_26():
    """W >= 0, W^2 = 49 a^3, 0 < a <= 126/100 give W < 10.  (49 * (126/100)^3 = 98.018424 < 100.)"""
    W, av = unknown("W"), unknown("av")
    with given(W >= 0, av > 0, av <= A_126, 49 * av * av * av == W * W, example=[W == 7, av == 1]):
        return show(
            W < 10,
            using=[(A_126 - av) * av * av, (A_126 - av) * av, (A_126 - av), (W - 10) * (W + 10)],
        )


@theorem
def the_two_window_thresholds_are_39_8_and_20():
    """W2 < 199/10 gives 2 W2 < 39.8; W1 < 10 gives 2 W1 < 20."""
    W2, W1 = unknown("W2"), unknown("W1")
    with given(W2 > 0, W2 < W_HI, W1 > 0, W1 < 10, example=[W2 == 7, W1 == 7]):
        return show(2 * W2 < TWO_W_HI) and show(2 * W1 < 20)


@theorem
def a_time_without_a_window_lies_strictly_between_T_minus_W_and_W():
    """The window of t is [t, t+W] or [t-W, t].  Neither lies in [0,T] iff T - W < t < W."""
    tv, T, W = unknown("tv"), unknown("T"), unknown("W")
    with given(W > 0, tv >= 0, tv <= T, tv > T - W, tv < W, example=[W == 7, T == 10, tv == 5]):
        return show(tv + W > T) and show(tv - W < 0)


@theorem
def a_forward_window_fits_when_t_is_early():
    """0 <= t <= T - W: [t, t+W] lies in [0,T]."""
    tv, T, W = unknown("tv"), unknown("T"), unknown("W")
    with given(W > 0, tv >= 0, tv <= T - W, example=[W == 7, T == 20, tv == 3]):
        return show(tv + W <= T) and show(tv >= 0)


@theorem
def a_past_window_fits_when_t_is_late():
    """W <= t <= T: [t-W, t] lies in [0,T]."""
    tv, T, W = unknown("tv"), unknown("T"), unknown("W")
    with given(W > 0, tv >= W, tv <= T, example=[W == 7, T == 20, tv == 10]):
        return show(tv - W >= 0) and show(tv <= T)


@theorem
def every_time_has_a_window_once_T_is_twice_the_window():
    """T >= 2 W and t > T - W (no forward window) give t > W, so [t-W, t] fits: a window on the
    past side.  Together with the early case, every t in [0,T] has a window when T >= 2 W."""
    tv, T, W = unknown("tv"), unknown("T"), unknown("W")
    with given(W > 0, T >= 2 * W, tv > T - W, example=[W == 7, T == 14, tv == 8]):
        return show(tv > W)


@theorem
def a_prefix_shorter_than_one_window_gives_no_time_a_window():
    """T < W and 0 <= t <= T: t > T - W and t < W, so t has no window on either side."""
    tv, T, W = unknown("tv"), unknown("T"), unknown("W")
    with given(W > 0, T < W, tv >= 0, tv <= T, example=[W == 7, T == 2, tv == 1]):
        return show(tv > T - W) and show(tv < W)


# ---------------------------------------------------------------- the assembly, given the anchor
# The anchor conclusion a(1-e) >= 1 - th (proved in `periapsis_from_the_hit_test`) is the `given`
# below; every other line is shown here from the h12 data.


@theorem
def the_eccentricity_form_from_the_anchor_theorem():
    """Given the anchor conclusion a(1-e) >= 1 - th, h12 (ii) as a <= 1 + 4 C p^2 (so
    a - 1 <= 4 x with x = C p^2), the cubic periapsis defect th <= C0 p^3, p <= 1, C p^2 <= 1/4
    and C0 p^3 <= 1/3, the conclusions are a >= 1 - th >= 2/3, and
    e <= (3/2)(4 C p^2 + th) <= (3/2)(4 C + C0) p^2."""
    av, ev, thv, xv, pv, C, C0 = (unknown(n) for n in ("av", "ev", "thv", "xv", "pv", "C", "C0"))
    with given(
        # the anchor conclusion at the anchor
        av > 0,
        ev >= 0,
        av * (1 - ev) >= 1 - thv,
        # h12 (ii): a <= 1 + 4 C p^2, and the smallness conditions
        xv == C * pv**2,
        xv >= 0,
        xv <= exact("1/4"),
        av - 1 <= 4 * xv,
        pv > 0,
        pv <= 1,
        C >= 0,
        C0 >= 0,
        thv >= 0,
        thv <= C0 * pv**3,
        C0 * pv**3 <= exact("1/3"),
        example=[av == 1, ev == 0, thv == 0, xv == 0, pv == exact("1/2"), C == 0, C0 == 0],
    ):
        return (
            show(av >= 1 - thv, using=[av * ev])
            and show(
                av >= exact("2/3"),
                using=[av * ev, C0 * pv**3 - thv, exact("1/3") - C0 * pv**3],
            )
            and show(ev <= exact("3/2") * (4 * xv + thv), using=[(av - exact("2/3")) * ev])
            and show(ev <= exact("3/2") * (4 * C + C0) * pv**2, using=[C0 * pv**2 * (1 - pv)])
        )


# Prints:
#
#     h4-k7-clock-windowed-eccentricity: scalar windowed-eccentricity checks pass
#
@main
def main():
    print("h4-k7-clock-windowed-eccentricity: scalar windowed-eccentricity checks pass")
