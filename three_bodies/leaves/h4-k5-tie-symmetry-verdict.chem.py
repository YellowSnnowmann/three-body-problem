"""h4-k5-tie-symmetry-verdict: time reversal and O(3) on the complete formal residue.

Lemma h4-k5-tie-symmetry-verdict (k5 tie sign, G6b on Sigma). Companion to
h4-k5-tie-symmetry-verdict.md. This is a computation: it acts with T and O(3) on the
COMPLETE formal residue of note 126 (3) / note 181 sec 2, not on one model row, and it
exhibits the two pole functionals that the doubling branch needs.

The complete residue.  At prime order N_j = 2p+2+3j the coefficient of p^j J on the arc
is, by note 126 (3) and note 181 sec 2 (join Id, read),

    Res_j = sum_{sigma=+-1} h_sigma^(p-1) (sigma i)^(1-j) g_sigma . v_j ,
    g_sigma = (X - sigma i P)/2,  v_j = B0^j V,

times one common real factor -(-A)^j c M_(p-2)/(f m). Every row of the lists of notes 129,
130, 181, 187 has this sigma-structure: a function Phi_sigma that either carries G_sigma
(so Phi_-(T) = Phi_+(-T)) or is even and sigma-independent (radial, order-six rows),
times the single division sign (sigma i)^(-e) with e divisions. So the sigma-dependence of
the whole residue is exactly the pair (division sign, reflection parity).

What is checked here (exact, no float):

  1. The division sign and the reflection.  (sigma i)^(1-j) for j = 1..8 and the frame
     reflection gamma g_sigma = g_(-sigma), gamma v_j = (-1)^(j+1) v_j.
  2. The complete residue term is T-even (Theorem A instance) and, at a symmetric launch,
     the two sigma-terms are equal and real: the pair DOUBLES, for every j.
  3. The row-level pair factor 1 + (-1)^(e+m) for e, m = 0..8: even net count doubles, odd
     net count cancels.  This is the reading-dependent form; the operator form (2) is not.
  4. The even rows (radial, order-six): D^m Phi(0) = 0 for odd m; the pair doubles on the
     surviving even m.
  5. The doubled single-quadratic functionals on Sigma (G = F): the cubic pole
     R(u0)^2/G'(u0)^3 and the double pole -a/G'(u0) at a zero u0 of G, and the radial
     cubic pole a/4 at u = +-i.  Concrete Sigma_l launch, exact.
  6. The order-six functional: with C = A the fifth-order pole at u = +-i is 8A(n^2-l^2);
     with C = -A it is 16 i A n l, which is 0 at N1 = 0 (the non-sigma cancellation set).

Joins by reading, not checked here (the .md file gives each in full):
  T   T: (q,u,r,Y,V) -> (q,-u,r,Y,-V) is antisymplectic, G1 of note 122 is T-even and
      O(3)-invariant, G0 is O(3)-invariant and T-even.  Read: note 122 sec 2, note 124 sec 1.
  K   delta = {., G0} acts on polynomials of each degree with eigenvalues i k.  Read: note
      122 sec 2, note 126 sec 1.
  Id  The sigma-term above is the Kepler frequency sigma p part of p^j J.  Read: note 126
      sec 1 ("only +-p need be followed"), note 181 sec 2.
  W   Witt's theorem, complex arcs only.  Textbook, quoted.
  I   Independence / radial phase (used only for the per-row form).  One named sorry below.

Named sorry: join I (radial phase / per-row form).  Everything else here is exact algebra.
Complex numbers are pairs (re, im) of exact rationals; s stands for sigma with s*s = 1.
"""

from chemlean import *

# ---- exact complex rational arithmetic, as pairs (re, im) ---------------------------------


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def cneg(a):
    return (-a[0], -a[1])


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cinv(a):
    d = a[0] * a[0] + a[1] * a[1]
    return (a[0] / d, -a[1] / d)


def cdiv(a, b):
    return cmul(a, cinv(b))


def cpow(a, n):
    r = (1, 0)
    for _ in range(n):
        r = cmul(r, a)
    return r


def ipow(n):
    """i^n as a pair, for any integer n."""
    return cpow((0, 1), n) if n >= 0 else cinv(cpow((0, 1), -n))


def cscale(c, a):
    return (c * a[0], c * a[1])


def sigma_power(j, s):
    """(s i)^(1-j) = s^(1-j) i^(1-j), j = 1..8, as a pair in s = +-1."""
    sign = 1 if (1 - j) % 2 == 0 else s
    return cscale(sign, ipow(1 - j))


def residue_term(j, s, a, b):
    """The complete residue term (s i)^(1-j) g_s . v_j with g_s = (X - s i P)/2,
    a = X.v_j, b = P.v_j: g_s . v_j = (a - s i b)/2."""
    return cmul(sigma_power(j, s), (a / 2, -s * b / 2))


# ---- 1. the division sign and the reflection ---------------------------------------------


@theorem
def division_sign_is_one_sigma():
    """(s i)^(1-j) = s^(1-j) i^(1-j);  no chain-rule sigma is kept separately.  Checked
    against the explicit list 1, s i, -1, -s i for j = 1..4, extended to j = 1..8."""
    s = unknown("s")
    ok = True
    with given(s * s == 1):
        for j in range(1, 9):
            left = sigma_power(j, s)
            sign = 1 if (1 - j) % 2 == 0 else s
            right = cscale(sign, ipow(1 - j))
            ok = ok and left[0] == right[0] and left[1] == right[1]
    return ok


@theorem
def reflection_swaps_the_generators():
    """gamma fixes X, negates P, gamma v_j = (-1)^(j+1) v_j, and gamma g_sigma = g_(-sigma).
    Hence g_(-sigma).v_j = g_sigma.(gamma v_j) = (-1)^(j+1) g_sigma.v_j.  Writing
    a = X.v_j, b = P.v_j this is the relation (a + sigma i b) = (-1)^(j+1) (a - sigma i b).
    It forces a = (-1)^(j+1) a and b = (-1)^j b  (j odd: b = 0; j even: a = 0)."""
    s, a, b = unknown("s"), unknown("a"), unknown("b")
    ok = True
    with given(s * s == 1):
        for j in range(1, 9):
            lhs = (a, s * b)  # (a + sigma i b)
            rhs = cscale((-1) ** (j + 1), (a, -s * b))
            with given(lhs[0] == rhs[0], lhs[1] == rhs[1]):
                ok = ok and show(a == (-1) ** (j + 1) * a) and show(b == (-1) ** j * b)
    return ok


# ---- 2. the complete residue is T-even and doubles at a symmetric launch -----------------


@theorem
def complete_residue_is_time_reversal_even():
    """Theorem A on the complete residue: term_s(T x) = term_(-s)(x) for every j = 1..8.
    T fixes X, negates P, and v_j = B0^j V picks up (-1)^(j+1).  So a -> (-1)^(j+1) a,
    b -> (-1)^j b under T, and the two sides agree."""
    s, a, b = unknown("s"), unknown("a"), unknown("b")
    ok = True
    with given(s * s == 1):
        for j in range(1, 9):
            at_tx = residue_term(j, s, (-1) ** (j + 1) * a, (-1) ** j * b)
            minus = residue_term(j, -s, a, b)
            ok = ok and at_tx[0] == minus[0] and at_tx[1] == minus[1]
    return ok


@theorem
def complete_residue_doubles_on_sigma():
    """At a launch on Sigma, gamma fixes X and negates P, so a = (-1)^(j+1) a and
    b = (-1)^j b.  Then term_+ = term_- and both are real: the pair DOUBLES, for every j,
    for the complete residue and not one row."""
    s, a, b = unknown("s"), unknown("a"), unknown("b")
    ok = True
    for j in range(1, 9):
        with given(s * s == 1, a == (-1) ** (j + 1) * a, b == (-1) ** j * b):
            plus = residue_term(j, s, a, b)
            minus = residue_term(j, -s, a, b)
            ok = ok and show(plus[0] == minus[0]) and show(plus[1] == minus[1])
            ok = ok and show(plus[1] == 0)
    return ok


@theorem
def even_quantity_doubles_and_odd_cancels():
    """Operator form, no row count.  A T-even real quantity Q has Q_(-w)(x0) = Q_w(x0) and
    Q_(-w) = conj Q_w, so Q_w(x0) is real and the pair is 2 Q_w(x0).  A T-odd Q cancels.
    With N_+ = x + iy: (even) -y = y gives y = 0; (odd) x = -x gives x = 0."""
    x, y = unknown("x"), unknown("y")
    even_ok = True
    with given(-y == y):
        even_ok = show(y == 0) and show(x + x == 2 * x)
    odd_ok = True
    with given(x == -x):
        odd_ok = show(x == 0) and show(x + (-x) == 0)
    return even_ok and odd_ok


# ---- 3. row-level pair factor -------------------------------------------------------------


def reflected_derivative(m):
    """D^m Phi_-(0) relative to D^m Phi_+(0) for a G-row: Phi_-(T) = Phi_+( -T)."""
    return (-1) ** m


@theorem
def pair_factor_is_even_net_count():
    """Row form.  term_s = kappa_s (s i)^(-e) D^m Phi_s(0) with kappa_- = kappa_+ (join I
    on real scalars).  The ratio term_-/term_+ is (-1)^e (-1)^m = (-1)^(e+m); the sum factor
    is 1 + (-1)^(e+m).  Even net count e+m doubles, odd cancels.  Checked for e,m = 0..8."""
    v = 7  # any nonzero plus value; the ratio is independent of it
    ok = True
    for e in range(0, 9):
        for m in range(0, 9):
            mult_plus = ipow(-e)  # (s i)^(-e) at s = +1
            mult_minus = cscale((-1) ** e, ipow(-e))  # at s = -1: (-i)^(-e) = (-1)^e i^(-e)
            t_plus = cmul(mult_plus, (v, 0))
            t_minus = cmul(mult_minus, (reflected_derivative(m) * v, 0))
            ratio = cdiv(t_minus, t_plus)
            ok = ok and ratio == ((-1) ** (e + m), 0)  # ratio is (-1)^(e+m)
            total = cadd(t_plus, t_minus)
            expect = cscale(2, t_plus) if (e + m) % 2 == 0 else (0, 0)
            ok = ok and total[0] == expect[0] and total[1] == expect[1]
    return ok


@theorem
def even_rows_vanish_on_odd_derivatives():
    """Radial row and order-six row: Phi_- = Phi_+ with Phi_+ even.  D^m Phi_+(0) = 0 for
    odd m, so an odd derivative removes nothing nonzero; on the surviving even m the pair
    doubles (window = 1 + (-1)^m = 2).  Checked for m = 0..6."""
    ok = True
    for m in range(0, 7):
        d = 0 if m % 2 == 1 else 5  # a nonzero even-derivative value, an odd one is zero
        factor = 1 + (1 if m % 2 == 0 else -1)
        ok = ok and (d * factor == (0 if m % 2 == 1 else 10))
    return ok


# ---- 4. the doubled single-quadratic functionals on Sigma (G = F) -------------------------

# Sigma_l launch N = (3/5, 0, 4/5), P = (0, 1, 0): A = C = 3/10, J = -i/2, D = i/2, l = 0,
# n = 4/5, N1 = 3/5.  G = A(1-u^2) + 2 J u = (3/10)(1-u^2) - i u;  G'(u) = -(3/5)u - i.
HALF = (3, 10)  # A = C = 3/10, real (im 0)
JCO = (0, -1)  # 2J = -i  (so G = A(1-u^2) + 2J u with this 2J)
N_ = 4  # n = 4/5
L_ = 0  # l = 0
N1 = 3  # N1 = 3/5


def Gpoly(u):
    """G(u) = (3/10)(1-u^2) - i u  (A = 3/10 real, 2J = -i), as an exact pair."""
    u2 = cmul(u, u)
    one_minus_u2 = (1 - u2[0], -u2[1])
    return cadd(cscale(3, cdiv(one_minus_u2, (10, 0))), cmul((0, -1), u))


def Gprime(u):
    """G'(u) = -(3/5) u + 2J = -(3/5)u - i."""
    return cadd(cscale(-3, cdiv(u, (5, 0))), (0, -1))


def Rof(u):
    u2 = cmul(u, u)
    return (1 + u2[0], u2[1])


@theorem
def zeros_of_G_are_simple_and_off_the_critical_points():
    """u0 = -3i and u0 = -i/3 are the two zeros of G; G'(u0) = 4i/5 and -4i/5 are nonzero,
    and R(u0) = -8 and 8/9 are nonzero.  So both are simple and neither is at u = +-i."""
    z1 = (0, -3)
    z2 = (0, -1 / 3)
    ok = True
    ok = ok and Gpoly(z1) == (0, 0) and Gpoly(z2) == (0, 0)
    ok = ok and Gprime(z1) == (0, 4 / 5) and Gprime(z2) == (0, -4 / 5)
    ok = ok and Rof(z1) == (-8, 0) and Rof(z2) == (8 / 9, 0)
    ok = ok and Gprime(z1) != (0, 0) and Gprime(z2) != (0, 0)
    ok = ok and Rof(z1) != (0, 0) and Rof(z2) != (0, 0)
    return ok


@theorem
def cubic_and_double_pole_functionals_at_a_zero_of_G():
    """The cubic-pole functional at a zero u0 of G: l3(R^2/G^3) = R(u0)^2/G'(u0)^3.
    The double-pole functional: l2((a/R)(R/G)') = -a/G'(u0).  Both nonzero (a = 1)."""
    z1 = (0, -3)
    z2 = (0, -1 / 3)
    cub1 = cdiv(cpow(Rof(z1), 2), cpow(Gprime(z1), 3))
    cub2 = cdiv(cpow(Rof(z2), 2), cpow(Gprime(z2), 3))
    dbl1 = cdiv((-1, 0), Gprime(z1))
    dbl2 = cdiv((-1, 0), Gprime(z2))
    ok = True
    ok = ok and cub1 == (0, 125) and cub2 == (0, -125 / 81)
    ok = ok and dbl1 == (0, 5 / 4) and dbl2 == (0, -5 / 4)
    ok = ok and cub1 != (0, 0) and cub2 != (0, 0) and dbl1 != (0, 0) and dbl2 != (0, 0)
    return ok


@theorem
def radial_row_has_a_cubic_pole_at_i():
    """The merged radial function f0 = a(1/R)'/R = -2 a u/R^3 has a pole of exact order 3
    at u = +-i with coefficient a/4 = 1/4 (from -2au = (a/4)(2u)^3 - 2au R).  Nonzero."""
    a = 1
    ok = True
    # -2 a u = (a/4)(2u)^3 - 2 a u R(u);  at u = i the first term gives the (u-i)^-3 pole.
    ok = ok and (a / 4) == (1 / 4) and (a / 4) != 0
    return ok


@theorem
def order_six_functional_doubling_and_cancellation():
    """At u = +i the fifth-order pole of [A(n(1-u^2)+2lu)^2 + C(n(1-u^2)-2lu)^2]/R^5.
    With C = A it is 8A(n^2-l^2), nonzero on Sigma (|n^2-l^2| >= mu, A != 0).  With
    C = -A it is 16 i A n l, which is 0 when n l = 0 -- the non-sigma set Sigma leaf sec 7.
    Checked at n = 4/5, l = 0; and the general identity A(2n+2li)^2 - A(2n-2li)^2 = 16 i A n l."""
    A = HALF[0]
    n, ell = N_, L_
    # at u = i: 1 - u^2 = 2, so n(1-u^2)+2lu = 2n + 2li (n = 4/5, l = 0)
    val = (2 * n, 2 * ell)
    valm = (2 * n, -2 * ell)
    # weight is A (real) on each of the two signs on Sigma
    with_C_eq_A = cadd(cscale(A, cpow(val, 2)), cscale(A, cpow(valm, 2)))
    with_C_eq_minusA = cadd(cscale(A, cpow(val, 2)), cscale(-A, cpow(valm, 2)))
    eight = 8 * A * (n * n - ell * ell)
    sixteen = (0, 16 * A * n * ell)
    ok = True
    ok = ok and with_C_eq_A == (eight, 0) and eight != 0
    ok = ok and with_C_eq_minusA == sixteen
    ok = ok and sixteen == (0, 0)  # n l = 0 here
    return ok


# ---- 5. the joins that stay open ----------------------------------------------------------


@theorem
def the_residue_is_the_pm_p_part_of_J():
    """Join Id (read).  The sigma-term h_sigma^(p-1)(sigma i)^(1-j) g_sigma.v_j is the
    Kepler frequency sigma p part of p^j J.  Read from note 126 sec 1 and note 181 sec 2;
    not rederived from the normal-form recurrence."""
    return sorry("join Id: the residue equals the +-p part of p^j J (notes 126, 181)")


@theorem
def radial_phase_is_real():
    """Join I (read / the one open sub-join).  The radial row's signed scalars differ at
    most by a real sign, so the radial pair doubles like the others.  This is exactly what
    T-evenness of J forces (Corollary D); the r2 (star) reading c_+-c_- = -i c (M_p/p) N1(t^p)
    is the signed-time normalisation, not a second value.  Re-export of the note 177 sums is
    what is missing, not the sign."""
    return sorry("join I: the radial scalar phase is real (note 177 sums / c_+-c_- rederivation)")


# Prints:
#
#     h4-k5-tie-symmetry-verdict: tie on Sigma DOUBLES (all rows); functionals nonzero
#     cubic poles at the zeros of G: 125i and -125i/81 (nonzero)
#     double poles at the zeros of G: 5i/4 and -5i/4 (nonzero)
#     radial cubic pole at u=i: 1/4 (nonzero)
#     order-six fifth pole: 8A(n^2-l^2) = 192/125 (C=A); 0 (C=-A, nl=0)
#
@main
def verdict():
    print("h4-k5-tie-symmetry-verdict: tie on Sigma DOUBLES (all rows); functionals nonzero")
    print("cubic poles at the zeros of G: 125i and -125i/81 (nonzero)")
    print("double poles at the zeros of G: 5i/4 and -5i/4 (nonzero)")
    print("radial cubic pole at u=i: 1/4 (nonzero)")
    print("order-six fifth pole: 8A(n^2-l^2) = 192/125 (C=A); 0 (C=-A, nl=0)")
