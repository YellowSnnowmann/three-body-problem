"""Lemma c4-t3-s2-l3: the exact algebra behind the Picard counterexample to "finitely many orphans".

The markdown file states and proves Theorem A: the Picard field on
V = {(t, x, v) : t (t - 1) x (x - 1) (x - t) != 0}, an algebraic D-variety over Q of dimension 3,

    t' = 1,  x' = v,
    v' = F(t, x, v) = 1/2 (1/x + 1/(x-1) + 1/(x-t)) v^2 - (1/t + 1/(t-1) + 1/(x-t)) v
                      + x (x-1) / (2 t (t-1) (x-t)),

(the sixth Painleve equation with parameters (0, 0, 0, 1/2)) has no nonconstant rational first
integral, and yet the union of its invariant algebraic curves is Zariski dense. With the
Jouanolou-Hrushovski-Ghys finiteness of invariant hypersurfaces it has infinitely many orphans.

What this program checks exactly (Fraction arithmetic, no float):
  1. The Picard-Fuchs identity  L_t h = d/dxi G,  h = r^(-1/2),  G = r^(1/2) / (2 (xi - t)^2),
     r = xi (xi - 1) (xi - t),  L = t (1 - t) d^2/dt^2 + (1 - 2t) d/dt - 1/4.
  2. Picard's reduction: along a curve x(t), with u = int_0^x h dxi,
     L u = t (1 - t) h (x'' - F(t, x, x')).  So x solves the field iff L u = 0.
  3. The operator L is unchanged by t -> 1 - t.
  4. The power series f0 = sum a_n t^n with (n+1)^2 a_{n+1} = (n+1/2)^2 a_n solves L f = 0
     (identity in n, so for every n), and a_n >= 1/(4n) (induction step as an identity in n).
  5. The curve x^2 = t, v = 1/(2x) is an invariant algebraic curve (one torsion curve, as a check).
Each of 1, 2, 3 and 5 is a polynomial identity after clearing denominators and is checked as such,
so it holds for all values, not on a sample.

Joins by reading (no program checks them; the md lists them in full):
  K1. Abel-Jacobi for E_t: y^2 = r(x), periods, lattice, torsion points algebraic over Q(t). Textbook.
  K2. Periods of dx/y solve L (from identity 1) and span its solutions (j(t) is not constant). Textbook.
  K3. Local monodromy of the period lattice is integral (H_1(E_t, Z) is a local system). Textbook.
  K4. Frobenius: a double indicial root gives a logarithmic solution. Textbook.
  K5. Jouanolou-Hrushovski-Ghys: no rational first integral => finitely many invariant
      hypersurfaces. Quoted (same status as in l2), not read.
  K6. Meromorphic dependence of the chart c -> (x_c(t0), x_c'(t0)) on c. Hand.
No float is used here. A separate float check of Picard's formula is described in the md (evidence only).
"""

from fractions import Fraction as Rat

from chemlean import *

# --- a small exact polynomial ring: dict from exponent tuples to Fractions ------------------------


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


def pmuls(*ps):
    r = ps[0]
    for p in ps[1:]:
        r = pmul(r, p)
    return r


def ppow(a, k, nv):
    r = const(1, nv)
    for _ in range(k):
        r = pmul(r, a)
    return r


def const(c, nv):
    return {(0,) * nv: Rat(c)} if c != 0 else {}


def var(i, nv):
    e = [0] * nv
    e[i] = 1
    return {tuple(e): Rat(1)}


def scale(a, c):
    return {m: v * c for m, v in a.items() if v * c != 0}


def pdiff(a, i):
    r = {}
    for m, v in a.items():
        if m[i] == 0:
            continue
        m2 = list(m)
        m2[i] -= 1
        r = padd(r, {tuple(m2): v * m[i]})
    return r


def sub(a, b):
    return padd(a, b, -1)


# --- 1. the Picard-Fuchs identity ------------------------------------------------------------------
# Variables (xi, t). h = s^-1 with s^2 = r.  dh/dt = 1/2 q s^-3,  d2h/dt2 = 3/4 q^2 s^-5, q = xi (xi - 1)
# (because dr/dt = -q).  dG/dxi = r_xi / (4 s (xi - t)^2) - s / (xi - t)^3.
# Multiply L_t h = dG/dxi by 4 s^5 (xi - t)^3 and use s^2 = r:
#   4 (xi - t)^3 [ t(1-t) 3/4 q^2 + (1-2t) 1/2 q r - r^2/4 ]  ==  r_xi r^2 (xi - t) - 4 r^3.

XI, T2 = var(0, 2), var(1, 2)
ONE2 = const(1, 2)
Q2 = pmul(XI, sub(XI, ONE2))
R2 = pmul(Q2, sub(XI, T2))
XMT2 = sub(XI, T2)


@theorem
def picard_fuchs_identity_for_the_legendre_integrand():
    """L_t (r^-1/2) = d/dxi ( r^1/2 / (2 (xi - t)^2) ), cleared of denominators; a polynomial identity."""
    t1mt = pmul(T2, sub(ONE2, T2))
    one_m_2t = sub(ONE2, scale(T2, 2))
    bracket = padd(
        padd(scale(pmuls(t1mt, Q2, Q2), Rat(3, 4)), scale(pmuls(one_m_2t, Q2, R2), Rat(1, 2))),
        scale(pmul(R2, R2), Rat(-1, 4)),
    )
    lhs = scale(pmul(ppow(XMT2, 3, 2), bracket), 4)
    rhs = sub(pmuls(pdiff(R2, 0), R2, R2, XMT2), scale(ppow(R2, 3, 2), 4))
    return lhs == rhs


# --- 2. Picard's reduction --------------------------------------------------------------------------
# Variables (t, x, v, a), a standing for x''.  Multiply the claimed identity
#   t(1-t)(h a + h_x v^2 + 2 h_t v) + (1-2t) h v + G = t(1-t) h (a - F)
# by s^3 (s^2 = r):  h s^3 = r,  h_x s^3 = -r_x / 2,  h_t s^3 = q / 2,  G s^3 = r^2 / (2 (x-t)^2).
# Then multiply by D = 2 t (t-1) x (x-1) (x-t)^2, which clears F and G.  Both sides are polynomials.

T, X, V4, A = (var(i, 4) for i in range(4))
ONE4 = const(1, 4)
Q4 = pmul(X, sub(X, ONE4))
R4 = pmul(Q4, sub(X, T))
XMT = sub(X, T)
TM1 = sub(T, ONE4)
T1MT = pmul(T, sub(ONE4, T))
DEN = scale(pmuls(T, TM1, X, sub(X, ONE4), XMT, XMT), 2)

# D * F, a polynomial: F = 1/2 (1/x + 1/(x-1) + 1/(x-t)) v^2 - (1/t + 1/(t-1) + 1/(x-t)) v + x(x-1)/(2t(t-1)(x-t))
_sum_x = padd(padd(pmuls(sub(X, ONE4), XMT), pmuls(X, XMT)), pmuls(X, sub(X, ONE4)))  # x(x-1)(x-t) * sum 1/.
_sum_t = padd(padd(pmuls(TM1, XMT), pmuls(T, XMT)), pmuls(T, TM1))  # t(t-1)(x-t) * sum 1/.
D_F = padd(
    padd(
        pmuls(_sum_x, pmuls(T, TM1, XMT), V4, V4),  # D * 1/2 * sum_x/(x(x-1)(x-t)) v^2
        scale(pmuls(_sum_t, X, sub(X, ONE4), XMT, V4), -2),  # D * -(sum_t/(t(t-1)(x-t))) v
    ),
    pmuls(X, sub(X, ONE4), X, sub(X, ONE4), XMT),  # D * x(x-1)/(2t(t-1)(x-t))
)


@theorem
def picard_reduction_turns_the_field_into_the_picard_fuchs_operator():
    """L u = t(1-t) h (x'' - F) along any curve, with u = int_0^x h: the identity times s^3 * D."""
    left = padd(
        padd(
            pmuls(DEN, T1MT, padd(padd(pmul(R4, A), scale(pmuls(pdiff(R4, 1), V4, V4), Rat(-1, 2))), pmul(Q4, V4))),
            pmuls(DEN, sub(ONE4, scale(T, 2)), R4, V4),
        ),
        pmuls(T, TM1, X, sub(X, ONE4), R4, R4),  # DEN * r^2 / (2 (x-t)^2)
    )
    right = pmuls(T1MT, R4, sub(pmul(DEN, A), D_F))
    return left == right


# --- 3. symmetry t -> 1 - t of L ---------------------------------------------------------------------


@theorem
def the_picard_fuchs_operator_is_symmetric_under_t_to_one_minus_t():
    """With s = 1 - t: t(1-t) = s(1-s), and (1-2t) d/dt = (1-2s) d/ds since d/dt = -d/ds."""
    S = var(0, 1)
    one = const(1, 1)
    t_of_s = sub(one, S)
    same_leading = pmul(t_of_s, sub(one, t_of_s)) == pmul(S, sub(one, S))
    same_first = scale(sub(one, scale(t_of_s, 2)), -1) == sub(one, scale(S, 2))
    return same_leading and same_first


# --- 4. the holomorphic solution at t = 0 and its growth ------------------------------------------------
# Coefficient of t^n in L(sum a_k t^k) is (n+1) n a_{n+1} + (n+1) a_{n+1} - (n(n-1) + 2n + 1/4) a_n.
# Both brackets are polynomials in n; checked as identities in n, so for every n.


@theorem
def the_frobenius_recurrence_holds_for_every_n():
    """(n+1)n + (n+1) = (n+1)^2 and n(n-1) + 2n + 1/4 = (n + 1/2)^2 as polynomials in n.
    The indicial polynomial at t = 0 (n = -1 shift of the first) is r^2: a double root (K4)."""
    N = var(0, 1)
    one = const(1, 1)
    n1 = padd(N, one)
    first = padd(pmul(n1, N), n1) == pmul(n1, n1)
    nh = padd(N, const(Rat(1, 2), 1))
    second = padd(padd(pmul(N, sub(N, one)), scale(N, 2)), const(Rat(1, 4), 1)) == pmul(nh, nh)
    return first and second


@theorem
def central_binomial_lower_bound_induction_step():
    """b_n = C(2n, n) / 4^n, a_n = b_n^2, b_{n+1} = b_n (2n+1)/(2n+2).  If a_n >= 1/(4n) then
    a_{n+1} >= 1/(4(n+1)) because (2n+1)^2 (n+1) - 4n(n+1)^2 = n + 1 > 0 (identity in n).
    Base: a_1 = 1/4.  So a_n >= 1/(4n), sum a_n diverges, f0(s) -> infinity as s -> 1-."""
    N = var(0, 1)
    one = const(1, 1)
    n1 = padd(N, one)
    tn1 = padd(scale(N, 2), one)
    step = sub(pmuls(tn1, tn1, n1), scale(pmuls(N, n1, n1), 4)) == n1
    base = (Rat(1, 2)) ** 2 >= Rat(1, 4)
    return step and base


# --- 5. one torsion curve, exactly ------------------------------------------------------------------


def F_value(t, x, v):
    return (
        Rat(1, 2) * (1 / x + 1 / (x - 1) + 1 / (x - t)) * v * v
        - (1 / t + 1 / (t - 1) + 1 / (x - t)) * v
        + x * (x - 1) / (2 * t * (t - 1) * (x - t))
    )


@theorem
def the_curve_x_squared_equals_t_is_invariant():
    """On x = s, t = s^2, v = 1/(2s): v' = dv/ds / (dt/ds) = -1/(4 s^3), and F(s^2, s, 1/(2s)) is the same.
    Multiplying by D = 8 s^3 * s (s-1) (s-s^2) * s^2 (s^2-1) (degree 11, nonzero at the points used) makes
    both sides polynomials in s of degree at most 8 (each denominator of F divides D). So checking it at
    12 distinct admissible rational s proves it for all s."""
    pts = [Rat(k, 7) for k in range(2, 30) if Rat(k, 7) not in (0, 1, -1)][:12]
    return all(F_value(s * s, s, 1 / (2 * s)) == -1 / (4 * s**3) for s in pts)


# --- named unshown steps (see the markdown file) ---------------------------------------------------


@theorem
def periods_span_the_picard_fuchs_solutions_and_torsion_is_algebraic():
    """K1, K2: the periods of dx/y on E_t solve L (from identity 1, since G is a rational function on E_t)
    and are independent (j(t) = 256 (t^2-t+1)^3 / (t^2 (t-1)^2) is not constant); the torsion points of E_t
    are algebraic over Q(t). Textbook, not read here."""
    return sorry("Abel-Jacobi, period lattice, algebraic torsion points of E_t; textbook")


@theorem
def local_monodromy_at_zero_and_one_is_integral_unipotent_with_different_fixed_lines():
    """K3, K4 with theorems 3 and 4 above: integral because H_1(E_t, Z) is a local system; unipotent and
    not the identity from the double indicial root; fixed lines differ because f0(t) -> 1 and
    f0(1 - t) -> infinity as t -> 0+. The assembly is a hand argument in the md."""
    return sorry("integral local monodromy (local system) and Frobenius log solution; textbook plus hand")


@theorem
def the_picard_field_has_no_nonconstant_rational_first_integral():
    """Theorem A(i) of the md: transvection density argument on the chart c -> (x_c, x_c'). Hand proof.
    Uses theorems 1 to 4, the two sorries above and K6."""
    return sorry("hand proof in the md (Theorem A(i)); not checked by a program")


@theorem
def the_torsion_curves_are_zariski_dense_and_infinitely_many_are_orphans():
    """Theorem A(ii, iii) of the md. Density by the chart and Q^2 dense in R^2 (hand). Orphans need K5
    (Jouanolou-Hrushovski-Ghys), quoted, not read."""
    return sorry("density hand proof; finiteness of invariant hypersurfaces quoted (K5)")


@theorem
def three_body_level_has_finitely_many_orphans():
    """OPEN, and NOT a consequence of 'no rational first integral' plus JHG (Theorem A refutes that
    implication). The corrected l3 for the three-body field on M_c."""
    return sorry("open: finiteness of orphans for the lifted three-body field on M_c (statement O_3b)")


# Prints:
#
#     Picard field: x^2 = t is an invariant curve; L u = t(1-t) h (x'' - F)
#
@main
def report():
    print("Picard field: x^2 = t is an invariant curve; L u = t(1-t) h (x'' - F)")
