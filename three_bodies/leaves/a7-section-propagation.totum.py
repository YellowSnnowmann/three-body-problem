from totum import *

# Lemma a7-section-propagation: exact checks of the toy parts, and the named sorries.
#
# JOINS BY READING (no program checks them):
#   J1. Validated Taylor-model integration converges. Lohner, Makino-Berz, Tucker: from
#       memory, NOT read. Since 2026-12-17 `validated_enclosure_converges` is no
#       sorry of its own: it calls the (E) half of b4-f-foundations-validated-tracking
#       (VT), J5 below.
#   J2. Tarski-Seidenberg is used through a6 (not re-proved here).
#   J3. That the real B certificates are sets Omega of the shape used below
#       is a hypothesis of the lemma, not shown.
#   J4. The toy is planar Kepler with G m = 1. It stands for the exact conserved
#       quantities E and L of the three-body flow. It is not the three-body flow.
#   J5. (2026-12-17) VT's (E), its md sections 1 and 2, states J1: boxes that
#       contain the true flow (VT's J1 Picard-Lindelof, J2 interval inclusion, J3
#       Taylor remainder, all named sorries there) and whose width tends to 0 (the
#       mean value form: the guarded geometric recursion, checked there, with the
#       constants of VT's own joins H1 and H2, read there). Relied on, not re-read.
#   J6. (2026-12-17) For `transversal_first_crossing_enclosure`: the g, g-dot, t*,
#       the bracket [t-, t+], its midpoint c and the lower end lo of the enclosure of
#       g-dot are the letters of VT section 3 (s, d = c - t*, the half-width w); the
#       Newton box is symmetric about c (VT's H3); at c = t* the box is the point t*.
#       The bracket holds the first zero t* (g < 0 is certified on [0, t-]), and it
#       holds one zero only (the checked uniqueness of p1-certified-prefix, with VT's
#       J4 and J2), so the root that interval Newton isolates is t*.
#   J7. (2026-12-17) The section box is the state box at the left end of the Newton box
#       moved over it: each coordinate of the state has rate at most M in size there, M
#       the bound of the field on the a priori box (VT's J2), so the checked `lasts`
#       below applies to it; the precision is chosen first, fine enough for w <= eps/2
#       and for g's enclosure at the Newton midpoints to let the boxes reach
#       2 M d <= eps/2, and then the number of Newton steps that reach it.
#
# Sources for J5 to J7: VT's md sections 1 to 3 and p1-certified-prefix (read, repo).
# Moore, interval analysis: textbook, NOT read; nothing rests on it beyond VT's J2, J4, J5.

_vt = use("b4-f-foundations-validated-tracking")
_p1 = use("p1-certified-prefix")
#
# Toy 1 (conserved quantities are decided at the start). For planar Kepler
# with rational state (x, y, u, w): E = (u^2 + w^2)/2 - 1/r with r = sqrt(x^2+y^2),
# L = x w - y u. Test "L^2 < c" is a rational test at the start.


def L(x, y, u, w):
    return x * w - y * u


def E_plus_inv_r(x, y, u, w):
    """E + 1/r. We avoid r by squaring: E < 0 iff (u^2+w^2)/2 < 1/r."""
    return (u * u + w * w) / 2


def E_negative(x, y, u, w):
    """E < 0  iff  ((u^2+w^2)/2)^2 * (x^2+y^2) < 1  (both sides positive)."""
    k = (u * u + w * w) / 2
    return k > 0 and k * k * (x * x + y * y) < 1 or k == 0


@theorem
def angular_momentum_test_is_exact_at_start():
    """L^2 < c is a rational comparison. The state (1, 0, 0, 1) has L = 1."""
    return L(exact("1"), exact("0"), exact("0"), exact("1")) ** 2 < exact("2")


@theorem
def energy_sign_without_square_root():
    """(1,0,0,1) is the circular orbit: E = 1/2 - 1 < 0. Squared test agrees."""
    return E_negative(exact("1"), exact("0"), exact("0"), exact("1"))


@theorem
def energy_sign_second_rational_case():
    """With rational data (2, 0, 0, 1/2) the squared test gives k = 1/8,
    k^2 r^2 = 4/64 < 1, so E < 0. (E = 0 needs an irrational speed here.)"""
    return E_negative(exact("2"), exact("0"), exact("0"), exact("1/2"))


# Toy 2 (interval enclosure with a margin). Enclose p(y) = y1 - 1/2 on a box
# [lo, hi] by exact rational endpoints. The box lies in {p > 0} iff lo > 1/2.
# This is the decision a verifier makes once an enclosure of Phi(x0) is given.


def box_in_open_halfspace(lo, hi, c):
    return lo > c


@theorem
def box_inside_interior_decides():
    return box_in_open_halfspace(exact("3/5"), exact("4/5"), exact("1/2"))


@theorem
def box_touching_boundary_is_undecided():
    """A box with lo = 1/2 is not inside the open set; no finite refinement
    of a box that contains a boundary point can make it so."""
    return not box_in_open_halfspace(exact("1/2"), exact("4/5"), exact("1/2"))


@theorem
def validated_enclosure_converges():
    """For analytic f on a compact set avoiding collisions, validated Taylor steps of order p and
    size h give boxes containing the true flow whose width tends to 0 as the input box width, h
    and the rational precision tend to 0, on any fixed finite horizon.
    b4-s2-tail-b4-analytic-total-s2-and-parent-assembly calls it too (its J-F2).

    A sorry until 2026-12-17. It calls the (E) half of
    b4-f-foundations-validated-tracking: J1, J2 and J3 there (named sorries, already
    open in the tree), and its checked core: the Gronwall core, the closed form of
    the width recursion, the plain factor (why the mean value form is needed), the
    guard, and the guarded induction of the width bound. Joined by reading: J5."""
    return (
        _vt.picard_lindelof_local_existence_and_uniqueness()
        and _vt.the_interval_value_contains_the_range()
        and _vt.taylor_remainder_with_integral_form()
        and _vt.two_trajectories_drift_by_at_most_the_gronwall_factor()
        and _vt.the_width_recursion_has_the_geometric_closed_form()
        and _vt.the_plain_interval_factor_is_never_below_the_linear_growth()
        and _vt.the_guard_makes_the_preconditioned_recursion_geometric()
        and _vt.the_guarded_induction_gives_the_preconditioned_width_bound()
    )


@theorem
def a_certified_bracket_of_the_first_crossing_exists():
    """Step 1 of procedure P in section 4 of the .md, open here: the bracket.

    If g(phi_t(x0)) < 0 on [0, t*), g = 0 at t* with g-dot(t*) > 0, and no gap
    is 0 on [0, t*], then every fine enough validated enclosure gives rational
    t- < t* < t+ with g < 0 certified on [0, t-], g > 0 certified at t+, and a
    lower end lo > 0 of the enclosure of g-dot on [t-, t+]."""
    return sorry(
        "the certified bracket of a transversal first crossing: g-dot is continuous at t* "
        "and above 0 there, g < 0 on [0, t*), and the enclosures converge, so every fine "
        "enough validated enclosure has rational t- < t* < t+ with g < 0 certified on "
        "[0, t-], g > 0 certified at t+, and the enclosure of g-dot on [t-, t+] at least "
        "some lo > 0"
    )


# A coordinate z of the state over the Newton box: its rate v may be another number at each
# time, but stays within M in size (M bounds the field on the a priori box). Time runs from t-.
_t, _z, _v, _z0, _m = (unknown(n) for n in ("t", "z", "v", "z0", "M"))


@theorem
def a_coordinate_with_a_bounded_rate_moves_at_most_the_bound():
    """If z' = v and |v| <= M at every time, then z0 - M t <= z <= z0 + M t at every later
    time t of a path that starts at t = 0 with z = z0. Shown by `lasts`: both claims hold
    at the start, and their rates v + M and M - v are not below zero."""
    return lasts(
        [(_t, 1), (_z, _v)],
        always=[],
        never_falls=[_z - _z0 + _m * _t >= 0, _z0 + _m * _t - _z >= 0],
        throughout=[_v <= _m, _v >= -_m],
    )


@theorem
def the_section_box_is_as_narrow_as_asked():
    """A coordinate of the state box at the left end of the Newton box is [lo, hi], of width
    w = hi - lo. Over the Newton box of width d it moves at most M d either way (the theorem
    above), so the section box [lo - M d, hi + M d] has width w + 2 M d. With w <= eps/2 and
    2 M d <= eps/2 that is at most eps."""
    lo, hi, d, m, eps = (unknown(n) for n in ("lo", "hi", "d", "M", "eps"))
    with given(hi >= lo, d >= 0, m >= 0, eps > 0, hi - lo <= eps / 2, 2 * m * d <= eps / 2):
        return show((hi + m * d) - (lo - m * d) <= eps)


@theorem
def transversal_first_crossing_enclosure():
    """If g(phi_t(x0)) changes sign with g-dot > 0 at a unique first t*, interval
    Newton on a certified enclosure brackets t* and the section point.

    A sorry until 2026-12-17; now three steps (section 4 of the .md). The bracket is
    the narrower sorry above. Interval Newton on it is section 3 of
    b4-f-foundations-validated-tracking: a root exists (its J5), it is the only one
    (the checked uniqueness of p1-certified-prefix, with J4 and J2), every Newton box
    contains it (J4, J2 and the checked containment), and the boxes halve and shrink to
    it (checked). The section box: the state boxes narrow (validated_enclosure_converges),
    and a coordinate moves at most M d over the Newton box (checked), so the box is as
    narrow as asked (checked). Joined by reading: J6 and J7."""
    return (
        a_certified_bracket_of_the_first_crossing_exists()
        and _vt.intermediate_value_theorem_for_a_continuous_crossing()
        and _vt.mean_value_theorem_for_a_C1_crossing()
        and _vt.the_interval_value_contains_the_range()
        and _p1.transversal_crossing_is_unique_when_the_derivative_is_positive()
        and _vt.the_interval_newton_operator_contains_the_root_right()
        and _vt.the_interval_newton_operator_contains_the_root_left()
        and _vt.the_interval_newton_intersection_lies_in_one_half()
        and _vt.the_interval_newton_width_halves_at_every_step()
        and _vt.the_interval_newton_width_tends_to_zero()
        and validated_enclosure_converges()
        and a_coordinate_with_a_bounded_rate_moves_at_most_the_bound()
        and the_section_box_is_as_narrow_as_asked()
    )


@theorem
def boundary_equality_for_transcendental_images():
    """Phi(x0) on the boundary of Omega, with the boundary not given by exact
    integrals: no exact test is known (a1 to a4 do not apply)."""
    return sorry("open; named hand join H-bd in the .md")
