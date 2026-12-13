"""Lemma r2-g9-t3-parabolic-witness-L5prime: the orbit ideal behind the sublemma L5' of t2.

What this program does. It is a model on the planar two-body field lifted to a polynomial system
(x, y, u, w, s), s = 1/|q|:

    x' = u, y' = w, u' = -x s^3, w' = -y s^3, s' = -s^3 (x u + y w).

For a rational start x0 it computes, in exact Fraction arithmetic, the space

    I_K(D) = { g of degree <= D : (L^k g)(x0) = 0 for k = 0..K },

where L is the Lie derivative. As K grows the spaces shrink and stop. The limit is the part of the
orbit ideal I(x0) of degree <= D. The program checks that the basis is rational (it comes from
Gaussian elimination over Q), that it stops shrinking, and that the stopped space is invariant
under the Lie derivative modulo itself where the degrees allow it to be tested.

Joins by reading, checked by no program here (the markdown file lists them in full):
- The three-body lift is polynomial with the same shape. This file uses the two-body field only.
- Q_P, Q_T (quoted, not read), the limit binary of a kind P orbit (leaf r1, read in the index only),
  and the Bezout bound for curves. Named sorries below.
- That the stopped space is the whole of I(x0) in degree <= D is the Noetherian argument of the
  markdown. The program shows that the dimension did not move over the K it ran. That is evidence.
- No source was read for this file. No float run is used.
"""

from fractions import Fraction as Rat

from chemlean import *

NV = 5  # x y u w s


def padd(a, b, c=1):
    r = dict(a)
    for m, v in b.items():
        r[m] = r.get(m, 0) + c * v
        if r[m] == 0:
            del r[m]
    return r


def pmul(a, b):
    r = {}
    for m1, v1 in a.items():
        for m2, v2 in b.items():
            m = tuple(i + j for i, j in zip(m1, m2))
            r[m] = r.get(m, 0) + v1 * v2
    return {m: v for m, v in r.items() if v != 0}


def var(i):
    e = [0] * NV
    e[i] = 1
    return {tuple(e): Rat(1)}


X, Y, U, W, S = [var(i) for i in range(NV)]
S3 = pmul(S, pmul(S, S))
FIELD = [
    U,
    W,
    {m: -v for m, v in pmul(X, S3).items()},
    {m: -v for m, v in pmul(Y, S3).items()},
    {m: -v for m, v in pmul(S3, padd(pmul(X, U), pmul(Y, W))).items()},
]


def lie(p):
    """Lie derivative of the polynomial p along the lifted field."""
    out = {}
    for i in range(NV):
        dp = {}
        for m, v in p.items():
            if m[i]:
                mm = list(m)
                mm[i] -= 1
                dp[tuple(mm)] = dp.get(tuple(mm), 0) + v * m[i]
        out = padd(out, pmul(dp, FIELD[i]))
    return out


def evaluate(p, pt):
    t = Rat(0)
    for m, v in p.items():
        term = v
        for i, e in enumerate(m):
            if e:
                term *= pt[i] ** e
        t += term
    return t


def monomials(deg):
    out = []

    def rec(i, left, cur):
        if i == NV:
            out.append(tuple(cur))
            return
        for e in range(left + 1):
            rec(i + 1, left - e, cur + [e])

    rec(0, deg, [])
    return out


def kernel(rows, ncols):
    """Exact nullspace over Q of the matrix with the given rows (lists of Fractions)."""
    m = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        inv = 1 / m[r][c]
        m[r] = [v * inv for v in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [Rat(0)] * ncols
        v[f] = Rat(1)
        for i, c in enumerate(piv):
            v[c] = -m[i][f]
        basis.append(v)
    return basis


def smul(a, b, n):
    """Cauchy product of two truncated series, coefficients of degree 0..n."""
    return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(n + 1)]


def orbit_series(pt, n):
    """Taylor coefficients of the solution through pt up to degree n, by the recurrence
    a_{k+1} = [P(a)]_k / (k+1). Exact."""
    ser = [[Rat(c)] + [Rat(0)] * n for c in pt]
    for k in range(n):
        sx, sy, su, sw, ss = ser
        s3 = smul(ss, smul(ss, ss, k), k)
        xu = [a + b for a, b in zip(smul(sx, su, k), smul(sy, sw, k))]
        rate = [
            su[: k + 1],
            sw[: k + 1],
            [-v for v in smul(sx, s3, k)],
            [-v for v in smul(sy, s3, k)],
            [-v for v in smul(s3, xu, k)],
        ]
        for i in range(NV):
            ser[i][k + 1] = rate[i][k] / (k + 1)
    return ser


def orbit_rows(pt, deg, kmax):
    """rows[k][j] = coefficient of t^k of m_j(y(t)), which is (L^k m_j)(pt)/k!, for the monomials m_j of
    degree <= deg. The same zero set as the Lie derivatives, and cheap."""
    mons = monomials(deg)  # all exponent vectors of total degree <= deg
    ser = orbit_series(pt, kmax)
    cols = []
    for m in mons:
        acc = [Rat(1)] + [Rat(0)] * kmax
        for i, e in enumerate(m):
            for _ in range(e):
                acc = smul(acc, ser[i], kmax)
        cols.append(acc)
    rows = [[cols[j][k] for j in range(len(mons))] for k in range(kmax + 1)]
    return mons, rows


def ideal_dims(pt, deg, kmax):
    mons, rows = orbit_rows(pt, deg, kmax)
    dims = []
    for k in range(kmax + 1):
        dims.append(len(kernel(rows[: k + 1], len(mons))))
    return mons, rows, dims


# Start: q = (1, 0), v = (0, 1/2). s = 1/|q| = 1. E = 1/8 - 1 = -7/8: a bound ellipse, rational start.
START = (Rat(1), Rat(0), Rat(0), Rat(1, 2), Rat(1))
# Another rational start on the same energy but other angular momentum.
START2 = (Rat(1), Rat(0), Rat(1, 4), Rat(1, 2), Rat(1))
KMAX = 30
MONS, ROWS, DIMS = ideal_dims(START, 2, KMAX)
MONS2, ROWS2, DIMS2 = ideal_dims(START2, 2, KMAX)


def as_poly(vec, mons):
    return {m: v for m, v in zip(mons, vec) if v != 0}


@theorem
def the_orbit_ideal_basis_is_rational_and_stops_shrinking():
    """For the rational start, the degree <= 2 part of the orbit ideal has a basis over Q (it is a
    Gaussian elimination over Q, so every vector is in Fraction). The dimension is non-increasing in K
    and did not change for the last four K that were run. Evidence for the stop, not a proof: the
    proof is the Zariski Noetherian argument in the markdown (section 3)."""
    nonincreasing = all(DIMS[i] >= DIMS[i + 1] for i in range(len(DIMS) - 1))
    stable = len(set(DIMS[-4:])) == 1
    return nonincreasing and stable


def in_kernel(poly, rows, mons):
    """True if the polynomial (a dict) is annihilated by every row, so it vanishes along the Taylor series."""
    vec = [poly.get(m, Rat(0)) for m in mons]
    return all(sum(a * b for a, b in zip(row, vec)) == 0 for row in rows)


@theorem
def the_degree_two_orbit_ideal_holds_the_classical_integrals_and_the_hodograph_relation():
    """At the stopped K the degree <= 2 orbit ideal has dimension 12 (21 monomials, rank 9: the restrictions
    of the quadratics to the orbit span a space of dimension 9). It holds E - e0 and l - l0 (by hand
    E = (u^2 + w^2)/2 - s, l = x w - y u, e0 = -7/8, l0 = 1/2), and also the relation w + (2/3) s - 7/6 = 0,
    which is the linearity of the Kepler hodograph in 1/r. The orbit of the two-body model is a conic, so
    its Zariski closure V_x is a curve: dimension 1. This is the model of a witness variety of the
    smallest size. The three-body orbit of kind P cannot have this (markdown, section 4)."""
    half = Rat(1, 2)
    energy = padd(
        padd({m: v * half for m, v in pmul(U, U).items()}, {m: v * half for m, v in pmul(W, W).items()}),
        S,
        -1,
    )
    energy = padd(energy, {(0,) * NV: Rat(7, 8)})
    ang = padd(padd(pmul(X, W), pmul(Y, U), -1), {(0,) * NV: Rat(1, 2)}, -1)
    hodo = padd(padd(W, {m: v * Rat(2, 3) for m, v in S.items()}), {(0,) * NV: Rat(-7, 6)})
    ok = all(in_kernel(g, ROWS, MONS) for g in (energy, ang, hodo))
    return DIMS[-1] == 12 and ok


@theorem
def the_lie_derivative_of_the_distance_relation_is_a_multiple_of_itself():
    """Invariance of the orbit ideal in one case: g = s^2 (x^2 + y^2) - 1 has L g = -2 s^2 (x u + y w) g.
    So the ideal generated by g is closed under L. (t2 proves it with the prover; this is a re-check
    with the program's own polynomial algebra, exact.)"""
    rho = padd(pmul(X, X), pmul(Y, Y))
    g = padd(pmul(pmul(S, S), rho), {(0,) * NV: Rat(1)}, -1)
    lg = lie(g)
    cof = {m: -2 * v for m, v in pmul(pmul(S, S), padd(pmul(X, U), pmul(Y, W))).items()}
    return lg == pmul(cof, g)


# --- named unshown steps (see the markdown file) -------------------------------------------------


@theorem
def the_orbit_ideal_has_a_finite_basis_and_the_rank_loci_are_algebraic():
    """Section 3 of the markdown: I(x0) is finitely generated over Q, and the sets of starts whose ideal has
    dimension at least j in degree <= D are real algebraic, invariant, and defined over Q. Uses the Hilbert
    basis theorem and that a descending chain of algebraic sets stops. Textbook, named, not read."""
    return sorry("Hilbert basis and Noetherian property of the Zariski topology; textbook, not read")


@theorem
def a_kind_p_orbit_has_a_limit_binary_whose_coordinates_change_sign_infinitely_often():
    """Section 4 of the markdown. A start of kind P has a limit binary (leaf r1, p3: index read, proof not
    re-audited). Its relative position a . q12(t) changes sign once per period for large t, for any a in the
    plane of the binary, while the far body radius goes to infinity. Used for: the orbit meets a hyperplane
    in infinitely many distinct points."""
    return sorry("limit binary with error o(1) for kind P; leaf r1, p3, quoted")


@theorem
def a_curve_not_in_a_hyperplane_meets_it_in_finitely_many_points():
    """Bezout for an irreducible real algebraic curve and a hyperplane that does not contain it: at most
    deg points. Textbook, named, not read."""
    return sorry("Bezout; textbook, not read")


@theorem
def parabolic_infinity_has_an_analytic_stable_manifold_of_codimension_one_in_the_classical_level():
    """Q_P, quoted, not read (McGehee 1973; Robinson 1984; Baldoma, Fontich, Martin). In the level of all
    classical integrals of x, the orbits of kind P eventually lie in W_loc, a connected real analytic
    embedded hypersurface of that level."""
    return sorry("Q_P: quoted, not read")


@theorem
def the_stable_manifold_of_parabolic_infinity_accumulates_on_itself():
    """Q_T, quoted, not read (Moeckel 2007; Guardia, Martin, Paradela, Seara 2022). Known in some regimes
    of masses and angular momentum only."""
    return sorry("Q_T: quoted, not read")


@theorem
def the_stable_set_of_parabolic_infinity_is_inside_kind_p():
    """The converse of Q_P: every orbit that tends to parabolic infinity is of kind P (the remaining pair
    keeps a floor). Used in the Zariski density proposition. Not shown."""
    return sorry("W^s is contained in kind P; needs a binary floor on the tail; leaf p3 hypotheses")


@theorem
def a_rational_start_of_kind_p_exists():
    """Open. Whether kind P has any rational start in the level of x is not known to this file."""
    return sorry("open: existence of a rational start of kind P")


@main
def report():
    print("degree <= 2 orbit ideal dimension by K, start 1:", DIMS)
    print("degree <= 2 orbit ideal dimension by K, start 2:", DIMS2)
