"""Exact finite checks for the lemma m1o-equal-mass-circular-launch (node M1 of LEAF_B.md).

Joins by reading or by hand (no program checks them; they are listed in the md file, top):
  1. The sum (2) of note 181 section 2 is the cubic row of the clock (read).
  2. The moment formula M_l of note 129 section 3 (read).
  3. The inversion symmetry passes to the launch series J (hand, md section 3): a sorry below.
  4. The row list of note 130 at equal masses up to difference 5 + delta (hand, md section 4).
  5. The order count at the 2p level on exactly circular arcs (hand, md section 5).
  6. A single large prime p = 3 mod 4 with residue field F_(p^f) suffices (hand, md section 5).
  7. Note 181 sections 3 to 5 use no m1 != m2 (read only).
No outside source. No float. Every number here is exact.
"""

from fractions import Fraction as Q
from math import comb

from chemlean import *

PRIMES = (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101)
EQUAL_MASSES = ((1, 1, 1), (1, 1, 3), (2, 2, 1), (3, 3, 5), (1, 1, 7))
UNEQUAL_MASSES = ((1, 2, 1), (1, 3, 2), (2, 5, 1))


def _trim(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def _add(a, b, p, k=1):
    out = [0] * max(len(a), len(b))
    for i, v in enumerate(a):
        out[i] += v
    for i, v in enumerate(b):
        out[i] += k * v
    return _trim([v % p for v in out])


def _scale(a, s, p):
    return _trim([s * v % p for v in a])


def _mul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return _trim(out)


def _deriv(a, p):
    if len(a) == 1:
        return [0]
    return _trim([i * a[i] % p for i in range(1, len(a))])


def legendre_mod(p):
    """P_0 .. P_(p-3) over F_p by Bonnet recursion."""
    ps = [[1], [0, 1]]
    for n in range(1, p - 3):
        num = _add(_scale([0, *ps[n]], 2 * n + 1, p), _scale(ps[n - 1], n, p), p, -1)
        ps.append(_scale(num, pow(n + 1, -1, p), p))
    return ps


def E_poly(P, l, p):
    """E_l(x) = -P_l^2 + (1-x^2) P_l'^2 / (l(l+1)), note 127 (5), over F_p."""
    dP = _deriv(P, p)
    dd = _mul(dP, dP, p)
    w = [*dd, 0, 0]
    for i, v in enumerate(dd):
        w[i + 2] = (w[i + 2] - v) % p
    w = _scale(w, pow(l * (l + 1) % p, -1, p), p)
    return _add(_scale(_mul(P, P, p), -1, p), w, p)


def moment(m1, m2, l, p):
    """M_l mod p. For equal masses this is 0 for odd l."""
    m = m1 + m2
    inv = pow(m, -1, p)
    return (m1 * pow(-m2 * inv % p, l, p) + m2 * pow(m1 * inv % p, l, p)) % p


def cubic_sum(masses, p):
    """The sum (2) of note 181 section 2 as a polynomial in x over F_p."""
    a, b, c = masses
    m = a + b
    n = a * b * pow(m, -1, p) % p
    f = m * c * pow(m + c, -1, p) % p
    pl = legendre_mod(p)
    out = [0]
    for l in range(2, p - 2):
        co = c * c * moment(a, b, l, p) * moment(a, b, p - 1 - l, p) * pow(2 * n, -1, p) % p
        out = _add(out, _scale(E_poly(pl[l], l, p), co, p), p)
    for l in range(2, p - 4):
        co = c * c * moment(a, b, l, p) * moment(a, b, p - 3 - l, p) * pow(2 * f, -1, p) % p
        out = _add(out, _scale(E_poly(pl[l + 1], l + 1, p), co, p), p)
    return out


def note181_top(masses, p):
    """c m^2 d (1-rho)^2 (-2 rho)^(d-1) binom(2d,d) / 2^d, rho = -m2/m1 (note 181 sec 2)."""
    a, b, c = masses
    m = a + b
    d = (p - 1) // 2
    r = -b * pow(a, -1, p) % p
    return c * m * m * d * (1 - r) ** 2 * pow(-2 * r % p, d - 1, p) * comb(2 * d, d) * pow(pow(2, d, p), -1, p) % p


def usable(masses, p):
    a, b, c = masses
    return all(v % p for v in (a, b, c, a + b, a + b + c))


@theorem
def odd_moments_vanish_for_equal_masses_exactly():
    """M_l = a(-1/2)^l + a(1/2)^l is exactly 0 for odd l (alpha = gamma = 1/2), so M_p and
    M_(p+2) are 0 in characteristic 0 for every odd prime p, checked p < 200."""
    half = Q(1, 2)
    for p in range(3, 200, 2):
        for l in (p - 2, p, p + 2):
            if half * (-half) ** l + half * half**l != 0:
                return False
    return True


@theorem
def note_129_pole_coefficient_D_is_zero_at_equal_masses():
    """D = 3 c alpha gamma (alpha^2 - gamma^2)/4 of note 129 (4): zero at alpha = gamma, nonzero
    at alpha != gamma (sample masses)."""
    def D(al, ga):
        return Q(3, 4) * al * ga * (al * al - ga * ga)

    return D(Q(1, 2), Q(1, 2)) == 0 and all(D(Q(a, a + b), Q(b, a + b)) != 0 for a, b, _ in UNEQUAL_MASSES)


@theorem
def cubic_top_coefficient_is_exactly_p_minus_3_and_matches_note_181_at_equal_masses():
    """For equal masses the polynomial (2) has degree p-3 and top coefficient equal to the
    note 181 formula (rho = -1), for 22 primes and 5 mass triples."""
    for masses in EQUAL_MASSES:
        for p in PRIMES:
            if not usable(masses, p):
                continue
            poly = cubic_sum(masses, p)
            if len(poly) - 1 != p - 3 or poly[p - 3] != note181_top(masses, p):
                return False
    return True


@theorem
def cubic_top_coefficient_is_a_unit_at_equal_masses_closed_form():
    """rho = -1: (1-rho)^2 (-2rho)^(d-1)/2^d = 2, d = -1/2, binom(2d,d) = (-1)^d mod p, so
    the top coefficient is -(-1)^d c m^2 mod p, nonzero. Checked against the polynomial."""
    for masses in EQUAL_MASSES:
        a, b, c = masses
        m = a + b
        for p in PRIMES:
            if not usable(masses, p):
                continue
            d = (p - 1) // 2
            want = -(-1) ** d * c * m * m % p
            if want == 0 or cubic_sum(masses, p)[p - 3] != want:
                return False
    return True


@theorem
def same_check_for_unequal_masses_for_contrast():
    """The test of note 181 at unequal masses, same code path."""
    for masses in UNEQUAL_MASSES:
        for p in PRIMES:
            if not usable(masses, p):
                continue
            poly = cubic_sum(masses, p)
            if poly[p - 3] != note181_top(masses, p) or poly[p - 3] == 0:
                return False
    return True


@theorem
def only_even_l_contribute_to_the_equal_mass_sum():
    """At equal masses every term of (2) with odd l (first sum) or odd l (second sum) has
    coefficient 0 mod p, since the moment product has an odd factor. Checked p < 60."""
    for masses in EQUAL_MASSES:
        a, b, c = masses
        for p in PRIMES[:12]:
            if not usable(masses, p):
                continue
            for l in range(3, p - 2, 2):
                if moment(a, b, l, p) * moment(a, b, p - 1 - l, p) % p != 0:
                    return False
    return True


@theorem
def quartic_series_coefficients_do_not_depend_on_the_masses():
    """S(x) = 1 - (1/2) sum b_k^2 (2k+1) x^(2k), b_k = binom(2k,k)/4^k (note 127, p = 1 mod 4).
    S = 1/2 - 3/8 x^2 + ..., the series used in note 180 section 3. Exact."""
    def b(k):
        return Q(comb(2 * k, k), 4**k)

    c0 = 1 - Q(1, 2) * b(0) ** 2 * 1
    c1 = -Q(1, 2) * b(1) ** 2 * 3
    return c0 == Q(1, 2) and c1 == Q(-3, 8)


@theorem
def quartic_coefficient_note_180_is_nonzero():
    """3 (m + W^2) T0^2 / (2 W^2) from note 180 section 3, with m, W^2 = 2K > 0 and T0 != 0."""
    return all(Q(3) * (m + 2 * (m + c)) > 0 for m, c in ((2, 1), (2, 3), (4, 5)))



# ---------------------------------------------------------------------------------------------
# Section 3 of the md file: the inversion (q, u) -> (-q, -u) at equal masses.
# A tiny exact multivariate polynomial ring: dict from exponent tuples to Fractions.
# ---------------------------------------------------------------------------------------------

NV = 7  # variables: q1 q2 q3 u1 u2 u3 rho   (rho stands for 1/|q|)


def _var(k, n=NV):
    e = [0] * n
    e[k] = 1
    return {tuple(e): Q(1)}


def _const(c, n=NV):
    return {(0,) * n: Q(c)} if c else {}


def _padd(a, b, k=1):
    out = dict(a)
    for e, v in b.items():
        out[e] = out.get(e, 0) + k * v
        if out[e] == 0:
            del out[e]
    return out


def _pmul(a, b):
    out = {}
    for e1, v1 in a.items():
        for e2, v2 in b.items():
            e = tuple(x + y for x, y in zip(e1, e2))
            out[e] = out.get(e, 0) + v1 * v2
            if out[e] == 0:
                del out[e]
    return out


def _psub_vars(a, signs):
    """Substitute x_k -> signs[k] x_k."""
    out = {}
    for e, v in a.items():
        s = 1
        for k, x in enumerate(e):
            if signs[k] < 0 and x % 2:
                s = -s
        out[e] = s * v
    return out


def _cross(a, b):
    return [
        _padd(_pmul(a[1], b[2]), _pmul(a[2], b[1]), -1),
        _padd(_pmul(a[2], b[0]), _pmul(a[0], b[2]), -1),
        _padd(_pmul(a[0], b[1]), _pmul(a[1], b[0]), -1),
    ]


def _dot(a, b):
    out = {}
    for x, y in zip(a, b):
        out = _padd(out, _pmul(x, y))
    return out


@theorem
def inversion_swaps_the_two_tidal_distances_exactly_when_masses_are_equal():
    """Inner centre of mass at 0, body 1 at -gamma q, body 2 at alpha q, third body at Y.
    The squared distances are D1 = |Y + gamma q|^2 and D2 = |Y - alpha q|^2. At alpha = gamma
    = 1/2, q -> -q maps D1 to D2 and D2 to D1 as polynomials, so the potential
    -c (alpha / sqrt D1 + gamma / sqrt D2) is invariant. At alpha = 1/3 it maps D1 to neither."""
    n = 6  # q1 q2 q3 Y1 Y2 Y3
    q = [_var(k, n) for k in range(3)]
    Y = [_var(3 + k, n) for k in range(3)]
    flip = (-1, -1, -1, 1, 1, 1)

    def dists(al, ga):
        p1 = [_padd(Y[k], _pmul(_const(ga, n), q[k])) for k in range(3)]
        p2 = [_padd(Y[k], _pmul(_const(al, n), q[k]), -1) for k in range(3)]
        return _dot(p1, p1), _dot(p2, p2)

    d1, d2 = dists(Q(1, 2), Q(1, 2))
    equal_ok = _psub_vars(d1, flip) == d2 and _psub_vars(d2, flip) == d1
    e1, e2 = dists(Q(1, 3), Q(2, 3))
    f1 = _psub_vars(e1, flip)
    unequal_breaks = f1 != e1 and f1 != e2
    return equal_ok and unequal_breaks


@theorem
def inversion_fixes_spin_and_energy_and_negates_the_eccentricity_vector():
    """s = q x u, A = u x s / m - rho q, energy u.u/2 - m rho, with rho = 1/|q| (unchanged by the
    flip). Under (q,u) -> (-q,-u): s and the energy are fixed, A -> -A, as polynomial identities.
    So the Kepler ellipse is turned by pi in its plane: the pericentre longitude moves by pi,
    the mean anomaly is fixed, the mean longitude moves by pi, the complex eccentricity flips sign."""
    q = [_var(k) for k in range(3)]
    u = [_var(3 + k) for k in range(3)]
    rho = _var(6)
    m = Q(3, 7)
    flip = (-1, -1, -1, -1, -1, -1, 1)
    s = _cross(q, u)
    A = [_padd(_pmul(_const(1 / m), c), _pmul(rho, q[k]), -1) for k, c in enumerate(_cross(u, s))]
    energy = _padd(_pmul(_const(Q(1, 2)), _dot(u, u)), _pmul(_const(m), rho), -1)
    return (
        all(_psub_vars(s[k], flip) == s[k] for k in range(3))
        and all(_padd(_psub_vars(A[k], flip), A[k]) == {} for k in range(3))
        and _psub_vars(energy, flip) == energy
    )


def legendre_q(nmax):
    """P_0 .. P_nmax over Q, coefficient lists, by Bonnet."""
    ps = [[Q(1)], [Q(0), Q(1)]]
    for n in range(1, nmax):
        a = [Q(0)] + [(2 * n + 1) * c for c in ps[n]]
        for i, c in enumerate(ps[n - 1]):
            a[i] -= n * c
        ps.append([c / (n + 1) for c in a])
    return ps


@theorem
def legendre_parity_each_tide_of_degree_l_picks_up_minus_one_to_the_l():
    """P_l(-X) = (-1)^l P_l(X) for l <= 80: only powers X^k with k = l mod 2 occur. The tide of
    degree l is |q|^l P_l(Y.q / (|q| R)) M_l / R^(l+1): homogeneous of degree l in q."""
    for l, P in enumerate(legendre_q(80)):
        if any(c != 0 and (k - l) % 2 for k, c in enumerate(P)):
            return False
    return True


@theorem
def equal_mass_moments_closed_form():
    """M_l = (1/2)((-1/2)^l + (1/2)^l) equals 2^(-l) for even l and 0 for odd l (l <= 300).
    So M_(2p) = 2^(-2p) and M_(p-1) = 2^(1-p) are p-units, M_(p-1) = 1 mod p (Fermat), and
    M_((p-1)/2) = 0 exactly when p = 3 mod 4."""
    h = Q(1, 2)
    ok = all(h * ((-h) ** l + h**l) == (Q(1, 2**l) if l % 2 == 0 else 0) for l in range(301))
    for p in PRIMES:
        ok = ok and pow(2, p - 1, p) == 1  # 2^(1-p) = 1 mod p
        ok = ok and ((((p - 1) // 2) % 2 == 1) == (p % 4 == 3))
    return ok


def _vp(x, p):
    """p-adic valuation of a nonzero Fraction."""
    v, a, b = 0, x.numerator, x.denominator
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def _modp(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


@theorem
def legendre_reductions_mod_p_used_in_sections_4_and_5():
    """For primes 5 <= p <= 61, over Q then reduced mod p:
    P_p = X^p, P_(2p) = (3 X^(2p) - 1)/2 = P_2(X^p), and P_l = P_(p-1-l) for (p-1)/2 < l < p.
    Also the top coefficient a_n = binom(2n,n)/2^n has v_p(a_(2p)) = 0 with a_(2p) = 3/2 mod p
    (Lucas: binom(4p,2p) = binom(4,2)), and v_p(a_(p-1)) = 1 (the loss used for B_1)."""
    ps = legendre_q(2 * 61)
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61):

        def red(P):
            out = [_modp(c, p) for c in P]
            while len(out) > 1 and out[-1] == 0:
                out.pop()
            return out

        if red(ps[p]) != [0] * p + [1]:
            return False
        want = [0] * (2 * p + 1)
        want[0] = _modp(Q(-1, 2), p)
        want[2 * p] = _modp(Q(3, 2), p)
        if red(ps[2 * p]) != want:
            return False
        for l in range((p + 1) // 2, p):
            if red(ps[l]) != red(ps[p - 1 - l]):
                return False
        a2p = Q(comb(4 * p, 2 * p), 2 ** (2 * p))
        if _vp(a2p, p) != 0 or _modp(a2p, p) != _modp(Q(3, 2), p) or ps[2 * p][2 * p] != a2p:
            return False
        if _vp(Q(comb(2 * p - 2, p - 1), 2 ** (p - 1)), p) != 1:
            return False
    return True


def _laurent_legendre_top(P, gp, gm):
    """Coefficient of z^n in P_n(gp z + gm / z), with complex numbers as pairs of Fractions."""

    def cmul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def cadd(a, b):
        return (a[0] + b[0], a[1] + b[1])

    poly = {0: (Q(1), Q(0))}  # Laurent polynomial in z
    power = {0: (Q(1), Q(0))}
    total = {}
    for k, c in enumerate(P):
        if c != 0:
            for e, v in power.items():
                total[e] = cadd(total.get(e, (Q(0), Q(0))), (c * v[0], c * v[1]))
        new = {}
        for e, v in power.items():
            for de, g in ((1, gp), (-1, gm)):
                new[e + de] = cadd(new.get(e + de, (Q(0), Q(0))), cmul(v, g))
        power = new
    del poly
    return total


@theorem
def the_2p_tide_has_frequency_2p_coefficient_a_2p_times_G_to_the_2p():
    """On the unit circle q = g_+ e^(i theta) + g_- e^(-i theta), X = Y.q / R = G_+ z + G_- / z.
    The z^(2p) coefficient of P_(2p)(X) is a_(2p) G_+^(2p) (only the top power of X reaches it).
    Checked exactly for p = 3, 5, 7 at three Gaussian rational values of (G_+, G_-)."""
    ps = legendre_q(14)
    samples = (((Q(1, 2), Q(-1, 3)), (Q(1, 2), Q(1, 3))), ((Q(2), Q(1)), (Q(-1, 5), Q(0))), ((Q(0), Q(1)), (Q(3, 4), Q(-1))))
    for p in (3, 5, 7):
        n = 2 * p
        for gp, gm in samples:
            top = _laurent_legendre_top(ps[n], gp, gm).get(n)
            w = (Q(1), Q(0))
            for _ in range(n):
                w = (w[0] * gp[0] - w[1] * gp[1], w[0] * gp[1] + w[1] * gp[0])
            a = ps[n][n]
            if top != (a * w[0], a * w[1]):
                return False
    return True


@theorem
def the_two_signs_force_e1_squared_plus_e2_squared_to_vanish():
    """With e.g_s = (e1 - s i e2)/2: (e.g_+)(e.g_-) = (e1^2 + e2^2)/4 (checked on a 3x3 grid of
    integers; both sides have degree <= 2 in each variable, so the grid proves the identity).
    The equations for j = 1, 2 read c1 (x_+ - x_-) = 0, c2 (x_+ + x_-) = 0 with
    c_j = (-1/(2i))^j B0^j(1/R) and x_s = (e.g_s)^(2p); the matrix [[1,-1],[1,1]] has det 2."""
    ok = True
    for e1 in (0, 1, 2):
        for e2 in (0, 1, 2):
            gp = (Q(e1, 2), Q(-e2, 2))
            gm = (Q(e1, 2), Q(e2, 2))
            prod = (gp[0] * gm[0] - gp[1] * gm[1], gp[0] * gm[1] + gp[1] * gm[0])
            ok = ok and prod == (Q(e1 * e1 + e2 * e2, 4), Q(0))
    return ok and (1 * 1 - (-1) * 1) == 2


@theorem
def first_two_kepler_derivatives_of_inverse_radius():
    """Derivation D on polynomials in Y, V, u (u = 1/R): D Y = V, D V = -K u^3 Y, D u = -(Y.V) u^3.
    Then D u = -h u^3 and D^2 u = -(V.V) u^3 + K u^6 (Y.Y) + 3 h^2 u^5 exactly (h = Y.V).
    At u = 1, Y.Y = 1, V.V = 2K: D u = -w, D^2 u = 3 w^2 - K. Both are nonzero under the
    velocity box sqrt K <= w of note 129. (K is kept as a variable.)"""
    n = 8  # Y1 Y2 Y3 V1 V2 V3 u K
    Y = [_var(k, n) for k in range(3)]
    V = [_var(3 + k, n) for k in range(3)]
    u = _var(6, n)
    K = _var(7, n)

    def D(poly):
        out = {}
        for e, c in poly.items():
            for k in range(7):
                if e[k] == 0:
                    continue
                rest = list(e)
                rest[k] -= 1
                mono = {tuple(rest): c * e[k]}
                if k < 3:
                    d = V[k]
                elif k < 6:
                    d = _pmul(_pmul(_const(-1, n), K), _pmul(_pmul(u, _pmul(u, u)), Y[k - 3]))
                else:
                    d = _pmul(_const(-1, n), _pmul(_dot(Y, V), _pmul(u, _pmul(u, u))))
                out = _padd(out, _pmul(mono, d))
        return out

    u3 = _pmul(u, _pmul(u, u))
    h = _dot(Y, V)
    d1 = D(u)
    d2 = D(d1)
    want1 = _pmul(_const(-1, n), _pmul(h, u3))
    u5 = _pmul(u3, _pmul(u, u))
    u6 = _pmul(u5, u)
    want2 = _padd(
        _padd(_pmul(_const(-1, n), _pmul(_dot(V, V), u3)), _pmul(K, _pmul(u6, _dot(Y, Y)))),
        _pmul(_const(3, n), _pmul(_pmul(h, h), u5)),
    )
    # evaluation: at u=1, Y.Y=1, V.V=2K the second is -2K + K + 3 w^2 = 3 w^2 - K
    vals = all(Q(3) * w * w - Kv != 0 and w != 0 for Kv in (Q(2), Q(5, 3)) for w in (Q(2), Q(7, 3)) if w * w >= Kv)
    return d1 == want1 and d2 == want2 and vals


# ---------------------------------------------------------------------------------------------
# The order arithmetic of md section 5, as a model. It checks the sums, not the model.
# A strand is (input order, loss): its generator with D divisions has net power p^(loss - D),
# and a bilinear term of two strands with D divisions in all has order
# o_a + o_b + 3 (D - 1)   (md section 5, rule B).
# ---------------------------------------------------------------------------------------------


def _strands(p):
    """xi-linear frequency-p inputs at equal masses with their orders (minus 2p) and losses."""
    r2_loss = 1 if p % 4 == 3 else 0  # symmetric split l1 = l2 = (p-1)/2 has moment 0 iff p = 3 mod 4
    return {
        "tide p-1": (0, 1),
        "tide p+1": (4, 0),
        "pair, sum p-1": (2, r2_loss),
        "triple, sum p-1": (4, 0),
        # p = 3 mod 4: l1 = l2 = (p-3)/2 is even, an xi^3 input of order 2p-2 with no loss.
        # On the circle two of its xi must be removed by brackets with tides (>= 6 each);
        # 4 is a deliberate lower bound for its effective order.
        "pair, sum p-3, xi^3 (lower bound)": (4, 0) if p % 4 == 3 else (100, 0),
    }


def _first_bilinear(p, j):
    """Least order (minus 4p) of a bilinear term with net denominator p^j, over strand pairs."""
    best = None
    st = _strands(p).values()
    for oa, la in st:
        for ob, lb in st:
            divisions = j + la + lb
            if divisions < 1:
                continue
            o = oa + ob + 3 * (divisions - 1)
            best = o if best is None else min(best, o)
    return best


@theorem
def order_model_single_2p_tide_comes_first_when_p_is_3_mod_4():
    """In the model: the single tide l = 2p with j divisions sits at 4p + 2 + 3j. For p = 3 mod 4
    every bilinear term with p^(-j) sits at >= 4p + 3 + 3j. For p = 1 mod 4 a pair-pair term
    sits at 4p + 1 + 3j, before it. Checked for j <= 6 and the primes of the list."""
    for p in PRIMES:
        for j in range(1, 7):
            single = 2 + 3 * j
            b = _first_bilinear(p, j)
            if p % 4 == 3 and not b > single:
                return False
            if p % 4 == 1 and not b == 1 + 3 * j:
                return False
    return True


@theorem
def order_model_rows_up_to_difference_5_plus_delta():
    """Section 4 of the md file: frequency-p rows at equal masses, with a_e odd eccentricity jets
    of arc cost (2 + delta) each and a' other jets of cost (2 + lam). Enumerate r <= 4, b <= 3,
    loss, d <= 3, a_e <= 7, a' <= 3 and L - p in [-(b+a_e), 6] with L even (all tides even).
    Cost = 2(L-p+b+a) + 2r + b + 3 loss + d + delta a_e + lam a'   (note 130 (2), a = a_e + a').
    For delta in {1/3, 1, 3/2, 2, 7, 40} and lam = 1/2: every row of cost <= 5 + delta has b = 0
    (the b >= 1 rows vanish by the ideal argument of note 130) or is (r=2, a_e=1, cost 4+delta)
    or (r=1, loss, a_e=1, cost 5+delta) or an A_a row (r=2, a_e=a odd) - all in note 130's list."""
    lam = Q(1, 2)
    for delta in (Q(1, 3), Q(1), Q(3, 2), Q(2), Q(7), Q(40)):
        for r in range(1, 5):
            for b in range(0, 4):
                for ae in range(1, 8, 2):
                    for ap in range(0, 4):
                        a = ae + ap
                        for Lp in range(-(b + ae), 7):
                            # L = p + Lp must be even, p odd: Lp odd
                            if Lp % 2 == 0:
                                continue
                            loss = 1 if (r == 1 and Lp < 0) else 0
                            for d in range(0, min(3, r + b - 1) + 1):
                                cost = 2 * (Lp + b + a) + 2 * r + b + 3 * loss + d + delta * ae + lam * ap
                                if cost > 5 + delta or b >= 1:
                                    continue
                                if d >= 1:
                                    continue  # outer bracket of static tides is zero (note 129)
                                if Lp + b + a < 0:
                                    continue  # below the frequency bound: no frequency p
                                is_A = r == 2 and ap == 0 and Lp + ae == 0 and loss == 0
                                is_B1 = r == 1 and ae == 1 and ap == 0 and Lp == -1 and loss == 1
                                if not (is_A or is_B1):
                                    return False
    return True


# ---------------------------------------------------------------------------------------------
# Named gaps. Each is argued by hand or by reading in the md file.
# ---------------------------------------------------------------------------------------------


@theorem
def inversion_symmetry_passes_to_the_launch_series():
    """md section 3. The flip is an exact symplectic symmetry of the equal-mass Hamiltonian
    (checked above). Each normalising generator is the unique zero-mean solution of its
    homological equation, so it commutes with the flip, and so does J. Hence in J every term
    exp(i k lambda) xi^a xibar^b has k + a + b even. Hand argument."""
    ok = inversion_swaps_the_two_tidal_distances_exactly_when_masses_are_equal()
    ok = ok and inversion_fixes_spin_and_energy_and_negates_the_eccentricity_vector()
    return ok and sorry("equivariance of the whole normalisation of notes 74, 124-129 (hand, md sec 3)")


@theorem
def note_130_closes_every_arc_whose_eccentricity_is_not_identically_zero():
    """md section 4. On a failing arc with chart eccentricity xi_s of order 2 + delta_s in s,
    delta = min delta_s finite: the first frequency-p rows are A_1 at 4 + delta and B_1 at
    5 + delta (B_1 multiplier nonzero, M_(p-1) = 1 mod p); the unperturbed rows (3), (4) of
    note 129 vanish by parity. Note 130's independence then gives a contradiction."""
    ok = inversion_symmetry_passes_to_the_launch_series() and order_model_rows_up_to_difference_5_plus_delta()
    ok = ok and equal_mass_moments_closed_form() and legendre_reductions_mod_p_used_in_sections_4_and_5()
    return ok and sorry("note 130 secs 1-3 are mass-free (read) and the row list holds to 5+delta (hand)")


@theorem
def exactly_circular_arcs_are_closed_by_the_2p_clock():
    """md section 5. On an arc of exactly circular launches, at a large prime p = 3 mod 4,
    p^j J is integral through 4p + 2 + 3j and its residue there is the single tide l = 2p:
    a unit times sum_s (-1/(2 s i))^j (e.g_s)^(2p) B0^j(1/R). Then j = 1, 2 force
    e1^2 + e2^2 = 0, against the tilt condition (1) of note 129."""
    ok = inversion_symmetry_passes_to_the_launch_series()
    ok = ok and the_2p_tide_has_frequency_2p_coefficient_a_2p_times_G_to_the_2p()
    ok = ok and legendre_reductions_mod_p_used_in_sections_4_and_5() and equal_mass_moments_closed_form()
    ok = ok and the_two_signs_force_e1_squared_plus_e2_squared_to_vanish()
    ok = ok and first_two_kepler_derivatives_of_inverse_radius()
    ok = ok and order_model_single_2p_tide_comes_first_when_p_is_3_mod_4()
    ok = ok and sorry("the 2p-level order count of md sec 5 (rules A, B, C) holds for J (hand sketch)")
    return ok and sorry("one prime p = 3 mod 4 with residue field F_(p^f) suffices in note 124's scheme")


@theorem
def band_181_goes_through_at_equal_masses():
    """L1 of the md file (section 6): H > s^(2+eps) for every eps."""
    ok = cubic_top_coefficient_is_a_unit_at_equal_masses_closed_form()
    return ok and sorry("note 181 sections 3 to 5 use no m1 != m2 (read only)")


@theorem
def all_prime_validity_of_the_top_coefficient():
    """The closed form for every large prime p: hand proof in 181 section 2 (angular average),
    specialised at rho = -1 in md section 2. Finite checks above are p <= 101."""
    return sorry("every prime p >= p0: the averaging identity of 181 sec 2 is by hand")


@theorem
def corrected_lemma_L_at_equal_masses():
    """Lemma L of the md file: equal inner masses, tilted launches, no eccentricity bound:
    one clock order and threshold give a safe return or a permanent fast escape. Assembled
    from the three ranges of the md file, section 6, conditional on the gaps above."""
    return (
        band_181_goes_through_at_equal_masses()
        and all_prime_validity_of_the_top_coefficient()
        and note_130_closes_every_arc_whose_eccentricity_is_not_identically_zero()
        and exactly_circular_arcs_are_closed_by_the_2p_clock()
    )
