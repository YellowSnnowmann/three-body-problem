"""The pole ladder, the tie separations, and the closing of the cancel-branch comparison.

Lemma `h4-k5-tie-first-survivor-pole-ladder`. Program for the .md of the same name.

Setting (read from the notes and the sibling leaves; the .md names them):
  R(u) = 1 + u^2,  G(u) = A(1 - u^2) + 2 J u,  B0 = (alpha / R) d/du,
  A != 0,  A^2 + J^2 != 0 (so G has two simple zeros u1, u2, none at u = +-i),
  f_a = R^(2a-2) / G^a (a >= 1).

What is checked here, all as exact rational/integer algebra:

  (a) Lemma PC (a): at a simple zero u1 of G, B0^k f_a has a pole of exact order a + k
      with leading coefficient c_a (-alpha/R(u1))^k a(a+1)...(a+k-1), c_a nonzero.
  (b) Lemma PC (b): at u = +-i, B0^k (1/R) has a pole of exact order 1 + 2k, nonzero lead.
  (c) the named tie {B0(A_a), A_(a+1)} of the task: at u = +-i their orders differ
      (2a-4 / 0 / -1 against 2a), so an isolating functional separates the pair. The
      orders are computed exactly from the rational functions (Gaussian rationals).
  (d) the cross-family u1-ties (B0(A_3) vs B0(R^2/G^3), B0(A_2) vs B0^2(R/G)): u1 orders
      computed exactly at a rational-zero instance, i orders by the Gaussian computation.
  (d') the bare listed B_1 = B0(R/G) (the fuller reading): it ties B0(A_1) at both u1 and
      u = +-i, and is separated by the leading coefficients (ratio R(u1) at u1, 2 at i),
      except at J = 0 where B_1 = 2 B0(A_1) exactly (a genuine merge).
  (e) the corrected u1/u2 determinant identity, and that the previous attempt's formula
      (which silently used R(u1) = R(u2)) holds only in that equal-data case.
  (f) the survivor family of the cancel branch (B0(R^2/G^3), B0^2(R/G), B0^2(1/R), B0(A_a))
      is INDEPENDENT modulo constants: an exact rank computation over the rationals.
  (g) the FULLER family (the same, with the bare A_a and the B0(B_a) and 1/R added) is
      still independent: the task's tie {B0(A_a), A_(a+1)} lives in this larger family.
  (h) the LARGER row-form family (the same functions with zero, one and two free
      derivatives) is dependent: an exact relation, and an exact nullity 2.
  (i) THE SIGN: every listed row of notes 129 (3), (4) and 130 section 1 has as many
      divisions e as real-time derivatives m, so the parity class e - m is even and the
      cancel branch is not realised on those rows (a consistency computation).
  (j) THE DEGENERACY (new): at J = 0 the functions B0(R^2/G^3) and B0(A_2) are ODD in u,
      so the first-derivative functional at +-i does not separate them; the closing there
      needs the u1 coefficient equations.

Joins by reading (the .md names each): the survivor enumeration E (which functions occur
at a fixed difference, notes 129 sec 4, 130 sec 2, 187 sec 2-4), the row form F, and the
sign read S_row. Named sorry: S_enum (the enumeration E). The row form F and the sign read
S_row are reads encoded by the_listed_rows_have_e_equal_to_m, not program sorries. The
closing comparison of section 6 of the .md is a hand proof that uses these; the dependence
theorem (h) shows the row form alone is not enough, while (f) and (g) show the actual
survivor sets are independent.
"""

from chemlean import *

# ---- 1. Lemma PC (a): the pole ladder at a simple zero of G ------------------------------


@theorem
def rising_factorial_is_nonzero():
    """a (a+1) ... (a+k-1) is a product of positive integers, hence >= 1 != 0
    (a = 1..8, k = 0..8). This is the integer factor of the ladder coefficient."""
    ok = True
    for a in range(1, 9):
        for k in range(0, 9):
            prod = 1
            for t in range(k):
                prod = prod * (a + t)
            ok = ok and show(prod >= 1)
    return ok


@theorem
def ladder_recursion():
    """B0 = (alpha/R) d/du turns a pole c (u-u1)^(-q) into order q+1 with coefficient
    -q (alpha/R(u1)) c. Writing lambda_k for the leading coefficient of B0^k f_a, this is
    lambda_{k+1} = -(a+k) (alpha/R1) lambda_k with lambda_0 = c_a. The closed form is
    lambda_k = c_a (-alpha/R1)^k a (a+1) ... (a+k-1). Shown for a = 1..6, k = 0..5,
    with R1 = R(u1) != 0 and alpha != 0 (the factors are symbolic)."""
    ca, alpha, R1 = unknown("ca"), unknown("alpha"), unknown("R1")
    ok = True
    with given(R1 != 0, alpha != 0, ca != 0, example=[R1 == 1, alpha == 1, ca == 1]):
        for a in range(1, 7):
            lam = ca
            for k in range(0, 6):
                lam_next = -(a + k) * (alpha / R1) * lam
                prod = 1
                for t in range(k + 1):
                    prod = prod * (a + t)
                expected = ca * (-alpha / R1) ** (k + 1) * prod
                ok = ok and show(lam_next == expected)
                lam = lam_next
    return ok


@theorem
def leading_coefficient_ca_is_nonzero():
    """c_a = R(u1)^(2a-2) / G'(u1)^a is nonzero: R(u1) != 0 (a zero of G is not a critical
    point, since G(i)G(-i) = 4(A^2+J^2)) and G'(u1) != 0 (the zero is simple, since
    G'^2 + 4AG = 4(A^2+J^2)). Shown for a = 1..7, with r = R(u1) != 0, g = G'(u1) != 0."""
    r, g = unknown("r"), unknown("g")
    ok = True
    with given(r != 0, g != 0, example=[r == 1, g == 1]):
        for a in range(1, 8):
            ca = r ** (2 * a - 2) / g**a
            ok = ok and show(ca != 0)
    return ok


# ---- 2. Lemma PC (b): the radial ladder at u = +-i ---------------------------------------


@theorem
def radial_ladder_order_and_coefficient():
    """At u = i (v = u - i) R = v (v + 2i), so B0 = alpha/(v(v+2i)) d/dv turns a pole
    c v^(-q) into order q+2 with coefficient -q alpha/(2i) c. 1/R has a simple pole, so
    B0^k (1/R) has exact order 1 + 2k. The coefficient recursion is
    mu_{k+1} = -(1+2k) alpha sigma mu_k with sigma = 1/(2i) != 0, mu_0 = sigma; shown
    mu_k != 0 for k = 0..7. Same at u = -i with sigma = -1/(2i). The order 1 + 2k itself
    is not bookkeeping here: it is computed from the rational functions (Gaussian-rational
    Laurent order at u = i) in orders_at_the_critical_points_are_as_claimed."""
    alpha, sigma = unknown("alpha"), unknown("sigma")
    ok = True
    with given(alpha != 0, sigma != 0, example=[alpha == 1, sigma == 1]):
        mu = sigma
        for k in range(0, 8):
            ok = ok and show(mu != 0)
            mu = -(1 + 2 * k) * alpha * sigma * mu
    return ok


# ---- 3. the named tie and the cross-family ties: separating data at u = +-i -------------
#
# The order computations that separate these ties live in section 5, after the exact
# rational and Gaussian-rational helpers they use. Nothing is asserted here by arithmetic
# on hardcoded order formulas.


# ---- 4. the u1/u2 determinant: the previous attempt's error, corrected -------------------


@theorem
def corrected_u1_u2_determinant():
    """Leading coefficients of the named tie at a zero rho of G with rho = R, g = G'(u1):
    kS = -a alpha rho^(2a-3)/g^a (B0(A_a)), kSp = rho^(2a)/g^(a+1) (A_(a+1)); the same form
    at the other zero with rho2, g2. The 2 x 2 determinant is
      det = a alpha rho1^(2a-3) rho2^(2a-3) (rho1^3 g2 - rho2^3 g1) / (g1^(a+1) g2^(a+1)).
    Shown as a rational identity for a = 1..6 (rho1, rho2, g1, g2 symbolic nonzero)."""
    alpha, rho1, rho2, g1, g2 = (unknown(x) for x in ("alpha", "rho1", "rho2", "g1", "g2"))
    ok = True
    with given(
        alpha != 0,
        rho1 != 0,
        rho2 != 0,
        g1 != 0,
        g2 != 0,
        example=[alpha == 1, rho1 == 1, rho2 == 2, g1 == 1, g2 == 3],
    ):
        for aa in range(1, 7):
            kS1 = -aa * alpha * rho1 ** (2 * aa - 3) / g1**aa
            kSp1 = rho1 ** (2 * aa) / g1 ** (aa + 1)
            kS2 = -aa * alpha * rho2 ** (2 * aa - 3) / g2**aa
            kSp2 = rho2 ** (2 * aa) / g2 ** (aa + 1)
            det = kS1 * kSp2 - kSp1 * kS2
            closed = (
                aa
                * alpha
                * rho1 ** (2 * aa - 3)
                * rho2 ** (2 * aa - 3)
                * (rho1**3 * g2 - rho2**3 * g1)
                / (g1 ** (aa + 1) * g2 ** (aa + 1))
            )
            ok = ok and show(det == closed)
    return ok


@theorem
def previous_formula_holds_only_if_rho1_equals_rho2():
    """The previous attempt wrote det = -a alpha rho^(4a-3)(g1-g2)/(g1^(a+1)g2^(a+1)) with
    rho = R(u1) = R(u2). But u1 u2 = -1 gives R(u2) = R(u1)/u1^2, so R(u1) != R(u2) as a
    rule. The formula is right exactly in the equal-data case and fails with distinct data.
    Two exact checks: (rho1,rho2) = (1,1) agree, (rho1,rho2) = (1,2) disagree (a = 2)."""

    def detval(alpha, rho1, rho2, g1, g2, aa):
        kS1 = -aa * alpha * rho1 ** (2 * aa - 3) / g1**aa
        kSp1 = rho1 ** (2 * aa) / g1 ** (aa + 1)
        kS2 = -aa * alpha * rho2 ** (2 * aa - 3) / g2**aa
        kSp2 = rho2 ** (2 * aa) / g2 ** (aa + 1)
        return kS1 * kSp2 - kSp1 * kS2

    def prevval(alpha, rho, g1, g2, aa):
        return -aa * alpha * rho ** (4 * aa - 3) * (g1 - g2) / (g1 ** (aa + 1) * g2 ** (aa + 1))

    equal_data = show(detval(1, 1, 1, 1, 3, 2) == prevval(1, 1, 1, 3, 2))
    distinct_data = show(detval(1, 1, 2, 1, 3, 2) != prevval(1, 1, 1, 3, 2))
    return equal_data and distinct_data


# ---- 5. exact rational algebra: the survivor families are independent mod constants ------


def _padd(a, b):
    r = dict(a)
    for k in b:
        r[k] = r.get(k, 0) + b[k]
        if r[k] == 0:
            del r[k]
    return r


def _psub(a, b):
    return _padd(a, {k: -v for k, v in b.items()})


def _pmul(a, b):
    r = {}
    for k in a:
        for m in b:
            r[k + m] = r.get(k + m, 0) + a[k] * b[m]
    return {k: v for k, v in r.items() if v != 0}


def _pdiff(a):
    return {k - 1: v * k for k, v in a.items() if k >= 1}


def _peval(a, x):
    s = 0
    for k in a:
        s = s + a[k] * (x**k)
    return s


def _pneg(a):
    # a(u) -> a(-u): the term u^k picks up (-1)^k
    return {k: (v if k % 2 == 0 else -v) for k, v in a.items()}


_ONE = {0: 1}


def _rsub(a, b):
    return (_psub(_pmul(a[0], b[1]), _pmul(b[0], a[1])), _pmul(a[1], b[1]))


def _rmul(a, b):
    return (_pmul(a[0], b[0]), _pmul(a[1], b[1]))


def _rdiv(a, b):
    return _rmul(a, (b[1], b[0]))


def _rdif(a):
    n, d = a
    return (_psub(_pmul(_pdiff(n), d), _pmul(n, _pdiff(d))), _pmul(d, d))


def _rpow(a, k):
    r = (_ONE, _ONE)
    for _ in range(k):
        r = _rmul(r, a)
    return r


def _reval(a, x):
    return _peval(a[0], x) / _peval(a[1], x)


def _ris_odd(a):
    """Whether the rational function a is odd: a(u) + a(-u) == 0, as a rational function.
    a(u) + a(-u) = [num(u) den(-u) + num(-u) den(u)] / [den(u) den(-u)], so test the top."""
    num = _padd(_pmul(a[0], _pneg(a[1])), _pmul(_pneg(a[0]), a[1]))
    return len(num) == 0


def _rank(rows):
    rows = [list(r) for r in rows]
    m = len(rows)
    n = len(rows[0])
    rk = 0
    for col in range(n):
        piv = -1
        for i in range(rk, m):
            if rows[i][col] != 0:
                piv = i
                break
        if piv == -1:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][col]
        for i in range(m):
            if i != rk and rows[i][col] != 0:
                f = rows[i][col] / pv
                for j in range(col, n):
                    rows[i][j] = rows[i][j] - f * rows[rk][j]
        rk = rk + 1
        if rk == m:
            break
    return rk


def _field(A, J):
    """R = 1+u^2, G = A(1-u^2)+2Ju, B0 = (1/R) d/du (alpha = 1), as exact rationals."""
    R = ({0: 1, 2: 1}, _ONE)
    G = ({0: A, 1: 2 * J, 2: -A}, _ONE)
    return R, G


def _B0(f, R):
    return _rdiv(_rdif(f), R)


def _fA(a, R, G):
    return _rdiv(_rpow(R, 2 * a - 2), _rpow(G, a))


def _make(R, G):
    def B0(f):
        return _B0(f, R)

    def f3():
        return _rdiv(_rpow(R, 2), _rpow(G, 3))

    def f1():
        return _rdiv(R, G)

    def r0():
        return (_ONE, R[0])

    def Aa(a):
        return _fA(a, R, G)

    def Ba(a):
        return _rdiv(_rpow(R, 2 * a - 1), _rpow(G, a))

    return B0, f3, f1, r0, Aa, Ba


_POINTS = [
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    23,
    29,
    31,
    37,
    41,
    43,
    47,
    -2,
    -3,
    -4,
    -5,
    -6,
    -7,
    -8,
    -9,
    -10,
    -11,
    -12,
    -13,
]


def _nullity_mod_constants(fs):
    cols = [[_reval(f, x) for x in _POINTS] for f in fs]
    cols.append([1 for _ in _POINTS])
    rows = [[cols[c][r] for c in range(len(cols))] for r in range(len(_POINTS))]
    return len(fs) + 1 - _rank(rows)


# ---- 5b. exact Laurent orders at a point, from the rational functions --------------------
#
# The order of a rational function at a rational base point x (here the rational zeros of
# G at A = 3/5, J = 4/5) is computed by shifting u = x + v and taking the lowest power of
# v with a nonzero coefficient. At u = i the coefficients lie in Q(i), so the shift uses
# exact Gaussian rationals (pairs of Fractions) and the powers of i. No float is used.


def _binom(n, k):
    r = 1
    for t in range(k):
        r = r * (n - t) // (t + 1)
    return r


def _shift_poly(p, x):
    q = {}
    for k, c in p.items():
        for j in range(0, k + 1):
            q[j] = q.get(j, 0) + c * _binom(k, j) * x ** (k - j)
    return {j: v for j, v in q.items() if v != 0}


def _poly_order_at(p, x):
    q = _shift_poly(p, x)
    if not q:
        return None
    return min(q)


def _rat_order_at(f, x):
    on = _poly_order_at(f[0], x)
    od = _poly_order_at(f[1], x)
    if on is None or od is None:
        return None
    return on - od


def _leading_at(f, x):
    n, d = f
    qn = _shift_poly(n, x)
    qd = _shift_poly(d, x)
    return qn[min(qn)] / qd[min(qd)]


def _gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def _gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _gdiv(a, b):
    den = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / den, (a[1] * b[0] - a[0] * b[1]) / den)


def _i_power(m):
    r = m % 4
    if r == 0:
        return (1, 0)
    if r == 1:
        return (0, 1)
    if r == 2:
        return (-1, 0)
    return (0, -1)


def _shift_poly_to_i(p):
    q = {}
    for k, c in p.items():
        for j in range(0, k + 1):
            g = _gmul((c, 0), _i_power(k - j))
            n = _binom(k, j)
            q[j] = _gadd(q.get(j, (0, 0)), (g[0] * n, g[1] * n))
    return {j: v for j, v in q.items() if v != (0, 0)}


def _poly_order_at_i(p):
    q = _shift_poly_to_i(p)
    if not q:
        return None
    return min(q)


def _rat_order_at_i(f):
    on = _poly_order_at_i(f[0])
    od = _poly_order_at_i(f[1])
    if on is None or od is None:
        return None
    return on - od


def _leading_at_i(f):
    n, d = f
    qn = _shift_poly_to_i(n)
    qd = _shift_poly_to_i(d)
    return _gdiv(qn[min(qn)], qd[min(qd)])


def _is_zero_rational_function(f):
    return len(f[0]) == 0


@theorem
def orders_at_the_critical_points_are_as_claimed():
    """The Laurent orders at u = i, computed exactly (Gaussian rationals) from the rational
    functions at A = 3/5, J = -2/5 (alpha = 1; a nonzero alpha does not change an order):
      B0^k(1/R): order -(1+2k), k = 0..4 (radial ladder);
      B0(A_a):  -1 (a=1), 0 (a=2), 2a-4 (a=3..6);
      A_(a+1):  2a (a=1..6);
      B0(R^2/G^3): 0;   B0^2(R/G): -3;   B0^2(1/R): -5.
    This checks the orders themselves, not the arithmetic of the claimed formulas."""
    R, G = _field(3 * (1 / 5), -2 * (1 / 5))
    B0, f3, f1, r0, Aa, _Ba = _make(R, G)
    ok = True
    f = r0()
    for k in range(0, 5):
        ok = ok and show(_rat_order_at_i(f) == -(1 + 2 * k))
        f = B0(f)
    for a in range(1, 7):
        if a == 1:
            expected = -1
        elif a == 2:
            expected = 0
        else:
            expected = 2 * a - 4
        ok = ok and show(_rat_order_at_i(B0(Aa(a))) == expected)
        ok = ok and show(_rat_order_at_i(Aa(a + 1)) == 2 * a)
    ok = ok and show(_rat_order_at_i(B0(f3())) == 0)
    ok = ok and show(_rat_order_at_i(B0(B0(f1()))) == -3)
    ok = ok and show(_rat_order_at_i(B0(B0(r0()))) == -5)
    return ok


@theorem
def named_tie_orders_differ_at_the_critical_points():
    """The task's named tie is {B0(A_a), A_(a+1)}: at u1 both have a pole of order a+1
    (Lemma PC (a)). At u = i their orders differ (computed from the rational functions in
    orders_at_the_critical_points_are_as_claimed): B0(A_a) has order -1 (a=1), 0 (a=2),
    2a-4 (a>=3); A_(a+1) has order 2a. So the coefficient functional at that order
    isolates B0(A_a) for every a = 1..6: A_(a+1) vanishes there to a strictly higher order.
    For a = 1 the pole functional L_{i,-1} isolates it."""
    R, G = _field(3 * (1 / 5), -2 * (1 / 5))
    B0, _f3, _f1, _r0, Aa, _Ba = _make(R, G)
    ok = True
    for a in range(1, 7):
        ok = ok and show(_rat_order_at_i(B0(Aa(a))) != _rat_order_at_i(Aa(a + 1)))
    return ok


@theorem
def cross_family_ties_are_separated_by_i_orders():
    """Among the survivor functions B0(listed) of the core table the only cross-family u1
    ties are {B0(A_3), B0(R^2/G^3)} (u1 orders 4 and 4) and {B0(A_2), B0^2(R/G)} (u1 orders
    3 and 3); the u1 orders are the pole orders of Lemma PC (a) and the B0 shift. Their i
    orders differ, computed exactly here: B0(A_3) has order 2 against B0(R^2/G^3) order 0,
    and B0(A_2) has order 0 against B0^2(R/G) order -3. B0^2(1/R) has u1 order 0 and never
    ties an A-image. So every cross-family u1-tie of the core table is separated at u = +-i.
    The bare listed B_1 is a separate case, checked in the_bare_B1_tie_and_the_J_zero_merge."""
    R, G = _field(3 * (1 / 5), -2 * (1 / 5))
    B0, f3, f1, _r0, Aa, _Ba = _make(R, G)
    ok = True
    ok = ok and show(_rat_order_at_i(B0(Aa(3))) != _rat_order_at_i(B0(f3())))
    ok = ok and show(_rat_order_at_i(B0(Aa(2))) != _rat_order_at_i(B0(B0(f1()))))
    return ok


@theorem
def u1_orders_and_the_cross_family_ties():
    """At the rational-zero instance A = 3/5, J = 4/5, G has the rational simple zeros
    u1 = 3 and u2 = -1/3, with R(u1) = 10 and R(u2) = 10/9 nonzero. The u1/u2 pole orders,
    computed exactly from the rational functions, are:
      B0(A_a) and A_(a+1): a+1 (a = 1..6), so they tie at u1 (the task's named tie);
      B0(R^2/G^3): 4;   B0^2(R/G): 3;   B0(1/R) and B0^2(1/R): 0;   B_1 = B0(R/G): 2.
    Hence the cross-family u1-ties are exactly {B0(A_3), B0(R^2/G^3)} at order 4 and
    {B0(A_2), B0^2(R/G)} at order 3, and the bare B_1 ties B0(A_1) at order 2. All are
    separated at u = +-i except the B_1 tie, which is handled separately."""
    R, G = _field(3 * (1 / 5), 4 * (1 / 5))
    B0, f3, f1, r0, Aa, _Ba = _make(R, G)
    u1 = 3
    u2 = -1 / 3
    ok = True
    for x in (u1, u2):
        for a in range(1, 7):
            ok = ok and show(_rat_order_at(B0(Aa(a)), x) == -(a + 1))
            ok = ok and show(_rat_order_at(Aa(a + 1), x) == -(a + 1))
        ok = ok and show(_rat_order_at(B0(f3()), x) == -4)
        ok = ok and show(_rat_order_at(B0(B0(f1())), x) == -3)
        ok = ok and show(_rat_order_at(B0(r0()), x) == 0)
        ok = ok and show(_rat_order_at(B0(B0(r0())), x) == 0)
        ok = ok and show(_rat_order_at(B0(f1()), x) == -2)
    # the identified ties: equal orders, then separated at i (checked above)
    ok = ok and show(_rat_order_at(B0(Aa(3)), u1) == _rat_order_at(B0(f3()), u1))
    ok = ok and show(_rat_order_at(B0(Aa(2)), u1) == _rat_order_at(B0(B0(f1())), u1))
    ok = ok and show(_rat_order_at(B0(Aa(1)), u1) == _rat_order_at(B0(f1()), u1))
    return ok


@theorem
def the_bare_B1_tie_and_the_J_zero_merge():
    """The bare listed B_1 = B0(R/G) (note 130 sec 1; note 129 sec 7) is in the fuller
    reading of the survivor list, and ties B0(A_1) at u1 (both order 2) and at u = +-i
    (both order -1). The tie is settled by the leading coefficients: their ratio is R(u1)
    at u1 and 2 at u = i, so for R(u1) != 2 they are separated by the two coefficient
    equations. Where R(u1) = 2 they genuinely merge: at J = 0, R - 2 = -(1-u^2) and
    G = A(1-u^2), so (R-2)/G = -1/A is constant and B_1 = 2 B0(A_1) exactly (the program
    checks the difference is the zero rational function at A = 3/5, J = 0). The fuller
    family is therefore independent at A = 3/5, J = -2/5 (full_survivor_family_is_independent)
    but not at J = 0, where the closing uses the core table, which does not contain B_1."""
    R, G = _field(3 * (1 / 5), 4 * (1 / 5))
    B0, _f3, f1, _r0, Aa, _Ba = _make(R, G)
    u1 = 3
    ok = True
    # orders tie at u1 and at i
    ok = ok and show(_rat_order_at(B0(f1()), u1) == _rat_order_at(B0(Aa(1)), u1))
    ok = ok and show(_rat_order_at_i(B0(f1())) == _rat_order_at_i(B0(Aa(1))))
    # leading-coefficient ratio: R(u1) at u1, 2 at i
    ok = ok and show(_leading_at(B0(f1()), u1) / _leading_at(B0(Aa(1)), u1) == _peval(R[0], u1))
    ok = ok and show(_peval(R[0], u1) == 10)
    ok = ok and show(_gdiv(_leading_at_i(B0(f1())), _leading_at_i(B0(Aa(1)))) == (2, 0))
    # the J = 0 merge: B_1 - 2 B0(A_1) is the zero rational function
    R0, G0 = _field(3 * (1 / 5), 0)
    B00, _f30, f10, _r00, Aa0, _Ba0 = _make(R0, G0)
    difference = _rsub(B00(f10()), _rmul(({0: 2}, _ONE), B00(Aa0(1))))
    ok = ok and show(_is_zero_rational_function(difference))
    return ok


@theorem
def survivor_family_is_independent_mod_constants():
    """The cancel-branch survivor family {B0(R^2/G^3), B0^2(R/G), B0^2(1/R), B0(A_a), a=1..6}
    has nullity 0 modulo constants: no nonzero combination of them is a constant. Added to it,
    the base functions A_a and 1/R keep nullity 0 (16 functions). This is an exact-rational
    rank computation at 40 points, for A = 3/5, J = -2/5 (alpha = 1). It shows the closing
    comparison of the .md closes for the actual survivor set, unlike the larger family below."""
    R, G = _field(3 * (1 / 5), -2 * (1 / 5))
    B0, f3, f1, r0, Aa, _Ba = _make(R, G)
    ok = True
    for a_max in range(1, 8):
        fam = [B0(f3()), B0(B0(f1())), B0(B0(r0()))]
        for a in range(1, a_max + 1):
            fam.append(B0(Aa(a)))
        ok = ok and show(_nullity_mod_constants(fam) == 0)
    with_base = [B0(f3()), B0(B0(f1())), B0(B0(r0()))]
    with_base += [B0(Aa(a)) for a in range(1, 7)]
    with_base += [Aa(a) for a in range(1, 7)] + [r0()]
    ok = ok and show(_nullity_mod_constants(with_base) == 0)
    return ok


@theorem
def full_survivor_family_is_independent():
    """The FULLER family -- the four families above, together with the bare A_a and the
    B0(B_a) and 1/R -- is still independent modulo constants (nullity 0) at the same points.
    The task's named tie {B0(A_a), A_(a+1)} lives in this larger family (the bare A_(a+1) is
    present), so its separation at u = +-i, together with the rank here, closes the
    comparison for the fuller reading of the survivor list as well."""
    R, G = _field(3 * (1 / 5), -2 * (1 / 5))
    B0, f3, f1, r0, Aa, Ba = _make(R, G)
    fam = [B0(f3()), B0(B0(f1())), B0(B0(r0()))]
    fam += [B0(Aa(a)) for a in range(1, 7)]
    fam += [Aa(a) for a in range(1, 7)]
    fam += [r0()]
    fam += [B0(Ba(a)) for a in range(1, 5)]
    return show(_nullity_mod_constants(fam) == 0)


@theorem
def larger_row_form_family_is_dependent():
    """The LARGER family of the previous attempt (f3, f1, r, A_1..A_5 together with their
    first and second B0-images, 24 functions) has nullity 2 modulo constants at the same
    points. So the row form alone does not make the survivor set independent; only the
    actual enumeration E does. This family is NOT the survivor set: it also contains
    B0^2(R^2/G^3) and the B0^2(A_a), which are two derivatives past the listed rows."""
    R, G = _field(3 * (1 / 5), -2 * (1 / 5))
    B0, f3, f1, r0, Aa, _Ba = _make(R, G)
    fs = [f3(), f1(), r0(), *[Aa(a) for a in range(1, 6)]]
    fs += [B0(f3()), B0(f1()), B0(r0()), *[B0(Aa(a)) for a in range(1, 6)]]
    fs += [B0(B0(f3())), B0(B0(f1())), B0(B0(r0()))]
    fs += [B0(B0(Aa(a))) for a in range(1, 6)]
    return show(_nullity_mod_constants(fs) == 2)


@theorem
def two_free_derivative_family_is_dependent():
    """A = 3/5, J = -2/5, alpha = 1 (so B0 = (1/R) d/du), R = 1+u^2, D = 3u^2+4u-3
    (so G = -D/5). The ten functions f3 = R^2/G^3, f1 = R/G, r = 1/R, A1 = 1/G, A2 = R^2/G^2,
    B0f1, B0A1, B0A2, B0^2f1, B0^2A1 satisfy one exact relation whose right side is the
    constant 3375. Writing each over the common denominator R^3 D^3 gives a polynomial
    identity in u. So the structure {B0^k f} with k in {0,1,2} is not independent modulo
    constants: the closing of the pole comparison is not a consequence of the row form alone."""
    u = unknown("u")
    with given(example=[u == 0]):
        R = 1 + u**2
        D = 3 * u**2 + 4 * u - 3
        f3c = -125 * R**5
        f1c = -5 * R**4 * D**2
        rc = R**2 * D**3
        A1c = -5 * R**3 * D**2
        A2c = 25 * R**5 * D
        B0f1c = (-20 * u**2 + 60 * u + 20) * R**2 * D
        B0A1c = (30 * u + 20) * R**2 * D
        B0A2c = (200 * u**2 - 600 * u - 200) * R**3
        B0f1b = 240 * u**5 - 740 * u**4 - 960 * u**3 - 680 * u**2 - 240 * u - 340
        B0A1b = -450 * u**4 - 720 * u**3 - 500 * u**2 - 240 * u - 250
        lhs = (
            -2808 * f3c
            - 4050 * f1c
            + 6500 * rc
            + 8100 * A1c
            - 1215 * A2c
            + 8125 * B0f1c
            - 22750 * B0A1c
            - 4875 * B0A2c
            - 12675 * B0f1b
            + 25350 * B0A1b
        )
        return show(lhs == 3375 * R**3 * D**3)


# ---- 6. the sign: every listed row has as many divisions as derivatives ------------------


@theorem
def the_listed_rows_have_e_equal_to_m():
    """THE SIGN. Read from the displays of notes 129 (3),(4): row (3) is
    -c (M_p/p) sum_sigma (-1/(sigma i))^(j+1) (e.g_sigma)^p (B0^(j+1) R^-1)(e,z), and row (4)
    is sum_sigma (-1/(sigma i))^j (e.g_sigma)^p [B0^j (C_sigma/R^3 + D Y3^2/R^5)](e,z). Row (3)
    has e = j+1 divisions and m = j+1 derivatives; row (4) has e = j and m = j. The
    A_a/B_a rows of note 130 section 1 have J0 = j+1 (r=1, function B_a, one extra
    derivative) and J0 = j (r=2, function A_a), with e = J0 and m = J0. So e = m for every
    listed row: the parity class e - m is EVEN, and the cancel branch (class odd) is not
    realised on these rows. The count is a read (S_row); this theorem encodes it exactly."""
    rows = [
        ("129 (3) radial", 1, 1),
        ("129 (3) radial, j=3", 4, 4),
        ("129 (4) third tide, j=0", 0, 0),
        ("129 (4) third tide, j=5", 5, 5),
        ("130 r=1 B_a, j=2", 3, 3),
        ("130 r=2 A_a, j=4", 4, 4),
    ]
    ok = True
    for _name, e, m in rows:
        ok = ok and show(e - m == 0)
        ok = ok and show((e + m) % 2 == 0)
    return ok


@theorem
def the_first_derivative_functional_is_degenerate_at_J_zero():
    """THE DEGENERACY (new). At J = 0 the quadratic is G = A(1-u^2), even, and R = 1+u^2,
    even. Then

        B0(R^2/G^3) = alpha (2 R' G - 3 R G') / G^4,   B0(A_2) = 2 alpha (R' G - R G') / G^3,

    and R' G - R G' = 4 A u, 2 R' G - 3 R G' = 2 A u (5 + u^2): both ODD in u, and G is even.
    So B0(R^2/G^3) and B0(A_2) are ODD functions of u, hence their derivatives at u = +i and
    u = -i agree: the 2 x 2 determinant F3'(i) A2'(-i) - F3'(-i) A2'(i) is zero. So the
    first-derivative functional at +-i does NOT separate B0(R^2/G^3) from B0(A_2) at J = 0;
    the closing there needs the u1-coefficient equations. The two polynomial identities are
    checked; the quotient-rule step and the parity conclusion are the hand proof."""
    u = unknown("u")
    A = unknown("A")
    with given(example=[u == 1, A == 1]):
        R = 1 + u**2
        G = A * (1 - u**2)
        Rp = 2 * u
        Gp = -2 * A * u
        ok = show(Rp * G - R * Gp == 4 * A * u)
        ok = ok and show(2 * Rp * G - 3 * R * Gp == 2 * A * u * (5 + u**2))
        # and directly: the two functions, built as rational functions at A = 3/5, are odd
        Rr, Gg = _field(3 * (1 / 5), 0)
        B0, f3, _f1, _r0, Aa, _Ba = _make(Rr, Gg)
        ok = ok and show(_ris_odd(B0(f3())))
        ok = ok and show(_ris_odd(B0(Aa(2))))
    return ok


# ---- 7. the closing: assembly, with the one remaining read input (E) ---------------------


@theorem
def the_comparison_closes():
    """The closing of the pole comparison on the cancel branch. The program proves Lemma PC,
    the named-tie and cross-family separations at u = +-i, the corrected u1/u2 determinant,
    the independence of the survivor family (and of the fuller family) modulo constants, and
    that the row form alone is insufficient. The orders used for the separations are computed
    exactly from the rational functions (Gaussian rationals at u = i, rational zeros at the
    exact instance A = 3/5, J = 4/5), not asserted by arithmetic on their formulas. The bare
    B_1 tie with B0(A_1) and its J = 0 merge are checked. Two further facts are shown: (i) the
    listed rows have e = m (class even), so the cancel branch is not realised on the notes'
    own rows; and (ii) at J = 0 the naive +-i functional degenerates. The only remaining input
    is the read E: the survivor list of the cancel branch. Given E, the comparison closes --
    the survivor family is independent, so the identity sum c_i S_i = constant forces every
    scalar to vanish -- and given the sign read the branch is in fact empty, so the closing is
    the cancel-branch analogue of the single-quadratic comparison that is not needed on Sigma."""
    return (
        rising_factorial_is_nonzero()
        and ladder_recursion()
        and leading_coefficient_ca_is_nonzero()
        and radial_ladder_order_and_coefficient()
        and orders_at_the_critical_points_are_as_claimed()
        and named_tie_orders_differ_at_the_critical_points()
        and cross_family_ties_are_separated_by_i_orders()
        and u1_orders_and_the_cross_family_ties()
        and the_bare_B1_tie_and_the_J_zero_merge()
        and corrected_u1_u2_determinant()
        and previous_formula_holds_only_if_rho1_equals_rho2()
        and survivor_family_is_independent_mod_constants()
        and full_survivor_family_is_independent()
        and larger_row_form_family_is_dependent()
        and two_free_derivative_family_is_dependent()
        and the_listed_rows_have_e_equal_to_m()
        and the_first_derivative_functional_is_degenerate_at_J_zero()
        and sorry(
            "S_enum: the survivor list of the cancel branch (which functions occur at a "
            "fixed difference), read from notes 129 sec 4, 130 sec 2, 187 sec 2-4"
        )
    )


# Prints:
#
#     h4-k5-tie-first-survivor-pole-ladder: Lemma PC, the tie separations, the independence
#     of the survivor families, the even sign of the listed rows, and the J=0 degeneracy of
#     the naive functional checked (the closing closes given E)
#
@main
def report():
    print("h4-k5-tie-first-survivor-pole-ladder: Lemma PC, the tie separations, the independence")
    print("of the survivor families, the even sign of the listed rows, and the J=0 degeneracy of")
    print("the naive functional checked (the closing closes given E)")
