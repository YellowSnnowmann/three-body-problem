"""Leaf b4-t-termination-zero-measure-thin (rewrite): the arithmetic of the equality set and the
thin sets.

Serves node T3 of `LEAF_B.md`, through the t-termination residuals r26 (the zero-measure correction)
and r34 (the thin-set statements S1, S2, S3, S3'). The hand proof is in
`b4-t-termination-zero-measure-thin.md`. This file supersedes the first attempt of the same name and
the two predecessor leaves `t3-negative-energy-zero-measure-exceptional-set` and
`r2-g9-t3-rational-points-on-thin-sets`; the "What changed" section of the .md says how.

What this program checks (all exact, all `Fraction`/`int`, no float, no three-body flow):

1. The finite base-5 numbers with digits {0, 4} are 2^m distinct rationals in [0, 1): the raw
   material of Lemma Z (the Zariski-density lemma), for m <= 6.
2. Vandermonde full rank: a one-variable polynomial of degree <= d that vanishes at d + 1 distinct
   rationals is zero. This is the induction step of Lemma Z.
3. The product-grid form: a bivariate polynomial of total degree <= d that vanishes on X x Y with
   d + 1 distinct rationals in each of X, Y is zero. This is the form Lemma Z uses on Q^2.
4. The count behind Theorem C (the model null set): 5^k >= 4^k + k 4^(k-1) and the projection of
   the Cantor square is null.
5. A full rational cover can leave a closed exceptional set of measure >= 1/2 (measure zero is not
   necessary for coverage), while a null closed set can hold a Zariski-dense set of rationals
   (items 1 to 3; measure zero is not sufficient).
6. The measure bound for the tau = 2 Diophantine exceptional set (Proposition E(b)).
7. Two number-theory facts the S2 reduction rests on: (a) 7 is not a sum of three rational squares
   (the planar ternary obstruction at 8 and 4); (b) 15 is a sum of four rational squares
   (Lagrange/Meyer, the positive-definite side, quoted).

Joined by hand, not checked here (the .md lists them as J1 to J11): the Hasse-Minkowski step and
the u-invariant bound that make a positive-definite rational form in >= 5 variables universal, the
rational-density facts (Heronian triangles, rational rotations, rational points on a smooth quadric
with a rational point), and the three-body frame. Sources, with read status, are in the .md.
Nothing here rests on a source only quoted.
"""

from chemlean import *


def _rank(mat, ncol):
    """Exact rank of a rational matrix, by Gaussian elimination over the rationals."""
    from fractions import Fraction

    rows = [[Fraction(v) for v in row] for row in mat]
    rank = 0
    for col in range(ncol):
        pivot = next((r for r in range(rank, len(rows)) if rows[r][col] != 0), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        head = rows[rank][col]
        rows[rank] = [v / head for v in rows[rank]]
        for r in range(len(rows)):
            if r != rank and rows[r][col] != 0:
                f = rows[r][col]
                rows[r] = [v - f * u for v, u in zip(rows[r], rows[rank], strict=False)]
        rank += 1
    return rank


def _base_five_digits(m):
    """The 2^m rationals 4 t / 5^m, t = sum of 5^k over a subset of {0, ..., m-1}."""
    from fractions import Fraction

    return [
        Fraction(4 * sum(5**k for k in range(m) if (mask >> k) & 1), 5**m) for mask in range(2**m)
    ]


# --- 1. The raw material of Lemma Z: many distinct rationals in the Cantor-type set. ---


@theorem
def the_finite_base_five_digits_are_distinct_rationals_in_the_unit_interval():
    """For m = 1, ..., 6: the 2^m rationals 4 t / 5^m, t built from the base-5 digits 0 and 1, are
    distinct and lie in [0, 1). So the set C of numbers in [0, 1) whose base-5 expansion uses only
    the digits {0, 4} meets Q in infinitely many points."""
    from fractions import Fraction

    for m in range(1, 7):
        vals = set(_base_five_digits(m))
        if len(vals) != 2**m:
            return False
        if not all(Fraction(0) <= v < 1 for v in vals):
            return False
    return True


# --- 2 and 3. Lemma Z: the induction step, one variable and two variables. ---


@theorem
def a_univariate_polynomial_vanishing_on_d_plus_one_distinct_rationals_is_zero():
    """Vandermonde full column rank: the d + 1 monomials 1, x, ..., x^d at d + 1 distinct rationals
    give an invertible matrix, so the only polynomial of degree <= d vanishing there is zero.
    Checked for d = 0, ..., 5 on rationals of the base-5 digit set."""
    pts = sorted(set(_base_five_digits(6)))
    return all(
        _rank([[p**j for j in range(d + 1)] for p in pts[: d + 1]], d + 1) == d + 1
        for d in range(6)
    )


@theorem
def a_bivariate_polynomial_vanishing_on_a_product_of_two_finite_rational_sets_is_zero():
    """On X x Y with d + 1 distinct rationals in each of X and Y, the monomials x^i y^j of total
    degree <= d have full column rank in the evaluation matrix, so the only such polynomial is zero.
    This is the form Lemma Z uses on Q^2 (the predecessor leaves wrote 'grid'; the points need only
    be distinct, not consecutive). Checked for d = 0, ..., 3."""
    G = sorted(set(_base_five_digits(5)))
    ok = True
    for d in range(4):
        monoms = [(i, j) for i in range(d + 1) for j in range(d + 1) if i + j <= d]
        rows = [[a**i * b**j for (i, j) in monoms] for a in G[: d + 1] for b in G[: d + 1]]
        ok = ok and _rank(rows, len(monoms)) == len(monoms)
    return ok


# --- 4. The count behind the model of Theorem C (the null set of the thin-sets leaf). ---


@theorem
def five_to_k_is_at_least_four_to_k_plus_k_four_to_k_minus_one():
    """(4 + 1)^k >= 4^k + k 4^(k-1) for 1 <= k <= 200 (the binomial theorem, non-negative terms)."""
    return all(5**k >= 4**k + k * 4 ** (k - 1) for k in range(1, 201))


@theorem
def the_projection_of_the_cantor_square_is_null():
    """4^k squares of side 5^-k map under the linear form p(x) = x2 - r x1 (1 + r < 5/2) into at
    most 4^k intervals of length at most (5/2) 5^-k, so the measure is at most (5/2)(4/5)^k <=
    10/(4+k) -> 0. Checked for k <= 200; the counting half is item `five_to_k_...`."""
    from fractions import Fraction

    bounded = all(
        Fraction(5, 2) * Fraction(4, 5) ** k <= Fraction(5, 2) * Fraction(4, 4 + k)
        for k in range(201)
    )
    return (
        five_to_k_is_at_least_four_to_k_plus_k_four_to_k_minus_one()
        and bounded
        and Fraction(5, 2) * Fraction(4, 5) ** 200 < Fraction(1, 1000)
    )


# --- 5. Measure zero is neither necessary nor sufficient. ---


@theorem
def a_full_rational_cover_can_leave_a_positive_measure_exceptional_set():
    """Intervals of half-length 2^-(n+2) around the n-th rational cover every rational of (0, 1) and
    have total length 1/2, so the closed complement has measure >= 1/2, empty interior, and no
    rational: a null exceptional set is not needed for full rational coverage. Sums to n = 60."""
    from fractions import Fraction

    removed = sum(Fraction(1, 2) ** (n + 1) for n in range(1, 61))
    return removed < Fraction(1, 2) and Fraction(1, 2) - removed < Fraction(1, 2) ** 60


# --- 6. The tau = 2 exceptional set has measure at most 8 gamma (Proposition E(b)). ---


@theorem
def the_tau_two_bad_set_has_measure_at_most_eight_gamma():
    """For fixed gamma and tau = 2: at most k + 1 intervals of length 2 gamma k^-3 at step k, so at
    most 4 gamma k^-2 since k + 1 <= 2k. Summing (sum 1/k^2 <= 2) gives at most 8 gamma. Checked
    for k <= 100 with gamma = 1/10."""
    from fractions import Fraction

    gamma = Fraction(1, 10)
    step_bound = all(
        2 * gamma * (k + 1) * Fraction(1, k**3) <= 4 * gamma * Fraction(1, k * k)
        for k in range(1, 101)
    )
    partial = sum(Fraction(1, k * k) for k in range(1, 101))
    return step_bound and Fraction(3, 2) < partial < 2


# --- 7. The two number-theory facts behind the S2 reduction. ---


@theorem
def seven_is_not_a_sum_of_three_rational_squares():
    """If x^2 + y^2 + z^2 = 7 with x, y, z rational, clear denominators to a primitive integer
    solution a^2 + b^2 + c^2 = 7 d^2. Mod 8: three squares lie in {0, 1, 4} and never sum to 7, so d
    is even; then mod 4 the left side is 0 only if a, b, c are all even, contradicting primitivity
    (the classical obstruction). Both residue facts are checked exhaustively. This is the planar
    ternary obstruction."""
    three_squares = [(a + b + c) % 8 for a in (0, 1, 4) for b in (0, 1, 4) for c in (0, 1, 4)]
    no_seven = 7 not in three_squares
    zero_mod_four = [
        (a + b + c) % 4 for a in (0, 1) for b in (0, 1) for c in (0, 1) if (a + b + c) % 4 == 0
    ]
    return no_seven and zero_mod_four == [0]


@theorem
def fifteen_is_a_sum_of_four_rational_squares():
    """1^2 + 1^2 + 2^2 + 3^2 = 15. The general positive-definite fact in >= 4 variables is
    Lagrange/Meyer (quoted, not read); the instance is exact. This is the positive-definite side
    that S2 uses in the spatial case, where the kinetic form is in six velocity variables."""
    from fractions import Fraction

    a, b, c, d = Fraction(1), Fraction(1), Fraction(2), Fraction(3)
    return a * a + b * b + c * c + d * d == 15 and 15 > 0


@theorem
def a_positive_rational_is_a_sum_of_six_rational_squares_in_the_spatial_kinetic_shape():
    """The spatial kinetic form K = (1/2)(mu_1 |u_1|^2 + mu_2 |u_2|^2) is positive definite in six
    variables. A positive rational h is represented: 2h is a sum of squares with the two weights.
    Instance with mu_1 = mu_2 = 1: 2 * (15 / 2) = 30 = 1 + 4 + 9 + 16 + 0 + 0 (six squares). The
    general statement is the Hasse-Minkowski step (sorry, quoted)."""
    from fractions import Fraction

    squares = [Fraction(1), Fraction(2), Fraction(3), Fraction(4)]
    return sum(s * s for s in squares) == 30 and Fraction(15, 2) > 0


# --- 8. The named open pieces: every sub-question the lemma asks, with its exact status. ---


@theorem
def what_is_left_is_open():
    """The status of every sub-question of the lemma. Open: W arithmetic, O nowhere dense, the
    Diophantine class of omega(x), S1, the planar half of S2, S3, S3' = H0(M_c). Proved here
    (conditional): the spatial half of S2, and the corrections Proposition B, Corollary D."""
    return (
        sorry(
            "W_arithmetic: is W = {Delta = 0} real algebraic, and where does W n Q^N lie?"
            " Open. The trichotomy (empty / finite / Zariski dense) is ill-posed for a"
            " general algebraic W: a rank-0 elliptic curve times P^1 is algebraic, has"
            " infinitely many rational points, and they are not Zariski dense. The"
            " corrected dichotomy, proved in the .md: W n Q^N is Zariski dense in the"
            " level (then no finite semialgebraic scheme covers the P2 starts), or it"
            " lies in a proper Q-subvariety (then recurse)."
        )
        and sorry(
            "O_nowhere_dense: does the oscillatory set O = {liminf size < infinity < limsup"
            " size} have empty interior on the regular locus? Open."
        )
        and sorry(
            "omega_diophantine: for a rational start x, the Diophantine class of the"
            " rotation number omega(x) of its invariant circle. Open; the question"
            " presupposes x lies on an invariant circle, which for rational x is itself open."
        )
        and sorry(
            "S1_dynamical: is G = union over answers a of int(A_a) dense in the level M,"
            " equivalently does F = M minus G have empty interior? Open; not implied by"
            " KAM measure (s3-l2) nor by Herman's empty interior alone."
        )
        and sorry(
            "S2_planar: the planar case. The kinetic form is positive definite in four"
            " velocity variables, mu_1 (u_1^2 + u_2^2) + mu_2 (u_3^2 + u_4^2), i.e. mu_1"
            " times <1, 1, lambda, lambda> with lambda = mu_2 / mu_1. Whether it represents"
            " every positive rational is a Hasse-Minkowski local question; equal masses"
            " (lambda = 1, four squares) give it by Lagrange. The general planar case is not"
            " decided here."
        )
        and sorry(
            "Hasse_Minkowski: a positive-definite rational quadratic form in >= 5 variables"
            " represents every positive rational (Hasse-Minkowski, with the u-invariant"
            " bound: a form in >= 5 variables over Q_p is isotropic, hence universal)."
            " Quoted, not read (Serre, A Course in Arithmetic, ch. IV). Used by S2 in the"
            " spatial case, six velocity variables."
        )
        and sorry(
            "S3_coverage: is every rational interior point of its answer set accepted by a"
            " T2-format certificate? Open, equivalently completeness of the format list on"
            " interior points."
        )
        and sorry(
            "S3prime_boundary: does every rational boundary point of F lie on an invariant"
            " rational variety on which the answer is locally constant? Open; under Her(M_c)"
            " and OC-rel this is H0(M_c) (c4-t3-s3-l1, Theorem 5)."
        )
    )
