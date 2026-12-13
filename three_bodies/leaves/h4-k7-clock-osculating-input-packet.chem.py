"""h4-k7-clock-osculating-input-packet: scalar checks for the osculating input packet.

The proof is in the markdown beside this file. This program checks the exact scalar algebra of
the packet: the note-89 tide coefficient and its cubic bound, hypothesis (1) of note 89 in the
-7|w'| form at D = R'/2 (with the explicit margin 23/50), the rescaling identities (rho0 = 1,
a in [1/2, 2], R' >= c1/(4p), |w'| <= (3/2) V0), the osculating eccentricity identity
|A|^2 = 1 + 2 eps |s|^2, and the constants naming p0.

chemlean has no derivatives or integrals, so the analytic steps (Newton's equations, the Jacobi
decomposition E = eps + rho B - Psi and L = s + rho h, continuity and the intermediate value
argument of h12 Step 5) are hand proofs in the markdown, not gaps. There is no `sorry` here and
`--sorries` is empty.

Joins made by reading, which no program checks and which the markdown states precisely: the
foundational real-analysis facts (triangle inequality for lengths and vectors, Cauchy-Schwarz,
the intermediate value theorem, continuity of the gaps, and the bound-orbit fact r <= 2a). No
note, paper or sibling leaf is used as a premise, and no float is used anywhere.
"""

from chemlean import *

# ------------------------------------------------------------ 0. exact constants
assert exact("204/100") == exact("51/25"), "2.04 = 51/25"
assert 7 * exact("3/2") == exact("21/2"), "7 * 3/2 = 21/2"
assert exact("5/2") - exact("51/25") == exact("23/50"), "5/2 - 2.04 = 0.46 = 23/50"
assert 16 * 64 == 1024, "16 * 4^3 = 1024"
assert 1024 * 1000 == 1024000, "1024 * 1000 = 1024000"
assert exact("9/4") - 2 == exact("1/4"), "9/4 - 2 = 1/4"


# ------------------------------------------------ 1. hypothesis (1) of note 89, -7|w'| form
# (1): R' - 7|w'| - 2.04 c > D + 49(1+g)/(2 D^2) at D = R'/2. Written as a nonneg margin.
# The unknowns: V0 a speed bound, wp = |w'|, cr = c <= 1, g = gamma, Rp = R', u = 1/R'.

V0 = unknown("V0")
wp = unknown("wp")
cr = unknown("cr")
g = unknown("g")
Rp = unknown("Rp")
u = unknown("u")


@theorem
def hypothesis_one_minus_seven_abs_w():
    """Rp >= 21 V0 + 5 + 196 (1+g), 2 wp <= 3 V0, 0 <= cr <= 1, u = 1/Rp <= 1, V0,g >= 0 give
    Rp - 7|w'| - (51/25) c - Rp/2 - 98(1+g)/Rp^2 >= 23/50, i.e. condition (1) at D = Rp/2 in the
    -7|w'| form, with the explicit margin 23/50."""
    with given(
        Rp >= 21 * V0 + 5 + 196 * (1 + g),
        wp >= 0,
        2 * wp <= 3 * V0,
        cr >= 0,
        cr <= 1,
        V0 >= 0,
        g >= 0,
        u > 0,
        u * Rp == 1,
        u <= 1,
        example=[V0 == 1, wp == 1, cr == 1, g == 0, Rp == 1000, u == exact("1/1000")],
    ):
        return show(
            Rp / 2 - 7 * wp - exact("51/25") * cr - 98 * (1 + g) * u * u >= exact("23/50"),
            using=[
                (Rp - 21 * V0 - 5 - 196 * (1 + g)) / 2,
                7 * (3 * V0 - 2 * wp) / 2,
                exact("51/25") * (1 - cr),
                98 * (1 + g) * (1 - u) * (1 + u),
            ],
        )


# ------------------------------------------------ 2. lambda = 16 gamma / R'^3 is cubic in p


@theorem
def lam_is_cubic_in_p():
    """lam R'^3 = 16 gamma and 4 p R' >= c1 > 0, gamma >= 0 give lam <= 1024 gamma p^3 / c1^3."""
    lamm, gg, pp, c1, Rpp = (unknown(n) for n in ("lamm", "gg", "pp", "c1", "Rpp"))
    s = 4 * pp * Rpp
    with given(
        lamm * Rpp * Rpp * Rpp == 16 * gg,
        s >= c1,
        pp > 0,
        Rpp > 0,
        c1 > 0,
        gg >= 0,
        example=[lamm == 16, gg == 1, pp == 1, c1 == 4, Rpp == 1],
    ):
        return show(
            lamm <= 1024 * gg * pp * pp * pp / (c1 * c1 * c1),
            using=[1024 * gg * pp**3 - lamm * c1**3, (s - c1) * (s**2 + s * c1 + c1**2)],
        )


@theorem
def lam_threshold():
    """lam <= 1024 gamma p^3/c1^3 and gamma (p/c1)^3 <= 1/1024000 give lam <= 1/1000."""
    lamm, X = unknown("lamm"), unknown("X")
    with given(
        lamm >= 0, X >= 0, lamm <= 1024 * X, exact("1/1024000") >= X, example=[lamm == 0, X == 0]
    ):
        return show(
            lamm <= exact("1/1000"), using=[X - lamm / 1024, X * 1000000 - exact("1000/1024")]
        )


# ------------------------------------------------ 3. the axis is in [1/2, 2]

a = unknown("a")
w = unknown("w")
r0 = unknown("r0")
usq = unknown("usq")
xC = unknown("xC")


@theorem
def axis_is_between_one_half_and_two():
    """eps = |u|^2/2 - 1/r with r0 >= 1 gives w = -eps <= 1, so a = 1/(2w) >= 1/2; and
    w >= 1/2 - x with x = C p^2 <= 1/4 gives w >= 1/4, so a <= 2. Both bounds at one time."""
    with given(
        a > 0,
        w > 0,
        2 * a * w == 1,
        r0 >= 1,
        usq >= 0,
        w * r0 + usq * r0 / 2 == 1,
        xC >= 0,
        xC <= exact("1/4"),
        w >= exact("1/2") - xC,
        example=[a == 1, w == exact("1/2"), r0 == 1, usq == 1, xC == 0],
    ):
        return show(a >= exact("1/2"), using=[w * (r0 - 1), a * (1 - w)]) and show(
            a <= 2, using=[a * (w - exact("1/4"))]
        )


# ------------------------------------------------ 4. the osculating-axis rescaling: rho0 = 1

rax0 = unknown("rax0")
usqax = unknown("usqax")


@theorem
def rescaled_inverse_axis_is_one():
    """rho0 = 2/rax - |uax|^2 = 1 (axis units), written times rax: 2 - |uax|^2 rax = rax.
    Follows from 2 a w = 1, rax = r/a, |uax|^2 = a |u|^2."""
    with given(
        a > 0,
        r0 > 0,
        rax0 * a == r0,
        usqax == a * usq,
        w * r0 + usq * r0 / 2 == 1,
        2 * a * w == 1,
        example=[a == 1, r0 == 1, rax0 == 1, usq == 1, usqax == 1, w == exact("1/2")],
    ):
        return show(2 - usqax * rax0 == rax0)


# ------------------------------------------------ 5. rescaled distance and radial speed

R = unknown("R")
c1 = unknown("c1")
C1 = unknown("C1")
p = unknown("p")


@theorem
def rescaled_distance_at_least_c1_over_4p():
    """R p >= c1 - 2 C1 p, a <= 2, 4 C1 p <= c1 give R' = R/a >= c1/(4p), written 4 p R >= a c1."""
    with given(
        p > 0,
        c1 > 0,
        C1 > 0,
        R * p >= c1 - 2 * C1 * p,
        4 * C1 * p <= c1,
        a > 0,
        a <= 2,
        example=[R == 100, c1 == 1, C1 == 1, p == exact("1/10"), a == 1],
    ):
        return show(
            4 * p * R - a * c1 >= 0,
            using=[4 * (R * p - (c1 - 2 * C1 * p)), (2 - a) * c1, 2 * (c1 - 4 * C1 * p)],
        )


@theorem
def rescaled_radial_speed_at_most_three_halves_V0():
    """|w|^2 <= V0^2, a <= 2, w'^2 = a |w|^2 give w'^2 <= (9/4) V0^2, i.e. |w'| <= (3/2) V0."""
    V0r, wq, wqp = (unknown(n) for n in ("V0r", "wq", "wqp"))
    with given(
        V0r >= 0,
        a > 0,
        a <= 2,
        wqp == a * wq,
        wq <= V0r * V0r,
        wq >= 0,
        example=[V0r == 1, wq == 1, wqp == 1, a == 1],
    ):
        return show(
            wqp <= exact("9/4") * V0r * V0r,
            using=[(2 - a) * wq, (exact("9/4") - 2) * V0r * V0r, V0r * V0r - wq],
        )


# ------------------------------------------------ 6. the osculating eccentricity identity

qx, qy, qz, ux, uy, uz, rr = (unknown(n) for n in ("qx", "qy", "qz", "ux", "uy", "uz", "rr"))


@theorem
def eccentricity_vector_has_square_one_plus_two_eps_s_squared():
    """In 3 coordinates, mu = 1: s = q x u, A = u x s - q/r. Then |A|^2 = 1 + 2 eps |s|^2,
    written times r^2 to stay polynomial: r^2 |A|^2 = r^2 + r^2 |u|^2 |s|^2 - 2 r |s|^2."""
    sx, sy, sz = qy * uz - qz * uy, qz * ux - qx * uz, qx * uy - qy * ux
    Ax = rr * (uy * sz - uz * sy) - qx
    Ay = rr * (uz * sx - ux * sz) - qy
    Az = rr * (ux * sy - uy * sx) - qz
    S2 = sx * sx + sy * sy + sz * sz
    U2 = ux * ux + uy * uy + uz * uz
    with given(
        rr > 0,
        rr * rr == qx * qx + qy * qy + qz * qz,
        example=[qx == 1, qy == 0, qz == 0, ux == 0, uy == 1, uz == 0, rr == 1],
    ):
        return show(Ax * Ax + Ay * Ay + Az * Az == rr * rr + rr * rr * U2 * S2 - 2 * rr * S2)


@theorem
def osculating_eccentricity_is_e0():
    """e^2 = 1 - 2 w |s|^2, |s|^2 = a |s'|^2, 2 a w = 1, e0^2 = 1 - |s'|^2, e, e0 >= 0 give
    e = e0. e is dimensionless, so it is the same number in both unit systems."""
    s2, s2ax, e, e0 = (unknown(n) for n in ("s2", "s2ax", "e", "e0"))
    with given(
        a > 0,
        2 * a * w == 1,
        s2 == a * s2ax,
        e >= 0,
        e0 >= 0,
        e * e == 1 - 2 * w * s2,
        e0 * e0 == 1 - s2ax,
        example=[a == 1, w == exact("1/2"), s2 == 1, s2ax == 1, e == 0, e0 == 0],
    ):
        return show(e == e0, using=[e * e == e0 * e0, (e - e0) * (e - e0), (e - e0) * (e + e0)])


# ------------------------------------------------ 7. what this file does not claim
# No `sorry` and no float. Every `assert` above is exact. Negative controls (exact): 2511 in
# place of 2512 and 321535 in place of 321536 are the wrong constants of the anchor conversion,
# not used here; D = R' (no factor 2) would break the 98(1+g)/R'^2 term.
assert 2 * 157 * 16 == 5024, "the 5024 of the physical spin inequality (anchor conversion)"
assert 8 * 2512 * 16 == 321536, "the 321536 cubic constant of the anchor conversion"
