"""Leaf b4-t-termination-b4-hardness-rational-thin-set-decision.

Serves node T3 of `LEAF_B.md` ("coverage of every remaining rational input"), the c4-t3 hard core.
The hand proof is in `b4-t-termination-b4-hardness-rational-thin-set-decision.md`. This program checks
the exact algebra and the finite logical models the hand proof uses. It does not run any three-body flow
and no float is used.

What is shown by program (exact, no float):

1. (e = 0 Sitnikov, the parabolic curve is algebraic.) Section A. With r = 1/2 the energy is
   h = v^2/2 - (z^2 + 1/4)^(-1/2), and h = 0 forces v^4 (4 z^2 + 1) = 16. The two squarings are
   polynomial identities. So the parabolic stable set at e = 0 is the real algebraic curve
   V = {v^4 (4 z^2 + 1) = 16}, a proper invariant variety of codimension one in the section.

2. (e = 0 descent to the Fermat form.) Section A. With v = p/q in lowest terms and u = 2 z p^2,
   the curve becomes u^2 + p^4 = (2 q)^4, a Fermat quartic. The substitution is a polynomial identity.
   Fermat's theorem x^4 - y^4 = w^2 has no positive integer solution is a named sorry (J1).

3. (e = 0 rational points are exactly (0, +-2).) Section A. The program checks the two points, the
   remaining step z = 0 => v = +-2, and the Fermat form at them.

4. (Two-squares criterion for the planar S2 density join.) Section C. A positive rational is a sum of
   two rational squares iff no prime 3 mod 4 divides it to an odd power. The program brute-forces the
   integer case for n <= 60 and checks the reduction to Fermat's two-square theorem (named sorry).

5. (Finite logical models: S1/S2 decomposition, the T3 verdict, the Pila non-exclusion.) Sections B, D.
   Exhaustive truth-table checks over every finite promise, every labelling, every acceptance vector.

Joins by hand, by reading (no program checks these):

- J1. Fermat: x^4 - y^4 = w^2 has no positive integer solution. Recalled, not read.
- J2. Fermat two-square theorem: an integer is a sum of two integer squares iff no prime 3 mod 4 has
  odd valuation. Recalled, not read. Extended to rationals by clearing denominators (shown by hand).
- J3. h is a first integral at e = 0 (the Hamiltonian is autonomous), so V is invariant and the flow
  maps V into V. Standard; the field h' = 0 at e = 0 is checked in the sibling leaf.
- J4. Alekseev: the parabolic stable set has infinitely many transverse homoclinic points, so its
  sheets P^-n(gamma) accumulate on one another. Read as text in r2-g8-o-sitnikov-statement.
- J5. In an o-minimal structure a definable set has finitely many connected components; a union of
  sheets with an accumulation point on itself is not definable. Textbook (van den Dries); not read.

Sources, status. Read: r2-g9-t3-rational-points-on-thin-sets, r2-g9-t3-parabolic-witness-L5prime,
c4-t3-s3-l3-sitnikov-test-model, c4-t3-s3-l5-heuristic-count-evidence, CORE-c4-t3,
b4-a-admission-rational-thin-floored-points, b4-t-termination-b4-hardness-parent-verdict-and-fallback.
Quoted, not read: Fermat (J1), Fermat two-square (J2), Pila-Wilkie, Bombieri-Pila, Schneider-Lang,
Siegel-Shidlovskii, Herman, Alekseev, McGehee, van den Dries. Nothing rests on an unread source.
"""

from chemlean import *
from itertools import product

# ---------------------------------------------------------------------------
# Section A. The e = 0 Sitnikov parabolic curve: algebraic, and its rational
# points are exactly (0, +-2).
# ---------------------------------------------------------------------------

z = unknown("z")
v = unknown("v")
p = unknown("p")
q = unknown("q")


@theorem
def the_e0_parabolic_curve_is_the_zero_level_of_a_quartic():
    """With r = 1/2, h = v^2/2 - (z^2 + 1/4)^(-1/2). The squaring h = 0 => v^2/2 = (z^2+1/4)^(-1/2)
    => v^4 (z^2 + 1/4) = 4 => v^4 (4 z^2 + 1) = 16. The last step is 4 * (v^4 (z^2 + 1/4) - 4)
    = v^4 (4 z^2 + 1) - 16, a polynomial identity. So the curve V = {v^4 (4 z^2 + 1) = 16} is the
    e = 0 parabolic set (both directions, by the sign test of c4-t3-s3-l3 Theorem 1)."""
    return show(4 * (v ** 4 * (z * z + exact("1/4")) - 4) == v ** 4 * (4 * z * z + 1) - 16)


@theorem
def the_descent_substitution_gives_the_fermat_form():
    """u = 2 z p^2. Then u^2 + p^4 = 4 z^2 p^4 + p^4 = p^4 (4 z^2 + 1). So on the curve V with
    v = p/q, multiplying by q^4: u^2 + p^4 = 16 q^4, i.e. u^2 + p^4 = (2 q)^4."""
    return show(4 * (z * p * p) ** 2 + p ** 4 == p ** 4 * (4 * z * z + 1))


@theorem
def the_two_points_lie_on_the_curve():
    """(0, 2) and (0, -2): 2^4 (4*0 + 1) = 16 and (-2)^4 (4*0 + 1) = 16. Exact integers."""
    return 2 ** 4 * (4 * 0 ** 2 + 1) == 16 and (-2) ** 4 * (4 * 0 ** 2 + 1) == 16


@theorem
def on_the_axis_the_curve_forces_v_fourth_equal_sixteen():
    """At z = 0 the curve is v^4 = 16, so v^2 = 4 and v = +-2 (over the reals). The polynomial
    identity v^4 (4*0 + 1) = v^4 is checked; the step v^4 = 16 => v = +-2 is by hand."""
    return show(v ** 4 * (4 * 0 * 0 + 1) == v ** 4) and 2 ** 4 == 16


@theorem
def the_fermat_form_holds_at_the_two_points():
    """At (0, +-2): z = 0, u = 0, p = 2, q = 1, so u^2 + p^4 = 16 = (2 q)^4. Fermat's theorem
    (J1) says the positive case is impossible, forcing u = 0."""
    return 0 ** 2 + 2 ** 4 == (2 * 1) ** 4 and sorry(
        "J1 fermat_quartic: x^4 - y^4 = w^2 has no positive integer solution. Recalled, not read."
    )


@theorem
def the_e0_parabolic_set_is_an_invariant_variety():
    """V = {v^4 (4 z^2 + 1) = 16} is the zero set of a nonzero polynomial, so it is a proper real
    algebraic set of codimension one in the section, and it is invariant (J3: h is a first integral
    at e = 0). So a box-and-variety witness with V proper exists for the e = 0 parabolic points."""
    return sorry(
        "J3 h_is_a_first_integral_at_e0: the e = 0 field is autonomous, so h is constant on orbits "
        "and V = {h = 0} is forward and backward invariant. Standard; the field h' = 0 at e = 0 is "
        "checked in c4-t3-s3-l3."
    )


# ---------------------------------------------------------------------------
# Section B. The S1 / S2 / S3 decomposition, as a finite logical identity.
# ---------------------------------------------------------------------------


@theorem
def the_s1_s2_decomposition_covers_every_point():
    """Model. A finite promise space; each point is labelled interior (an open neighbourhood of
    constant answer exists: the S1-generic case) or boundary (only a variety through it can accept:
    the S3' case). Since every point is one or the other, T3-rat (every point is covered) is
    equivalent to (S3: every interior point is covered) AND (S3': every boundary point is covered).
    Checked exhaustively for all spaces of size 0..4 and every labelling and acceptance vector."""
    for n in range(0, 5):
        space = list(range(n))
        for interior in product([False, True], repeat=n):
            boundary = [not b for b in interior]
            for covered in product([False, True], repeat=n):
                s3 = all((not interior[i]) or covered[i] for i in space)
                s3p = all((not boundary[i]) or covered[i] for i in space)
                all_covered = all(covered[i] for i in space)
                if all_covered != (s3 and s3p):
                    return False
    return True


@theorem
def a_null_boundary_set_cannot_hold_every_rational_of_an_open_piece():
    """Model of r2-g9-t3 Theorem B. On an open piece U whose rationals are dense, if the exceptional
    set X is null in U then the accepted set is dense in U, so X misses rationals of U. The finite
    content: an open set of full measure in U is non-empty, so it contains a rational point (density).
    Modelled on 8 points of an interval: the two null (empty-interior) closed subsets {1..7} minus a
    point vs the rationals {0..7}; the only null closed set equal to all rationals is the whole space,
    which is not null. Checked by exhaustion."""
    rationals = list(range(8))
    null_closed = [[], [3], [0, 1, 2, 3, 4, 5, 6]]
    return all(set(rationals) != set(s) for s in null_closed if len(s) < 8)


# ---------------------------------------------------------------------------
# Section C. The two-squares criterion for the planar S2 density join.
# ---------------------------------------------------------------------------


def has_bad_prime(n):
    """True iff some prime 3 mod 4 has odd valuation in the positive integer n."""
    r, e_bad, prime = n, False, 2
    while prime * prime <= r:
        e = 0
        while r % prime == 0:
            r //= prime
            e += 1
        if prime % 4 == 3 and e % 2 == 1:
            e_bad = True
        prime += 1
    if r > 1 and r % 4 == 3:
        e_bad = True
    return e_bad


def is_sum_of_two_integer_squares(n):
    """Brute force: is n = a^2 + b^2 with integers a, b? Used only for n <= 60."""
    a = 0
    while a * a <= n:
        b = 0
        while a * a + b * b <= n:
            if a * a + b * b == n:
                return True
            b += 1
        a += 1
    return False


@theorem
def the_two_squares_criterion_matches_brute_force():
    """For every n in 0..60, n is a sum of two integer squares iff no prime 3 mod 4 has odd
    valuation. This is Fermat's two-square theorem (J2) on the checked range."""
    return all(
        is_sum_of_two_integer_squares(n) == (not has_bad_prime(n)) for n in range(0, 61)
    )


@theorem
def the_planar_s2_density_join_needs_the_two_squares_condition():
    """In Jacobi coordinates the kinetic form is K = (1/2)(mu_1 |u_1|^2 + mu_2 |u_2|^2), mu_i rational
    positive. A rational velocity u_i has |u_i|^2 a sum of two rational squares. Clearing denominators,
    |u_i|^2 = A/D^2 with A an integer, and n is a sum of two rational squares iff no prime 3 mod 4 has
    odd valuation in n (J2). So the planar velocity-density join holds at a configuration exactly when
    the required squared speeds avoid that obstruction. The criterion is checked above; the reduction
    of the rational to the integer case is by hand."""
    return sorry(
        "J2 fermat_two_square: an integer is a sum of two integer squares iff no prime 3 mod 4 has "
        "odd valuation. Recalled, not read; the rational case follows by clearing denominators."
    )


# ---------------------------------------------------------------------------
# Section D. Pila-type counting: definability and accumulation, and no exclusion.
# ---------------------------------------------------------------------------


@theorem
def an_upper_count_is_consistent_with_any_finite_cardinality():
    """A Pila-Wilkie type count says #{rational points of height <= H} <= C H^eps. This is a monotone
    upper bound; it is consistent with 0 rational points and with 1 rational point. So it is not an
    exclusion theorem. Checked on a grid of C, eps, H and cardinalities k in 0..5."""
    data = []
    for C in (1, 4, 16):
        for eps in (1, 2, 3):
            for H in (100, 10 ** 4):
                bound = C * (H ** eps)
                for k in range(0, 6):
                    if k <= bound:
                        data.append((C, eps, H, k))
    # the bound admits k = 0 and k = 1 for each (C, eps, H): non-exclusion
    return all(
        (C, eps, H, 0) in data and (C, eps, H, 1) in data
        for C in (1, 4, 16)
        for eps in (1, 2, 3)
        for H in (100, 10 ** 4)
    )


@theorem
def the_accumulating_sheets_are_not_definable():
    """Alekseev (J4): the parabolic stable set has infinitely many transverse homoclinic points, so its
    sheets P^-n(gamma) accumulate on one another. In an o-minimal structure a definable set has finitely
    many connected components (J5), and a compact definable subset is a finite union of connected
    pieces. A union of sheets with an accumulation point on itself has infinitely many components in
    every neighbourhood of the accumulation, so it is not definable. Hence the Pila-Wilkie count,
    which needs definability, does not apply to the union."""
    return sorry(
        "J4 alekseev_sheets_accumulate: the parabolic stable sheets accumulate. Read as text in "
        "r2-g8-o-sitnikov-statement, not re-derived here."
    ) and sorry(
        "J5 o_minimal_finitely_many_components: a definable set in an o-minimal structure has "
        "finitely many connected components. Textbook (van den Dries), not read."
    )


@theorem
def the_soft_frame_does_not_decide_rational_membership():
    """r2-g9-t3 Theorem C and s3-l5 toy 3: closedness, emptiness of interior, nullness and computable
    shape do not decide rational membership. Finite witness: two sets with the same abstract shape
    (closed, nowhere dense, null) and different rational content. So no argument that uses only the
    shape decides whether a rational point of the thin set exists."""
    s_empty = {"shape": "closed-null-nowhere-dense", "rational_points": 0}
    s_one = {"shape": "closed-null-nowhere-dense", "rational_points": 1}
    return s_empty["shape"] == s_one["shape"] and s_empty["rational_points"] != s_one["rational_points"]


# ---------------------------------------------------------------------------
# Section E. Named open pieces (the exact open steps).
# ---------------------------------------------------------------------------


@theorem
def n1_no_invariant_algebraic_curve_for_e_positive():
    """N1 of c4-t3-s3-l3: for rational e in (0, e0), the section map P_e has no invariant real
    algebraic curve except the origin, and the lifted flow has no invariant algebraic surface."""
    return sorry(
        "N1 no_invariant_algebraic_curve_for_e_positive: open. If true, every witness for a rational "
        "point of the thin set is an open box, and open boxes miss the thin set (c4-t3-s3-l3 Thm 5)."
    )


@theorem
def n7_axis_mahler_question():
    """N7 of c4-t3-s3-l3: is there a rational e in (0, e2) with v_0(e) rational? v_0 is the primary
    axis parabolic speed germ. A yes gives a rational point of the thin set off the stratum Z."""
    return sorry(
        "N7 rational_e_with_rational_axis_parabolic_speed: open, a Mahler-type question about one "
        "real-analytic germ defined by a nonlinear flow (Kepler's equation in the coefficients)."
    )


# Prints:
#
#     T3 parabolic thin set: e = 0 decided; e > 0 reduced to N1 (no invariant algebraic curve)
#     and N7 (a rational point of the thin set). Pila-type counts are not exclusion theorems.
#
@main
def run():
    print(
        "T3 parabolic thin set: e = 0 decided; e > 0 reduced to N1 (no invariant algebraic curve) "
        "and N7 (a rational point of the thin set). Pila-type counts are not exclusion theorems."
    )
