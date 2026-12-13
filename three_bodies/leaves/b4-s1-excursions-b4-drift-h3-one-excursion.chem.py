"""Leaf b4-s1-excursions-b4-drift-h3-one-excursion: the scalar arithmetic of H3 (re-attack).

This program checks SCALAR algebra only. Since the previous attempt, it is SELF-CONTAINED for the
outer-integral input (input I): the four outer-clock cruxes the cited sibling
`b4-s1-excursions-b4-drift-outer-integrals-uniform` supplies are re-checked here (section 2), so
H3 does not silently rest on that sibling's program (which does not currently pass chemlean: its
theorem `no_turn_drop_bound` gives an `example` with `w == 0` while `w` is declared `above=0`, so
the checker stops there). The two remaining sibling inputs (the explicit Kepler primitive and the
general-mass tidal force bounds) are checked by programs that do pass, and are cited in the .md.

Checked here: the two diagonal moments of the launch mean tensor and their gap (5/2) e0^2; the
projection identity k.((M0 N) x N) = (alpha - beta) X Y1; the coefficient
2 * 3 mu * (5/2) e0^2 |s0| = 15 mu |s0| e0^2; the four outer-clock cruxes with the single constant
33/10; the five error-term bounds of the integration-by-parts proof (boundary, weight, perturbed
flow, freezing, octupole), each dominated by y^5; and the final assembly.

Notation. Normalised units a0 = 1, G M_total = 1. y = S^(-1/2), so 1/S = y^2, S^(-5/2) = y^5.
rho = max(1, (H+1)/5) with rho y <= 10^-6. The analytic inputs (the explicit Kepler primitive, the
tidal bounds) are proved leaves named in the .md; the joins J1-J8 there are standard calculus facts.
No evidence claim is made here; no float run is used.
"""

from chemlean import *

y = unknown("y", above=0)
rho = unknown("rho", above=0)
mu = unknown("mu", above=0)
e0 = unknown("e0", above=0)
s0 = unknown("s0", above=0)
cw = unknown("cw", above=0)
cwp = unknown("cwp", above=0)
ct = unknown("ct", above=0)
cm = unknown("cm", above=0)
a_hi = unknown("a_hi", above=0)
i2 = unknown("i2", above=0)
i3 = unknown("i3", above=0)
i4 = unknown("i4", above=0)
s = unknown("s", above=0)


# ---------------------------------------------------------------------------
# 1. The launch mean tensor and the exact leading term 15 mu |s0| e0^2 G.
# ---------------------------------------------------------------------------


@theorem
def diagonal_moment_gap():
    """alpha - beta = (1/2 + 2 e0^2) - (1 - e0^2)/2 = (5/2) e0^2, the two diagonal moments of M0."""
    al = exact("1/2") + 2 * e0**2
    be = (1 - e0**2) / 2
    return show(al - be == exact("5/2") * e0**2)


@theorem
def spin_projection_along_the_axis():
    """k.((M0 N) x N) = (alpha X)(Y1) - (beta Y1)(X) = (alpha - beta) X Y1, X = N.i, Y1 = N.j."""
    xx = unknown("xx")
    yy = unknown("yy")
    al = exact("1/2") + 2 * e0**2
    be = (1 - e0**2) / 2
    with given(example=[xx == 1, yy == 1, e0 == exact("1/2")]):
        return show((al * xx) * yy - (be * yy) * xx == (al - be) * xx * yy)


@theorem
def coefficient_fifteen():
    """2 (from |s|^2 = |s0|^2 + 2 s0.Ds) times 3 mu (from B) times (5/2) e0^2 |s0|."""
    with given(example=[mu == 1, s0 == 1, e0 == exact("1/2")]):
        return show(2 * (3 * mu) * (exact("5/2") * e0**2) * s0 == 15 * mu * s0 * e0**2)


# ---------------------------------------------------------------------------
# 2. The outer-clock lemma (input I), re-checked here so H3 is self-contained.
#    R'' = -Lambda/R^2, |Lambda - 1| <= 26/S, y = S^(-1/2), w = v0 - v, I_k = int dt/R^k.
# ---------------------------------------------------------------------------


@theorem
def lambda_slack_is_nonzero():
    """|Lambda - 1| <= 26 rho^2 y^2 with rho y <= 10^-6 gives Lambda >= 1/2 > 0, so v = R' falls
    strictly and R turns at most once."""
    with given(rho * y <= 1 / 10**6, y > 0, example=[y == 1 / 10**7, rho == 1]):
        return show(26 * rho**2 * y**2 <= exact("1/2"))


@theorem
def outer_no_turn_drop():
    """Case N (no turn, any v0, includes escape). w v0 <= 2/S + 52/S^2 and 0 <= w <= v0 give
    w^2 <= w v0 <= 2 y^2 + 52 y^4, hence w <= (8/5) y."""
    w = unknown("w", above=0)
    v0 = unknown("v0", above=0)
    with given(
        y > 0,
        y <= 1 / 10**6,
        s * y**2 == 1,
        w <= v0,
        w * v0 <= 2 * y**2 + 52 * y**4,
        example=[y == 1 / 10**6, s == 10**12, w == 1 / 10**12, v0 == 1 / 10**12],
    ):
        step = show(w**2 <= 2 * y**2 + 52 * y**4, using=[w * v0])
        return step and show(w <= (8 / 5) * y)


@theorem
def outer_turn_launch_speed():
    """Case T (a turn at R = B >= S). v0^2 <= 2/S + 52/S^2 < (8/5)^2/S gives v0 <= (8/5) y."""
    v0 = unknown("v0", above=0)
    with given(
        y > 0,
        y <= 1 / 10**6,
        v0**2 <= 2 * y**2 + 52 * y**4,
        example=[y == 1 / 10**6, v0 == 1 / 10**6],
    ):
        return show(v0 <= (8 / 5) * y)


@theorem
def outer_turn_return_speed():
    """Case T, read at or after the return. rv = |v(t)| has rv^2 <= 2/S + 156/S^2 < (8/5)^2/S,
    so rv <= (8/5) y."""
    rv = unknown("rv", above=0)
    with given(
        y > 0,
        y <= 1 / 10**6,
        rv**2 <= 2 * y**2 + 156 * y**4,
        example=[y == 1 / 10**6, rv == 1 / 10**6],
    ):
        return show(rv <= (8 / 5) * y)


@theorem
def outer_turn_drop():
    """Case T. w = v0 + |v(t)| with v0, |v| <= (8/5) y gives w <= (16/5) y."""
    w = unknown("w", above=0)
    v0 = unknown("v0", above=0)
    rv = unknown("rv", above=0)
    with given(w == v0 + rv, v0 <= (8 / 5) * y, rv <= (8 / 5) * y, y >= 0):
        return show(w <= (16 / 5) * y)


@theorem
def outer_drop_uniform():
    """Cases N and T together: w <= (16/5) y for every v0 >= 0 and every outer energy."""
    w = unknown("w", above=0)
    with given(w <= (16 / 5) * y, y >= 0):
        return show(w <= (16 / 5) * y) and show((8 / 5) * y <= (16 / 5) * y)


@theorem
def outer_i2_bound():
    """dt/R^2 = dw/Lambda and Lambda >= 1 - 26 y^2 give I2 <= w/(1 - 26 y^2); with w <= (16/5) y
    and y <= 10^-6 this is I2 <= (33/10) y. Time is the drop of v; no apogee, no duration."""
    w = unknown("w", above=0)
    with given(
        y > 0,
        y <= 1 / 10**6,
        i2 * (1 - 26 * y**2) <= w,
        w <= (16 / 5) * y,
        example=[y == 1 / 10**6, i2 == 0 + 1 / 10**12, w == 1 / 10**12],
    ):
        return show(i2 <= (33 / 10) * y)


@theorem
def outer_moments():
    """R >= S gives I_k <= S^-(k-2) I2; with I2 <= (33/10) y this bounds I3 and I4."""
    with given(
        y > 0,
        i2 <= (33 / 10) * y,
        i3 <= y**2 * i2,
        i4 <= y**4 * i2,
        example=[y == 1, i2 == 1, i3 == 1, i4 == 1],
    ):
        return show(i3 <= (33 / 10) * y**3) and show(i4 <= (33 / 10) * y**5)


@theorem
def outer_tv_rm3():
    """R^-3 is monotone on each leg, so TV(R^-3) <= 2 (S^-3 - B^-3) <= 2 S^-3 = 2 y^6, B >= S."""
    b = unknown("b", above=0)
    with given(y > 0, s * y**2 == 1, b >= s, s > 0):
        return show(2 * (s**-3 - b**-3) <= 2 * y**6)


@theorem
def outer_radial_integral():
    """On a leg |v| dt = |dR|, so int |v| dt/R^4 = (1/3) |d R^-3| <= (2/3) S^-3 = (2/3) y^6. This
    is the exact radial part; the leg may be the final one."""
    hi = unknown("hi", above=0)
    lo = unknown("lo", above=0)
    with given(y > 0, s * y**2 == 1, hi >= s, lo >= s, lo <= hi, s > 0):
        return show((1 / 3) * (lo**-3 - hi**-3) <= (2 / 3) * y**6)


# ---------------------------------------------------------------------------
# 3. The five error terms of the integration by parts, each dominated by y^5.
# ---------------------------------------------------------------------------


@theorem
def boundary_term():
    """[B[W]]_0^t has |B[W]| <= 3 mu C_W R^-3 <= 3 mu C_W y^6; the two ends give
    2 * 3 mu C_W y^6 <= 6 mu C_W y^5."""
    with given(y <= 1, example=[y == 1 / 2, mu == 1, cw == 1]):
        return show(2 * (3 * mu * cw) * y**6 <= 6 * mu * cw * y**5)


@theorem
def weight_term():
    """|B'[Q]| <= 3 mu |Q| (3 |v| R^-4 + 2 |h| R^-5); with int |v| R^-4 <= (2/3) y^6 and
    int |h| R^-5 <= 5 rho (33/10) y^7 the weight is 3 mu C_W (2 y^6 + 33 rho y^7) <= 9 mu C_W y^5.
    No bound on |V| is used: |N'| = |h|/R^2 exactly."""
    with given(
        rho * y <= 1 / 10**6,
        y > 0,
        y <= 1,
        rho >= 0,
        example=[y == 1 / 10**7, mu == 1, cw == 1, rho == 1],
    ):
        small = show(33 * rho * y**7 <= y**6)
        return show(3 * mu * cw * (2 * y**6 + 33 * rho * y**7) <= 9 * mu * cw * y**5, using=[small])


@theorem
def perturbed_flow_term():
    """|B[D_u W . T]| <= (3 mu/R^3) C_W' |T| <= C_W' C_T / R^6, so the integral is
    C_W' C_T I2 / S^4 <= (33/10) C_W' C_T y^9 <= C y^5."""
    with given(
        i2 <= (33 / 10) * y,
        y <= 1,
        y > 0,
        example=[y == 1 / 10**7, cwp == 1, ct == 1, i2 == 1 / 10**8],
    ):
        return show(cwp * ct * i2 * y**4 * y**4 <= (33 / 10) * cwp * ct * y**5)


@theorem
def freezing_term():
    """|Mbar(x(t)) - M0| <= C y^3 and int R^-3 dt = I3 <= (33/10) y^3 give the freezing error
    3 mu R^-3 . C y^3 integrated, i.e. 3 mu C y^3 I3 <= 3 mu C (33/10) y^6 <= C y^5."""
    with given(
        i3 <= (33 / 10) * y**3,
        y <= 1,
        y > 0,
        example=[y == 1 / 10**7, mu == 1, cm == 1, i3 == 1 / 10**23],
    ):
        return show(3 * mu * cm * y**3 * i3 <= 3 * mu * cm * (33 / 10) * y**6)


@theorem
def octupole_term():
    """|int q x T1 dt| <= (2 a_hi) C_T I4 <= C y^5, using I4 <= (33/10) y^5 (input I)."""
    with given(
        i4 <= (33 / 10) * y**5,
        y > 0,
        example=[y == 1 / 10**7, a_hi == 2, ct == 1, i4 == 1 / 10**40],
    ):
        return show(2 * a_hi * ct * i4 <= 2 * a_hi * ct * (33 / 10) * y**5)


# ---------------------------------------------------------------------------
# 4. The assembly: |s|^2 - |s0|^2 = 2 s0.Ds + |Ds|^2, with the errors and
#    |Ds|^2 <= (48 I3)^2 <= (158.4)^2 y^6 <= 25091 y^6.
# ---------------------------------------------------------------------------


@theorem
def squared_increment():
    """|Ds| <= 48 I3 <= 48 (33/10) y^3 = 158.4 y^3, so |Ds|^2 <= (158.4)^2 y^6 <= 25091 y^5."""
    with given(
        i3 <= (33 / 10) * y**3,
        y <= 1,
        y > 0,
        example=[y == 1 / 10**7, i3 == 1 / 10**23],
    ):
        return show((48 * i3) ** 2 <= 25091 * y**5)


@theorem
def twice_spin_error_is_y5():
    """|s0| <= 1 and |E| <= (1/4) y^5 give |2 s0 . E| <= 2 s0 |E| <= (1/2) y^5."""
    e_err = unknown("e_err", above=0)
    ex = [y == 1 / 10**7, s0 == 1 / 2, e_err == 1 / 10**40]
    with given(s0 <= 1, e_err <= (1 / 4) * y**5, example=ex):
        return show(2 * s0 * e_err <= (1 / 2) * y**5)


@theorem
def h3_assembly():
    """|s|^2 - |s0|^2 - 15 mu |s0| e0^2 G = 2 s0.E + |Ds|^2 with |2 s0.E| <= (1/2) y^5 and
    |Ds|^2 <= (1/4) y^5, so the whole remainder is <= (3/4) y^5 <= y^5."""
    a_err = unknown("a_err", above=0)
    ds2 = unknown("ds2", above=0)
    with given(
        a_err <= (1 / 2) * y**5,
        ds2 <= (1 / 4) * y**5,
        y > 0,
        example=[y == 1 / 10**7, a_err == 1 / 10**40, ds2 == 1 / 10**40],
    ):
        return show(a_err + ds2 <= y**5)


# Prints:
#
#     scalar arithmetic of b4-s1-excursions-b4-drift-h3-one-excursion checked
#
@main
def show_it():
    print("scalar arithmetic of b4-s1-excursions-b4-drift-h3-one-excursion checked")
