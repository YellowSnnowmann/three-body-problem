"""Checks for h4-k6-herman-read-9-3-9-6-c1 (see the markdown beside it).

What this program checks: the scalar algebra of Herman, Asterisque 144, VII.8.2-9.7, re-derived by
hand from
the printed proofs read as page images. Concretely:

  * the Fourier multiplier identity of 8.2, |1 - lambda e^{2 i pi n alpha}|^2 =
    (1+lambda)^2 sin^2 + (1-lambda)^2 cos^2 given sin^2 + cos^2 = 1, and the lower bound
    >= (1 + lambda_-)^2 sin^2 for lambda >= lambda_- >= 0 (the small-divisor bound);
  * the two skeletons of the small-divisor estimate S3 (the source's own two cases on book p.151);
  * the two-sided bound 1/b0 <= A <= b0 for every lambda of 9.2/9.3, and A = 1 at lambda = 1;
  * the assembly of the factor b0^2 (1 + l0 b0^3 (l0 b0 - 1)) of formula (14) from the general-
  lambda bounds
    (10), (11); and of b0^2 (1 + b0 l0 (b0 l0 - 1)) of (15) from the lambda = 1 bounds (12), (13);
    and the
    raw bound (10) |mu0| <= l0 b0^2 (l0 b0 - 1) p0;
  * the bracket Q of (9), Q = ||D Log b|| (b0(b0-1)/(2 pi) + 1/(2 sqrt 3)) + 1;
  * the b0 <= e^{z/s} constant identity 1/(2 sqrt 3) . 1/(8 pi r) = 1/(16 pi sqrt 3 r) of 9.4;
  * the assembly of d(a) and of (16) from (19), (21) and ||Da||_C0 <= 1/(2 sqrt 3) ||D^2 a||; the
  alternative
    d~(a) of remark 9.7 from (20); the (21) chain of (20); and the sharp skeleton of the (20)/(S2b)
    constant
    1/2.

It does NOT machine-check the analysis: only the two foundational facts listed as sorries at the end
(Parseval
/ completeness of the Fourier basis, and Morrey/Rellich compactness). Everything Herman-specific
that an
earlier version of this leaf read as a join - including the normalisation of the printed line (19),
the
previous join J19 - is a hand proof in the markdown, resting only on those two facts together with
Cauchy-Schwarz and zeta(2) = pi^2/6. The 1-D Sobolev/Poincare constants (S2) and the small-divisor
estimate
(S3), previously two of the four sorries, are now proved in the markdown; their inequality skeletons
are
checked here.

Joins by reading, which no program here checks:
  P  The printed statements of 8.2/8.3, 8.4, 9.2, 9.3 (1)/(2), 9.4 (14)/(15), 9.6 (16)-(21), 9.7,
  read as
     page images of the numdam scan AST_1986__144__1_0.pdf (book pp. 150-162 = PDF pp. 151-163). All
     are
     re-derived in the markdown, including the one use of 9.3 (2) at l = 1 in the printed line (19).
  F  The Markoff constant gamma = (3 - sqrt 5)/2 of alpha = (sqrt 5 - 1)/2 and the table values of
  11.11, from
     the sibling leaves r3-k6-herman-constants-rewrite and h4-k6-herman-lambda-free-existence, not
     re-derived.
"""

from chemlean import *

# ------------------------------------------------------------------------------------------------
# 8.2, 8.3: the Fourier multiplier identity and the small-divisor lower bound.
# ------------------------------------------------------------------------------------------------


@theorem
def fourier_multiplier_identity():
    """8.2: with s = sin(pi n alpha), c = cos(pi n alpha) (so s^2 + c^2 = 1),
    |1 - lambda e^{2 i pi n alpha}|^2 = (1 + lambda)^2 s^2 + (1 - lambda)^2 c^2."""
    lam, s, c = unknown("lam"), unknown("s"), unknown("c")
    with given(s**2 + c**2 == 1, example=[lam == 2, s == 0, c == 1]):
        return show(
            (1 + lam) ** 2 * s**2 + (1 - lam) ** 2 * c**2 == 1 + lam**2 - 2 * lam * (c**2 - s**2)
        )


@theorem
def multiplier_lower_bound():
    """8.2: given lambda >= lambda_- >= 0 and s^2 + c^2 = 1, the squared multiplier is at least
    (1 + lambda_-)^2 s^2, because the second term is non-negative and (1 + lambda) >= (1 +
    lambda_-)."""
    lam, lm, s, c = unknown("lam"), unknown("lm"), unknown("s"), unknown("c")
    with given(lam >= lm, lm >= 0, s**2 + c**2 == 1, example=[lam == 2, lm == 1, s == 0, c == 1]):
        return show((1 + lam) ** 2 * s**2 + (1 - lam) ** 2 * c**2 >= (1 + lm) ** 2 * s**2)


# ------------------------------------------------------------------------------------------------
# S3, the small-divisor estimate sin(pi ||n alpha||) >= 2 r gamma / |n|, by the source's two cases
# (book p.151).
# Case 1: ||n alpha|| <= ||alpha||, so s = 2 t g(t) >= 2 t r with g decreasing and r = g(||alpha||).
# Case 2: ||n alpha|| >= ||alpha||, so s >= sin(pi ||alpha||) = 2 ||alpha|| r >= 2 gamma r.
# Both use ||n alpha|| >= gamma/|n| (case 1) resp. ||alpha|| >= gamma (case 2), and n >= 1.
# ------------------------------------------------------------------------------------------------


@theorem
def small_divisor_case_short():
    """S3, case ||n alpha|| <= ||alpha||: with t = ||n alpha|| >= gamma/n, s = sin(pi||n alpha||) >=
    2 t r
    (from t -> sin(pi t)/(2t) decreasing), and n >= 1, one gets n s >= 2 r gamma."""
    n, g, r, t, s = (unknown(c) for c in ("n", "g", "r", "t", "s"))
    with given(
        n >= 1,
        g > 0,
        r > 0,
        t >= 0,
        s >= 0,
        s >= 2 * t * r,
        n * t >= g,
        example=[n == 1, g == 1, r == 1, t == 1, s == 2],
    ):
        return show(n * s >= 2 * r * g)


@theorem
def small_divisor_case_long():
    """S3, case ||n alpha|| >= ||alpha||: with al = ||alpha|| >= gamma, s >= sin(pi||alpha||) = 2 al
    r >= 2 gamma r
    (sin(pi .) increasing on [0,1/2]), and n >= 1, one gets n s >= 2 r gamma."""
    n, g, r, al, sa, s = (unknown(c) for c in ("n", "g", "r", "al", "sa", "s"))
    with given(
        n >= 1,
        g > 0,
        r > 0,
        al >= g,
        al >= 0,
        sa >= 0,
        sa >= 2 * al * r,
        s >= sa,
        example=[n == 1, g == 1, r == 1, al == 1, sa == 2, s == 2],
    ):
        return show(n * s >= 2 * r * g)


# ------------------------------------------------------------------------------------------------
# 9.2, 9.3: the two-sided bound on A, and the lambda = 1 case A = 1.
# ------------------------------------------------------------------------------------------------


@theorem
def A_range_from_max_principle():
    """9.2 (max principle) + 8.4: the maximum principle gives min b <= A <= max b for A = (1 -
    lambda)
    L_{alpha,lambda}^{-1}(b); with 1/b0 <= min b and max b <= b0 this is 1/b0 <= A <= b0, for every
    lambda >= 0, lambda != 1. At lambda = 1 one has A = 1, which lies in [1/b0, b0] since b0 >=
    1."""
    b0, mn, mx, A = (unknown(c) for c in ("b0", "mn", "mx", "A"))
    with given(
        b0 >= 1,
        mn > 0,
        mn <= A,
        mx >= A,
        mx <= b0,
        mn * b0 >= 1,
        example=[b0 == 2, mn == 1, mx == 2, A == 1],
    ):
        return show(A * b0 >= 1) and show(b0 >= A)


@theorem
def lambda_one_is_admissible_for_A():
    """8.4/9.3: A = 1 in the case lambda = 1, and A in [1/b0, b0] in every case. For b0 >= 1 the
    value
    A = 1 satisfies both ends of the interval, so the lambda = 1 case is not excluded: it is a case
    of the
    general bound (10), (11) as well as the sharper (12), (13)."""
    b = unknown("b")
    with given(b >= 1, example=[b == 2]):
        return show(1 * b >= 1) and show(b >= 1)


# ------------------------------------------------------------------------------------------------
# 9.3 (10), (11) and (12), (13): the two families of bounds on mu0 and psi.
# ------------------------------------------------------------------------------------------------


@theorem
def mu0_bound_general_lambda_gives_the_14_factor():
    """9.3 (10), (11): with p0 = ||phi0||_L2, m = |mu0|, the general-lambda bounds
    m <= l0 b0^2 (l0 b0 - 1) p0 and ||psi|| <= b0 (p0 + m b0) give ||psi|| <= b0 p0 (1 + l0 b0^3 (l0
    b0 - 1)).
    The A in [1/b0, b0] of 9.2 enters through A >= 1/b0 in the denominator of mu0 and through
    A <= b0 in the inner factor of (11); both hold for every lambda, A = 1 included."""
    b, lam, p0, m, psi = (unknown(c) for c in ("b", "lam", "p0", "m", "psi"))
    with given(
        b >= 1,
        lam >= 1,
        p0 >= 0,
        m >= 0,
        psi >= 0,
        m <= lam * b**2 * (lam * b - 1) * p0,
        psi <= b * (p0 + m * b),
        example=[b == 2, lam == 2, p0 == 1, m == 0, psi == 0],
    ):
        return show(psi <= b * p0 * (1 + lam * b**3 * (lam * b - 1)))


@theorem
def mu0_bound_lambda_one_gives_the_15_factor():
    """9.3 (12), (13): in the case lambda = 1 (so A = 1), m <= l0 b0 (l0 b0 - 1) p0 and
    ||psi|| <= b0 (p0 + m) give ||psi|| <= b0 p0 (1 + l0 b0 (l0 b0 - 1)). One b0 is missing from
    each
    of (10), (11), so the factor is the sharper one of formula (15)."""
    b, lam, p0, m, psi = (unknown(c) for c in ("b", "lam", "p0", "m", "psi"))
    with given(
        b >= 1,
        lam >= 1,
        p0 >= 0,
        m >= 0,
        psi >= 0,
        m <= lam * b * (lam * b - 1) * p0,
        psi <= b * (p0 + m),
        example=[b == 2, lam == 2, p0 == 1, m == 0, psi == 0],
    ):
        return show(psi <= b * p0 * (1 + lam * b * (lam * b - 1)))


@theorem
def mu0_bound_from_the_normalisation():
    """9.3 (10): mu0 = -int(phi0 (1 - l/b)) / int(A l/b) with int(A l/b) >= 1/(l0 b0^2) and
    |int((1 - l/b) phi0)| <= (l0 b0 - 1) p0, so |mu0| <= l0 b0^2 (l0 b0 - 1) p0. This is the raw
    bound (10), before it is combined with (11) in the theorem above. c = int(A l/b), n =
    |int(...)|."""
    L, b0, p0, n, c, m = (unknown(x) for x in ("L", "b0", "p0", "n", "c", "m"))
    with (
        given(c > 0),
        given(
            L >= 1,
            b0 >= 1,
            p0 >= 0,
            n >= 0,
            m == n / c,
            c * L * b0**2 >= 1,
            n <= (L * b0 - 1) * p0,
            example=[L == 2, b0 == 2, p0 == 1, n == 0, c == 1, m == 0],
        ),
    ):
        return show(m <= L * b0**2 * (L * b0 - 1) * p0)


@theorem
def the_lambda_one_bounds_are_sharper_than_the_general_ones():
    """9.3: (12) is (10) with one factor b0 removed, and (13) is (11) with b0 removed, since b0 >=
    1.
    So the lambda = 1 value of C1 (formula (15)) is at most the general value (formula (14)) in the
    two factors that come from (10), (11)."""
    b, lam, p0 = (unknown(c) for c in ("b", "lam", "p0"))
    with given(b >= 1, lam >= 1, p0 >= 0, example=[b == 2, lam == 2, p0 == 1]):
        return show(lam * b * (lam * b - 1) * p0 <= lam * b**2 * (lam * b - 1) * p0)


# ------------------------------------------------------------------------------------------------
# 9.3 (9): the bracket Q.
# ------------------------------------------------------------------------------------------------


@theorem
def bracket_9():
    """9.3 (9): from ||b DLogb (n+v0)|| <= b0 DL (nc+va), nc <= w N, va <= b0(b0-1) q N, ||b Dn|| <=
    b0 N,
    the bracket Q = DL (b0(b0-1) q + w) + 1 gives ||D(nb+v0b)|| <= Q b0 N. q = 1/(2 pi), w = 1/(2
    sqrt 3)."""
    b0, DL, N, w, nc, va, u, q = (unknown(c) for c in ("b0", "DL", "N", "w", "nc", "va", "u", "q"))
    with given(
        b0 >= 1,
        DL >= 0,
        N >= 0,
        w >= 0,
        nc >= 0,
        va >= 0,
        u >= 0,
        q > 0,
        u <= b0 * DL * (nc + va),
        nc <= w * N,
        va <= b0 * (b0 - 1) * q * N,
        example=[b0 == 2, DL == 1, N == 1, w == 1, nc == 0, va == 0, u == 0, q == 1],
    ):
        return show(u + b0 * N <= b0 * (DL * (b0 * (b0 - 1) * q + w) + 1) * N)


# ------------------------------------------------------------------------------------------------
# 9.4, (14) and (15): the assembly of C1 from (8), (9) and the bounds above.
# ------------------------------------------------------------------------------------------------


@theorem
def c1_14_assembly():
    """9.4 (14): (8) gives p0 <= Q b0 N / (4 pi (1 + a_-) r gamma) with Q the bracket of (14) and
    N = ||Dn||_L2; (9) is the step that supplies the b0 inside Q b0 N. With the factor of (10),
    (11),
    ||psi|| <= b0 p0 (1 + l0 b0^3 (l0 b0 - 1)), one gets
    ||psi|| <= [b0^2 (1 + l0 b0^3 (l0 b0 - 1)) Q / (4 pi (1 + a_-) r)] gamma^-1 N, i.e. (14).
    P = 4 pi (1 + a_-) r gamma > 0 is kept free (pi is not exact in the checker); the inequality is
    written without division by multiplying through by P."""
    b, lam, p0, psi, Q, N, P = (unknown(c) for c in ("b", "lam", "p0", "psi", "Q", "N", "P"))
    with given(
        b >= 1,
        lam >= 1,
        p0 >= 0,
        psi >= 0,
        Q >= 0,
        N >= 0,
        P > 0,
        psi <= b * p0 * (1 + lam * b**3 * (lam * b - 1)),
        p0 * P <= Q * b * N,
        example=[b == 2, lam == 2, p0 == 0, psi == 0, Q == 1, N == 0, P == 1],
    ):
        return show(psi * P <= b**2 * (1 + lam * b**3 * (lam * b - 1)) * Q * N)


@theorem
def c1_15_assembly():
    """9.4 (15): 8.3 gives p0 <= Q b0 N / (8 pi r gamma) in the case lambda = 1; with the factor of
    (12), (13), ||psi|| <= b0 p0 (1 + l0 b0 (l0 b0 - 1)), one gets
    ||psi|| <= [b0^2 (1 + b0 l0 (b0 l0 - 1)) Q / (8 pi r)] gamma^-1 N, i.e. (15). P = 8 pi r gamma >
    0
    is kept free, as in (14)."""
    b, lam, p0, psi, Q, N, P = (unknown(c) for c in ("b", "lam", "p0", "psi", "Q", "N", "P"))
    with given(
        b >= 1,
        lam >= 1,
        p0 >= 0,
        psi >= 0,
        Q >= 0,
        N >= 0,
        P > 0,
        psi <= b * p0 * (1 + lam * b * (lam * b - 1)),
        p0 * P <= Q * b * N,
        example=[b == 2, lam == 2, p0 == 0, psi == 0, Q == 1, N == 0, P == 1],
    ):
        return show(psi * P <= b**2 * (1 + lam * b * (lam * b - 1)) * Q * N)


@theorem
def front_constant_of_15_is_that_of_14_at_a_minus_one():
    """9.4: the front constants are 1/(4 pi (1 + a_-) r) in (14) and 1/(8 pi r) in (15). Write
    P = 4 pi r > 0 (kept free, since pi is not exact in the checker). The two agree exactly at a_- =
    1,
    which is the value of the 8.2 constant 1/(4 pi (1 + lambda_-) r gamma) at lambda = 1 (8.3). So
    (15)
    is the lambda = 1 specialization of (14)."""
    P = unknown("P")
    with given(P > 0, example=[P == 1]):
        return show(1 / (P * (1 + 1)) == 1 / (2 * P))


@theorem
def the_15_front_constant_is_at_most_the_14_front_constant_when_a_minus_is_at_most_one():
    """9.4: in the regime a_- <= 1 the denominator of (14), 4 pi (1 + a_-) r, is at most that of
    (15),
    8 pi r = 2 (4 pi r). With P = 4 pi r > 0 free, P (1 + a_-) <= 2 P is a_- <= 1. This is the only
    place
    a_- <= 1 is used; it is not used anywhere in the lambda-freeness of (14)."""
    a, P = unknown("a"), unknown("P")
    with given(a > 0, a <= 1, P > 0, example=[a == 1, P == 1]):
        return show(P * (1 + a) <= 2 * P)


@theorem
def b0_exponential_identity():
    """9.4 (after (14)): b0 <= e^{z/s} with z = (1/gamma) ||D^2 Log a||_L2 and s = 16 pi sqrt 3 r,
    from ||Log b||_C0 <= 1/(2 sqrt 3) ||D Log b||_L2 <= (1/(2 sqrt 3)) (1/(8 pi r)) z. Write
    a0 = 2 sqrt 3, b0c = 8 pi r, u = a0 b0c; then (1/a0)(1/b0c) z = (1/u) z, and s = u."""
    a0, b0c, u, z = unknown("a0"), unknown("b0c"), unknown("u"), unknown("z")
    with (
        given(a0 > 0, b0c > 0),
        given(u == a0 * b0c, z >= 0, example=[a0 == 1, b0c == 1, u == 1, z == 1]),
    ):
        return show((1 / a0) * (1 / b0c) * z == (1 / u) * z)


# ------------------------------------------------------------------------------------------------
# 9.6: d(a), the inequality (16), remark 9.7, and the sharp skeleton of the (20) / S2b constant 1/2.
# ------------------------------------------------------------------------------------------------


@theorem
def d_of_a_assembly_of_9_6():
    """9.6 (19), (21): with X = ||D psi||_L2, M = C1 gamma^-1 ||D^2 eta||_L2, C = C1 gamma^-1,
    S = ||D^2 a||_L2, the inequality (19) reads
    X <= M + C S ||psi||_C0 + ||Da||_C0 X; (21) gives ||psi||_C0 <= ((l0 - 1)/2 + w) X with
    w = 1/(2 sqrt 3), and ||Da||_C0 <= w S. So X <= M + C S ((l0 - 1)/2 + w) X + C S w X, i.e.
    X (1 - d) <= M with d = ((l0 - 1)/2 + 2 w) C S = ((l0 - 1)/2 + 1/sqrt 3) C1 gamma^-1 S, the d(a)
    of 9.6. w is kept free (w > 0); the identity 2 w = 1/sqrt 3 is the arithmetic of the two
    terms."""
    X, M, C, S, lam, w = (unknown(c) for c in ("X", "M", "C", "S", "lam", "w"))
    with given(
        X >= 0,
        M >= 0,
        C >= 0,
        S >= 0,
        lam >= 1,
        w > 0,
        M + C * S * ((lam - 1) / 2 + w) * X + C * S * w * X >= X,
        example=[X == 0, M == 1, C == 1, S == 1, lam == 2, w == 1],
    ):
        return show(X * (1 - ((lam - 1) / 2 + 2 * w) * C * S) <= M)


@theorem
def remark_9_7_d_tilde_assembly():
    """9.7: using (20), ||psi||_C0 <= (1/2) ||D psi||_L2, in place of (21) in (19) gives
    d~(a) = (1/2 + w) C1 gamma^-1 S with w = 1/(2 sqrt 3), i.e. (1/2 + 1/(2 sqrt 3)) C1 gamma^-1
    ||D^2 a||_L2."""
    X, M, C, S, w = (unknown(c) for c in ("X", "M", "C", "S", "w"))
    with given(
        X >= 0,
        M >= 0,
        C >= 0,
        S >= 0,
        w > 0,
        M + C * S * exact("1/2") * X + C * S * w * X >= X,
        example=[X == 0, M == 1, C == 1, S == 1, w == 1],
    ):
        return show(X * (1 - (exact("1/2") + w) * C * S) <= M)


@theorem
def divide_out_gives_16():
    """9.6 (16): from X (1 - d) <= M with d < 1, X <= M / (1 - d), which is (16) with X = ||D
    psi||_L2,
    M = C1(a) gamma^-1 ||D^2 eta||_L2 and d = d(a)."""
    X, M, d = (unknown(c) for c in ("X", "M", "d"))
    with given(
        X >= 0, M >= 0, d >= 0, d < 1, X * (1 - d) <= M, example=[X == 0, M == 1, d == exact("1/2")]
    ):
        return show(M / (1 - d) >= X)


@theorem
def poincare_20_to_21():
    """9.6 (21): with X = ||psi||_C0, D = ||D psi||_L2, Z = |int psi d theta|, the three inputs
    Z <= (l-1) X (from int psi d sigma = 0 and |1 - l| <= l0 - 1), X <= (1/2) D (the sharp Poincare
    (20)), and X <= Z + w D (the mean-zero Poincare for psi - int psi d theta, w = 1/(2 sqrt 3))
    give X <= ((l-1)/2 + w) D. l = l0 >= 1, w > 0 free."""
    X, D, Z, lam, w = (unknown(c) for c in ("X", "D", "Z", "lam", "w"))
    with given(
        X >= 0,
        D >= 0,
        Z >= 0,
        lam >= 1,
        w > 0,
        (lam - 1) * X >= Z,
        exact("1/2") * D >= X,
        Z + w * D >= X,
        example=[X == 0, D == 1, Z == 0, lam == 1, w == 1],
    ):
        return show(((lam - 1) * exact("1/2") + w) * D >= X)


@theorem
def curves_vanishing_somewhere_poincare_constant():
    """S2(b) / 9.6 (20): a periodic f that vanishes at some theta_0 vanishes at both ends of the
    period
    [theta_0, theta_0 + 1]; at a maximum theta_m the two one-sided Cauchy-Schwarz bounds give
    h^2 <= u^2 s(1-s) with s = theta_m - theta_0 in [0,1], h = ||f||_C0, u = ||Df||_L2. Since
    s(1-s) <= 1/4 (i.e. 4 s (1-s) <= 1), one gets 4 h^2 <= u^2, i.e. h <= u/2: the sharp constant
    1/2
    of (20), attained by the tent of height 1/2."""
    u, h, s = (unknown(c) for c in ("u", "h", "s"))
    with given(
        u >= 0,
        h >= 0,
        s >= 0,
        s <= 1,
        h**2 <= u**2 * (s * (1 - s)),
        4 * (s * (1 - s)) <= 1,
        example=[u == 1, h == 0, s == 0],
    ):
        return show(h <= u / 2)


# ------------------------------------------------------------------------------------------------
# The sorries: the two foundational analysis facts the hand proofs rest on. Both are textbook and
# are not
# specific to Herman. S2 (the 1-D Sobolev/Poincare constants) and S3 (the small-divisor estimate)
# are now
# hand proofs in the markdown, with their skeletons checked above.
# ------------------------------------------------------------------------------------------------


@theorem
def fourier_parseval_and_completeness():
    """The trigonometric system e^{2 i pi n theta}, n in Z, is an orthonormal basis of L^2(T^1):
    Parseval, and the coefficientwise action of a Fourier multiplier. Standard (Bessel/Parseval);
    quoted. Used in the hand proofs of 8.2, 9.3 and of the constants S2(a), S2(c)."""
    return sorry(
        "standard Fourier analysis: Parseval and completeness of e^{2 i pi n theta} in L^2(T)"
    )


@theorem
def rellich_compactness():
    """The compactness used in the density passage of 9.6: bounded sets in W^{1,2}(T^1) are
    precompact in C^0(T^1) (Morrey/Rellich, via Arzela-Ascoli and the Holder-1/2 bound) and
    weakly sequentially precompact in W^{1,2}(T^1). Strong W^{2,2} convergence also implies
    uniform convergence. Standard; quoted."""
    return sorry(
        "standard compactness: Rellich in C^0(T) and weak sequential compactness in W^{1,2}(T)"
    )
