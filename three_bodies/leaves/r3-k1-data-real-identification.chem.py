"""R3-K1: the data of H21 is real on real points and has a reflection symmetry. Exact checks only.

What this program checks, in exact rational arithmetic (no floats), on a complex number given as a pair
(re, im) of fractions:

  * Q_c = Y'.Y' + 2 c t Y'.q + c^2 t^2 q.q equals |Y' + c t q|^2 at real points (bilinear product, no
    conjugation) and is positive there when t |q| < |Y'| (sample points);
  * Q_c is a polynomial with real coefficients, so conj Q_c(q, Y', t) = Q_c(conj q, conj Y', conj t)
    at complex sample points;
  * 1 + w_c = Q_c / Y'.Y' is a positive real at the real sample points, so the principal root is the
    positive root there (the root itself is irrational and is not computed: the claim is positivity);
  * the t^2 coefficient alpha beta (3 s^2 - m)/2 and the combination alpha beta^2 + beta alpha^2
    equal alpha beta when alpha + beta = 1, and the coefficient has real coefficients, so it is
    reflection symmetric at complex sample points.

What it does not check, and names by sorry: that the principal branch commutes with conjugation, the
identity theorem on the component of U, and the statement for every point. Those are in
r3-k1-data-real-identification.md. No outside source is used.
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


def cdot(u, v):
    out = (Rat(0), Rat(0))
    for a, b in zip(u, v):
        out = cadd(out, cmul(a, b))
    return out


def conjv(u):
    return tuple(cconj(a) for a in u)


def real(x):
    return (Rat(x), Rat(0))


def vreal(*xs):
    return tuple(real(x) for x in xs)


def Q(c, t, q, y):
    """Y'.Y' + 2 c t Y'.q + c^2 t^2 q.q, with c real, t complex."""
    yy = cdot(y, y)
    yq = cdot(y, q)
    qq = cdot(q, q)
    ct = cscale(t, c)
    return cadd(cadd(yy, cscale(cmul(ct, yq), 2)), cmul(cmul(ct, ct), qq))


REAL_PTS = [
    (vreal(Rat(1, 2), Rat(-1, 3), Rat(2)), vreal(3, 4, 12), real(Rat(1, 9))),
    (vreal(5, 0, Rat(-1, 4)), vreal(-2, Rat(5, 7), 1), real(Rat(1, 25))),
    (vreal(1, 1, 1), vreal(1, 1, 1), real(Rat(1, 49))),
]
CX_PTS = [
    (
        ((Rat(1, 2), Rat(1, 5)), (Rat(-1, 3), Rat(0)), (Rat(2), Rat(-1, 7))),
        ((Rat(3), Rat(1, 10)), (Rat(4), Rat(-1, 9)), (Rat(12), Rat(1, 3))),
        (Rat(1, 9), Rat(1, 30)),
    ),
    (
        ((Rat(0), Rat(1, 2)), (Rat(3, 4), Rat(1, 4)), (Rat(-1), Rat(0))),
        ((Rat(-2), Rat(1, 3)), (Rat(1), Rat(1, 8)), (Rat(5), Rat(-1, 2))),
        (Rat(1, 25), Rat(-1, 40)),
    ),
]
CS = [Rat(1, 3), Rat(-2, 3), Rat(1), Rat(-1, 2)]  # real c, any real


@theorem
def Q_is_the_squared_distance_and_positive_on_real_points():
    ok = True
    for q, y, t in REAL_PTS:
        for c in CS:
            v = tuple(cadd(a, cscale(cmul(t, b), c)) for a, b in zip(y, q))
            q_val = Q(c, t, q, y)
            ok = ok and q_val[1] == 0 and q_val[0] == cdot(v, v)[0] and q_val[0] > 0
    return ok


@theorem
def one_plus_w_is_a_positive_real_at_real_points():
    ok = True
    for q, y, t in REAL_PTS:
        yy = cdot(y, y)
        for c in CS:
            ratio = Q(c, t, q, y)[0] / yy[0]
            ok = ok and yy[0] > 0 and ratio > 0
    return ok


@theorem
def Q_commutes_with_conjugation():
    ok = True
    for q, y, t in CX_PTS:
        for c in CS:
            ok = ok and cconj(Q(c, t, q, y)) == Q(c, cconj(t), conjv(q), conjv(y))
    return ok


@theorem
def quadratic_coefficient_is_real_and_symmetric():
    """alpha beta (3 s^2 - m)/2 with s = Y'.q / Y'.Y', m = q.q / Y'.Y'; alpha = 3/7, beta = 4/7."""
    al, be = Rat(3, 7), Rat(4, 7)

    def coef(q, y):
        yy = cdot(y, y)
        inv = cscale(cconj(yy), 1 / (yy[0] ** 2 + yy[1] ** 2))
        s = cmul(cdot(y, q), inv)
        m = cmul(cdot(q, q), inv)
        return cscale(cadd(cscale(cmul(s, s), 3), cscale(m, -1)), al * be / 2)

    ok = al * be**2 + be * al**2 == al * be
    for q, y, _t in CX_PTS:
        ok = ok and cconj(coef(q, y)) == coef(conjv(q), conjv(y))
    return ok


@theorem
def the_analytic_steps():
    return (
        sorry(
            "the principal branch commutes with conjugation off the negative axis: "
            "conj((1+w)^(-1/2)) = (1+conj w)^(-1/2) when |w| <= 1/7"
        )
        and sorry(
            "identity theorem: two holomorphic functions on U that agree on a real ball agree on "
            "the component of U that contains the ball; every point of U is joined to a real ball by a segment"
        )
        and sorry("holomorphy of G = F / t^2 and that F(0) = F'(0) = 0 for all (q, Y'): proved in r2-g1-h21-data-exact-weights")
    )


@main
def show():
    print("exact checks only; the analytic steps are sorries")
