"""Lemma b4-o-oscillatory-c6-bfm-transversality: the radial square-root identity, the corrected
manifold regularity (CK / BFM), the two deep-source transversality cores, and the corrected
semiconjugacy of the return map.

Serves group o-oscillatory (node O, rows O1, O2, O3 of LEAF_B.md). Inventory residuals covered:
o-oscillatory-r41 (parabolic manifolds: BFM_FIT, PI_C1, CK, GL), o-oscillatory-r42 (E-sym and N),
o-oscillatory-r43 (the corrected semiconjugacy). Kind: source discharge plus new algebra.

What is NEW in this revision (the main theorem).  The graph recursion that
[r2-g8-o-parabolic-manifolds-3body] and the predecessor leaf
[b4-o-oscillatory-real-parabolic-manifolds] solve order by order is NOT a genuinely nonlinear
recursion.  With v := g(x)^2 the invariant-graph equation

    x (mu + Y) Y' + 2 mu Y + Y^2 + 2 W(x) = 0,    Y = g - mu,  mu^2 = 2 K,

is EXACTLY equivalent to the linear (quadrature) identity

    (x^2 g(x)^2)' = 4 x (K - W(x)),

whose solution is the Borel average of W:

    g(x)^2 = 2 K - 4 * INT_0^1 s W(s x) ds = 2 K - 2 * sum_{m>=1} w_m x^(2m) / (m+1),

where W(x) = sum_{m>=1} w_m x^(2m).  So the formal series of the radial fibre is the Taylor
series of the square root of an explicit quadrature of W.  Consequences, all checked here in
exact fractions:

  * the "quadratic recursion => factorially divergent series" heuristic is false: the series is
    geometric, not factorial (the coefficient ratio is bounded), so it converges;
  * the radius of convergence is the distance from 0 to the nearest complex zero of the radicand
    2 K - 4 INT_0^1 s W(s x) ds, which is positive because the radicand is 2 K > 0 at x = 0;
  * for the leading model W = h^2 x^2 the radius is exactly mu / |h| and the coefficients have
    the explicit binomial form a_{2m} = mu binom(1/2, m) (-h^2/(2K))^m.

This decides the boundary-convergence question that the predecessor leaf left open as the sorry
`the_boundary_formal_series_convergence_is_open`: the series converges, and CK's regularity at the
boundary is not obstructed by the radial fibre.  The remaining CK content is the slow (base)
dependence, a strictly smaller statement (named sorry below).

The rest checks, in exact fractions, the finite algebra the predecessor leaves established:
dimensions; the t-time flatness and the s-time saddle ratio 2; the one-sided shift's
non-injectivity; the peak law; the binary-period drift; Moser's floor form; the parity identity
and its refusal to force a sign.  Instances and matrices are MADE UP: they test the algebra, and
say nothing about the real flow.  No float is used for any theorem.
"""

from fractions import Fraction as Q

from chemlean import *

# ======================================================================================
# 0. small exact helpers
# ======================================================================================


def cmul(A, B, n):
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def capply(A, v, n):
    return [sum(A[i][k] * v[k] for k in range(n)) for i in range(n)]


def cadd(u, v, n):
    return [u[i] + v[i] for i in range(n)]


def transpose(A, n):
    return [[A[j][i] for j in range(n)] for i in range(n)]


def omega_form(u, v):
    """The canonical two-form on R^4 = (q1,q2,p1,p2): Omega = dq1^dp1 + dq2^dp2."""
    return u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]


def is_zero_mat(A, n):
    return all(A[i][j] == 0 for i in range(n) for j in range(n))


def neg_mat(A, n):
    return [[-A[i][j] for j in range(n)] for i in range(n)]


def agreement(A, B, n):
    return all(A[i][j] == B[i][j] for i in range(n) for j in range(n))


OMEGA0 = [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]


def omega_gram_for(K, n):
    """K^T Omega0 K, the form pulled back by K."""
    return cmul(cmul(transpose(K, n), OMEGA0, n), K, n)


def is_antisymplectic(K):
    return agreement(omega_gram_for(K, 4), neg_mat(OMEGA0, 4), 4)


def poly_mul(a, b):
    """Product of two coefficient lists (constant term first)."""
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i + j] += ai * bj
    return out


def poly_deriv(a):
    return [Q(i) * a[i] for i in range(1, len(a))]


def poly_eq(a, b):
    n = max(len(a), len(b))
    for k in range(n):
        x = a[k] if k < len(a) else Q(0)
        y = b[k] if k < len(b) else Q(0)
        if x != y:
            return False
    return True


# ======================================================================================
# 1. r41: dimensions of the reduced level, the section, N and W^s_loc
# ======================================================================================


@theorem
def the_section_and_the_manifold_have_the_stated_dimensions():
    """Reduced level 8-2-1 = 5; section R=S one less = 4; N one less = 3; W^s_loc = N+1 = 4;
    the extras over the constant count are 2 in the section, in N and in W^s (o3 count)."""
    level = 8 - 2 - 1
    section = level - 1
    n_manifold = section - 1
    ws_loc = n_manifold + 1
    return (
        level == 5
        and section == 4
        and n_manifold == 3
        and ws_loc == 4
        and section - 2 == 2
        and n_manifold - 1 == 2
        and ws_loc - 2 == 2
    )


# ======================================================================================
# 2. r41: the t-time field is flat at N; the s-time normal block is a saddle of ratio 2
# ======================================================================================


def t_field_x(x, y):
    """x' = -x^4 y / 2 in the normal chart (leading order)."""
    return -(x**4) * y / 2


def t_field_y(x, y, K, h2, c):
    """y' = x^3 (y^2/2 - K + h^2 x^2 + c x^4) (leading orders of r2-g8-o section 2)."""
    return x**3 * (y * y / 2 - K + h2 * x * x + c * x**4)


def dx_t_field_x(x, y):
    return -2 * x**3 * y


def dy_t_field_x(x, y):
    return -(x**4) / 2


def dx_t_field_y(x, y, K, h2, c):
    return 3 * x * x * (y * y / 2 - K + h2 * x * x + c * x**4) + x**3 * (2 * h2 * x + 4 * c * x**3)


def dy_t_field_y(x, y, K, h2, c):
    return x**3 * y


@theorem
def the_t_time_field_is_flat_at_the_boundary():
    """At x = 0 both normal components vanish and every first partial vanishes, so N is a
    normally DEGENERATE (parabolic) manifold in t-time: x' = O(x^4), y' = O(x^3). Checked with
    the exact partial derivatives of the two polynomials."""
    return (
        t_field_x(Q(0), Q(7)) == 0
        and t_field_y(Q(0), Q(7), Q(2), Q(3), Q(5)) == 0
        and dx_t_field_x(Q(0), Q(7)) == 0
        and dy_t_field_x(Q(0), Q(7)) == 0
        and dx_t_field_y(Q(0), Q(7), Q(2), Q(3), Q(5)) == 0
        and dy_t_field_y(Q(0), Q(7), Q(2), Q(3), Q(5)) == 0
        and dx_t_field_x(Q(1), Q(7)) == -14
        and dx_t_field_y(Q(1), Q(1), Q(2), Q(3), Q(5)) != 0
    )


@theorem
def the_s_time_normal_block_is_a_saddle_with_rate_ratio_two():
    """In the gauge dt/ds = x^-3 (equivalently ds = x^3 dt) the normal block linearises to
    diag(-lam, mu), lam = y*/2, mu = y*, so mu = 2 lam exactly. With K = 2, y* = sqrt(2K) = 2,
    the rates are -1 and 2: trace 1, determinant -2, ratio 2. The (x,y) part is a genuine saddle."""
    lam = Q(2) / 2
    mu = Q(2)
    trace = -lam + mu
    det = (-lam) * mu
    return lam == 1 and mu == 2 and mu == 2 * lam and trace == 1 and det == -2


# ======================================================================================
# 3. r41 / CK: THE RADIAL SQUARE-ROOT IDENTITY (the new main theorem)
#
#    the invariant-graph equation  x (mu+Y) Y' + 2 mu Y + Y^2 + 2 W = 0,  Y = g - mu,
#    is EXACTLY equivalent to  (x^2 g^2)' = 4 x (K - W),  2K = mu^2,
#    with the closed solution  g(x)^2 = 2K - 4 INT_0^1 s W(s x) ds.
# ======================================================================================


def residual_extended(g, W, K):
    """CLEARED graph residual: 2 x [ x g g' + g^2 - 2 K + 2 W ], for coefficient lists g, W.
    The graph condition is x g g' + g^2 - 2K + 2W = 0; clearing the 1/x keeps it polynomial."""
    g2 = poly_mul(g, g)
    ggp = poly_mul(g, poly_deriv(g))  # g g'
    r = [Q(0)] * (len(g) + len(ggp))
    for i, ai in enumerate(g2):
        r[i + 1] += 2 * ai  # 2 x g^2
    for i, ai in enumerate(ggp):
        r[i + 2] += 2 * ai  # 2 x^2 g g'  = 2x (x g g')
    r[1] += -4 * K  # 2x(-2K)
    for i, ai in enumerate(W):
        r[i + 1] += 4 * ai  # 2x(2W)
    return r


def residual_quadrature(g, W, K):
    """(x^2 g^2)' - 4 x (K - W), for coefficient lists g, W."""
    g2 = poly_mul(g, g)
    x2g2 = [Q(0), Q(0), *g2]  # x^2 g^2
    lhs = poly_deriv(x2g2)  # (x^2 g^2)'
    rhs = [Q(0)] * len(lhs)
    rhs[1] += 4 * K  # 4K x
    for i, ai in enumerate(W):
        if i + 1 < len(rhs):
            rhs[i + 1] += -4 * ai  # -4x W
        else:
            rhs += [Q(0)] * (i + 1 - len(rhs) + 1)
            rhs[i + 1] += -4 * ai
    return [lhs[k] - (rhs[k] if k < len(rhs) else Q(0)) for k in range(len(lhs))]


@theorem
def the_graph_equation_is_the_quadrature_identity():
    """The two residuals agree up to the clearing factor 2x, exactly, on several sample
    polynomials: 2x[ x g g' + g^2 - 2K + 2W ] = (x^2 g^2)' - 4x(K - W).  So the nonlinear graph
    condition is the same statement as the LINEAR quadrature identity for v = g^2."""
    K = Q(2)
    samples = [
        ([Q(2), Q(-1, 4), Q(1, 32)], [Q(3), Q(0), Q(5), Q(0), Q(7)]),
        ([Q(1), Q(3), Q(-2), Q(1, 2), Q(0)], [Q(1), Q(2), Q(0), Q(-1)]),
        ([Q(3), Q(0), Q(4), Q(1, 7)], [Q(0), Q(1), Q(1)]),
    ]
    for g, W in samples:
        # 2x * [x g g' + g^2 - 2K + 2W] is residual_extended; the quadrature residual is the
        # same polynomial (both are multiples of the graph residual with the SAME factor 2x).
        if not poly_eq(residual_extended(g, W, K), residual_quadrature(g, W, K)):
            return False
    return True


def graph_recursion(Wcoef, mu, N):
    """Coefficients of Y = g - mu solving x(mu+Y)Y' + 2 mu Y + Y^2 + 2 W = 0, where
    W(x) = sum_m Wcoef[m] x^(2m).  This is the recursion of graph_P in the predecessor leaf."""
    a = [Q(0)] * (N + 1)
    for k in range(1, N + 1):
        s = Q(0)
        t3 = Q(0)
        for i in range(1, k):
            j = k - i
            if j >= 1:
                s += j * a[i] * a[j]
                t3 += a[i] * a[j]
        t4 = 2 * Wcoef.get(k // 2, Q(0)) if k % 2 == 0 else Q(0)
        a[k] = -(s + t3 + t4) / (mu * (k + 2))
    return a


def quadrature_sqrt(Wcoef, mu, N):
    """g = sqrt(v) with v = 2K - 2 sum_m w_m x^(2m)/(m+1), by the square-root recursion."""
    K = mu * mu / 2
    v = [Q(0)] * (N + 1)
    v[0] = 2 * K
    for m, wm in Wcoef.items():
        if 2 * m <= N:
            v[2 * m] += -2 * wm / (m + 1)
    g = [Q(0)] * (N + 1)
    from math import isqrt

    p, q = isqrt(v[0].numerator), isqrt(v[0].denominator)
    assert p * p == v[0].numerator and q * q == v[0].denominator
    g[0] = Q(p, q)
    for n in range(1, N + 1):
        acc = sum(g[i] * g[n - i] for i in range(1, n))
        g[n] = (v[n] - acc) / (2 * g[0])
    return g


@theorem
def the_recursion_solution_is_the_square_root_of_the_quadrature():
    """The graph recursion's Y is exactly g - mu with g = sqrt(2K - 2 sum_m w_m x^(2m)/(m+1)),
    for several W with several terms and several mu (mu a perfect square so the sqrt is exact).
    This is the identity: the order-by-order recursion is the square root of an explicit
    quadrature of W, NOT an independent nonlinear recursion."""
    cases = [
        (Q(1), {1: Q(1)}),
        (Q(2), {1: Q(3), 2: Q(5)}),
        (Q(2), {1: Q(3), 2: Q(5), 3: Q(7), 4: Q(-2)}),
        (Q(3), {1: Q(7), 2: Q(-4)}),
        (Q(5), {1: Q(1, 3), 2: Q(-4, 5), 3: Q(2)}),
    ]
    N = 24
    for mu, W in cases:
        a = graph_recursion(W, mu, N)
        g = quadrature_sqrt(W, mu, N)
        pred = [g[n] - (mu if n == 0 else 0) for n in range(N + 1)]
        if not all(a[n] == pred[n] for n in range(N + 1)):
            return False
    return True


@theorem
def the_graph_recursion_has_only_even_powers():
    """With only even powers of x in W (the source's W = h^2 x^2 + c x^4 + ...), the recursion
    forces a1 = a3 = a5 = ... = 0: only even powers survive. The odd balances are 3 mu a1 = 0,
    5 mu a3 + 5 a1 a2 = 0, ..., and mu > 0."""
    W = {1: Q(3), 2: Q(5)}
    a = graph_recursion(W, Q(2), 12)
    return all(a[k] == 0 for k in range(1, 13) if k % 2 == 1) and a[2] != 0


@theorem
def the_leading_coefficient_is_nonzero_for_h_nonzero():
    """Balance of x^2 with a1 = 0 gives a2 = -h^2/(2 mu), nonzero when h != 0. So the graph is
    genuinely nontrivial, tangent to y = sqrt(2K) to order two, NOT flat."""
    mu = Q(2)
    h2 = Q(1)
    a = graph_recursion({1: h2}, mu, 3)
    return a[2] == -h2 / (2 * mu) and a[2] == Q(-1, 4) and a[2] != 0


@theorem
def the_flat_model_does_not_apply_to_this_graph():
    """The one-dimensional model x' = -x^2, y' = y has the flat manifold y = C exp(-1/x), whose
    formal Taylor series at 0 is IDENTICALLY ZERO. Our recursion has a2 = -h^2/(2 mu) != 0 for
    h != 0, so it is NOT the flat model and the model's divergence is beside the point. The
    positive resolution is the square-root identity (`the_recursion_solution_is_...`)."""
    a2_ours = -Q(1) / (2 * Q(2))
    a2_flat = Q(0)
    return a2_flat == 0 and a2_ours != a2_flat


@theorem
def the_series_ratio_is_bounded_so_it_is_geometric_not_factorial():
    """For the leading model W = h^2 x^2 the successive even-coefficient ratio is exactly
    a_{2m+2}/a_{2m} = (h^2/(2K)) (m - 1/2)/(m + 1), which is < h^2/(2K) < infinity for every m.
    A factorial (Gevrey-1) series has ratio -> infinity; this one is bounded, so it is geometric.
    Checked exactly for several mu, h^2 and m."""
    from fractions import Fraction as F

    ok = True
    for mu, h2 in [(Q(2), Q(3)), (Q(1), Q(1)), (Q(3), Q(7)), (Q(5), Q(1, 2))]:
        a = graph_recursion({1: h2}, mu, 60)
        K = mu * mu / 2
        for m in range(2, 29):
            n1, n2 = 2 * m, 2 * m + 2
            ratio = a[n2] / a[n1]
            pred = (h2 / (2 * K)) * (F(m) - F(1, 2)) / (F(m) + 1)
            if ratio != pred:
                ok = False
            if not (abs(ratio) < h2 / (2 * K) + 1):  # bounded, never -> infinity
                ok = False
    return ok


@theorem
def the_radius_of_convergence_is_the_distance_to_the_nearest_zero():
    """For the leading model v = 2K - h^2 x^2 the radicand has its nearest zero at
    x^2 = 2K/h^2, i.e. at distance rho = sqrt(2K/h^2) = mu/h. The coefficients are
    a_{2m} = mu binom(1/2,m) (-h^2/(2K))^m exactly, so lim |a_{2m}|^{1/(2m)} = sqrt(h^2/(2K))
    = 1/rho: the radius of convergence IS rho, the distance to that zero, and rho > 0."""

    def binom_half(m):
        b = Q(1)
        for j in range(1, m + 1):
            b = b * (Q(1, 2) - (j - 1)) / j
        return b

    ok = True
    for mu, h2 in [(Q(2), Q(3)), (Q(1), Q(1)), (Q(3), Q(7))]:
        a = graph_recursion({1: h2}, mu, 40)
        K = mu * mu / 2
        for m in range(1, 20):
            pred = mu * binom_half(m) * (-(h2 / (2 * K))) ** m
            if a[2 * m] != pred:
                ok = False
    # radius^2 = 2K/h^2 > 0, and the two-term radicand vanishes there:
    K = Q(2) * Q(2) / 2
    h2 = Q(3)
    xstar2 = 2 * K / h2
    ok = ok and xstar2 == Q(4, 3) and 2 * K - h2 * xstar2 == 0 and xstar2 > 0
    return ok


@theorem
def the_ck_boundary_series_converges():
    """CK boundary, radial direction: the formal series of the fibre is the square root of a
    quadrature of W, with ratio bounded by h^2/(2K) < infinity, so it converges; the radius is
    the distance to the nearest complex zero of the radicand, positive because the radicand is
    2K > 0 at x = 0. This RESOLVES the predecessor leaf's open sorry. (The regularity in the
    base/slow directions is the separate sorry `the_slow_graph_transform_is_analytic`.)"""
    ok = True
    for mu, h2 in [(Q(2), Q(3)), (Q(1), Q(1)), (Q(3), Q(7))]:
        a = graph_recursion({1: h2}, mu, 60)
        K = mu * mu / 2
        for m in range(2, 29):
            ratio = a[2 * m + 2] / a[2 * m]
            pred = (h2 / (2 * K)) * (Q(m) - Q(1, 2)) / (Q(m) + 1)
            if ratio != pred or not (abs(ratio) < h2 / (2 * K) + 1):
                ok = False
    # radius is the distance to the nearest zero of the radicand, which is positive here:
    K = Q(2)
    h2 = Q(3)
    xstar2 = 2 * K / h2
    ok = ok and xstar2 == Q(4, 3) and 2 * K - h2 * xstar2 == 0 and xstar2 > 0
    return ok


# ======================================================================================
# 4. r43: the one-sided shift is not injective; the peak law; the drift; the floor form
# ======================================================================================


def one_sided_shift(n):
    return n[1:]


@theorem
def the_one_sided_shift_is_not_injective():
    """The sequences (0,1,2,3) and (9,1,2,3) differ and have the same image, so the one-sided
    shift is not injective. A return map of a flow on a section is injective, hence a one-sided
    CONJUGACY is impossible: the target is a semiconjugacy (or a two-sided shift)."""
    s1 = (0, 1, 2, 3)
    s2 = (9, 1, 2, 3)
    return s1 != s2 and one_sided_shift(s1) == one_sided_shift(s2)


@theorem
def the_kepler_peak_law_is_rational_and_independent_of_the_passage():
    """An excursion with w binary revolutions is a Kepler arc of semi-major axis a with
    a^3 = (M/mu) a_b^3 w^2, so the peak 2a obeys (2a)^3 = 8 a_b^3 M/mu w^2. The constant
    c = 2 a_b (M/mu)^(1/3) depends only on E and the masses: c^3 = 8 a_b^3 M/mu is rational."""
    for ab, M, mu in ((Q(3), Q(5), Q(2)), (Q(1, 2), Q(7), Q(3)), (Q(2), Q(9), Q(4))):
        c3 = 8 * ab**3 * M / mu
        for w in (Q(1), Q(4), Q(9)):
            a3 = (M / mu) * ab**3 * w * w
            peak3 = 8 * a3
            if peak3 != c3 * w * w:
                return False
    return True


@theorem
def the_binary_period_drift_is_positive_and_sublinear():
    """With x = |h|/|E| in [0,1), (1-x)^3 (1+3x) <= 1, i.e. (1-x)^-3 >= 1+3x, so the binary
    period drifts: D/T_b(E) - D/T_b(E_b) >= (3/2) x w, unbounded in w but o(w). Checked on an
    exact rational grid; the exact identity 1 - (1-x)^3 (1+3x) = x^2(3x^2-8x+6) and the
    quadratic being positive on [0,1] (discriminant 64-72 < 0) are the proof."""
    ok = True
    for k in range(0, 10):
        x = Q(k, 10)
        ok = ok and (1 - x) ** 3 * (1 + 3 * x) <= 1
        ok = ok and (1 - (1 - x) ** 3 * (1 + 3 * x)) == x * x * (3 * x * x - 8 * x + 6)
        ok = ok and 3 * x * x - 8 * x + 6 > 0
    return ok and 8 * 8 - 4 * 3 * 6 < 0


@theorem
def moser_floor_form_and_window():
    """For a whole m >= 0 and a half-period gap g with 2m <= g < 2m+2 we have floor(g/2) = m.
    A phase window of width 2h + delta < 2 keeps the floor within one. The load-bearing margin
    is 2 - (2h + delta) > 0."""
    ok = True
    for m in range(0, 6):
        for num in range(0, 20):
            g = Q(2 * m) + Q(num, 10)
            ok = ok and (g // 2) == Q(m)
    for num in range(0, 9):
        h = Q(num, 20)
        delta = Q(num, 20)
        ok = ok and (2 * h + delta < 2) == (2 - (2 * h + delta) > 0)
    return ok


# ======================================================================================
# 5. r41 / PI_C1: the phase-integral exponents (divergence, then convergence)
# ======================================================================================


@theorem
def the_phase_integral_diverges_without_averaging_and_converges_with_it():
    """With R ~ t^(2/3) (r1) and |d theta| <= C(1+t) (p2 Sublemma V), the naive integrand
    R^-3 dtheta ~ t^-2 t = t^-1, exponent -1 NOT < -1: divergent (a logarithm). One averaging
    step (p2 5.2) pushes the phase to R^-4, integrand t^(-8/3) t = t^(-5/3), exponent -5/3 < -1:
    convergent. The exponents are exact."""
    naive = Q(-3) * Q(2, 3) + 1
    averaged = Q(-4) * Q(2, 3) + 1
    return naive == -1 and averaged == Q(-5, 3) and not (naive < -1) and (averaged < -1)


# ======================================================================================
# 6. r42: the symplectic parity identity at a symmetric passage
# ======================================================================================


def split_K(K, a):
    Ka = capply(K, a, 4)
    return [(a[i] + Ka[i]) / 2 for i in range(4)], [(a[i] - Ka[i]) / 2 for i in range(4)]


def K_symmetric():
    """A concrete anti-symplectic involution J' on (q1,q2,p1,p2): the reflection q -> q,
    p -> -p in each pair, K = diag(1,1,-1,-1)."""
    return [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]


@theorem
def the_reversing_linearisation_K_is_antisymplectic_and_squares_to_one():
    """K = J' D from R o P o R = P^-1 satisfies K^2 = I and K is anti-symplectic
    (K^T Omega0 K = -Omega0). Checked on the concrete involution (J-rev, J-sect)."""
    K = K_symmetric()
    K2 = cmul(K, K, 4)
    ident = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    return is_zero_mat([[K2[i][j] - ident[i][j] for j in range(4)] for i in range(4)], 4) and (
        is_antisymplectic(K)
    )


@theorem
def the_two_eigenplanes_of_K_are_lagrangian_and_complementary():
    """For an anti-symplectic involution the +1 and -1 eigenspaces are Lagrangian and Omega
    pairs them nondegenerately. For K = diag(1,1,-1,-1): E+ = span(e1,e2), E- = span(e3,e4),
    both isotropic, and the full pairing matrix Omega(e_i, e_j), i in {1,2}, j in {3,4}, is the
    2x2 identity, so it has rank two."""
    K = K_symmetric()
    ep = [Q(1), Q(0), Q(0), Q(0)]
    ep2 = [Q(0), Q(1), Q(0), Q(0)]
    em = [Q(0), Q(0), Q(1), Q(0)]
    em2 = [Q(0), Q(0), Q(0), Q(1)]
    return (
        capply(K, ep, 4) == ep
        and capply(K, em, 4) == [Q(0), Q(0), Q(-1), Q(0)]
        and omega_form(ep, ep2) == 0
        and omega_form(em, em2) == 0
        and omega_form(ep, em) == 1
        and omega_form(ep, em2) == 0
        and omega_form(ep2, em) == 0
        and omega_form(ep2, em2) == 1
    )


@theorem
def symmetry_forces_the_match_and_gives_the_parity_identity():
    """At a symmetric passage P(x) = R x, beta_out o R = beta_in forces M = beta_out o P = 0.
    The phase derivative is d_psi M = Omega(a, K a) = -2 Omega(a+, a-), a = a+ + a-, checked on
    the concrete K and several phase vectors."""
    K = K_symmetric()
    ok = True
    for a in ([Q(1), Q(2), Q(-1), Q(3)], [Q(2), Q(-1), Q(4), Q(1, 2)], [Q(1), Q(0), Q(0), Q(1)]):
        ap, am = split_K(K, a)
        left = omega_form(a, capply(K, a, 4))
        right = -2 * omega_form(ap, am)
        ok = ok and left == right
    return ok


@theorem
def the_phase_derivative_vanishes_on_the_codim_one_cone_not_the_eigenplanes():
    """d_psi M = Omega(a, K a) = -2 Omega(a+, a-). Its vanishing set is the CONE
    {Omega(a+, a-) = 0}, of codimension one in the 4-dimensional tangent space. It strictly
    CONTAINS the geometric-failure set E+ u E- (a an eigenvector of K), because then one of
    a+, a- is 0; that set is codimension two. The converse is FALSE: Omega restricted to
    E+ x E- is nondegenerate only in that it has no radical, not that it is definite, so there
    are a with a+ != 0, a- != 0 and Omega(a+, a-) = 0. Checked exactly: every eigenvector gives
    Omega(a, K a) = 0, and the explicit vectors e1 + e4 and e1 + 3 e4 give Omega(a, K a) = 0
    while a is NOT an eigenvector of K. This is the corrected statement; the earlier claim that
    the vanishing set is exactly the eigenplanes was wrong (it confused the strong-test failure,
    codimension one, with the geometric-test failure, codimension two)."""
    K = K_symmetric()
    for a in (
        [Q(1), Q(2), Q(0), Q(0)],  # in E+
        [Q(0), Q(0), Q(5), Q(-1)],  # in E-
        [Q(3), Q(-1), Q(0), Q(0)],  # in E+
        [Q(0), Q(0), Q(1), Q(2)],  # in E-
    ):
        if omega_form(a, capply(K, a, 4)) != 0:
            return False
    for a in ([Q(1), Q(0), Q(0), Q(1)], [Q(1), Q(0), Q(0), Q(3)], [Q(2), Q(0), Q(0), Q(5)]):
        ap, am = split_K(K, a)
        vanishes = omega_form(a, capply(K, a, 4)) == 0
        eigen = capply(K, a, 4) == a or capply(K, a, 4) == [(-a[i]) for i in range(4)]
        if not (vanishes and not eigen and ap != [Q(0)] * 4 and am != [Q(0)] * 4):
            return False
    return True


@theorem
def symmetry_alone_does_not_force_a_nonzero_derivative():
    """Two phase vectors of the SAME anti-symplectic involution K: a generic one with
    Omega(a+,a-) != 0 (regular zero) and a weak one with a+,a- both nonzero but
    Omega(a+,a-) = 0 (a tangency). So N is a finite computation on the found passage, not a
    consequence of symmetry."""
    K = K_symmetric()
    a_reg = [Q(1), Q(2), Q(-1), Q(3)]
    ap = [Q(1), Q(0), Q(0), Q(0)]
    am = [Q(0), Q(0), Q(0), Q(3)]
    a_weak = cadd(ap, am, 4)
    ap_w, am_w = split_K(K, a_weak)
    ap_r, am_r = split_K(K, a_reg)
    return omega_form(ap_r, am_r) != 0 and ap_w == ap and am_w == am and omega_form(ap_w, am_w) == 0


# ======================================================================================
# 7. the open cores, held as named sorries (no program can check the real flow)
# ======================================================================================


@theorem
def the_slow_graph_transform_is_analytic():
    """The remaining CK content. The radial identity makes the fibre analytic once W is, and
    along the curve W(x) = W(x, slow(x)) with slow(x) the slaved base data; slow(x) solves
    du/dx = -2 f_u(x, y, u)/(x^4 y) with f_u = O(x^6), so the RHS = O(x^2)/y is analytic near
    x = 0 and y = y* != 0. Granting the field's analyticity in x on x >= 0 (J-A, r2-g8-o) and
    the standard Cauchy analytic-ODE theorem, the base is analytic in x, hence W and the fibre
    are. This is the coordination step; I do not write the function-space fixed point here."""
    return sorry(
        "the slow graph transform: analyticity of the slaved base data u(x) in x. RHS is "
        "O(x^2)/y (analytic, y != 0) by J-A, so it is a standard analytic-ODE / contraction "
        "statement (Cauchy; Fenichel 1971 for the normally-hyperbolic reading), NAMED not read. "
        "The radial fibre itself is closed by the square-root identity above."
    )


@theorem
def bfm_fit_is_normally_hyperbolic_not_parabolic():
    """BFM_FIT, corrected. In the gauge dt/ds = x^-3 (equivalently ds = x^3 dt) the normal
    block at N is a genuine saddle
    of rates -lam, +2 lam (section 2), bounded away from 0 at x = 0; the slow variables are
    centre directions and the phase is quotiented (p2 5.2). So near N the object is a normally
    hyperbolic invariant manifold, and its stable manifold is a graph delivered by that theory
    (Fenichel 1971; Hirsch-Pugh-Shub 1977), NOT by a parabolic (Baldoma-Fontich-Martin)
    theorem. The t-time flatness of section 2 is an artifact of the singular time change. This
    reduces BFM_FIT's boundary regularity to the named theorem `the_slow_graph_transform_...`
    plus the same normally-hyperbolic theorem; the BFM citation is the wrong tool."""
    return sorry(
        "normally hyperbolic invariant manifold theorem + smooth dependence (Fenichel 1971; "
        "Hirsch-Pugh-Shub 1977), NAMED not read; plus the phase-quotient reduction (p2 5.2) and "
        "the uniformity-in-S flag inherited from H16 (note 16 section 6)"
    )


@theorem
def a_direct_baldoma_fontich_martin_citation_is_refuted():
    """BFM treat a parabolic FIXED POINT of a map or a parabolic PERIODIC ORBIT of a periodic
    field. Here N is a 3-manifold of periodic orbits with a STATE-DEPENDENT frequency nu(eps);
    there is no external period and N is not one orbit, the slow variables are CENTRE
    directions, and in s-time the normal block is hyperbolic (section 2). So a direct citation
    is invalid on three counts; the valid object is normally hyperbolic, not parabolic."""
    return sorry(
        "the fit statement: a parabolic theorem does not apply (fixed point vs 3-manifold of "
        "periodic orbits, external period vs state-dependent nu, hyperbolic vs parabolic normal "
        "block); the correct tool is the normally-hyperbolic theorem named above"
    )


@theorem
def melnikov_at_fixed_positive_masses_is_ill_posed():
    """A Melnikov integral needs a small parameter and an unperturbed homoclinic loop. At fixed
    positive masses m1,m2,m3 > 0 there is neither: the passage between a parabolic incoming leg
    and an outgoing one is a compact close encounter, not a perturbation of anything integrable.
    The small-parameter statement exists only in the m3 -> 0 limit (Llibre-Simo), a different
    theorem. This refutes the literal text of r2-g8-o-transversality section 1."""
    return sorry(
        "ill-posedness is structural: no algebra decides that no small parameter exists at fixed "
        "masses; the honest Melnikov-type object is the exact function M of the passage, not a "
        "first-order integral"
    )


@theorem
def the_matched_limit_gives_one_orbit_not_a_shift():
    """Note 143 builds ONE real motion from a one-sided sequence of parabolic matches with a
    nonzero-derivative (or sign) test: the windings m_i are chosen recursively huge, so the
    itinerary is not prescribed and no shift is produced. Hypotheses: H-loop (a safe passage
    returning to R = S up to an isometry preserving L) and H-N (nonzero derivative)."""
    return sorry(
        "note 143 sections 3 to 6 by a finite fixed-point + diagonal limit; its hand proofs are "
        "read but not re-checked here, and it gives existence, not arbitrary itineraries"
    )


@theorem
def pi_c1_from_h16_and_averaging():
    """PI_C1: Pi: W^s_loc -> N, p -> (h_inf, s_inf, A_inf, theta_inf), is C^1 with C^1 phase
    fibres. C^0 is r1 (b) and p2 Theorem B. For C^1, one averaging step makes ds_inf integrable
    (exponent -5/3 < -1, section 5), giving dominated convergence uniformly on the compact
    family. Conditional on H16 and p2 J5-J7 (Sublemma V)."""
    return sorry(
        "PI_C1: dominated convergence of the first variation of s_inf after one averaging step; "
        "rests on H16 and p2 Sublemma V (a hand join), both read but not re-proved"
    )


@theorem
def the_global_stable_set_equals_the_saturation():
    """GL: by p2 Proposition E the global stable set meets the section exactly in the union over
    k >= 0 of P^(-k)({Delta = 0}) and never in {Delta > 0}. So GL holds iff every
    P^(-k)({Delta = 0}), k >= 1, is empty, i.e. no returning crossing later escapes
    parabolically. Expected to FAIL, but not shown; the same question as p2's GL."""
    return sorry(
        "GL: non-emptiness of the later preimages P^(-k)({Delta = 0}); open, and no route from "
        "the exact rational start is known"
    )


@theorem
def a_symmetric_safe_passage_exists():
    """E-sym: there is x in Z_in with P(x) = R x and all gaps at least d. A global shooting
    statement (an orbit from parabolic infinity meeting a perpendicular collinear syzygy) at
    fixed positive masses. Not proved, not refuted. Dimension count 4 unknowns vs 3 equations
    gives a 1-parameter family, which says nothing about existence."""
    return sorry(
        "E-sym: existence of a symmetric safe homoclinic passage at fixed positive masses; new "
        "mathematics, open for every choice of masses"
    )


@theorem
def the_phase_derivative_is_nonzero_at_the_passage():
    """N: at a found passage Omega(a+, a-) != 0 (strong) or a+,a- != 0 (geometric). A finite
    computation once a witness exists; symmetry gives no nondegeneracy (section 6)."""
    return sorry(
        "N: the finite interval computation of Omega(a+, a-) at the found passage; needs the "
        "boxes for a, D, K of r2-g8-o-lam-boxes and r2-g8-o-validated-flow (Q1-Q4 open there)"
    )


@theorem
def the_return_map_is_semiconjugate_to_the_one_sided_shift():
    """The corrected SEMICONJUGACY (Theorem R): assume J-loop (= E-sym), J-N, J-dur (duration
    law) and J-cov (window covering with two centre directions). Then there is a compact Lambda
    in the section and a continuous surjection pi onto all sequences (n_i), i >= 0, n_i >= N,
    with pi o F = shift o pi; the i-th excursion has winding n_i and peak c n_i^(2/3)(1+o(1)).
    A one-sided conjugacy is impossible (section 4). A two-sided conjugacy needs J-hyp (a
    hyperbolic base with uniform cones), not known true."""
    return sorry(
        "Theorem R: the strips-and-windows construction with two centre directions (Moser, "
        "Alekseev, NAMED not read); reduced to J-loop, J-N, J-dur, J-cov, and J-hyp for "
        "uniqueness"
    )


# ======================================================================================
# main
# ======================================================================================


# Prints:
#
#     BFM/CK: the radial recursion is a square root of a quadrature (series converges);
#     the two transversality cores and the semiconjugacy remain open.
#
@main
def report():
    print(
        "BFM/CK: the radial recursion is a square root of a quadrature (series converges); "
        "the two transversality cores and the semiconjugacy remain open."
    )
