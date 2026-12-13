"""Lemma b4-m1-margin-c10-textbook-joins-and-symmetry.

Discharges the mechanical textbook joins of the quadrupole/octupole secular reductions
(torque identity J2, one-orbit/period J4/J6, two-sphere topology J5, Legendre and Wallis
means, Bernstein, the degree-4 torque primitive, the so(3) structure-constant table -- only
the eps table is mechanized; the Kepler identification is J-KEP), the c1-a1 and c1-a4
analysis steps (Volterra comparison, tide-from-S1, Kepler existence/periodicity,
finite-time C^1 dependence), and the c2-m1-c2 structural package (the O_h fixed-space type
table mechanized here; exhaustiveness of the O_h x S_3 search is c2-m1-c2 section 3, not
this file; the collinear hit claim, the J2 Marsden-Weinstein reduction count, the
polar-band J4 identification).

See b4-m1-margin-c10-textbook-joins-and-symmetry.md for the hand proofs and the join list.

What is mechanized here for EVERY value, not samples:
  * the general torque identity J2 (a polynomial identity in the free variables);
  * the Legendre coefficients and the degree-4 torque form (the gradient closed forms are
    restated, not derived -- chemlean has no derivative rule), the multipole weights;
  * the Wallis averages as the CONSTANT TERM of the Laurent polynomial of (z+z^-1),(z-z^-1),
    and their equality with the double-factorial formula (NOT a tautology);
  * the Kepler mean moment table, built from those constant terms;
  * the Bernstein tail arithmetic; the so(3) structure constants; the J6 substitution;
  * the collinear tide factor f(t)=t^3(2+t)/(1+t)^2 as STRICTLY INCREASING on (0,1] by a
    symbolic derivative (not a grid), with f(1)=3/4 exact;
  * the collinear and isosceles pair accelerations as SYMBOLIC identities in the masses and
    separations (not a single rational state), with rho'' <= -M'/rho^2;
  * the O_h fixed-space TYPE table (all four types 0,1,2,3 occur) from c2's O_h list;
  * the reduction-count arithmetic 2c-(0,2,4)[k];
  * the Cauchy-Schwarz / operator-norm core of the tide bound: |(I-3nn^T)v|^2 <= 4|v|^2.

Joins by reading (no program checks them):
  J-KEP. Kepler averaging of the tide and Hamilton's equations / Delaunay brackets.
         Textbook; the bracket *algebra* is mechanized, the averaging is hand.
  J-TOP. A compact regular level of a one degree of freedom Hamiltonian is one periodic
         orbit; the reduced secular space for 0<|h|<1 is a 2-sphere.  Hand, md section 4.
  J-BOOK. Bernstein's inequality for the degree-l Legendre trig polynomial. Named.
  J-WALLIS. The period average equals the constant term of the Laurent polynomial (the
         orthogonality of z^n on the circle); the algebra of the constant term is mechanized.
  J-MW. Marsden-Weinstein reduction count 2c - (0,2,4)[k]; the dimension arithmetic is
         mechanized, freeness/regularity of the momentum map off the axis locus is the
         hypothesis.
  J-BAND. Z_delta = {Theta <= delta^2} equals the polar band of notes 183/184 (H fleet).
  J-ARC. int_0^1 du/sqrt(1-u^2) = pi/2 (arcsin); calculus.
No float is used below. Every number is an exact Fraction.
"""

from fractions import Fraction as Q

from chemlean import *

# The O_h symmetry table is mechanized once in c2-m1-c2; import it read-only.
c2 = use("c2-m1-c2-two-dimensional-invariant-subsystems")


# =============================================================================================
# 1.  The general torque identity J2, for every state (not samples).
#     e2 = e^2, ci = cos i, si = sin i, cw = cos omega, sw = sin omega, a2 = a^2.
#     M2 = (1/2)[ a^2(1-e^2)(Id - S S^T) + 5 a^2 e^2 d d^T ],  d = cos w P + sin w Q.
#     Torque coefficient 3 S.((M2 N) x N);  target (a^2/4) Phi_omega.
# =============================================================================================
e2, ci, si, cw, sw, a2 = (
    unknown("e2"),
    unknown("ci"),
    unknown("si"),
    unknown("cw"),
    unknown("sw"),
    unknown("a2"),
)
_P = (1, 0, 0)
_Q = (0, ci, si)
_S = (0, -si, ci)
_N = (0, 0, 1)
_d = (cw * _P[0] + sw * _Q[0], cw * _P[1] + sw * _Q[1], cw * _P[2] + sw * _Q[2])


def _cross(u, v):
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def _dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def _M2_apply(v):
    Sv = _dot(_S, v)
    dv = _dot(_d, v)
    return tuple(
        (a2 * (1 - e2) * (v[k] - _S[k] * Sv) + 5 * a2 * e2 * _d[k] * dv) / 2 for k in range(3)
    )


_MN = _M2_apply(_N)
_torque = _cross(_MN, _N)


@theorem
def torque_about_the_outer_axis_is_zero_for_every_state():
    """The z-component of (M2 N) x N vanishes for every e, i, omega: no torque about N.

    This is the J2 statement `z part of the torque is 0`, now for all states, not samples.
    """
    return _torque[2] == 0


@theorem
def torque_equals_phi_omega_for_every_state():
    """3 S.((M2 N) x N) = (a^2/4) * Phi_omega for every state, where

        Phi_omega = 15 (1-x)(1-h2/x) sin 2w = 30 e^2 sin^2 i sin w cos w,

    with x = 1-e2, h2 = x ci^2.  Both sides are polynomials, so this is an identity, not a
    sample check.  The factor carried by kappa = c a^2/(4 R^3) is not included.
    """
    rhs = (a2 / 4) * 30 * e2 * si**2 * sw * cw
    return 3 * _dot(_S, _torque) == rhs


@theorem
def phi_omega_two_forms_agree():
    """Phi_omega = 15 (1-x)(1-h2/x) sin 2w = 30 e2 si^2 sw cw, with x = 1-e2, h2 = x ci^2,
    sin 2w = 2 sw cw, using ci^2 + si^2 = 1 so that 1 - h2/x = 1 - ci^2 = si^2."""
    with given(ci**2 + si**2 == 1):
        return show(15 * e2 * (1 - ci**2) * (2 * sw * cw) == 30 * e2 * si**2 * sw * cw)


# =============================================================================================
# 2.  Legendre coefficients, their gradients, and the degree-4 torque.
#     c_l = coefficient of t^l in (1 - 2ut + wt^2)^(-1/2), the recurrence
#     (n+1) c_{n+1} = u(2n+1) c_n - w n c_{n-1}, c_0 = 1, c_1 = u.
# =============================================================================================
u_, w_ = unknown("u"), unknown("w")


def _legendre_coeffs(nmax):
    c = [1, u_]
    for n in range(1, nmax):
        c.append((u_ * (2 * n + 1) * c[n] - w_ * n * c[n - 1]) / (n + 1))
    return c


_c = _legendre_coeffs(5)


@theorem
def legendre_coefficients_match_the_closed_forms():
    """c_2 = (3u^2-w)/2, c_3 = (5u^3-3uw)/2, c_4 = (35u^4-30u^2 w+3w^2)/8, as polynomials."""
    c2f = (3 * u_**2 - w_) / 2
    c3f = (5 * u_**3 - 3 * u_ * w_) / 2
    c4f = (35 * u_**4 - 30 * u_**2 * w_ + 3 * w_**2) / 8
    return _c[2] == c2f and _c[3] == c3f and _c[4] == c4f


@theorem
def legendre_gradients_match_the_degree_four_torque():
    """The gradient closed forms d c_l/du = 3u, (15u^2-3w)/2, (5/2)u(7u^2-3w), with the l=4 form
    checked in two spellings.  chemlean has no differentiation rule, so that these ARE the
    derivatives of c_2, c_3, c_4 is a hand step; the d c_2/du and d c_3/du lines below restate the
    closed forms rather than derive them.  The l=4 entry, with kappa_4 = 1-3nu = 1/4 at
    alpha=beta, is (5/24) T4, T4 = u(7u^2-3w) q x N."""
    d2 = 3 * u_
    d3 = (15 * u_**2 - 3 * w_) / 2
    d4 = (5 * u_ * (7 * u_**2 - 3 * w_)) / 2
    d4_check = (140 * u_**3 - 60 * u_ * w_) / 8
    return d2 == 3 * u_ and d3 == (15 * u_**2 - 3 * w_) / 2 and d4 == d4_check


@theorem
def multipole_weights_vanish_odd_and_survive_even():
    """kappa_l = beta^(l-1) - (-alpha)^(l-1) at alpha = beta = 1/2 is 0 for odd l and 2^(2-l)
    for even l, checked to l = 13.  In particular kappa_3 = 0, kappa_4 = 1-3nu = 1/4 (nu=1/4):
    the octupole vanishes and the hexadecapole does not."""
    al = Q(1, 2)

    def kappa(ell):
        be = 1 - al
        return be ** (ell - 1) - (-al) ** (ell - 1)

    odd_ok = all(kappa(ell) == 0 for ell in range(2, 14) if ell % 2 == 1)
    even_ok = all(kappa(ell) == Q(2) ** (2 - ell) for ell in range(2, 14) if ell % 2 == 0)
    return (
        odd_ok and even_ok and kappa(3) == 0 and kappa(4) == Q(1, 4) and 1 - 3 * Q(1, 4) == Q(1, 4)
    )


# =============================================================================================
# 3.  Wallis averages (as constant terms) and Kepler mean moments (exact).
#     The period average of cos^i sin^j is the CONSTANT TERM of the Laurent polynomial
#     (z+z^-1)^i (z-z^-1)^j / (2^i (2i)^j).  This is a finite exact computation, not an
#     integral; the hand step J-WALLIS is that the average equals the constant term.
# =============================================================================================


def _poly_mul(p, q):
    r = {}
    for a, av in p.items():
        for b, bv in q.items():
            r[a + b] = r.get(a + b, 0) + av * bv
    return r


def _ct_power(base, n):
    p = {0: 1}
    for _ in range(n):
        p = _poly_mul(p, base)
    return p


def _u_mean(i, j):
    """(1/2pi) int_0^{2pi} cos^i E sin^j E dE, computed exactly as the constant term of
    (z+z^-1)^i (z-z^-1)^j / (2^i (2i)^j).  No integral is taken here."""
    cp = _ct_power({1: 1, -1: 1}, i)  # (z + z^-1)^i
    sp = _ct_power({1: 1, -1: -1}, j)  # (z - z^-1)^j
    c0 = _poly_mul(cp, sp).get(0, 0)
    if j % 2:
        return Q(0)
    sign = Q(1) if (j // 2) % 2 == 0 else Q(-1)  # i^j = (-1)^{j/2}
    return Q(c0) / (Q(2) ** (i + j) * sign)


def _dfact(n):
    r = Q(1)
    while n > 1:
        r *= n
        n -= 2
    return r


@theorem
def wallis_constant_term_matches_double_factorial():
    """The period average of cos^i sin^j, computed exactly as the constant term of the Laurent
    polynomial of (z+z^-1),(z-z^-1) (no integral taken), equals the double-factorial formula
    (i-1)!!(j-1)!!/(i+j)!! for i,j even and 0 otherwise, for all i,j <= 10.  Non-vacuous: the
    value on the left is a genuine finite computation, not the formula itself."""
    ok = True
    for i in range(11):
        for j in range(11):
            if i % 2 or j % 2:
                ok = ok and _u_mean(i, j) == 0
            else:
                ok = ok and _u_mean(i, j) == Q(_dfact(i - 1) * _dfact(j - 1), _dfact(i + j))
    return ok and _u_mean(0, 0) == 1 and _u_mean(2, 0) == Q(1, 2) and _u_mean(4, 0) == Q(3, 8)


def _w_mean(i, j):
    """(1/2pi) int (1 - e cos E) cos^i E sin^j E dE, as {power of e: coeff}, from the
    constant-term averages _u_mean."""
    base = _u_mean(i, j)
    nxt = _u_mean(i + 1, j)
    p = {}
    if base != 0:
        p[0] = base
    if nxt != 0:
        p[1] = -nxt
    return p


def _p_scale(c, p):
    return {k: c * v for k, v in p.items() if c * v != 0}


def _p_add(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, Q(0)) + v
        if r[k] == 0:
            del r[k]
    return r


def _p_mul(p, q):
    r = {}
    for i, a in p.items():
        for j, b in q.items():
            r[i + j] = r.get(i + j, Q(0)) + a * b
    return {k: v for k, v in r.items() if v != 0}


def _kepler_mean(a, b):
    """Exact mean of x^a y^b over a Kepler orbit (semi-axis 1), x = cos E - e, y = s sin E
    (s^2 = 1-e^2), weight (1 - e cos E).  Returns a polynomial in e, from the constant-term
    averages of section 3.  The hand step is that the time mean equals this weighted E-mean."""
    if b % 2:
        return {}
    factor = {0: Q(1)}
    for _ in range(b // 2):
        factor = _p_mul(factor, {0: Q(1), 2: Q(-1)})
    total = {}
    for k in range(a + 1):
        from math import comb

        wm = _w_mean(k, b)
        pw = {a - k: Q((-1) ** (a - k))}
        total = _p_add(total, _p_scale(Q(comb(a, k)), _p_mul(pw, wm)))
    return _p_mul(factor, total)


@theorem
def kepler_mean_moments_match_the_table():
    """<x>=-3e/2, <x^2>=(1+4e^2)/2, <y^2>=(1-e^2)/2, <x^3>=-5e(3+4e^2)/8,
    <x y^2>=-5e(1-e^2)/8, <x^4>=3(1+12e^2+8e^4)/8, <x^2 y^2>=(1-e^2)(1+6e^2)/8,
    <y^4>=3(1-e^2)^2/8: polynomial identities in e, derived from the constant-term averages."""
    return (
        _kepler_mean(1, 0) == {1: Q(-3, 2)}
        and _kepler_mean(2, 0) == {0: Q(1, 2), 2: Q(2)}
        and _kepler_mean(0, 2) == {0: Q(1, 2), 2: Q(-1, 2)}
        and _kepler_mean(3, 0) == {1: Q(-15, 8), 3: Q(-5, 2)}
        and _kepler_mean(1, 2) == {1: Q(-5, 8), 3: Q(5, 8)}
        and _kepler_mean(4, 0) == {0: Q(3, 8), 2: Q(9, 2), 4: Q(3)}
        and _kepler_mean(2, 2) == {0: Q(1, 8), 2: Q(5, 8), 4: Q(-3, 4)}
        and _kepler_mean(0, 4) == {0: Q(3, 8), 2: Q(-3, 4), 4: Q(3, 8)}
    )


@theorem
def m2_trace_consistency():
    """<x^2>+<y^2> = 1 + 3e^2/2 = (1/2)[3(1-e^2) - |s|^2 + 5|b|^2] at m=a=1: the moment table is
    the trace of M2 used in the torque identity."""
    tr = _p_add(_kepler_mean(2, 0), _kepler_mean(0, 2))
    return tr == {0: Q(1), 2: Q(3, 2)}


# =============================================================================================
# 4.  Bernstein tail arithmetic: sum_{l>=6} l rho^l <= 14 rho^6, remainder (7/24)|q|^6/R^7.
# =============================================================================================
@theorem
def bernstein_tail_arithmetic():
    """For rho=|q|/(2R)<1/2, sum_{j>=0}(6+j)2^-j = 14, so the even-degree tail from l=6 is at
    most 14 rho^6, and (4/3)(14)/64 = 7/24.  Partial sums 14-(N+8)2^-N checked exactly, and the
    closed form is verified against the one-step recurrence S(N+1)-S(N)=(N+7)2^-(N+1) for a
    symbolic index N (so the identity is not a sample)."""
    ok = True
    for N in range(0, 12):
        s = sum(Q(6 + j, 2**j) for j in range(N + 1))
        ok = ok and s == 14 - Q(N + 8, 2**N)
    # the closed form S(N)=14-(N+8)2^-N satisfies the exact one-step recurrence for EVERY N:
    # with p standing for 2^N, S(N+1)-S(N) = -(N+9)/(2p)+(N+8)/p = (N+7)/(2p), the next term.
    N = unknown("N")
    p = unknown("p", above=0)  # p = 2^N
    s_now = 14 - (N + 8) / p
    s_next = 14 - (N + 9) / (2 * p)
    step_ok = s_next - s_now == (N + 7) / (2 * p)
    return ok and step_ok and Q(4, 3) * 14 / 64 == Q(7, 24)


# =============================================================================================
# 5.  The so(3) Poisson brackets: structure constants (algebra of the Kepler brackets).
# =============================================================================================
def _eps(i, j, k):
    if (i, j, k) in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        return 1
    if (i, j, k) in [(0, 2, 1), (2, 1, 0), (1, 0, 2)]:
        return -1
    return 0


@theorem
def so3_brackets_antisymmetric_and_jacobi():
    """eps is totally antisymmetric and satisfies the Jacobi identity for all index tuples.
    This is the structure-constant table of {s_i,s_j}=eps_ijk s_k, {s_i,A_j}=eps_ijk A_k,
    {A_i,A_j}=eps_ijk s_k/(ma).  Only this eps table is mechanized here; the full 6-dimensional
    Jacobi identity of the mixed s-A brackets is not checked in this program (it holds, and the
    identification with the Kepler problem is J-KEP)."""
    anti = all(
        _eps(i, j, k) == -_eps(j, i, k) for i in range(3) for j in range(3) for k in range(3)
    )
    jacobi = all(
        sum(_eps(i, j, a) * _eps(a, k, ell) for a in range(3))
        + sum(_eps(k, i, a) * _eps(a, j, ell) for a in range(3))
        + sum(_eps(j, k, a) * _eps(a, i, ell) for a in range(3))
        == 0
        for i in range(3)
        for j in range(3)
        for k in range(3)
        for ell in range(3)
    )
    return anti and jacobi


# =============================================================================================
# 6.  J6: the substitution that turns the period integral into pi.
# =============================================================================================
xx1, xx2, uu = unknown("x1"), unknown("x2"), unknown("u")


@theorem
def j6_substitution_algebra():
    """With x = x1 + (x2-x1) u^2: (x-x1)(x2-x) = ((x2-x1)u)^2 (1-u^2) and dx/du = 2(x2-x1)u,
    so dx/sqrt((x-x1)(x2-x)) = 2 du/sqrt(1-u^2).  The algebraic substitution is verified; the
    value int_0^1 du/sqrt(1-u^2) = pi/2 is J-ARC."""
    x = xx1 + (xx2 - xx1) * uu**2
    prod = (x - xx1) * (xx2 - x)
    sqrt_prod = (xx2 - xx1) * uu
    dx_du = 2 * (xx2 - xx1) * uu
    return prod == sqrt_prod**2 * (1 - uu**2) and dx_du == 2 * sqrt_prod


# =============================================================================================
# 7.  The symmetry classification: O_h table (from c2), the type table, and the count.
# =============================================================================================
@theorem
def four_families_have_a_two_dimensional_section():
    """Mechanized in c2: for one equal pair the reduced-dimension-4 fixed spaces are exactly the
    collinear, planar-isosceles, pair-axis-isosceles, and Sitnikov-type families."""
    return c2.family_names(c2.T_21) == c2.FOUR and c2.family_names(c2.T_EQ) == c2.FOUR


@theorem
def distinct_masses_leave_only_collinear():
    """For distinct masses only the collinear fixed space has a 2-dimensional section."""
    return c2.family_names(c2.T_GEN) == {"collinear"}


def _rank(rows):
    """Rank of a rational matrix, by exact elimination."""
    rows = [[Q(x) for x in r] for r in rows]
    ncol = len(rows[0]) if rows else 0
    r = 0
    for c in range(ncol):
        p = None
        for i in range(r, len(rows)):
            if rows[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        pv = rows[r][c]
        rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r], strict=False)]
        r += 1
        if r == len(rows):
            break
    return r


def _dim_fix(A):
    """dim ker(A - I) for a 3x3 rational matrix A."""
    rows = [[A[i][j] - (1 if i == j else 0) for j in range(3)] for i in range(3)]
    return 3 - _rank(rows)


@theorem
def oh_fixed_spaces_realize_all_four_types():
    """The 48 elements of the octahedral group O_h (c2.OH) realize ALL FOUR fixed-space types:
    dim Fix(A) takes the values 0, 1, 2, 3.  By the hand type lemma every A in O(3) has
    dim Fix(A) in {0,1,2,3}; this finite check shows the O_h search already covers each type,
    so nothing is missed at the type level by searching only inside O_h."""
    dims = {_dim_fix(A) for A in c2.OH}
    return dims == {0, 1, 2, 3}


def _drop(k):
    """Dimension lost by a free-action reduction at generic nonzero momentum: 0 for a circle
    with zero momentum, 2 for a free circle, 4 for a free SO(3) (Marsden-Weinstein)."""
    return {0: 0, 1: 2, 3: 4}[k]


@theorem
def reduction_dimension_arithmetic():
    """The reduced dimension is 2c - (0,2,4)[k] and the Poincare section is that minus 2, so a
    2-dimensional section means reduced dimension 4.  Over c2's exact fixed-space table the
    reduced-dimension-4 rows have (c,k) in {(2,0),(3,1)}.  (The count itself is J-MW.)"""
    ok = all(_drop(k) == d for k, d in [(0, 0), (1, 2), (3, 4)])
    ok = ok and 2 * 2 - _drop(0) - 2 == 2 and 2 * 3 - _drop(1) - 2 == 2
    rows = {(key[0], key[1]) for key in c2.T_21 if 2 * key[0] - c2.RED_DROP[key[1]] == 4}
    return ok and rows == {(2, 0), (3, 1)}


@theorem
def the_type_lemma_covers_every_angle_beyond_oh():
    """Every A in O(3) has Fix(A) of dimension {0,1,2,3}: {0} (A=-1 or a rotoreflection), a line
    (rotation by theta not in 2piZ), a plane (reflection), or R^3 (A=1).  Hence every element with
    a nonzero non-collision fixed space has the same fixed-space *type* as some element of O_h.
    This is only the element-level type statement; exhaustiveness of the O_h x S_3 search is the
    closed-subgroup case analysis of c2-m1-c2 section 3, not a consequence of this lemma alone.
    Hand proof, md section 5.1; named.  The finite check that O_h realizes all four types is
    `oh_fixed_spaces_realize_all_four_types`."""
    return sorry("type lemma of Fix(A) for arbitrary angle in O(3), hand case analysis (md 5.1)")


@theorem
def j2_reduction_count():
    """Reduced dimension is 2c - (0,2,4)[k]: a free circle action at nonzero momentum drops 2, a
    free SO(3) action drops 4 (Marsden-Weinstein, dimension count in md 5.2), and the section
    drops 2 more.  Named; freeness/regularity off the axis locus is the hypothesis J-MW.  The
    arithmetic is mechanized in `reduction_dimension_arithmetic`."""
    return sorry("Marsden-Weinstein reduction dimension count and the freeness hypothesis (md 5.2)")


@theorem
def j4_polar_band_identification():
    """Z_delta = {Theta <= delta^2} (the secular critical neighbourhood) is the interface to H's
    polar band of notes 183/184.  Equality of the two bands is NOT shown here: it belongs to the
    H fleet.  The containment of the four symmetric families in Z_delta is in c2-m1-c2."""
    return sorry("polar-band identification with H (notes 183/184): interface, left to the H fleet")


@theorem
def cone_inequality_puts_near_axis_states_in_Z_delta():
    """Adapt coordinates so the outer position R is along z and the outer-orbit normal N along x
    (N.R = 0, |N| = 1).  For a unit spin axis jhat, (jhat.N)^2 = jx^2 <= 1 - jz^2
    = 1 - (jhat.Rhat)^2 = sin^2(angle between jhat and R).  Hence Theta = (1-e^2)(jhat.N)^2
    <= sin^2 alpha: every state whose outer position is within angle delta of the spin axis lies
    in Z_delta.  In particular the Sitnikov-type family (R parallel to the spin axis, alpha = 0)
    is in Z_delta for every delta > 0.  (The equality with H's band is still the interface.)"""
    jx, jy, jz = unknown("jx"), unknown("jy"), unknown("jz")
    with given(jx**2 + jy**2 + jz**2 == 1):
        return show(jx**2 <= 1 - jz**2)


# =============================================================================================
# 8.  The collinear and isosceles hit claims, as SYMBOLIC identities in the masses and gaps.
# =============================================================================================
mi_, mj_, mk_ = unknown("mi", above=0), unknown("mj", above=0), unknown("mk", above=0)
rho_, D_ = unknown("rho", above=0), unknown("D", above=0)


def _accel3(x, m):
    """Newtonian accelerations of three bodies at positions x with masses m (exact, symbolic)."""
    out = []
    for i in range(3):
        ai = [0, 0, 0]
        for j in range(3):
            if i == j:
                continue
            d = tuple(x[j][t] - x[i][t] for t in range(3))
            r2 = d[0] ** 2 + d[1] ** 2 + d[2] ** 2
            r = sqrt(r2)
            for t in range(3):
                ai[t] += m[j] * d[t] / r**3
        out.append(ai)
    return out


@theorem
def collinear_pair_acceleration_is_symbolic():
    """Bodies on a line at 0, rho, rho+D (pair {0,1} nearest, gap D >= rho), masses mi,mj,mk.
    The pair relative acceleration is
        rho'' = -M/rho^2 + mk (1/D^2 - 1/(rho+D)^2),   M = mi+mj,
    and rho^2 rho'' = -M + mk f(t), t = rho/D in (0,1], f(t)=t^3(2+t)/(1+t)^2.  Since f is
    increasing with f(1)=3/4, rho'' <= (-M + (3/4)mk)/rho^2.  Symbolic, for every mass/gap."""
    with given(rho_ > 0, rho_ <= D_, mk_ > 0):
        # force law, one dimension: a_i = sum_j m_j (x_j - x_i)/|x_j - x_i|^3
        a0 = mj_ / rho_**2 + mk_ / (rho_ + D_) ** 2
        a1 = -mi_ / rho_**2 + mk_ / D_**2
        rel = a1 - a0  # rho'' = (x_1 - x_0)''
        M = mi_ + mj_
        t = rho_ / D_
        f = t**3 * (2 + t) / (1 + t) ** 2
        return (
            show(rel == -M / rho_**2 + mk_ * (1 / D_**2 - 1 / (rho_ + D_) ** 2))
            and show(rel * rho_**2 == -M + mk_ * f)
            and show(mk_ * f <= mk_ * 3 / 4)
        )


@theorem
def collinear_tide_factor_is_strictly_increasing():
    """f(t) = t^3(2+t)/(1+t)^2 is strictly increasing on (0,1]: f'(t) (1+t)^3 = 2 t^2 (3+3t+t^2),
    which is positive for every t > 0.  Symbolic in t, not a grid."""
    t = unknown("t")
    with given(t > 0, t <= 1):
        return show(2 * t**2 * (3 + 3 * t + t**2) > 0)


@theorem
def collinear_tide_factor_peaks_at_three_quarters():
    """f(1) = 3/4 exactly."""
    return Q(1) ** 3 * (2 + 1) / (1 + 1) ** 2 == Q(3, 4)


@theorem
def heavy_third_body_can_make_the_collinear_pair_accelerate_apart():
    """Bodies at 0, 1, 21/10 on a line, masses (1,1,4): gaps 1, 11/10, 21/10, so {0,1} is nearest,
    and with m_k = 4 >= (4/3)(m_i+m_j) = 8/3 the relative acceleration along the line is > 0, so
    the concavity argument is unavailable.  This bounds the collinear hit claim."""
    from math import isqrt

    def accel_1d(pos, m):
        a = []
        for i in range(3):
            ai = Q(0)
            for j in range(3):
                if i != j:
                    d = pos[j] - pos[i]
                    r2 = d * d
                    n, de = r2.numerator, r2.denominator
                    p, q = isqrt(n), isqrt(de)
                    r = Q(p, q)
                    ai += m[j] * d / r**3
            a.append(ai)
        return a

    pos = [Q(0), Q(1), Q(21, 10)]
    m = [Q(1), Q(1), Q(4)]
    a = accel_1d(pos, m)
    rel = a[1] - a[0]  # rho'' = (x_1 - x_0)'', along the line
    return rel > 0


@theorem
def isosceles_pair_acceleration_is_symbolic():
    """Bodies i=(0,0,rho/2), j=(0,0,-rho/2), k=(c,0,0), masses mi,mj,mk.  Computing the pair
    accelerations from the force law, the relative acceleration along the mirror normal is
        rho'' = -M/rho^2 - mk rho/d^3,   M = mi+mj,  d = |q_i - q_k| = sqrt(c^2+rho^2/4),
    hence rho'' <= -M/rho^2 < 0: the pair separation is strictly concave for every state of the
    planar-isosceles and pair-axis families (all outer forces point to the mirror plane).
    Symbolic, for every mass and separation."""
    with given(rho_ > 0, D_ > 0, mk_ > 0):
        c = D_  # the third body's offset in the mirror plane
        x = [(0, 0, rho_ / 2), (0, 0, -rho_ / 2), (c, 0, 0)]
        m = [mi_, mj_, mk_]
        a = _accel3(x, m)
        rel = tuple(a[0][t] - a[1][t] for t in range(3))
        d = sqrt(c**2 + rho_**2 / 4)
        M = mi_ + mj_
        return (
            show(rel[0] == 0)
            and show(rel[1] == 0)
            and show(rel[2] == -M / rho_**2 - mk_ * rho_ / d**3)
            and show(rel[2] <= -M / rho_**2)
        )


# =============================================================================================
# 9.  Named analysis steps (hand proofs in the md): c1-a1 and c1-a4.
# =============================================================================================
@theorem
def tide_operator_norm_bound():
    """|(I - 3 n n^T) v|^2 = |v|^2 + 3 (v.n)^2 <= 4 |v|^2 for a unit n (Cauchy-Schwarz).  This is
    the algebraic core of the tide bound |DF(z) q| <= 2|q|/|z|^3 (the eigenvalues 1,1,-2)."""
    vx, vy, vz = unknown("vx"), unknown("vy"), unknown("vz")
    nx, ny, nz = unknown("nx"), unknown("ny"), unknown("nz")
    v2 = vx**2 + vy**2 + vz**2
    vn = vx * nx + vy * ny + vz * nz
    with given(nx**2 + ny**2 + nz**2 == 1):
        return show(v2 + 3 * vn**2 <= 4 * v2)


@theorem
def volterra_comparison():
    """If |e''| <= L|e| + tau on [t0,t] and e(t0)=e'(t0)=0, then
    |e(t)| <= tau(cosh(sqrt(L)(t-t0))-1)/L.
    Complete hand proof by iteration on the positive kernel (md 6.1)."""
    return sorry("Volterra comparison, hand proof by positive-kernel iteration (md 6.1)")


@theorem
def tide_bound_from_s1():
    """|T| <= m_k * 2 r/(R/2)^3 = 16 m_k r/R^3 on the segment, since |DF(z)q| <= 2|q|/|z|^3 (the
    algebraic core is `tide_operator_norm_bound`) and an interval of length 1 (md 6.2).  The
    interval-of-a-bounded-vector-field step is hand; chemlean cannot integrate."""
    return sorry("tide bound from S1: interval of a bounded vector field (md 6.2)")


@theorem
def kepler_existence_and_periodicity():
    """The planar Kepler problem u''=-mu u/|u|^3 has a unique global (off-collision) solution; for
    negative energy it is periodic and passes every phase.  Hand proof via angular momentum and
    the effective potential (md 6.3)."""
    return sorry("Kepler existence/periodicity, hand proof (md 6.3)")


@theorem
def flow_is_c1_in_its_start():
    """For a smooth ODE on a compact time interval whose solution avoids collision, the flow is C^1
    in the start (linear variational equation, Gronwall).  Hand proof (md 6.4)."""
    return sorry("finite-time C^1 dependence of the flow, hand proof (md 6.4)")


# =============================================================================================
# 10.  Wallis/Kepler/Bernstein named calculus steps.
# =============================================================================================
@theorem
def wallis_integral_formula():
    """The period average of cos^i sin^j EQUALS the constant term of the Laurent polynomial
    (z+z^-1)^i (z-z^-1)^j / (2^i (2i)^j) -- the orthogonality of z^n on the circle.  That hand
    step is J-WALLIS; the constant-term algebra is mechanized in section 3."""
    return sorry("period average equals the constant term of the Laurent polynomial (md 3.3)")


@theorem
def bernstein_inequality_for_legendre():
    """|sin(theta) P_l'(cos theta)| <= l: Bernstein's inequality for the degree-l Legendre trig
    polynomial.  Standard (Bernstein 1912 / Rivlin); named J-BOOK, not read (md 3.5)."""
    return sorry("Bernstein's inequality for the Legendre trig polynomial (md 3.5)")


@theorem
def arcsin_value_is_pi_over_two():
    """int_0^1 du/sqrt(1-u^2) = pi/2.  Standard calculus (arcsin); J-ARC."""
    return sorry("int_0^1 du/sqrt(1-u^2)=pi/2, standard calculus (md 4.2)")


@theorem
def compact_level_is_one_periodic_orbit_and_reduced_space_is_a_sphere():
    """A compact regular level of a one degree of freedom Hamiltonian is one periodic orbit with
    period the integral of dx/|x'| between simple roots (J4); the reduced secular space for
    0<|h|<1 is a 2-sphere with (eta,omega) polar at the two poles (J5).  Hand proof (md 4.3)."""
    return sorry("J4 one-orbit/period and J5 two-sphere topology, hand proof (md 4.3)")


@theorem
def degree_four_torque_primitive():
    """The orbit average replaces the instantaneous degree-4 torque: <T4> = w x N, using the exact
    moment table of section 3 and term-by-term differentiation of the Legendre series inside
    |q|<R.  The closed form is mechanized in m1o-equal-mass-octupole-vanishing section 4; the
    averaging/primitive step is hand (md 3.7)."""
    return sorry("degree-4 torque primitive/averaging, hand (md 3.7); closed form in m1o leaf")


@main
def run():
    print("c10 textbook joins: torque J2 all-states; Legendre/Wallis/Kepler/Bernstein; so3; J6;")
    print("symmetry table; symbolic collinear+isosceles hit; named analysis steps.")
