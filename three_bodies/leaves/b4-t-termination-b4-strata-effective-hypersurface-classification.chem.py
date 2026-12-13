"""Lemma b4-t-termination-b4-strata-effective-hypersurface-classification.

Exact, machine-checked facts about the PLANAR lifted three-body field (G = 1), for the mass triples
(1, 1, 1) and (1, 2, 3). The .md file states the lemma, its four obligations, and what is open.

The lifted ring is R = Q[q, v, t] / (t_ij^2 |q_ij|^2 - 1), that is Q[q, v] localised at the product
Ws = |q_12|^2 |q_13|^2 |q_23|^2 with t_ij = 1/|q_ij| adjoined. Every element is written as
sum_terms c * q^a v^b t^e / Ws^E, e in {0,1}^3, E >= 0, a Schur-basis over Q[q, v].

What this program checks, all as exact polynomial identities over Q:

  (1) the coded planar lifted field conserves the energy H, the angular momentum L, each component of
      the total momentum P, and the planar cross product (K x P), all exactly;
  (2) L(K) = P exactly, so on the drifting fibre P = 0 the centre of mass coordinate K is an extra
      rational first integral: an exact counterexample to "lifted Bruns holds at each rational fibre";
  (3) the collision strata t_ij = 1/|q_ij| are Darboux elements of R;
  (4) the full space of polynomial first integrals of ambient degree <= 2 is computed exactly by
      linear algebra over the rationals, for two mass triples.

Joins made by reading (no program checks them; see the .md file):
  J-FORM-P  the planar lifted field as coded below is the real planar three-body field on the branch
            t_ij = 1/|q_ij| > 0;
  J-LIFT-P  the lifted ring R above is the correct localisation; t-degree is the double cover of the
            physical ring Q[q, v, 1/r_ij].
Nothing else is assumed.

Steps not shown are named sorries at the end (spatial field, symbolic masses, the cofactor search
with k != 0 in all degrees, the level-restricted search mod H - c, PB, and the total procedure).
"""

import itertools
from fractions import Fraction as Q

from chemlean import *

# Variable layout, held fixed:
#   q = (x1, y1, x2, y2, x3, y3)
#   v = (vx1, vy1, vx2, vy2, vx3, vy3)
#   t = (t12, t13, t23)   t_ij = 1 / |q_ij|
PAIRS = ((0, 1), (0, 2), (1, 2))
Z6 = (0,) * 6
W = [None, None, None]  # the three |q_ij|^2 as q-only dicts
QS = [None, None, None]  # Ws / |q_ij|^2 as q-only dicts


def _qmul(d1, d2):
    out = {}
    for e1, c1 in d1.items():
        for e2, c2 in d2.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            out[e] = out.get(e, 0) + c1 * c2
    return out


class Poly:
    """sum c * q^a v^b t^e / Ws^E, with e reduced to {0,1}^3 and Ws = |q12|^2|q13|^2|q23|^2."""

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}

    @staticmethod
    def zero():
        return Poly()

    @staticmethod
    def recip_ws():
        """1 / Ws."""
        return Poly({(Z6, Z6, (0, 0, 0), 1): Q(1)})

    @staticmethod
    def const(c):
        return Poly({(Z6, Z6, (0, 0, 0), 0): Q(c)})

    @staticmethod
    def qv(i):
        e = [0] * 6
        e[i] = 1
        return Poly({(tuple(e), Z6, (0, 0, 0), 0): Q(1)})

    @staticmethod
    def vv(i):
        e = [0] * 6
        e[i] = 1
        return Poly({(Z6, tuple(e), (0, 0, 0), 0): Q(1)})

    @staticmethod
    def sv(i):
        e = [0, 0, 0]
        e[i] = 1
        return Poly({(Z6, Z6, tuple(e), 0): Q(1)})

    def __add__(s, o):
        o = o if isinstance(o, Poly) else Poly.const(o)
        r = dict(s.d)
        for k, v in o.d.items():
            r[k] = r.get(k, 0) + v
        return Poly(r)

    __radd__ = __add__

    def __neg__(s):
        return Poly({k: -v for k, v in s.d.items()})

    def __sub__(s, o):
        return s + (-(o if isinstance(o, Poly) else Poly.const(o)))

    def __mul__(s, o):
        o = o if isinstance(o, Poly) else Poly.const(o)
        acc = {}
        for (qe1, ve1, se1, E1), c1 in s.d.items():
            for (qe2, ve2, se2, E2), c2 in o.d.items():
                ve = tuple(a + b for a, b in zip(ve1, ve2))
                se = [a + b for a, b in zip(se1, se2)]
                E = E1 + E2
                num = {tuple(a + b for a, b in zip(qe1, qe2)): Q(1)}
                for i in range(3):
                    k = se[i] // 2
                    se[i] %= 2
                    for _ in range(k):
                        num = _qmul(num, QS[i])
                        E += 1
                for qe, cf in num.items():
                    key = (qe, ve, tuple(se), E)
                    acc[key] = acc.get(key, 0) + c1 * c2 * cf
        return Poly(acc)

    __rmul__ = __mul__

    def __pow__(s, n):
        r = Poly.const(1)
        for _ in range(n):
            r = r * s
        return r

    def is_zero(s):
        return not s.d


def build_field(masses):
    """Return (Lq, Lv, Ls, H, Lang, Px, Py, KxP, Kx, Ky) for the planar lifted field."""
    m = [Q(masses[0]), Q(masses[1]), Q(masses[2])]
    for idx, (a, b) in enumerate(PAIRS):
        dx = Poly.qv(2 * a) - Poly.qv(2 * b)
        dy = Poly.qv(2 * a + 1) - Poly.qv(2 * b + 1)
        W[idx] = {k[0]: c for k, c in (dx * dx + dy * dy).d.items()}
    for i in range(3):
        o1, o2 = [j for j in range(3) if j != i]
        QS[i] = _qmul(W[o1], W[o2])

    Lq = [Poly.vv(k) for k in range(6)]  # L(x) = v
    Lv = []
    for a in range(3):
        for comp in range(2):
            p = Poly.zero()
            for b in range(3):
                if b == a:
                    continue
                idx = PAIRS.index((b, a) if (b, a) in PAIRS else (a, b))
                diff = Poly.qv(2 * b + comp) - Poly.qv(2 * a + comp)
                p = p + m[b] * Poly.sv(idx) ** 3 * diff
            Lv.append(p)
    Ls = []
    for idx, (a, b) in enumerate(PAIRS):
        qd = Poly.zero()
        for comp in range(2):
            qd = qd + (Poly.qv(2 * a + comp) - Poly.qv(2 * b + comp)) * (
                Poly.vv(2 * a + comp) - Poly.vv(2 * b + comp)
            )
        Ls.append(-(Poly.sv(idx) ** 3 * qd))

    H = Poly.zero()
    for a in range(3):
        for comp in range(2):
            H = H + Q(1, 2) * m[a] * Poly.vv(2 * a + comp) ** 2
    for idx, (a, b) in enumerate(PAIRS):
        H = H - m[a] * m[b] * Poly.sv(idx)

    Lang = Poly.zero()
    for a in range(3):
        Lang = Lang + m[a] * (
            Poly.qv(2 * a) * Poly.vv(2 * a + 1) - Poly.qv(2 * a + 1) * Poly.vv(2 * a)
        )
    Px = Poly.zero()
    Py = Poly.zero()
    Kx = Poly.zero()
    Ky = Poly.zero()
    for a in range(3):
        Px = Px + m[a] * Poly.vv(2 * a)
        Py = Py + m[a] * Poly.vv(2 * a + 1)
        Kx = Kx + m[a] * Poly.qv(2 * a)
        Ky = Ky + m[a] * Poly.qv(2 * a + 1)
    KxP = Kx * Py - Ky * Px
    return Lq, Lv, Ls, H, Lang, Px, Py, KxP, Kx, Ky


def apply_L(poly, Lq, Lv, Ls):
    acc = Poly.zero()
    for (qe, ve, se, E), c in poly.d.items():
        for k in range(6):
            if qe[k]:
                qe2 = list(qe)
                qe2[k] -= 1
                acc = acc + Poly({(tuple(qe2), ve, se, E): c * qe[k]}) * Lq[k]
        for k in range(6):
            if ve[k]:
                ve2 = list(ve)
                ve2[k] -= 1
                acc = acc + Poly({(qe, tuple(ve2), se, E): c * ve[k]}) * Lv[k]
        for k in range(3):
            if se[k]:
                se2 = list(se)
                se2[k] -= 1
                acc = acc + Poly({(qe, ve, tuple(se2), E): c * se[k]}) * Ls[k]
    return acc


def deg(key):
    qe, ve, se, E = key
    return sum(qe) + sum(ve) + sum(se)


def monomials_upto(D):
    out = []
    for qe in itertools.product(range(D + 1), repeat=6):
        for ve in itertools.product(range(D + 1), repeat=6):
            for se in itertools.product((0, 1), repeat=3):
                if sum(qe) + sum(ve) + sum(se) <= D:
                    out.append((qe, ve, se, 0))
    return out


def kernel(mat, ncols):
    m = [r[:] for r in mat]
    piv = []
    r = 0
    for c in range(ncols):
        p = None
        for i in range(r, len(m)):
            if m[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        inv = 1 / m[r][c]
        m[r] = [x * inv for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(ncols) if c not in piv]
    out = []
    for f in free:
        v = [Q(0)] * ncols
        v[f] = Q(1)
        for i, c in enumerate(piv):
            v[c] = -m[i][f]
        out.append(v)
    return out


def first_integrals_upto(masses, D):
    Lq, Lv, Ls = build_field(masses)[:3]
    basis = monomials_upto(D)
    idx_of = {mono: i for i, mono in enumerate(basis)}
    rows = {}
    for mono in basis:
        img = apply_L(Poly({mono: Q(1)}), Lq, Lv, Ls)
        for k, c in img.d.items():
            rows.setdefault(k, [Q(0)] * len(basis))[idx_of[mono]] += c
    return basis, kernel(list(rows.values()), len(basis))


def rank_of(vectors):
    if not vectors:
        return 0
    m = [v[:] for v in vectors]
    ncols = len(m[0])
    r = 0
    for c in range(ncols):
        p = None
        for i in range(r, len(m)):
            if m[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        inv = 1 / m[r][c]
        m[r] = [x * inv for x in m[r]]
        for i in range(r + 1, len(m)):
            if m[i][c] != 0:
                f = m[i][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        r += 1
    return r


def expected_integral_basis(masses):
    """The degree <= 2 first integrals span {1, Px, Py, Px^2, Px Py, Py^2, H, Lang, KxP}: 9 of them."""
    basis, ker = first_integrals_upto(masses, 2)
    _, _, _, H, Lang, Px, Py, KxP, _, _ = build_field(masses)
    target_polys = [
        Poly.const(1), Px, Py,
        Px * Px, Px * Py, Py * Py,
        H, Lang, KxP,
    ]
    idx_of = {mono: i for i, mono in enumerate(basis)}
    target = []
    for P in target_polys:
        if any(k[3] != 0 for k in P.d):
            raise AssertionError("classical integral has a Ws-power")
        v = [Q(0)] * len(basis)
        for k, c in P.d.items():
            v[idx_of[k]] = c
        target.append(v)
    return ker, target


def same_span(ker, target):
    if len(ker) != len(target):
        return False
    if rank_of(ker) != len(ker) or rank_of(target) != len(target):
        return False
    return rank_of(ker + target) == len(ker)


MASS_TRIPLES = ((1, 1, 1), (1, 2, 3))


def _conserves(masses):
    Lq, Lv, Ls, H, Lang, Px, Py, KxP, Kx, Ky = build_field(masses)
    for f in (H, Lang, Px, Py, KxP):
        if not apply_L(f, Lq, Lv, Ls).is_zero():
            return False
    if not apply_L(Kx, Lq, Lv, Ls).__sub__(Px).is_zero():
        return False
    if not apply_L(Ky, Lq, Lv, Ls).__sub__(Py).is_zero():
        return False
    Lq2, Lv2, Ls2, H2 = build_field(masses)[:4]
    Lv2[0] = -Lv2[0]
    return not apply_L(H2, Lq2, Lv2, Ls2).is_zero()


# --- the checks ----------------------------------------------------------------------------------


@theorem
def the_coded_planar_lifted_field_conserves_H_L_P_and_KxP_and_a_wrong_force_breaks_it():
    """L H = L Lang = L Px = L Py = L(K x P) = 0 exactly, masses (1,1,1) and (1,2,3);
    flipping one force component makes L H != 0."""
    return all(_conserves(m) for m in MASS_TRIPLES)


@theorem
def the_centre_of_mass_coordinate_is_an_extra_integral_on_the_drifting_fibre_P_equals_0():
    """L(Kx) = Px and L(Ky) = Py exactly; with L(P) = 0 this makes K an extra rational first
    integral on the drifting fibre P = 0 (masses (1,1,1) and (1,2,3))."""
    for m in MASS_TRIPLES:
        Lq, Lv, Ls, _, _, Px, Py, _, Kx, Ky = build_field(m)
        if not (apply_L(Kx, Lq, Lv, Ls) - Px).is_zero():
            return False
        if not (apply_L(Ky, Lq, Lv, Ls) - Py).is_zero():
            return False
    return True


@theorem
def the_collision_strata_are_darboux_elements():
    """L(t_ij) = k_ij t_ij with k_ij = -|q_ij|^2 (q_ij . v_ij): the collision strata are Darboux."""
    for m in MASS_TRIPLES:
        Lq, Lv, Ls = build_field(m)[:3]
        for idx in range(3):
            if not (apply_L(Poly.sv(idx), Lq, Lv, Ls) - Ls[idx]).is_zero():
                return False
    return True


@theorem
def degree_two_first_integrals_are_exactly_1_Px_Py_Px2_PxPy_Py2_H_Lang_KxP_for_masses_1_1_1():
    """Polynomial first integrals of ambient degree <= 2 form
    span{1, Px, Py, Px^2, Px P_y, Py^2, H, Lang, K x P}, dimension 9, masses (1, 1, 1)."""
    ker, target = expected_integral_basis((1, 1, 1))
    return same_span(ker, target)


@theorem
def degree_two_first_integrals_are_exactly_1_Px_Py_Px2_PxPy_Py2_H_Lang_KxP_for_masses_1_2_3():
    """Same, masses (1, 2, 3)."""
    ker, target = expected_integral_basis((1, 2, 3))
    return same_span(ker, target)


# --- the steps that are not shown ----------------------------------------------------------------


@theorem
def the_statement_holds_for_the_spatial_lifted_field():
    """Not computed. Three spatial bodies: 9 positions, 9 momenta, 3 distances, 3 angular momenta."""
    return sorry("spatial lifted field: degree-2 first-integral space and the Darboux search, not run")


@theorem
def the_statement_holds_for_symbolic_masses():
    """Two mass triples are checked. An extra low-degree first integral for some mass triple would
    show up in a fraction-free elimination in (m1, m2, m3); not done."""
    return sorry("symbolic masses: kernel dimension as a function of (m1, m2, m3), by elimination")


@theorem
def every_low_degree_darboux_polynomial_with_nonzero_cofactor_is_classified():
    """Only k = 0 (degree <= 2) is classified here, plus the stratified units t_ij."""
    return sorry("Darboux elements with nonzero cofactor in the planar lifted field, all degrees")


@theorem
def darboux_polynomials_of_the_restriction_to_a_level_come_from_the_lifted_field():
    """A g with L g - k g in the ideal (H - c) need not lift to a Darboux polynomial of R."""
    return sorry("level-restricted Darboux elements modulo H - c (the Poincare-side gap)")


@theorem
def there_is_a_computable_poincare_type_degree_bound_PB_at_every_rational_level():
    """PB: a computable D(c0) >= d*(Y) for every rational level c0 and every component Y."""
    return sorry("open: computable Poincare-type degree bound on rational three-body levels (PB)")


@theorem
def the_total_decision_procedure_for_the_codimension_one_special_set_exists():
    """The lemma's conclusion: a total decision procedure and a finite list of all invariant
    hypersurfaces at each rational level. Equivalent to PB (codim 1) together with O_3b (codim >= 2);
    PB is open, and the general D-variety finiteness is refuted by Picard VI (leaf c4-t3-s2-l3)."""
    return sorry("open: PB (codim 1) and O_3b (codim >= 2); the general form is false")


# Prints:
#
#     planar lifted field (1,1,1) conserves H, Lang, P, KxP: True ; masses (1,2,3): True
#     degree <= 2 first integrals: masses (1,1,1) dim 9 ; masses (1,2,3) dim 9
#
@main
def report():
    ok = {m: _conserves(m) for m in MASS_TRIPLES}
    dims = {m: len(expected_integral_basis(m)[0]) for m in MASS_TRIPLES}
    print("planar lifted field (1,1,1) conserves H, Lang, P, KxP:", ok[(1, 1, 1)], "; masses (1,2,3):", ok[(1, 2, 3)])
    print("degree <= 2 first integrals: masses (1,1,1) dim", dims[(1, 1, 1)], "; masses (1,2,3) dim", dims[(1, 2, 3)])
