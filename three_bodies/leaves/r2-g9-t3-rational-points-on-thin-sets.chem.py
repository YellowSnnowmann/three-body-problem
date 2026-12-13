"""Leaf r2-g9-t3: rational points on thin sets. Serves node T3 of `LEAF_B.md`.

The hand proof is in `r2-g9-t3-rational-points-on-thin-sets.md`. This program checks the exact
identities and counts that the hand proof uses. It does not run the three-body flow.

What is shown by program (exact, no float):

1. (Model flow, part C of the .md) With r = sqrt 2 written as an unknown with r*r = 2: the
   function p(x) = x2 - r x1 is constant along x + s (1, r). So the translation flow keeps
   every set of the form p^-1(P) invariant.
2. (Counting) The Cantor set C of base-5 digits {0, 4} has 2^k pieces of length 5^-k at level
   k. C x C has 4^k squares of side 5^-k. The projection p sends a square of side l to an
   interval of length at most (1 + sqrt 2) l < (5/2) l. So the measure of p(C x C) is at most
   (5/2)(4/5)^k for every k. Checked here: 5^k >= 4^k + k 4^(k-1) for k <= 200, hence
   (4/5)^k <= 4/(4+k). The general k is the named sorry `binomial_lower_bound`.
3. (Rational-distance triangles, part D) With t = tan(A/2) and u = tan(B/2) both rational, the
   triangle with the vertices (0,0), (c,0), (SB CA, SB SA) has rational coordinates and
   rational side lengths. The identities |P3|^2 = b^2 and |P2 - P3|^2 = a^2 are polynomial
   identities in t, u, and are checked exactly.
4. (Rational energy forces rational distances, part D) Only the named sorry
   `sqrt_independence_from_a1`. The grouping argument is by hand, in the .md.

What is joined by hand, by reading (no program checks these):

- J1. The Galois step: a polynomial g over Q with g(x + s w) = 0 for all real s, x rational,
  has g(x + s w') = 0, w = (1, sqrt 2), w' = (1, -sqrt 2). Proof in the .md, part C.
- J2. A polynomial in two variables that vanishes on a k x k grid with k > degree is zero.
- J3. The three theorems about the abstract accepted set (part B of the .md): measure of the
  boundary of a box under a diffeomorphism is zero; a proper real algebraic subset of a
  connected analytic manifold is null; an open set of full measure is dense.
- J4. Hasse-Minkowski, used only for the density of rational velocities (part D). Quoted, not
  read.
- J5. Rational points of the sphere are dense (stereographic projection from a rational
  point). Rational rotations are dense in SO(3) (Euler-Rodrigues parameters). Standard, by
  reading.

Sources, not read: Serre, A Course in Arithmetic; Pila and Wilkie 2006 (the counting theorem
named in part E, only as a remark); Gorodetski and Kaloshin 2012. Nothing here rests on them.
"""

from chemlean import *

# --- 1. The invariant p of the translation flow. ---

r, s, x1, x2 = (unknown(n) for n in ("r", "s", "x1", "x2"))


@theorem
def p_is_constant_along_the_flow_when_r_squared_is_two():
    """p(x) = x2 - r x1. p(x + s w) - p(x) = s r - r s = 0, for w = (1, r). No relation on r is needed."""
    return show((x2 + s * r) - r * (x1 + s) == x2 - r * x1)


@theorem
def the_conjugate_direction_is_not_parallel_to_w():
    """w = (1, r) and w' = (1, -r) span the plane: det = -r - r = -2 r, nonzero when r is not 0."""
    return show(1 * (-r) - r * 1 == -2 * r)


# --- 2. Counting. ---


@theorem
def squares_of_the_level_k_cover_of_C_times_C_have_total_projection_below_the_bound():
    """4^k (5/2) 5^-k = (5/2)(4/5)^k. Checked for k <= 60 against 4/(4+k) times 5/2."""
    from fractions import Fraction

    for k in range(0, 61):
        lhs = Fraction(5, 2) * Fraction(4, 5) ** k
        if lhs > Fraction(5, 2) * Fraction(4, 4 + k):
            return False
    return True


@theorem
def five_to_k_is_at_least_four_to_k_plus_k_four_to_k_minus_one():
    """(4 + 1)^k >= 4^k + k 4^(k-1), checked for 1 <= k <= 200."""
    return all(5**k >= 4**k + k * 4 ** (k - 1) for k in range(1, 201))


@theorem
def the_projection_of_C_times_C_has_measure_zero():
    """The measure is at most (5/2)(4/5)^k <= 10/(4+k) for all k, so it is 0.

    The general step is the binomial bound, named below. The measure bound for k = 400 is
    checked: 10/404 < 1/40.
    """
    return (
        five_to_k_is_at_least_four_to_k_plus_k_four_to_k_minus_one()
        and 10 * 40 < 404
        and sorry(
            "binomial_lower_bound: (4+1)^k >= 4^k + k 4^(k-1) for every k >= 1, by the binomial "
            "theorem with non-negative terms. Hence (4/5)^k <= 4/(4+k) -> 0."
        )
    )


# --- 3. Rational-distance triangles from rational half-angle tangents. ---

t, u = unknown("t"), unknown("u")
D = (1 + t * t) * (1 + u * u)
SA = 2 * t * (1 + u * u)
CA = (1 - t * t) * (1 + u * u)
SB = 2 * u * (1 + t * t)
CB = (1 - u * u) * (1 + t * t)
side_a = SA * D
side_b = SB * D
side_c = SA * CB + CA * SB
P3x, P3y = SB * CA, SB * SA


@theorem
def the_scaled_sine_cosine_pair_has_norm_D_squared():
    """SA^2 + CA^2 = D^2 (and the same for B with D). This is (1+t^2)^2 (1+u^2)^2 with 4t^2 added."""
    return show(SA * SA + CA * CA == D * D) and show(SB * SB + CB * CB == D * D)


@theorem
def the_third_vertex_has_distance_b_from_the_first():
    """|P3|^2 = (SB CA)^2 + (SB SA)^2 = SB^2 D^2 = b^2."""
    return show(P3x * P3x + P3y * P3y == side_b * side_b)


@theorem
def the_third_vertex_has_distance_a_from_the_second():
    """|P2 - P3|^2 = a^2, with P2 = (c, 0). This is the law of cosines, with c = D^2 sin(A+B)."""
    return show((side_c - P3x) ** 2 + P3y * P3y == side_a * side_a)


@theorem
def a_small_instance_is_a_right_triangle_with_right_angle_at_B():
    """t = 1/2, u = 1 (B = 90 degrees). Then a^2 + c^2 = b^2, with exact integers or fractions."""
    from fractions import Fraction

    tt, uu = Fraction(1, 2), Fraction(1)
    DD = (1 + tt * tt) * (1 + uu * uu)
    SAv, CAv = 2 * tt * (1 + uu * uu), (1 - tt * tt) * (1 + uu * uu)
    SBv, CBv = 2 * uu * (1 + tt * tt), (1 - uu * uu) * (1 + tt * tt)
    a, b, c = SAv * DD, SBv * DD, SAv * CBv + CAv * SBv
    return a * a + c * c == b * b and a > 0 and c > 0


# --- 4. Rational energy forces rational distances. ---


@theorem
def rational_energy_forces_rational_distances():
    """K is rational for a rational start. U = sum m_i m_j / r_ij with r_ij = sqrt(q_ij), q_ij rational.

    Group by the squarefree part d of q_ij. Each term is a positive rational times sqrt(d).
    By a1 the numbers sqrt(d), d squarefree, are linearly independent over Q. So U is rational
    only when no term has d > 1, that is, every r_ij is rational.
    """
    return sorry(
        "sqrt_independence_from_a1: the square roots of distinct squarefree integers are "
        "linearly independent over Q. Hand proof in a1-sqrt-independence.md."
    )


# --- 5. Named open pieces. ---


@theorem
def what_is_left_is_open():
    """The three sublemmas S1, S2, S3 of the .md, part F. None is shown."""
    return sorry(
        "S1_dynamical: the union of the interiors of the answer sets is dense in M, or else say "
        "which open piece of M has no answer set with interior."
    ) and sorry(
        "S2_arithmetic: rational-distance rational starts at the exact rational energy E are "
        "dense in M. The pieces (shapes, rotations, velocities) are shown in part D, joined by hand."
    ) and sorry(
        "S3_coverage: every rational start with N(x) has a finite certificate of some format. "
        "Equivalent to completeness of the format list on rational points."
    )
