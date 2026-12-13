"""r3-k7-clock-anchor-hit-test: the hit test at a forward anchor, converted to note 95 units.

See the markdown beside it. Round 3, second pass.

Joins by reading, which no program here checks:
(J1) The hit test (3*) of r2-g6a-hit-test-contrapositive, in axis units, with its output e0 >= 0:
     under H0 (rho = 1), H1+ (hypothesis (1) of note 89 at D = Rax/2) and H2 (the solution exists on
     [0, 7] axis units) there is t_m in [0, 6.53] with r(t_m) <= 1 - e0 + 157 lam, e0 = sqrt(1 - |s0|^2).
     Its clock input is r3-k7-clock-continuation (reduced). Named sorry `sibling_hit_test_star_in_axis_units`.
     Its conclusion enters `the_anchor_hit_test_in_95_units` as a `given`, with the same symbols.
(J2) The rescaling of vectors (r2-g6a-units-dictionary section 2, with mu = 1, floor 1): from note 95
     units to axis units, lengths divide by a, times by a^(3/2), velocities multiply by sqrt(a). So
     r = a rax, R = a Rax, |u|^2 = |uax|^2 / a, |s|^2 = a |sax|^2 (s = q x u is bilinear), t = a^(3/2) tax.
     Written here as the equalities `rax0 * a == r0`, `usqax == a * usq`, `s2 == a * s2ax`, `R == a * Rax`,
     `rm == a * rmax`, `sc * sc == a * a * a`. The tide coefficient gamma does not rescale (dictionary).
(J3) h12 (i), (ii) at t0, read through r2-g6a-hypothesis-check J1: R >= c1/p - 2 C1, eps <= -1/2 + C p^2;
     and the floor of the safe prefix: every gap >= 1, in particular d12(t0) >= 1 and d12(t_m) >= 1.
     Givens of the main theorem. x stands for C p^2.
     Hypothesis (1) of note 89 at t0 (H1+) and lam <= 1/1000 are hypotheses of the lemma, used only as
     input to (J1). No step here uses them, so they are not written as formulas.
(J4) H2: the window [t0, t0 + 7 a^(3/2)] lies in the safe prefix, so the solution exists on it (no collision).
(J5) The minimum is in the window (checked: sc tm < 7 sc), so the floor holds there: rm >= 1 (reading).
(J6) The osculating eccentricity in note 95 units (mu = 1) is e = |A|, A = u x s - q/r. Its square is checked
     here in coordinates (`the_eccentricity_vector_has_square_one_plus_two_eps_s_squared`); e >= 0 as a norm.
Symbols: `per` would be the periapsis a(1-e); this file never writes the periapsis as p. p is h12's small
parameter. `lam` is lambda of note 89 (2 gamma / D^3), not lambda_95 of note 95. `w` is -eps (95 units).
"""

from chemlean import *

# ------------------------------------------------------------ unknowns, shared by every theorem
# note 95 units at the anchor t0
a, w, r0, usq, s2, R = (unknown(n) for n in ("a", "w", "r0", "usq", "s2", "R"))
g, p, c1, C1, x = (unknown(n) for n in ("g", "p", "c1", "C1", "x"))
# axis units at t0 (the rescaled state)
rax0, usqax, s2ax, Rax, D, lam = (unknown(n) for n in ("rax0", "usqax", "s2ax", "Rax", "D", "lam"))
# the hit test output, and the minimum in both units
e0, rmax, rm, tm, sc = (unknown(n) for n in ("e0", "rmax", "rm", "tm", "sc"))
# the osculating eccentricity (95 units) and the defect theta
e, th = unknown("e"), unknown("th")


# One state where every given below holds at once: a circular Kepler pair with a = 1, r = 1, e = 0, and body three
# at R = 100 (95 units), gamma = 1, c1 = C1 = 1, p = 1/4. Then D = 50, lam = 1/62500, theta = 157/62500.
_EX = [
    a == 1, w == exact("1/2"), r0 == 1, usq == 1, s2 == 1, R == 100, g == 1, p == exact("1/4"), c1 == 1, C1 == 1,
    x == 0, rax0 == 1, usqax == 1, s2ax == 1, Rax == 100, D == 50, lam == exact("1/62500"), e0 == 0, rmax == 1,
    rm == 1, tm == 1, sc == 1, e == 0, th == exact("157/62500"),
]


# ------------------------------------------------------------ step 1: the axis lies in [1/2, 2]


@theorem
def the_axis_is_at_least_one_half():
    """eps = |u|^2/2 - 1/r with r >= 1 gives w = -eps <= 1, so a = 1/(2w) >= 1/2."""
    with given(a > 0, w > 0, 2 * a * w == 1, r0 >= 1, usq >= 0, w * r0 + usq * r0 / 2 == 1, example=_EX):
        return show(a >= exact("1/2"), using=[w * (r0 - 1), a * (1 - w)])


@theorem
def the_axis_is_at_most_two():
    """h12 (ii): w >= 1/2 - x with x = C p^2 <= 1/4 gives w >= 1/4, so a <= 2."""
    with given(a > 0, 2 * a * w == 1, x >= 0, x <= exact("1/4"), w >= exact("1/2") - x, example=_EX):
        return show(a <= 2, using=[a * (w - exact("1/4"))])


# ------------------------------------------------------------ step 2: the rescaled state has rho = 1 (H0)


@theorem
def the_rescaled_inverse_axis_is_one():
    """rho_ax = 2/rax - |uax|^2 = 1, written times rax: 2 - |uax|^2 rax = rax. H0 is not assumed: it follows
    from 2 a w = 1 and the rescaling rax = r/a, |uax|^2 = a |u|^2."""
    with given(a > 0, r0 > 0, rax0 * a == r0, usqax == a * usq, w * r0 + usq * r0 / 2 == 1, 2 * a * w == 1, example=_EX):
        return show(2 - usqax * rax0 == rax0)


# ------------------------------------------------------------ step 3: D and lambda


@theorem
def the_tide_coefficient_in_95_units():
    """R = a Rax, D = Rax/2, lam D^3 = 2 g give lam R^3 = 16 g a^3."""
    with given(a > 0, Rax > 0, R == a * Rax, 2 * D == Rax, lam * D * D * D == 2 * g, example=_EX):
        return show(lam * R * R * R == 16 * g * a * a * a)


@theorem
def the_minimum_of_the_clock_is_inside_the_window():
    """sc = a^(3/2) > 0 and tm <= 6.53 axis units give sc tm < 7 sc: inside [t0, t0 + 7 a^(3/2)]."""
    with given(sc > 0, sc * sc == a * a * a, tm >= 0, tm <= exact("653/100"), example=_EX):
        return show(sc * tm < 7 * sc, using=[sc * (7 - tm)])


# ------------------------------------------------------------ step 4: multiply the hit test by a
# From here on each theorem takes as given only facts that are given to the lemma itself, and calls the
# theorems before it inside its body. So the chain is checked by the program, not glued by reading.

_TIDE = [a > 0, Rax > 0, R == a * Rax, 2 * D == Rax, lam * D * D * D == 2 * g]
_HIT = [rm == a * rmax, rm >= 1, rmax <= 1 - e0 + 157 * lam, th * R * R * R == 2512 * g * a * a * a * a]
_FLOOR = [w > 0, 2 * a * w == 1, r0 >= 1, usq >= 0, w * r0 + usq * r0 / 2 == 1, g > 0]
_H12 = [x >= 0, x <= exact("1/4"), w >= exact("1/2") - x, p > 0, c1 > 0, C1 > 0, p * R >= c1 - 2 * C1 * p, 4 * C1 * p <= c1]


@theorem
def the_distance_to_the_third_body_is_positive():
    """R = a Rax with a, Rax > 0."""
    with given(*_TIDE, example=_EX):
        return show(R > 0, using=[a * Rax])


@theorem
def theta_is_157_a_lam():
    """theta = 2512 g a^4 / R^3 is 157 a lam, with R = 2 a D and lam D^3 = 2 g: 2512 = 157 * 16, and the factor a."""
    with given(*_TIDE, th * R * R * R == 2512 * g * a * a * a * a, example=_EX):
        return show(th == 157 * a * lam, using=[D > 0, a * a * a * D * D * D * (th - 157 * a * lam)])


@theorem
def periapsis_from_the_hit_test_in_95_units():
    """rm = a rmax >= 1 (the floor at t_m) and rmax <= 1 - e0 + 157 lam (3*), with theta = 157 a lam,
    give a (1 - e0) >= 1 - th. This is the step 'multiply (3*) by a'."""
    with given(*_TIDE, *_HIT, example=_EX):
        return show(
            a * (1 - e0) >= 1 - th,
            using=[theta_is_157_a_lam, a * rmax >= 1, a * (1 - e0 + 157 * lam - rmax)],
        )


@theorem
def the_axis_is_at_least_one_minus_theta():
    """a > 0, e0 >= 0 and a(1 - e0) >= 1 - th give a >= 1 - th. Needs only e0 >= 0, not which e0."""
    with given(*_TIDE, *_HIT, e0 >= 0, example=_EX):
        return show(a >= 1 - th, using=[periapsis_from_the_hit_test_in_95_units, a * e0])


@theorem
def theta_is_not_negative():
    """th R^3 = 2512 g a^4 with g, a, R > 0."""
    with given(*_TIDE, *_HIT, g > 0, example=_EX):
        return show(th >= 0, using=[theta_is_157_a_lam, a * lam, D > 0, lam * D * D * D])


@theorem
def the_energy_floor_from_the_axis_all_theta():
    """a >= 1/2, a >= 1 - th, 2 a w = 1, th >= 0 give w <= 1/2 + th, for every th >= 0."""
    with given(*_TIDE, *_HIT, e0 >= 0, *_FLOOR, example=_EX):
        # 1/2 + th - w = w (a - 1 + th) + th w (2 a - 1), using 2 a w = 1: no case split, no smallness of th.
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


# ------------------------------------------------------------ step 5: theta is cubic in p


@theorem
def the_distance_to_the_third_body_is_half_the_scale():
    """p R >= c1 - 2 C1 p (h12 (ii) times p) and 4 C1 p <= c1 give 2 p R >= c1."""
    with given(p > 0, C1 > 0, p * R >= c1 - 2 * C1 * p, 4 * C1 * p <= c1, example=_EX):
        return show(2 * p * R >= c1)


@theorem
def the_axis_to_the_fourth_is_at_most_sixteen():
    """0 < a <= 2 (from h12 (ii)) gives a^4 <= 16."""
    with given(a > 0, 2 * a * w == 1, x >= 0, x <= exact("1/4"), w >= exact("1/2") - x, example=_EX):
        return show(
            a * a * a * a <= 16,
            using=[the_axis_is_at_most_two, (2 - a) * a * a * a, (2 - a) * a * a * 2, (2 - a) * a * 4, (2 - a) * 8],
        )


@theorem
def the_periapsis_defect_is_cubic_in_p():
    """th R^3 = 2512 g a^4, a^4 <= 16, 2 p R >= c1 > 0 give th c1^3 <= 321536 g p^3 (8 * 2512 * 16)."""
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
    """c1^3 th <= 321536 g p^3 and w <= 1/2 + th give c1^3 (w - 1/2) <= 321536 g p^3: eps >= -1/2 - C0 p^3."""
    with given(*_TIDE, *_HIT, e0 >= 0, *_FLOOR, *_H12, example=_EX):
        return show(
            c1 * c1 * c1 * (w - exact("1/2")) <= 321536 * g * p * p * p,
            using=[
                the_periapsis_defect_is_cubic_in_p,
                the_energy_floor_from_the_axis_all_theta,
                c1 * c1 * c1 * (exact("1/2") + th - w),
            ],
        )


# ------------------------------------------------------------ step 6: e0 is the osculating e (J5 of round 3a)

qx, qy, qz, ux, uy, uz, rr = (unknown(n) for n in ("qx", "qy", "qz", "ux", "uy", "uz", "rr"))


@theorem
def the_eccentricity_vector_has_square_one_plus_two_eps_s_squared():
    """In 3 coordinates, mu = 1: s = q x u, A = u x s - q/r. Then |A|^2 = 1 + 2 eps |s|^2, eps = |u|^2/2 - 1/r.
    Written times r^2 (r > 0, r^2 = |q|^2) to stay polynomial."""
    sx, sy, sz = qy * uz - qz * uy, qz * ux - qx * uz, qx * uy - qy * ux
    # r A = r (u x s) - q
    Ax = rr * (uy * sz - uz * sy) - qx
    Ay = rr * (uz * sx - ux * sz) - qy
    Az = rr * (ux * sy - uy * sx) - qz
    S2 = sx * sx + sy * sy + sz * sz
    U2 = ux * ux + uy * uy + uz * uz
    with given(rr > 0, rr * rr == qx * qx + qy * qy + qz * qz):
        return show(Ax * Ax + Ay * Ay + Az * Az == rr * rr + rr * rr * U2 * S2 - 2 * rr * S2)


@theorem
def the_osculating_eccentricity_is_e0():
    """e^2 = 1 - 2 w |s|^2 (95 units, the line above with eps = -w), |s|^2 = a |sax|^2, 2 a w = 1,
    e0^2 = 1 - |sax|^2 (hit-test Step 1), e, e0 >= 0 give e = e0. e is dimensionless."""
    with given(
        a > 0, 2 * a * w == 1, s2 == a * s2ax, e >= 0, e0 >= 0, e * e == 1 - 2 * w * s2, e0 * e0 == 1 - s2ax,
        example=_EX,
    ):
        return show(e == e0, using=[e * e == e0 * e0, (e - e0) * (e - e0), (e - e0) * (e + e0)])


# ------------------------------------------------------------ the named step not shown here


@theorem
def sibling_hit_test_star_in_axis_units():
    """Not shown here (J1). H0, H1+, H2 on [0, 7] axis units give t_m in [0, 6.53] with
    rmax = r(t_m) <= 1 - e0 + 157 lam, and e0 = sqrt(1 - |s0|^2) >= 0 with e0^2 = 1 - |s0|^2."""
    return sorry(
        "J1 r2-g6a-hit-test-contrapositive (3*): under rho = 1, hypothesis (1) at D = Rax/2 with lam <= 1/1000, "
        "and existence on [0,7], some t_m in [0, 6.53] has r(t_m) <= 1 - e0 + 157 lam; its clock step is "
        "r3-k7-clock-continuation (reduced)"
    )


# ------------------------------------------------------------ the lemma as one theorem


@theorem
def the_anchor_hit_test_in_95_units():
    """The lemma in one theorem. Givens: the 95-unit state at t0 and h12 (J3); the rescaling (J2); the output of
    (3*) in axis units (J1), at the minimum t_m, with the floor at t_m. Every step between is shown here, each
    sibling theorem's givens checked again from these. Conclusions: H0 holds for the rescaled state; t_m is in the
    window; a (1 - e) >= 1 - th for the osculating e; th c1^3 <= 321536 g p^3; c1^3 (-eps - 1/2) <= 321536 g p^3."""
    with given(
        # 95 units at t0, the floor, h12 (ii), p small
        a > 0,
        w > 0,
        2 * a * w == 1,
        r0 >= 1,
        usq >= 0,
        w * r0 + usq * r0 / 2 == 1,
        x >= 0,
        x <= exact("1/4"),
        w >= exact("1/2") - x,
        g > 0,
        p > 0,
        c1 > 0,
        C1 > 0,
        p * R >= c1 - 2 * C1 * p,
        4 * C1 * p <= c1,
        # the rescaling to axis units, D = Rax/2, lam = 2 g/D^3
        rax0 * a == r0,
        usqax == a * usq,
        s2 == a * s2ax,
        R == a * Rax,
        Rax > 0,
        2 * D == Rax,
        lam * D * D * D == 2 * g,
        sc > 0,
        sc * sc == a * a * a,
        # (3*) at t_m (J1), and the floor at t_m (rm = a rmax is the 95-unit pair gap there)
        tm >= 0,
        tm <= exact("653/100"),
        e0 >= 0,
        e0 * e0 == 1 - s2ax,
        rmax <= 1 - e0 + 157 * lam,
        rm == a * rmax,
        rm >= 1,
        # the osculating e of 95 units (J6) and the definition of theta
        e >= 0,
        e * e == 1 - 2 * w * s2,
        th * R * R * R == 2512 * g * a * a * a * a,
        example=_EX,
    ):
        return (
            show(a >= exact("1/2"), using=[the_axis_is_at_least_one_half])
            and show(a <= 2, using=[the_axis_is_at_most_two])
            and show(2 - usqax * rax0 == rax0, using=[the_rescaled_inverse_axis_is_one])
            and show(sc * tm < 7 * sc, using=[the_minimum_of_the_clock_is_inside_the_window])
            and show(
                a * (1 - e) >= 1 - th,
                using=[periapsis_from_the_hit_test_in_95_units, the_osculating_eccentricity_is_e0],
            )
            and show(a >= 1 - th, using=[the_axis_is_at_least_one_minus_theta])
            and show(w <= exact("1/2") + th, using=[the_energy_floor_from_the_axis_all_theta])
            and show(th * c1 * c1 * c1 <= 321536 * g * p * p * p, using=[the_periapsis_defect_is_cubic_in_p])
            and show(c1 * c1 * c1 * (w - exact("1/2")) <= 321536 * g * p * p * p, using=[the_floor_in_terms_of_c0])
        )

@theorem
def the_lemma_with_its_open_step():
    """The lemma, waiting on (3*): the one-theorem conversion above, and the sibling step it takes as given."""
    return sibling_hit_test_star_in_axis_units() and the_anchor_hit_test_in_95_units()


# ------------------------------------------------------------ rational negative controls (exact arithmetic)
# a = 2, R = 500 (95 units), gamma = 1. With D = R/(2a): 157 a lam = 2512 g a^4 / R^3.
_a, _R, _g = exact(2), exact(500), exact(1)
_D = _R / (2 * _a)
_lam = 2 * _g / (_D * _D * _D)
_th = 2512 * _g * _a**4 / _R**3
assert 157 * _a * _lam == _th
# the wrong D = R/a (no factor 2) gives a theta 8 times smaller
_Dw = _R / _a
assert 157 * _a * 2 * _g / (_Dw * _Dw * _Dw) == _th / 8, "D = R/a must miss by the factor 8"
# forgetting the factor a (157 lam, not 157 a lam) is wrong at a = 2
assert 157 * _lam != _th, "forgetting the factor a must be rejected"
# using D = R/2 in 95 units (no rescaling of R) gives 2512 g a / R^3 ... wrong unless a = 1
_D95 = _R / 2
assert 157 * _a * 2 * _g / (_D95 * _D95 * _D95) != _th, "D in 95 units must be rejected at a = 2"
# the constants
assert exact(157) * 16 == 2512 and exact(8) * 2512 * 16 == 321536
# a Kepler orbit (no tide, lam = 0) with a = 2, e = 1/2: a(1-e) = 1 is the floor, theta = 0; the floor holds.
_ak, _ek = exact(2), exact(1) / 2
assert _ak * (1 - _ek) >= 1 and -1 / (2 * _ak) >= exact("-1/2")
