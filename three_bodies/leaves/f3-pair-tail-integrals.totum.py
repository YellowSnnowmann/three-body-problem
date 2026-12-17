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
  1-Lipschitz (join 3).
- J-tide (2026-12-17): the tidal bound |f| <= 2 m3 r / (R - r)^3 is checked in pieces (section
  "The tidal bound" below), with no mean value inequality. Read: the scalar core
  `the_tide_bound_from_lemma_t_and_the_far_gaps` is used with X = |F(e) - F(g)|^2, a = |e|,
  b = |g|, dd = R - r, cc = r^2, mm = m3, and its givens are the claims of the checked vector
  pieces, with dd > 0 from r < R and X, cc >= 0 as squares of sizes; |f| = m3 |F(e) - F(g)| is
  |k l| = k |l| (checked for every vector) at k = m3, l = F(g) - F(e); and e = x1 - x3,
  g = x2 - x3 (the identities x1 - x2 = e - g, x3 - c = -(m1 e + m2 g)/M are checked;
  |x3 - c| = |m1 e + m2 g| / M by |k l| = k |l| at k = 1/M and |-l| = |l|). Lemma T is
  s2-compact-spin-bootstrap's `lemma_t_squared` (used, not edited).
- The integral of a bounded-by-integrand is bounded by the integral of the bound; the fundamental theorem
  of calculus for the primitives checked below; the continuity (open and closed) step of the bootstrap.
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


@theorem
def the_integral_of_the_bound_bounds_the_drift():
    """Not shown: the fundamental theorem of calculus and the continuity (bootstrap) argument."""
    return sorry("integration of differential inequalities and the open-closed bootstrap step")
