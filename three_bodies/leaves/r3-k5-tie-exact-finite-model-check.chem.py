"""K5 oracle: do the two conjugate halves of the order-p coupling add or cancel on Sigma?

An exact check for p in {5, 7, 11, 13}, with no float. Complex numbers are pairs of Fractions.
No harmonic is labelled by a convention: the real sum is split into its complex-conjugate halves
(the coefficients of z^p and z^-p, z = e^(i theta)), and the halves are compared as they are.

Three finite models are run (the .md file explains each):
  A  note 127 formula (1), equal masses, eccentric inner orbit at an apsis (read, not rederived);
  B  the three row functions of the table in note 181 sec 2 (read, not rederived);
  C  from first principles: the z^(+-p) Fourier coefficients of sum_l M_l R^(-l-1) P_l(q.Y/R) for a
     circular inner orbit against the exact central flow Y(T) (parabolic chart, K = 2, Y.V = 0).

Joins by reading that no program here checks (the .md file lists them all):
  H1  the weight of the m-th outer derivative is (sigma i)^(-m) with the REAL-time derivative B0
      (homological equation, derived by hand in the .md file, section 3; note 127 (1) reads so).
  H2  the data on Sigma: A = C, D = -J, N2 = 0, J and D conjugate (note 187 sec 2, leaf r2-g6b-sigma).
  H3  the formulas (1), (2) of note 127 and the table of note 181 sec 2, as written.
  H4  the truncation of C at l <= p+5: each l is a separate real, reflection-symmetric term, so the
      verdict holds term by term; the tail is not summed (the sum over l is not shown to converge here).
Everything else is an exact computation below or a polynomial theorem.
"""

import math
from fractions import Fraction as Frac
from math import comb, factorial

from chemlean import *

# ---------------------------------------------------------------------------------------
# 1. Structural theorems (polynomial identities, all orders)
# ---------------------------------------------------------------------------------------

A_, C_, J_, D_, u_ = (unknown(s) for s in ("A", "C", "J", "D", "u"))


@theorem
def the_two_quadratics_are_reflections_of_each_other_on_sigma():
    """With C = A and D = -J: the minus half Y.g_- = C(1-u^2) + 2Du equals G(-u), where
    G(u) = A(1-u^2) + 2Ju is the plus half. Note 187's F (which uses Y(-u)) is then G itself."""
    G = A_ * (1 - u_**2) + 2 * J_ * u_
    Gm = A_ * (1 - (-u_) ** 2) + 2 * J_ * (-u_)
    Yminus = C_ * (1 - u_**2) + 2 * D_ * u_
    F = C_ * (1 - u_**2) - 2 * D_ * u_
    with given(C_ == A_, D_ == -J_):
        return show(Yminus == Gm) and show(F == G)


@theorem
def time_is_odd_in_the_parabolic_parameter():
    """T(u) = u + u^3/3 is odd, so u(-T) = -u(T) and R = 1 + u^2 is even in T."""
    return show((-u_) + (-u_) ** 3 / 3 == -(u_ + u_**3 / 3)) and show(1 + (-u_) ** 2 == 1 + u_**2)


@theorem
def weights_flip_with_reflection_so_halves_are_equal():
    """Weight w = (sigma i)^-1 is w for sigma = +1 and -w for sigma = -1 (w = -i). If the minus
    coefficient is (-1)^m times the plus one, the weighted m-th terms are equal for every m:
    (-w)^m (-1)^m c = w^m c. Checked for m = 0..14 as identities in w and c."""
    w, c = unknown("w"), unknown("c")
    ok = True
    for m in range(15):
        ok = ok and show((-w) ** m * ((-1) ** m * c) == w**m * c)
    return ok


@theorem
def signed_derivative_weights_cancel_odd_orders():
    """If instead each derivative also carries sigma (chain rule), the minus term is (-1)^m times
    the plus term: w^m c + (-1)^m w^m c = 0 for odd m and 2 w^m c for even m."""
    w, c = unknown("w"), unknown("c")
    ok = True
    for m in range(15):
        ok = ok and show(w**m * c + (-1) ** m * (w**m * c) == (1 + (-1) ** m) * w**m * c)
    return ok


@theorem
def conjugate_pair_adds_iff_the_plus_term_is_real():
    """Real sum: the minus term is the conjugate of the plus term. t = x + i y, t- = x - i y.
    They are equal iff y = 0, opposite iff x = 0, and the sum is 2x."""
    x, y = unknown("x"), unknown("y")
    with given(y == 0):
        equal = show(-y == y)  # imaginary parts x+iy and x-iy agree
    with given(x == 0):
        opposite = show(-x == x)  # real parts opposite when x = 0 (sum 2x = 0)
    return equal and opposite and show((x + x) == 2 * x)


@theorem
def plus_term_is_real_when_coefficients_alternate_in_phase():
    """Reflection plus conjugation: c_m^- = (-1)^m c_m^+ and c_m^- = conj(c_m^+). So c_m is real for
    even m and imaginary for odd m. Then i^-m c_m is real: even m, i^-m = (-1)^(m/2) real, c real;
    odd m, i^-m = -i (-1)^((m-1)/2), c = i b, product = (-1)^((m-1)/2) b real. Checked on the
    four residues of m mod 4 with c = a (even) or c = i b (odd), as pairs (re, im)."""
    a, b = unknown("a"), unknown("b")

    def mul(p, q):
        return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])

    inv_i_pow = {0: (1, 0), 1: (0, -1), 2: (-1, 0), 3: (0, 1)}  # i^-m
    ok = True
    for m in range(8):
        c = (a, 0) if m % 2 == 0 else (0, b)
        t = mul(inv_i_pow[m % 4], c)
        ok = ok and show(t[1] == 0)
    return ok


# ---------------------------------------------------------------------------------------
# 2. Exact arithmetic: Gaussian rationals and truncated series
# ---------------------------------------------------------------------------------------


class Gq:
    """a + b i with a, b exact Fractions."""

    __slots__ = ("a", "b")

    def __init__(s, a=0, b=0):
        s.a = Frac(a)
        s.b = Frac(b)

    def __add__(s, o):
        o = gq(o)
        return Gq(s.a + o.a, s.b + o.b)

    __radd__ = __add__

    def __sub__(s, o):
        o = gq(o)
        return Gq(s.a - o.a, s.b - o.b)

    def __neg__(s):
        return Gq(-s.a, -s.b)

    def __mul__(s, o):
        o = gq(o)
        return Gq(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)

    __rmul__ = __mul__

    def conj(s):
        return Gq(s.a, -s.b)

    def inv(s):
        n = s.a**2 + s.b**2
        return Gq(s.a / n, -s.b / n)

    def __truediv__(s, o):
        return s * gq(o).inv()

    def __eq__(s, o):
        o = gq(o)
        return s.a == o.a and s.b == o.b

    def __hash__(s):
        return hash((s.a, s.b))

    def __pow__(s, k):
        r = Gq(1)
        for _ in range(k):
            r = r * s
        return r

    def __repr__(s):
        return f"({s.a}+{s.b}i)"


def gq(x):
    return x if isinstance(x, Gq) else Gq(x)


M = 10  # series are kept through T^(M-1)


def zeros():
    return [Gq() for _ in range(M)]


def smul(x, y):
    r = zeros()
    for i, a in enumerate(x):
        if a == 0:
            continue
        for j, b in enumerate(y):
            if i + j < M:
                r[i + j] = r[i + j] + a * b
    return r


def sadd(x, y):
    return [a + b for a, b in zip(x, y)]


def sscal(c, x):
    return [gq(c) * a for a in x]


def sconst(c):
    r = zeros()
    r[0] = gq(c)
    return r


def sinv(x):
    r = zeros()
    r[0] = x[0].inv()
    for n in range(1, M):
        s = Gq()
        for k in range(1, n + 1):
            s = s + x[k] * r[n - k]
        r[n] = -(s * r[0])
    return r


def spow(x, k):
    r = sconst(1)
    for _ in range(k):
        r = smul(r, x)
    return r


def sflip(x):  # T -> -T
    return [x[k] * (-1) ** k for k in range(M)]


def sconj(x):
    return [a.conj() for a in x]


# parabolic central flow, K = 2: Y(u) = (1-u^2) N + 2u P, R = 1 + u^2, T = u + u^3/3, Y.V = 0 at u = 0
T_ = zeros()
T_[1] = Gq(1)
U_ = T_[:]
for _ in range(M):
    U_ = sadd(T_, sscal(Frac(-1, 3), spow(U_, 3)))
R_ = sadd(sconst(1), smul(U_, U_))
RINV = sinv(R_)


def flow(N, P):
    one_minus = sadd(sconst(1), sscal(-1, smul(U_, U_)))
    Y = [sadd(sscal(N[c], one_minus), sscal(2 * P[c], U_)) for c in range(3)]
    Yu = [sadd(sscal(-2 * N[c], U_), sconst(2 * P[c])) for c in range(3)]
    V = [smul(Yu[c], RINV) for c in range(3)]
    return Y, V


def dot(vec, S):
    r = zeros()
    for c in range(3):
        r = sadd(r, sscal(vec[c], S[c]))
    return r


def verdict(tp, tm):
    if tp == 0 and tm == 0:
        return "zero"
    if tp == tm:
        return "add"
    if tp == -tm:
        return "cancel"
    return "neither"


def weight(sig, m):  # (sigma i)^(-m), the real-time weight of the m-th outer derivative
    return (Gq(0, sig) ** m).inv()


def table(ser, shift, J):
    """Per j: verdict under real-time weights, under signed (chain-rule) weights, and t_+ ."""
    rows = []
    for j in range(J):
        m = j + shift
        t = {s: weight(s, m) * ser[s][m] * factorial(m) for s in (1, -1)}
        rows.append((j, verdict(t[1], t[-1]), verdict(t[1], t[-1] * (-1) ** m), t[1]))
    return rows


def symmetric(ser):
    return all(ser[-1][k] == sflip(ser[1])[k] for k in range(M)), all(
        ser[-1][k] == sconj(ser[1])[k] for k in range(M)
    )


# ---------------------------------------------------------------------------------------
# 3. Launches on Sigma (rational)
# ---------------------------------------------------------------------------------------

SIGMA_L = [
    ("Sigma_l N=(3/5,0,4/5) P=e2", ((Frac(3, 5), 0, Frac(4, 5)), (0, 1, 0))),
    ("Sigma_l N=(5/13,0,12/13) P=e2", ((Frac(5, 13), 0, Frac(12, 13)), (0, 1, 0))),
]
SIGMA_N = [
    ("Sigma_n N=e1 P=(0,3/5,4/5)", ((1, 0, 0), (0, Frac(3, 5), Frac(4, 5)))),
    ("Sigma_n N=e1 P=(0,5/13,12/13)", ((1, 0, 0), (0, Frac(5, 13), Frac(12, 13)))),
]
LAUNCHES = SIGMA_L + SIGMA_N
PRIMES = (5, 7, 11, 13)
ECC = [(Frac(3, 5), False), (Frac(3, 5), True), (Frac(5, 13), False)]  # (eps, apoapsis?) inner orbit


def sq_rational(s):
    n, d = math.isqrt(s.numerator), math.isqrt(s.denominator)
    assert Frac(n, d) ** 2 == s
    return Frac(n, d)


# ---------------------------------------------------------------------------------------
# 4. Model A: note 127 formula (1), equal masses, eccentric inner orbit at an apsis
# ---------------------------------------------------------------------------------------


def S_series(p, x):
    d = (p - 1) // 2
    b = [Frac(comb(2 * k, k), 4**k) for k in range(d + 1)]
    y = smul(x, x)
    yk = sconst(1)
    tot = zeros()
    for k in range(d + 1):
        tot = sadd(tot, sscal(b[k] ** 2 * (1 + 2 * k), yk))
        yk = smul(yk, y)
    sg = -1 if d % 2 else 1
    return sadd(sconst(1), sscal(Frac(-sg, 2), tot))


def model_a(N, P, eps, apo, p):
    """Q_sigma(T) for sigma = +-1; inner Kepler orbit a = mu = 1, apsis at q = (1 -+ eps) e1,
    g_sigma = (1, -sigma i s, 0)/2, h = (r - 1)/2, s = sqrt(1-eps^2); a_sigma = g/h, a.a = 1."""
    s = sq_rational(1 - eps**2)
    h = eps / 2 if apo else -eps / 2
    Y, V = flow(N, P)
    ser = {}
    for sig in (1, -1):
        gv = [Gq(Frac(1, 2)), Gq(0, -sig) * s / 2, Gq(0)]
        a = [x / h for x in gv]
        assert a[0] * a[0] + a[1] * a[1] + a[2] * a[2] == 1
        x = smul(dot(a, Y), RINV)
        aV = dot(a, V)
        ser[sig] = sadd(sscal(-1, smul(S_series(p, x), RINV)), sscal(Frac(3, 2), smul(aV, aV)))
    return ser, Gq(h) ** p


def run_a():
    out = []
    for lname, (N, P) in LAUNCHES:
        for eps, apo in ECC:
            for p in PRIMES:
                ser, hp = model_a(N, P, eps, apo, p)
                refl, cj = symmetric(ser)
                rows = []
                for j in range(7):
                    t = {s: weight(s, j) * hp * ser[s][j] * factorial(j) for s in (1, -1)}
                    rows.append((j, verdict(t[1], t[-1]), verdict(t[1], t[-1] * (-1) ** j)))
                out.append((lname, eps, apo, p, refl, cj, rows))
    return out


# ---------------------------------------------------------------------------------------
# 5. Model B: the three row functions of note 181 sec 2
# ---------------------------------------------------------------------------------------


def circ_g(sig):
    return [Gq(Frac(1, 2)), Gq(0, -sig) / 2, Gq(0)]


def run_b():
    out = []
    for lname, (N, P) in LAUNCHES:
        Y, _ = flow(N, P)
        for p in PRIMES:
            for full in (False, True):
                Gs = {s: dot(circ_g(s), Y) for s in (1, -1)}
                rows = {}
                for s in (1, -1):
                    pw = smul(spow(Gs[s], p), spow(RINV, 2 * p)) if full else sconst(1)
                    rows.setdefault("row1", {})[s] = smul(pw, smul(smul(R_, R_), spow(sinv(Gs[s]), 3)))
                    rows.setdefault("row2", {})[s] = smul(pw, smul(R_, sinv(Gs[s])))
                    rows.setdefault("row3", {})[s] = smul(pw, RINV)
                for r in ("row1", "row2", "row3"):
                    refl, cj = symmetric(rows[r])
                    out.append((lname, p, full, r, refl, cj, table(rows[r], 0 if r == "row1" else 1, 6)))
    return out


# ---------------------------------------------------------------------------------------
# 6. Model C: Fourier coefficients of the real Legendre sum, circular inner orbit
# ---------------------------------------------------------------------------------------


def legendre_coefs(l):
    return {l - 2 * m: Frac((-1) ** m * comb(l, m) * comb(2 * l - 2 * m, l), 2**l) for m in range(l // 2 + 1)}


def moments_equal(l):
    return Frac(1, 2**l) if l % 2 == 0 else Frac(0)


A1, A2 = Frac(1, 3), Frac(2, 3)


def moments_unequal(l):
    return A1 * A2**l + A2 * (-A1) ** l


def harmonic(p, Ms, N, P, L):
    """z^(+p) and z^(-p) coefficients of sum_l Ms(l) R^(-l-1) P_l(c), c = (Y1 cos th + Y2 sin th)/R."""
    Y, _ = flow(N, P)
    Gp = dot([Frac(1, 2), Gq(0, -1) / 2, Gq(0)], Y)  # (Y1 - i Y2)/2
    Gm = dot([Frac(1, 2), Gq(0, 1) / 2, Gq(0)], Y)
    res = {}
    for sgn, (Ga, Gb) in ((1, (Gp, Gm)), (-1, (Gm, Gp))):
        tot = zeros()
        for l in range(p, L + 1):
            if Ms(l) == 0:
                continue
            for k, a in legendre_coefs(l).items():
                if k < p or (k - p) % 2:
                    continue
                s = (k - p) // 2
                term = smul(smul(spow(Ga, s + p), spow(Gb, s)), spow(RINV, k + l + 1))
                tot = sadd(tot, sscal(Ms(l) * a * comb(k, s), term))
        res[sgn] = tot
    return res


def run_c():
    out = []
    for lname, (N, P) in LAUNCHES:
        for mname, Ms in (("equal", moments_equal), ("unequal 1:2", moments_unequal)):
            for p in PRIMES:
                res = harmonic(p, Ms, N, P, p + 5)
                refl, cj = symmetric(res)
                v, sv = [], []
                for j in range(7):
                    t = {s: weight(s, j) * res[s][j] * factorial(j) for s in (1, -1)}
                    v.append(verdict(t[1], t[-1]))
                    sv.append(verdict(t[1], t[-1] * (-1) ** j))
                out.append((lname, mname, p, refl, cj, v, sv))
    return out


# ---------------------------------------------------------------------------------------
# 7. Claims about the computed tables (each is an exact comparison made above)
# ---------------------------------------------------------------------------------------

RES_A = run_a()
RES_B = run_b()
RES_C = run_c()

assert all(r[4] and r[5] for r in RES_A)  # Q_- (T) = Q_+(-T) = conj Q_+(T), exactly
assert all(v == "add" for r in RES_A for (_, v, _) in r[6])  # real-time weights: every order adds
assert all((sv == "cancel") == (j % 2 == 1) for r in RES_A for (j, _, sv) in r[6])  # signed: odd cancel

assert all(r[4] and r[5] for r in RES_B)
assert all(v in ("add", "zero") for r in RES_B for (_, v, _, _) in r[6])
assert all(
    (v == "zero") == (r[3] == "row3" and not r[2] and (j % 2 == 0)) for r in RES_B for (j, v, _, _) in r[6]
)  # the only zeros: the bare radial row, where 1/R is even and an odd derivative vanishes
assert all(
    sv == ("cancel" if (j + (0 if r[3] == "row1" else 1)) % 2 == 1 else "add")
    for r in RES_B
    for (j, v, sv, _) in r[6]
    if v != "zero"
)  # signed: cancels exactly when the total derivative order is odd

assert all(r[3] and r[4] for r in RES_C)
assert all(v == "zero" for r in RES_C if r[1] == "equal" for v in r[5])  # no odd tide, no odd harmonic
assert all(v == "add" for r in RES_C if r[1] != "equal" for v in r[5])
assert all(
    (sv == "cancel") == (j % 2 == 1) for r in RES_C if r[1] != "equal" for j, sv in enumerate(r[6])
)


# Prints, for each model, the distinct patterns found over all launches and primes
# (a = add, c = cancel, z = zero, one letter per order j; left real-time weights, right signed weights).
@main
def show_tables():
    pa = {("".join(r[1][0] for r in x[6]), "".join(r[2][0] for r in x[6])) for x in RES_A}
    print("A: runs", len(RES_A), "patterns", sorted(pa))
    pb = {}
    for x in RES_B:
        key = (x[3], "full" if x[2] else "bare")
        pb.setdefault(key, set()).add(("".join(r[1][0] for r in x[6]), "".join(r[2][0] for r in x[6])))
    for k in sorted(pb):
        print("B:", k, sorted(pb[k]))
    pc = {}
    for x in RES_C:
        pc.setdefault(x[1], set()).add(("".join(v[0] for v in x[5]), "".join(v[0] for v in x[6])))
    for k in sorted(pc):
        print("C:", k, sorted(pc[k]))
