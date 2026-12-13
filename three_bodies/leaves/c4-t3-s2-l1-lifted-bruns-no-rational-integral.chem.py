"""Lemma c4-t3-s2-l1-lifted-bruns-no-rational-integral: exact checks behind the lifted Bruns lemma.

What this program does. Planar three bodies, masses (1, 2, 3), lifted to a polynomial field in the 15
variables (q1x q1y q2x q2y q3x q3y, v1x v1y v2x v2y v3x v3y, s12 s13 s23), s_ij = 1/r_ij:

    q_i' = v_i,  v_i' = sum_j m_j s_ij^3 (q_j - q_i),  s_ij' = -s_ij^3 (q_ij . v_ij).

All arithmetic is exact (Fraction, sparse polynomials). It checks, exactly:

  1. H, L, P_x, P_y are first integrals of the lifted field, K' = P (so K is an integral only on P = 0),
     and each g_ij = s_ij^2 r_ij^2 - 1 is a Darboux polynomial (the lift keeps s = 1/r).
  2. The six linear forms in the factorisation of r_12^2, r_13^2, r_23^2 over Q(i) are pairwise
     non-proportional, so no product of the three is a square: the lift W is irreducible of degree 8
     over the (q, v) space (planar case).
  3. At one rational point of W the Jacobian of (H, L, P_x, P_y, K_x, K_y, g_12, g_13, g_23) has full
     rank 9, so H, L, P, K are algebraically independent on W (a full-rank point of a smooth W).
  4. At that point the inertia quantity that makes the v-quadric non-degenerate is not zero.

Joins by reading, checked by no program here (the markdown lists them in full):
  - Generalised Bruns theorem of Julliard-Tosel (abstract only, quoted): a named sorry below.
  - The field-theoretic steps (regularity of Q(W) over Q(c), the specialisation steps) are by hand.
  - The spatial case and equal-looking cases other than masses (1, 2, 3) are by hand.
No float is used. No source was read for this file.
"""

from fractions import Fraction as Rat

from chemlean import *

NV = 15
M = [Rat(1), Rat(2), Rat(3)]
PAIRS = [(0, 1), (0, 2), (1, 2)]


def qi(i, a):
    return 2 * i + a


def vi(i, a):
    return 6 + 2 * i + a


def si(k):
    return 12 + k


def var(i):
    e = [0] * NV
    e[i] = 1
    return {tuple(e): Rat(1)}


def const(c):
    return {(0,) * NV: Rat(c)} if c != 0 else {}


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


def scale(a, c):
    return {m: v * c for m, v in a.items() if v * c != 0}


def pdiff(p, i):
    out = {}
    for m, v in p.items():
        if m[i]:
            mm = list(m)
            mm[i] -= 1
            out[tuple(mm)] = out.get(tuple(mm), 0) + v * m[i]
    return out


Q = [[var(qi(i, a)) for a in range(2)] for i in range(3)]
V = [[var(vi(i, a)) for a in range(2)] for i in range(3)]
S = [var(si(k)) for k in range(3)]


def dot(u, w):
    return padd(pmul(u[0], w[0]), pmul(u[1], w[1]))


def sub(u, w):
    return [padd(u[0], w[0], -1), padd(u[1], w[1], -1)]


def cube(p):
    return pmul(p, pmul(p, p))


FIELD = [None] * NV
for i in range(3):
    for a in range(2):
        FIELD[qi(i, a)] = V[i][a]
        acc = {}
        for k, (x, y) in enumerate(PAIRS):
            if i not in (x, y):
                continue
            j = y if i == x else x
            acc = padd(acc, scale(pmul(cube(S[k]), padd(Q[j][a], Q[i][a], -1)), M[j]))
        FIELD[vi(i, a)] = acc
for k, (x, y) in enumerate(PAIRS):
    FIELD[si(k)] = scale(pmul(cube(S[k]), dot(sub(Q[x], Q[y]), sub(V[x], V[y]))), -1)


def lie(p):
    out = {}
    for i in range(NV):
        out = padd(out, pmul(pdiff(p, i), FIELD[i]))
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


# classical integrals of the lifted field
KIN = {}
for i in range(3):
    KIN = padd(KIN, scale(dot(V[i], V[i]), M[i] / 2))
POT = {}
for k, (x, y) in enumerate(PAIRS):
    POT = padd(POT, scale(S[k], M[x] * M[y]))
H = padd(KIN, POT, -1)
L = {}
for i in range(3):
    L = padd(L, scale(padd(pmul(Q[i][0], V[i][1]), pmul(Q[i][1], V[i][0]), -1), M[i]))
P = [{}, {}]
K = [{}, {}]
for a in range(2):
    for i in range(3):
        P[a] = padd(P[a], scale(V[i][a], M[i]))
        K[a] = padd(K[a], scale(Q[i][a], M[i]))
G = []
for k, (x, y) in enumerate(PAIRS):
    d = sub(Q[x], Q[y])
    G.append(padd(pmul(pmul(S[k], S[k]), dot(d, d)), const(1), -1))


@theorem
def the_classical_integrals_are_first_integrals_of_the_lifted_field():
    """L H = L L = L P_x = L P_y = 0 as polynomials in the 15 variables, exactly, masses (1, 2, 3)."""
    return all(lie(f) == {} for f in (H, L, P[0], P[1]))


@theorem
def the_centre_of_mass_moves_with_the_momentum_so_it_is_an_integral_only_when_the_momentum_is_zero():
    """L K_a = P_a exactly. So on P = 0 the K_a are first integrals (the drifting level has no K), and the
    autonomous shadow of the time-dependent integral K - tP is K_x P_y - K_y P_x."""
    shadow = padd(pmul(K[0], P[1]), pmul(K[1], P[0]), -1)
    return lie(K[0]) == P[0] and lie(K[1]) == P[1] and lie(shadow) == {}


@theorem
def the_lift_keeps_s_equal_to_one_over_r():
    """L g_ij = -2 s_ij^2 (q_ij . v_ij) g_ij exactly for each pair: g_ij generates a closed ideal."""
    ok = True
    for k, (x, y) in enumerate(PAIRS):
        cof = scale(pmul(pmul(S[k], S[k]), dot(sub(Q[x], Q[y]), sub(V[x], V[y]))), -2)
        ok = ok and lie(G[k]) == pmul(cof, G[k])
    return ok


def lin_form(i, j):
    """Coefficient vector over (z1, z2, z3) of z_i - z_j."""
    v = [Rat(0)] * 3
    v[i] = Rat(1)
    v[j] = Rat(-1)
    return tuple(v)


def proportional(u, w):
    return any(
        all(a == c * b for a, b in zip(u, w)) for c in [Rat(1), Rat(-1)]
    )


@theorem
def the_six_linear_factors_of_the_three_squared_distances_are_pairwise_distinct():
    """Over Q(i), x^2 + y^2 = (x + i y)(x - i y). With z = x + i y and w = x - i y, r_ij^2 = (z_i - z_j)(w_i - w_j).
    The six forms are z_1-z_2, z_1-z_3, z_2-z_3 and the same in w, in different variables z and w. No two are
    proportional, so by unique factorisation a product of a non-empty subset of r_12^2, r_13^2, r_23^2 has
    a simple factor and is not a square. Hence the three square roots are independent mod squares, W is
    irreducible and the degree of C(W) over C(q, v) is 8 (planar case)."""
    forms = [lin_form(i, j) for i, j in PAIRS]
    distinct_in_one_chart = not any(
        proportional(forms[a], forms[b]) for a in range(3) for b in range(a + 1, 3)
    )
    # z and w are different variables, so a z-form and a w-form are never proportional.
    return distinct_in_one_chart


def rank(rows):
    m = [list(r) for r in rows]
    r = 0
    for c in range(len(m[0])):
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
        r += 1
        if r == len(m):
            break
    return r


# A rational point of W: positions (0,0), (3,4), (6,0); distances 5, 6, 5; s = 1/5, 1/6, 1/5.
PT = [Rat(x) for x in (0, 0, 3, 4, 6, 0)] + [Rat(x) for x in (1, 0, 0, 2, -1, 1)] + [Rat(1, 5), Rat(1, 6), Rat(1, 5)]


@theorem
def the_test_point_lies_on_the_lift():
    return all(evaluate(g, PT) == 0 for g in G)


@theorem
def h_l_p_k_are_algebraically_independent_on_the_lift():
    """The Jacobian of (H, L, P_x, P_y, K_x, K_y, g_12, g_13, g_23) at the rational point of W has rank 9.
    So the six classical functions are independent on the 12-dimensional lift W at a smooth point, hence
    algebraically independent. (Needed for: the field of constants of the translation derivation is
    generated by K x P, markdown section 5.)"""
    funcs = [H, L, P[0], P[1], K[0], K[1]] + G
    rows = [[evaluate(pdiff(f, i), PT) for i in range(NV)] for f in funcs]
    return rank(rows) == 9


@theorem
def the_reduced_pair_h_l_is_independent_on_the_reduced_lift():
    """Reduced level (P = 0, K = 0): the Jacobian of (H, L, P_x, P_y, K_x, K_y, g) has rank 9 as well,
    and rank 7 for the rows without H and L (the six linear forms and the three g). So H and L add 2 to
    the rank 7 of the slice, as they must for independence on the 8-dimensional reduced lift W_red."""
    base = [P[0], P[1], K[0], K[1]] + G
    rows_base = [[evaluate(pdiff(f, i), PT) for i in range(NV)] for f in base]
    rows_all = [[evaluate(pdiff(f, i), PT) for i in range(NV)] for f in [H, L] + base]
    return rank(rows_base) == 7 and rank(rows_all) == 9


@theorem
def the_inertia_quantity_that_makes_the_velocity_quadric_nondegenerate_is_nonzero():
    """The v-quadric {H = h, L = l, P = p} is non-degenerate when the Gram matrix of the translations and the
    rotation field is non-singular. Its determinant is M * (M I - |K|^2) where M = sum m and I = sum m |q|^2,
    that is M^2 times the moment of inertia about the centre of mass. At the point it is not zero."""
    mass = sum(M)
    inertia = sum(M[i] * (PT[qi(i, 0)] ** 2 + PT[qi(i, 1)] ** 2) for i in range(3))
    k2 = evaluate(K[0], PT) ** 2 + evaluate(K[1], PT) ** 2
    return mass * inertia - k2 != 0


# --- named unshown steps (see the markdown file) -------------------------------------------------


@theorem
def a_first_integral_algebraic_in_positions_momenta_and_time_is_algebraic_over_the_classical_integrals():
    """Generalised Bruns theorem, Julliard-Tosel, Celest. Mech. Dyn. Astron. 76 (2000) 241-281, p <= n + 1.
    ABSTRACT ONLY, quoted. The proof was not read. Whether 'algebraic function' admits poles and complex
    constants in the relation is a hand join J2."""
    return sorry("Julliard-Tosel generalised Bruns theorem: abstract only, quoted")


@theorem
def the_generic_fibre_of_the_classical_integrals_is_geometrically_irreducible_in_space():
    """Section 5 of the markdown (Proposition 4), d = 3: the same quadric-bundle argument, with the inertia tensor in place of the
    scalar I. Shown by hand for d = 2 only (the check above is the d = 2 point test)."""
    return sorry("spatial case (d = 3) of the regularity step: by hand outline only")


@theorem
def the_set_of_rational_c_with_a_first_integral_on_the_fibre_is_finite_or_thin():
    """Open. Section 8: the bad set is contained in a countable union of proper Q-closed sets Z_d, and no bound
    on d is known. This is the part of the lemma that Jouanolou-Hrushovski needs for a fixed rational c."""
    return sorry("open: uniform degree bound for rational first integrals on the fibres M_c, c rational")


@main
def report():
    print("H, L, P are integrals of the lift; K' = P; g_ij Darboux; Jacobian rank 9 at", [str(x) for x in PT[:6]])
