"""Leaf b6-focus-f-f1-a3: F1 on the narrow tower-sign route.

Child F1 of parent F of LEAF_B.md: decide the exact energy sign and perform certified
finite tracking for each exact start.  This program is the machine-checked core of the
hand proof in b6-focus-f-f1-a3.md.

Machine-checked here (exact arithmetic only; no float, no Decimal):

  (A) The total energy of three bodies is kept by the library gravity (an instance of
      `change(...) == 0`, the exact integral of the flow).
  (B) The centre-frame kinetic energy equals the Jacobi pair sum (the Lagrange identity),
      so the energy is a rational plus three rational multiples of 1/r_ij.
  (C) The a1-free tower sign rule decides the energy sign at depth <= 3; it agrees with an
      independent bracket oracle on random and exhaustive grids, is order independent, and
      catches a dependent-radical exact zero.
  (D) The Kepler joins: the apsides of the osculating pair are the roots of the radial
      quadratic 2 eps r^2 + 2K r - h^2 = 0, their sum and product give a and a^2(1-e^2),
      and e^2 >= 0 follows from the reality of the radial motion.
  (E) The enclosure interface scalar facts: a strict margin beats the enclosure width, and
      an enclosure around an exact zero straddles it (so equality is not an interval test).
  (F) The Euler error recursion and its geometric closed form (the finite-tracking core).

The hand proofs of the analytic facts (Picard-Lindelof, the C^2 bound, the Euler local
error, the bootstrap) are in the .md; nothing there is a read join.
"""

import random
from fractions import Fraction as Q
from math import factorial, isqrt

from chemlean import *

a4 = use("a4-sign-tower")
Tower, Num = a4.Tower, a4.Num
_raw = use("interacting_bodies")


# ---------------------------------------------------------------------------
# (A) The energy is an exact integral: the library gravity keeps it.
# ---------------------------------------------------------------------------


def _body(name):
    return _raw.body(
        unknown(f"m{name}", "kg", above=0),
        [unknown(f"{way}{name}", "m") for way in "xyz"],
        [unknown(f"{way}{name}'", "m/s") for way in "xyz"],
    )


def _apart(one, other):
    """The distance between two library bodies."""
    return sqrt(sum((a - b) ** 2 for a, b in zip(one.place, other.place, strict=True)))


@theorem
def the_energy_of_the_three_bodies_is_kept():
    """While no two meet, the energies of motion and of gravity always add up the same.

    This is the exact integral that carries the start sign of E to every later time;
    it is checked by `change(...) == 0`, not read.
    """
    a, b, c = bodies = [_body(name) for name in "abc"]
    pairs = [(a, b), (a, c), (b, c)]
    strength = unknown("G", "m^3 kg^-1 s^-2", above=0)
    pull = _raw.gravity(strength)
    with given(*(_apart(one, other) > 0 for one, other in pairs)):
        rates = []
        for one in bodies:
            pulls = [pull(one, other) for other in bodies if other is not one]
            for place, speed, *forces in zip(one.place, one.velocity, *pulls, strict=True):
                rates += [(place, speed), (speed, sum(forces) / one.mass)]
        stored = sum(strength * x.mass * y.mass / _apart(x, y) for x, y in pairs)
        return show(change(_raw.energy_of_motion(bodies) - stored, rates) == 0)


# ---------------------------------------------------------------------------
# (B) The centre-frame kinetic energy is the Jacobi pair sum.
# ---------------------------------------------------------------------------


@theorem
def the_frame_kinetic_energy_is_the_pair_sum():
    """sum_i m_i (v_i - V)^2 = sum_{i<j} m_i m_j (v_i - v_j)^2 / M.

    One space direction suffices; summing the identity over the three directions gives
    the vector statement.  This is the algebra behind E = T - G sum m_i m_j / r_ij.
    """
    m1, m2, m3 = (unknown(name, above=0) for name in ("m1", "m2", "m3"))
    v1, v2, v3 = (unknown(name) for name in ("v1", "v2", "v3"))
    M = m1 + m2 + m3
    V = (m1 * v1 + m2 * v2 + m3 * v3) / M
    return show(
        m1 * (v1 - V) ** 2 + m2 * (v2 - V) ** 2 + m3 * (v3 - V) ** 2
        == (m1 * m2 * (v1 - v2) ** 2 + m1 * m3 * (v1 - v3) ** 2 + m2 * m3 * (v2 - v3) ** 2) / M
    )


@theorem
def one_over_a_distance_is_a_rational_times_its_square_root():
    """For q > 0, 1/sqrt(q) = sqrt(q)/q: each 1/r_ij is a rational multiple of sqrt(q_ij).

    So E = K + sum c_ij sqrt(q_ij) with rational K, c_ij, q_ij > 0, the form the tower
    signs.
    """
    q = unknown("q", above=0)
    with given(q > 0):
        return show(1 / sqrt(q) == sqrt(q) / q)


@theorem
def the_inverse_radius_obeys_the_polynomial_rate():
    """With r^2 = q.q and rho r = 1, the radial rate r' = (q.u)/r gives rho' = -rho^3 (q.u).

    So adjoining rho = 1/r turns the three-body field into a polynomial field with
    rational coefficients; the Euler certificate is exact in the tower because no new
    square root is taken after the start.
    """
    q, u, r, rho = (unknown(n) for n in ("q", "u", "r", "rho"))
    with given(r > 0), given(rho > 0, rho * r == 1):
        return show(-(rho**2) * (q * u / r) == -(rho**3) * (q * u))


# ---------------------------------------------------------------------------
# (C) The a1-free tower sign route for E, and an independent bracket oracle.
# ---------------------------------------------------------------------------


def squarefree_part_int(n):
    """The squarefree part s of a positive integer n, where n = s * m * m."""
    s, p = 1, 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2 == 1:
            s *= p
        p += 1
    return s * n


def square_class(q):
    return squarefree_part_int(q.numerator * q.denominator)


def merge(terms):
    out = {}
    for a, num, den in terms:
        s = square_class(Q(num, den))
        k = isqrt((num * den) // s)
        out[s] = out.get(s, Q(0)) + Q(a) * Q(k, den)
    return {s: c for s, c in out.items() if c != 0}


def bracket_sign(dform, cap=4000):
    items = sorted(dform.items())
    if not items:
        return 0
    for b in range(cap + 1):
        lo = hi = Q(0)
        for s, c in items:
            t = isqrt(s << (2 * b))
            s_lo, s_hi = Q(t, 1 << b), Q(t + 1, 1 << b)
            if c > 0:
                lo, hi = lo + c * s_lo, hi + c * s_hi
            else:
                lo, hi = lo + c * s_hi, hi + c * s_lo
        if lo > 0:
            return 1
        if hi < 0:
            return -1
    raise RuntimeError("bracket cap reached")


def three_body_energy(m, G, x, v):
    """Rational squared gaps q_ij, centre-frame kinetic T, inner data uu and h2."""
    m1, m2, m3 = (Q(c) for c in m)
    M = m1 + m2 + m3
    q = {}
    for i, j in ((0, 1), (1, 2), (0, 2)):
        d = [Q(x[i][k]) - Q(x[j][k]) for k in range(3)]
        q[(i, j)] = d[0] * d[0] + d[1] * d[1] + d[2] * d[2]
    w = [sum(m[i] * Q(v[i][k]) for i in range(3)) / M for k in range(3)]
    T = (
        sum(m[i] * sum(Q(v[i][k]) ** 2 for k in range(3)) / 2 for i in range(3))
        - M * sum(w[k] ** 2 for k in range(3)) / 2
    )
    rel = [Q(x[0][k]) - Q(x[1][k]) for k in range(3)]
    uvel = [Q(v[0][k]) - Q(v[1][k]) for k in range(3)]
    uu = sum(c * c for c in uvel)
    h2 = (
        (rel[1] * uvel[2] - rel[2] * uvel[1]) ** 2
        + (rel[2] * uvel[0] - rel[0] * uvel[2]) ** 2
        + (rel[0] * uvel[1] - rel[1] * uvel[0]) ** 2
    )
    return {"m": (m1, m2, m3), "G": Q(G), "q": q, "T": T, "uu": uu, "h2": h2}


def f1_tower_sign(d, order=(0, 1, 2)):
    """Sign of E = T - G sum m_i m_j / r_ij by a depth-3 tower over the rationals."""
    m1, m2, m3 = d["m"]
    G, T, q = d["G"], d["T"], d["q"]
    pairs = [(0, 1), (1, 2), (0, 2)]
    t = Tower()
    gen = {}
    for idx in order:
        i, j = pairs[idx]
        gen[(i, j)] = Num.const(t, Q(1) / q[(i, j)]).sqrt()  # = 1 / r_ij
    E = Num.const(t, T) - G * (
        m1 * m2 * gen[(0, 1)] + m1 * m3 * gen[(0, 2)] + m2 * m3 * gen[(1, 2)]
    )
    return E.sign()


def f1_oracle_sign(d):
    """The same E by the flat-squarefree form and the independent rational bracket."""
    m1, m2, m3 = d["m"]
    G, T, q = d["G"], d["T"], d["q"]
    terms = [(Q(T), 1, 1)]
    for c, qq in (
        (-G * m1 * m2, q[(0, 1)]),
        (-G * m1 * m3, q[(0, 2)]),
        (-G * m2 * m3, q[(1, 2)]),
    ):
        if c != 0:
            terms.append((Q(c), Q(qq).denominator, Q(qq).numerator))
    return bracket_sign(merge(terms))


@theorem
def the_tower_energy_sign_matches_the_bracket_oracle():
    """Tower (depth 3, a1-free) and the independent flat bracket agree on 400 random starts.

    Agreement is a check of the algebra; the correctness of the rule is the hand induction
    of a4 section 4, machine-checked in its local identities.
    """
    rng = random.Random(20261213)
    for _ in range(400):
        m = [Q(rng.randint(1, 5)) for _ in range(3)]
        x = [[Q(rng.randint(-8, 8), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
        v = [[Q(rng.randint(-6, 6), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
        if any(x[i] == x[j] for i in range(3) for j in range(i + 1, 3)):
            continue
        d = three_body_energy(m, Q(rng.randint(1, 3)), x, v)
        if f1_tower_sign(d) != f1_oracle_sign(d):
            return False
    return True


@theorem
def the_tower_energy_sign_is_right_on_an_exhaustive_grid():
    """Exhaustive finite grid of squared gaps, masses and rational kinetic energies."""
    qs = [Q(1), Q(2), Q(4), Q(8), Q(9), Q(18)]
    for q12 in qs:
        for q13 in qs:
            for q23 in qs:
                for m1 in (Q(1), Q(2), Q(3)):
                    for m2 in (Q(1), Q(2), Q(3)):
                        for m3 in (Q(1), Q(2), Q(3)):
                            for T in (Q(-2), Q(0), Q(1, 3), Q(5)):
                                d = {
                                    "m": (m1, m2, m3),
                                    "G": Q(1),
                                    "q": {(0, 1): q12, (1, 2): q23, (0, 2): q13},
                                    "T": T,
                                    "uu": Q(0),
                                    "h2": Q(0),
                                }
                                if f1_tower_sign(d) != f1_oracle_sign(d):
                                    return False
    return True


@theorem
def the_tower_is_order_independent_and_catches_a_dependent_zero():
    """All six orders of the radicands give one sign; sqrt 2 + sqrt 8 - 3 sqrt 2 is exactly 0."""
    orders = [(0, 1, 2), (2, 1, 0), (1, 0, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1)]
    rng = random.Random(7)
    for _ in range(200):
        m = [Q(rng.randint(1, 5)) for _ in range(3)]
        x = [[Q(rng.randint(-8, 8), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
        v = [[Q(rng.randint(-6, 6), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
        if any(x[i] == x[j] for i in range(3) for j in range(i + 1, 3)):
            continue
        d = three_body_energy(m, Q(rng.randint(1, 3)), x, v)
        if len({f1_tower_sign(d, order) for order in orders}) != 1:
            return False
    t = Tower()
    a, b = Num.const(t, 2).sqrt(), Num.const(t, 8).sqrt()
    return (a + b - 3 * a).sign() == 0 and (a - b).sign() < 0 and (b - 2 * a).sign() == 0


@theorem
def the_energy_route_catches_an_exact_zero_three_body_start():
    """The rational Euler start masses 2,1,2 at -3,0,3 with speeds -1,0,1 has E = 0.

    T = 2 and U = 2/3 + 4/6 + 2/3 = 2, so E = 0 exactly.  The tower returns 0, not a
    bracket that has to be refined; this is the exact-zero output F1 needs.
    """
    m = [Q(2), Q(1), Q(2)]
    x = [[Q(-3), Q(0), Q(0)], [Q(0), Q(0), Q(0)], [Q(3), Q(0), Q(0)]]
    v = [[Q(-1), Q(0), Q(0)], [Q(0), Q(0), Q(0)], [Q(1), Q(0), Q(0)]]
    d = three_body_energy(m, Q(1), x, v)
    return d["T"] == 2 and f1_tower_sign(d) == 0 and f1_oracle_sign(d) == 0


def inner_certificate(d):
    """The inner-pair {1,2} A-certificate as one depth <= 4 a4 tower.

    Returns the tower numbers E_in, the margin u, e^2, e, a, periapsis, apoapsis when the
    pair is bound (E_in < 0); otherwise the bound flag only.  No independence lemma and no
    quantifier elimination enter.
    """
    m1, m2, m3 = d["m"]
    G, T, q = d["G"], d["T"], d["q"]
    t = Tower()
    r12 = Num.const(t, q[(0, 1)]).sqrt()
    r13 = Num.const(t, q[(0, 2)]).sqrt()
    r23 = Num.const(t, q[(1, 2)]).sqrt()
    E = Num.const(t, T) - G * (m1 * m2 / r12 + m1 * m3 / r13 + m2 * m3 / r23)
    mu = m1 * m2 / (m1 + m2)
    k = G * m1 * m2
    E_in = Num.const(t, mu * d["uu"] / 2) - k / r12
    u = E_in - E
    L2 = mu * mu * d["h2"]
    if E_in.sign() >= 0:
        return {"t": t, "E": E, "E_in": E_in, "u": u, "bound": False}
    e2 = Num.const(t, 1) + 2 * E_in * Q(L2) / (mu * k * k)
    a = (-k) / (2 * E_in)
    e = e2.sqrt()
    return {
        "t": t,
        "E": E,
        "E_in": E_in,
        "u": u,
        "bound": True,
        "e2": e2,
        "a": a,
        "e": e,
        "peri": a * (1 - e),
        "apo": a * (1 + e),
        "mu": mu,
        "k": k,
        "L2": L2,
    }


def bound_start(rng):
    """A random rational start, for the inner certificate checks."""
    m = [Q(rng.randint(1, 5)) for _ in range(3)]
    x = [[Q(rng.randint(-8, 8), rng.randint(1, 2)) for _ in range(3)] for _ in range(3)]
    v = [[Q(rng.randint(-2, 2), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
    return m, x, v


@theorem
def the_full_inner_certificate_is_decided_in_one_tower_of_depth_at_most_four():
    """E_in, the margin u, e^2, a, e, periapsis and apoapsis are exact tower numbers in one
    tower; every comparison with a rational is an exact tower sign; the Kepler identities
    hold as sign-0 tests; and the tower's depth is at most 4.

    This is the exact-sign half of F1's certificate.  It is a1-free: no independence of
    the radicands is used, only the a4 sign rule on real values.
    """
    rng = random.Random(20261213)
    seen_bound = 0
    for _ in range(600):
        m, x, v = bound_start(rng)
        if any(x[i] == x[j] for i in range(3) for j in range(i + 1, 3)):
            continue
        d = three_body_energy(m, Q(rng.randint(1, 3)), x, v)
        cert = inner_certificate(d)
        if not cert["bound"]:
            continue
        seen_bound += 1
        mu, k, L2 = cert["mu"], cert["k"], cert["L2"]
        e2_from = Num.const(cert["t"], 1) + 2 * cert["E_in"] * Q(L2) / (mu * k * k)
        checks = [
            (cert["e2"] - e2_from).sign() == 0,
            (cert["peri"] * cert["apo"] - cert["a"] * cert["a"] * (1 - cert["e2"])).sign() == 0,
            (cert["peri"] + cert["apo"] - 2 * cert["a"]).sign() == 0,
            (cert["peri"] - cert["a"] * (1 - cert["e"])).sign() == 0,
            cert["e2"].sign() >= 0,
            cert["e"].sign() >= 0,
        ]
        for thr in (Q(1, 10), Q(1), Q(2), Q(4), Q(8)):
            checks.append(cert["peri"].cmp(thr) in (-1, 0, 1))
        checks.append(cert["t"].top <= 4)
        if not all(checks):
            return False
    return seen_bound > 100


def eps_radical_free(uu, s, K):
    """Sign of eps = uu/2 - K/sqrt(s) from the rational test uu^2 s vs 4 K^2."""
    lhs, rhs = Q(uu) ** 2 * Q(s), 4 * Q(K) ** 2
    return (lhs > rhs) - (lhs < rhs)


def eps_sign_tower(uu, s, K):
    """The same eps built as a tower element and signed by the a4 rule."""
    t = Tower()
    r = Num.const(t, Q(1) / Q(s)).sqrt()
    return (Num.const(t, Q(uu) / 2) - Q(K) * r).sign()


@theorem
def the_eps_sign_is_a_radical_free_rational_test_and_matches_the_tower():
    """eps = uu/2 - K/sqrt(s): eps >= 0 iff uu^2 s >= 4 K^2, a rational test.

    The three branches are all reached, and the rational test agrees with the tower sign
    on 400 inputs.  This closes the residual Kepler branch of the certificate.
    """
    rng = random.Random(11)
    seen = set()
    for _ in range(400):
        uu = Q(rng.randint(0, 40), rng.randint(1, 5))
        s = Q(rng.randint(1, 30))
        K = Q(rng.randint(1, 9), rng.randint(1, 4))
        fast = eps_radical_free(uu, s, K)
        if fast != eps_sign_tower(uu, s, K):
            return False
        seen.add(fast)
    zero = eps_radical_free(2, 4, 2) == 0
    pos = eps_radical_free(2, 9, 2) > 0
    neg = eps_radical_free(2, 1, 2) < 0
    return seen == {-1, 0, 1} and zero and pos and neg


# ---------------------------------------------------------------------------
# (D) The Kepler joins.
# ---------------------------------------------------------------------------

eps, hh, KK, rr = (unknown(n) for n in ("eps", "h", "K", "r"))


@theorem
def the_apsides_solve_the_radial_quadratic():
    """At an apsis the radial speed is zero: r'^2 = 2 eps + 2K/r - h^2/r^2 = 0.

    Multiplying by r^2 > 0 gives the quadratic 2 eps r^2 + 2K r - h^2 = 0.
    """
    with given(rr > 0), given(2 * eps + 2 * KK / rr - hh**2 / rr**2 == 0):
        return show(2 * eps * rr**2 + 2 * KK * rr - hh**2 == 0)


aK, ah, aeps = (unknown(n) for n in ("a", "h", "ep"))
r1, r2 = unknown("r1"), unknown("r2")


@theorem
def the_apside_sum_and_product_are_two_a_and_a_squared_one_minus_e_squared():
    """For eps < 0: a = -K/(2 eps), e^2 = 1 + 2 eps h^2/K^2, and the roots r1, r2 of
    2 eps r^2 + 2K r - h^2 satisfy r1 + r2 = 2a and r1 r2 = a^2 (1 - e^2).
    """
    with (
        given(aeps < 0),
        given(aK > 0),
        given(r1 + r2 == -2 * aK / (2 * aeps), r1 * r2 == -(ah**2) / (2 * aeps)),
    ):
        a = -aK / (2 * aeps)
        e2 = 1 + 2 * aeps * ah**2 / aK**2
        return show(r1 + r2 == 2 * a) and show(r1 * r2 == a**2 * (1 - e2))


@theorem
def the_eccentricity_square_is_nonnegative_for_a_real_pair():
    """The radial speed is real: 2 eps r^2 + 2K r - h^2 >= 0 at the actual r > 0.

    With eps < 0 this forces K^2 + 2 eps h^2 >= 0, i.e. e^2 = 1 + 2 eps h^2/K^2 >= 0, so
    the square root e = sqrt(e^2) the certificate takes is of a nonnegative number.
    """
    with given(rr > 0, aeps < 0, aK > 0, 2 * aeps * rr**2 + 2 * aK * rr - ah**2 >= 0):
        # complete the square: 2 eps r^2 + 2K r - h^2 <= -K^2/(2 eps) - h^2
        return show(aK**2 + 2 * aeps * ah**2 >= 0)


# ---------------------------------------------------------------------------
# (E) The enclosure interface.
# ---------------------------------------------------------------------------

val, rad, margin = (unknown(n) for n in ("val", "rad", "margin"))


@theorem
def a_strict_margin_beats_the_enclosure_width():
    """If the true value is at least margin > 0 and the half-width is below margin/2,
    every point of the enclosure is positive: a strict sign is an interval decision."""
    with given(margin > 0, val >= margin, rad >= 0, 2 * rad < margin):
        return show(val - rad > 0)


zr = unknown("zr")


@theorem
def an_enclosure_around_an_exact_zero_straddles_it():
    """A positive-width enclosure of an exact zero has a point of each sign, so equality
    is never certified by an interval: that is the excluded boundary image."""
    with given(zr > 0):
        return show(0 - zr < 0) and show(zr > 0)


# ---------------------------------------------------------------------------
# (F) The Euler error recursion: the finite-tracking core.
# ---------------------------------------------------------------------------

ew, ez, eb, eA = unknown("w"), unknown("z"), unknown("b"), unknown("A")


@theorem
def the_euler_error_recursion_has_the_geometric_bound():
    """From w_{k+1} <= A w_k + b, w_0 = 0, and z_{k+1} = A z_k, z_0 = 1, A > 1:
    (A - 1) w_k <= b (z_k - 1), i.e. w_k <= b (A^k - 1)/(A - 1).

    This is the Euler error with A = 1 + hL and b = (L F/2) h^2; the bound is exact
    rational once h, L, F are.
    """
    with given(eA > 1, eb >= 0):
        return repeats(
            [(ew, eA * ew + eb), (ez, eA * ez)],
            start=[(ew, 0), (ez, 1)],
            keeps=[(eA - 1) * ew <= eb * (ez - 1)],
        )


def euler_bound(L, F, h, M):
    """(F/2) h ((1 + h L)^M - 1): the exact rational Euler error bound of the leaf."""
    return Q(F, 2) * Q(h) * ((1 + Q(h) * Q(L)) ** M - 1)


@theorem
def the_euler_enclosure_is_exact_and_shrinks_on_a_linear_flow():
    """y' = y from y(0) = 1 has y(t) = e^t, and on [0, 1/2] in K = [1, 2] the bounds
    L = 1 and F = 2 hold.  The Euler iterate y_M = (1 + h)^M is exact rational; the true
    value e^{1/2} is bracketed by the rational Taylor sums [lo, hi].  The rational
    bound B = euler_bound(L,F,h,M) encloses it, [lo,hi] lies in [y_M - B, y_M + B],
    and B falls below 1/10 as M grows (M = 16, 32, 64).

    This is the arithmetic of the finite-tracking theorem on a real polynomial flow; the
    general error estimate is the hand proof of the leaf, and the recursion it uses is the
    checked theorem above.
    """
    L, F = Q(1), Q(2)
    N = 30

    def exp_half_bounds():
        lo = sum((Q(1, 2) ** j) / factorial(j) for j in range(N + 1))
        rem = (Q(1, 2) ** (N + 1)) / factorial(N + 1) * 2
        return lo, lo + rem

    lo, hi = exp_half_bounds()
    bounds = []
    for M in (16, 32, 64):
        h = Q(1, 2) / M
        y = (1 + h) ** M
        b = euler_bound(L, F, h, M)
        if not (1 <= y <= 2):
            return False
        if not (y - b <= lo and hi <= y + b):
            return False
        bounds.append(b)
    return bounds[2] < bounds[1] < bounds[0] and bounds[2] < Q(1, 10)


@main
def show_leaf():
    m, G = [Q(1), Q(2), Q(3)], Q(1)
    x = [[Q(1), Q(1), Q(0)], [Q(-1, 4), Q(1, 4), Q(1, 8)], [Q(2), Q(0), Q(-1)]]
    v = [[Q(0), Q(1), Q(0)], [Q(-1), Q(0), Q(1, 2)], [Q(1, 1), Q(-1, 3), Q(0)]]
    d = three_body_energy(m, G, x, v)
    print("energy tower vs oracle:", f1_tower_sign(d), f1_oracle_sign(d))
