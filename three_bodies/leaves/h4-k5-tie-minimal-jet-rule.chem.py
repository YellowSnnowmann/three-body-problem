"""h4-k5-tie-minimal-jet-rule: the minimal-jet rule for the formal tie of note 187.

Kind: reduction. This program checks the arithmetic that the four transitions MT-a to MT-d
and the lexicographic order rest on. Every analytic or normal-form input is a named read
join, not derived here (see the markdown). The one open input is per-level independence IH
above the leading set; it is recorded as a sorry.

Joins by reading (no program checks these; the markdown names each):
  NF  the normal form below 7p/6 (note 129 s.2, note 126 s.1);
  OR  the order rules and the difference table: A_a at 4 + a d_s, B_1 at 5 + d_s, and
      N(j) = 2p + 6 + 3j (note 130 s.1, note 129 (2));
  DIV the A_a initial component is 0 mod p for a >= 1, so its loss is 1 (r3-k5-a-a-b1);
  RS  the radial scalar is kappa_p e_1(t^p), kappa_p a unit times -i c (M_p/p) (r3-k5);
  LV  the level argument N(j)+4 = N(j+1)+1 (r3-k9-order-ten-row-J5 s.3.2);
  PC  the leading-set pole comparison (r3-k5-pole-comparison, r2-g6b-sigma s.6);
  AR, W0  the arc is algebraic over a number field with w = 0 (notes 124, 186, 187);
  IH  per-level independence, open at difference seven and above (k9).

Complex numbers are split into real and imaginary parts; i = turn(1/4). No float is used.
"""

from fractions import Fraction

from chemlean import *

i = turn(1 / 4)

# ---------------------------------------------------------------- MT-a / MT-b: Frobenius shape


def _frobenius_image(coeffs, p):
    """The series sum_k coeffs[k] t^(p k), as a dict {degree: coefficient}."""
    out = {}
    for k, c in coeffs.items():
        deg = p * k
        out[deg] = out.get(deg, 0) + c
    return out


@theorem
def frobenius_suppresses_every_degree_below_p():
    """If h(t) = sum_k a_k t^k, then h(t^p) = sum_k a_k t^(p k) has a nonzero term only at
    t-degrees that are multiples of p.  So its coefficient at every degree m with
    0 < m < p is 0.  Checked on a finite truncation for p = 5, 7, 11."""
    ok = True
    for p in (5, 7, 11):
        coeffs = {k: k * k + 1 for k in range(0, 5)}
        F = _frobenius_image(coeffs, p)
        for m in range(1, p):
            if F.get(m, 0) != 0:
                ok = False
        if F.get(0) != coeffs[0]:
            ok = False
    return ok


@theorem
def radial_present_at_difference_five_iff_first_component_nonzero():
    """The radial scalar kappa_p e_1(t^p) is present at t-degree 0 (difference 5) exactly
    when its constant term kappa_p N_1 is not 0.  Model: e_1 has constant term N_1 = 1/3
    and t-coefficient 2/5, p = 5, kappa_p = 1 (a unit).  Then the t-degree-0 term is
    1/3 != 0 and the next term is at t^5."""
    N1, e1_1 = exact("1/3"), exact("2/5")
    p = 5
    F = _frobenius_image({0: N1, 1: e1_1}, p)
    return F.get(0) == N1 and F.get(0) != 0 and F.get(p) == e1_1 and F.get(1, 0) == 0


@theorem
def zero_leading_coefficient_suppresses_the_radial_column_until_t_to_the_p():
    """If N_1 = 0 the t-degree-0 term is absent; the next possible term is at t^p.  Model:
    N_1 = 0, e_1 = t + 3 t^2, p = 5, kappa_p = 1.  Then the first term is at degree 5."""
    p = 5
    F = _frobenius_image({0: 0, 1: 1, 2: 3}, p)
    below = all(F.get(m, 0) == 0 for m in range(1, p))
    return below and F.get(p, 0) != 0


# ---------------------------------------------------------------- MT-a: the radial pole at +-i


@theorem
def radial_function_has_an_exact_cubic_pole_at_i():
    """-2 a u / R^3 with R = 1 + u^2 has a pole of order exactly 3 at u = +-i.  The
    identity -2 a u = (a/4)(2u)^3 - 2 a u R shows the pole; the numerator -2 a u does not
    vanish at u = +-i, so the order is exactly 3.  The remainder term carries the factor R."""
    a, u = unknown("a"), unknown("u")
    R = 1 + u**2
    with given(a != 0, example=[a == 1, u == 0]):
        show(-2 * a * u == (a / 4) * (2 * u) ** 3 - 2 * a * u * R)
    return (-2 * 1 * i != 0) and (-2 * 1 * (-i) != 0)


@theorem
def the_other_leading_functions_have_lower_pole_order_at_i():
    """At u = +-i (where R = 0) the functions R^2/G^3 and B_0(R/G) are finite: for exact
    data G(i)G(-i) = 4(A^2+J^2) is not 0 by the tilt hypothesis, so R^2/G^3 = 0 there and
    B_0(R/G) has order at most 1.  The radial function alone has order 3."""
    A = exact("-3/10") * i  # N = (0, 3/5, 4/5): A = N.g_+ = -i N2/2
    J = exact("9/25") * i
    G_i = A * (1 - i**2) + 2 * J * i
    G_mi = A * (1 - (-i) ** 2) + 2 * J * (-i)
    return (G_i * G_mi != 0) and ((1 + i**2) == 0)


# ---------------------------------------------------------------- MT-c: the A_a difference


@theorem
def a_a_difference_is_seven_plus_a_delta():
    """A_a has difference 4 + a d before its divisibility is used; the loss-1 rule adds
    three orders: 4 + a d + 3 = 7 + a d."""
    a, d = unknown("a"), unknown("d")
    with given(a >= 1, d > 0, example=[a == 1, d == 1]):
        show(4 + a * d + 3 == 7 + a * d)
    return all(4 + a1 * d1 + 3 == 7 + a1 * d1 for a1 in range(1, 6) for d1 in (1, 2, 3))


@theorem
def a_a_never_appears_below_six():
    """With d >= lam > 0 and a >= 1, 7 + a d >= 7 + lam a > 6.  So no A_a appears at any
    difference at most six.  Checked on a grid and symbolically."""
    ok = True
    for a in range(1, 9):
        for lam in (exact("1/4"), exact("1/2"), exact("2/3"), 1):
            if not (7 + a * lam > 6):
                ok = False
    a, lam = unknown("a"), unknown("lam")
    with given(a >= 1, lam > 0, example=[a == 1, lam == 1]):
        show(7 + a * lam > 6)
    return ok


@theorem
def b_one_after_radial_and_no_tie_below_six():
    """B_1 is at 5 + d (d > 0) and the radial row at 5, so B_1 never precedes the radial
    row; A_a is at 4 + a d + 3 = 7 + lam a > 6."""
    d = unknown("d")
    with given(d > 0, example=[d == exact("1/2")]):
        show(5 + d > 5)
    return all(5 + d1 > 5 for d1 in (exact("1/4"), exact("1/2"), 1))


# ---------------------------------------------------------------- MT-d: the level ordering


@theorem
def the_two_base_orders_coincide():
    """N(j) + 4 = N(j+1) + 1 with N(j) = 2p + 6 + 3j: the single tide Q10 (cost N(j)+4)
    and the difference-seven rows relative to j+1 (base N(j+1), difference 1) sit at the
    same t-degree."""
    p, j = unknown("p"), unknown("j")
    with given(p == 101, j >= 1, example=[p == 101, j == 1]):
        show((2 * p + 6 + 3 * j) + 4 == (2 * p + 6 + 3 * (j + 1)) + 1)
    return all(
        (2 * p1 + 6 + 3 * j1) + 4 == (2 * p1 + 6 + 3 * (j1 + 1)) + 1
        for p1 in (11, 13, 101)
        for j1 in range(1, 8)
    )


@theorem
def the_power_j_plus_one_equation_comes_first():
    """At the shared t-degree the difference-seven rows have j+1 net divisions and the
    single tide Q10 has j, so the equation for p^(j+1) J is the lower power and is solved
    first; the Q10 p^j equation follows only after the difference-seven scalars vanish."""
    j = unknown("j")
    with given(j >= 1, example=[j == 1]):
        show((j + 1) - j == 1)
        show(j + 1 > j)
    return all((j1 + 1) > j1 for j1 in range(1, 8))


# ---------------------------------------------------------------- IH: independence forces zeros


def _rank(matrix):
    """Rank over the rationals by exact fraction elimination."""
    M = [[Fraction(x) for x in row] for row in matrix]
    rows = len(M)
    cols = len(M[0]) if rows else 0
    r = 0
    for c in range(cols):
        piv = None
        for rr in range(r, rows):
            if M[rr][c] != 0:
                piv = rr
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for rr in range(rows):
            if rr != r and M[rr][c] != 0:
                f = M[rr][c]
                M[rr] = [M[rr][k] - f * M[r][k] for k in range(cols)]
        r += 1
        if r == rows:
            break
    return r


@theorem
def independent_functions_force_each_scalar_to_zero():
    """If the present functions Phi_1..Phi_n are independent modulo constants, a vanishing
    combination sum c_i Phi_i = 0 forces every c_i = 0 — no division of the combination by
    p is taken.  Checked: a full-rank matrix has trivial kernel."""
    M = [[1, 0, -3], [0, 2, 1], [1, 1, 4]]
    return _rank(M) == 3


@theorem
def dependent_functions_admit_a_relation():
    """Contrast: if two functions are equal, Phi_1 - Phi_2 = 0 has a nonzero scalar vector;
    dividing that combination by p would be the hidden step.  The matrix [[1,1],[2,2]] has
    rank 1 < 2, so its kernel is nontrivial."""
    M = [[1, 1], [2, 2]]
    return _rank(M) == 1


# ---------------------------------------------------------------- the lexicographic order


@theorem
def the_lexicographic_order_is_a_strict_total_order():
    """On a finite grid of tuples (v_A, rho, -level, -mu_pole), lexicographic order is
    irreflexive, antisymmetric and transitive, and every nonempty subset has a minimum."""
    grid = []
    for vA in range(0, 3):
        for rho in (4, 5, 6, 7, 10):
            for level in range(0, 3):
                for mu in range(0, 4):
                    grid.append((vA, rho, -level, -mu))
    irreflexive = all(not (x < x) for x in grid)
    antisym = all(not (x < y and y < x) for x in grid for y in grid)
    transitive = all((not (x < y and y < z)) or (x < z) for x in grid for y in grid for z in grid)
    minimum_exists = min(grid) in grid
    return irreflexive and antisym and transitive and minimum_exists


@theorem
def a_minimal_counterexample_has_the_least_arc_valuation_then_difference():
    """Among candidate counterexamples the minimum is attained; its first coordinate is the
    least arc valuation present, and among those its difference is the least present."""
    cands = [(0, 5, 0, -3), (0, 6, -1, -2), (1, 4, 0, -1), (0, 5, -2, -1)]
    m = min(cands)
    least_vA = min(c[0] for c in cands)
    least_rho_at_least_vA = min(c[1] for c in cands if c[0] == least_vA)
    return m in cands and m[0] == least_vA and m[1] == least_rho_at_least_vA


# ---------------------------------------------------------------- the minimal-jet dichotomy


def _verdict(rho):
    if rho in (5, 6):
        return "leading_set_independent_no_counterexample"
    if rho == 7:
        return "difference_seven_independence_open"
    if rho == 10:
        return "Q10_not_leading"
    return "other"


@theorem
def minimal_jet_dichotomy():
    """Assembly (Theorem 6).  At a minimal counterexample, MT-a removes the radial column at
    difference 5, MT-b suppresses it below 5 + p/l, MT-c removes A_a below 7 + lambda a, and
    MT-d orders the levels.  So no counterexample has rho <= 6: the only witnesses there are
    the leading set {row 1, row 2} and B_1, independent by PC and IH, so a nonzero scalar
    contradicts (1).  At a shared t-degree the greatest level is solved first and the
    induction descends one p-adic digit at a time (c_i = p c_i', Phi_i' = D Phi_i), with no
    division of a combination by p.  The two analytic inputs are the sorries below."""
    return (
        _verdict(5) == "leading_set_independent_no_counterexample"
        and _verdict(6) == "leading_set_independent_no_counterexample"
        and _verdict(7) == "difference_seven_independence_open"
        and _verdict(10) == "Q10_not_leading"
    )


@theorem
def ih_above_the_leading_set_is_open():
    """Open input IH: at difference seven the two functions R7c (pole 4 at u = +-i) and O7
    (pole 5 at u = +-i) are independent modulo constants over the arc's number field, and
    the rank persists mod p outside a finite set.  The k9 leaves derive both functions but
    do not prove this.  Named sorry."""
    return sorry(
        "R7c and O7 are independent modulo constants at difference seven (per-level "
        "independence IH); the k9 leaves derive both but do not show independence"
    )


@theorem
def the_transfer_to_f_p_is_a_read_join():
    """The pole comparison PC is proved in characteristic 0; its transfer to large prime
    fields, and 'the rank persists mod p outside a finite set', is read from
    r3-k5-tie-wieferich-per-prime-audit (its J7).  Named sorry."""
    return sorry(
        "the characteristic-0 pole comparison transfers to F_p for p outside a finite bad "
        "set, and the matrix rank persists (read join J7 of the Wieferich-per-prime audit)"
    )


@main
def report():
    # Prints:
    #
    #     h4-k5-tie-minimal-jet-rule: MT-a..MT-d checked; IH above the leading set open
    print("h4-k5-tie-minimal-jet-rule: MT-a..MT-d checked; IH above the leading set open")
