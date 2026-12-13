"""U_b is a degenerate apsis: the first-digit R^-5 pole collapses, so the second p-adic
digit of order N(n) is the first obstruction (leaf
h4-k9-uc-second-digit-logarithm-obstruction, escalation pass 2).

Why U_b needs its own argument.  At an outer apsis (Y.V = 0) the two branches of the
zero-energy Kepler chart are the turned time `u` and `-u`, so the two branches have the SAME
critical values `+- 2 i / (3 a)` (note 128 sec 3 with U_0 = 0; note 187 sec 2).  Note 129 sec
5 then cannot separate them: at a critical value of the plus branch the minus branch is NOT
regular, it has the same pole.  On the general apsidal family the fifth-order pole
`Dbar [A Y3(u)^2 + C Y3(-u)^2] / R^5` is nonzero and the determinants `8 i n lb (n^2 - lb^2)`
of note 187 sec 4 do not vanish, so the first-digit equation contradicts J = 0.  On `U_b`
(`n^2 = lb^2`, `N2 = 0`) also `A = C = N1/2`, and the identity

    A Y3(u)^2 + A Y3(-u)^2 = 2 A n^2 R^2          (lb^2 = n^2),   R = 1 + u^2,

collapses the R^-5 coefficient to a multiple of R^2: the fifth-order pole is GONE.  The
first-digit function becomes `A (C_+ + C_- + 2 Dbar n^2) / R^3`, and `f = const` forces the
single consistent condition `C_+ + C_- + 2 Dbar n^2 = 0`.  So at order six U_b gives NO
contradiction.  This is the reason the leaf exists and the reason the father's obstruction is
at order nine, not order ten.

The obstruction that does survive.  At order `N(n) = 2p+6+3n`, the second p-adic digit carries
the p-part of the two leading rows.  By the Bell identity for `G_sigma^p R^(-2p)` its
generating function in signed time is

    L_sigma(T) = g_sigma(0) ( ell_sigma(u(rho_sigma T)) - ell_sigma(0) ) H_sigma(u(rho_sigma T)),
    ell_sigma = log(G_sigma / R^2),   H_sigma = C_sigma R^-3 + Dbar Y3^2 R^-5.

At a simple zero `u0` of `G` the plus logarithm `ell_+ = log(G/R^2)` gains `2 pi i`, so
`L_+` has monodromy `2 pi i A^p H_+(u)`.  Every other second-digit term is single-valued at
`u0` (the `a = 0` class `C`), and `ell_- = log(F/R^2)` is regular there.  `W_+ = H_+` is
nonzero for every value of the unknown `C_+`, because its u-coefficient is the fixed
`4 Dbar n lb != 0`.  Hence J = 0 fails at order `N(n)` for every `n`, in the `s^5` band.

The markdown beside this file carries the proof and names every open step.  The program
checks the exact polynomial/rational algebra only (no analysis, no orbit, no residue): the
even/odd split of `Y3^2`, the perfect square `(1-u^2)^2 + 4 u^2 = (1+u^2)^2`, the collapse on
`U_b`, the determinant `8 i n lb (n^2-lb^2)`, the u-coefficient `4 Dbar n lb` of `W_+ R^5`, the
collision value `Y3(i)^2 = 4 (n+lb i)^2 = 8 n lb i` on `U_b`, the corrected reflected product
`G(u)G(-u) = A^2(1-u^2)^2 - 4 J^2 u^2` and its value `4(A^2+J^2)` at `u = +-i`, the Dbar identity,
and the budget census at `a = 0`.

Joins made by reading or by hand (no program here checks them):
  R1  Note 129 sec 2-4 (read): the budget (2), the complete row list at order N, the two
      leading rows r = 1, L = p+2 and r = 3, L = p with J0 = j, and the elimination of the
      b > 0 rows by the mean-quadrupole ideal of sec 3.
  R2  Note 129 sec 5 (read): the first-digit equations are consistent; J = 0 forces
      M_p/p = 0 mod p (this leaf re-shows only the algebra of sec 5's two conditions).
  R3  Note 129 sec 5, note 126 sec 1 (read): the n-th equation is the n-th signed-time
      derivative at the launch, so the family over n is one function of T (the assembly).
  R4  Note 187 sec 2 (read): chart Y(u) = (1-u^2) N + 2u P, R = 1+u^2, a T = u + u^3/3,
      G = A(1-u^2) + 2 J u, F = C(1-u^2) - 2 D u, A = N.g+, C = N.g-, J = P.g+, D = P.g-.
  R5  Note 126 sec 1 (read): the recursion chi = delta^-1[(1-M)H1 + {Z0,chi}], the inner
      inverse a division by the frequency sigma i p (a constant), the outer inverse along the
      zero-energy Kepler flow (critical points u = +-i).
  H2  Hand (markdown sec 5): a simple zero u0 of G gives log G the monodromy 2 pi i; u0 is
      not a zero of F nor of R nor of +-i.
"""

from chemlean import *

# ---- 0. chart, quadratics, the two branches -------------------------------------------------

u, n, lb, A, C, J, Dbar, Cp, Cm, alpha, gamma, ii = (
    unknown(s) for s in ("u", "n", "lb", "A", "C", "J", "Dbar", "Cp", "Cm", "alpha", "gamma", "i")
)


def chart_R(x):
    return 1 + x**2


def g_plus(x):
    """G(u) = A (1 - u^2) + 2 J u, the plus-branch quadratic of R4. F is not needed here."""
    return A * (1 - x**2) + 2 * J * x


def y3_plus(x):
    """Y3(u) = n (1 - u^2) + 2 lb u, the third component of Y on the plus branch."""
    return n * (1 - x**2) + 2 * lb * x


def y3_minus(x):
    """Y3(-u) = n (1 - u^2) - 2 lb u, the third component on the reflected branch."""
    return n * (1 - x**2) - 2 * lb * x


# ---- 1. the apsidal inner product structure -------------------------------------------------


@theorem
def the_elemental_identity():
    """(1-u^2)^2 + 4 u^2 = (1+u^2)^2. The perfect square behind the U_b collapse."""
    return show((1 - u**2) ** 2 + 4 * u**2 - chart_R(u) ** 2 == 0)


@theorem
def y3_squares_split_even_odd():
    """Y3(u)^2 + Y3(-u)^2 = 2 (n^2 (1-u^2)^2 + 4 lb^2 u^2) and the difference is the odd part
    8 n lb u (1-u^2)."""
    return show(
        y3_plus(u) ** 2 + y3_minus(u) ** 2 - 2 * (n**2 * (1 - u**2) ** 2 + 4 * lb**2 * u**2) == 0
    ) and show(y3_plus(u) ** 2 - y3_minus(u) ** 2 - 8 * n * lb * u * (1 - u**2) == 0)


@theorem
def the_apsidal_fifth_order_numerator_collapses_on_ub():
    """A Y3(u)^2 + A Y3(-u)^2 - 2 A n^2 R(u)^2 = 8 A (lb^2 - n^2) u^2. So on exact U_b
    (lb^2 = n^2) with A = C, the R^-5 coefficient A Y3(u)^2 + C Y3(-u)^2 equals 2 A n^2 R^2: a
    multiple of R^2, i.e. no fifth-order pole at u = +-i. This is the apsidal degeneracy."""
    return show(
        A * y3_plus(u) ** 2 + A * y3_minus(u) ** 2 - 2 * A * n**2 * chart_R(u) ** 2
        == 8 * A * (lb**2 - n**2) * u**2
    )


@theorem
def the_first_digit_function_reduces_to_one_condition_on_ub():
    """f R^5 = A (C_+ + C_-) R^2 + A Dbar (Y3(u)^2 + Y3(-u)^2). Subtracting the collapsed part
    A (C_+ + C_- + 2 Dbar n^2) R^2 leaves 8 A Dbar (lb^2 - n^2) u^2. So on U_b the first-digit
    function of note 129 sec 5 equals A (C_+ + C_- + 2 Dbar n^2) / R^3, and f = const forces
    only C_+ + C_- + 2 Dbar n^2 = 0, which is consistent. Order six is clean on U_b."""
    lhs = A * (Cp + Cm) * chart_R(u) ** 2 + A * Dbar * (y3_plus(u) ** 2 + y3_minus(u) ** 2)
    rhs = A * (Cp + Cm + 2 * Dbar * n**2) * chart_R(u) ** 2 + 8 * A * Dbar * (lb**2 - n**2) * u**2
    return show(lhs == rhs)


@theorem
def the_collision_conditions_have_determinant_eight_i_n_l_difference():
    """The two fifth-order-pole conditions at u = +-i, A (n+lb i)^2 + C (n-lb i)^2 = 0 and
    A (n-lb i)^2 + C (n+lb i)^2 = 0, have determinant (n+lb i)^4 - (n-lb i)^4 = 8 i n lb (n^2-lb^2);
    it vanishes exactly on U_b (n^2 = lb^2). Note 187 sec 4's hypothesis n^2 != lb^2 fails there."""
    return show(
        (n + ii * lb) ** 4 - (n - ii * lb) ** 4 - 8 * ii * n * lb * (n**2 - lb**2)
        == 8 * ii * n * lb**3 * (ii**2 + 1)
    )


# ---- 1b. the reflected product behind H2 (corrected form) -----------------------------------


@theorem
def g_times_g_reflected():
    """G(u) G(-u) = A^2 (1-u^2)^2 - 4 J^2 u^2. This is the correct reflected product; the
    false form `4(A^2+J^2) - 4 J^2 R(u)` is NOT used. The two agree only at u^2 = -1."""
    return show(g_plus(u) * g_plus(-u) - (A**2 * (1 - u**2) ** 2 - 4 * J**2 * u**2) == 0)


@theorem
def g_at_the_collision_is_four_a_squared_plus_j_squared():
    """At u = +-i (i^2 = -1) the reflected product is 4(A^2+J^2):
    G(i) G(-i) - 4(A^2+J^2) = (i^2+1)(A^2(i^2-3) - 4 J^2). Only this exact algebraic value is
    checked here; the nonvanishing of 4(A^2+J^2) (hence u0 != +-i and u0 simple) is the hand
    part of H2, using the U_b hypotheses nl != 0 and the apsis."""
    return show(
        g_plus(ii) * g_plus(-ii) - 4 * (A**2 + J**2)
        == (ii**2 + 1) * (A**2 * (ii**2 - 3) - 4 * J**2)
    )


# ---- 2. the second-digit log coefficient and its nonvanishing -------------------------------


@theorem
def w_plus_numerator_u_coefficient_is_four_dbar_n_l():
    """W_+ R^5 = C_+ R^2 + Dbar Y3(u)^2 has u-coefficient 4 Dbar n lb, independent of the
    unknown scalar C_+. Checked by removing the constant and linear terms."""
    num = Cp * chart_R(u) ** 2 + Dbar * y3_plus(u) ** 2
    rest = (
        (2 * Cp - 2 * Dbar * n**2 + 4 * Dbar * lb**2)
        - 4 * Dbar * n * lb * u
        + (Cp + Dbar * n**2) * u**2
    )
    return show(num - (Cp + Dbar * n**2) - 4 * Dbar * n * lb * u == u**2 * rest)


@theorem
def the_second_digit_log_coefficient_is_four_dbar_n_l():
    """Packaging: the log coefficient of the second-digit leading row, after multiplying by R^5,
    is C_+ R^2 + Dbar Y3(u)^2, whose u-coefficient 4 Dbar n lb is fixed. With Dbar != 0 and
    n lb != 0 it is nonzero, so W_+ is not the zero function and not a constant, for every C_+."""
    return w_plus_numerator_u_coefficient_is_four_dbar_n_l()


@theorem
def dbar_is_nonzero_when_the_masses_differ():
    """Dbar = 3 c alpha gamma (alpha^2 - gamma^2)/4 = 3 c alpha gamma (alpha-gamma)/4 with
    alpha + gamma = 1. Nonzero exactly when alpha != gamma."""
    return show(alpha**2 - gamma**2 == (alpha - gamma) * (alpha + gamma))


@theorem
def y3_at_the_collision_point():
    """Y3(i)^2 = 4 (n + lb i)^2, checked as Y3(i)^2 - 4 (n+lb i)^2 =
    (i^2+1)[n^2(i^2-3) - 4 n lb i]."""
    return show(
        y3_plus(ii) ** 2 - 4 * (n + ii * lb) ** 2
        == (ii**2 + 1) * (n**2 * (ii**2 - 3) - 4 * n * lb * ii)
    )


@theorem
def y3_at_collision_squares_to_eight_n_l_i_on_ub():
    """On U_b, (n + lb i)^2 - 2 n lb i = n^2 - lb^2 + lb^2 (i^2+1), so Y3(i)^2 = 8 n lb i.
    The functional ell_i(phi) = lim_{u->i}(u-i)^5 phi(u) reads ell_i(H_+) = Dbar n lb / 4."""
    return show((n + ii * lb) ** 2 - 2 * n * lb * ii - (n**2 - lb**2) == lb**2 * (ii**2 + 1))


# ---- 3. the budget census at a = 0 (the arithmetic half of the census) ----------------------


def cost(r, b, a, lp, loss, d):
    """Note 129 sec 2, inequality (2): 2r + b + 3a + 2(L-p+b+a) + 3 loss + d <= 6."""
    return 2 * r + b + 3 * a + 2 * (lp + b + a) + 3 * loss + d


def rows_at_a_zero(max_r=4, max_b=4, max_lp=6, max_loss=3):
    """All (r,b,lp,loss,d) with a = 0 obeying the basic constraints: r >= 1, b >= 0,
    L-p+b >= 0 (so lp >= -b), 0 <= d <= r+b-1, and lp even when b = 0 (k = 0)."""
    out = []
    for r in range(1, max_r + 1):
        for b in range(0, max_b + 1):
            for lp in range(-b, max_lp + 1):
                for loss in range(0, max_loss + 1):
                    for d in range(0, r + b):
                        if b == 0 and lp % 2 == 1:
                            continue
                        out.append((r, b, lp, loss, d))
    return out


COST6 = sorted(r for r in rows_at_a_zero() if cost(r[0], r[1], 0, r[2], r[3], r[4]) == 6)
assert [r for r in COST6 if r[1] == 0] == [(1, 0, 2, 0, 0), (3, 0, 0, 0, 0)]


@theorem
def the_only_cost_six_rows_with_b_zero_are_the_two_leading_rows():
    """At a = 0 the cost-6 rows of (2) with b = 0 are exactly (r=1, L-p=2) and (r=3, L-p=0):
    the two leading rows of note 129 sec 4 with J0 = j. Their p-parts are the only second-digit
    terms carrying log G. The b > 0 rows vanish by the mean-quadrupole ideal (R1)."""
    return (
        len([r for r in COST6 if r[1] == 0]) == 2
        and (1, 0, 2, 0, 0) in COST6
        and (3, 0, 0, 0, 0) in COST6
    )


@theorem
def the_budget_has_no_j_and_no_p():
    """The surviving-row inequality (2) contains neither j nor p, so its a = 0 integer
    solutions are a fixed finite set independent of the index n."""
    return cost(1, 0, 0, 2, 0, 0) == 6 and cost(3, 0, 0, 0, 0, 0) == 6


# ---- 4. the named open steps ----------------------------------------------------------------


@theorem
def census_rows_from_note_129():
    """(R1) The completeness of the row list at order N and the vanishing of the b > 0 rows are
    read from note 129 sec 2-4, not re-derived. The program checks only the budget arithmetic."""
    return sorry(
        "note 129 sec 2-4 (read): the budget (2), the complete row list at order N, and the "
        "elimination of the b > 0 rows by the mean-quadrupole ideal. Read, not re-derived."
    )


@theorem
def non_leading_terms_are_single_valued_at_u0():
    """(O2) At a = 0 every second-digit term other than the p-parts of the two leading rows has
    monodromy ZERO about a simple zero u0 of G: it lies in the class C of functions rational in
    u with poles only at u = +-i, together with rational-coefficient logs at u = +-i. The class
    is closed under B0 = R^-1 d/du, the outer/tilt brackets with Z0, the inner mean M, the inner
    delta^-1 (a constant), the outer time integral (critical points +-i), and arc variations.
    The closure lemmas are elementary (markdown sec 6); the bookkeeping induction over
    chi = delta^-1[(1-M)H1 + {Z0,chi}] is not written."""
    return sorry(
        "O2: at a = 0 every non-leading second-digit term lies in class C, so its monodromy "
        "about u0 is 0. Reduces to the census R1 plus the closure lemmas; the bookkeeping "
        "induction over chi = delta^-1[(1-M)H1 + {Z0,chi}] is not written."
    )


@theorem
def second_digit_assembly_over_n():
    """(O3, the load-bearing step) The second-digit numbers E_n are the Taylor coefficients at
    T = 0 of one analytic function S(T). The leading part is proved (each leading row's
    generating function is L_sigma, a fixed function because C_sigma and Dbar are fixed arc
    data). What is not written is that every non-leading shape recurs at each n with an n-free
    scalar, so that the non-leading terms also assemble. Equivalently (the father's K5): the
    second-digit equations, over all n, are a linear system with finitely many unknowns that do
    not depend on n, so the nested solution sets stabilize and one characteristic-zero solution
    serves every n."""
    return sorry(
        "O3 (assembly over n): E_n = S^{(n)}(0) for one fixed analytic S. The leading part is "
        "proved; the non-leading part needs the finite row vocabulary to have n-free scalars. "
        "Without it there is no one function whose monodromy can be taken."
    )


@theorem
def a_positive_rows_are_out_of_scope():
    """(O4) The a > 0 (s^3 band) rows are outside this leaf. At a > 0 the shapes
    R^(2a-r)/G_sigma^a have a pole at u0, so their B0-on-G^p parts carry a log of G with a
    function-valued coefficient and the monodromy-at-u0 classification does not isolate a single
    log. In the s^5 band note 129 sec 3 forces a = 0, so the theorem here is complete for that
    band; the s^3 band is addressed by the sibling ell_i-at-u=i route."""
    return sorry(
        "O4 (a > 0, s^3 band) is out of scope: the shape R^(2a-r)/G_sigma^a is not analytic at "
        "u0, so this leaf's monodromy-at-u0 classification does not close there."
    )


# ---- 5. the obstruction ---------------------------------------------------------------------


@theorem
def order_six_is_clean_on_ub():
    """The first-digit (order N(n-1), fourth order in the pole) function collapses on U_b to
    A (C_+ + C_- + 2 Dbar n^2) / R^3, so its vanishing forces one consistent linear condition.
    Order six therefore gives no contradiction, and order nine is the first obstruction."""
    return (
        the_first_digit_function_reduces_to_one_condition_on_ub()
        and the_apsidal_fifth_order_numerator_collapses_on_ub()
        and y3_squares_split_even_odd()
        and the_elemental_identity()
    )


@theorem
def order_n_second_digit_logarithm_obstruction_on_ub():
    """At a = 0, on every launch with alpha != gamma, A != 0 and n lb != 0 (so on all of U_b with
    0 < n^2 < 1/2): the second p-adic digit of the order-N(n) equation carries the fixed
    logarithm L_+ with log coefficient A^p W_+, W_+ = C_+ R^-3 + Dbar Y3^2 R^-5, nonzero and
    nonconstant for every value of the unknown scalar C_+. Every other second-digit term has
    monodromy 0 about a simple zero u0 of G; by the assembly (O3) the sum is the analytic
    function S, and S = 0 forces A^p W_+(u) = 0, which is false. So J = 0 fails at order N(n) in
    the second digit, at Delta = 6 + 3n, first at Delta = 9.

    Rests on R1 (census, read), O2 (class closure), O3 (assembly), O4 (a > 0, out of scope),
    R2-R5 (read) and H2 (hand). This is not a proof of the whole lemma."""
    return (
        order_six_is_clean_on_ub()
        and the_second_digit_log_coefficient_is_four_dbar_n_l()
        and the_collision_conditions_have_determinant_eight_i_n_l_difference()
        and y3_at_the_collision_point()
        and y3_at_collision_squares_to_eight_n_l_i_on_ub()
        and dbar_is_nonzero_when_the_masses_differ()
        and g_times_g_reflected()
        and g_at_the_collision_is_four_a_squared_plus_j_squared()
        and the_only_cost_six_rows_with_b_zero_are_the_two_leading_rows()
        and census_rows_from_note_129()
        and non_leading_terms_are_single_valued_at_u0()
        and second_digit_assembly_over_n()
        and a_positive_rows_are_out_of_scope()
    )


# Prints:
#
#     order six on U_b: first-digit R^-5 coefficient collapses (fifth-order pole gone)
#     first-digit condition on U_b: C_+ + C_- + 2 Dbar n^2 = 0 (one condition, consistent)
#     determinant of the two u=+-i conditions: 8 i n lb (n^2 - lb^2) (zero on U_b)
#     second-digit log coefficient u-coefficient: 4 Dbar n lb (fixed, nonzero)
#     collision value: Y3(i)^2 = 4 (n + lb i)^2 = 8 n lb i on U_b
#     cost-6 rows at a=0: 10; b=0 leading rows: [(1, 0, 2, 0, 0), (3, 0, 0, 0, 0)]
#
@main
def report():
    print("order six on U_b: first-digit R^-5 coefficient collapses (fifth-order pole gone)")
    print("first-digit condition on U_b: C_+ + C_- + 2 Dbar n^2 = 0 (one condition, consistent)")
    print("determinant of the two u=+-i conditions: 8 i n lb (n^2 - lb^2) (zero on U_b)")
    print("second-digit log coefficient u-coefficient: 4 Dbar n lb (fixed, nonzero)")
    print("collision value: Y3(i)^2 = 4 (n + lb i)^2 = 8 n lb i on U_b")
    print(f"cost-6 rows at a=0: {len(COST6)}; b=0 leading rows: {[r for r in COST6 if r[1] == 0]}")
