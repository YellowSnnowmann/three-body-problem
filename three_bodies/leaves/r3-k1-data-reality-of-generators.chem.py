"""R3-K1: reality of the generators of the H21 normal form. Toy exact checks, plus named sorries.

What is checked here, in exact rational arithmetic on complex numbers given as pairs (re, im) of
fractions, for one degree of freedom (q, u) and polynomials F, G with real coefficients:

  * the bracket {F, G} = F_q G_u - F_u G_q commutes with conjugation: conj {F,G}(z) = {F,G}(conj z);
  * the quarter-turn R(q, u) = (-u, q) (a stand-in for the circle action g_t, which also commutes with
    conjugation) gives a mean A F = (1/4) sum_k F o R^k and a weighted primitive
    chi F = (1/4) sum_k (k - 3/2) F o R^k that commute with conjugation in the same way;
  * the second-order Lie term {{F,G},G} commutes with conjugation (so the Taylor remainder integrand does).

What is NOT checked, and is named by sorry (the proof is in the markdown beside this file): the identity
theorem on the tube, reality of Psi, I and g_t, the reality of the flow of a real Hamiltonian field
(ODE uniqueness), the passage from sup bounds to real C^m bounds, and the induction itself.
No outside source is used. The discrete average is a toy, not the circle average of the leaf.
"""

from fractions import Fraction as Rat

from chemlean import *


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cconj(a):
    return (a[0], -a[1])


def cscale(a, r):
    return (a[0] * r, a[1] * r)


def cpow(a, k):
    out = (Rat(1), Rat(0))
    for _ in range(k):
        out = cmul(out, a)
    return out


# A polynomial with real coefficients: dict {(i, j): coefficient} for q^i u^j.
def ev(poly, q, u):
    out = (Rat(0), Rat(0))
    for (i, j), c in poly.items():
        out = cadd(out, cscale(cmul(cpow(q, i), cpow(u, j)), Rat(c)))
    return out


def dq(poly):
    return {(i - 1, j): c * i for (i, j), c in poly.items() if i > 0}


def du(poly):
    return {(i, j - 1): c * j for (i, j), c in poly.items() if j > 0}


def evb(F, G, q, u):
    """{F, G} at (q, u) = F_q G_u - F_u G_q, evaluated directly."""
    a = cmul(ev(dq(F), q, u), ev(du(G), q, u))
    b = cmul(ev(du(F), q, u), ev(dq(G), q, u))
    return cadd(a, cscale(b, -1))


F = {(2, 1): Rat(1), (1, 0): Rat(3), (0, 3): Rat(-2, 5)}
G = {(1, 2): Rat(1), (0, 1): Rat(-1), (3, 0): Rat(1, 7)}
PTS = [
    ((Rat(1, 2), Rat(1, 3)), (Rat(-2), Rat(1, 5))),
    ((Rat(0), Rat(3, 4)), (Rat(5, 3), Rat(-1, 2))),
    ((Rat(2), Rat(-1)), (Rat(1, 9), Rat(7, 3))),
]


def turn(q, u):
    """One quarter turn R(q, u) = (-u, q), as a map on complex pairs."""
    return cscale(u, -1), q


def rot(q, u, k):
    for _ in range(k % 4):
        q, u = turn(q, u)
    return q, u


def avg(poly, q, u):
    out = (Rat(0), Rat(0))
    for k in range(4):
        out = cadd(out, cscale(ev(poly, *rot(q, u, k)), Rat(1, 4)))
    return out


def prim(poly, q, u):
    out = (Rat(0), Rat(0))
    for k in range(4):
        out = cadd(out, cscale(ev(poly, *rot(q, u, k)), Rat(k * 2 - 3, 8)))
    return out


@theorem
def the_bracket_commutes_with_conjugation():
    ok = True
    for q, u in PTS:
        ok = ok and cconj(evb(F, G, q, u)) == evb(F, G, cconj(q), cconj(u))
    return ok


@theorem
def the_circle_mean_and_primitive_commute_with_conjugation():
    ok = True
    for q, u in PTS:
        qb, ub = cconj(q), cconj(u)
        ok = ok and cconj(avg(F, q, u)) == avg(F, qb, ub)
        ok = ok and cconj(prim(F, q, u)) == prim(F, qb, ub)
    return ok


@theorem
def the_quarter_turn_commutes_with_conjugation():
    ok = True
    for q, u in PTS:
        for k in range(4):
            rq, ru = rot(q, u, k)
            sq, su = rot(cconj(q), cconj(u), k)
            ok = ok and (cconj(rq), cconj(ru)) == (sq, su)
    return ok


@theorem
def the_second_lie_term_commutes_with_conjugation():
    """{{F,G},G} at real-coefficient polynomials: expand {F,G} as a polynomial and bracket again."""

    def padd(a, b, s=1):
        out = dict(a)
        for k, c in b.items():
            out[k] = out.get(k, Rat(0)) + s * c
        return out

    def pmul(a, b):
        out = {}
        for (i, j), c in a.items():
            for (k, m), d in b.items():
                out[(i + k, j + m)] = out.get((i + k, j + m), Rat(0)) + c * d
        return out

    def pb(a, b):
        return padd(pmul(dq(a), du(b)), pmul(du(a), dq(b)), -1)

    FG = pb(F, G)
    FGG = pb(FG, G)
    ok = True
    for q, u in PTS:
        ok = ok and cconj(ev(FGG, q, u)) == ev(FGG, cconj(q), cconj(u))
        # the polynomial route agrees with the direct bracket of the previous theorem
        ok = ok and ev(FG, q, u) == evb(F, G, q, u)
    return ok


@theorem
def the_analytic_and_inductive_steps():
    return (
        sorry(
            "identity theorem on the tube: a holomorphic function on a union of polydiscs centred at real points "
            "that is real on the real points equals its reflection F*(z) = conj F(conj z); each component meets R^N"
        )
        and sorry(
            "flow lemma: for G* = G and real p the Hamiltonian field has X* = X, so c o phi^t o c solves the same ODE "
            "with the same data; ODE uniqueness (the field is holomorphic, hence locally Lipschitz) gives phi^t o c = c o phi^t"
        )
        and sorry(
            "the data are real: H0 (through I), rho B, Psi (r3-k1-data-real-identification, statement read, proof not rechecked), "
            "and the circle action commutes with conjugation (D4, from the circle-action leaf)"
        )
        and sorry(
            "the induction on s: Z_s, M_s, G_s real implies rest, Z_{s+1}, M_{s+1} real (Lie remainder is an integral "
            "with real weight of a real integrand)"
        )
        and sorry(
            "C^m passage: for F with F* = F the real derivatives at real points are the complex ones and are real; "
            "Cauchy on the polydisc of radius sigma/8 gives the bound (textbook, from memory)"
        )
    )


@main
def show():
    print("toy exact checks; the analytic steps are sorries")
