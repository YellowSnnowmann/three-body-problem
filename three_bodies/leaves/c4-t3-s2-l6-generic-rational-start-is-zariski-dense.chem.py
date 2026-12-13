"""Leaf c4-t3-s2-l6: a generic rational start has a Zariski-dense orbit. Serves core problem c4-t3, S2.

The hand proof is in `c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md`. This program
checks the small exact facts the hand proof leans on. It does not run the three-body flow, and it
does not prove l1 to l3 (those leaves are assumed, as hypothesis A1 of the .md).

Shown by program (exact, no float):

1. (Part D of the thin-sets leaf, used for density of rational points) The stereographic map
   (a, b) -> (2a, 2b, a^2 + b^2 - 1) / (a^2 + b^2 + 1) lands on the unit sphere: an exact identity.
2. (Why a fibre-wise argument is not enough, section 5 of the .md) The ternary equation
   x^2 + y^2 + z^2 = 7 w^2 has no solution in integers with (x, y, z, w) not all even. Checked by
   exhausting residues mod 8. By scaling, it has no rational solution with w != 0. So "a quadric
   with fixed rational data has a rational point" is false for three variables. It is true for
   six variables (Hasse-Minkowski), which is why the energy level is fine and a level with the
   angular momentum fixed needs more.
3. (Section 3, the Q-structure of V_x) Lie derivatives of a polynomial along a rational field,
   evaluated at a rational point, are rational. Checked exactly on one instance (the planar
   Kepler-like field), as an instance of the Q-linearity used there; the general statement is by
   hand.

What is joined by hand, by reading (no program checks these):

- J1. Orbit ideal of a rational start is generated over Q (section 3): analyticity in t, and
  Q-linearity of P -> (D^k P)(x).
- J2. A proper real algebraic subset of an irreducible real variety has empty interior in the
  regular locus (section 4).
- J3. Density of rational-distance rational starts on the energy level: parts D.2 to D.4 of
  `r2-g9-t3-rational-points-on-thin-sets.md`, with Hasse-Minkowski (quoted, not read).
- J4. Submersion step for the uniform version (section 6).

Named sorries: `hyp_A1_off_Z_means_dense_orbit` (the output of l1 to l3, taken as given),
`density_with_fixed_angular_momentum`, `density_in_the_planar_problem`.
"""

from chemlean import *

# --- 1. Stereographic parametrisation of the sphere. ---

a, b = unknown("a"), unknown("b")


@theorem
def stereographic_point_is_on_the_unit_sphere():
    """(2a)^2 + (2b)^2 + (a^2+b^2-1)^2 = (a^2+b^2+1)^2. Rational (a, b) give rational points."""
    return show(
        (2 * a) ** 2 + (2 * b) ** 2 + (a * a + b * b - 1) ** 2 == (a * a + b * b + 1) ** 2
    )


# --- 2. Three squares: a quadric with a rational point can still miss a given rational datum. ---


@theorem
def three_squares_equal_seven_w_squared_has_no_primitive_solution_mod_8():
    """x^2+y^2+z^2 = 7 w^2 mod 8 has no solution with x, y, z, w not all even."""
    for x in range(8):
        for y in range(8):
            for z in range(8):
                for w in range(8):
                    if x % 2 == 0 and y % 2 == 0 and z % 2 == 0 and w % 2 == 0:
                        continue
                    if (x * x + y * y + z * z - 7 * w * w) % 8 == 0:
                        return False
    return True


@theorem
def so_seven_is_not_a_sum_of_three_rational_squares():
    """A rational solution of x^2+y^2+z^2 = 7 clears denominators to x^2+y^2+z^2 = 7 w^2, w != 0.
    Divide by the common factor of 2 to make (x, y, z, w) not all even. The residue check above
    then says no solution exists."""
    return three_squares_equal_seven_w_squared_has_no_primitive_solution_mod_8()


# --- 3. Lie derivatives at a rational point are rational (one instance). ---

xs, ys = unknown("xs"), unknown("ys")


@theorem
def lie_derivative_of_the_energy_like_polynomial_along_the_rotation_field_is_zero():
    """D = ys d/dxs - xs d/dys. For P = xs^2 + ys^2: D P = 2 xs ys - 2 ys xs = 0.
    So the circle xs^2 + ys^2 = c is an invariant variety, defined over Q when c is rational:
    an instance of a Q-defined invariant Zariski-closed set Z, the kind l1 to l3 are to produce."""
    return show(ys * (2 * xs) + (-xs) * (2 * ys) == 0)


@theorem
def iterated_lie_derivatives_at_a_rational_point_are_rational():
    """Computes D^k(xs) for D = ys d/dxs - xs d/dys exactly, as polynomials with Fraction
    coefficients (k = 0..5), and evaluates them at the rational point (3/5, 4/5). Each value is a
    Fraction, and the values are xs, ys, -xs, -ys, xs, ys there. One instance of the Q-linearity
    that the hand proof of Theorem 2 uses; it is not the general step."""
    from fractions import Fraction

    def lie(poly):
        out = {}
        for (i, j), c in poly.items():
            if i:  # ys * d/dxs
                out[(i - 1, j + 1)] = out.get((i - 1, j + 1), Fraction(0)) + c * i
            if j:  # - xs * d/dys
                out[(i + 1, j - 1)] = out.get((i + 1, j - 1), Fraction(0)) - c * j
        return {k: v for k, v in out.items() if v != 0}

    def at(poly, x0, y0):
        return sum((c * x0**i * y0**j for (i, j), c in poly.items()), Fraction(0))

    x0, y0 = Fraction(3, 5), Fraction(4, 5)
    poly = {(1, 0): Fraction(1)}
    vals = []
    for _ in range(6):
        vals.append(at(poly, x0, y0))
        poly = lie(poly)
    return vals == [x0, y0, -x0, -y0, x0, y0] and all(isinstance(v, Fraction) for v in vals)


# --- 4. The hypotheses and the open pieces. ---


@theorem
def hyp_A1_off_Z_means_dense_orbit():
    """The output of l1 to l3: a Q-defined, invariant, proper Zariski-closed Z(c) in M_c with
    V_x = M_c for every x off Z(c). Not proved here. Assumed, as the task says."""
    return sorry(
        "hyp_A1: l1 (no rational first integral of the lifted D-variety, Bruns/Julliard-Tosel), l2 "
        "(finiteness of invariant hypersurfaces, Jouanolou-Hrushovski), l3 (rank loci S(D,j)) give "
        "a finite explicit Q-defined invariant closed Z(c), proper in M_c, with V_x = M_c off Z(c)."
    )


@theorem
def density_with_fixed_angular_momentum():
    """Rational points are dense on M_c when c contains the angular momentum L as well as E."""
    return sorry(
        "density_with_fixed_angular_momentum: for fixed rational q the velocities form a ternary "
        "quadric (3 linear conditions from L, one quadratic from E), which can lack rational "
        "points (see the three-squares check). Density needs a dense set of rational-distance q "
        "with a locally solvable ternary quadric at every prime. Not shown."
    )


@theorem
def density_in_the_planar_problem():
    """Rational-distance rational starts dense on the planar energy level."""
    return sorry(
        "density_in_the_planar_problem: only four velocity variables; Hasse-Minkowski gives no "
        "automatic local solvability at 2 or at primes dividing the data. Not claimed in "
        "r2-g9-t3-rational-points-on-thin-sets part D.4, and not claimed here."
    )
