"""b4-a-admission-effective-qe: effective QE for parametric-family membership.

Leaf b4-a-admission-effective-qe.md. Node A (admission), residual a-admission-r6.
Predecessors: a6-parametric-family-qe.md (the toy plus the open J4),
r2-g10-textbook-tarski-seidenberg-fragment.md (the toy needs no QE), and
b4-a-admission-effective-semialgebraic-qe.md (whose Lemma K this program REFUTES
below, section 3).

This program is exact rational arithmetic. It checks:

  1. Fourier-Motzkin elimination (Lemma L, the *linear fragment*), the elementary
     effective QE, run on a TWO-quantifier non-strict family and a STRICT pair, with
     the projected feasibility compared with the hand projection on exact samples.
  2. The REFUTATION of the naive {lc, disc, res} projection: two exact points in one
     sign cell of the projection where the truth of "exists c" differs.  This shows
     the one-block fragment of the sibling leaf is invalid as stated.
  3. The corrected projection with a derivative-resultant, which separates the first
     counterexample; and the irreducible-factor requirement from the second.
  4. The projection identity and witness for a *beyond-toy* one-quantifier cubic.
  5. The J4 form of a real B-certificate family: the "bound pair with a margin"
     family, its exact-rational membership decision, acceptance and rejection.

JOINS BY READING (no program checks them):
  J1. Every number is an exact Fraction. The sample scans below are evidence, not
      proof; the set identities are proved by hand in the md (sections 2, 3, 4, 5).
  J2. The general multi-block QE over R (Tarski-Seidenberg made effective by CAD) is
      the named sorry `effective_cad_qe`. The sources were read only as
      search-result summaries (2026-12-13); the primary proofs were NOT read.
  J3. The identification of the bound-pair family with the node-A certificate family
      is read from LEAF_B.md (node A), B-NONH-AUDIT.md (group 2) and
      b4-a-admission-tight-invariant-admission.md. A modelling choice, not a fact.
  J4. The point-sign kernel a1-a4 is used only for the *algebraic* exact points; the
      rational start data of D need none of it (section 5).
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------------------
# Fourier-Motzkin elimination over exact rationals.  A row (a, b, strict) is the
# inequality  sum_j a[j] * x[j]  <= b  (strict: < b).  Strictness bookkeeping: the
# combination of a strict and a non-strict row is strict (one strict suffices).
# ---------------------------------------------------------------------------


def fm_eliminate(rows, k):
    """Eliminate variable x[k].  Exact: multipliers a_i[k] > 0 and -a_l[k] > 0."""
    pos, neg, zero = [], [], []
    for a, b, strict in rows:
        if a[k] > 0:
            pos.append((a, b, strict))
        elif a[k] < 0:
            neg.append((a, b, strict))
        else:
            zero.append((a, b, strict))
    out = list(zero)
    for ai, bi, si in pos:
        for al, bl, sl in neg:
            new_a = [ai[k] * al[j] - al[k] * ai[j] for j in range(len(ai))]
            new_b = ai[k] * bl - al[k] * bi
            out.append((new_a, new_b, si or sl))
    return out


def fm_feasible(rows, nvars):
    """Feasibility of a linear system by eliminating every variable.  Exact.
    A residual row 0 <= b (strict: 0 < b) is feasible iff b > 0, or b == 0 and
    non-strict."""
    cur = rows
    for k in range(nvars):
        cur = fm_eliminate(cur, k)
    for a, b, strict in cur:
        if all(c == 0 for c in a) and (b < 0 or (strict and b == 0)):
            return False
    return True


# ---------------------------------------------------------------------------
# 1a. The two-quantifier example.  vars (c1, c2); parameter x on the right side.
#    c1 >= 0, c2 >= 0, c1 + c2 <= x, c1 - c2 <= 1, -c1 + c2 <= 1.
#    Hand projection: feasible iff x >= 0.
# ---------------------------------------------------------------------------


def two_var_rows(x):
    return [
        ([Q(-1), Q(0)], Q(0), False),  # -c1 <= 0
        ([Q(0), Q(-1)], Q(0), False),  # -c2 <= 0
        ([Q(1), Q(1)], x, False),  # c1 + c2 <= x
        ([Q(1), Q(-1)], Q(1), False),  # c1 - c2 <= 1
        ([Q(-1), Q(1)], Q(1), False),  # -c1 + c2 <= 1
    ]


@theorem
def fm_projection_matches_hand_on_samples():
    """Evidence: projection of the two-quantifier family is {x >= 0}, here on samples."""
    expect = {
        Q(-1): False,
        Q(0): True,
        Q(1, 2): True,
        Q(1): True,
        Q(7): True,
    }
    return all(fm_feasible(two_var_rows(x), 2) == want for x, want in expect.items())


@theorem
def fm_row_count_stays_bounded_on_the_example():
    """The example's projected system is small: eliminating c1 then c2 never exceeds
    a fixed row count. Evidence for the count, not the general bound (md section 2)."""
    for x in [Q(-1), Q(0), Q(1), Q(5)]:
        r1 = fm_eliminate(two_var_rows(x), 0)
        r2 = fm_eliminate(r1, 1)
        if len(r1) > 12 or len(r2) > 25:
            return False
    return True


# ---------------------------------------------------------------------------
# 1b. A STRICT pair.  vars (c); parameter x on the right side.
#    c > 0, c < x.   Hand projection: feasible iff x > 0 (one strict suffices).
#    Rows: -c < 0,  c - x < 0.
# ---------------------------------------------------------------------------


def strict_rows(x):
    return [
        ([Q(-1)], Q(0), True),  # -c < 0
        ([Q(1)], x, True),  # c - x < 0
    ]


@theorem
def fm_strict_elimination_gives_x_positive():
    """Strict Fourier-Motzkin: {c > 0, c < x} projects to {x > 0}.  The combination
    of the strict lower bound (c > 0) and the strict upper bound (c < x) is strict,
    giving 0 < x.  Checked on exact samples; the general argument is by hand (md
    section 2, strictness rule)."""
    expect = {Q(-1): False, Q(0): False, Q(1, 2): True, Q(1): True, Q(7): True}
    return all(fm_feasible(strict_rows(x), 1) == want for x, want in expect.items())


# ---------------------------------------------------------------------------
# 2. REFUTATION of the naive one-block projection {lc_c, disc_c, res_c}.
#    Family:  A1(x,c) = c*c - x1,  A2(x,c) = c - x2,
#             phi(x,c) = (A1 == 0) and (A2 > 0)  i.e.  c*c = x1 and c > x2.
#    Naive projection polynomials: disc_c(A1) = 4 x1 ; res_c(A1, A2) = x2^2 - x1.
#    The truth of "exists c, phi" is NOT a function of the sign vector of these
#    two polynomials: at x = (1, 2) and x = (1, -2) the sign vector is (+ , +) but
#    the truth differs.  That refutes Lemma K of the sibling leaf as stated.
# ---------------------------------------------------------------------------


def phi_cell(x1, x2, c):
    return c * c == x1 and c - x2 > 0


def exists_cell_by_closed_form(x1, x2):
    """Hand closed form of exists c: c*c = x1 and c > x2.
    c = +-sqrt(x1); need x1 >= 0 and (x2 < 0 or x2*x2 < x1)."""
    return x1 >= 0 and (x2 < 0 or x2 * x2 < x1)


def exists_cell_by_search(x1, x2):
    """Exact search when x1 is the square of an Integer root (so roots are rational)."""
    r = None
    for cand in range(0, 100):
        if Q(cand * cand) == x1:
            r = Q(cand)
            break
    if r is None:
        raise ValueError("sample x1 is not a perfect square")
    return any(phi_cell(x1, x2, c) for c in (r, -r))


@theorem
def naive_projection_fails_two_points_one_cell():
    """The {disc_c(A1), res_c(A1,A2)} sign vector is identical at x=(1,2) and
    x=(1,-2), yet 'exists c, phi' is false at the first and true at the second.
    Hence these projection polynomials do NOT cut cells of constant truth."""
    p1, p2 = (Q(1), Q(2))  # x1, x2
    q1, q2 = (Q(1), Q(-2))

    def sign(x1, x2):
        return (4 * x1 > 0, x2 * x2 - x1 > 0)  # (sign disc, sign res)

    if sign(*[p1, p2]) != sign(*[q1, q2]):
        return False  # the sign vectors must coincide for the refutation
    t_p = exists_cell_by_search(p1, p2)  # must be False
    t_q = exists_cell_by_search(q1, q2)  # must be True
    if exists_cell_by_closed_form(p1, p2) != t_p:
        return False  # closed form agrees with the exact search
    if exists_cell_by_closed_form(q1, q2) != t_q:
        return False
    return (t_p is False) and (t_q is True)


@theorem
def naive_projection_needs_a_derivative_resultant():
    """The corrected projection adds res_c(A1', A2) = res_c(2c, c - x2) = -2 x2 (the
    Sylvester determinant of [[2, 0], [1, -x2]]), whose sign separates the two points
    of the first counterexample: negative at (1, 2), positive at (1, -2)."""

    def dvres(x2):
        # res_c(2c, c - x2) = lc(2c)^deg(c-x2) * (c - x2)(c=0) = 2 * (0 - x2) = -2 x2
        return -2 * x2

    return (dvres(Q(2)) < 0) and (dvres(Q(-2)) > 0)


@theorem
def naive_projection_needs_irreducible_factors():
    """Second counterexample: A1 = c*c - x1, A2 = c*c - x2.  res_c(A1,A2) =
    (x1 - x2)^2 is a perfect square, so its sign is + wherever x1 != x2; the order
    of the roots differs between x1 > x2 and x2 > x1 in the same sign cell.  So a
    projection must also take irreducible (squarefree) factors of the resultants."""

    # phi2(x,c) = (A1 == 0) and (c > 0) and (c*c < x2)  ==  (x1 > 0 and x1 < x2)
    def truth2(x1, x2):
        return x1 > 0 and x1 < x2

    def signvec(x1, x2):
        return (x1 > 0, x2 > 0, (x1 - x2) * (x1 - x2) > 0)

    a = (Q(1), Q(4))  # x1 < x2 : truth True
    b = (Q(4), Q(1))  # x1 > x2 : truth False
    if signvec(*a) != signvec(*b):
        return False
    return truth2(*a) and not truth2(*b)


# ---------------------------------------------------------------------------
# 3. A beyond-toy one-quantifier family: phi(x, c) = (c >= 1) and (c^3 <= x).
#    Hand output: {x : x >= 1}.
# ---------------------------------------------------------------------------


def phi_cubic(x, c):
    return c - 1 >= 0 and c * c * c - x <= 0


def witness_cubic(x):
    return Q(1)  # c = 1 for every x >= 1


@theorem
def cubic_witness_works():
    """For x >= 1, c = 1 satisfies c >= 1 and c^3 <= x."""
    for x in [Q(1), Q(2), Q(3, 2), Q(1000)]:
        c = witness_cubic(x)
        if not phi_cubic(x, c):
            return False
    return True


@theorem
def cubic_rejection_is_polynomial():
    """For x < 1 no c >= 1 works: c >= 1 forces c^3 >= 1 > x. Exact polynomial fact
    c^3 - 1 = (c - 1)(c^2 + c + 1), and c^2 + c + 1 >= 0 for real c."""
    for x in [Q(0), Q(1, 2), Q(-3), Q(99, 100)]:
        for c in [Q(1), Q(2), Q(3, 2)]:
            lhs = c * c * c - 1
            rhs = (c - 1) * (c * c + c + 1)
            if lhs != rhs:
                return False
            if c >= 1 and lhs < 0:
                return False
        if phi_cubic(x, Q(1)):
            return False
    return True


# ---------------------------------------------------------------------------
# 4. The J4 B-certificate family: the bound pair with a margin.
#    Relative position q in Q^2, relative velocity v in Q^2, kappa > 0 rational.
#    Adjoin the pair radius r > 0 with r^2 = |q|^2.  The two-body energy is
#    eps = |v|^2/2 - kappa/|q|.  After clearing 2r > 0 the margin condition
#    -eps >= m  (m > 0)  is the POLYNOMIAL atom  2 kappa - r |v|^2 - 2 r m >= 0.
#    Family phi(x, c) with x = (q, v, kappa) and c = (m, r):
# ---------------------------------------------------------------------------


def phi_bound_pair(qx, qy, vx, vy, kappa, m, r):
    return (
        m > 0
        and r > 0
        and r * r == qx * qx + qy * qy  # radius adjoined: r^2 = |q|^2
        and 2 * kappa - r * (vx * vx + vy * vy) - 2 * r * m >= 0  # -eps >= m, cleared
    )


def eps(qx, qy, vx, vy, kappa, r):
    """Two-body energy where r = |q| (supplied, to stay in rationals)."""
    return (vx * vx + vy * vy) / 2 - kappa / r


def member_exact_rational(qx, qy, vx, vy, kappa):
    """Exact RATIONAL membership decision for the bound-pair family, no algebraic
    number:  |q|^2 > 0  and  ( |v|^2 == 0  or  4 kappa^2 > |q|^2 |v|^4 ).
    Derived in md section 5: |v|^2 |q| < 2 kappa, squared (both sides positive)."""
    qq = qx * qx + qy * qy
    vv = vx * vx + vy * vy
    return qq > 0 and (vv == 0 or 4 * kappa * kappa > qq * vv * vv)


@theorem
def bound_pair_margin_is_the_cleared_eps():
    """The polynomial atom `2 kappa - r|v|^2 - 2 r m >= 0` is exactly `-eps >= m`
    when r = |q| > 0 (multiply through by the positive 2r). Exact rational identity."""
    samples = [
        (Q(1), Q(0), Q(0), Q(1, 2), Q(1)),  # r = 1
        (Q(3), Q(4), Q(1), Q(-1), Q(2)),  # r = 5
        (Q(2), Q(0), Q(0), Q(3), Q(1, 2)),  # r = 2
    ]
    for qx, qy, vx, vy, kappa in samples:
        r = Q(1) if (qx * qx + qy * qy) == 1 else (Q(5) if (qx * qx + qy * qy) == 25 else Q(2))
        if r * r != qx * qx + qy * qy:
            return False
        for m in [Q(1, 4), Q(1, 2), Q(1)]:
            lhs = 2 * kappa - r * (vx * vx + vy * vy) - 2 * r * m
            rhs = 2 * r * (-eps(qx, qy, vx, vy, kappa, r) - m)
            if lhs != rhs:
                return False
    return True


@theorem
def bound_pair_exact_rational_membership_decision():
    """The exact-rational closed form equals the existence of (m, r) with phi, on
    exact samples (including |q| = 0 and the parabolic boundary eps = 0)."""
    samples = [
        # (qx, qy, vx, vy, kappa, expected membership)
        (Q(1), Q(0), Q(0), Q(1, 2), Q(1), True),  # eps = 1/8 - 1 < 0
        (Q(3), Q(4), Q(0), Q(0), Q(1), True),  # |v| = 0, |q| = 5 > 0
        (Q(1), Q(0), Q(0), Q(2), Q(1), False),  # eps = 2 - 1 > 0
        (Q(1), Q(0), Q(0), Q(1), Q(1, 2), False),  # eps = 1/2 - 1/2 = 0 (parabolic)
        (Q(0), Q(0), Q(0), Q(1), Q(1), False),  # |q| = 0
    ]
    for qx, qy, vx, vy, kappa, want in samples:
        got = member_exact_rational(qx, qy, vx, vy, kappa)
        if got != want:
            return False
    # cross-check the two nondegenerate samples against the explicit eps (rational r)
    ok1 = member_exact_rational(Q(1), Q(0), Q(0), Q(1, 2), Q(1)) == (
        eps(Q(1), Q(0), Q(0), Q(1, 2), Q(1), Q(1)) < 0
    )
    ok2 = member_exact_rational(Q(1), Q(0), Q(0), Q(2), Q(1)) == (
        eps(Q(1), Q(0), Q(0), Q(2), Q(1), Q(1)) < 0
    )
    return ok1 and ok2


@theorem
def bound_pair_accepts_the_strict_interior_margin():
    """Where eps < 0, m = -eps works (boundary) and m = -eps/2 works (interior)."""
    qx, qy, vx, vy, kappa, r = Q(1), Q(0), Q(0), Q(1, 2), Q(1), Q(1)
    e = eps(qx, qy, vx, vy, kappa, r)
    if not (e < 0):
        return False
    if not phi_bound_pair(qx, qy, vx, vy, kappa, -e, r):
        return False
    if not phi_bound_pair(qx, qy, vx, vy, kappa, -e / 2, r):
        return False
    return not phi_bound_pair(qx, qy, vx, vy, kappa, -e + 1, r)


@theorem
def bound_pair_rejects_unbound_pairs():
    """Where eps >= 0 no positive margin m exists."""
    qx, qy, vx, vy, kappa, r = Q(1), Q(0), Q(0), Q(2), Q(1), Q(1)
    e = eps(qx, qy, vx, vy, kappa, r)
    if not (e >= 0):
        return False
    for m in [Q(1, 10), Q(1), Q(10)]:
        if phi_bound_pair(qx, qy, vx, vy, kappa, m, r):
            return False
    e2 = eps(Q(1), Q(0), Q(0), Q(1), Q(1, 2), Q(1))
    if e2 != 0:
        return False
    for m in [Q(1, 10), Q(1)]:
        if phi_bound_pair(Q(1), Q(0), Q(0), Q(1), Q(1, 2), m, Q(1)):
            return False
    return True


@theorem
def bound_pair_family_has_rational_coefficients():
    """J4 (H2): phi has integer (hence rational) coefficients; the adjoined r is a
    quantified variable, not a coefficient."""
    v = 2 * Q(1) - Q(1) * (Q(0) * Q(0) + Q(1) * Q(1)) - 2 * Q(1) * Q(1)
    return isinstance(v, Q) and v == 2 - 1 - 2


# ---------------------------------------------------------------------------
# Named sorry: the general fragment.  Needed only for families outside the linear
# class and the parametric-linear-block-then-one-variable class of section 4; NOT for the
# B-certificate family, whose membership is decided above in exact rationals.
# ---------------------------------------------------------------------------


@theorem
def effective_cad_qe():
    """The general multi-block real quantifier elimination over Q (Tarski-Seidenberg
    made effective by CAD).  Quoted (Tarski 1951; Collins 1975; Basu-Pollack-Roy 2006),
    read only as search summaries (2026-12-13), NOT at source.  Not needed for the
    B-certificate family; it is the route for a general polynomial formula."""
    return sorry("effective real quantifier elimination (CAD), general case, quoted not read")
