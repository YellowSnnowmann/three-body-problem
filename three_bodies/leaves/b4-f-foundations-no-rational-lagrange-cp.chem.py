"""Leaf b4-f-foundations-no-rational-lagrange-cp of LEAF_B.md (node F3, residual
f-foundations-r23).

No rational Lagrange (equilateral) central-configuration start has E = 0, while rational Euler
(collinear) homothetic E = 0 starts do exist. The Hasse-invariant route proposed in the task
sketch is FALSE; q = 6 is a counterexample.

This leaf supersedes the two named sorries of `f3-no-rational-lagrange-cp.chem.py`:

- `three_is_not_a_sum_of_two_squares` (the mod-3 descent). REDUCED to the r9 leaf's single
  arithmetic core, which the .md shows is NOT a chemlean claim (the integers are not definable in
  the claim language). The program calls `r9.three_is_not_a_sum_of_two_rational_squares()`.
- `sqrt_independence_from_a1`. DISCHARGED from this lemma: the main lemma never uses it. In
  `f3-no-rational-lagrange-cp.chem.py` it is used only by the optional Corollary B (E = 0 forces
  three rational distances), which is not part of the lemma and reduces to a1 (residual r1). The
  main lemma needs only "sqrt(q) is irrational for a non-square q" (elementary).

**What is new here (checked, no sorry of its own).**

1. (The exact equivalence.) Over any field, a unit equilateral triangle exists in three dimensions
   exactly when 3 is a sum of two squares: the FORWARD direction is the rational reflection that
   sends one side to e1 and reads off `y^2 + z^2 = 3`; the BACKWARD direction builds
   `u = (1,0,0)`, `v = (1/2, y/2, z/2)` from a solution. Both are polynomial identities, checked
   below. So the whole lemma is the single arithmetic fact "3 is not a sum of two rational
   squares".
2. (What kind of a gap it is.) Over the reals the triangle exists exactly (`root3` below), so the
   content of the fact is *integrality*, not the geometry. A chemlean claim about unknowns is a
   Boolean combination of polynomial comparisons, whose truth set is a finite union of points and
   intervals, hence can never be the rationals or the integers: the fact cannot even be *stated*
   as a chemlean claim. It is a missing sort (a chemlean pull request), not a missing proof.
3. (The energy reformulation, checked.) For rational equilateral data the potential is a rational
   multiple of the side length `s = sqrt(q)`; `E = 0` is equivalent to `T s = Sigma`, hence to
   `s = Sigma / T` rational. So `E = 0` is equivalent to the common side being rational, and the
   descent is the only thing that rules that out.
4. (Euler is not empty.) The symmetric collinear Euler family with masses m, mu, m at -a, 0, a,
   a = 2 mu + m/2, velocities (-1, 0, 1): T = U = m exactly, E = 0, for every rational m, mu > 0.
5. (Hasse refutation.) The triangle (0,0,0), (2,1,1), (1,-1,2) has all squared sides 6, and 6 is
   not 2 k^2 for rational k. The sketch's criterion "q in 2 (Q*)^2" is false.

**The single sorry (transitive, from the r9 leaf).** `--sorries` lists the r9 core
`no_whole_solution_of_a2_plus_b2_equals_3c2_with_c_positive`, which is textbook arithmetic (Fermat
mod-3 descent / 3-adic valuation) and provably not a chemlean claim.

**Joins by hand, by reading.** J1 scaling a rational triangle by 1/s keeps it rational and
equilateral; J2 a rational isometry keeps dot products (polarization); J4 sqrt(q) is rational iff
q is a rational square; J5 the Euler family is a central configuration and the motion is the
homothetic one (read from f3-exact-homothetic-clearance); J6 the f3 sorry
`three_is_not_a_sum_of_two_squares` is exactly the r9 statement
`three_is_not_a_sum_of_two_rational_squares`; J7 a rational whose square is a whole number is a
whole number (used by the Hasse refutation, section 8).

**Sources.** f3-no-rational-lagrange-cp.md (read); b4-f-foundations-mod3-descent.chem.py and .md
(read); r2-g10-textbook-mod3-descent.md (read). Serre, A Course in Arithmetic and Cassels,
Rational Quadratic Forms (Hilbert symbol, Hasse-Minkowski): NOT read, quoted from memory, and NOT
used here.
"""

from chemlean import *

# The r9 leaf: the mod-3 descent, reduced there to one arithmetic core (well-ordering).
r9 = use("b4-f-foundations-mod3-descent")


# --- 1. Forward: a unit equilateral triangle gives a rational y, z with y^2 + z^2 = 3. ---
# A rational reflection turns the pair (u, v) of unit sides with u.v = 1/2 into (e1, (0, y, z)),
# and P = 2v - u is orthogonal to u with |P|^2 = 3.

u1, u2, u3, v1, v2, v3 = (unknown(n) for n in ("u1", "u2", "u3", "v1", "v2", "v3"))
uu = u1 * u1 + u2 * u2 + u3 * u3
vv = v1 * v1 + v2 * v2 + v3 * v3
uv = u1 * v1 + u2 * v2 + u3 * v3
P1, P2, P3 = 2 * v1 - u1, 2 * v2 - u2, 2 * v3 - u3
PP = P1 * P1 + P2 * P2 + P3 * P3
Pu = P1 * u1 + P2 * u2 + P3 * u3


@theorem
def p_is_orthogonal_to_u_and_has_norm_three_when_the_gram_matrix_is_1_half_1():
    """P = 2v - u: P.P = 4 v.v - 4 u.v + u.u and P.u = 2 u.v - u.u.
    At (1, 1/2, 1) these are 3 and 0."""
    return (
        show(4 * vv - 4 * uv + uu == PP)
        and show(Pu == 2 * uv - uu)
        and 4 * 1 - 4 * exact("1/2") + 1 == 3
        and 2 * exact("1/2") - 1 == 0
    )


n1, n2, n3 = u1 - 1, u2, u3  # n = u - e1
nn = n1 * n1 + n2 * n2 + n3 * n3
un = u1 * n1 + u2 * n2 + u3 * n3


@theorem
def the_reflection_in_u_minus_e1_sends_a_unit_u_to_e1():
    """2 u.n - n.n = u.u - 1, so u.u = 1 gives tau(u) = u - (2 u.n / n.n) n = u - n = e1."""
    return show(2 * un - nn == uu - 1)


x1, x2, x3 = (unknown(n) for n in ("x1", "x2", "x3"))
xx = x1 * x1 + x2 * x2 + x3 * x3
xn = x1 * n1 + x2 * n2 + x3 * n3
w1, w2, w3 = nn * x1 - 2 * xn * n1, nn * x2 - 2 * xn * n2, nn * x3 - 2 * xn * n3


@theorem
def the_reflection_keeps_lengths():
    """|n.n x - 2 (x.n) n|^2 = (n.n)^2 x.x, so tau(x) = x - (2 x.n / n.n) n has |tau(x)|^2 = x.x."""
    return show(w1 * w1 + w2 * w2 + w3 * w3 == nn * nn * xx)


# --- 2. Backward: a rational y, z with y^2 + z^2 = 3 gives a rational unit equilateral
#        triangle. u = (1, 0, 0), v = (1/2, y/2, z/2). This makes the equivalence exact. ---

y, z = unknown("y"), unknown("z")


@theorem
def three_as_a_sum_of_two_squares_gives_a_rational_unit_equilateral_triangle():
    """u = (1,0,0), v = (1/2, y/2, z/2): 4|v|^2 - 4 = y^2 + z^2 - 3, 2 u.v = 1, and
    4|u - v|^2 - 4 = y^2 + z^2 - 3. So if y^2 + z^2 = 3 the triangle 0, u, v is equilateral of
    side 1, with rational places. Polynomial identities, all reals."""
    vv4 = 4 * ((1 / 2) * (1 / 2) + (y / 2) * (y / 2) + (z / 2) * (z / 2))
    uv2 = 2 * (1 * (1 / 2) + 0 * (y / 2) + 0 * (z / 2))
    umv4 = 4 * ((1 - 1 / 2) ** 2 + (0 - y / 2) ** 2 + (0 - z / 2) ** 2)
    return (
        show(vv4 - 4 == y * y + z * z - 3)
        and show(uv2 == 1)
        and show(umv4 - 4 == y * y + z * z - 3)
    )


# --- 3. Over the reals the triangle exists: only 'rational' is missing. ---

root3 = turn(1 / 12) + turn(-1 / 12)  # 2 cos(pi/6) = sqrt 3, exactly


@theorem
def the_real_unit_equilateral_triangle_exists():
    """0, (1,0,0), (1/2, sqrt3/2, 0) is equilateral of side 1 over the reals.

    So the geometry is not the obstruction: what the lemma needs is that the base field is Q,
    a fact no chemlean claim about `unknown`s can state (see the .md)."""
    vx, vy = 1 / 2, root3 / 2
    vv = vx * vx + vy * vy
    uv = 1 * vx + 0 * vy
    umv = (1 - vx) ** 2 + (0 - vy) ** 2
    return show(vv == 1) and show(uv == 1 / 2) and show(umv == 1) and root3 * root3 == 3


@theorem
def the_equation_has_a_real_solution_with_c_positive():
    """a = sqrt 3, b = 0, c = 1 solve a^2 + b^2 = 3 c^2 with c > 0, over the reals.
    So the integrality-free reading of the core is FALSE; 'whole' is exactly the core's content."""
    return root3 * root3 + 0 * 0 == 3 * (1 * 1) and 1 > 0


# --- 4. Residue tables for a^2 + b^2 = 3 c^2 (the only finite arithmetic of the descent). ---


@theorem
def squares_mod_three_leave_only_zero_zero():
    """a^2 + b^2 = 0 (mod 3) only for a = b = 0 (mod 3). All 9 residue pairs."""
    return all((a * a + b * b) % 3 != 0 for a in range(3) for b in range(3) if (a, b) != (0, 0))


@theorem
def mod_nine_table_forces_all_three_to_be_multiples_of_three():
    """a^2 + b^2 = 3 c^2 (mod 9) holds only when a, b, c are all 0 (mod 3). All 729 triples."""
    hits = [
        (x, y2, z2)
        for x in range(9)
        for y2 in range(9)
        for z2 in range(9)
        if (x * x + y2 * y2 - 3 * z2 * z2) % 9 == 0
    ]
    return len(hits) == 27 and all(x % 3 == 0 and y2 % 3 == 0 and z2 % 3 == 0 for x, y2, z2 in hits)


# --- 5. The reduction of the f3 sorry to the r9 leaf. ---


@theorem
def three_is_not_a_sum_of_two_squares_reduced_to_r9():
    """The f3 sorry `three_is_not_a_sum_of_two_squares` is exactly the r9 leaf's
    `three_is_not_a_sum_of_two_rational_squares`, whose single core is the integrality statement
    `no_whole_solution_of_a2_plus_b2_equals_3c2_with_c_positive`. No rational y, z solve
    y^2 + z^2 = 3. By section 1 and 2 this is the whole lemma."""
    return r9.three_is_not_a_sum_of_two_rational_squares()


# --- 6. E = 0 for rational equilateral data is equivalent to the side being rational. ---
# With side s = sqrt(q) > 0, the potential is U = Sigma / s. E = T - Sigma/s = 0 means T s = Sigma.

T, Sigma, q, s = (unknown(n) for n in ("T", "Sigma", "q", "s"))


@theorem
def energy_zero_forces_T_times_side_equals_Sigma():
    """s = side (>0), s s = q, Sigma > 0. E = 0, i.e. T s = Sigma, gives T^2 q = (T s)^2 = Sigma^2.
    So a zero-energy rational equilateral start would have the squared side a rational square."""
    with given(
        s > 0,
        s * s == q,
        Sigma > 0,
        T * s == Sigma,
        example=[s == 2, q == 4, Sigma == 2, T == 1],
    ):
        return show(T * T * q == Sigma * Sigma)


@theorem
def side_is_T_over_Sigma_when_energy_is_zero():
    """T > 0, s > 0, s s = q, T s = Sigma gives s = Sigma / T, rational. So E = 0 for rational
    equilateral data is exactly 'the common side is rational', which the descent forbids."""
    with given(
        T > 0,
        s > 0,
        s * s == q,
        T * s == Sigma,
        example=[T == 1, s == 2, q == 4, Sigma == 2],
    ):
        return show(s == Sigma / T)


# --- 7. The Euler case is not empty: a rational E = 0 central start exists. ---

m, mu, a = (unknown(n, above=0) for n in ("m", "mu", "a"))


@theorem
def the_symmetric_collinear_start_is_a_central_configuration():
    """Masses m, mu, m at -a, 0, a. Pull on the body at +a is -(mu + m/4)/a^2 = -omega^2 a."""
    pull_on_third = -(mu / a**2) - m / (2 * a) ** 2
    omega2 = (mu + m / 4) / a**3
    pull_on_middle = m / a**2 - m / a**2
    return show(pull_on_third == -omega2 * a) and show(pull_on_middle == 0)


@theorem
def rational_collinear_start_with_energy_exactly_zero():
    """Scale a = 2 mu + m/2 and velocities (-1, 0, 1): T = m and U = m, so E = 0."""
    side = 2 * mu + m / 2
    potential = m * mu / side + mu * m / side + m * m / (2 * side)
    kinetic = m * 1 / 2 + m * 1 / 2  # two bodies of mass m at speed 1
    return show(potential == kinetic) and show(side > 0)


@theorem
def instance_masses_2_1_2_at_minus_3_0_3_have_energy_zero():
    """U = 2/3 + 2/3 + 4/6 = 2 and T = 2; velocity x/3, kappa^2 = 2U/inertia = 1/9."""
    potential = exact("2") * 1 / 3 + 1 * 2 / 3 + 2 * 2 / 6
    inertia = 2 * 9 + 0 + 2 * 9
    kinetic = 2 * 1 * 1 / 2 + 2 * 1 * 1 / 2
    return potential == 2 and kinetic == 2 and exact("2") * potential / inertia == exact("1/9")


# --- 8. The Hasse-invariant claim in the sketch is false. ---


@theorem
def a_side_squared_six_triangle_disproves_the_two_k_squared_claim():
    """(2,1,1), (1,-1,2) and 0: all sides squared are 6, and 6 is not 2 k^2 for rational k.

    6 = 2 * 3, so 6 = 2 k^2 would need k^2 = 3. An integer that is a rational square is an
    integer square (J7, by reading), so it suffices to check no whole k has k^2 = 3; the check
    below covers k = 0, 1, 2, and k >= 3 has k^2 >= 9 > 3 (Archimedes on whole numbers, hand)."""
    A, B, C = (0, 0, 0), (2, 1, 1), (1, -1, 2)

    def sq(X, Y):
        return sum((X[i] - Y[i]) ** 2 for i in range(3))

    whole_square_is_three = any(k * k == 3 for k in range(3))
    return (
        sq(A, B) == 6
        and sq(A, C) == 6
        and sq(B, C) == 6
        and 6 == 2 * 3
        and not whole_square_is_three
    )


# --- 9. The main lemma, resting only on the r9 core. ---


@theorem
def rational_lagrange_start_never_has_zero_energy():
    """Main lemma package: rational data with three equal sides. This conjunction checks the
    equivalence ingredients (sections 1 and 2) and reduces `three_is_not_a_sum_of_two_squares` to
    the r9 core; the irrationality step itself (U = (Sigma/q) sqrt(q) is irrational for non-square
    q, T rational, so E = T - U != 0) is section 3 of the .md, made by hand with join J4. So the
    name states the lemma, while the packaged theorems supply its equivalence and descent inputs."""
    return (
        p_is_orthogonal_to_u_and_has_norm_three_when_the_gram_matrix_is_1_half_1()
        and the_reflection_in_u_minus_e1_sends_a_unit_u_to_e1()
        and the_reflection_keeps_lengths()
        and three_as_a_sum_of_two_squares_gives_a_rational_unit_equilateral_triangle()
        and squares_mod_three_leave_only_zero_zero()
        and mod_nine_table_forces_all_three_to_be_multiples_of_three()
        and three_is_not_a_sum_of_two_squares_reduced_to_r9()
    )


@main
def show_it():
    print(
        "no rational Lagrange start has E = 0: a rational unit equilateral triangle exists "
        "exactly when 3 is a sum of two rational squares, which it is not (the f3 sorry reduced "
        "to the r9 core). Over the reals the triangle exists (0, (1,0,0), (1/2, sqrt3/2, 0)), so "
        "the gap is integrality, not geometry. For rational equilateral data E = 0 is exactly "
        "'the side is rational'. Rational Euler homothetic E = 0 starts exist (masses m, mu, m "
        "at -a, 0, a, a = 2 mu + m/2, velocities -1, 0, 1). The Hasse criterion 'q in 2 (Q*)^2' "
        "is false: the triangle (0,0,0), (2,1,1), (1,-1,2) has squared sides 6."
    )
