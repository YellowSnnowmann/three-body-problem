"""The joins under `above_zero_energy_someone_leaves` and `a_later_hit_is_decided_too`.

The inventory residuals are f-foundations-r15 and f-foundations-r16. This leaf attacks four joins
of r15 and r16 directly, and the fifth — that the code of the tests computes the named formulas —
by hand in the `.md`:

r15 (top of `fact_someone_leaves.totum.py`):
  V1. the vector facts: r' and r'' of a pair, in the coordinates, and that each r'' is at least
      minus the sum of the three pulls. This is what the `throughout` of
      `distances_that_outrun_gravity_grow_for_ever` takes.
r16 (top of `fact_the_pair_returns.totum.py`):
  V2. that h and c are the pair's energy and spin and change by at most |v||f| and r|f| (the
      "h/c push bound"), with h' = v.f and c' = (x x v).(x x f)/c;
  V3. that the three cases B, N, F of the moment t cover every one;
  V4. the `d / 2000` clearance arithmetic.

Every algebra step here is a checked statement. The one join that is not algebra — that the code
of the tests computes the named formulas — cannot be a totum claim over the theorems' unknowns:
the tests branch on the interval accessors `.least` / `.most` of `Quantity`, which the symbolic
number `Unknown` does not have. Part 0 states that type fact and gives the machine evidence; this
is why the join is made by hand, not an obstruction. Section 2 of the `.md` gives the hand proof:
each test's expressions are the named formulas, its branches are the named conjunction or
existential, and each bound decision is sound because `Quantity`'s intervals enclose the true
values. That last is the library's own property, used by every numeric proof in the repo.

No float run is used. Every number below is an exact fraction. No H dependency. Uses no Lean, and
does not modify totum or any existing leaf.
"""

from totum import *

_fates = use("../three_body_fates")

# ================================================================================================
# 0. Why the code join is by hand: the tests cannot be given a symbolic body.
# ================================================================================================

# The tests (`for_ever_parting.all_part`, `leaves_a_loose_pair`, `never_this_near`;
# `tree_escapes_sooner.every_hold`) branch on `Quantity`'s `.least` / `.most` / `.error`, and on
# `three_body_fates.body`'s `size.error` check. The only symbolic number totum has, `Unknown`,
# has none of them. So a body whose place and velocity are the theorems' unknowns cannot be built,
# and the tests' yes is not a claim about the unknowns. That makes the code join a hand join; the
# hand proof of the control flow is section 2 of the `.md`, and its bound decisions rest on the
# library's interval arithmetic, which encloses the true values.
try:
    _fates.body(
        unknown("m", "kg", above=0),
        [unknown("x", "m"), unknown("y", "m")],
        [unknown("u", "m/s"), unknown("w", "m/s")],
    )
    _a_symbolic_body_is_built = True
except (AttributeError, ChemError):
    _a_symbolic_body_is_built = False

_symbolic = unknown("a fixed symbolic number", "m", above=0)
# A fact about the language, not a claim about a number: read here, so the theorem below speaks
# of no unknown (totum ADR 67).
_symbolic_has_no_bounds = not any(hasattr(_symbolic, word) for word in ("error", "least", "most"))


@theorem
def the_tests_do_not_take_a_symbolic_body():
    """Evidence for the hand join: `body` refuses a symbolic body, and `Unknown` has no `.least`.

    This is not a proof of the hand join (that is section 2 of the `.md`); it is the run that shows
    why the join is by hand: `body` needs `size.error`, and `Unknown` has no `error`, `least`,
    `most`, or `value`.
    """
    return (
        not _a_symbolic_body_is_built
        and _symbolic_has_no_bounds
        and hasattr(quantity("1 m"), "least")
        and hasattr(quantity("1 m"), "most")
    )


# ================================================================================================
# 1. r15. The vector facts: r', r'', and that r'' is at least minus the sum of the pulls.
# ================================================================================================

# The arrow of a pair: place x, velocity v, acceleration a, each in three directions.
_x = [unknown(f"x{k}", "m") for k in range(3)]
_v = [unknown(f"v{k}", "m/s") for k in range(3)]
_a = [unknown(f"a{k}", "m/s^2") for k in range(3)]

_S = sum(xk**2 for xk in _x)  # |x|^2
_V = sum(vk**2 for vk in _v)  # |v|^2
_P = sum(ak**2 for ak in _a)  # |a|^2
_U = sum(_x[k] * _v[k] for k in range(3))  # x . v
_A = sum(_x[k] * _a[k] for k in range(3))  # x . a
_r = sqrt(_S)  # |x|
_pa = sqrt(_P)  # |a|
_turn = (
    (_x[0] * _v[1] - _x[1] * _v[0]) ** 2
    + (_x[0] * _v[2] - _x[2] * _v[0]) ** 2
    + (_x[1] * _v[2] - _x[2] * _v[1]) ** 2
)  # |x x v|^2
_c = sqrt(_turn)  # |x x v|
_rates1 = [(_x[k], _v[k]) for k in range(3)]
_rates2 = _rates1 + [(_v[k], _a[k]) for k in range(3)]
_r1 = [(0, 0, 0), (1, 0, 0), (0, 0, 0)]  # a probe direction


def _probe(rx, rv, ra):
    return (
        [_x[k] == exact(rx[k]) * quantity("1 m") for k in range(3)]
        + [_v[k] == exact(rv[k]) * quantity("1 m/s") for k in range(3)]
        + [_a[k] == exact(ra[k]) * quantity("1 m/s^2") for k in range(3)]
    )


_X1 = _probe((1, 0, 0), (0, 1, 0), (1, 0, 0))  # r = 1, v across, a along x


@theorem
def the_distance_rate_is_the_projection():
    """r' = x.v / r, the rate of r = |x|, in the coordinates."""
    with given(_r > 0, example=_X1):
        rp = change(_r, _rates1)
        return show(rp == _U / _r)


@theorem
def the_distance_second_rate_is_the_along_rate():
    """r'' = (|v|^2 - r'^2)/r + (x.a)/r, the rate of r'."""
    with given(_r > 0, example=_X1):
        rp = change(_r, _rates1)
        rpp = change(rp, _rates2)
        return show(rpp == (_V - rp**2) / _r + _A / _r)


@theorem
def the_across_speed_squared_never_below_zero():
    """|v|^2 - r'^2 = |x x v|^2 / |x|^2 = c^2 / S, so r'' >= (x.a)/r."""
    with given(_r > 0, example=_X1):
        return show(_turn / _S == _V - _U**2 / _S) and show(_turn >= 0)


@theorem
def the_lagrange_square_for_the_along_and_the_norm():
    """S P - A^2 = |x x a|^2, so (x.a)^2 <= |x|^2 |a|^2."""
    cross = (
        (_x[1] * _a[2] - _x[2] * _a[1]) ** 2
        + (_x[2] * _a[0] - _x[0] * _a[2]) ** 2
        + (_x[0] * _a[1] - _x[1] * _a[0]) ** 2
    )
    return show(cross == _S * _P - _A**2) and show(_S * _P - _A**2 >= 0)


@theorem
def the_along_pull_is_at_least_minus_the_norm():
    """(x.a)/r >= -|a|, from (x.a)^2 <= |x|^2 |a|^2 and r > 0."""
    with given(_r > 0, _pa >= 0, _S * _P - _A**2 >= 0, example=_X1):
        return show(_A / _r >= -_pa)


# The three pulls on one pair: the pull of the two on each other, along the pair, and the pull of
# the third on each. Their magnitudes are q_own, q_other, q_other at the moment of the test.
_first = [[unknown(f"g{k}{n}", "m/s^2") for k in range(3)] for n in range(3)]
_gn = [sum(_first[n][k] ** 2 for k in range(3)) for n in range(3)]
_gtot = [sum(_first[n][k] for n in range(3)) for k in range(3)]
_gT = sum(gk**2 for gk in _gtot)
_qown, _qother, _qthird = (unknown(f"q{n}", "m/s^2", above=0) for n in range(3))
_gdot01 = sum(_first[0][k] * _first[1][k] for k in range(3))
_gdot02 = sum(_first[0][k] * _first[2][k] for k in range(3))
_gdot12 = sum(_first[1][k] * _first[2][k] for k in range(3))


@theorem
def a_dot_is_at_most_the_product_of_norms():
    """p.q <= |p||q|, from the Lagrange square |p|^2|q|^2 - (p.q)^2 = |p x q|^2 >= 0."""
    cross = (
        (_first[0][1] * _first[1][2] - _first[0][2] * _first[1][1]) ** 2
        + (_first[0][2] * _first[1][0] - _first[0][0] * _first[1][2]) ** 2
        + (_first[0][0] * _first[1][1] - _first[0][1] * _first[1][0]) ** 2
    )
    with given(_gn[0] * _gn[1] - _gdot01**2 == cross, cross >= 0):
        return show(sqrt(_gn[0]) * sqrt(_gn[1]) >= _gdot01)


@theorem
def the_norm_of_the_three_pulls_is_at_most_their_sum():
    """|pull + pull + pull| <= q_own + q_other + q_third, from the three pairwise Cauchy bounds."""
    with given(
        sqrt(_gn[0]) <= _qown,
        sqrt(_gn[1]) <= _qother,
        sqrt(_gn[2]) <= _qthird,
        _gdot01 <= _qown * _qother,
        _gdot02 <= _qown * _qthird,
        _gdot12 <= _qother * _qthird,
        example=[
            _first[0][0] == quantity("1 m/s^2"),
            _first[0][1] == quantity("0 m/s^2"),
            _first[0][2] == quantity("0 m/s^2"),
            _first[1][0] == quantity("0 m/s^2"),
            _first[1][1] == quantity("1 m/s^2"),
            _first[1][2] == quantity("0 m/s^2"),
            _first[2][0] == quantity("0 m/s^2"),
            _first[2][1] == quantity("0 m/s^2"),
            _first[2][2] == quantity("1 m/s^2"),
            _qown == quantity("1 m/s^2"),
            _qother == quantity("1 m/s^2"),
            _qthird == quantity("1 m/s^2"),
        ],
    ):
        return show(
            _qown + _qother + _qthird >= sqrt(_gT),
            using=[_gT == _gn[0] + _gn[1] + _gn[2] + 2 * (_gdot01 + _gdot02 + _gdot12)],
        )


@theorem
def the_second_rate_is_at_least_minus_the_sum_of_the_pulls():
    """r'' >= -(q_own + q_other + q_third): the `throughout` of
    `distances_that_outrun_gravity_grow_for_ever`, from the three steps above.

    r'' = (V - r'^2)/r + (x.a)/r, V - r'^2 >= 0, (x.a)/r >= -|a|, and |a| <= the sum of the pull
    magnitudes. So the sum of the pulls plus r'' is at least zero.
    """
    with given(_r > 0, example=_X1):  # noqa: SIM117 (the inner claims divide by r)
        with given(
            _V - _U**2 / _S >= 0,
            _A / _r >= -_pa,
            _pa <= _qown + _qother + _qthird,
            example=[
                *_X1,
                _qown == quantity("1 m/s^2"),
                _qother == quantity("1 m/s^2"),
                _qthird == quantity("1 m/s^2"),
            ],
        ):
            return show((_V - _U**2 / _S) / _r + _A / _r + (_qown + _qother + _qthird) >= 0)


# ================================================================================================
# 2. r16. The h/c push bound: h' = v.f and c' = (x x v).(x x f)/c, and their sizes.
# ================================================================================================

# The pair, with the third body far: the acceleration of the pair's arrow splits into its own pull
# (along the arrow) and the push f of the third. The energy h and spin c are for one unit of the
# pair's mass. g = G (m1 + m2) is the strength of their own pull.
_f = [unknown(f"f{k}", "m/s^2") for k in range(3)]  # the push of the third
_g = unknown("g", "m^3 s^-2", above=0)  # G (m1 + m2)
_F = sum(fk**2 for fk in _f)  # |f|^2
_pv = sqrt(_V)  # |v|
_pf = sqrt(_F)  # |f|
_VF = sum(_v[k] * _f[k] for k in range(3))  # v . f
_cross_xv = [
    _x[1] * _v[2] - _x[2] * _v[1],
    _x[2] * _v[0] - _x[0] * _v[2],
    _x[0] * _v[1] - _x[1] * _v[0],
]  # x x v
_cross_xf = [
    _x[1] * _f[2] - _x[2] * _f[1],
    _x[2] * _f[0] - _x[0] * _f[2],
    _x[0] * _f[1] - _x[1] * _f[0],
]  # x x f
_cross_xa = [
    _x[1] * _a[2] - _x[2] * _a[1],
    _x[2] * _a[0] - _x[0] * _a[2],
    _x[0] * _a[1] - _x[1] * _a[0],
]  # x x a
_xf2 = sum(_cross_xf[k] ** 2 for k in range(3))  # |x x f|^2
_cxf = sum(_cross_xv[k] * _cross_xf[k] for k in range(3))  # (x x v) . (x x f)
_CXA = sum(_cross_xv[k] * _cross_xa[k] for k in range(3))  # (x x v) . (x x a)
_X2 = (
    _probe((1, 0, 0), (0, 1, 0), (-1, 0, 1))
    + [_f[k] == exact((0, 0, 1)[k]) * quantity("1 m/s^2") for k in range(3)]
    + [_g == quantity("1 m^3 s^-2")]
)


@theorem
def the_pair_energy_rate_is_the_push_alone():
    """h' = v.f, with h = |v|^2/2 - g/r and a = f - g x/r^3: the own pull changes nothing."""
    with given(_r > 0, example=_X2):
        own = [_a[k] == _f[k] - _g * _x[k] / _r**3 for k in range(3)]
        with given(*own, example=_X2):
            h = _V / 2 - _g / _r
            hp = change(h, _rates2)
            return show(hp == _VF)


@theorem
def the_pair_spin_rate_is_the_push_alone():
    """c' = (x x v).(x x f)/c, since x x (g x/r^3) = 0."""
    with given(_r > 0, _c > 0, example=_X2):
        own = [_a[k] == _f[k] - _g * _x[k] / _r**3 for k in range(3)]
        with given(*own, example=_X2):
            cp = change(_c, _rates2)
            return show(cp == _cxf / _c, using=[_cross_xa[k] == _cross_xf[k] for k in range(3)])


@theorem
def the_push_moves_the_energy_by_at_most_this():
    """|h'| = |v.f| <= |v||f|, from (v.f)^2 <= |v|^2 |f|^2."""
    with given(_pv >= 0, _pf >= 0, _VF**2 <= _V * _F, example=_X2):
        return show(_pv * _pf >= _VF) and show(_pv * _pf >= -_VF)


@theorem
def the_cross_norm_is_lagrange():
    """|x x f|^2 = |x|^2 |f|^2 - (x.f)^2, so |x x f| <= |x||f|."""
    w = sum(_x[k] * _f[k] for k in range(3))
    return show(_S * _F - w**2 == _xf2) and show(_xf2 <= _S * _F)


@theorem
def the_cross_dot_is_cauchy():
    """((x x v).(x x f))^2 <= |x x v|^2 |x x f|^2 = c^2 xf2, the Lagrange square of the crosses."""
    u, w = _cross_xv, _cross_xf
    cross2 = (
        (u[1] * w[2] - u[2] * w[1]) ** 2
        + (u[2] * w[0] - u[0] * w[2]) ** 2
        + (u[0] * w[1] - u[1] * w[0]) ** 2
    )
    return show(cross2 == _turn * _xf2 - _cxf**2) and show(_turn * _xf2 - _cxf**2 >= 0)


@theorem
def the_cross_dot_is_at_most_the_product_of_norms():
    """|(x x v).(x x f)| <= c |x x f|, from the Cauchy square."""
    with given(_c > 0, _turn == _c**2, _xf2 >= 0, _turn * _xf2 - _cxf**2 >= 0, example=_X2):
        return show(_c * sqrt(_xf2) >= _cxf) and show(_c * sqrt(_xf2) >= -_cxf)


@theorem
def the_cross_norm_is_at_most_the_product():
    """|x x f| <= |x||f|, from |x x f|^2 <= |x|^2 |f|^2."""
    with given(_xf2 <= _S * _F, _S * _F >= 0, example=_X2):
        return show(_r * _pf >= sqrt(_xf2))


@theorem
def the_push_moves_the_spin_by_at_most_this():
    """|c'| = |(x x v).(x x f)|/c <= |x||f|."""
    with given(
        _c > 0,
        _turn == _c**2,
        _xf2 >= 0,
        _turn * _xf2 - _cxf**2 >= 0,
        _xf2 <= _S * _F,
        _S * _F >= 0,
        example=_X2,
    ):
        return show(
            _r * _pf >= _cxf / _c,
            using=[
                the_cross_dot_is_at_most_the_product_of_norms,
                the_cross_norm_is_at_most_the_product,
            ],
        ) and show(
            _r * _pf >= -_cxf / _c,
            using=[
                the_cross_dot_is_at_most_the_product_of_norms,
                the_cross_norm_is_at_most_the_product,
            ],
        )


@theorem
def the_square_of_r_r_is_the_parabola():
    """(r r')^2 = (x.v)^2 = 2 h r^2 + 2 g r - c^2, with h = |v|^2/2 - g/r and c = |x x v|."""
    with given(_r > 0, example=_X2):
        h = _V / 2 - _g / _r
        return show(2 * h * _r**2 + 2 * _g * _r - _c**2 == _U**2)


# ================================================================================================
# 3. r16. The three cases of the moment, and the d / 2000 clearance.
# ================================================================================================


@theorem
def the_three_cases_of_the_moment_cover_every_one():
    """B, N, F cover every moment: exactly one case of the parent's analysis is taken.

    This is the partition of the general theorem's **case analysis** at a late moment, not the
    control flow of `never_this_near` (which is one test, not three branches). B is
    P_t(d) < -Delta_t; N is B failing and P_t(d1) < 7 mu / 8; F is both failing, i.e.
    P_t(d1) >= 7 mu / 8. Since N is reached only when B fails, B, N, F are the three cells of this
    split, and they partition the four truth values of the two comparisons. (That each comparison is
    a trichotomy of real numbers is arithmetic; this checks the partition of the case analysis over
    them.)
    """
    taken = []
    for low in (True, False):  # P_t(d) < -Delta_t
        for first_below in (True, False):  # P_t(d1) < 7 mu / 8
            is_b = low
            is_n = (not low) and first_below
            is_f = (not low) and (not first_below)
            taken.append(int(is_b) + int(is_n) + int(is_f))
    return taken == [1, 1, 1, 1]


@theorem
def the_combined_error_below_d_over_2000_gives_the_clearance():
    """The parent's clearance arithmetic: if `_no_nearer_than` holds `255/256` of the solver's
    `root`, the held length `|p|` is at least `root`, the true `r` is within `u` of `|p|`, and
    `u <= d / 2000`, then `r > 1003 d / 1000`.

    This is the same chain as `fact_the_pair_returns.a_step_that_is_passed_never_came_within_1003_
    thousandths`, with its `root <= held` step: `255/256 root >= d` and `root <= |p|` give
    `|p| >= 256 d / 255`, so `r >= |p| - u >= 256 d / 255 - d / 2000 > 1003 d / 1000`. The bits
    that make `u <= d / 2000` come from
    `settled_by_proof.enough_bits_keep_every_error_below_any_margin`, read.
    """
    root = unknown("root", "m", above=0)
    held = unknown("|p|", "m", above=0)
    off = unknown("u", "m", above=0)
    true = unknown("r", "m")
    size = unknown("d", "m", above=0)
    with given(
        exact("255/256") * root >= size,
        root <= held,
        true >= held - off,
        off <= size / 2000,
        example=[
            size == quantity("1 m"),
            root == quantity("2 m"),
            held == quantity("2 m"),
            off == exact("1/4000") * quantity("1 m"),
            true == quantity("2 m"),
        ],
    ):
        return show(true > exact("1003/1000") * size)


# ================================================================================================
# 4. The joins of this leaf, together.
# ================================================================================================


@theorem
def the_non_code_joins_of_r15_and_r16_are_checked():
    """r15's vector facts and r16's h/c push bound, the case partition, and clearance, together.

    The code join is not here: it is the hand proof in section 2 of the `.md`.
    """
    return (
        the_tests_do_not_take_a_symbolic_body()
        and the_distance_rate_is_the_projection()
        and the_distance_second_rate_is_the_along_rate()
        and the_across_speed_squared_never_below_zero()
        and the_lagrange_square_for_the_along_and_the_norm()
        and the_along_pull_is_at_least_minus_the_norm()
        and a_dot_is_at_most_the_product_of_norms()
        and the_norm_of_the_three_pulls_is_at_most_their_sum()
        and the_second_rate_is_at_least_minus_the_sum_of_the_pulls()
        and the_pair_energy_rate_is_the_push_alone()
        and the_pair_spin_rate_is_the_push_alone()
        and the_push_moves_the_energy_by_at_most_this()
        and the_cross_norm_is_lagrange()
        and the_cross_dot_is_cauchy()
        and the_cross_dot_is_at_most_the_product_of_norms()
        and the_cross_norm_is_at_most_the_product()
        and the_push_moves_the_spin_by_at_most_this()
        and the_square_of_r_r_is_the_parabola()
        and the_three_cases_of_the_moment_cover_every_one()
        and the_combined_error_below_d_over_2000_gives_the_clearance()
    )
