"""Leaf S2: a spin bootstrap on a compact segment, with all three gaps at once.

Serves node S2 of `LEAF_B.md`. The hand proof is `s2-compact-spin-bootstrap.md`.
Units are dropped (G is carried as `G`): every unknown is a plain number above or at 0.

**Shown by program (exact, for every case).**

1. (Lemma T) For lengths A, B > 0 and c with c^2 >= (A - B)^2, the squared difference of the two
   pulls, times A^4 B^4, is at most c^2 (A + B)^2.
2. (Three tide bounds) With a, b >= d and r <= S1, r <= a + b: r^2 (a+b) / (a^2 b^2) is at most
   2 S1^3 / d^4 (the K asked for), 2 S1^2 / d^3, and 4 S1 / d^2. The last two are sharper.
3. (Kinetic split) Per axis, sum m v^2 = M vc^2 + n12 (v1-v2)^2 + mu3 w^2, so in the centre frame
   the pair's own kinetic energy is at most the whole.
4. (Lagrange) |q x v|^2 + (q.v)^2 = |q|^2 |v|^2 in the plane.
5. (Energy cap) If all gaps are >= d: E_pair <= E + (k_a + k_b) / d.
6. (Floor) s^2 <= 2 n r (k + r Ecap), s^2 >= 2 n d (k + d Ecap) give r >= d, and a strict
   inequality in the hypothesis gives a strict one.
7. (Chain) s0 - K Theta >= sigma >= 0 and s >= s0 - K t, t <= Theta, give s^2 >= sigma^2,
   strictly if t < Theta.
8. (Example) A rational instance with the time it certifies.
9. (Spin rate, J1, in space) Along Newton's equations for three bodies, the spin vector
   n q x q' changes at n G m_c q x (g(a) - g(b)), each axis, and its square at twice the spin
   times that. A vector l that moves at rate w and is not 0 has |d|l|/dt|^2 <= |w|^2. Also
   |p x e| <= |p| |e|, a - b = -q, and A^4 B^4 |g(a) - g(b)|^2 is the left side of item 1 with
   c = |a - b|, where c^2 >= (A - B)^2, so it is at most c^2 (A + B)^2 (item 1 with these
   lengths put in by `where`). Put together, squared: |d s/dt| <= n G m_c r^2 (A+B)/(A^2 B^2).

**Joined by reading, not checked here** (numbered as in the .md):

- J1a. The size step of item 9 is used with l the spin vector and w its rate along Newton's
  equations (the chain rule), where s > 0: the size has no rate where the spin is 0. For the
  square of the size the same rate is checked from Newton's equations directly.
- J1b. The general facts of item 9 (the size step, the cross product, Lemma T in vectors) are
  stated for any vectors and used at l = spin, w = torque, p = q, e = g(a) - g(b), and
  e = a, f = b; and the squared bound of item 9 is read as the bound on |d s/dt|.
- J2. The Jacobi split in 3 axes adds (item 3 is per axis), and the planar Lagrange form.
- J3. The continuation: the set of times where all gaps are >= d is closed and open in I, and a
  solution with gaps >= d on [t0, t] extends past t. This is `the_set_of_good_times_is_open_and_closed`,
  a named sorry below.
- J4. Unknowns of one theorem stand for the same things in the next.

No outside source is used. Note 13 (read) supplies Lemma T and the spin bound in words.
"""

from totum import *

n = unknown("n", above=0)
k = unknown("k", above=0)
r = unknown("r", above=0)
d = unknown("d", above=0)
ec = unknown("Ecap", above=0)  # cap on E_pair, taken >= 0
s = unknown("s", above=0)
s0 = unknown("s0", above=0)
big_k = unknown("K", above=0)
theta = unknown("Theta", above=0)
# The lengths of Lemma T. They are named here, not inside it, so that J1 below can put the
# lengths of two vectors in for them with `where`.
A, B, c2 = unknown("A", above=0), unknown("B", above=0), unknown("c2", above=0)


@theorem
def lemma_t_squared():
    """A^4 B^4 |g(x) - g(y)|^2 = (A-B)^2 (A^2+AB+B^2) + A B c^2 <= c^2 (A+B)^2 if c >= |A-B|.

    Here g(x) = x / |x|^3, A = |x|, B = |y|, c = |x - y|, and 2 x.y = A^2 + B^2 - c^2.
    """
    with given(c2 >= (A - B) ** 2):
        lhs = A**4 + B**4 - A * B * (A**2 + B**2 - c2)
        identity = show(lhs == (A - B) ** 2 * (A**2 + A * B + B**2) + A * B * c2)
        return identity and show(lhs <= c2 * (A + B) ** 2)


@theorem
def the_sum_over_squares_is_below_two_over_d_cubed():
    """a, b >= d gives (a + b) d^3 <= 2 a^2 b^2."""
    a, b = unknown("a", above=0), unknown("b", above=0)
    with given(a >= d, b >= d):
        one = show(a**2 * b**2 >= d**3 * a, using=[a * b**2 >= d**3])
        two = show(a**2 * b**2 >= d**3 * b, using=[b * a**2 >= d**3])
        return show(2 * a**2 * b**2 >= d**3 * (a + b), using=[one, two])


@theorem
def the_tide_bound_with_the_size_cap():
    """a, b >= d, r <= a + b, r <= S1: r^2 (a + b) d^2 <= 4 S1 a^2 b^2.

    If a <= b: a + b <= 2 b, r <= 2 b, so r^2 / b <= 2 r <= 2 S1, and a >= d. Symmetric if b <= a.
    """
    a, b = unknown("a", above=0), unknown("b", above=0)
    s1 = unknown("S1", above=0)
    rr = unknown("rr", above=0)
    with given(a >= d, b >= d, rr <= a + b, rr <= s1):
        if a <= b:
            # r^2 (a+b) d^2 <= 2 b r^2 d^2 and r^2 <= 2 b r <= 2 b S1, so <= 4 b^2 S1 d^2 <= 4 S1 a^2 b^2.
            first = show(rr**2 <= 2 * b * s1, using=[rr <= 2 * b])
            second = show(rr**2 * (a + b) * d**2 <= 4 * b**2 * s1 * d**2, using=[first, a + b <= 2 * b])
            return show(rr**2 * (a + b) * d**2 <= 4 * s1 * a**2 * b**2, using=[second, a**2 >= d**2])
        first = show(rr**2 <= 2 * a * s1, using=[rr <= 2 * a])
        second = show(rr**2 * (a + b) * d**2 <= 4 * a**2 * s1 * d**2, using=[first, a + b <= 2 * a])
        return show(rr**2 * (a + b) * d**2 <= 4 * s1 * a**2 * b**2, using=[second, b**2 >= d**2])


@theorem
def the_suggested_k_is_weaker_than_the_sharp_ones():
    """With a, b >= d, r <= S1, a + b <= 2 S1: r^2 (a+b)/(a^2 b^2) <= 2 S1^3/d^4 (the K asked for).

    Immediate: r^2 <= S1^2, (a+b) <= 2 S1, a^2 b^2 >= d^4. Cleared of denominators.
    """
    a, b = unknown("a", above=0), unknown("b", above=0)
    s1 = unknown("S1", above=0)
    rr = unknown("rr", above=0)
    with given(a >= d, b >= d, rr <= s1, a + b <= 2 * s1):
        return show(rr**2 * (a + b) * d**4 <= 2 * s1**3 * a**2 * b**2)


@theorem
def the_pair_kinetic_energy_is_part_of_the_whole():
    """One axis: m1 v1^2 + m2 v2^2 + m3 v3^2 = M vc^2 + n12 (v1 - v2)^2 + mu3 w^2.

    vc = (m1 v1 + m2 v2 + m3 v3) / M, w = v3 - (m1 v1 + m2 v2) / (m1 + m2), n12 = m1 m2 / (m1 + m2),
    mu3 = (m1 + m2) m3 / M. With vc = 0 (centre frame), the pair's part is at most the whole.
    """
    m1, m2, m3 = (unknown(x, above=0) for x in ("m1", "m2", "m3"))
    v1, v2, v3 = (unknown(x) for x in ("v1", "v2", "v3"))
    mm = m1 + m2 + m3
    vc = (m1 * v1 + m2 * v2 + m3 * v3) / mm
    w = v3 - (m1 * v1 + m2 * v2) / (m1 + m2)
    n12 = m1 * m2 / (m1 + m2)
    mu3 = (m1 + m2) * m3 / mm
    return show(m1 * v1**2 + m2 * v2**2 + m3 * v3**2 == mm * vc**2 + n12 * (v1 - v2) ** 2 + mu3 * w**2)


@theorem
def lagrange_identity_in_the_plane():
    """|q x v|^2 + (q . v)^2 = |q|^2 |v|^2, so s^2 = n^2 (|q|^2 |v|^2 - (q.v)^2) <= n^2 r^2 |v|^2."""
    q1, q2, v1, v2 = (unknown(x) for x in ("q1", "q2", "v1", "v2"))
    cross = q1 * v2 - q2 * v1
    dot = q1 * v1 + q2 * v2
    return show(cross**2 + dot**2 == (q1**2 + q2**2) * (v1**2 + v2**2))


@theorem
def the_pair_energy_has_a_cap_inside_the_compact_region():
    """All gaps >= d: E_pair <= E + (k_a + k_b) / d, with no far-body hypothesis.

    With T the whole kinetic energy (centre frame), T_pair <= T (split above), T = E + U and
    U = k_ij / r + k_a / a + k_b / b. So E_pair = T_pair - k_ij / r <= E + k_a / a + k_b / b.
    Written with u = 1/gap: u_a, u_b <= 1/d.
    """
    t_pair, t_all, e_tot = unknown("Tpair"), unknown("T"), unknown("E")
    kij, ka, kb = (unknown(x, above=0) for x in ("kij", "ka", "kb"))
    ua, ub, uij = (unknown(x, above=0) for x in ("ua", "ub", "uij"))
    with given(
        t_pair <= t_all,
        t_all == e_tot + kij * uij + ka * ua + kb * ub,
        ua * d <= 1,
        ub * d <= 1,
    ):
        return show(t_pair - kij * uij <= e_tot + (ka + kb) / d, using=[ka * ua <= ka / d, kb * ub <= kb / d])


@theorem
def a_spin_above_the_threshold_keeps_the_pair_apart():
    """s^2 <= 2 n r (k + r Ecap) and s^2 >= 2 n d (k + d Ecap) give r >= d.

    Strict form: s^2 > 2 n d (k + d Ecap) gives r > d.
    """
    with given(s**2 <= 2 * n * r * (k + r * ec), s**2 >= 2 * n * d * (k + d * ec)):
        weak = show(r >= d)
    with given(s**2 <= 2 * n * r * (k + r * ec), s**2 > 2 * n * d * (k + d * ec)):
        strong = show(r > d)
    return weak and strong


@theorem
def the_spin_chain_closes():
    """If s0 - K Theta >= sigma >= 0, 0 <= t <= Theta and s >= s0 - K t, then s >= sigma;
    and if t < Theta, then s > sigma. Squared: s^2 >= sigma^2 (resp. >).
    """
    sig = unknown("sigma", above=0)
    t = unknown("t", above=0)
    with given(s0 - big_k * theta >= sig, t <= theta, s >= s0 - big_k * t):
        weak = show(s >= sig) and show(s**2 >= sig**2)
    with given(s0 - big_k * theta >= sig, t < theta, s >= s0 - big_k * t):
        strong = show(s > sig) and show(s**2 > sig**2)
    return weak and strong


@theorem
def the_threshold_is_the_square_of_sigma():
    """sigma^2 = 2 n d (k + d Ecap) is at least 2 n d k (the old threshold). Only this is shown here.
    That d Ecap = max(0, d E + k_a + k_b) is the definition of Ecap, not a checked step."""
    sig = unknown("sigma", above=0)
    with given(sig**2 == 2 * n * d * (k + d * ec)):
        return show(sig**2 >= 2 * n * d * k)


@theorem
def the_set_of_good_times_is_open_and_closed():
    """Continuation. Let A = {t in I : all three gaps >= d on [t0, t]}. A is closed, holds t0,
    and is open in I at each t < t0 + Theta, by the chain above and continuity of the gaps; so
    A = I. Also the solution extends to t while the gaps stay >= d (energy bounds the speeds).
    """
    return sorry(
        "J3: continuity argument (open and closed in I) and extension of the solution while the gaps "
        "are bounded below; read, not checked"
    )


# --- J1, the spin rate, from Newton's equations for three bodies in space (so also in plane). ---
# Pair ij, far body c. q = x_i - x_j, the spin vector is n q x q' with n = m_i m_j / (m_i + m_j),
# and s_ij is its size. a = x_c - x_i and b = x_c - x_j are the other two gap vectors.
G = unknown("G", above=0)
mi, mj, mc = unknown("mi", above=0), unknown("mj", above=0), unknown("mc", above=0)


def _space(name):
    """A vector of three numbers that nobody has chosen."""
    return vector(*(unknown(f"{name}{axis}") for axis in "123"))


xi, xj, xc = _space("xi"), _space("xj"), _space("xc")
vi, vj, vc = _space("vi"), _space("vj"), _space("vc")
q_ij = xi - xj
spin = cross(q_ij, vi - vj) * (mi * mj / (mi + mj))
apart = [norm_squared(xi - xj) > 0, norm_squared(xc - xi) > 0, norm_squared(xc - xj) > 0]
# Free vectors for the general facts below: l moves at the rate w; p, e and f are any vectors.
el, wl, pv, ev, fv = _space("l"), _space("w"), _space("p"), _space("e"), _space("f")


def pull(z):
    """g(z) = z / |z|^3. Only called where |z| > 0 is given."""
    return z / (norm_squared(z) * sqrt(norm_squared(z)))


def newton():
    """How each place and speed changes: a place by its speed, a speed by G m / r^2 toward each
    other body. Only called where all three gaps are given above 0."""
    ai = pull(xj - xi) * (G * mj) + pull(xc - xi) * (G * mc)
    aj = pull(xi - xj) * (G * mi) + pull(xc - xj) * (G * mc)
    ac = pull(xi - xc) * (G * mi) + pull(xj - xc) * (G * mj)
    rates = []
    for place, speed, acceleration in ((xi, vi, ai), (xj, vj, aj), (xc, vc, ac)):
        for axis in range(3):
            rates += [(place[axis], speed[axis]), (speed[axis], acceleration[axis])]
    return rates


def torque():
    """n G m_c q x (g(a) - g(b)). Only called where all three gaps are given above 0."""
    return cross(q_ij, pull(xc - xi) - pull(xc - xj)) * (mi * mj / (mi + mj) * G * mc)


@theorem
def the_spin_turns_only_by_the_far_body():
    """Along Newton's equations, d(n q x q')/dt = n G m_c q x (g(a) - g(b)), each axis.

    The pair's own pull is along q, and q x q = 0, so it drops out. Nothing is taken: the rates
    are those of the three bodies, and the checker works out the rate of each axis of the spin."""
    with given(*apart):
        rates, rate = newton(), torque()
        return all(show(change(spin[axis], rates) == rate[axis]) for axis in range(3))


@theorem
def the_squared_spin_changes_at_twice_the_spin_times_the_torque():
    """Along Newton's equations, d(s^2)/dt = 2 (n q x q').(n G m_c q x (g(a) - g(b)))."""
    with given(*apart):
        return show(change(norm_squared(spin), newton()) == 2 * dot(spin, torque()))


@theorem
def the_size_of_a_moving_vector_changes_no_faster_than_the_vector():
    """If l moves at the rate w and l is not 0, then |l| changes at (l.w)/|l|, whose square is at
    most |w|^2. So |d|l|/dt| <= |w|. (The size of the spin is s_ij, and its rate is the torque.)"""
    with given(norm_squared(el) > 0):
        size = sqrt(norm_squared(el))
        rate = change(size, [(el[axis], wl[axis]) for axis in range(3)])
        one = show(rate * size == dot(el, wl))
        two = show(dot(el, wl) ** 2 <= norm_squared(el) * norm_squared(wl))
        facts = [
            rate * size == dot(el, wl),
            dot(el, wl) ** 2 <= norm_squared(el) * norm_squared(wl),
        ]
        return one and two and show(rate**2 <= norm_squared(wl), using=facts)


@theorem
def a_cross_product_is_at_most_the_product_of_the_lengths():
    """|p x e|^2 <= |p|^2 |e|^2.

    With p = q and e = g(a) - g(b): |q x (g(a) - g(b))| <= r |g(a) - g(b)|."""
    return show(norm_squared(cross(pv, ev)) <= norm_squared(pv) * norm_squared(ev))


@theorem
def the_other_two_gap_vectors_differ_by_the_pair_vector():
    """(x_c - x_i) - (x_c - x_j) = -(x_i - x_j), so |a - b| = r, the c of Lemma T."""
    return (xc - xi) - (xc - xj) == -q_ij and show(
        norm_squared((xc - xi) - (xc - xj)) == norm_squared(q_ij)
    )


@theorem
def lemma_t_in_vectors():
    """For vectors e, f that are not 0, with A = |e|, B = |f|, c^2 = |e - f|^2:
    A^4 B^4 |g(e) - g(f)|^2 = A^4 + B^4 - A B (A^2 + B^2 - c^2), and c^2 >= (A - B)^2, so by
    Lemma T (with these lengths put in) it is at most c^2 (A + B)^2."""
    with given(norm_squared(ev) > 0, norm_squared(fv) > 0, norm_squared(ev - fv) > 0):
        aa, bb, cc = norm_squared(ev), norm_squared(fv), norm_squared(ev - fv)
        la, lb = sqrt(aa), sqrt(bb)
        lhs = la**4 + lb**4 - la * lb * (la**2 + lb**2 - cc)
        one = show(norm_squared(pull(ev) - pull(fv)) * la**4 * lb**4 == lhs)
        two = show(cc >= (la - lb) ** 2, using=[la * lb - dot(ev, fv)])
        lengths = lemma_t_squared.where([(A, la), (B, lb), (c2, cc)])
        return one and two and show(lhs <= cc * (la + lb) ** 2, using=[lengths])


@theorem
def the_pieces_give_the_tide_bound():
    """Squared, and cleared: rate^2 <= |W|^2, |W|^2 <= (n G m_c)^2 r^2 |D|^2 and
    |D|^2 A^4 B^4 <= r^2 (A + B)^2 give rate^2 A^4 B^4 <= (n G m_c)^2 r^4 (A + B)^2, that is
    |d s/dt| <= n G m_c r^2 (A + B) / (A^2 B^2), the torque bound of section 3 of the md."""
    rate, w2, d2, kk, rr = (unknown(x) for x in ("rate", "W2", "D2", "kk", "rr"))
    ab = A**4 * B**4
    with given(rate**2 <= w2, w2 <= kk * rr * d2, d2 * ab <= rr * (A + B) ** 2, kk >= 0, rr >= 0):
        one = show(rate**2 * ab <= w2 * ab)
        two = show(w2 * ab <= kk * rr * d2 * ab)
        three = show(kk * rr * d2 * ab <= kk * rr * rr * (A + B) ** 2)
        steps = [rate**2 * ab <= w2 * ab, w2 * ab <= kk * rr * d2 * ab]
        steps.append(kk * rr * d2 * ab <= kk * rr * rr * (A + B) ** 2)
        bound = show(rate**2 * ab <= kk * rr * rr * (A + B) ** 2, using=steps)
        return one and two and three and bound


@theorem
def the_spin_rate_is_the_tide_in_the_plane():
    """d s_ij / dt has size at most n G m_c r |g(a) - g(b)| <= n G m_c r^2 (A + B) / (A^2 B^2), with
    a, b the other two gap vectors and A, B their lengths. Shown in space, so also in the plane.

    A conjunction of the checked pieces above. Joined by reading (J1a, J1b in the header): the
    size step is used with l the spin and w its rate (the chain rule, where s_ij > 0), and the
    general facts are used at the vectors named in their docstrings."""
    return (
        the_spin_turns_only_by_the_far_body()
        and the_squared_spin_changes_at_twice_the_spin_times_the_torque()
        and the_size_of_a_moving_vector_changes_no_faster_than_the_vector()
        and a_cross_product_is_at_most_the_product_of_the_lengths()
        and the_other_two_gap_vectors_differ_by_the_pair_vector()
        and lemma_t_in_vectors()
        and the_pieces_give_the_tide_bound()
    )


@theorem
def the_whole_chain_for_all_three_pairs():
    """A conjunction of the pieces, not a derivation: that they compose into the theorem (md, steps 1-5)
    is joined by reading (J4). For a pair ij with third mass m: the bootstrap holds when
    Theta K_ij <= s_ij(t0) - sigma_ij for all three ij, gaps >= d at t0, and diameter <= S1 on I.
    Rests on J1 and J3 above."""
    return (
        lemma_t_squared()
        and the_sum_over_squares_is_below_two_over_d_cubed()
        and the_tide_bound_with_the_size_cap()
        and the_suggested_k_is_weaker_than_the_sharp_ones()
        and the_pair_kinetic_energy_is_part_of_the_whole()
        and lagrange_identity_in_the_plane()
        and the_pair_energy_has_a_cap_inside_the_compact_region()
        and a_spin_above_the_threshold_keeps_the_pair_apart()
        and the_spin_chain_closes()
        and the_spin_rate_is_the_tide_in_the_plane()
        and the_set_of_good_times_is_open_and_closed()
    )


# --- 8. A rational example. ---
# Masses 1, 1, 1 (so n = 1/2, k = 1, G = 1), d = 1/10, S1 = 4, E = -1.
# E_cap = max(0, E + 2/d) = 19; d E_cap = 19/10. sigma^2 = 2 n d (k + d Ecap) = (1/10)(29/10) = 29/100.
# K'' = 4 n G m S1 / d^2 = 4 (1/2) 4 / (1/100) = 800; K' = 2 n G m S1^2/d^3 = 16000; K = 2 n G m S1^3/d^4 = 640000.
# With s0 = 1: s0 - sigma = 1 - sqrt(29)/10 > 0.46, so Theta <= 0.46/800, about 0.00057, is certified.
_N, _K, _D, _S1, _E = exact("1/2"), 1, exact("1/10"), 4, -1
_ecap = max(0, _E + 2 / _D)
_sig2 = 2 * _N * _D * (_K + _D * _ecap)
_K2 = 4 * _N * _S1 / _D**2
_K1 = 2 * _N * _S1**2 / _D**3
_K0 = 2 * _N * _S1**3 / _D**4
assert _ecap == 19
assert _sig2 == exact("29/100")
assert (_K2, _K1, _K0) == (800, 16000, 640000)
assert _K2 <= _K1 <= _K0
# Theta = 1/2000 = 0.0005: Theta K'' = 2/5, s0 - Theta K'' = 3/5, and (3/5)^2 = 9/25 > 29/100.
assert (1 - exact("1/2000") * _K2) ** 2 >= _sig2


@main
def show_the_example():
    print("E_cap =", _ecap, " sigma^2 =", _sig2, " K'', K', K =", _K2, _K1, _K0)
    print("certified time at s0 = 1: Theta <= (1 - sigma) / K'' with sigma^2 =", _sig2)
