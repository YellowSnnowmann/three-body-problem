"""Leaf r2-g9-t3-bounded-certificate-boundary: what finite certificates can say about the
bounded set B, at its interior and at its boundary.

Joins by reading (no program checks them). The .md lists them with the sources:
  J1. The three-body field restricted to the Euler subspace W (body 2 at the origin, body 1 at
      minus body 3, same for velocities) is the reduced field used below. The program checks the
      acceleration algebra (`the_full_field_on_W_is_the_reduced_field`). That W is invariant under
      the full field is the central symmetry of equal masses, by hand.
  J2. Every structural statement (Baire, Liouville, Zariski hull, real algebraic separation,
      the rotation model) is a hand proof in the .md and a named sorry here.
  J3. No source was read. Textbook facts are named in the .md as not read.
A float run is not used. Everything below is a proof by the chemlean prover, or a sorry.
"""

from fractions import Fraction as Rat

from chemlean import *

# --- Part 1. The Euler orbit: a rational start with a finite algebraic certificate -----------
#
# Equal masses 1, G = 1. Body 3 at (a, b), velocity (c, d). Body 2 at the origin at rest, body 1
# at (-a, -b) with velocity (-c, -d). s = 1 / |q3|. The start of the m0 leaf at scale t = 1:
# a = 5, b = 0, c = 0, d = 1/10 * 5 = 1/2. (Check: omega = 1/10, speed = omega * 5 = 1/2.)

a, b, c, d, s = [unknown(n) for n in ("a", "b", "c", "d", "s")]

# the reduced field on W (derived in `the_full_field_on_W_is_the_reduced_field`)
rates = {
    "a": c,
    "b": d,
    "c": -Rat(5, 4) * a * s**3,
    "d": -Rat(5, 4) * b * s**3,
    "s": -(s**3) * (a * c + b * d),
}

# the four defining polynomials of the orbit curve V0
g1 = c + b / 10
g2 = d - a / 10
g3 = a**2 + b**2 - 25
g4 = s - Rat(1, 5)


def lie(pairs):
    return sum(p * r for p, r in pairs)


k1 = s**2 + s / 5 + Rat(1, 25)  # s^3 - 1/125 = (s - 1/5) * k1


@theorem
def the_full_field_on_W_is_the_reduced_field():
    """Body 3 feels body 2 at the origin (gap |q3|, s23 = s) and body 1 at -q3 (gap 2|q3|, s13 = s / 2).
    Its acceleration is -(a, b) s^3 - 2 (a, b) (s/2)^3 = -(5/4) (a, b) s^3. Same for the
    first component. This is the algebra only. Invariance of W under the full field is hand join J1."""
    s13 = s / 2
    ax = -a * s**3 + (-2 * a) * s13**3
    ay = -b * s**3 + (-2 * b) * s13**3
    return show(ax == -Rat(5, 4) * a * s**3) and show(ay == -Rat(5, 4) * b * s**3)


@theorem
def the_ideal_of_the_orbit_is_closed_under_the_field():
    """Darboux identities: the Lie derivative of each of g1..g4 is a combination of g1..g4.
    So the real algebraic curve V0 = {g1 = g2 = g3 = g4 = 0} is flow invariant (by the .md,
    section 6, Proposition 3 reasoning, which uses analyticity)."""
    L1 = lie([(1, rates["c"]), (Rat(1, 10), rates["b"])])
    L2 = lie([(1, rates["d"]), (-Rat(1, 10), rates["a"])])
    L3 = lie([(2 * a, rates["a"]), (2 * b, rates["b"])])
    L4 = lie([(1, rates["s"])])
    ok1 = show(L1 == g2 / 10 - Rat(5, 4) * a * k1 * g4)
    ok2 = show(L2 == -g1 / 10 - Rat(5, 4) * b * k1 * g4)
    ok3 = show(L3 == 2 * a * g1 + 2 * b * g2)
    ok4 = show(L4 == -(s**3) * (a * g1 + b * g2))
    return ok1 and ok2 and ok3 and ok4


@theorem
def on_the_orbit_curve_the_gaps_are_5_5_10_and_the_energy_is_minus_one_quarter():
    """On V0 the gaps are |q3| = 5 (to body 2), 5 (body 2 to body 1), 10 (body 1 to body 3).
    The squared gap of the pair (1,3) is 4 (a^2 + b^2) = 100. The energy
    (c^2 + d^2) - (2 s + s/2) = 1/4 - 1/2 = -1/4, using c^2 + d^2 = (a^2+b^2)/100."""
    with given(
        g1 == 0, g2 == 0, g3 == 0, g4 == 0,
        example=[a == 5, b == 0, c == 0, d == Rat(1, 2), s == Rat(1, 5)],
    ):
        gap13 = show(4 * (a**2 + b**2) == 100)
        kinetic = show(c**2 + d**2 == Rat(1, 4))
        energy = show((c**2 + d**2) - (2 * s + s / 2) == -Rat(1, 4))
        return gap13 and kinetic and energy


@theorem
def the_euler_start_lies_on_the_orbit_curve():
    """The rational start (a, b, c, d, s) = (5, 0, 0, 1/2, 1/5) makes g1, g2, g3, g4 vanish."""
    A, B, C, D, S = Rat(5), Rat(0), Rat(0), Rat(1, 2), Rat(1, 5)
    return (
        C + B / 10 == 0
        and D - A / 10 == 0
        and A**2 + B**2 - 25 == 0
        and S - Rat(1, 5) == 0
        and S**2 * (A**2 + B**2) == 1
    )


# --- Part 2. The rotation model: why a closed graph of boxes can miss interior points ---------
#
# Model M1: x' = -(1 + x^2 + y^2) y, y' = (1 + x^2 + y^2) x. Every orbit is a circle of radius r
# turned at the angular speed 1 + r^2. Every start is bounded, so B is the whole plane.
# A first integral r^2 is polynomial, so the barrier format (Theorem 3 of t2) certifies every
# start. A closed graph of boxes does not (single time case, proved in the .md section 7).

x, y = unknown("x"), unknown("y")
rho_m = 1 + x**2 + y**2
model_rates = {"x": -rho_m * y, "y": rho_m * x}


@theorem
def the_model_has_the_polynomial_first_integral_r_squared():
    """d/dt (x^2 + y^2) = 2 x x' + 2 y y' = 0 identically. The barrier format accepts every start."""
    return show(lie([(2 * x, model_rates["x"]), (2 * y, model_rates["y"])]) == 0)


@theorem
def the_turn_angle_per_unit_time_is_strictly_increasing_in_the_radius():
    """theta(r) = (1 + r^2) tau is strictly increasing for r > 0, tau > 0. So on any interval of
    radii it takes uncountably many values, which the single time argument in the .md needs."""
    r1, r2, tau = unknown("r1"), unknown("r2"), unknown("tau")
    with given(r1 > 0, r2 > r1, tau > 0):
        return show((1 + r2**2) * tau > (1 + r1**2) * tau)


# --- Named steps not shown ---------------------------------------------------------------


@theorem
def a_bounded_open_set_has_a_dense_open_part_with_a_uniform_bound():
    """Proposition 1 of the .md: if U is open in B then, for some n, the set of points of U with a
    neighbourhood on which diameter <= n and gaps >= d hold for all t >= 0 is open and dense in U.
    Proof by Baire. A strict margin delta > 0 is NOT obtained (open, K3 in the .md)."""
    return sorry(
        "hand proof in the .md (Baire category on the closed sets F_n). Needs: the flow is "
        "continuous on the no hit region, and 'hit' means a gap <= d (read from general_theorem.chem.py)"
    )


@theorem
def a_robust_certificate_gives_a_compact_invariant_set_with_interior():
    """Proposition 2: a closed graph or vector barrier that accepts x with x inside the trapping set
    gives a compact set S with Phi_t(S) = S for all t, x in the interior of S, S in B."""
    return sorry(
        "hand proof in the .md using Liouville's theorem (flow preserves Lebesgue measure on phase "
        "space) and the cl(int(K)) trick. Liouville is textbook, not read"
    )


@theorem
def the_zariski_hull_of_an_orbit_is_the_smallest_invariant_variety():
    """Proposition 3: V_x = V(I_x), I_x = {f : f(Phi_t x) = 0 for all t}, is flow invariant, contains
    the orbit, and lies in every invariant real algebraic variety through x."""
    return sorry(
        "hand proof in the .md: L I_x is inside I_x, so all time derivatives of f(Phi_t y) vanish at 0 "
        "for y in V(I_x), and the flow is analytic. Needs analyticity of the flow of a polynomial field"
    )


@theorem
def a_barrier_with_a_bounded_region_needs_a_darboux_polynomial():
    """Corollary 4: if the vector barrier of Theorem 3 of t2 traps a compact set with interior, then
    some irreducible polynomial h with a real hypersurface piece in the boundary of the set satisfies
    L h = kappa h."""
    return sorry(
        "hand proof in the .md: separation (a closed set that separates an n manifold has "
        "dimension >= n - 1), semialgebraic dimension, and the real Nullstellensatz for an irreducible "
        "polynomial with a smooth real point. Quoted, not read: Hurewicz and Wallman; Bochnak, Coste, Roy"
    )


@theorem
def a_closed_graph_with_many_return_times_cannot_trap_in_the_rotation_model():
    """The multi time version of section 7 of the .md. The single time version is proved there."""
    return sorry(
        "hand sketch: at the radius of a farthest vertex the residual turn is of order epsilon and "
        "drifts in one direction at every step, while the arcs have a fixed size. Not written out"
    )


@theorem
def the_locally_uniform_bound_holds_at_every_interior_point():
    """Open. The set N = int B minus int B^u is closed and nowhere dense (Proposition 1). Whether it
    is empty for the three-body flow is not decided here."""
    return sorry(
        "open: no argument excludes a start whose neighbours are all bounded but not boundedly so"
    )


@theorem
def no_rational_start_in_the_boundary_with_a_zariski_dense_orbit():
    """Open, and decides T3 for B against the formats of Theorem 5 of t2: is there a rational x in B
    outside the interior of B, relative to the hull V_x? Not decided here."""
    return sorry(
        "open: needs a rational point on a stable manifold of a hyperbolic set whose orbit is Zariski "
        "dense, or a proof that none exists. Rational points are countable and dense, so null "
        "arguments say nothing (see r7)"
    )
