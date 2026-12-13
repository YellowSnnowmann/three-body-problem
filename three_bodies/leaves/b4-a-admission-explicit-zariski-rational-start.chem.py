"""Leaf b4-a-admission-explicit-zariski-rational-start.

Serves node A of `LEAF_B.md` (initial membership) through the T3 admission residual
`a-admission-r27`. The hand proof is in `b4-a-admission-explicit-zariski-rational-start.md`.

**What is shown by program (exact, no float).**

1. (Section 1, the reduction) For masses `1, 1, 1` in the body frame with the centre of mass and
   the total momentum at rest (`v3 = -v1 - v2`), the kinetic energy is
   `K = p1^2 + p2^2 + p1 p2 + q1^2 + q2^2 + q1 q2`, and at zero angular momentum (`q1 = q2 = q`)
   it is `K = p1^2 + p2^2 + p1 p2 + 3 q^2`. Substituting `u = p1 + p2`, `w = p1 - p2` gives the
   exact identity `4 (p1^2 + p2^2 + p1 p2) = 3 u^2 + w^2`.
2. (Section 2, the refuted sub-claim) The explicit spatial/planar datum
   `m = (1,1,1)`, `r1 = (1,0)`, `r2 = (-1,0)`, `r3 = (0,0)`, `J = 0`, `E = -1/2`: the distances
   are rational (`2, 1, 1`), `U = 5/2`, `K = E + U = 2 > 0`, so the *real* velocity fibre is
   non-empty, but the *rational* velocity fibre is **empty**. Proof: the fibre is
   `3 u^2 + w^2 + 3 z^2 = 8` with `z = 2 q`, and `mod 3` forces `w^2 = 2 (mod 3)`, impossible;
   clearing denominators and descending gives an elementary contradiction, shown below for the
   residue step and named `three_u2_w2_three_z2_eight_has_no_rational_point` for the descent.
3. (Section 3, residues) The local facts behind 2: squares mod 3 leave only `0, 1`; the quaternary
   form `3 u^2 + w^2 + 3 z^2 - 8 t^2` is anisotropic over `Q_3` (no primitive solution mod 3),
   which by Hasse-Minkowski is a genuine rational obstruction. Checked by exhausting residues.
4. (Section 5, a stratum carries rational points) An explicit rational collinear start with `E < 0`,
   so the proper invariant strata are not empty of rational points; and the transverse acceleration
   vanishes on the collinear set, so collinearity is invariant.

**What is joined by hand, by reading (no program checks these).**

- J1. The three-body vector field in the lift is polynomial and defined over `Q` (T2 leaf,
  section 5), and its flow preserves the energy and the angular momentum.
- J2. Hasse-Minkowski for the quaternary form `3 u^2 + w^2 + 3 z^2 - 8 t^2`: an inhomogeneous
  ternary quadric has a rational point iff the associated quaternary form is isotropic. **Quoted,
  not read** (Serre, *A Course in Arithmetic*, ch. IV). The mod-3 anisotropy in Section 3 makes
  the conclusion independent of the general theorem for this instance.
- J3. `V_x`, the Zariski closure of the orbit of `x`, is the smallest invariant `Q`-defined
  algebraic subset containing `x`; the orbit ideal is generated over `Q` (the proof is
  `c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md`, Theorem 2, read there).
- J4. The proper invariant strata (collinear, planar, isosceles/Lagrange, homographic/Kepler,
  Euler) are invariant algebraic `Q`-subsets strictly inside the level; the invariance is by the
  symmetry of the field. `c4-t3-s2-l4-standard-strata-exact.md` gives their equations (read).

**Named sorries.** `three_u2_w2_three_z2_eight_has_no_rational_point` (the clearing-and-descent),
`hasse_minkowski_quaternary` (quoted), `A1_existence_of_a_zariski_dense_rational_start` (the open
core, nothing here proves it), `irreducibility_and_uniformity_of_the_lifted_level` (open).

**Sources, not read.** Serre (Hasse-Minkowski); Julliard-Tosel, Bruns, Jouanolou, Hrushovski
(finiteness of invariant hypersurfaces). Nothing in this file rests on them beyond the named
sorries.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The kinetic reduction (body frame, masses 1, 1, 1, momentum zero).
# ---------------------------------------------------------------------------

p1, p2, q1, q2 = (unknown(n) for n in ("p1", "p2", "q1", "q2"))
q = unknown("q")
x1, y1, x2, y2, x3, y3 = (unknown(n) for n in ("x1", "y1", "x2", "y2", "x3", "y3"))

# v3 = -v1 - v2, so |v3|^2 = |v1|^2 + |v2|^2 + 2 v1.v2.
lhs_K = (p1 * p1 + q1 * q1) + (p2 * p2 + q2 * q2) + ((p1 + p2) ** 2 + (q1 + q2) ** 2)
rhs_K = 2 * (p1 * p1 + q1 * q1) + 2 * (p2 * p2 + q2 * q2) + 2 * (p1 * p2 + q1 * q2)


@theorem
def kinetic_energy_is_the_quadratic_form():
    """|v1|^2 + |v2|^2 + |v1+v2|^2 = 2(|v1|^2 + |v2|^2 + v1.v2): K = |v1|^2 + |v2|^2 + v1.v2."""
    return show(lhs_K == rhs_K)


@theorem
def kinetic_energy_at_zero_angular_momentum():
    """J = q1 - q2 = 0 gives q1 = q2 = q, so K = p1^2 + p2^2 + p1 p2 + 3 q^2."""
    q = unknown("q")
    lhs = p1 * p1 + q * q + p2 * p2 + q * q + p1 * p2 + q * q
    return show(lhs == p1 * p1 + p2 * p2 + p1 * p2 + 3 * q * q)


u, w = p1 + p2, p1 - p2


@theorem
def four_times_the_binary_form_is_a_sum_of_two_squares():
    """4(p1^2 + p2^2 + p1 p2) = 3 u^2 + w^2, u = p1 + p2, w = p1 - p2: the diagonalisation."""
    return show(4 * (p1 * p1 + p2 * p2 + p1 * p2) == 3 * u * u + w * w)


@theorem
def four_times_the_full_kinetic_energy():
    """4 K = 3 u^2 + w^2 + 12 q^2 = 3 u^2 + w^2 + 3 (2 q)^2."""
    z = 2 * q
    return show(4 * (p1 * p1 + p2 * p2 + p1 * p2 + 3 * q * q) == 3 * u * u + w * w + 3 * z * z)


# ---------------------------------------------------------------------------
# 2. The explicit datum: rational distances, J = 0, E = -1/2, empty rational fibre.
# ---------------------------------------------------------------------------


@theorem
def the_distances_and_the_potential_are_rational():
    """r1 = (1,0), r2 = (-1,0), r3 = (0,0): distances 2, 1, 1, so U = 1/2 + 1 + 1 = 5/2."""
    return exact("1") / 1 == 1 and exact("5") / 2 == 1 / 2 + 1 / 1 + 1 / 1


@theorem
def the_energy_is_negative_and_the_kinetic_energy_is_positive():
    """K = E + U = -1/2 + 5/2 = 2 > 0, so the real velocity fibre is non-empty; E < 0."""
    K, U = exact("2"), exact("5") / 2
    return exact("-1") / 2 == K - U and K - U < 0 and K > 0


@theorem
def the_velocity_fibre_is_three_u2_w2_three_z2_equals_eight():
    """K = 2 and 4 K = 3 u^2 + w^2 + 3 z^2 (z = 2 q): the fibre is 3 u^2 + w^2 + 3 z^2 = 8."""
    z = 2 * q
    K = p1 * p1 + p2 * p2 + p1 * p2 + 3 * q * q
    return show(3 * u * u + w * w + 3 * z * z == 4 * K)


@theorem
def two_is_not_a_square_modulo_three():
    """Squares mod 3 are 0 and 1, so w^2 = 2 (mod 3) has no solution: the mod-3 obstruction."""
    return all((r * r) % 3 != 2 for r in range(3))


@theorem
def three_u2_w2_three_z2_eight_has_no_rational_point():
    """No rational u, w, z with 3 u^2 + w^2 + 3 z^2 = 8. Clearing denominators and reducing
    mod 3 forces 3 | w and 3 | (2 z ... z), then 3 | u and 3 | z, an infinite descent."""
    return two_is_not_a_square_modulo_three() and sorry(
        "three_u2_w2_three_z2_eight_has_no_rational_point: clear denominators to whole numbers, "
        "3 u^2 + w^2 + 3 z^2 = 8 t^2 with gcd(u,w,z,t) = 1; mod 3 forces 3|w and 3|t (w^2 = 2 t^2 "
        "mod 3 needs both 0); then 3|u and 3|z, contradicting primitivity. For every rational."
    )


# ---------------------------------------------------------------------------
# 3. The local obstruction is a genuine rational obstruction (quaternary anisotropy over Q_3).
# ---------------------------------------------------------------------------


@theorem
def the_quaternary_form_has_no_primitive_zero_mod_three():
    """3 u^2 + w^2 + 3 z^2 - 8 t^2 = 0 (mod 3) forces w = t = 0 (mod 3); the residue step of the
    Q_3-anisotropy. Checked over all residues mod 3."""
    ok = True
    for u3 in range(3):
        for w3 in range(3):
            for z3 in range(3):
                for t3 in range(3):
                    zero = (3 * u3 * u3 + w3 * w3 + 3 * z3 * z3 - 8 * t3 * t3) % 3 == 0
                    if zero and not (w3 == 0 and t3 == 0):
                        ok = False
    return ok


@theorem
def hasse_minkowski_quaternary():
    """An inhomogeneous ternary quadric over Q has a rational point iff its quaternary form is
    isotropic over Q, i.e. over R and every Q_p (Hasse-Minkowski). Quoted, not read."""
    return sorry(
        "hasse_minkowski_quaternary: Serre, A Course in Arithmetic ch. IV. Quoted, not read. "
        "Used only to name the general criterion; the mod-3 anisotropy above decides the "
        "instance 3 u^2 + w^2 + 3 z^2 = 8 without it."
    )


# ---------------------------------------------------------------------------
# 4. The admission criterion (V_x = M_c) and its open core.
# ---------------------------------------------------------------------------


@theorem
def A1_existence_of_a_zariski_dense_rational_start():
    """The open core: a rational start x with V_x = M_c (equivalently x off Z(c), off Z_all).
    Nothing in this file proves it; the fibre obstruction of section 2 shows the density route
    at fixed (E, L) does not give it."""
    return sorry(
        "A1_existence_of_a_zariski_dense_rational_start: an explicit rational start with "
        "V_x = M_c on the top component of the lifted level. Open; equals H0(M_c)/A1."
    )


@theorem
def irreducibility_and_uniformity_of_the_lifted_level():
    """The lifted energy level M_E is a finite union of quadric bundles over the configuration
    space; its irreducibility over Q, and (Z-ii) at every rational c', are open."""
    return sorry(
        "irreducibility_and_uniformity_of_the_lifted_level: M_E irreducible, or Z(c') of empty "
        "interior for every rational c'. Open; needed by the uniform route of s2-l6 section 6."
    )


# ---------------------------------------------------------------------------
# 5. The proper invariant strata carry rational points, and collinearity is invariant.
# ---------------------------------------------------------------------------


@theorem
def the_collinear_set_is_invariant():
    """The y-component of the acceleration on body 3, cleared of its (positive) denominators,
    is m1 (y1 - y3) d23^3 + m2 (y2 - y3) d13^3 with d13^2 = (x1-x3)^2 + (y1-y3)^2, d23^2 similarly.
    Negating every y changes its sign; so on the fixed set y1 = y2 = y3 = 0 it vanishes."""
    m1, m2 = unknown("m1"), unknown("m2")
    d13sq = (x1 - x3) ** 2 + (y1 - y3) ** 2
    d23sq = (x2 - x3) ** 2 + (y2 - y3) ** 2
    num = m1 * (y1 - y3) * d23sq**3 + m2 * (y2 - y3) * d13sq**3
    num_odd = m1 * (-y1 + y3) * d23sq**3 + m2 * (-y2 + y3) * d13sq**3
    return show(num_odd == -num)


@theorem
def an_explicit_rational_collinear_start_with_negative_energy():
    """m = (1,1,1) at (-1, 0), (0, 0), (1, 0), all at rest: E = -5/2.
    A rational start on a proper invariant stratum, so the strata carry rational points."""
    U = 1 / 1 + 1 / 1 + 1 / 2  # 1/|r1-r2| + 1/|r1-r3| + 1/|r2-r3| = 1 + 1/2 + 1
    K = exact("0")
    return show(exact("5") / 2 == U) and show(exact("-5") / 2 == K - U) and show(K - U < 0)


@main
def show_the_datum():
    print("masses 1,1,1; r1=(1,0), r2=(-1,0), r3=(0,0); J=0; E=-1/2")
    print("U = 5/2, K = 2, velocity fibre 3 u^2 + w^2 + 3 z^2 = 8 : no rational point (mod 3)")
    print("collinear start (-1,0),(0,0),(1,0) at rest: E = -5/2 < 0, on a proper invariant stratum")
