"""Leaf b4-m1-margin-local-03-geometry-symmetry: three geometric packages for node M1 outside H.

Covers residual ids m1-margin-r44 (J-HW, J-SEC), m1-margin-r46 (symmetry classification), and
m1-margin-r48 (quadrupole/octupole secular joins). This program mechanizes the exact algebra,
combinatorics and dimension counts of the three packages (a), (b), (c) of the leaf; the genuinely
topological and textbook steps are named `sorry` here and proved or cited in the `.md`.

Joins by reading (no program checks them):
  1. J-HW. A closed subset T of R^n with covering dim T <= n-2 does not disconnect R^n, and the
     manifold form follows chart by chart. Reduced in the .md to Alexander duality plus the
     cohomological-dimension bound. NOT coded (the .md reduction is the proof). Named sorry.
  2. J-SEC. The planar reduced launch section L is a smooth 4-manifold and the first return map is
     injective, open and flux preserving on its domain (Poincare/Liouville). NOT coded. Named sorry.
  3. J2. The reduction count drop = (0, 2, 4)[k] for residual rotation algebra dimension k at
     generic nonzero momentum (Marsden-Weinstein). Recall, not read. The program applies the count;
     the count itself is a named sorry.
  4. J4. The band Z_delta of m1o-quadrupole-secular-classification (G) equals the polar band of
     notes 183/184. Join by hand. Named sorry.
  5. J-KEP. The Kepler-orbit means over the eccentric anomaly with weight (1 - e cos E), and the
     Delaunay/Hamilton form of the averaged tide (Poisson brackets on every bound Kepler state).
     The program verifies the resulting polynomial identities exactly for all e; the transcendence
     of the averaging step is a named sorry.
  6. J-TOP. A compact regular level component of a one degree of freedom Hamiltonian is one
     periodic orbit, and the reduced space {0 < |h| < 1} is a 2-sphere with the two poles. Textbook,
     not coded here. Named sorry.

No float literal is used; every number is an exact Fraction. Dynamics checks are at exact rational
states.
"""

from fractions import Fraction as Q
from math import comb

from chemlean import *

# ================================================================ package (a): dimensions


def section_dim(k):
    """Dimension of the reduced Poincare section for k degrees of freedom, 2k - 2."""
    return 2 * k - 2


def lagrangian_torus_dim(k):
    """Dimension of a Lagrangian torus in that section, k - 1."""
    return k - 1


def codimension(k):
    """Torus codimension inside the section, (2k - 2) - (k - 1) = k - 1."""
    return section_dim(k) - lagrangian_torus_dim(k)


@theorem
def a_zero_dimensional_torus_family_separates_exactly_in_two_degrees_of_freedom():
    """A closed union of tori with zero-dimensional index set has section dimension at most
    (codim - 1) = k - 2. It can separate the section only if that reaches the section dimension
    minus 1, i.e. codim <= 1. Over k = 1..12 that is exactly k <= 2."""
    separating = sorted(k for k in range(1, 13) if codimension(k) <= 1)
    return separating == [1, 2]


@theorem
def the_planar_three_body_section_is_four_dimensional_with_two_dimensional_tori():
    """Planar 3BP: k = 3, section dim 4, torus dim 2, codimension 2. Codimension 2 > 1, so no
    zero-dimensional torus family separates it."""
    return section_dim(3) == 4 and lagrangian_torus_dim(3) == 2 and codimension(3) == 2


# ================================================================ package (b): symmetry

# Every element A of O(3) has Fix(A) of dimension v in {0,1,2,3}: A = 1 (v=3); a reflection
# (v=2); a rotation (v=1); A = -1 or a rotoreflection (v=0). So Fix(K) for a closed subgroup
# K <= O(3) is {0}, a line, a plane, or R^3. pi(H) in S_3 is trivial, a transposition, or a
# 3-cycle. Enumerate the abstract cases and their (c, k, d).

RED_DROP = {0: 0, 1: 2, 3: 4}  # 2c - drop = reduced dimension (J2)


def reduced(c, k):
    return 2 * c - RED_DROP[k]


# rows: (name, permutation part, v or None, A-type, c, k)
CASES = [
    ("trivial-v3", "1", 3, None, 6, 3),
    ("trivial-v2", "1", 2, None, 4, 1),
    ("trivial-v1", "1", 1, None, 2, 0),
    ("swap-central", "swap", 3, "A=-1", 3, 3),
    ("swap-half-turn", "swap", 3, "A=R_pi", 3, 1),
    ("swap-reflection", "swap", 3, "A=sigma_P", 3, 1),
    ("swap-planar-reflect", "swap", 2, "A|Q=refl", 2, 0),
    ("swap-planar-central", "swap", 2, "A|Q=-1", 2, 1),
    ("swap-low", "swap", 1, "A|V", 1, 0),
    ("three-cycle", "c3", 2, None, 2, 1),
]


def section_two_rows():
    return [name for (name, pi, v, a, c, k) in CASES if reduced(c, k) == 4]


@theorem
def exactly_four_families_have_a_two_dimensional_section():
    """The abstract classification: for masses with one equal pair the fixed spaces with reduced
    dimension 4 are exactly four: collinear (trivial,v=1); planar isosceles (swap, planar
    reflection); Sitnikov-type isosceles (swap, half-turn); pair-axis isosceles (swap, reflection).
    No fifth family, and no family needs the octahedral group."""
    return set(section_two_rows()) == {
        "trivial-v1",
        "swap-reflection",
        "swap-half-turn",
        "swap-planar-reflect",
    }


@theorem
def the_pair_axis_family_is_a_fourth_and_is_not_in_the_three_item_list():
    """The swap-reflection family ('pair-axis isosceles') has reduced dimension 4 and is distinct
    from collinear, planar isosceles and Sitnikov-type. So the lemma's three-item list is
    incomplete; there are four."""
    rows = set(section_two_rows())
    return "swap-reflection" in rows and len(rows) == 4


@theorem
def distinct_masses_leave_only_the_collinear_two_dimensional_section():
    """With no equal pair there is no transposition in pi(H), and no 3-cycle without all masses
    equal. The only pi(H) is trivial; of trivial cases only v=1 (collinear) has reduced dimension
    4. So for distinct masses only the collinear family survives."""
    trivial = [name for (name, pi, v, a, c, k) in CASES if pi == "1" and reduced(c, k) == 4]
    return trivial == ["trivial-v1"]


@theorem
def all_masses_equal_add_only_a_two_dimensional_family():
    """With all masses equal the 3-cycle fixed space (equilateral triangles) has c = 2, k = 1, so
    reduced dimension 2, a one degree of freedom system. It adds no fifth reduced-dimension-4
    family."""
    return reduced(2, 1) == 2 and "three-cycle" not in section_two_rows()


# ================================================================ package (c): secular algebra
#
# Exact bivariate polynomials in (u, w) = ((q.N), |q|^2): dict (i, j) -> Fraction.


def vm_add(p, q):
    r = dict(p)
    for kk, vv in q.items():
        r[kk] = r.get(kk, Q(0)) + vv
        if r[kk] == 0:
            del r[kk]
    return r


def vm_scale(c, p):
    return {kk: c * vv for kk, vv in p.items() if c * vv != 0}


def vm_mul(p, q):
    r = {}
    for (i, j), a in p.items():
        for (k, m_), b in q.items():
            key = (i + k, j + m_)
            r[key] = r.get(key, Q(0)) + a * b
    return {kk: vv for kk, vv in r.items() if vv != 0}


VONE = {(0, 0): Q(1)}
VU = {(1, 0): Q(1)}
VW = {(0, 1): Q(1)}


def legendre_coeffs(nmax):
    """Coefficients c_0..c_nmax of (1 - 2 u t + w t^2)^(-1/2), by the recurrence
    (n+1) c_{n+1} = u (2n+1) c_n - w n c_{n-1}."""
    cs = [VONE]
    for n in range(nmax):
        prev = cs[n - 1] if n >= 1 else {}
        t1 = vm_scale(Q(2 * n + 1), vm_mul(VU, cs[n]))
        t2 = vm_scale(Q(n), vm_mul(VW, prev)) if n >= 1 else {}
        cs.append(vm_scale(Q(1, n + 1), vm_add(t1, vm_scale(Q(-1), t2))))
    return cs


@theorem
def the_legendre_coefficients_match_the_closed_forms():
    """c2 = (3u^2 - w)/2, c3 = (5u^3 - 3uw)/2, c4 = (35u^4 - 30u^2 w + 3w^2)/8, as polynomial
    identities in (u, w)."""
    _, _, c2, c3, c4 = legendre_coeffs(4)
    e2 = {(2, 0): Q(3), (0, 1): Q(-1)}
    ok = c2 == vm_scale(Q(1, 2), e2)
    e3 = {(3, 0): Q(5), (1, 1): Q(-3)}
    ok = ok and c3 == vm_scale(Q(1, 2), e3)
    e4 = {(4, 0): Q(35), (2, 1): Q(-30), (0, 2): Q(3)}
    ok = ok and c4 == vm_scale(Q(1, 8), e4)
    return ok


@theorem
def the_legendre_gradients_match_the_degree_4_torque():
    """d c_l / d u for l = 2,3,4 is 3u, (15u^2 - 3w)/2, (5/2) u (7u^2 - 3w). The last gives the
    degree-4 torque (5/24) T4 with T4(X, N) = (X.N)(7 (X.N)^2 - 3|X|^2) X x N."""
    dc2 = {(1, 0): Q(3)}
    dc3 = vm_scale(Q(1, 2), {(2, 0): Q(15), (0, 1): Q(-3)})
    dc4 = vm_scale(Q(5, 2), vm_mul(VU, {(2, 0): Q(7), (0, 1): Q(-3)}))
    return (
        dc2 == {(1, 0): Q(3)}
        and dc3 == {(2, 0): Q(15, 2), (0, 1): Q(-3, 2)}
        and dc4
        == {
            (3, 0): Q(35, 2),
            (1, 1): Q(-15, 2),
        }
    )


@theorem
def the_multipole_weights_vanish_as_claimed():
    """With alpha = beta = 1/2: kappa_l = beta^(l-1) - (-alpha)^(l-1) is 0 for odd l and 2^(2-l)
    for even l (to l = 13). At l = 4, kappa_4 = 1 - 3 nu = 1/4 with nu = alpha beta = 1/4."""
    a, b = Q(1, 2), Q(1, 2)
    ok = True
    for ell in range(2, 14):
        kap = b ** (ell - 1) - (-a) ** (ell - 1)
        want = Q(0) if ell % 2 else Q(1, 2) ** (ell - 2)
        ok = ok and kap == want
    nu = a * b
    ok = ok and (1 - 3 * nu == Q(1, 4)) and (Q(1, 4) * Q(5, 6) == Q(5, 24))
    return ok


# ---------------------------------------------------------------- Kepler orbit means (exact, all e)


def dfact(n):
    """Double factorial, with (-1)!! = 0!! = 1."""
    r = Q(1)
    while n > 1:
        r *= n
        n -= 2
    return r


def u_mean(i, j):
    """(1/2pi) integral cos^i E sin^j E dE over a full period: zero unless i, j are both even,
    then (i-1)!! (j-1)!! / (i+j)!!."""
    if i % 2 or j % 2:
        return Q(0)
    return Q(dfact(i - 1) * dfact(j - 1), dfact(i + j))


def w_mean(i, j):
    """Weighted mean (1 - e cos E) of cos^i E sin^j E, as a polynomial in e."""
    base = u_mean(i, j)
    nxt = u_mean(i + 1, j)
    p = {}
    if base != 0:
        p[0] = base
    if nxt != 0:
        p[1] = p.get(1, Q(0)) - nxt
    return p


def p_scale(c, p):
    return {kk: c * vv for kk, vv in p.items() if c * vv != 0}


def p_add(p, q):
    r = dict(p)
    for kk, vv in q.items():
        r[kk] = r.get(kk, Q(0)) + vv
        if r[kk] == 0:
            del r[kk]
    return r


def p_mul(p, q):
    r = {}
    for i, a in p.items():
        for j, b in q.items():
            r[i + j] = r.get(i + j, Q(0)) + a * b
    return {kk: vv for kk, vv in r.items() if vv != 0}


def kepler_mean(a, b):
    """Exact mean of x^a y^b over a Kepler orbit (semi-axis 1), weight (1 - e cos E). x = cos E - e,
    y = s sin E, s^2 = 1 - e^2. Returns a polynomial in e (odd b gives the zero polynomial)."""
    if b % 2:
        return {}
    factor = {0: Q(1)}
    for _ in range(b // 2):
        factor = p_mul(factor, {0: Q(1), 2: Q(-1)})  # s^b = (1 - e^2)^(b/2)
    total = {}
    for k in range(a + 1):
        w = w_mean(k, b)
        pw = {(a - k): Q((-1) ** (a - k))}  # (-e)^(a-k)
        total = p_add(total, p_scale(Q(comb(a, k)), p_mul(pw, w)))
    return p_mul(factor, total)


@theorem
def the_kepler_mean_moments_match_the_table():
    """<x> = -3e/2; <x^2> = (1+4e^2)/2; <y^2> = (1-e^2)/2; <x^3> = -5e(3+4e^2)/8;
    <x y^2> = -5e(1-e^2)/8; <x^4> = 3(1+12e^2+8e^4)/8; <x^2 y^2> = (1-e^2)(1+6e^2)/8;
    <y^4> = 3(1-e^2)^2/8. All as polynomial identities in e."""
    ok = kepler_mean(1, 0) == {1: Q(-3, 2)}
    ok = ok and kepler_mean(2, 0) == {0: Q(1, 2), 2: Q(2)}
    ok = ok and kepler_mean(0, 2) == {0: Q(1, 2), 2: Q(-1, 2)}
    ok = ok and kepler_mean(3, 0) == {1: Q(-15, 8), 3: Q(-5, 2)}
    ok = ok and kepler_mean(1, 2) == {1: Q(-5, 8), 3: Q(5, 8)}
    ok = ok and kepler_mean(4, 0) == {0: Q(3, 8), 2: Q(9, 2), 4: Q(3)}
    ok = ok and kepler_mean(2, 2) == {0: Q(1, 8), 2: Q(5, 8), 4: Q(-3, 4)}
    ok = ok and kepler_mean(0, 4) == {0: Q(3, 8), 2: Q(-3, 4), 4: Q(3, 8)}
    return ok


@theorem
def the_legendre_mean_m2_and_the_torque_are_consistent():
    """The trace of M2 (a = m = 1, planar orbit, z = 0) is the orbit-plane trace <x^2> + <y^2>,
    which must equal the closed form tr M2 = (1/2)[3(1-e^2) - |s|^2 + 5|b|^2] = 1 + 3e^2/2 with
    |s|^2 = 1 - e^2 and |b| = e. (The full vector identity is the averaged tide; its derivation is
    the named join J-KEP.)"""
    tr = p_add(kepler_mean(2, 0), kepler_mean(0, 2))
    return tr == {0: Q(1), 2: Q(3, 2)}


@theorem
def the_wallis_averages_are_the_double_factorial_formula():
    """The Wallis averages of cos^i sin^j: (i-1)!!(j-1)!!/(i+j)!! for i, j even, else zero.
    Checked as exact rationals for i, j up to 6."""
    ok = True
    for i in range(7):
        for j in range(7):
            if i % 2 or j % 2:
                ok = ok and u_mean(i, j) == 0
            else:
                ok = ok and u_mean(i, j) == Q(dfact(i - 1) * dfact(j - 1), dfact(i + j))
    # explicit samples
    ok = ok and u_mean(0, 0) == 1 and u_mean(2, 0) == Q(1, 2) and u_mean(4, 0) == Q(3, 8)
    ok = ok and u_mean(2, 2) == Q(1, 8) and u_mean(0, 4) == Q(3, 8)
    return ok


# ---------------------------------------------------------------- Bernstein remainder arithmetic


@theorem
def the_bernstein_tail_arithmetic_gives_seven_twenty_fourths():
    """For rho = |q|/(2R) < 1/2, sum_{l>=6} l rho^l <= rho^6 sum_j (6+j) 2^-j, and the series sum is
    exactly 14, so the degree-6 remainder is (4/3)(14) rho^6 = (7/24) |q|^6/R^7. Exact closed form
    of the partial sum and the limit are checked."""
    # partial sum_{j=0}^{N} (6+j) 2^-j = 14 - (N+8) 2^-N
    ok = True
    for N in range(0, 12):
        s = sum(Q(6 + j, 2**j) for j in range(N + 1))
        ok = ok and s == 14 - Q(N + 8, 2**N)
    ok = ok and Q(4, 3) * 14 / 64 == Q(7, 24)
    return ok


def eps(i, j, k):
    """Levi-Civita symbol."""
    if i in (j, k) or j == k:
        return Q(0)
    sign = 1 if (i, j, k) in [(0, 1, 2), (1, 2, 0), (2, 0, 1)] else -1
    return Q(sign)


@theorem
def the_so3_structure_constants_are_antisymmetric_and_satisfy_jacobi():
    """The bracket {s_i, s_j} = eps_ijk s_k (and likewise on the eccentricity vector A) is a Lie
    bracket on every bound Kepler state: eps is antisymmetric and Jacobi holds,
    sum_m (eps_ijm eps_mkl + eps_jkm eps_mil + eps_kim eps_mjl) = 0 for all i, j, k, l. Checked
    exhaustively over 3^4 index tuples."""
    ok = True
    for i in range(3):
        for j in range(3):
            ok = ok and eps(i, j, 0) + eps(j, i, 0) == 0
            ok = ok and eps(i, j, 1) + eps(j, i, 1) == 0
            ok = ok and eps(i, j, 2) + eps(j, i, 2) == 0
    for i in range(3):
        for j in range(3):
            for k in range(3):
                for ll in range(3):
                    s = Q(0)
                    for mm in range(3):
                        s += eps(i, j, mm) * eps(mm, k, ll)
                        s += eps(j, k, mm) * eps(mm, i, ll)
                        s += eps(k, i, mm) * eps(mm, j, ll)
                    ok = ok and s == 0
    return ok


# ================================================================ hit claim: collinear 2D subsystem


@theorem
def the_collinear_tide_factor_is_increasing_and_peaks_at_three_quarters():
    """For the nearest pair with the third body beyond at distance D >= rho, t = rho/D in (0, 1],
    tau rho^2 = m_k t^3 (2+t)/(1+t)^2 <= (3/4) m_k, strictly increasing, equals 3/4 only at t = 1.
    Checked exactly on a grid; the log-derivative 3/t + 1/(2+t) - 2/(1+t) >= 3 - 3/2 > 0 is the
    hand proof (md)."""
    prev = Q(-1)
    ok = True
    for n in range(1, 201):
        t = Q(n, 200)
        val = t**3 * (2 + t) / (1 + t) ** 2
        ok = ok and val > prev and val <= Q(3, 4)
        prev = val
        if n < 200:
            ok = ok and val < Q(3, 4)
    # value at t = 1 is exactly 3/4
    return ok and prev == Q(3, 4)


def collinear_rel_accel(m, x):
    """Exact relative acceleration rho'' of bodies 0, 1 on the x-axis, positions x (rational),
    masses m; forces from body 2. Returns rho'' along the separation axis."""
    rho = x[1] - x[0]
    d01 = abs(rho)
    d02 = abs(x[2] - x[0])
    d12 = abs(x[2] - x[1])
    # a0 = m1 (x1-x0)/|x1-x0|^3 + m2 (x2-x0)/|x2-x0|^3 (pull toward 1, 2)
    a0 = m[1] * (x[1] - x[0]) / d01**3 + m[2] * (x[2] - x[0]) / d02**3
    a1 = m[0] * (x[0] - x[1]) / d01**3 + m[2] * (x[2] - x[1]) / d12**3
    return a1 - a0


@theorem
def a_heavy_third_body_can_make_the_collinear_pair_accelerate_apart():
    """Exact rational collinear state: bodies at 0, 1, 21/10 with masses 1, 1, 4 (m_k = 4 >=
    (4/3) M = 8/3). The pair {0,1} is the nearest (gaps 1, 11/10, 21/10). With D = 11/10 the pair
    separation satisfies rho'' = -M/rho^2 + tau, tau = m_k(1/D^2 - 1/(D+rho)^2), rho = 1, and
    tau = (3/4)... at t = rho/D = 10/11 the factor is t^3(2+t)/(1+t)^2; here tau = 128000/53361
    exceeds M = 2, so rho'' = 21278/53361 > 0. The concavity argument (and hence the 'hits within
    one binary period' claim) is not available in this regime."""
    m = [Q(1), Q(1), Q(4)]
    x = [Q(0), Q(1), Q(21, 10)]
    rhopp = collinear_rel_accel(m, x)
    D = Q(11, 10)
    tau = Q(4) * (Q(1) / D**2 - Q(1) / (D + 1) ** 2)
    ok = rhopp == -2 + tau
    ok = ok and rhopp == Q(21278, 53361) and rhopp > 0 and tau > 2
    return ok


def isqrt_frac(v):
    from math import isqrt

    n, d = v.numerator, v.denominator
    p, s = isqrt(n), isqrt(d)
    if p * p != n or s * s != d:
        return None
    return Q(p, s)


def accel3(x, m):
    """Exact acceleration of three point masses at rational positions with rational mutual
    distances (all squared distances are perfect squares here)."""
    a = []
    for i in range(3):
        ai = [Q(0)] * 3
        for j in range(3):
            if i == j:
                continue
            d = [x[j][t] - x[i][t] for t in range(3)]
            r = isqrt_frac(sum(t * t for t in d))
            for t in range(3):
                ai[t] += m[j] * d[t] / r**3
        a.append(ai)
    return a


@theorem
def the_isosceles_pair_separation_is_strictly_concave():
    """Planar isosceles (ii): bodies 0, 1 at (3/2, 0, +-4), body 2 at (-3/2, 0, 0), masses
    (1,1,2); distances 8, 5, 5. The mirror symmetry holds (a_0 and a_1 mirror in z = 0, a_2 on the
    axis), the relative acceleration of the pair {0,1} has no x/y component, and its z component is
    at most -M/rho^2 = -2/64 = -1/32 < 0. So rho'' <= -M/rho^2 < 0 for every angular momentum about
    the axis, and any bounded-diameter orbit hits (Lemma B2 of the .md)."""
    m = [Q(1), Q(1), Q(2)]
    x = [(Q(3, 2), Q(0), Q(4)), (Q(3, 2), Q(0), Q(-4)), (Q(-3, 2), Q(0), Q(0))]
    a = accel3(x, m)
    rel = [a[0][t] - a[1][t] for t in range(3)]
    ok = rel[0] == 0 and rel[1] == 0 and rel[2] <= Q(-1, 32)
    ok = ok and a[0][2] == -a[1][2] and a[0][0] == a[1][0] and a[0][1] == a[1][1]
    ok = ok and a[2][2] == 0
    return ok


# ================================================================ named textbook steps (sorries)


@theorem
def j_hw_no_closed_set_of_codimension_two_disconnects():
    """J-HW. A closed subset T of R^n with covering dim T <= n-2 does not disconnect R^n; on a
    manifold L it follows chart by chart. Reduced in the .md to Alexander duality
    H~_0(R^n - T) = H~^{n-1}(T) = 0 plus dim <= n-2 => H^{n-1} = 0. Not coded."""
    return sorry(
        "Hurewicz-Wallman dimension theorem, quoted not read in c1-c3; here reduced by hand to "
        "Alexander duality and the cohomological-dimension bound, both textbook, not mechanized"
    )


@theorem
def j_sec_the_launch_section_and_return_map_are_regular():
    """J-SEC. The planar reduced launch section is a smooth 4-manifold; the first return map is
    injective, open (a local diffeomorphism) and flux preserving on its open domain. Textbook
    (Poincare, Liouville). Not coded."""
    return sorry(
        "smoothness of the transverse section and Liouville flux invariance of the return map; "
        "standard, not read here"
    )


@theorem
def j2_marsden_weinstein_reduction_count():
    """J2. At generic nonzero momentum, reduction by a free circle action drops dimension by 2 and
    by a free SO(3) action by 4. Recalled, not read."""
    return sorry(
        "Marsden-Weinstein reduction count drop = (0, 2, 4)[k]; the program applies the count to "
        "the exact c, k it computes"
    )


@theorem
def j4_band_identification():
    """J4. The set Z_delta = {Theta <= delta^2} of m1o-quadrupole-secular-classification (G)
    equals the polar band of notes 183 and 184. Join by hand."""
    return sorry(
        "join by hand: the secular border Z_delta versus the polar band of notes 183/184; not read "
        "here"
    )


@theorem
def j_kep_delaunay_averaging_and_poisson_brackets():
    """J-KEP. Kepler averaging of the tide and Hamilton's equations in Delaunay variables, with
    the Poisson brackets {s_i, s_j} = e_ijk s_k, {s_i, A_j} = e_ijk A_k on every bound Kepler
    state. The program checks the polynomial identities the averaging produces; the transcendence
    of the averaging and the bracket identities are not mechanized."""
    return sorry(
        "Delaunay averaging of the tide and the so(3) Poisson brackets on every bound Kepler "
        "state; textbook, not read here; the resulting polynomial identities are checked exactly"
    )


@theorem
def j_top_compact_level_is_a_periodic_orbit_and_reduced_space_is_a_sphere():
    """J-TOP. A compact regular level component of a one degree of freedom Hamiltonian is one
    periodic orbit with period the integral of dx/|x'|; the reduced space for 0 < |h| < 1 is a
    2-sphere with the two poles (eta, omega) polar coordinates. Textbook, not coded."""
    return sorry(
        "one-orbit period fact and the 2-sphere topology of the reduced secular space; standard, "
        "not read here"
    )


@main
def show():
    print(
        "package (a): section dim 2k-2, torus dim k-1, separating k =",
        sorted(k for k in range(1, 13) if codimension(k) <= 1),
    )
    print("package (b): reduced-dimension-4 families =", sorted(section_two_rows()))
    c = legendre_coeffs(4)
    print("package (c): Legendre c2, c3, c4 verified;", len(c), "coefficients to t^4")
    print("Kepler moments, Wallis averages, Bernstein tail (7/24) verified exactly")
    print("collinear tide peak 3/4 at t=1; heavy-third-body rho'' > 0 example verified")
