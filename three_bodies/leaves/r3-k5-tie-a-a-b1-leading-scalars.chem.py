"""Leaf r3-k5-tie-a-a-b1-leading-scalars (H773, note 187 s.4, notes 129 and 130).

Main result: the A_a scalar of note 130 (row r = 2, b = 0, L = p - a) is divisible by p for
every a >= 1, at every large selected prime. Each pair of tides gives, in its top-weight part,
the constant K0(l1, l2) times (1/N) y d/dy (W^N), W the "isotropic Kepler" series. Its
coefficient at frequency p = N + a is K0 * (p/N) * (a p-integral number).

Joins by reading or by hand, not checked here (all listed in the markdown):
  J1. The order table and the loss count (2) of note 130 s.1; r = 2 row: two single tides
      l1 + l2 = p - a, one inner bracket, d = 0, every f B bracket after the divisions.
      Read, not rederived.
  J2. That initial component is a sum, with rational coefficients fixed by the normalising
      scheme, of inner brackets {T_l1, chi_l2}, chi = delta^-1 (1 - M) T (Lie series to second
      order). Read in note 129 s.2; the Lie-series form is textbook.
  J3. Top weight: only z^l (z = q1 + i q2) of each tide matters, and inclination brackets
      vanish. Hand argument in the markdown, section 2.
  J4. The complex Kepler relations z/a = (1+b)/2 W - eps + eps^2/(2(1+b)W),
      i lam = log W - (epsb W - eps/W)/2, and the Poincare chart. Hand derivation, markdown
      section 3 (textbook Kepler and Poincare variables).
  J5. The chain rule for W, given its implicit derivatives (checked here as algebra).
  J6. Rank lifting and the u-chart pole orders (notes 129 s.7, 130 s.3, 187 s.2), as in leaf r2.
"""

from chemlean import *

# ---------------------------------------------------------------- (i) finiteness


@theorem
def a_below_six_needs_a_lambda_below_two():
    """4 + a d < 6 and d >= lam > 0 give a lam < 2, so a < 2/lam: finitely many a, whatever p."""
    a, d, lam = unknown("a"), unknown("d"), unknown("lam")
    with given(lam > 0, d >= lam, a >= 1, 4 + a * d < 6):
        show(a * d >= a * lam)
        show(a * lam < 2)
        return show(a < 2 / lam)


@theorem
def one_a_per_sign_per_order():
    """For d > 0 and a < b the orders 4 + a d and 4 + b d differ."""
    a, b, d = unknown("a"), unknown("b"), unknown("d")
    with given(d > 0, a < b):
        show((b - a) * d > 0)
        return show(4 + a * d < 4 + b * d)


@theorem
def a_tie_with_b_one_below_six_forces_a_above_two():
    """4 + a d = 5 + d < 6 with d > 0 gives a > 2 (the count of leaf r2, rechecked)."""
    a, d = unknown("a"), unknown("d")
    with given(d > 0, 4 + a * d == 5 + d, 5 + d < 6):
        show((a - 1) * d == 1)
        show(d < 1)
        show((a - 2) * d == 1 - d)
        return show(a > 2)


# ---------------------------------------------------------------- the isotropic Kepler series
# W solves i lam = log W - E W / 2, E = zb / m, m = sqrt(Lam). Write den = 1 - E W / 2.
# Implicit derivatives (J5): -i dW/dlam = W/den, dW/dE = W^2/(2 den).

W, zb, m = unknown("W"), unknown("zb"), unknown("m")
l1, l2 = unknown("l1"), unknown("l2")


def _den():
    return 1 - zb * W / (2 * m)


@theorem
def implicit_derivatives_of_w():
    """From i lam = log W - E W/2: (1/W - E/2) W_lam = i and (1/W - E/2) W_E = W/2."""
    with given(W != 0, m > 0, 2 * m - W * zb != 0):
        E, den = zb / m, _den()
        show((1 / W - E / 2) * (W / den) == 1)
        return show((1 / W - E / 2) * (W**2 / (2 * den)) == W / 2)


def _d_w(r):
    return change(r, [(W, 1)])


def _lam(r, n):
    """-i d/dlam of W^n r, divided by W^n, at fixed Lam, zeta, zb."""
    return (n * r / W + _d_w(r)) * W / _den()


def _big_lam(r, n, s):
    """d/dLam of Lam^s W^n r, divided by Lam^s W^n; Lam = m^2, dW/dLam = -W^2 zb/(4 m^3 den)."""
    return s * r / m**2 + change(r, [(m, 1)]) / (2 * m) + (n * r / W + _d_w(r)) * (-(W**2) * zb / (4 * m**3 * _den()))


def _zb(r, n):
    """d/dzb of W^n r, divided by W^n; dW/dzb = W^2/(2 m den)."""
    return change(r, [(zb, 1)]) + (n * r / W + _d_w(r)) * W**2 / (2 * m * _den())


# first-order coefficient of z / Lam^2 in zeta, at zeta = 0
def _c():
    return (W**2 * zb**2 + 4 * W * m * zb - 24 * m**2) / (8 * m**2 * (2 * m - W * zb))


@theorem
def first_order_kepler_coefficient():
    """Linearising J4 at zeta = 0: epsb = E (1 - zeta zb/(8 Lam)), eps = zeta/m, (1+b)/2 = 1 - zeta zb/(4 Lam),
    so z/Lam^2 = W + zeta c with c = w1 - zb W/(4 m^2) - 1/m and
    w1 (1/W - E/2) = -zb^2 W/(16 m^3) - 1/(2 m W)."""
    with given(W != 0, m > 0, 2 * m - W * zb != 0):
        E = zb / m
        w1 = (-(zb**2) * W / (16 * m**3) - 1 / (2 * m * W)) / (1 / W - E / 2)
        return show(w1 - zb * W / (4 * m**2) - 1 / m == _c())


# chi_2 = delta^-1 z^l2 = -i Lam^(2 l2 + 3) W^l2 (C0 + zeta C1)
def _c0():
    return (2 * (l2 + 1) * m - l2 * W * zb) / (2 * l2 * (l2 + 1) * m)


def _c1():
    return -(
    -(W**2) * l2**2 * zb**2
    + W**2 * l2 * zb**2
    - 4 * W * l2**2 * m * zb
    + 4 * W * m * zb
    + 24 * l2**2 * m**2
    + 24 * l2 * m**2
) / (16 * W * m**3 * (l2 - 1) * (l2 + 1))


@theorem
def chi_two_solves_the_homological_equation():
    """n d/dlam chi_2 = z^l2 at orders zeta^0 and zeta^1 (n = Lam^-3). Both pieces are sums of
    W^k with k >= 1 times W^(l2 - 1), so chi_2 has no frequency-zero part."""
    with given(W != 0, m > 0, 2 * m - W * zb != 0, l2 >= 2, l2 - 1 > 0, (l2 * l2 - 1) * (2 * m - W * zb) != 0):
        show(_lam(_c0(), l2) == 1)
        return show(_lam(_c1(), l2) == l2 * _c() / W)


@theorem
def top_weight_bracket_of_two_tides():
    """At zeta = 0 (no eps, only epsb): {z^l1, delta^-1 z^l2} = Lam^(2N+3) W^N * B with
    B = -6 l1 / (l2 (l2^2 - 1) m (2m - W zb)), that is K0 Lam^(2N+2) W^N/den with
    K0 = -3 l1/(l2 (l2^2 - 1)). Bracket {f,g} = f_lam g_Lam - f_Lam g_lam - 2i (f_zeta g_zb - f_zb g_zeta);
    the factors i cancel (f_lam = i L(f), g = -i C)."""
    s1, s2 = 2 * l1, 2 * l2 + 3
    with given(W != 0, m > 0, 2 * m - W * zb != 0, l2 >= 2, l2 - 1 > 0, (l2 * l2 - 1) * (2 * m - W * zb) != 0):
        f1 = l1 * _c() / W  # zeta-coefficient of z^l1 / (Lam^(2 l1) W^l1)
        c0, c1 = _c0(), _c1()
        b = (
            _lam(1, l1) * _big_lam(c0, l2, s2)
            - _big_lam(1, l1, s1) * _lam(c0, l2)
            - 2 * (f1 * _zb(c0, l2) - _zb(1, l1) * c1)
        )
        return show(b == -6 * l1 / (l2 * m * (l2 - 1) * (l2 + 1) * (2 * m - W * zb)))


@theorem
def top_weight_bracket_is_a_lambda_derivative():
    """W^N/den = (1/N) y d/dy (W^N), y = e^(i lam): since y W_y = -i W_lam = W/den."""
    n = unknown("N")
    with given(W != 0, m > 0, 2 * m - W * zb != 0, n >= 1):
        return show(_lam(1, n) == n / _den())


# ---------------------------------------------------------------- integrality of W = y exp(x W)


def _series_w(order):
    """Coefficients w[k][j] of x^k y^j in W = y exp(x W), exact, by iteration."""
    w = {(0, 1): 1}
    for _ in range(order + 1):
        new = {(0, 1): 1}
        # exp(x W) up to x^order
        e = {(0, 0): 1}
        term = {(0, 0): 1}
        for j in range(1, order + 1):
            nxt = {}
            for (k1, y1), c1 in term.items():
                for (k2, y2), c2 in w.items():
                    k = k1 + k2 + 1
                    if k <= order:
                        nxt[(k, y1 + y2)] = nxt.get((k, y1 + y2), 0) + c1 * c2 / j
            term = nxt
            for key, val in term.items():
                e[key] = e.get(key, 0) + val
        for (k, y), c in e.items():
            if k >= 1:
                new[(k, y + 1)] = new.get((k, y + 1), 0) + c
        w = new
    return w


def _power(w, n, order):
    out = {(0, 0): 1}
    for _ in range(n):
        nxt = {}
        for (k1, y1), c1 in out.items():
            for (k2, y2), c2 in w.items():
                if k1 + k2 <= order:
                    nxt[(k1 + k2, y1 + y2)] = nxt.get((k1 + k2, y1 + y2), 0) + c1 * c2
        out = nxt
    return out


@theorem
def w_power_coefficients_match_lagrange_at_named_values():
    """[x^a y^(N+a)] W^N = N (N+a)^(a-1)/a!, checked exactly for N = 2..6, a = 0..4.
    (Only integrality away from a! is used; this is a check, not the proof.)"""
    w = _series_w(4)
    ok = True
    fact = [1, 1, 2, 6, 24]
    for n in range(2, 7):
        wn = _power(w, n, 4)
        ok = ok and wn[(0, n)] == 1
        for a in range(1, 5):
            ok = ok and wn.get((a, n + a), 0) == n * (n + a) ** (a - 1) / fact[a]
    return ok


@theorem
def frequency_p_coefficient_is_k0_times_p_over_n():
    """The coefficient of x^a y^p (p = N + a) in W^N/(1 - x W) is (p/N) [x^a y^p] W^N,
    which is (N + a)^a / a!: divisible by p = N + a when a >= 1. Checked for N = 2..6, a = 1..4."""
    w = _series_w(4)
    ok = True
    fact = [1, 1, 2, 6, 24]
    for n in range(2, 7):
        wn = _power(w, n, 4)
        # 1/(1 - x W) = sum (x W)^j
        geo = {(0, 0): 1}
        acc = {(0, 0): 1}
        for _ in range(4):
            nxt = {}
            for (k1, y1), c1 in acc.items():
                for (k2, y2), c2 in w.items():
                    if k1 + k2 + 1 <= 4:
                        nxt[(k1 + k2 + 1, y1 + y2)] = nxt.get((k1 + k2 + 1, y1 + y2), 0) + c1 * c2
            acc = nxt
            for key, val in acc.items():
                geo[key] = geo.get(key, 0) + val
        prod = {}
        for (k1, y1), c1 in wn.items():
            for (k2, y2), c2 in geo.items():
                if k1 + k2 <= 4:
                    prod[(k1 + k2, y1 + y2)] = prod.get((k1 + k2, y1 + y2), 0) + c1 * c2
        for a in range(1, 5):
            p = n + a
            lhs = prod.get((a, p), 0)
            ok = ok and lhs == p * wn.get((a, p), 0) / n and lhs == p**a / fact[a]
    return ok


@theorem
def k0_and_n_are_units_mod_p():
    """2 <= l2 <= p - a - 2 and N = p - a with 1 <= a < p: l2, l2 - 1, l2 + 1, N lie in [1, p - 1]."""
    p, a, l = unknown("p"), unknown("a"), unknown("l")
    with given(a >= 1, a < p, l >= 2, l <= p - a - 2):
        show(l - 1 >= 1)
        show(l + 1 <= p - 1)
        show(p - a >= 1)
        return show(p - a <= p - 1)


@theorem
def a_scalar_is_zero_mod_p_at_named_primes():
    """Sum over all splits l1 + l2 = p - a (2 <= l1, l2) of K0(l1, l2) p^a/(a! 2^a), each term times any
    p-integral weight (here M_l1 M_l2 a_l1 a_l2 is p-integral), is 0 mod p. Checked at p = 13, 17, 29, 37,
    a = 1, 2, 3 with the actual weights for alpha = 1/3."""
    alpha, gamma = 1 / 3, 2 / 3

    def binom(n, k):
        r = 1
        for i in range(k):
            r = r * (n - i) / (i + 1)
        return r

    ok = True
    for p in (13, 17, 29, 37):
        for a in (1, 2, 3):
            total = 0
            for a1 in range(2, p - a - 1):
                a2 = p - a - a1
                if a2 < 2:
                    continue
                mm = (alpha * (-gamma) ** a1 + gamma * alpha**a1) * (alpha * (-gamma) ** a2 + gamma * alpha**a2)
                ll = binom(2 * a1, a1) / 2**a1 * binom(2 * a2, a2) / 2**a2
                k0 = -3 * a1 / (a2 * (a2 - 1) * (a2 + 1))
                fact = [1, 1, 2, 6][a]
                total = total + mm * ll * k0 * p**a / (fact * 2**a)
            # total = p * (fraction with denominator prime to p)
            q = total / p
            ok = ok and (q.denominator % p != 0)
    return ok


# ---------------------------------------------------------------- the joins


@theorem
def r_two_initial_component_is_a_sum_of_single_brackets():
    """J1 + J2: the r = 2 initial component at frequency sigma p is a rational combination of
    {T_l1, chi_l2}, l1 + l2 = p - a, with no f B bracket before the divisions."""
    return sorry("note 129 s.2 and note 130 s.1 (read, not rederived); Lie series to second order (textbook)")


@theorem
def only_the_top_weight_holomorphic_part_contributes():
    """J3: the G_sigma^(p-a) part of {T_l1, chi_l2} is a_l1 a_l2 M_l1 M_l2 c^2 R^-(p-a+2) G^(p-a) times
    {z^l1, delta^-1 z^l2}, and inclination brackets vanish at zero inclination."""
    return sorry("hand argument, markdown section 2")


# Prints:
#
#     A_a scalar: K0 * (p/N) * [x^a y^p] W^N, divisible by p for a >= 1
#
@main
def summary():
    print("A_a scalar: K0 * (p/N) * [x^a y^p] W^N, divisible by p for a >= 1")
