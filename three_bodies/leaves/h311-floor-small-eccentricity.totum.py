"""Scalar part of lemma h311 (small binary eccentricity from the distance floor).

Joined by reading (no program checks these):
- J2 (a). In the units of note 95: R = |Y|, r = |q|, P = Y.q, W = |V|, A = V.Y, b = V.q,
  d1 = |Y + beta q|, d2 = |Y - alpha q|, and r <= R/2. So |P| <= R r, |A| <= W R, |b| <= W r
  (`a_product_squared_is_at_most_the_sizes_squared`, then
  `a_product_is_at_most_the_product_of_the_sizes` with x, s, t read as each product and its sizes).
- J2 (b). y1 = R/d1 and y2 = R/d2, with u1, u2 of
  `the_dipole_terms_cancel_and_the_changes_are_small`: then y^2 (1 + u) = 1
  (`the_distances_and_products_expand_exactly`) and 4 (1 + u) >= 1, so the bounds of
  `one_over_a_root_stays_near_its_tangent` hold at (y1, u1) and (y2, u2). With
  e = y - 1 + u/2, g = y^3 - 1 + 3 u/2 and the sizes of u1, u2, they are the givens of
  `the_tide_from_its_two_remainders` and `the_cube_sums_from_their_remainders`.
- J2 (c). F = alpha/d1 + beta/d2 - 1/R = (alpha y1 + beta y2 - 1)/R, so by
  `the_sums_and_the_tide_in_the_ratios` and `the_tide_from_its_two_remainders`,
  -alpha beta r^2/(2 R^3) <= F <= (58/9) alpha beta r^2/R^3; Psi = lambda F with
  lambda alpha beta = gamma (note 95), so |Psi| <= 58 gamma r^2/(9 R^3).
- J2 (d). B = |V|^2/2 - K/R changes at B' = K V.dF/dY when Y'' = K grad U
  (`the_pull_on_the_outer_body` with s_ij = 1/|x_i - x_j|^3, `the_rate_of_the_binding`,
  `the_rate_of_the_tide_along_V`). As 1/d^3 = y^3/R^3, R^3 B'/K = -(A X + alpha beta b Z) and
  dF/dY = -(X Y + alpha beta Z q)/R^3 (`the_gradient_of_the_tide_is_this_vector`), with
  X = alpha y1^3 + beta y2^3 - 1 and Z = y1^3 - y2^3. `the_sums_and_the_tide_in_the_ratios` and
  `the_cube_sums_from_their_remainders` bound X and Z (cX, cZ), and `the_rate_from_the_cube_sums`
  and `the_gradient_size_from_the_cube_sums` give |B'| <= (1803/18) K alpha beta W r^2/R^4 and
  |dF/dY| <= (1803/18) alpha beta r^2/R^4.
- J3. B along the traverse is the B of `the_binding_moves_at_most_its_rate_bound_times_the_time`,
  with Bdot = B' and M = C_B p^9: |B'| = O(p^9) on the traverse is section 2's (J2'), from J2
  with |V| = O(p), R >= 1/(3 p^2) and r <= C0. Its claim at the end T of the traverse is the
  given B1 - B0 <= C_B p^9 T of `the_traverse_takes_time_at_least_c_d_p_to_the_minus_7`, whose
  ends -rho B = 6 d p^2 and d p^2 are those of the traverse (note 184 section 1). The window
  (since 2026-12-17): 7 inner units are 7 a^(3/2) physical units, a the osculating axis at the
  point, and a <= 2 there (section 3, (A): `inner_axis_is_one_plus_order_x`, from the energy and
  the tide alone, not from J1 or J3). So the window is at most 20 units, and T > 40 puts every
  point t of the traverse at least 20 units from one end
  (`the_window_fits_on_one_side_of_the_traverse`, with t measured from the start of the
  traverse); the window on that side lies in the traverse,
  hence in the safe prefix. T > 14 alone is too short: one side of every point needs
  T >= 14 a^(3/2), which is more than 14 for every a > 1.
- J1: note 89 (3), read, in the contrapositive at D = R/(2a). A named sorry. Since 2026-12-17 it
  is also h14's J1 and the base of h12's part (b), the same lemma: h14's `j1_note_89_3_is_read`
  calls this one, and the text names both forms.
- J4: the a priori bounds of note 184 section 1. Since 2026-12-17 they are h11's lemma
  (`h11_chain`), which states them with C0 = 3 W sqrt(2 W), W = 1 + lambda
  (`the_pair_size_and_its_spin_are_bounded`). It rests on the intermediate value theorem (J5 of
  b4-f-foundations-validated-tracking, a named textbook sorry). Read: h11's hypotheses hold
  here. The safe prefix is h11's (every gap at least 1, pair 12 closest), |E + 1/2| <= d p^2
  <= 1/6 for p^2 <= 1/6 (`the_energy_hypothesis_of_h11_holds`), and h11's p0 = c/(6 W) (with
  d <= 1 in place of its eta) depends only on the masses, so p1 can be taken below it.
The other theorems check the arithmetic that turns J1 and J2 into e = O(d p^2). No float is used.
"""

from totum import *

_h11 = use("h11-diameter-from-spin")


@theorem
def periapsis_inequality_bounds_a_times_e():
    """a(1-e) >= 1-th with th >= 0 gives a e <= a - 1 + th."""
    a, e, th = unknown("a"), unknown("e"), unknown("th")
    with given(a > 0, e >= 0, th >= 0, a * (1 - e) >= 1 - th):
        return show(a * e <= a - 1 + th)


@theorem
def inner_axis_is_one_plus_order_x():
    """a(1-2x) = 1, -1/4 <= x <= y <= 1/4 give 2/3 <= a <= 2 and a-1 <= 4y."""
    a, x, y = unknown("a"), unknown("x"), unknown("y")
    with given(x <= y, y <= exact("1/4"), x >= -exact("1/4"), y >= 0, a * (1 - 2 * x) == 1):
        return show(a <= 2) and show(a >= exact("2/3")) and show(a - 1 <= 4 * y)


@theorem
def eccentricity_is_order_d_p_squared():
    """x <= 7 d P, th <= 2 d P, a(1-2x)=1, a e <= a-1+th give e <= 60 d P (P = p^2)."""
    a, e, x, th, d, P = (unknown(n) for n in ("a", "e", "x", "th", "d", "P"))
    with given(
        d > 0,
        P > 0,
        e >= 0,
        x >= -exact("1/4"),
        x <= 7 * d * P,
        7 * d * P <= exact("1/4"),
        th >= 0,
        th <= 2 * d * P,
        a * (1 - 2 * x) == 1,
        a * e <= a - 1 + th,
    ):
        return show(e <= 60 * d * P)


@theorem
def the_note_89_constants_fit():
    """15*2.04 + 2.04^3 < 157/4 and 16*157 = 2512."""
    c = exact("2.04")
    return (15 * c + c**3 < exact("157/4")) and (16 * 157 == 2512)


@theorem
def outer_distance_from_spin_and_nonpositive_binding():
    """V^2 R^2 >= H^2 and V^2 R <= 2K give 2 K R >= H^2."""
    R, H, K, V2 = (unknown(n) for n in ("R", "H", "K", "V2"))
    with given(R > 0, H >= 0, K > 0, V2 * R * R >= H * H, V2 * R <= 2 * K):
        return show(H * H <= R * 2 * K)


@theorem
def note_89_condition_1_holds_for_large_R():
    """With D = R'/2 (R' = R/a): if R'/2 > 2.04 + 7 v + 2C/R'^2... checked as a scalar form.

    Put D = R'/2 and C = 49(1+g)/2. Condition (1) needs
    R' - 2.04 - 7v > D + C/D^2. Given C/D^2 <= 1/2 D this reduces to R'/4 > 2.04 + 7v.
    """
    Rp, v, D, CD2 = (unknown(n) for n in ("Rp", "v", "D", "CD2"))
    with given(D == Rp / 2, CD2 >= 0, CD2 <= D / 2, v >= 0, Rp / 4 > exact("2.04") + 7 * v):
        return show(Rp - exact("2.04") - 7 * v > D + CD2)


@theorem
def j1_periapsis_against_actual_distance():
    """note 89 (3), contrapositive, on a window of 7 inner units inside the safe prefix.

    Also h14's J1 (the same lemma, read in full there too), which calls this one."""
    return sorry(
        "J1: note 89 (3) is read, not re-derived: an actual pair distance >= floor on a "
        "window of 7 inner units (forward or backward) forces osculating periapsis >= "
        "1 - 2512 gamma a^4/R^3 given condition (1); as h14 reads it, a sufficient hit "
        "condition with its hypothesis (1) at D = R/(2a)"
    )


# -------------------------------------------------------------------------------------------------
# J2: the tide and the rate of the outer binding, for r <= R/2 (markdown section 2), in the units
# of note 95: alpha = m1/(m1+m2), beta = 1 - alpha, gamma = m3/(m1+m2), K = 1 + gamma and
# lambda = gamma/(alpha beta). Psi = lambda F with F = alpha/d1 + beta/d2 - 1/R, where R = |Y|,
# r = |q|, P = Y.q, d1 = |Y + beta q|, d2 = |Y - alpha q|; W = |V|, A = V.Y and b = V.q.
# The ratios y1 = R/d1 and y2 = R/d2 have y^2 (1 + u) = 1 with u1, u2 below, so y = (1 + u)^(-1/2);
# the second-order Taylor remainders of (1 + u)^(-1/2) and (1 + u)^(-3/2) are bounded exactly.
# The theorems below are about plain numbers; the module docstring says which formula each is.
# -------------------------------------------------------------------------------------------------
_y = unknown("y")  # R / d: one over a distance, in units of 1 / R
_v = unknown("u")  # (d^2 - R^2) / R^2, so that d^2 = R^2 (1 + u)
alpha, beta, gamma, outer_k = unknown("alpha"), unknown("beta"), unknown("gamma"), unknown("K")
big, small, offset = unknown("R"), unknown("r"), unknown("P")  # |Y|, |q|, Y.q
speed, along, across = unknown("W"), unknown("A"), unknown("b")  # |V|, V.Y, V.q
_y1, _y2, _u1, _u2 = unknown("y1"), unknown("y2"), unknown("u1"), unknown("u2")
_e1, _e2, _g1, _g2 = unknown("e1"), unknown("e2"), unknown("g1"), unknown("g2")
_sum, _gap = unknown("X"), unknown("Z")  # alpha y1^3 + beta y2^3 - 1 and y1^3 - y2^3
_cap_sum, _cap_gap = unknown("cX"), unknown("cZ")  # bounds on |X| and |Z|
_HALF = exact("1/2")
_CX = exact("574/9")  # |X| <= _CX alpha beta r^2/R^2
_CZ = exact("655/18")  # |Z| <= _CZ r/R
_CG = exact("2350/36")  # (94/9)(25/4)
_CV = exact("1803/18")  # _CX + _CZ: |B'| <= _CV K alpha beta |V| r^2/R^4


def _shape():
    """The masses and r <= R/2."""
    return [alpha > 0, beta > 0, alpha + beta == 1, big > 0, small > 0, 2 * small <= big]


def _a_shape():
    """Equal masses, R = 2, r = 1."""
    return [alpha == _HALF, beta == _HALF, big == 2, small == 1]


def _small_changes(u1, u2):
    """What `the_dipole_terms_cancel_and_the_changes_are_small` shows of u1 and u2."""
    return [
        alpha * u1 + beta * u2 == alpha * beta * small**2 / big**2,
        u1**2 <= exact("25/4") * beta**2 * small**2 / big**2,
        u2**2 <= exact("25/4") * alpha**2 * small**2 / big**2,
        u1 - u2 <= exact("5/2") * small / big,
        u1 - u2 >= -exact("5/2") * small / big,
    ]


def _its_changes():
    """u1 = 9/16 and u2 = -7/16 at P = 2 (Y = (2, 0, 0), q = (1, 0, 0)): d1 = 5/2, d2 = 3/2."""
    return [_u1 == exact("9/16"), _u2 == -exact("7/16")]


@theorem
def one_over_a_root_stays_near_its_tangent():
    """y = (1 + u)^(-1/2) with 1 + u >= 1/4: 0 <= y - 1 + u/2 <= (10/9) u^2, and
    0 <= y^3 - 1 + 3 u/2 <= (94/9) u^2.

    These are the second-order Taylor remainders of (1 + u)^(-1/2) and (1 + u)^(-3/2), shown
    exactly: as u = 1/y^2 - 1, y^2 (y - 1 + u/2) = (y - 1)^2 (2 y + 1)/2 and
    y^2 (y^3 - 1 + 3 u/2) = (y - 1)^2 (2 y^3 + 4 y^2 + 6 y + 3)/2. Both upper bounds are
    equalities at y = 2, the largest y that 1 + u >= 1/4 allows.
    """
    with given(_y > 0, _y**2 * (1 + _v) == 1, 4 * (1 + _v) >= 1):
        two = show(_y <= 2, using=[_y**2 <= 4])
        root = show(_y - 1 + _v / 2 >= 0) and show(
            _y - 1 + _v / 2 <= exact("10/9") * _v**2, using=[_y <= 2]
        )
        cube = show(_y**3 - 1 + 3 * _v / 2 >= 0) and show(
            _y**3 - 1 + 3 * _v / 2 <= exact("94/9") * _v**2, using=[_y <= 2]
        )
        return two and root and cube


@theorem
def the_dipole_terms_cancel_and_the_changes_are_small():
    """u1 = beta (2 P + beta r^2)/R^2 and u2 = alpha (alpha r^2 - 2 P)/R^2, with |P| <= R r:
    alpha u1 + beta u2 = alpha beta r^2/R^2, as the dipole terms 2 alpha beta P - 2 beta alpha P
    cancel. Each of 2 P + beta r^2, alpha r^2 - 2 P and 2 P + (beta - alpha) r^2 is at most
    5 R r/2 in size, so u1^2 <= 25 beta^2 r^2/(4 R^2), u2^2 <= 25 alpha^2 r^2/(4 R^2),
    |u1 - u2| <= 5 r/(2 R); and 4 (1 + u) >= 1 for both, as R - 2 beta r and R - 2 alpha r are
    not below zero: 4 R^2 (1 + u1) - R^2 = (R - 2 beta r)(3 R - 2 beta r) + 8 beta (P + R r)."""
    one = [*_a_shape(), offset == 2]
    with given(*_shape(), offset <= big * small, offset >= -big * small, example=one):
        u1 = beta * (2 * offset + beta * small**2) / big**2
        u2 = alpha * (alpha * small**2 - 2 * offset) / big**2
        bar = exact("5/2") * big * small
        first, second = 2 * offset + beta * small**2, alpha * small**2 - 2 * offset
        apart = 2 * offset + (beta - alpha) * small**2
        cancel = show(alpha * u1 + beta * u2 == alpha * beta * small**2 / big**2)
        square1 = u1**2 <= exact("25/4") * beta**2 * small**2 / big**2
        square2 = u2**2 <= exact("25/4") * alpha**2 * small**2 / big**2
        squares = show(square1, using=[first**2 <= bar**2])
        squares = squares and show(square2, using=[second**2 <= bar**2])
        near = show(u1 - u2 <= exact("5/2") * small / big, using=[apart <= bar]) and show(
            u1 - u2 >= -exact("5/2") * small / big, using=[apart >= -bar]
        )
        room1 = big - 2 * beta * small
        room2 = big - 2 * alpha * small
        rooms = [
            room1 >= 0,
            room1 * (room1 + 2 * big) >= 0,
            beta * (offset + big * small) >= 0,
            room2 >= 0,
            room2 * (room2 + 2 * big) >= 0,
            alpha * (big * small - offset) >= 0,
        ]
        quarter = show(4 * (1 + u1) >= 1, using=rooms[:3])
        quarter = quarter and show(4 * (1 + u2) >= 1, using=rooms[3:])
        return cancel and squares and near and quarter


@theorem
def the_tide_from_its_two_remainders():
    """Algebra: if 0 <= e1 <= 10 u1^2/9 and 0 <= e2 <= 10 u2^2/9, with the sizes of u1, u2, then
    alpha e1 + beta e2 - (alpha u1 + beta u2)/2 is in [-alpha beta r^2/(2 R^2),
    (58/9) alpha beta r^2/R^2], as 250/36 - 1/2 = 58/9."""
    one = [*_a_shape(), *_its_changes(), _e1 == 0, _e2 == 0]
    remainders = [_e1 >= 0, _e2 >= 0, _e1 <= exact("10/9") * _u1**2, _e2 <= exact("10/9") * _u2**2]
    with given(*_shape(), example=one), given(*_small_changes(_u1, _u2), *remainders, example=one):
        both = alpha * _e1 + beta * _e2 - (alpha * _u1 + beta * _u2) / 2
        caps = [
            _e1 <= exact("250/36") * beta**2 * small**2 / big**2,
            _e2 <= exact("250/36") * alpha**2 * small**2 / big**2,
        ]
        low = show(both >= -alpha * beta * small**2 / (2 * big**2))
        high = show(both <= exact("58/9") * alpha * beta * small**2 / big**2, using=caps)
        return low and high


@theorem
def the_cube_sums_from_their_remainders():
    """Algebra: if 0 <= g1 <= 94 u1^2/9 and 0 <= g2 <= 94 u2^2/9, with the sizes of u1, u2, then
    alpha g1 + beta g2 - (3/2)(alpha u1 + beta u2) is at most (574/9) alpha beta r^2/R^2 in size and
    g1 - g2 - (3/2)(u1 - u2) at most (655/18) r/R: -3/2 + 2350/36 = 574/9, and
    15/4 + 2350/72 = 655/18, as r/R <= 1/2."""
    one = [*_a_shape(), *_its_changes(), _g1 == 0, _g2 == 0]
    remainders = [_g1 >= 0, _g2 >= 0, _g1 <= exact("94/9") * _u1**2, _g2 <= exact("94/9") * _u2**2]
    with given(*_shape(), example=one), given(*_small_changes(_u1, _u2), *remainders, example=one):
        x = alpha * _g1 + beta * _g2 - 3 * (alpha * _u1 + beta * _u2) / 2
        z = _g1 - _g2 - 3 * (_u1 - _u2) / 2
        cx, cz = _CX * alpha * beta * small**2 / big**2, _CZ * small / big
        caps = [
            _g1 <= _CG * beta**2 * small**2 / big**2,
            _g2 <= _CG * alpha**2 * small**2 / big**2,
            _g1 <= _CG * small / (2 * big),
            _g2 <= _CG * small / (2 * big),
        ]
        up1 = [caps[0], beta**2 * small**2 / big**2 <= small / (2 * big), caps[2]]
        up2 = [caps[1], alpha**2 * small**2 / big**2 <= small / (2 * big), caps[3]]
        sums = show(x <= cx, using=caps[:2]) and show(x >= -cx)
        gaps = show(z <= cz, using=up1) and show(z >= -cz, using=up2)
        return sums and gaps


@theorem
def the_sums_and_the_tide_in_the_ratios():
    """Identities, with e = y - 1 + u/2 and g = y^3 - 1 + 3 u/2 at each ratio (alpha + beta = 1):
    alpha y1 + beta y2 - 1 = alpha e1 + beta e2 - (alpha u1 + beta u2)/2,
    alpha y1^3 + beta y2^3 - 1 = alpha g1 + beta g2 - (3/2)(alpha u1 + beta u2) and
    y1^3 - y2^3 = g1 - g2 - (3/2)(u1 - u2)."""
    e1, e2 = _y1 - 1 + _u1 / 2, _y2 - 1 + _u2 / 2
    g1, g2 = _y1**3 - 1 + 3 * _u1 / 2, _y2**3 - 1 + 3 * _u2 / 2
    with given(alpha + beta == 1):
        dipole = alpha * _u1 + beta * _u2
        tide = show(alpha * _y1 + beta * _y2 - 1 == alpha * e1 + beta * e2 - dipole / 2)
        cubes = show(alpha * _y1**3 + beta * _y2**3 - 1 == alpha * g1 + beta * g2 - 3 * dipole / 2)
        gap = show(_y1**3 - _y2**3 == g1 - g2 - 3 * (_u1 - _u2) / 2)
        return tide and cubes and gap


@theorem
def the_rate_from_the_cube_sums():
    """Algebra: |X| <= cX, |Z| <= cZ, |A| <= W R, |b| <= W r and K > 0 give
    |K (A X + alpha beta b Z)/R^3| <= K (W R cX + alpha beta W r cZ)/R^3. With
    cX = (574/9) alpha beta r^2/R^2 and cZ = (655/18) r/R this is
    (1803/18) K alpha beta W r^2/R^4."""
    one = [*_a_shape(), outer_k == 2, speed == 1, along == 2, across == 1, _sum == 0, _gap == 0]
    one += [_cap_sum == 1, _cap_gap == 1]
    sizes = [_sum <= _cap_sum, _sum >= -_cap_sum, _gap <= _cap_gap, _gap >= -_cap_gap]
    products = [along <= speed * big, along >= -speed * big]
    products += [across <= speed * small, across >= -speed * small]
    with given(*_shape(), outer_k > 0, speed >= 0, *sizes, *products, example=one):
        rate = outer_k * (along * _sum + alpha * beta * across * _gap) / big**3
        top = outer_k * (speed * big * _cap_sum + alpha * beta * speed * small * _cap_gap) / big**3
        steps = [
            along * _sum <= speed * big * _cap_sum,
            along * _sum >= -speed * big * _cap_sum,
            across * _gap <= speed * small * _cap_gap,
            across * _gap >= -speed * small * _cap_gap,
        ]
        bound = show(rate <= top, using=steps) and show(rate >= -top, using=steps)
        cx, cz = _CX * alpha * beta * small**2 / big**2, _CZ * small / big
        top_now = outer_k * (speed * big * cx + alpha * beta * speed * small * cz) / big**3
        rate_bound = _CV * outer_k * alpha * beta * speed * small**2 / big**4
        sums = show(top_now == rate_bound)
        quarter = show(rate_bound <= _CV / 4 * outer_k * speed * small**2 / big**4)
        return bound and sums and quarter


@theorem
def the_gradient_size_from_the_cube_sums():
    """Algebra: |X| <= cX, |Z| <= cZ and |P| <= R r give
    X^2 R^2 + 2 alpha beta X Z P + alpha^2 beta^2 Z^2 r^2 <= (cX R + alpha beta cZ r)^2. With the
    cX and cZ above, cX R + alpha beta cZ r = (1803/18) alpha beta r^2/R."""
    one = [*_a_shape(), _sum == 0, _gap == 0, offset == 2, _cap_sum == 1, _cap_gap == 1]
    sizes = [_sum <= _cap_sum, _sum >= -_cap_sum, _gap <= _cap_gap, _gap >= -_cap_gap]
    with given(*_shape(), offset <= big * small, offset >= -big * small, *sizes, example=one):
        steps = [
            _sum * _gap <= _cap_sum * _cap_gap,
            _sum * _gap >= -_cap_sum * _cap_gap,
            _sum * _gap * offset <= _cap_sum * _cap_gap * big * small,
            _sum**2 <= _cap_sum**2,
            _gap**2 <= _cap_gap**2,
        ]
        size = _sum**2 * big**2 + 2 * alpha * beta * _sum * _gap * offset
        size = size + alpha**2 * beta**2 * _gap**2 * small**2
        bound = show(size <= (_cap_sum * big + alpha * beta * _cap_gap * small) ** 2, using=steps)
        cx, cz = _CX * alpha * beta * small**2 / big**2, _CZ * small / big
        sums = show(cx * big + alpha * beta * cz * small == _CV * alpha * beta * small**2 / big)
        return bound and sums


# The vectors behind the names: Y, q, V in space, and the three positions x1, x2, x3 of note 95.
_yv = vector(*[unknown(f"Y{k}") for k in range(3)])
_qv = vector(*[unknown(f"q{k}") for k in range(3)])
_vv = vector(*[unknown(f"V{k}") for k in range(3)])
_av = vector(*[unknown(f"a{k}") for k in range(3)])
_cv = vector(*[unknown(f"c{k}") for k in range(3)])
_xv = [vector(*[unknown(f"x{j}{k}") for k in range(3)]) for j in (1, 2, 3)]
_size_a, _size_c, _dot_ac = unknown("s"), unknown("t"), unknown("x")  # |a|, |c|, a.c


def _on_the_axis(v, first):
    """The vector (first, 0, 0)."""
    return [v[0] == first, v[1] == 0, v[2] == 0]


def _away():
    """The masses, and the three distances |Y + beta q|, |Y - alpha q|, |Y| are not zero."""
    return [
        alpha > 0,
        beta > 0,
        alpha + beta == 1,
        norm_squared(_yv + _qv * beta) > 0,
        norm_squared(_yv - _qv * alpha) > 0,
        norm_squared(_yv) > 0,
    ]


def _vectors_example():
    """Equal masses, Y = (2, 0, 0) and q = (1, 0, 0)."""
    return [alpha == _HALF, beta == _HALF, *_on_the_axis(_yv, 2), *_on_the_axis(_qv, 1)]


def _distances():
    """d1 = |Y + beta q|, d2 = |Y - alpha q| and R = |Y|, as roots."""
    return (
        norm_squared(_yv + _qv * beta).square_root(),
        norm_squared(_yv - _qv * alpha).square_root(),
        norm_squared(_yv).square_root(),
    )


@theorem
def the_distances_and_products_expand_exactly():
    """|Y + beta q|^2 = R^2 + 2 beta P + beta^2 r^2 and
    |Y - alpha q|^2 = R^2 - 2 alpha P + alpha^2 r^2, so d^2 = R^2 (1 + u) with the u1, u2 of
    `the_dipole_terms_cancel_and_the_changes_are_small`; and V.(Y + beta q) = A + beta b,
    V.(Y - alpha q) = A - alpha b."""
    near1, near2 = _yv + _qv * beta, _yv - _qv * alpha
    sizes = norm_squared(_yv), dot(_yv, _qv), norm_squared(_qv)
    return (
        show(norm_squared(near1) == sizes[0] + 2 * beta * sizes[1] + beta**2 * sizes[2])
        and show(norm_squared(near2) == sizes[0] - 2 * alpha * sizes[1] + alpha**2 * sizes[2])
        and show(dot(_vv, near1) == dot(_vv, _yv) + beta * dot(_vv, _qv))
        and show(dot(_vv, near2) == dot(_vv, _yv) - alpha * dot(_vv, _qv))
    )


@theorem
def a_product_squared_is_at_most_the_sizes_squared():
    """Cauchy-Schwarz for two vectors: (a.c)^2 <= |a|^2 |c|^2, by Lagrange's identity
    |a x c|^2 = |a|^2 |c|^2 - (a.c)^2."""
    sizes = norm_squared(_av) * norm_squared(_cv)
    lagrange = norm_squared(cross(_av, _cv)) == sizes - dot(_av, _cv) ** 2
    return show(lagrange) and show(dot(_av, _cv) ** 2 <= sizes, using=[lagrange])


@theorem
def a_product_is_at_most_the_product_of_the_sizes():
    """-s t <= x <= s t for s, t >= 0 with x^2 <= s^2 t^2. Read with x = a.c, s = |a|, t = |c|
    (`a_product_squared_is_at_most_the_sizes_squared`) for Y, q (P), V, Y (A) and V, q (b)."""
    one = [_size_a == 1, _size_c == 1, _dot_ac == 1]
    with given(_size_a >= 0, _size_c >= 0, _dot_ac**2 <= _size_a**2 * _size_c**2, example=one):
        most = _size_a * _size_c
        apart = (_dot_ac - most) * (_dot_ac + most) > 0 * _dot_ac**2
        if _dot_ac > most:
            above = show(_dot_ac <= most, using=[apart])
            return above and show(_dot_ac >= -most)
        if _dot_ac < -most:
            below = show(_dot_ac >= -most, using=[apart])
            return below and show(_dot_ac <= most)
        return show(_dot_ac <= most) and show(_dot_ac >= -most)


@theorem
def the_rate_of_the_tide_along_V():
    """The rate of F = alpha/|Y + beta q| + beta/|Y - alpha q| - 1/|Y| as Y moves at V, q fixed:
    V.Y/R^3 - alpha V.(Y + beta q)/d1^3 - beta V.(Y - alpha q)/d2^3. So dF/dY is the vector
    Y/R^3 - alpha (Y + beta q)/d1^3 - beta (Y - alpha q)/d2^3."""
    near1, near2 = _yv + _qv * beta, _yv - _qv * alpha
    with given(*_away(), example=_vectors_example()):
        d1, d2, big_now = _distances()
        tide = alpha / d1 + beta / d2 - 1 / big_now
        rate = change(tide, [(_yv[k], _vv[k]) for k in range(3)])
        form = dot(_vv, _yv) / big_now**3 - alpha * dot(_vv, near1) / d1**3
        return show(rate == form - beta * dot(_vv, near2) / d2**3)


@theorem
def the_rate_of_the_binding():
    """B = |V|^2/2 - K/|Y| changes at K times the rate of `the_rate_of_the_tide_along_V`, when
    Y' = V and V' = K grad U = -K (alpha (Y + beta q)/d1^3 + beta (Y - alpha q)/d2^3)."""
    near1, near2 = _yv + _qv * beta, _yv - _qv * alpha
    with given(*_away(), outer_k > 0, example=[*_vectors_example(), outer_k == 2]):
        d1, d2, big_now = _distances()
        pull = (near1 * (-alpha / d1**3) + near2 * (-beta / d2**3)) * outer_k
        moves = [(_yv[k], _vv[k]) for k in range(3)] + [(_vv[k], pull[k]) for k in range(3)]
        binding = norm_squared(_vv) / 2 - outer_k / big_now
        rate = dot(_vv, _yv) / big_now**3 - alpha * dot(_vv, near1) / d1**3
        rate = rate - beta * dot(_vv, near2) / d2**3
        return show(change(binding, moves) == outer_k * rate)


@theorem
def the_pull_on_the_outer_body():
    """Y'' = K grad U by Newton's law in the units of note 95 (G = 1, masses alpha, beta, gamma):
    with Y = x3 - (alpha x1 + beta x2) and q = x2 - x1, x3 - x1 = Y + beta q, x3 - x2 = Y - alpha q,
    and Y'' = x3'' - alpha x1'' - beta x2'' = -K (alpha (x3 - x1) s13 + beta (x3 - x2) s23), where
    s_ij = 1/|x_i - x_j|^3: the pull of 1 and 2 on each other cancels."""
    x1, x2, x3 = _xv
    s12, s13, s23 = unknown("s12"), unknown("s13"), unknown("s23")
    with given(alpha + beta == 1, outer_k == 1 + gamma):
        a1 = (x2 - x1) * (beta * s12) + (x3 - x1) * (gamma * s13)
        a2 = (x1 - x2) * (alpha * s12) + (x3 - x2) * (gamma * s23)
        a3 = (x1 - x3) * (alpha * s13) + (x2 - x3) * (beta * s23)
        outer = a3 - a1 * alpha - a2 * beta
        pull = ((x3 - x1) * (alpha * s13) + (x3 - x2) * (beta * s23)) * (-outer_k)
        centre = x3 - (x1 * alpha + x2 * beta)
        sides = show(x3 - x1 == centre + (x2 - x1) * beta)
        sides = sides and show(x3 - x2 == centre - (x2 - x1) * alpha)
        return sides and all(show(outer[k] == pull[k]) for k in range(3))


@theorem
def the_gradient_of_the_tide_is_this_vector():
    """Y/R^3 - alpha (Y + beta q)/d1^3 - beta (Y - alpha q)/d2^3 = -(X Y + alpha beta Z q)/R^3 with
    X = alpha y1^3 + beta y2^3 - 1, Z = y1^3 - y2^3 and y = R/d; and the squared size of
    X Y + alpha beta Z q is X^2 R^2 + 2 alpha beta X Z P + alpha^2 beta^2 Z^2 r^2."""
    d1, d2, rr = unknown("d1"), unknown("d2"), unknown("R")
    one = [alpha == _HALF, beta == _HALF, d1 == 1, d2 == 1, rr == 1]
    with given(alpha > 0, beta > 0, alpha + beta == 1, d1 > 0, d2 > 0, rr > 0, example=one):
        y1, y2 = rr / d1, rr / d2
        x, z = alpha * y1**3 + beta * y2**3 - 1, y1**3 - y2**3
        grad = _yv / rr**3 - (_yv + _qv * beta) * (alpha / d1**3)
        grad = grad - (_yv - _qv * alpha) * (beta / d2**3)
        form = (_yv * x + _qv * (alpha * beta * z)) * (-1 / rr**3)
        same = all(show(grad[k] == form[k]) for k in range(3))
    sizes = norm_squared(_yv), dot(_yv, _qv), norm_squared(_qv)
    size = sizes[0] * _sum**2 + 2 * alpha * beta * _sum * _gap * sizes[1]
    size = size + alpha**2 * beta**2 * _gap**2 * sizes[2]
    square = show(norm_squared(_yv * _sum + _qv * (alpha * beta * _gap)) == size)
    return same and square


@theorem
def the_gradient_of_the_tide_is_order_r_squared_over_R_to_the_4():
    """|dF/dY| <= (1803/18) alpha beta r^2/R^4 for r <= R/2 and every masses (leaf h314, J6).

    dF/dY is the vector of `the_rate_of_the_tide_along_V`, equal to -(X Y + alpha beta Z q)/R^3
    with squared size (X^2 R^2 + 2 alpha beta X Z P + alpha^2 beta^2 Z^2 r^2)/R^6
    (`the_gradient_of_the_tide_is_this_vector`); `the_gradient_size_from_the_cube_sums` bounds it
    by ((1803/18) alpha beta r^2/R^4)^2. The joins J2 (b) to (d) of the module docstring read
    these at the ratios y = R/d.
    """
    return (
        the_distances_and_products_expand_exactly()
        and a_product_squared_is_at_most_the_sizes_squared()
        and a_product_is_at_most_the_product_of_the_sizes()
        and one_over_a_root_stays_near_its_tangent()
        and the_dipole_terms_cancel_and_the_changes_are_small()
        and the_cube_sums_from_their_remainders()
        and the_sums_and_the_tide_in_the_ratios()
        and the_rate_of_the_tide_along_V()
        and the_gradient_of_the_tide_is_this_vector()
        and the_gradient_size_from_the_cube_sums()
    )


@theorem
def j2_tide_is_order_p6_and_binding_changes_slowly():
    """J2: |Psi| <= C r^2/R^3 and |B'| <= C |V| r^2/R^4 for r <= R/2 (the dipole terms cancel),
    with C = 58 gamma/9 for Psi and C = 1803 K alpha beta/18, at most 1803 K/72, for B'.

    Shown for every masses and every shape with r <= R/2 by the theorems it calls, which work on
    plain numbers: -alpha beta r^2/(2 R^3) <= F <= (58/9) alpha beta r^2/R^3, so
    -gamma r^2/(2 R^3) <= Psi <= (58/9) gamma r^2/R^3 as lambda alpha beta = gamma. What the plain
    numbers are, and how the theorems join, is read (module docstring, J2 (a) to (d)).
    """
    return (
        the_distances_and_products_expand_exactly()
        and a_product_squared_is_at_most_the_sizes_squared()
        and a_product_is_at_most_the_product_of_the_sizes()
        and one_over_a_root_stays_near_its_tangent()
        and the_dipole_terms_cancel_and_the_changes_are_small()
        and the_tide_from_its_two_remainders()
        and the_cube_sums_from_their_remainders()
        and the_sums_and_the_tide_in_the_ratios()
        and the_pull_on_the_outer_body()
        and the_rate_of_the_binding()
        and the_rate_of_the_tide_along_V()
        and the_gradient_of_the_tide_is_this_vector()
        and the_rate_from_the_cube_sums()
    )


# -------------------------------------------------------------------------------------------------
# J3: the traverse of the band [d, 6 d] is long. If |B'| <= M at every moment, B moves by at most
# M t in a time t (`lasts`: the mean value inequality). Across the band -rho B goes from 6 d p^2
# to d p^2, so B moves by 5 d p^2/rho, and with M = C_B p^9 the time is at least
# 5 d p^2/(rho C_B p^9) = c d p^-7, c = 5/(rho C_B).
# -------------------------------------------------------------------------------------------------
_t = unknown("t")  # the time since the start of the traverse
_bind = unknown("B")  # the outer binding, which moves
_bind_rate = unknown("Bdot")  # its rate: any number at each moment, at most M in size
_bind_start = unknown("B0")  # the binding at t = 0
_most = unknown("M")  # the bound on |B'|: C_B p^9 on the traverse (J2')


@theorem
def the_binding_moves_at_most_its_rate_bound_times_the_time():
    """If B' = Bdot and |Bdot| <= M at every moment, then B0 - M t <= B <= B0 + M t at every later
    time of a motion that starts at t = 0 with B = B0: the mean value inequality, by `lasts`.

    Both claims hold at the start, and their rates Bdot + M and M - Bdot are not below zero.
    Bdot has no rate of its own, so it may be another number at each moment; M and B0 are fixed.
    """
    return lasts(
        [(_t, 1), (_bind, _bind_rate)],
        always=[],
        never_falls=[_bind - _bind_start + _most * _t >= 0, _bind_start + _most * _t - _bind >= 0],
        throughout=[_bind_rate <= _most, _bind_rate >= -_most],
    )


@theorem
def the_traverse_takes_time_at_least_c_d_p_to_the_minus_7():
    """-rho B is 6 d p^2 at t = 0 (B = B0) and d p^2 at t = T (B = B1), and B1 - B0 <= C_B p^9 T
    (the claim above at T, with M = C_B p^9). So T >= c d p^-7 with c = 5/(rho C_B). And
    c d p^-7 > 14 when 14 rho C_B p^7 < 5 d, which holds when p^4 <= d/C (the p of the lemma)
    and 14 rho C_B p^3 < 5 C, that is for p below (5 C/(14 rho C_B))^(1/3). Since 2026-12-17
    also c d p^-7 > 40 when 8 rho C_B p^7 < d, which holds when p^4 <= d/C and
    8 rho C_B p^3 < C, that is for p below p1 = (C/(8 rho C_B))^(1/3)."""
    names = ("rho", "C_B", "d", "p", "T", "B0", "B1", "C")
    rho, cb, d, p, span, b0, b1, cc = (unknown(n) for n in names)
    one = [rho == 1, cb == 1, d == 1, p == exact("1/2"), span == 2**12, cc == 1]
    with given(
        rho > 0,
        cb > 0,
        d > 0,
        p > 0,
        span > 0,
        cc > 0,
        -rho * b0 == 6 * d * p**2,
        -rho * b1 == d * p**2,
        b1 - b0 <= cb * p**9 * span,
        example=[*one, b0 == -exact("3/2"), b1 == -exact("1/4")],
    ):
        c = 5 / (rho * cb)
        long = show(span >= c * d * p**-7)
        smaller = [p**4 * cc <= d, 14 * rho * cb * p**3 < 5 * cc]
        with given(*smaller, example=[*one, b0 == -exact("3/2"), b1 == -exact("1/4")]):
            small_p = show(14 * rho * cb * p**7 < 5 * d)
            longer = show(c * d * p**-7 > 14, using=[14 * rho * cb * p**7 < 5 * d])
        four = [rho == 1, cb == 1, d == 1, p == exact("1/4"), span == 2**17, cc == 1]
        four += [b0 == -exact("3/8"), b1 == -exact("1/16")]
        with given(p**4 * cc <= d, 8 * rho * cb * p**3 < cc, example=four):
            smaller_p = show(8 * rho * cb * p**7 < d)
            longest = show(c * d * p**-7 > 40, using=[8 * rho * cb * p**7 < d])
        return long and small_p and longer and smaller_p and longest


@theorem
def the_window_fits_on_one_side_of_the_traverse():
    """For 0 < a <= 2: (7 a^(3/2))^2 = 49 a^3 <= 400, so 7 inner units are at most 20 physical
    units, and (14 a^(3/2))^2 = 196 a^3 < 1600, so 14 a^(3/2) < 40. Every t in a traverse [0, T]
    with T > 40 has more than 20 units before it or after it."""
    a, t, span = unknown("a"), unknown("t"), unknown("T")
    with given(a > 0, a <= 2):
        short = show(49 * a**3 <= 400) and show(196 * a**3 < 1600)
    with given(t >= 0, t <= span, span > 40):
        if t > 20:
            return short and show(t > 20)
        return short and show(span - t > 20)


@theorem
def j3_traverse_has_a_seven_unit_window():
    """J3: the traverse of [d, 6 d] takes time >= c d p^-7 > 40, from |B'| = O(p^9).

    Shown above for every case, with c = 5/(rho C_B) and C_B the constant of |B'| <= C_B p^9,
    and > 40 for p below p1 = (C/(8 rho C_B))^(1/3) (> 14 below (5 C/(14 rho C_B))^(1/3)).
    With a <= 2 at the point, 7 inner units are at most 20 physical units, and every point of
    the traverse has a window of that length on one side inside it. Joined by reading (module
    docstring): B along the traverse is the B of
    `the_binding_moves_at_most_its_rate_bound_times_the_time`, with Bdot = B' and M = C_B p^9;
    the ends of the traverse are where -rho B = 6 d p^2 and -rho B = d p^2; a <= 2 is (A).
    """
    return (
        the_binding_moves_at_most_its_rate_bound_times_the_time()
        and the_traverse_takes_time_at_least_c_d_p_to_the_minus_7()
        and the_window_fits_on_one_side_of_the_traverse()
    )


@theorem
def the_energy_hypothesis_of_h11_holds():
    """|E + 1/2| <= d p^2 with 0 < d <= 1 and p^2 <= 1/6 give |E + 1/2| <= 1/6, so E <= -1/3."""
    e, d, p2 = unknown("E"), unknown("d"), unknown("p2")
    with given(d > 0, d <= 1, p2 > 0, 6 * p2 <= 1, e + _HALF <= d * p2, -(e + _HALF) <= d * p2):
        return (
            show(e + _HALF <= exact("1/6"))
            and show(-(e + _HALF) <= exact("1/6"))
            and show(e <= -exact("1/3"))
        )


@theorem
def j4_a_priori_bounds_on_pair_size_and_spin():
    """r and |s| are bounded by a constant at every point of a safe prefix.

    This is h11's lemma: r <= 3 W and |s| <= 3 W sqrt(2 W) = C0 with W = 1 + lambda (its items
    1, 2 and 4), from the weak floor and the energy alone, before R, the tide or a. Its energy
    hypothesis holds here (above); the rest is read (top of the program)."""
    return _h11.h11_chain() and the_energy_hypothesis_of_h11_holds()
