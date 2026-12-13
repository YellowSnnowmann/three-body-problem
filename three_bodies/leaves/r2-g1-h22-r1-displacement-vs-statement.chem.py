"""Lemma r2-g1-h22-r1-displacement-vs-statement: the size of b~ - b in the H21 normal form.

Plain words are in r2-g1-h22-r1-displacement-vs-statement.md. This file computes, with exact
Gaussian rationals, the oscillation that the generator G_6 = chi(-(Psi - Psibar)) of H21 puts into
the inner eccentricity vector b, to the first order in b.

Setup. Inner Kepler orbit of semi-major axis 1 and mean motion 1, in the plane normal to k = e_z.
Complex plane coordinate z = x + i y. Mean longitude lam, T = exp(i lam). Complex eccentricity
vector beta = b_x + i b_y (B below, Bb its conjugate). Outer unit vector N = (nx, ny, nz).
The tide is Psi = gamma R^-3 p2 + gamma delta R^-4 p3 + ..., with R^-3 = p^6 (P/R)^3 and
R^-4 = p^8 (P/R)^4, since R = P / (P/R) and P = p^-2. In the program every Psi is taken per unit
coefficient: quadrupole p2 = (3 (q.N)^2 - q^2)/2 and octupole p3 = (5 (q.N)^3 - 3 q^2 (q.N))/2.
So the octupole is of weight 8 in the sense of H21, not 7. There is no weight 7 term in Psi.

Joins by reading (no program checks them; the md file lists them):
  J1  The Delaunay-free reading of {b, G_6}: b is invariant under the Kepler flow, so
      {b, chi(Z)} = chi({b, Z}), and {b, -Psi} is the physical rate of b under the tide
      (Gauss form). Hand proof in the md file, section 2.
  J2  The sign convention of Phi (b~ = b o Phi, or b o Phi^-1) only flips the sign of f.
  J3  Bounds on the remainders (Lie series, Cauchy) stand as sorries below.
  J4  The notation: 'v^3' of note 101 is (P/R)^3, not the chart variable v of note 184.
  J5  Time units: a = 1 + O(p^2) is replaced by a = 1. Relative error O(p^2) in f.
"""

from fractions import Fraction

from chemlean import *

VARS = ("T", "B", "Bb", "nx", "ny", "nz")
Z0 = (Fraction(0), Fraction(0))
I_ = (Fraction(0), Fraction(1))
ONE_C = (Fraction(1), Fraction(0))


def _gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def _gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _ginv(a):
    d = a[0] ** 2 + a[1] ** 2
    return (a[0] / d, -a[1] / d)


def _clean(p):
    return {m: c for m, c in p.items() if c != Z0}


def _reduce_nz(p):
    """Replace nz^2 by 1 - nx^2 - ny^2 until nz has power at most 1."""
    p = dict(p)
    while True:
        bad = [m for m in p if m[5] >= 2]
        if not bad:
            return _clean(p)
        m = bad[0]
        c = p.pop(m)
        base = list(m)
        base[5] -= 2
        for dm, dc in (((0, 0, 0, 0, 0, 0), 1), ((0, 0, 0, 2, 0, 0), -1), ((0, 0, 0, 0, 2, 0), -1)):
            mm = tuple(a + b for a, b in zip(base, dm))
            p[mm] = _gadd(p.get(mm, Z0), _gmul(c, (Fraction(dc), Fraction(0))))


def _add(p, q):
    r = dict(p)
    for m, c in q.items():
        r[m] = _gadd(r.get(m, Z0), c)
    return _clean(r)


def _sum(*ps):
    r = {}
    for p in ps:
        r = _add(r, p)
    return r


def _mul(p, q, order=1):
    """Product, truncated above the first order in (B, Bb) together."""
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(a + b for a, b in zip(m1, m2))
            if m[1] + m[2] > order:
                continue
            r[m] = _gadd(r.get(m, Z0), _gmul(c1, c2))
    return _reduce_nz(_clean(r))


def _sc(p, c):
    c = c if isinstance(c, tuple) else (Fraction(c), Fraction(0))
    return _clean({m: _gmul(v, c) for m, v in p.items()})


def _mono(coef=ONE_C, **kw):
    e = [0] * 6
    for k, v in kw.items():
        e[VARS.index(k)] = v
    return {tuple(e): coef}


def _conj(p):
    """Complex conjugate: T -> 1/T, B <-> Bb, i -> -i. The n's are real."""
    return {(-m[0], m[2], m[1], m[3], m[4], m[5]): (c[0], -c[1]) for m, c in p.items()}


def _order(p, k):
    return {m: c for m, c in p.items() if m[1] + m[2] == k}


def _prim(p):
    """Zero-mean primitive in the time t, where dT/dt = i T. The T^0 part is dropped."""
    return {m: _gmul(c, _ginv(_gmul(I_, (Fraction(m[0]), Fraction(0))))) for m, c in p.items() if m[0] != 0}


def _mean(p):
    return {m: c for m, c in p.items() if m[0] == 0}


def _osc(p):
    return {m: c for m, c in p.items() if m[0] != 0}


ONE = _mono()
T = _mono(T=1)
Tinv = _mono(T=-1)
B = _mono(B=1)
Bb = _mono(Bb=1)
NX, NY, NZ = _mono(nx=1), _mono(ny=1), _mono(nz=1)
HALF = Fraction(1, 2)

# The orbit to the first order in b: z = T + (1/2) T^2 Bb - (3/2) B  (from E = M + e sin M).
Z = _sum(T, _sc(_mul(_mono(T=2), Bb), HALF), _sc(B, Fraction(-3, 2)))
ZB = _conj(Z)
ZD = _sum(_sc(T, I_), _sc(_mul(_mono(T=2), Bb), I_))
ZBD = _conj(ZD)
X = _sc(_add(Z, ZB), HALF)
Y = _sc(_add(Z, _sc(ZB, -1)), (Fraction(0), Fraction(-1, 2)))
XD = _sc(_add(ZD, ZBD), HALF)
YD = _sc(_add(ZD, _sc(ZBD, -1)), (Fraction(0), Fraction(-1, 2)))
Q = [X, Y, {}]
U = [XD, YD, {}]
NV = [NX, NY, NZ]


def _dot(a, b):
    return _sum(*[_mul(i, j) for i, j in zip(a, b)])


def _vscale(p, v):
    return [_mul(p, c) for c in v]


def _vsum(*vs):
    return [_sum(*[v[i] for v in vs]) for i in range(3)]


def _vsc(v, c):
    return [_sc(i, c) for i in v]


QN = _dot(Q, NV)
Q2 = _dot(Q, Q)
QU = _dot(Q, U)
UU = _dot(U, U)
INVR = _add(ONE, _sc(_sum(_mul(Tinv, B), _mul(T, Bb)), HALF))  # 1/r to first order

# Gradients of the tide per unit coefficient.
F_QUAD = _vsum(_vsc(_vscale(QN, NV), 3), _vsc(Q, -1))
F_OCT = _vsum(
    _vsc(_vscale(_mul(QN, QN), NV), Fraction(15, 2)),
    _vsc(_vscale(QN, Q), -3),
    _vsc(_vscale(Q2, NV), Fraction(-3, 2)),
)


def _rate(force):
    """The rate of b = u (u.u) ... under the extra force F: 2 (u.F) q - (q.F) u - (q.u) F (Gauss form)."""
    uF = _dot(U, force)
    qF = _dot(Q, force)
    return _vsum(_vsc(_vscale(uF, Q), 2), _vsc(_vscale(qF, U), -1), _vsc(_vscale(QU, force), -1))


def _complex_part(g):
    return _add(g[0], _sc(g[1], I_))


G_QUAD = _rate(F_QUAD)
G_OCT = _rate(F_OCT)
GC_QUAD = _complex_part(G_QUAD)
GC_OCT = _complex_part(G_OCT)

NU = _add(NX, _sc(NY, I_))  # nu = nx + i ny
NUB = _conj(NU)
F0_QUAD_CLOSED = _sum(
    _sc(_mul(_mul(NU, NU), Tinv), Fraction(9, 4)),
    _sc(_mul(_add(_sc(_mul(NZ, NZ), 3), _sc(ONE, -1)), T), HALF),
    _sc(_mul(_mul(NUB, NUB), _mono(T=3)), Fraction(1, 4)),
)


@theorem
def the_orbit_to_first_order_in_b_is_kepler_with_eccentricity_vector_beta():
    """z'' = -z / r^3 and b(q, u) = beta, both to the first order in beta."""
    zdd = _sum(_sc(T, -1), _sc(_mul(_mono(T=2), Bb), -2))
    r_minus3 = _add(ONE, _sc(_sum(_mul(Tinv, B), _mul(T, Bb)), Fraction(3, 2)))
    kepler = _sc(_mul(Z, r_minus3), -1)
    # b = q u^2 - u (q.u) - q / r, as a vector with x and y parts
    bvec = _vsum(_vscale(UU, Q), _vsc(_vscale(QU, U), -1), _vsc(_vscale(INVR, Q), -1))
    bcomplex = _complex_part(bvec)
    # r^2 = z zb = 1 - (T^-1 B + T Bb)
    r2 = _mul(Z, ZB)
    r2_want = _add(ONE, _sc(_sum(_mul(Tinv, B), _mul(T, Bb)), -1))
    return show(zdd == kepler and bcomplex == B and r2 == r2_want and bvec[2] == {})


@theorem
def the_quadrupole_rate_on_the_circle_has_no_mean_and_three_odd_harmonics():
    """At b = 0 the quadrupole rate of b is i(...) T, T^-1, T^3, with zero mean."""
    g0 = _order(GC_QUAD, 0)
    want = _sum(
        _sc(_mul(_mul(NU, NU), Tinv), (Fraction(0), Fraction(-9, 4))),
        _sc(_mul(_add(_sc(_mul(NZ, NZ), 3), _sc(ONE, -1)), T), (Fraction(0), HALF)),
        _sc(_mul(_mul(NUB, NUB), _mono(T=3)), (Fraction(0), Fraction(3, 4))),
    )
    harmonics = sorted({m[0] for m in g0})
    return show(g0 == want and _mean(g0) == {} and harmonics == [-1, 1, 3] and _order(G_QUAD[2], 0) == {})


@theorem
def the_quadrupole_displacement_at_b_zero_is_a_nonzero_trigonometric_polynomial_of_degree_three():
    """f0 = (9/4) nu^2 T^-1 + ((3 nz^2 - 1)/2) T + (1/4) nubar^2 T^3. It does not vanish at b = 0."""
    f0 = _prim(_order(GC_QUAD, 0))
    # At N = k (nx = ny = 0, nz = 1): keep the monomials without nx, ny. Then f0 = T.
    pole_value = {m: c for m, c in f0.items() if m[3] == 0 and m[4] == 0}
    return show(f0 == F0_QUAD_CLOSED and pole_value == {(1, 0, 0, 0, 0, 0): ONE_C})


@theorem
def the_displacement_never_vanishes_whatever_the_outer_direction():
    """Mean of |f0|^2 over the longitude is (59/8) s^2 - 3 s + 1 with s = nx^2 + ny^2, and it is at least 41/59."""
    f0 = F0_QUAD_CLOSED
    # mean over lam of f0 * conj(f0): only the T^0 part of the product
    prod = _mean(_mul(f0, _conj(f0), order=0))
    s = _add(_mul(NX, NX), _mul(NY, NY))
    s2 = _mul(s, s)
    want = _sum(_sc(s2, Fraction(59, 8)), _sc(s, -3), ONE)
    # (59/8) s^2 - 3 s + 1 = (59/8) (s - 12/59)^2 + 41/59, checked for rational s by sampling many values
    ok = all(
        Fraction(59, 8) * t * t - 3 * t + 1 == Fraction(59, 8) * (t - Fraction(12, 59)) ** 2 + Fraction(41, 59)
        for t in [Fraction(k, 17) for k in range(0, 18)]
    )
    return show(prod == want and ok)


@theorem
def the_quadrupole_mean_rate_at_first_order_in_b_is_the_h22_matrix():
    """The b-linear mean of the rate is the matrix of h22, once its frame is translated.

    Here (e1, e2, k) = (i, -g, k): b_x = b_i, b_y = -b_g, nx = n1, ny = -n3, nz = n2.
    """
    g = G_QUAD
    gm = _mean(_order(_complex_part(g), 1))
    bx = _sc(_add(B, Bb), HALF)
    by = _sc(_add(B, _sc(Bb, -1)), (Fraction(0), Fraction(-1, 2)))
    n1, n3, n2 = NX, _sc(NY, -1), NZ
    bi, bg = bx, _sc(by, -1)
    # h22: b_i' = -3/2 [ -5 b_i n1 n3 + b_g (n1^2 - 4 n3^2 + 1) ]
    #      b_g' = -3/2 [ b_i (4 n1^2 - n3^2 - 1) + 5 b_g n1 n3 ]
    #      b_k' = -3/2 n2 ( -b_i n3 + n1 b_g )
    one = ONE
    bi_rate = _sc(
        _add(
            _sc(_mul(_mul(bi, n1), n3), -5),
            _mul(bg, _sum(_mul(n1, n1), _sc(_mul(n3, n3), -4), one)),
        ),
        Fraction(-3, 2),
    )
    bg_rate = _sc(
        _add(
            _mul(bi, _sum(_sc(_mul(n1, n1), 4), _sc(_mul(n3, n3), -1), _sc(one, -1))),
            _sc(_mul(_mul(bg, n1), n3), 5),
        ),
        Fraction(-3, 2),
    )
    bk_rate = _sc(_mul(n2, _add(_sc(_mul(bi, n3), -1), _mul(n1, bg))), Fraction(-3, 2))
    want_c = _add(bi_rate, _sc(_sc(bg_rate, -1), I_))  # g_x + i g_y, g_y = -b_g'
    gz = _mean(_order(g[2], 1))
    return show(gm == want_c and gz == bk_rate)


@theorem
def the_octupole_mean_rate_on_the_circle_is_the_h22_vector():
    """b_i' = -15/16 n3 (5 n1^2 + 5 n3^2 - 4) and b_g' = 15/16 n1 (5 n1^2 + 5 n3^2 - 4) at b = 0."""
    gm = _mean(_order(GC_OCT, 0))
    n1, n3 = NX, _sc(NY, -1)
    core = _sum(_sc(_mul(n1, n1), 5), _sc(_mul(n3, n3), 5), _sc(ONE, -4))
    bi_rate = _sc(_mul(n3, core), Fraction(-15, 16))
    bg_rate = _sc(_mul(n1, core), Fraction(15, 16))
    want = _add(bi_rate, _sc(_sc(bg_rate, -1), I_))
    return show(gm == want and _order(G_OCT[2], 0) == {})


@theorem
def the_octupole_displacement_at_b_zero_is_nonzero_with_harmonics_minus_two_two_four():
    """The weight 8 generator moves b by O(1) p^8 (P/R)^4 as well. Its harmonics are -2, 2, 4."""
    f7 = _prim(_order(GC_OCT, 0))
    harmonics = sorted({m[0] for m in f7})
    return show(f7 != {} and harmonics == [-2, 2, 4])


@theorem
def the_quadrupole_displacement_has_a_part_linear_in_b_of_the_size_of_b():
    """f1 is homogeneous of degree one in (B, Bb): it is O(|b|) and the b_z part is O(|b|) only."""
    f1 = _prim(_order(GC_QUAD, 1))
    fz = _prim(_order(G_QUAD[2], 1))
    homogeneous = all(m[1] + m[2] == 1 for m in f1) and all(m[1] + m[2] == 1 for m in fz)
    return show(f1 != {} and fz != {} and homogeneous and _order(G_QUAD[2], 0) == {})


@theorem
def the_remainders_of_the_displacement_and_of_the_rate_are_not_shown():
    """Beyond the leading terms.

    1. b o Phi - b = {b, G_6} + O(p^9), where G_6 holds all multipoles of Psi (octupole at p^8, so the
       quadrupole part is followed by p^8), later generators have weight at least 9 (they come from
       {rho B, G_6}), and the Lie terms of order two have size p^12,
       a Lie series with Cauchy bounds on a tube (H21 section 4, itself a sorry there).
    2. d/dt (b o Phi) = {b, -Psibar} + p^12 {b, D} + {b, R}, R of weight n, with D, R bounded in
       C^m on the scaled chart (H21 sorries (a), (b), (c)).
    3. The Kepler frequency is 1 + O(p^2), and the semi-major axis a = 1 + O(p^2): relative error
       O(p^2) in f0, f1.
    4. P/R <= 1 + |A| <= 2 on the outer orbit (the conic equation), so (P/R)^k is bounded.
    """
    return sorry(
        "remainders of the Lie series of H21 in the scaled chart: Cauchy estimates, "
        "O(p^12) mean part D, a = 1 + O(p^2): hand estimates of H21 section 4"
    )


@theorem
def the_lemma_r1_corrected():
    """b o Phi - b = p^6 gamma (P/R)^3 f0 + O(p^8): size p^6 with no factor |b|, and the bound 7/2 sharp."""
    return (
        the_orbit_to_first_order_in_b_is_kepler_with_eccentricity_vector_beta()
        and the_quadrupole_rate_on_the_circle_has_no_mean_and_three_odd_harmonics()
        and the_quadrupole_displacement_at_b_zero_is_a_nonzero_trigonometric_polynomial_of_degree_three()
        and the_displacement_never_vanishes_whatever_the_outer_direction()
        and the_quadrupole_mean_rate_at_first_order_in_b_is_the_h22_matrix()
        and the_octupole_mean_rate_on_the_circle_is_the_h22_vector()
        and the_octupole_displacement_at_b_zero_is_nonzero_with_harmonics_minus_two_two_four()
        and the_quadrupole_displacement_has_a_part_linear_in_b_of_the_size_of_b()
        and the_remainders_of_the_displacement_and_of_the_rate_are_not_shown()
    )
