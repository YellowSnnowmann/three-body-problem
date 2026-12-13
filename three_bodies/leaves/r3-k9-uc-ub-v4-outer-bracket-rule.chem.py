"""Rule V4 of leaf r2-g6b-order-seven-row (the outer bracket rule), round 3, second pass.

V4 says: a row with b = 0 (no tide outside the initial term) and x = 0 (no f B bracket beyond the
j + loss needed after the divisions) has d = 0, that is, no nonzero outer bracket between two terms
that both hold tides.  This file proves the algebra and the counting; the markdown beside it gives
the hand steps (closure of V-free functions, tide content of the low generators, the node count).

Joins by reading (no program here checks them; the markdown lists them in full):
  R1  The series of 129 sec 2: chi = delta^-1 [(1-M) H1 + {Z0, chi}], f J = Z0 + M H1 - {Z0, chi}
      before the low generators are undone, cutoff below 7p/6 with no exceptional division below it.
      Read in 129 sec 2 (129 says "as in note 126"; 126 is quoted only).
  R2  The meaning of the counts r, b, J0, d, loss, k of 129 sec 2 (read), and the budget and rules
      V1 to V3 of the order-seven leaf, which the task fixes.
  R3  H = Hi + f B + tides in the Jacobi coordinates of note 74 (129 sec 1, read; 74 quoted only).
      The masses alpha, gamma, c, alpha + gamma = 1, f = c/K, K = 1 + c are from 129 sec 1.
  R4  Row two of 129 sec 7 has function E/G_sigma (read in 129 sec 7, not re-derived).
  R5  The chart of 187 sec 2 (read): G = A(1-u^2) + 2Ju, F = C(1-u^2) - 2Du, A = N.g+, J = P.g+,
      C = N.g-, D = P.g-, g_sigma = (1, -sigma i, 0)/2, n = N3, l = P3, and Y.V = 0 (so N.P = 0).
Exact arithmetic only.  No float run.
"""

from chemlean import *

# ---- 1. the algebra: static functions have zero outer bracket ------------------------------


@theorem
def outer_bracket_of_two_velocity_free_functions_is_zero():
    """{F,G}_o = sum_i (dF/dY_i dG/dV_i - dF/dV_i dG/dY_i).  If dF/dV_i = dG/dV_i = 0 for every i,
    every summand is zero.  Written for three components with unknown derivatives."""
    fy1, fy2, fy3, gy1, gy2, gy3 = (unknown(s) for s in ("fy1", "fy2", "fy3", "gy1", "gy2", "gy3"))
    fv1, fv2, fv3, gv1, gv2, gv3 = (unknown(s) for s in ("fv1", "fv2", "fv3", "gv1", "gv2", "gv3"))
    with given(
        fv1 == 0, fv2 == 0, fv3 == 0, gv1 == 0, gv2 == 0, gv3 == 0,
        example=[fy1 == 1, fy2 == 2, fy3 == 3, gy1 == 4, gy2 == 5, gy3 == 6,
                 fv1 == 0, fv2 == 0, fv3 == 0, gv1 == 0, gv2 == 0, gv3 == 0],
    ):
        bracket = (
            fy1 * gv1 - fv1 * gy1 + fy2 * gv2 - fv2 * gy2 + fy3 * gv3 - fv3 * gy3
        )
        return show(bracket == 0)


# ---- 2. the counting: x >= (f B leaves inside T_init) ---------------------------------------


@theorem
def extra_bracket_count_is_at_least_the_fB_leaves_inside_the_initial_term():
    """Leaves: Jinit (f B inside T_init), Jz (f B inside the Z0 factors used after divisions),
    Jrest (other f B), bz (tides inside those Z0 factors), brest (other outside tides).
    J0 = Jinit + Jz + Jrest, b = bz + brest, Jz + bz >= n_div >= j + loss (R1, R2 and hand
    lemma S3: each division is followed by one Z0 factor with at least one f B or tide leaf).  Then x = J0 + b - (j+loss) >=
    Jinit."""
    Ji, Jz, Jr, bz, br, nd, jl = (unknown(s) for s in ("Ji", "Jz", "Jr", "bz", "br", "nd", "jl"))
    with given(
        Ji >= 0, Jz >= 0, Jr >= 0, bz >= 0, br >= 0,
        Jz + bz >= nd, nd >= jl,
        example=[Ji == 0, Jz == 1, Jr == 0, bz == 0, br == 0, nd == 1, jl == 1],
    ):
        x = (Ji + Jz + Jr) + (bz + br) - jl
        return show(x >= Ji)


@theorem
def x_zero_forces_no_fB_leaf_inside_the_initial_term():
    """The same with x = 0 as hypothesis: Ji <= 0 and Ji >= 0, so Ji = 0."""
    Ji, Jz, Jr, bz, br, nd, jl = (unknown(s) for s in ("Ji", "Jz", "Jr", "bz", "br", "nd", "jl"))
    with given(
        Ji >= 0, Jz >= 0, Jr >= 0, bz >= 0, br >= 0,
        Jz + bz >= nd, nd >= jl,
        (Ji + Jz + Jr) + (bz + br) - jl == 0,
        example=[Ji == 0, Jz == 1, Jr == 0, bz == 0, br == 0, nd == 1, jl == 1],
    ):
        return show(Ji == 0) and show(Jr + br == 0)


# ---- 3. the Jacobi split: the tides do not hold V, and the bracket splits ----------------------
# Masses alpha, gamma (binary), c (third body), alpha + gamma = 1, centre of mass at rest.  One
# component of each vector is enough, as the identity is the same in each.  v are velocities, w any
# second vector obeying the same centre of mass relation (a second velocity or a displacement).

al, ga, cm = unknown("alpha"), unknown("gamma"), unknown("c")
v1, v2, w1, w2 = unknown("v1"), unknown("v2"), unknown("w1"), unknown("w2")
x1, x2, x3 = unknown("x1"), unknown("x2"), unknown("x3")


@theorem
def jacobi_bilinear_form_splits():
    """sum m_k v_k w_k = alpha gamma u u' + (c/K) V V'  with u = v2 - v1, V = v3 - (alpha v1 +
    gamma v2), K = 1 + c, and v3 fixed by the centre of mass.  With w = v this is the kinetic
    energy; with w a displacement it is the Liouville form sum p_k dx_k, so (q, alpha gamma u) and
    (Y, (c/K) V) are canonical pairs and the Poisson bracket is inner plus outer."""
    with given(cm > 0, al > 0, ga > 0, al + ga == 1,
               example=[al == 1 / 3, ga == 2 / 3, cm == 1]):
        v3 = -(al * v1 + ga * v2) / cm
        w3 = -(al * w1 + ga * w2) / cm
        V = v3 - (al * v1 + ga * v2)
        W = w3 - (al * w1 + ga * w2)
        lhs = al * v1 * w1 + ga * v2 * w2 + cm * v3 * w3
        rhs = al * ga * (v2 - v1) * (w2 - w1) + cm / (1 + cm) * V * W
        return show(lhs == rhs)


@theorem
def jacobi_distances_are_positions_only():
    """q = x2 - x1, Y = x3 - (alpha x1 + gamma x2): x3 - x1 = Y + gamma q, x3 - x2 = Y - alpha q.
    So every pair distance, hence the potential and the tides, is a function of q and Y alone."""
    with given(al + ga == 1, example=[al == 1 / 3, ga == 2 / 3]):
        q = x2 - x1
        Y = x3 - (al * x1 + ga * x2)
        return show(x3 - x1 == Y + ga * q) and show(x3 - x2 == Y - al * q)


@theorem
def f_B_is_the_outer_kepler_part():
    """f B = (c/K)(V^2/2 - K/R) = (c/K) V^2/2 - c/R: the outer kinetic energy minus c/R."""
    VV, Rinv = unknown("VV"), unknown("Rinv")
    with given(cm > 0, example=[cm == 1]):
        K = 1 + cm
        return show((cm / K) * (VV / 2 - K * Rinv) == (cm / K) * VV / 2 - cm * Rinv)


@theorem
def rule_v4_in_the_tree_model():
    """With b = 0 and x = 0: every Z0 factor is f B (hand lemma S3), so every outer bracket between
    two tide-holding terms lies inside T_init; T_init has no f B leaf (counting), so both operands
    are velocity free (Jacobi split and hand lemma S2), so the outer part is zero (section 1)."""
    return (
        jacobi_bilinear_form_splits()
        and jacobi_distances_are_positions_only()
        and f_B_is_the_outer_kepler_part()
        and outer_bracket_of_two_velocity_free_functions_is_zero()
        and x_zero_forces_no_fB_leaf_inside_the_initial_term()
    )


# ---- 4. the enumeration at Delta = 7, a = 0 --------------------------------------------------
# Row = (r, b, a, L-p, k, loss, x, d, e).  Budget: 2m + 2r + b + 3 loss + 3x + d + e + 3a, m = L-p+b+a.


def rows(delta, amax=0):
    out = []
    for r in range(1, delta // 2 + 1):
        for b in range(0, delta + 1):
            for a in range(0, amax + 1):
                for m in range(0, delta + 1):
                    for loss in (0, 1):
                        for x in range(0, 4):
                            for d in range(0, r + b):
                                for e in range(0, delta + 1, 2):
                                    if b == 0 and e > 0:
                                        continue
                                    cost = 2 * m + 2 * r + b + 3 * loss + 3 * x + d + e + 3 * a
                                    if cost != delta:
                                        continue
                                    lp = m - b - a
                                    for k in range(max(0, b + a - m), b + a + 1):
                                        if k == 0 and lp % 2:
                                            continue
                                        out.append((r, b, a, lp, k, loss, x, d, e))
    return sorted(set(out))


def v123(row):
    r, b, a, lp, k, loss, x, d, e = row
    if a == 0 and lp < 0:
        return False
    if r == 2 and lp == 0 and k == 0:
        return False
    if r == 1 and lp <= 0 and loss == 0:
        return False
    return True


def v4(row):
    r, b, a, lp, k, loss, x, d, e = row
    return not (d > 0 and b == 0 and x == 0)


R7A, R7B = (1, 1, 0, 1, 1, 0, 0, 0, 0), (2, 1, 0, 1 - 1, 1, 0, 0, 0, 0)
EXTRA = (3, 0, 0, 0, 0, 0, 0, 1, 0)  # r = 3, L = p, b = 0, x = 0, d = 1

# Rows with V1 to V3 only, a = 0, Delta 5, 6, 7 (Delta 5 and 6 as in note 129 sec 4).
assert [r for r in rows(5) if v123(r)] == [(1, 0, 0, 0, 0, 1, 0, 0, 0)]
assert [r for r in rows(6) if v123(r)] == [(1, 0, 0, 2, 0, 0, 0, 0, 0), (3, 0, 0, 0, 0, 0, 0, 0, 0)]
assert [r for r in rows(7) if v123(r)] == [R7A, R7B, EXTRA]
# V4 removes exactly the extra row.
assert [r for r in rows(7) if v123(r) and v4(r)] == [R7A, R7B]
# Rows with an f B bracket beyond the needed ones (x >= 1) first appear at Delta = 8.
assert all(not [r for r in rows(D) if v123(r) and r[6] >= 1] for D in range(0, 8))
assert [r for r in rows(8) if v123(r) and r[6] >= 1] == [(1, 0, 0, 0, 0, 1, 1, 0, 0)]
# a > 0 at Delta = 7 (budget 3a): one row, the second row of note 129 sec 7, with no use of V4.
POS = [r for r in rows(7, 2) if v123(r) and r[2] > 0]
assert POS == [(2, 0, 1, -1, 1, 0, 0, 0, 0)]
assert all(v4(r) for r in POS)


@theorem
def at_difference_seven_and_a_zero_the_rows_are_r7a_r7b_and_one_extra_row():
    """Before V4: exactly R7a, R7b and (r,b,L-p,loss,x,d) = (3,0,0,0,0,1)."""
    return show([r for r in rows(7) if v123(r)] == [R7A, R7B, EXTRA])


@theorem
def x_at_least_one_costs_at_least_eight():
    """No row alive under V1 to V3 with x >= 1 has Delta <= 7.  The first is (1,0,0,0,loss 1,x 1) at 8."""
    return show(all(not [r for r in rows(D) if v123(r) and r[6] >= 1] for D in range(0, 8)))


@theorem
def with_v4_exactly_r7a_and_r7b_remain_at_a_zero():
    """The conclusion asked for, given rule V4 (proved above; hand steps S2, S3 and joins R1 to R3)."""
    return rule_v4_in_the_tree_model() and show([r for r in rows(7) if v123(r) and v4(r)] == [R7A, R7B])


@theorem
def the_a_positive_row_is_the_second_row_of_note_129_sec_7():
    """The only a > 0 row at Delta 7 (Taylor cost 5) is (r 2, b 0, a 1, L-p -1, k 1, loss 0).  Its
    function is E/G_sigma (R4); section 5 shows G_sigma has no zero at u = +-i."""
    return show(POS == [(2, 0, 1, -1, 1, 0, 0, 0, 0)])


# ---- 5. G and F have no zero at u = +-i when n l != 0 ----------------------------------------
# Complex numbers as pairs (re, im) of real unknowns.


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


N1, N2, N3 = unknown("N1"), unknown("N2"), unknown("N3")
P1, P2, P3 = unknown("P1"), unknown("P2"), unknown("P3")
HALF = 1 / 2
A_ = (HALF * N1, -HALF * N2)  # N.g+, g+ = (1, -i, 0)/2
J_ = (HALF * P1, -HALF * P2)  # P.g+
C_ = (HALF * N1, HALF * N2)  # N.g-
D_ = (HALF * P1, HALF * P2)  # P.g-


def quad(first, second, sign, u):
    """first (1 - u^2) + sign 2 second u."""
    one_minus = cadd((1, 0), cmul((-1, 0), cmul(u, u)))
    return cadd(cmul(first, one_minus), cmul((2 * sign, 0), cmul(second, u)))


@theorem
def g_and_f_at_plus_and_minus_i():
    """G(i) = (N1+P2) + i(P1-N2), G(-i) = (N1-P2) - i(P1+N2),
    F(i) = (N1+P2) + i(N2-P1), F(-i) = (N1-P2) + i(N2+P1)."""
    i, mi = (0, 1), (0, -1)
    g_i, g_mi = quad(A_, J_, 1, i), quad(A_, J_, 1, mi)
    f_i, f_mi = quad(C_, D_, -1, i), quad(C_, D_, -1, mi)
    return (
        show(g_i[0] == N1 + P2) and show(g_i[1] == P1 - N2)
        and show(g_mi[0] == N1 - P2) and show(g_mi[1] == -(P1 + N2))
        and show(f_i[0] == N1 + P2) and show(f_i[1] == N2 - P1)
        and show(f_mi[0] == N1 - P2) and show(f_mi[1] == N2 + P1)
    )


@theorem
def a_zero_of_g_or_f_at_plus_i_forces_nl_zero():
    """At u = i both G and F vanish iff N1 = -P2 and N2 = P1.  With N.P = 0 this gives n l = 0."""
    with given(N1 + P2 == 0, N2 - P1 == 0, N1 * P1 + N2 * P2 + N3 * P3 == 0,
               example=[N1 == 1, N2 == 0, N3 == 0, P1 == 0, P2 == -1, P3 == 0]):
        return show(N3 * P3 == 0)


@theorem
def a_zero_of_g_or_f_at_minus_i_forces_nl_zero():
    """At u = -i both G and F vanish iff N1 = P2 and N2 = -P1.  With N.P = 0 this gives n l = 0."""
    with given(N1 - P2 == 0, N2 + P1 == 0, N1 * P1 + N2 * P2 + N3 * P3 == 0,
               example=[N1 == 1, N2 == 0, N3 == 0, P1 == 0, P2 == 1, P3 == 0]):
        return show(N3 * P3 == 0)


@theorem
def the_a_positive_row_has_no_pole_at_plus_minus_i():
    """Given n l != 0 (187 sec 1) and R4, 1/G_sigma is regular at u = +-i, so the row E/G_sigma has
    no pole there."""
    return (
        the_a_positive_row_is_the_second_row_of_note_129_sec_7()
        and g_and_f_at_plus_and_minus_i()
        and a_zero_of_g_or_f_at_plus_i_forces_nl_zero()
        and a_zero_of_g_or_f_at_minus_i_forces_nl_zero()
    )
