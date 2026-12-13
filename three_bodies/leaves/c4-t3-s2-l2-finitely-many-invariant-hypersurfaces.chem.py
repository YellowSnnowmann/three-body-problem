"""Lemma c4-t3-s2-l2: finitely many invariant hypersurfaces, and the relative version.

What this program checks, all in exact Fractions (no float):

 1. The planar three-body field, lifted with s_ij = 1/|q_ij|, with the masses as extra variables of
    derivative zero, commutes with the rotation field R. So the rotation group permutes the
    invariant hypersurfaces of a classical level (used in the markdown, Theorem 2).
 2. The same field is weighted homogeneous: w(q)=2, w(v)=-1, w(s)=-2, w(m)=0, time weight 3. So the
    dilation maps the level (E, L) to the level (lam^-2 E, lam L), and E*L^2 is invariant
    (markdown, Theorem 7). E has weight -2 and L has weight 1: checked.
 3. A toy D-family x' = x, y' = a y: for a = p/q the curve y^q - c x^p is invariant with cofactor p
    (checked for many p, q, c). So the parameters a at which the fibre has infinitely many invariant
    curves include every rational a. Each degree bound d gives a finite set of such a, and their union
    is Zariski dense in the a-line (markdown, Proposition 6). A model, not a three-body fact.

 4. (round 3) The map psi = plane reflection composed with time reversal reverses the lifted field and
    fixes E and L, so it permutes the finite list on each level (markdown, Theorem 2b).
 5. (round 3) s_12 is a Darboux polynomial of the lifted field with a cofactor odd in v. So the
    Maciejewski-Przybylska time-reversal step does not carry over to the lift (markdown, section 8).
 6. (round 3) In the toy family the bound d*(a) of the markdown (least degree of a first integral, or
    largest degree of an invariant curve) is a computable function of a, although the bad set is
    dense: checked for all a = n/d with |n| <= 7, 1 <= d <= 7 (markdown, Proposition 11).

What no program here checks (markdown lists each as a join by reading):
 - Jouanolou-Hrushovski finiteness (Bell-Moosa-Topaz Cor 1.2, Freitag-Moosa Thm 4.2: statements read,
   proofs not read).
 - Bruns / Julliard-Tosel giving L1 for the generic fibre (abstract only, through leaf l1).
 - Chevalley constructibility, effective constructibility (J-EFF), Galois descent, specialisation.
 - Open: the non-density of the bad set (Q1), L1 at a given rational level (Q2), and the computable
   Poincare-type bound PB, which is the one S2 needs (markdown, section 7).
No float is used.
"""

from fractions import Fraction as Rat
from itertools import product

from chemlean import *

# ---------------- polynomial helpers (dict: exponent tuple -> Fraction) ----------------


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


def pdiff(p, i):
    out = {}
    for m, v in p.items():
        if m[i]:
            mm = list(m)
            mm[i] -= 1
            out[tuple(mm)] = out.get(tuple(mm), 0) + v * m[i]
    return out


def apply_field(field, p, nv):
    """Lie derivative of p along the polynomial vector field (list of nv polynomials)."""
    out = {}
    for i in range(nv):
        out = padd(out, pmul(pdiff(p, i), field[i]))
    return out


# ---------------- planar three-body, lifted ----------------
# variables: q1x q1y q2x q2y q3x q3y | v1x v1y v2x v2y v3x v3y | s12 s13 s23 | m1 m2 m3
NV = 18
QX = lambda i: 2 * i  # noqa: E731
QY = lambda i: 2 * i + 1  # noqa: E731
VX = lambda i: 6 + 2 * i  # noqa: E731
VY = lambda i: 7 + 2 * i  # noqa: E731
PAIRS = [(0, 1), (0, 2), (1, 2)]
S = {pr: 12 + k for k, pr in enumerate(PAIRS)}
M = [15, 16, 17]


def var(i):
    e = [0] * NV
    e[i] = 1
    return {tuple(e): Rat(1)}


def sidx(i, j):
    return S[(min(i, j), max(i, j))]


def s3(i, j):
    v = var(sidx(i, j))
    return pmul(v, pmul(v, v))


FIELD = [{} for _ in range(NV)]
for i in range(3):
    FIELD[QX(i)] = var(VX(i))
    FIELD[QY(i)] = var(VY(i))
    ax, ay = {}, {}
    for j in range(3):
        if j == i:
            continue
        w = pmul(var(M[j]), s3(i, j))
        ax = padd(ax, pmul(w, padd(var(QX(j)), var(QX(i)), -1)))
        ay = padd(ay, pmul(w, padd(var(QY(j)), var(QY(i)), -1)))
    FIELD[VX(i)] = ax
    FIELD[VY(i)] = ay
for (i, j), k in S.items():
    dq = padd(var(QX(i)), var(QX(j)), -1)
    dqy = padd(var(QY(i)), var(QY(j)), -1)
    dvx = padd(var(VX(i)), var(VX(j)), -1)
    dvy = padd(var(VY(i)), var(VY(j)), -1)
    dot = padd(pmul(dq, dvx), pmul(dqy, dvy))
    FIELD[k] = {m: -v for m, v in pmul(s3(i, j), dot).items()}
# masses: derivative zero (FIELD already {})

# rotation field R: q -> (-qy, qx), v -> (-vy, vx), s and m fixed
ROT = [{} for _ in range(NV)]
for i in range(3):
    ROT[QX(i)] = {m: -v for m, v in var(QY(i)).items()}
    ROT[QY(i)] = var(QX(i))
    ROT[VX(i)] = {m: -v for m, v in var(VY(i)).items()}
    ROT[VY(i)] = var(VX(i))


def bracket(F, G):
    """[F, G]_k = F(G_k) - G(F_k)."""
    return [padd(apply_field(F, G[k], NV), apply_field(G, F[k], NV), -1) for k in range(NV)]


WEIGHT = [2] * 6 + [-1] * 6 + [-2] * 3 + [0] * 3


def wdeg(m):
    return sum(e * w for e, w in zip(m, WEIGHT))


def homogeneous_of(p, w):
    return all(wdeg(m) == w for m in p)


def energy():
    """E = sum m_i |v_i|^2 / 2 - sum m_i m_j s_ij (not divided by masses)."""
    out = {}
    for i in range(3):
        for c in (VX(i), VY(i)):
            sq = pmul(var(c), var(c))
            out = padd(out, pmul(var(M[i]), {m: v / 2 for m, v in sq.items()}))
    for (i, j), k in S.items():
        out = padd(out, pmul(pmul(var(M[i]), var(M[j])), var(k)), -1)
    return out


def ang():
    out = {}
    for i in range(3):
        t = padd(pmul(var(QX(i)), var(VY(i))), pmul(var(QY(i)), var(VX(i))), -1)
        out = padd(out, pmul(var(M[i]), t))
    return out


@theorem
def the_lifted_field_commutes_with_rotation():
    """[delta, R] = 0 as polynomial vector fields, masses symbolic. So a rotation maps invariant
    hypersurfaces to invariant hypersurfaces."""
    return all(c == {} for c in bracket(FIELD, ROT))


@theorem
def the_lifted_field_is_weighted_homogeneous_of_time_weight_three():
    """Each monomial of delta(y_k) has weight w_k - 3, with w(q)=2, w(v)=-1, w(s)=-2, w(m)=0."""
    return all(homogeneous_of(FIELD[k], WEIGHT[k] - 3) for k in range(NV) if FIELD[k])


@theorem
def the_classical_integrals_are_invariant_and_have_weights_minus_two_and_one():
    """delta E = 0, delta L = 0 as polynomials, E has weight -2, L has weight 1. So the dilation sends
    the level (E, L) to (lam^-2 E, lam L) and E L^2 is dilation invariant."""
    e, l = energy(), ang()
    return (
        apply_field(FIELD, e, NV) == {}
        and apply_field(FIELD, l, NV) == {}
        and homogeneous_of(e, -2)
        and homogeneous_of(l, 1)
    )


# ---------------- toy family x' = x, y' = a y ----------------


def lie_toy(a, p):
    """Lie derivative of p(x, y) (dict (i, j) -> coeff) along x' = x, y' = a y."""
    return {(i, j): v * (i + a * j) for (i, j), v in p.items() if (i + a * j) * v != 0}


@theorem
def toy_family_has_an_invariant_curve_for_every_rational_a_and_c():
    """For a = p/q, g = y^q - c x^p has L g = p g. So g = 0 is invariant for every c (a pencil, hence
    infinitely many invariant curves, hence a first integral y^q / x^p). Checked for all 1 <= p, q <= 9
    and several c. Degree max(p, q): each degree bound d catches finitely many a, their union is all of Q."""
    for p, q in product(range(1, 10), repeat=2):
        for c in (Rat(1), Rat(-3), Rat(5, 7)):
            g = {(0, q): Rat(1), (p, 0): -c}
            lg = lie_toy(Rat(p, q), g)
            if lg != {k: p * v for k, v in g.items()}:
                return False
    return True


@theorem
def toy_family_bad_set_by_degree_is_finite_but_dense_in_the_limit():
    """The set of a with a pencil of degree <= d is {p/q : p, q <= d}: finite for each d (a proper
    Zariski closed subset of the a-line), strictly increasing, and its union is Q, Zariski dense."""
    def bad(d):
        return {Rat(p, q) for p in range(1, d + 1) for q in range(1, d + 1)}

    sizes = [len(bad(d)) for d in range(1, 9)]
    increasing = all(sizes[i] < sizes[i + 1] for i in range(len(sizes) - 1))
    return increasing and Rat(5, 3) in bad(5) and Rat(5, 3) not in bad(4)


# ---------------- round 3: reversing symmetry, and a blocked route ----------------
# sign pattern of the map psi = (reflection y -> -y) o (time reversal v -> -v):
# q = (qx, -qy), v = (-vx, vy), s and m fixed.
PSI = [1, -1] * 3 + [-1, 1] * 3 + [1] * 3 + [1] * 3


def subst_signs(p, eps):
    out = {}
    for m, v in p.items():
        sign = 1
        for e, k in zip(m, eps):
            if e % 2 and k == -1:
                sign = -sign
        out[m] = v * sign
    return out


@theorem
def the_reflected_time_reversal_reverses_the_field_and_fixes_both_levels():
    """psi(q, v, s, m) = ((qx, -qy), (-vx, vy), s, m) satisfies psi_* delta = -delta (checked as
    eps_k F_k(y) = -F_k(eps y) for every coordinate, masses symbolic), and E o psi = E, L o psi = L.
    So psi maps each level M_c onto itself and maps invariant hypersurfaces to invariant ones: the
    finite list of Theorem 1 is closed under psi (markdown, Theorem 2b)."""
    for k in range(NV):
        lhs = {m: PSI[k] * v for m, v in FIELD[k].items()}
        rhs = {m: -v for m, v in subst_signs(FIELD[k], PSI).items()}
        if lhs != rhs:
            return False
    return subst_signs(energy(), PSI) == energy() and subst_signs(ang(), PSI) == ang()


@theorem
def the_lifted_collision_coordinate_is_darboux_with_an_odd_cofactor():
    """delta s_12 = k s_12 with k = -s_12^2 (q_12 . v_12), and k is odd under v -> -v. So the
    Maciejewski-Przybylska step (a Darboux polynomial F gives the first integral F * F(q, -v)) fails
    for the lifted field: s_12 * s_12(q, -v) = s_12^2 is not a first integral. (On a level M_c, s_12 is a
    unit, since s_12^2 r_12^2 = 1, so this is no hypersurface of M_c; it only blocks the route.)"""
    s12 = var(S[(0, 1)])
    dq = padd(var(QX(0)), var(QX(1)), -1)
    dqy = padd(var(QY(0)), var(QY(1)), -1)
    dvx = padd(var(VX(0)), var(VX(1)), -1)
    dvy = padd(var(VY(0)), var(VY(1)), -1)
    dot = padd(pmul(dq, dvx), pmul(dqy, dvy))
    k = {m: -v for m, v in pmul(pmul(s12, s12), dot).items()}
    darboux = apply_field(FIELD, s12, NV) == pmul(k, s12)
    rev = [1] * 6 + [-1] * 6 + [1] * 6
    odd = subst_signs(k, rev) == {m: -v for m, v in k.items()}
    not_integral = apply_field(FIELD, pmul(s12, s12), NV) != {}
    return darboux and odd and not_integral


# ---------------- round 3: the toy family has a computable Poincare bound ----------------


def toy_first_resonance_degree(a, dmax):
    """Least d <= dmax such that two distinct monomials x^i y^j of degree <= d have the same eigenvalue
    i + a j under x' = x, y' = a y; None if there is none. A non-monomial Darboux polynomial of degree
    <= d exists exactly then (the operator is diagonal on monomials, the cofactor is a constant)."""
    seen = {}
    for d in range(dmax + 1):
        for i in range(d + 1):
            j = d - i
            ev = i + a * j
            if ev in seen and seen[ev] != (i, j):
                return d
            seen.setdefault(ev, (i, j))
    return None


def toy_d_star(a):
    """The claimed exact bound: max(p, q) for a = p/q > 0, p + q for a = -p/q < 0, 1 for a = 0."""
    if a == 0:
        return 1
    p, q = abs(a.numerator), a.denominator
    return max(p, q) if a > 0 else p + q


@theorem
def toy_family_poincare_bound_is_computable_but_unbounded():
    """For every rational a with |numerator| <= 7 and denominator <= 7, the first degree at which a
    non-monomial Darboux polynomial (hence, the eigenspace being a pencil, a rational first integral)
    appears is exactly toy_d_star(a), a computable function of a, searched up to degree 16. (For
    irrational a there is no resonance at all, since i + a j = i' + a j' forces i = i' and j = j'; a
    hand step, not checked.) So the bad set is dense (Proposition 6) while
    d*(a) is computable: the relative statement Q1 fails but the per-level bound PB holds."""
    for num in range(-7, 8):
        for den in range(1, 8):
            a = Rat(num, den)
            if toy_first_resonance_degree(a, 16) != toy_d_star(a):
                return False
    return max(toy_d_star(Rat(p, 7)) for p in range(1, 8)) == 7


# ---------------- named unshown steps ----------------


@theorem
def jouanolou_hrushovski_finiteness_over_an_algebraically_closed_field_of_characteristic_zero():
    """Bell-Moosa-Topaz Corollary 1.2: an algebraic D-variety with infinitely many D-subvarieties of
    pure codimension one has a nonconstant first integral in K(X). Statement read (arXiv 1812.08346 v2,
    and Freitag-Moosa arXiv 1606.08492 Thm 4.2); proofs not read."""
    return sorry("BMT Cor 1.2 / Freitag-Moosa Thm 4.2 (statements read, proofs not read)")


@theorem
def the_generic_fibre_has_no_rational_first_integral():
    """L1 over the algebraic closure of Q(B), from Bruns (Julliard-Tosel) plus the Galois trace
    argument of the markdown, section 3. Bruns's exact scope (masses, planar or spatial) not read."""
    return sorry("Bruns / Julliard-Tosel (quoted, not read), plus trace descent (hand)")


@theorem
def the_incidence_sets_of_invariant_hypersurfaces_of_bounded_degree_are_constructible():
    """Chevalley. Section 4 of the markdown."""
    return sorry("Chevalley constructibility and constructibility of irreducibility (textbook, not read)")


@theorem
def the_bad_parameter_set_is_not_zariski_dense_in_the_three_body_family():
    """OPEN. Equivalent to the relative statement of the task. Needs a uniform degree bound for
    invariant hypersurfaces over a Zariski dense set of parameters (a Poincare-type bound), or an
    argument special to the three-body field. False for abstract D-families (toy family above)."""
    return sorry("open: uniform degree bound, equivalent to non-density of the bad set")


@theorem
def l1_holds_at_a_given_rational_parameter():
    """OPEN. Needed to apply Jouanolou-Hrushovski at a fixed rational c0. Not implied by the generic
    fibre statement: a first integral of the fibre need not extend to the family."""
    return sorry("open: no rational first integral on the single level M_c0")


@theorem
def effective_constructibility_of_points_on_low_degree_invariant_hypersurfaces():
    """J-EFF. For a rational level c0 and a degree d, the set S_d(c0) of points of M_c0 that lie on an
    invariant irreducible hypersurface of degree <= d, and the existence of a nonconstant rational first
    integral of degree <= d, are computable from (c0, d) (parametric Groebner bases / comprehensive
    Groebner systems and quantifier elimination over the algebraic closure of Q). Textbook, not read."""
    return sorry("effective constructibility (comprehensive Groebner systems, ACF elimination): not read")


@theorem
def a_computable_poincare_bound_for_rational_three_body_levels():
    """OPEN (PB). A computable D(c0) >= d*(c0) for every rational level c0, where d*(c0) is the least
    degree of a rational first integral of M_c0 if one exists, and otherwise the largest degree of an
    invariant hypersurface of M_c0 (finite by Theorem 1). d*(c0) exists for every c0 (Theorem 9); only
    its computability is open. With PB the codimension-1 test is decidable (Theorem 10)."""
    return sorry("open: computable Poincare-type bound on rational three-body levels")


# Prints:
#
#     commutator [delta, R] zero: True
#     monomials in delta E: 0
#     toy d*(a) for a = 1/3, 5/2, -2/3, 0: [3, 5, 5, 1]
#
@main
def report():
    print("commutator [delta, R] zero:", all(c == {} for c in bracket(FIELD, ROT)))
    print("monomials in delta E:", len(apply_field(FIELD, energy(), NV)))
    print("toy d*(a) for a = 1/3, 5/2, -2/3, 0:", [toy_d_star(Rat(n, d)) for n, d in ((1, 3), (5, 2), (-2, 3), (0, 1))])
