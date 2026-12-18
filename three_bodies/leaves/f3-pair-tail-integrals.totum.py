"""Leaf f3-pair-tail-integrals: closed-form tails for the spin and energy drift of a loose pair.

G = 1, so m3 stands for G m3. Units: length m, time s, m3 in m^3 s^-2, speeds in m s^-1.

Setting (after time t0, tau = t - t0): pair separation r <= A + u tau, leaver distance R >= R0 + w tau,
u < w, R0 > A, r >= rmin > 0. Write D0 = R0 - A, d = w - u (both positive), M = m1 + m2.

Joins made by reading (no program here checks them), all listed in f3-pair-tail-integrals.md:
- (2026-12-17) The two rates are checked (section "The tide and the two rates" below), for every
  place, velocity and positive mass in space and every vector f, along the pair equation
  x'' = -M x / r^3 + f written as rates for `change`. Read: that this f is the tide of body 3 (the
  pair equation itself, md section 1), and that d|L|/dt is taken where L != 0 only; through L = 0
  the integrated form |L(t)| >= |L(s)| - int r |f| uses |L'| <= r |f| and that the norm is
  1-Lipschitz (join 3). Since 2026-12-18 the smoothed size sqrt(|L|^2 + eps^2), which has a
  rate where L = 0 too, takes the place of that reading (J-drift).
- J-tide (2026-12-17): the tidal bound |f| <= 2 m3 r / (R - r)^3 is checked in pieces (section
  "The tidal bound" below), with no mean value inequality. Read: the scalar core
  `the_tide_bound_from_lemma_t_and_the_far_gaps` is used with X = |F(e) - F(g)|^2, a = |e|,
  b = |g|, dd = R - r, cc = r^2, mm = m3, and its givens are the claims of the checked vector
  pieces, with dd > 0 from r < R and X, cc >= 0 as squares of sizes; |f| = m3 |F(e) - F(g)| is
  |k l| = k |l| (checked for every vector) at k = m3, l = F(g) - F(e); and e = x1 - x3,
  g = x2 - x3 (the identities x1 - x2 = e - g, x3 - c = -(m1 e + m2 g)/M are checked;
  |x3 - c| = |m1 e + m2 g| / M by |k l| = k |l| at k = 1/M and |-l| = |l|). Lemma T is
  s2-compact-spin-bootstrap's `lemma_t_squared` (used, not edited).
- J-drift (2026-12-18): the integral of the bound, the fundamental theorem of calculus for the
  primitives and the open-closed step of the bootstrap (joins until then) are checked by `lasts`
  (section "The drift along the motion" below), on plain numbers. Read: along the pair's motion
  from t0 (t = tau), h is the pair's energy and hdot its rate, sp = |x'|, fn = |f|, rr = r and
  gap = R - r; c = sqrt(|L|^2 + eps^2) for an eps > 0 and cdot its rate. They move without a jump,
  and the rate of each along the motion is its `change` along the pair equation (the chain rule),
  which `the_energy_changes_at_the_speed_times_the_tide` bounds by sp fn and
  `the_smoothed_spin_size_falls_no_faster_than_r_times_the_tide` by -rr fn. The tidal bound
  (r < R, as R - r >= D0 + d t > 0) with H1, H2 gives `the_tide_envelope_at_each_moment`; the
  definition of h with H3 gives `the_speed_is_bounded_by_the_energy_and_the_floor` (Mr = M / rmin).
  K, Q are the formulas of `the_budget_beats_the_bound`, W = sqrt(2 (a + Q)), and that theorem
  gives the given K W < Q; tail(0) = K and Q > 0 are checked
  (`the_energy_bootstrap_holds_at_the_start`); h = h0, c = c0 name the start; B(0) = 0 is plain
  algebra. Then |L| >= c - eps >= c0 - B(t) - eps >= |L0| - B(t) - eps for every eps > 0
  (`the_smoothed_size_is_within_eps_of_the_size`), so
  |L| >= |L0| - B(t) (`a_bound_with_every_slack_holds_with_none`). For 0 <= t1 <= T,
  B(t1) <= B(T): `the_spin_size_drifts_by_at_most_its_budget` at the still motion that starts at
  t = t1 with c = c0 - B(t1), cdot = 0, rr = fn = 0 (it meets every claim of `throughout`) gives
  c - c0 + B(T) >= 0 at t = T. Instantiation and logic only.
Sources: Brouwer and Clemence, Methods of Celestial Mechanics: NOT read, quoted from the task text only;
nothing rests on it: the tidal bound is derived in the .md and checked here (J-tide). The rest is
derived there.
"""

from totum import *

_A = unknown("A", "m", above=0)
_u = unknown("u", "m/s", above=0)
_d = unknown("d", "m/s", above=0)
_D0 = unknown("D0", "m", above=0)
_tau = unknown("tau", "s", above=0)

# s = D0 + d tau, and A + u tau = al + be s, with be = u/d and al = A - u D0/d.
_s = _D0 + _d * _tau
_be = _u / _d
_al = _A - _u * _D0 / _d


@theorem
def the_numerator_is_affine_in_the_shifted_denominator():
    """A + u tau = al + be s: the change of variable that makes both integrals elementary."""
    return show(_A + _u * _tau == _al + _be * _s)


@theorem
def the_energy_primitive_differentiates_to_the_integrand():
    """P(tau) = -(al/(2 s^2) + be/s)/d has P' = (al + be s)/(d s^3) * d = (A + u tau)/s^3.

    With s' = d: d/dtau(-al/(2 s^2)) = al d / s^3 and d/dtau(-be/s) = be d / s^2. The sum over d, put over
    s^3, is checked here as an identity of fractions. That these are derivatives is a hand join (calculus).
    """
    lhs = (_al * _d / _s**3 + _be * _d / _s**2) / _d
    return show(lhs == (_A + _u * _tau) / _s**3)


@theorem
def the_energy_tail_integral_closed_form():
    """int_0^inf (A + u tau)/(D0 + d tau)^3 dtau = P(inf) - P(0) = (al/(2 D0^2) + be/D0)/d
    equals A/(2 d D0^2) + u/(2 d^2 D0)."""
    lhs = (_al / (2 * _D0**2) + _be / _D0) / _d
    return show(lhs == _A / (2 * _d * _D0**2) + _u / (2 * _d**2 * _D0))


@theorem
def the_spin_primitive_differentiates_to_the_integrand_when_u_is_zero():
    """u = 0: int A^2/(D0 + d tau)^3 has primitive -A^2/(2 d s^2); derivative A^2 / s^3."""
    return show((_A**2 * 2 * _d / (2 * _d * _s**3)) == _A**2 / _s**3)


# The bootstrap on the energy.
@theorem
def the_bootstrap_closes_strictly():
    """Q = K sv + 2 K^2 with sv^2 >= 2a satisfies 2 K^2 (a + Q) < Q^2, so K sqrt(2(a+Q)) < Q.

    Q^2 - 2K^2(a+Q) = 2 K^3 sv + K^2 (sv^2 - 2a) > 0. Units are those of a pure number here: K is the
    drift in h per unit speed, so K has unit of speed (h and v^2 are both m^2/s^2; K v is a h).
    K is taken as a speed here (K v is then an energy).
    """
    k = unknown("k", "m/s", above=0)
    s = unknown("s", "m/s", above=0)
    a = unknown("a2", "m^2 s^-2", above=0)
    with given(s * s >= 2 * a):
        q = k * s + 2 * k * k
        return show(q * q - 2 * k * k * (a + q) > 0) and show(q * q > 2 * k * k * (a + q))


@theorem
def the_integrand_comparison():
    """0 < r <= rho and R - r >= dd > 0 give r/(R-r)^3 <= rho/dd^3, so the integrand is below its envelope."""
    r = unknown("r", "m", above=0)
    rho = unknown("rho", "m", above=0)
    gap = unknown("gap", "m", above=0)
    dd = unknown("dd", "m", above=0)
    with given(r <= rho, gap >= dd):
        return show(r / gap**3 <= rho / dd**3)


@theorem
def the_example_value_of_K_is_a_fraction():
    A, u, D0, d, m3 = 1, exact("1/10"), 4, exact("2/5"), 1
    K = 2 * m3 * (A / (2 * d * D0**2) + u / (2 * d**2 * D0))
    # 1/(2*(2/5)*16) = 5/64 ; (1/10)/(2*(4/25)*4) = (1/10)/(32/25) = 5/64 ; K = 2*(10/64) = 5/16.
    return K == exact("5/16")


@theorem
def the_spin_integral_for_u_positive_is_not_summable():
    """With u > 0, (A + u tau)^2/(D0 + d tau)^3 >= u^2 tau^2/((D0 + d tau)^3) and for tau >= D0/d the
    denominator is <= (2 d tau)^3, so the integrand is >= u^2/(8 d^3 tau): a harmonic tail, divergent.
    Checked here: for tau >= D0/d, u^2 tau^2/(D0 + d tau)^3 >= u^2/(8 d^3 tau). The divergence itself
    (integral of 1/tau) is a hand join.
    """
    with given(_tau * _d >= _D0):
        return show(_u**2 * _tau**2 / _s**3 >= _u**2 / (8 * _d**3 * _tau))


@theorem
def the_whole_lemma():
    return (
        the_numerator_is_affine_in_the_shifted_denominator()
        and the_energy_primitive_differentiates_to_the_integrand()
        and the_energy_tail_integral_closed_form()
        and the_spin_primitive_differentiates_to_the_integrand_when_u_is_zero()
        and the_bootstrap_closes_strictly()
        and the_integrand_comparison()
        and the_example_value_of_K_is_a_fraction()
        and the_spin_integral_for_u_positive_is_not_summable()
    )


# --- The tide and the two rates (md section 2), as the site piece 02-pair-tail-tide-and-rates
# states them. Bodies 1, 2 (the pair) and 3, masses m1, m2, m3 > 0, places x1, x2, x3 in space. The
# pair vector x = x1 - x2 is q here, its velocity x' is v, r = |q|, M = m1 + m2, and the pair
# equation is x'' = -M x / r^3 + f, with the tide f = -m3 [F(x1 - x3) - F(x2 - x3)] and
# F(z) = z / |z|^3. The two rates hold for every vector f, so for the tide too. l, w are any two
# vectors.


def _space(name):
    """A vector of three numbers that nobody has chosen."""
    return vector(*(unknown(f"{name}{axis}") for axis in "123"))


_pm1, _pm2 = unknown("m1", above=0), unknown("m2", above=0)
_q, _v, _f = _space("q"), _space("v"), _space("f")
_el, _wl = _space("l"), _space("w")
_rt, _e, _s2 = unknown("rt"), unknown("e"), unknown("s2")
_s1 = unknown("s1", above=0)


def _size(z):
    """The length of a vector."""
    return sqrt(norm_squared(z))


def _two_vectors(lemma, one, other):
    """The lemma with the entries of two vectors in place of l and w."""
    pairs = [(_el[n], one[n]) for n in range(3)]
    return lemma.where(pairs + [(_wl[n], other[n]) for n in range(3)])


# --- The tidal bound (md section 2). The tide depends on the places only through the two gaps
# from the far body, e = x1 - x3 and g = x2 - x3: x1 - x2 = e - g, and c - x3 = (m1 e + m2 g) / M.
# So it is stated for every pair of vectors e, g and every m1, m2, m3 > 0, with r = |e - g| and
# R = |m1 e + m2 g| / (m1 + m2) = |x3 - c|. Lemma T is s2-compact-spin-bootstrap's.

_bootstrap = use("s2-compact-spin-bootstrap")

_pm3 = unknown("m3", above=0)
_gap1, _gap2 = _space("e"), _space("g")
_x1, _x2, _x3 = _space("x1"), _space("x2"), _space("x3")
_kk = unknown("k", above=0)
_tx, _ta, _tb = unknown("X"), unknown("a"), unknown("b")
_tdd, _tc, _tm = unknown("dd"), unknown("cc"), unknown("mm", above=0)

_gap_r = _size(_gap1 - _gap2)
_gap_big = _size(_gap1 * _pm1 + _gap2 * _pm2) / (_pm1 + _pm2)
_gaps_apart = [norm_squared(_gap1) > 0, norm_squared(_gap2) > 0, norm_squared(_gap1 - _gap2) > 0]


def _pull(z):
    """F(z) = z / |z|^3. Only called where |z| > 0 is given."""
    return z / (norm_squared(z) * _size(z))


def _lemma_t_left(la, lb, cc):
    """A^4 + B^4 - A B (A^2 + B^2 - c^2), with c^2 written cc."""
    return la**4 + lb**4 - la * lb * (la**2 + lb**2 - cc)


@theorem
def the_places_enter_the_tide_only_through_the_two_gaps_from_the_far_body():
    """With e = x1 - x3 and g = x2 - x3: x1 - x2 = e - g, and x3 - c = -(m1 e + m2 g) / (m1 + m2)
    for the pair's mass centre c = (m1 x1 + m2 x2) / (m1 + m2). So r = |e - g| and
    R = |m1 e + m2 g| / (m1 + m2), and the tide is -m3 [F(e) - F(g)]."""
    e, g = _x1 - _x3, _x2 - _x3
    centre = (_x1 * _pm1 + _x2 * _pm2) / (_pm1 + _pm2)
    return (_x1 - _x2 == e - g) and (_x3 - centre == -(e * _pm1 + g * _pm2) / (_pm1 + _pm2))


@theorem
def a_side_is_at_least_the_third_side_less_the_second():
    """|l| >= |l + w| - |w| (the triangle inequality)."""
    return show(_size(_el) >= _size(_el + _wl) - _size(_wl))


@theorem
def a_vector_times_k_above_0_has_k_times_its_size():
    """|k l| = k |l| for k > 0."""
    return show(_size(_el * _kk) == _kk * _size(_el))


@theorem
def the_first_gap_from_the_far_body_is_at_least_R_less_r():
    """|e| >= R - r: e = (m1 e + m2 g) / M + (m2 / M)(e - g), and (m2 / M) r <= r."""
    share = _pm2 / (_pm1 + _pm2)
    on = _two_vectors(
        a_side_is_at_least_the_third_side_less_the_second, _gap1, (_gap2 - _gap1) * share
    )
    size = a_vector_times_k_above_0_has_k_times_its_size.where(
        [(_el[n], (_gap2 - _gap1)[n]) for n in range(3)] + [(_kk, share)]
    )
    return show(_size(_gap1) >= _gap_big - _gap_r, using=[on, size])


@theorem
def the_second_gap_from_the_far_body_is_at_least_R_less_r():
    """|g| >= R - r: g = (m1 e + m2 g) / M + (m1 / M)(g - e), and (m1 / M) r <= r."""
    share = _pm1 / (_pm1 + _pm2)
    on = _two_vectors(
        a_side_is_at_least_the_third_side_less_the_second, _gap2, (_gap1 - _gap2) * share
    )
    size = a_vector_times_k_above_0_has_k_times_its_size.where(
        [(_el[n], (_gap1 - _gap2)[n]) for n in range(3)] + [(_kk, share)]
    )
    return show(_size(_gap2) >= _gap_big - _gap_r, using=[on, size])


@theorem
def the_far_body_is_apart_from_both_pair_bodies():
    """r < R gives e != 0 and g != 0 (|e|, |g| >= R - r > 0), so the tide has a value."""
    with given(_gap_r < _gap_big):
        first = show(
            norm_squared(_gap1) > 0, using=[the_first_gap_from_the_far_body_is_at_least_R_less_r]
        )
        second = show(
            norm_squared(_gap2) > 0, using=[the_second_gap_from_the_far_body_is_at_least_R_less_r]
        )
        return first and second


@theorem
def the_pull_difference_times_the_fourth_powers():
    """A^4 B^4 |F(e) - F(g)|^2 = A^4 + B^4 - A B (A^2 + B^2 - r^2), with A = |e|, B = |g| and
    r = |e - g|."""
    with given(*_gaps_apart):
        la, lb, cc = _size(_gap1), _size(_gap2), norm_squared(_gap1 - _gap2)
        return show(
            norm_squared(_pull(_gap1) - _pull(_gap2)) * la**4 * lb**4 == _lemma_t_left(la, lb, cc)
        )


@theorem
def lemma_t_for_the_two_gap_lengths():
    """A^4 + B^4 - A B (A^2 + B^2 - r^2) <= r^2 (A + B)^2, as r^2 >= (A - B)^2: Lemma T of
    s2-compact-spin-bootstrap (`lemma_t_squared`) with A = |e|, B = |g|, c^2 = |e - g|^2."""
    la, lb, cc = _size(_gap1), _size(_gap2), norm_squared(_gap1 - _gap2)
    with given(*_gaps_apart):
        lengths = _bootstrap.lemma_t_squared.where(
            [(_bootstrap.A, la), (_bootstrap.B, lb), (_bootstrap.c2, cc)]
        )
        two = show(cc >= (la - lb) ** 2, using=[la * lb - dot(_gap1, _gap2)])
        return two and show(_lemma_t_left(la, lb, cc) <= cc * (la + lb) ** 2, using=[lengths])


@theorem
def two_far_gaps_at_least_dd_give_two_over_dd_cubed():
    """a, b >= dd > 0: (a + b) dd^3 <= 2 a^2 b^2."""
    with given(_tdd > 0, _ta >= _tdd, _tb >= _tdd):
        one = show(_ta**2 * _tb**2 >= _tdd**3 * _ta, using=[_ta * _tb**2 >= _tdd**3])
        two = show(_ta**2 * _tb**2 >= _tdd**3 * _tb, using=[_tb * _ta**2 >= _tdd**3])
        return show(2 * _ta**2 * _tb**2 >= _tdd**3 * (_ta + _tb), using=[one, two])


@theorem
def the_square_of_the_far_gap_bound():
    """a, b >= dd > 0: (a + b)^2 dd^6 <= 4 a^4 b^4."""
    with given(_tdd > 0, _ta >= _tdd, _tb >= _tdd):
        return show(
            (_ta + _tb) ** 2 * _tdd**6 <= 4 * _ta**4 * _tb**4,
            using=[two_far_gaps_at_least_dd_give_two_over_dd_cubed],
        )


_scalar_given = [
    _tdd > 0,
    _ta >= _tdd,
    _tb >= _tdd,
    _tx >= 0,
    _tc >= 0,
    _tx * _ta**4 * _tb**4 == _lemma_t_left(_ta, _tb, _tc),
    _lemma_t_left(_ta, _tb, _tc) <= _tc * (_ta + _tb) ** 2,
]
_scalar_example = [_tdd == 1, _ta == 1, _tb == 1, _tx == 1, _tc == 1, _tm == 1]


@theorem
def lemma_t_left_times_dd_to_the_sixth():
    """L <= cc (a + b)^2 and (a + b)^2 dd^6 <= 4 a^4 b^4 give L dd^6 <= 4 cc a^4 b^4, with
    L = a^4 + b^4 - a b (a^2 + b^2 - cc)."""
    left = _lemma_t_left(_ta, _tb, _tc)
    with given(_tdd > 0, _ta >= _tdd, _tb >= _tdd, _tc >= 0, left <= _tc * (_ta + _tb) ** 2):
        square = (_ta + _tb) ** 2 * _tdd**6 - 4 * _ta**4 * _tb**4
        return show(
            left * _tdd**6 <= 4 * _tc * _ta**4 * _tb**4,
            using=[
                the_square_of_the_far_gap_bound,
                _tc * square <= 0,
                (_tc * (_ta + _tb) ** 2 - left) * _tdd**6 >= 0,
            ],
        )


@theorem
def the_squared_tide_bound():
    """X a^4 b^4 = L and L dd^6 <= 4 cc a^4 b^4 with a, b >= dd > 0 give X dd^6 <= 4 cc."""
    left = _lemma_t_left(_ta, _tb, _tc)
    with given(
        _tdd > 0,
        _ta >= _tdd,
        _tb >= _tdd,
        _tx * _ta**4 * _tb**4 == left,
        left * _tdd**6 <= 4 * _tc * _ta**4 * _tb**4,
    ):
        return show(_tx * _tdd**6 <= 4 * _tc)


@theorem
def the_tide_bound_from_its_square():
    """X dd^6 <= 4 cc, dd > 0, X, cc >= 0, mm > 0 give mm sqrt(X) <= 2 mm sqrt(cc) / dd^3."""
    with given(_tdd > 0, _tx >= 0, _tc >= 0, _tx * _tdd**6 <= 4 * _tc):
        return show(_tm * sqrt(_tx) <= 2 * _tm * sqrt(_tc) / _tdd**3)


@theorem
def the_tide_bound_from_lemma_t_and_the_far_gaps():
    """The scalar core of the tidal bound: X a^4 b^4 = L, L <= cc (a + b)^2 with
    L = a^4 + b^4 - a b (a^2 + b^2 - cc), a, b >= dd > 0, X, cc >= 0, mm > 0 give
    mm sqrt(X) <= 2 mm sqrt(cc) / dd^3. With X = |F(e) - F(g)|^2, a = |e|, b = |g|, dd = R - r,
    cc = r^2 and mm = m3 this is |f| <= 2 m3 r / (R - r)^3."""
    with given(*_scalar_given, example=_scalar_example):
        steps = [
            lemma_t_left_times_dd_to_the_sixth,
            the_squared_tide_bound,
            the_tide_bound_from_its_square,
        ]
        return show(_tm * sqrt(_tx) <= 2 * _tm * sqrt(_tc) / _tdd**3, using=steps)


@theorem
def the_tidal_bound():
    """If r < R, then |f| <= 2 m3 r / (R - r)^3 for the tide f = -m3 [F(x1 - x3) - F(x2 - x3)],
    with r = |x1 - x2|, R = |x3 - c|, c = (m1 x1 + m2 x2) / (m1 + m2), F(z) = z / |z|^3.

    Since 2026-12-17 every piece is checked, for every pair of vectors e = x1 - x3, g = x2 - x3
    and every m1, m2, m3 > 0, with no mean value inequality: the places enter only through e and
    g; |e|, |g| >= R - r (the triangle inequality, as in p3-strict-limit-clearance), so r < R
    puts the far body apart from both; A^4 B^4 |F(e) - F(g)|^2 is Lemma T's left side, and Lemma
    T (s2-compact-spin-bootstrap) bounds it by r^2 (A + B)^2; (A + B) D^3 <= 2 A^2 B^2 for
    A, B >= D > 0; and the scalar core then gives m3 |F(e) - F(g)| <= 2 m3 r / D^3. Joined by
    reading (J-tide at the top of this file): the scalar core with X = |F(e) - F(g)|^2, A = |e|,
    B = |g|, D = R - r, cc = r^2, mm = m3, whose givens are the checked claims here; and
    |f| = m3 |F(e) - F(g)| (|k l| = k |l|, checked for every vector)."""
    return (
        the_places_enter_the_tide_only_through_the_two_gaps_from_the_far_body()
        and the_first_gap_from_the_far_body_is_at_least_R_less_r()
        and the_second_gap_from_the_far_body_is_at_least_R_less_r()
        and the_far_body_is_apart_from_both_pair_bodies()
        and the_pull_difference_times_the_fourth_powers()
        and lemma_t_for_the_two_gap_lengths()
        and a_vector_times_k_above_0_has_k_times_its_size()
        and the_tide_bound_from_lemma_t_and_the_far_gaps()
    )


@theorem
def a_dot_is_at_most_the_product_of_the_sizes():
    """l . w <= |l| |w| (Cauchy and Schwarz)."""
    return show(dot(_el, _wl) <= _size(_el) * _size(_wl))


@theorem
def a_cross_is_at_most_the_product_of_the_sizes():
    """|l x w| <= |l| |w|."""
    return show(_size(cross(_el, _wl)) <= _size(_el) * _size(_wl))


@theorem
def a_number_times_a_positive_one_below_a_product_is_below_the_other_factor():
    """rt s1 = e and e <= s1 s2 with s1 > 0 give rt <= s2."""
    with given(_rt * _s1 == _e, _e <= _s1 * _s2):
        return show(_rt <= _s2)


@theorem
def the_spin_turns_only_by_the_tide():
    """Along the pair equation, L = x cross x' has L' = x cross f, in each axis: the pull of the
    pair is along x, and x cross x = 0."""
    spin = cross(_q, _v)
    with given(norm_squared(_q) > 0):
        pull = _q * (-(_pm1 + _pm2) / (norm_squared(_q) * _size(_q))) + _f
        rates = [(_q[n], _v[n]) for n in range(3)] + [(_v[n], pull[n]) for n in range(3)]
        torque = cross(_q, _f)
        return all(show(change(spin[n], rates) == torque[n]) for n in range(3))


@theorem
def the_spin_grows_no_faster_than_r_times_the_tide():
    """Along the pair equation, where L != 0: d|L|/dt <= r |f|. As |L| d|L|/dt = L . L' and
    L' = x cross f, d|L|/dt <= |x cross f| <= r |f|."""
    spin = cross(_q, _v)
    with given(norm_squared(_q) > 0, norm_squared(spin) > 0):
        pull = _q * (-(_pm1 + _pm2) / (norm_squared(_q) * _size(_q))) + _f
        rates = [(_q[n], _v[n]) for n in range(3)] + [(_v[n], pull[n]) for n in range(3)]
        torque = cross(_q, _f)
        rate = change(_size(spin), rates)
        chain = show(rate * _size(spin) == dot(spin, torque))
        dots = _two_vectors(a_dot_is_at_most_the_product_of_the_sizes, spin, torque)
        crosses = _two_vectors(a_cross_is_at_most_the_product_of_the_sizes, _q, _f)
        step = a_number_times_a_positive_one_below_a_product_is_below_the_other_factor.where(
            [(_rt, rate), (_s1, _size(spin)), (_e, dot(spin, torque)), (_s2, _size(torque))]
        )
        return chain and show(rate <= _size(_q) * _size(_f), using=[dots, step, crosses])


@theorem
def the_energy_changes_at_the_speed_times_the_tide():
    """Along the pair equation, h = |x'|^2 / 2 - M / r has h' = x' . f, so h' <= |x'| |f|: the
    central terms cancel."""
    with given(norm_squared(_q) > 0):
        pull = _q * (-(_pm1 + _pm2) / (norm_squared(_q) * _size(_q))) + _f
        rates = [(_q[n], _v[n]) for n in range(3)] + [(_v[n], pull[n]) for n in range(3)]
        energy = norm_squared(_v) / 2 - (_pm1 + _pm2) / _size(_q)
        dots = _two_vectors(a_dot_is_at_most_the_product_of_the_sizes, _v, _f)
        return show(change(energy, rates) == dot(_v, _f)) and show(
            change(energy, rates) <= _size(_v) * _size(_f), using=[dots]
        )


@theorem
def the_tidal_bound_and_the_spin_and_energy_rates():
    """|f| <= 2 m3 r/(R-r)^3, |L|' <= r|f|, h' <= |x'||f| for the three-body pair equation. Since
    2026-12-17 the spin rate and the energy rate are checked, for every vector f (so for the
    tide), and so is the tidal bound, in pieces (`the_tidal_bound`). The top of this file lists
    what is read."""
    return (
        the_tidal_bound()
        and the_spin_turns_only_by_the_tide()
        and the_spin_grows_no_faster_than_r_times_the_tide()
        and the_energy_changes_at_the_speed_times_the_tide()
    )


# --- The drift along the motion (md section 7): the integral of the bound, by `lasts`. Plain
# numbers, G = 1. From t0 (t = tau here): r <= A + u t (H1, u >= 0), R - r >= D0 + d t (H1, H2),
# r >= rmin (H3). h is the pair's energy |x'|^2 / 2 - M / r, with rate hdot; c is the smoothed
# spin size sqrt(|L|^2 + eps^2), with rate cdot; sp = |x'|, fn = |f|, rr = r and gap = R - r may
# be other numbers at each moment. The join to the motion is J-drift at the top of this file.

_nA, _nd, _nD0 = unknown("A", above=0), unknown("d", above=0), unknown("D0", above=0)
_nM, _nrmin, _nsv = unknown("M", above=0), unknown("rmin", above=0), unknown("sv", above=0)
_nu, _nh0, _nW, _nt = unknown("u"), unknown("h0"), unknown("W"), unknown("t")
_nh, _nhd, _nc, _ncd, _nc0 = (unknown(n) for n in ("h", "hdot", "c", "cdot", "c0"))
_nsp, _nfn, _nrr, _ngap = (unknown(n) for n in ("sp", "fn", "rr", "gap"))
_nK, _nQ, _nMr = unknown("K"), unknown("Q"), unknown("Mr")
_nx, _ny = unknown("x"), unknown("y")
_neps = unknown("eps", above=0)

# K = 2 m3 times the integral of (A + u t) / (D0 + d t)^3 over t >= 0 (section 4), Q = K sv + 2 K^2.
_nKf = _pm3 * (_nA / (_nd * _nD0**2) + _nu / (_nd**2 * _nD0))
_nQf = _nKf * _nsv + 2 * _nKf**2
_na = _nh0 + _nM / _nrmin
_nfixed = [_nu >= 0, _na >= 0, _nsv**2 >= 2 * _na, _nW >= 0, _nW**2 == 2 * (_na + _nQf)]


def _n_tail_at(t):
    """2 m3 times the integral from t to infinity of (A + u x) / (D0 + d x)^3 in x."""
    return _pm3 * (_nA + _nu * _nD0 / _nd + 2 * _nu * t) / (_nd * (_nD0 + _nd * t) ** 2)


def _n_budget(t):
    """2 m3 times the integral from 0 to t of (A + u x)^2 / (D0 + d x)^3 in x (section 4)."""
    s = _nD0 + _nd * t
    al, be = _nA - _nu * _nD0 / _nd, _nu / _nd
    return (2 * _pm3 / _nd) * (
        al**2 * (1 / (2 * _nD0**2) - 1 / (2 * s**2))
        + 2 * al * be * (1 / _nD0 - 1 / s)
        + be**2 * (log(s) - log(_nD0))
    )


@theorem
def the_tide_envelope_at_each_moment():
    """fn <= 2 m3 rr / gap^3 (the tidal bound, gap = R - r), rr <= A + u t (H1),
    gap >= D0 + d t (H1, H2), t >= 0 and fn, rr >= 0 give fn (D0 + d t)^3 <= 2 m3 (A + u t)."""
    # The second `given` is entered after the first, which lets it divide by gap.
    with (
        given(_nt >= 0, _ngap >= _nD0 + _nd * _nt, _nfn >= 0, _nrr >= 0),
        given(_nrr <= _nA + _nu * _nt, _nfn <= 2 * _pm3 * _nrr / _ngap**3),
    ):
        s = _nD0 + _nd * _nt
        cube = show(s**3 <= _ngap**3)
        times = show(_nfn * _ngap**3 <= 2 * _pm3 * _nrr)
        hint = _nfn * (_ngap**3 - s**3) >= 0
        return (
            cube
            and times
            and show(_nfn * s**3 <= 2 * _pm3 * (_nA + _nu * _nt), using=[cube, times, hint])
        )


@theorem
def the_speed_is_bounded_by_the_energy_and_the_floor():
    """sp^2 = 2 (h + M / rr) (sp = |x'|, h the pair's energy) and rr >= rmin (H3) give
    sp^2 <= 2 (h + M / rmin)."""
    with given(_nrr >= _nrmin), given(_nsp**2 == 2 * (_nh + _nM / _nrr)):
        return show(_nsp**2 <= 2 * (_nh + _nM / _nrmin))


@theorem
def of_two_numbers_not_below_0_the_one_with_the_larger_square_is_larger():
    """x, y >= 0 and y^2 > x^2 give x < y."""
    with given(_nx >= 0, _ny >= 0, _ny**2 - _nx**2 > 0):
        return show(_nx < _ny, using=[(_ny - _nx) * (_ny + _nx) > 0])


@theorem
def the_budget_beats_the_bound():
    """K W < Q for W = sqrt(2 (a + Q)), a = h0 + M / rmin >= 0, sv > 0, sv^2 >= 2 a:
    Q^2 - K^2 W^2 = 2 K^3 sv + K^2 (sv^2 - 2 a) > 0 (as `the_bootstrap_closes_strictly`)."""
    one = [_nA == 1, _nd == 1, _nD0 == 1, _pm3 == 1, _nM == 1, _nrmin == 1, _nsv == 2]
    one += [_nh0 == -1 / 2, _nW == 3, _nu == 0]
    with given(*_nfixed, example=one):
        k_pos = show(_nKf > 0)
        gap = show(_nQf**2 - _nKf**2 * _nW**2 > 0, using=[k_pos])
        both = show(_nKf * _nW >= 0, using=[k_pos]) and show(_nQf >= 0, using=[k_pos])
        order = of_two_numbers_not_below_0_the_one_with_the_larger_square_is_larger.where(
            [(_nx, _nKf * _nW), (_ny, _nQf)]
        )
        return gap and both and show(_nKf * _nW < _nQf, using=[order])


@theorem
def the_energy_bootstrap_holds_at_the_start():
    """At t = 0 the tail is K and Q > 0; and a start with r0 >= rmin has
    a = h0 + M / rmin >= h0 + M / r0 = s0^2 / 2 >= 0."""
    r0, s0 = unknown("r0"), unknown("s0")
    with given(_nu >= 0):
        tail = show(_n_tail_at(0) == _nKf)
        k_pos = show(_nKf > 0)
        q_pos = show(_nQf > 0, using=[k_pos])
    with given(r0 >= _nrmin), given(_nh0 == s0**2 / 2 - _nM / r0):
        start = show(_nh0 + _nM / _nrmin >= 0)
    return tail and k_pos and q_pos and start


@theorem
def the_energy_stays_below_its_start_plus_q():
    """Section 5, by `lasts`: h' = hdot <= sp fn, fn (D0 + d t)^3 <= 2 m3 (A + u t) and
    sp^2 <= 2 (h + Mr) at every moment, with K W < Q and W^2 = 2 (h0 + Mr + Q), give
    h <= h0 + W (K - tail(t)) < h0 + Q and sp^2 <= 2 (h0 + Mr + Q) at every later time.
    At the start h = h0 and tail(0) = K (`the_energy_bootstrap_holds_at_the_start`)."""
    one = [_nA == 1, _nd == 1, _nD0 == 1, _pm3 == 1, _nMr == 1, _nK == 1, _nQ == 4]
    one += [_nh0 == -1 / 2, _nW == 3, _nu == 0, _nt == 0, _nh == -1 / 2, _nhd == 0]
    one += [_nsp == 1, _nfn == 0]
    with given(
        _nu >= 0,
        _nt >= 0,
        _nK * _nW < _nQ,
        _nW >= 0,
        _nW**2 == 2 * (_nh0 + _nMr + _nQ),
        example=one,
    ):
        s = _nD0 + _nd * _nt
        tail = _n_tail_at(_nt)
        return lasts(
            [(_nt, 1), (_nh, _nhd)],
            always=[_nh0 + _nQ - _nh > 0],
            never_falls=[_nh0 + _nW * (_nK - tail) - _nh >= 0],
            throughout=[
                _nt >= 0,
                _nsp >= 0,
                _nfn >= 0,
                _nhd <= _nsp * _nfn,
                _nfn * s**3 <= 2 * _pm3 * (_nA + _nu * _nt),
                _nsp**2 <= 2 * (_nh + _nMr),
            ],
            using=[
                tail >= 0,
                _nsp**2 <= _nW**2,
                (_nW - _nsp) * (_nW + _nsp) >= 0,
                _nsp <= _nW,
                _nsp * _nfn <= _nW * _nfn,
                _nfn <= 2 * _pm3 * (_nA + _nu * _nt) / s**3,
            ],
            so=[_nh <= _nh0 + _nQ, _nsp**2 <= 2 * (_nh0 + _nMr + _nQ)],
            example=one,
        )


@theorem
def a_squared_size_plus_a_positive_square_is_above_zero():
    """|l|^2 + eps^2 > 0 for every vector l and every eps > 0."""
    return show(norm_squared(_el) + _neps**2 > 0)


@theorem
def the_smoothed_spin_size_falls_no_faster_than_r_times_the_tide():
    """Along the pair equation, for every eps > 0, c = sqrt(|L|^2 + eps^2) with L = x cross x'
    has c' >= -r |f|: c c' = L . L', L' = x cross f, and -L . L' <= |L| |x cross f| <= c r |f|.
    Unlike |L|, c has a rate where L = 0 too."""
    spin = cross(_q, _v)
    smooth = sqrt(norm_squared(spin) + _neps**2)
    lift = [(_el[n], spin[n]) for n in range(3)]
    positive = show(
        norm_squared(spin) + _neps**2 > 0,
        using=[a_squared_size_plus_a_positive_square_is_above_zero.where(lift)],
    )
    with given(norm_squared(_q) > 0, norm_squared(spin) + _neps**2 > 0):
        pull = _q * (-(_pm1 + _pm2) / (norm_squared(_q) * _size(_q))) + _f
        rates = [(_q[n], _v[n]) for n in range(3)] + [(_v[n], pull[n]) for n in range(3)]
        torque = cross(_q, _f)
        rate = change(smooth, rates)
        chain = show(rate * smooth == dot(spin, torque))
        below = show(_size(spin) <= smooth)
        dots = _two_vectors(a_dot_is_at_most_the_product_of_the_sizes, -spin, torque)
        crosses = _two_vectors(a_cross_is_at_most_the_product_of_the_sizes, _q, _f)
        step = a_number_times_a_positive_one_below_a_product_is_below_the_other_factor.where(
            [(_rt, -rate), (_s1, smooth), (_e, -dot(spin, torque)), (_s2, _size(torque))]
        )
        falls = show(-rate <= _size(_q) * _size(_f), using=[dots, below, step, crosses])
        return positive and chain and below and falls


@theorem
def the_smoothed_size_is_within_eps_of_the_size():
    """For x >= 0 and eps > 0: x <= sqrt(x^2 + eps^2) <= x + eps."""
    with given(_nx >= 0):
        return show(_nx <= sqrt(_nx**2 + _neps**2)) and show(sqrt(_nx**2 + _neps**2) <= _nx + _neps)


@theorem
def a_bound_with_every_slack_holds_with_none():
    """If x < y, then eps = (y - x) / 2 > 0 and x < y - eps. So x >= y - eps for every eps > 0
    gives x >= y."""
    with given(_nx < _ny):
        return show((_ny - _nx) / 2 > 0) and show(_nx < _ny - (_ny - _nx) / 2)


@theorem
def the_spin_size_drifts_by_at_most_its_budget():
    """Section 4, by `lasts`: c' = cdot >= -rr fn, rr <= A + u t and fn (D0 + d t)^3 <=
    2 m3 (A + u t) at every moment give c >= c0 - B(t) at every later time, c0 = c at t = 0 and
    B the budget (B(0) = 0; its rate is 2 m3 (A + u t)^2 / (D0 + d t)^3)."""
    with given(_nu >= 0, _nt >= 0):
        s = _nD0 + _nd * _nt
        return lasts(
            [(_nt, 1), (_nc, _ncd)],
            always=[],
            never_falls=[_nc - _nc0 + _n_budget(_nt) >= 0],
            throughout=[
                _nt >= 0,
                _nrr >= 0,
                _nfn >= 0,
                _nrr <= _nA + _nu * _nt,
                _nfn * s**3 <= 2 * _pm3 * (_nA + _nu * _nt),
                _ncd >= -_nrr * _nfn,
            ],
        )


@theorem
def the_spin_budget_is_at_most_m3_a2_over_d_d02_when_u_is_0():
    """With u = 0 the budget is (m3 A^2 / d)(1 / D0^2 - 1 / (D0 + d t)^2) <= m3 A^2 / (d D0^2)."""
    with given(_nu == 0, _nt >= 0):
        return show(_n_budget(_nt) <= _pm3 * _nA**2 / (_nd * _nD0**2))


@theorem
def the_integral_of_the_bound_bounds_the_drift():
    """The drift of the pair's energy and spin over the tail (md sections 4, 5 and 7).

    A named sorry until 2026-12-18 ("integration of differential inequalities and the
    open-closed bootstrap step"). Now checked by `lasts`, which is that integration and that
    open-closed step: the energy stays below h0 + Q and the speed squared below 2 (a + Q) for all
    time (section 5); the smoothed spin size stays above its start less the budget B(t), for
    every t and every u >= 0, so |L| >= |L0| - B(t): for u = 0, |L| >= |L0| - m3 A^2 / (d D0^2)
    for all time, and for u > 0 the log bound on a finite horizon (section 4; B(t) <= B(T) for
    t <= T is the spin theorem at a still motion, J-drift). Joined by reading: J-drift at the top
    of this file."""
    return (
        the_tide_envelope_at_each_moment()
        and the_speed_is_bounded_by_the_energy_and_the_floor()
        and the_budget_beats_the_bound()
        and the_energy_bootstrap_holds_at_the_start()
        and the_energy_stays_below_its_start_plus_q()
        and the_smoothed_spin_size_falls_no_faster_than_r_times_the_tide()
        and the_smoothed_size_is_within_eps_of_the_size()
        and a_bound_with_every_slack_holds_with_none()
        and the_spin_size_drifts_by_at_most_its_budget()
        and the_spin_budget_is_at_most_m3_a2_over_d_d02_when_u_is_0()
    )
