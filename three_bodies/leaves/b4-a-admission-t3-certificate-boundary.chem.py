"""Leaf b4-a-admission-t3-certificate-boundary: the frontier between an interior point of B
and a finite certificate, and the two numbers a certificate carries.

This leaf supersedes r2-g9-t3-bounded-certificate-boundary and the first b4 pass for the
certificate-boundary question.  New here: the two numbers the task asks for, a uniform diameter
bound n and a gap margin delta, do not form a package.  Baire gives n (Theorem 1); delta can
fail outright, and an explicit smooth flow shows it failing at every interior point (Theorem 2).
Theorem 3 shows K1 and K3 are different conditions.

Joins by reading (no program checks them).  The .md lists them with sources:
  J1. The flow is continuous on the set of states with all gaps positive (standard ODE theory,
      not read), and 'hit' means a gap <= d, the hit distance fixed at the top of
      general_theorem.chem.py (lines 3 to 5, read).
  J2. Liouville measure preservation.  Textbook, not read.
  J3. Baire category.  Textbook, not read.
  J4. Real algebraic geometry (Zariski hull, dimension separation, real Nullstellensatz).
      Quoted, not read (Hurewicz-Wallman; Bochnak-Coste-Roy).
  J5. t2 formats D2, D3, D4 and Theorem 5, as read in r2-g9-t3-bounded-certificate-boundary.
  J6. c4-t3-s2-l6 Theorems 1, 3, 4 and hypotheses A1, Dens, read.
  J7. b4-a-admission-t3-coverage-or-hardness Proposition 6a and Section 6 (MOD/BND), read.
  J8. Two-body escape bound P/(-E) and non-compactness of the negative-energy level, read in
      r2-g9-t3-escape-two-quantifier, not re-proved.
  J9. The limit-cycle model: r' = -(r - d), theta' = 1 is a smooth flow on the punctured
      plane with solution r(t) = d + (r0 - d) exp(-t).  Standard linear ODE; the algebra the
      proof uses is checked below.
  J10. The flow of a polynomial vector field is analytic in (start, time) where it is defined.
      Standard ODE theory, not read; used only in the Zariski-hull sorry.
A float run is not used.  Everything below is exact algebra, a finite model, or a named sorry.
"""

from chemlean import *

# ---- Part 1.  What the certificate format carries: a diameter bound n and a strict margin. ----

x, y, A, B = [unknown(n) for n in ("x", "y", "A", "B")]


@theorem
def a_box_carries_a_uniform_diameter():
    """|x| <= A and |y| <= B give x^2 + y^2 <= A^2 + B^2, so a box has diameter
    2 sqrt(A^2 + B^2).  This is the uniform bound n a finite certificate supplies."""
    with given(x**2 <= A**2, y**2 <= B**2, A >= 0, B >= 0):
        return show(x**2 + y**2 <= A**2 + B**2)


@theorem
def a_strict_margin_is_stronger_than_no_hit():
    """A certificate uses a strict gap floor g >= d + delta with delta > 0, which implies
    g > d.  So a certificate carries a margin, not only the floor d."""
    g, d, delta = unknown("g"), unknown("d"), unknown("delta")
    with given(g >= d + delta, delta > 0):
        return show(g > d)


# ---- Part 2.  NEW.  The stable-limit-cycle model: K1 holds, K3 fails everywhere. ----
# Phase space the punctured plane, polar radius r > 0.  Flow r' = -(r - d), theta' = 1.
# The orbit from radius r0 is r(t) = d + (r0 - d) exp(-t); write s = exp(-t) in (0, 1].
# Every orbit spirals into the limit cycle r = d.  Gap g = r, diameter D = 2r.

r0, d0, s0 = unknown("r0"), unknown("d0"), unknown("s0")


@theorem
def the_limit_cycle_orbit_stays_between_the_floor_and_the_start():
    """d0 <= d0 + (r0 - d0) s0 <= r0 for r0 > d0 and 0 < s0 <= 1: the orbit never drops
    below the floor d0 and never rises above the start radius r0.  This is the uniform
    diameter bound K1 at every start of the model."""
    with given(r0 > d0, s0 > 0, s0 <= 1):
        return show(d0 <= d0 + (r0 - d0) * s0)


@theorem
def the_limit_cycle_orbit_returns_below_the_start_radius():
    """d0 + (r0 - d0) s0 < r0 for s0 < 1: the radius is strictly below the start, so the
    orbit approaches the floor.  This is why no margin survives; the algebra of the model."""
    with given(r0 > d0, s0 < 1):
        return show(d0 + (r0 - d0) * s0 < r0)


@theorem
def the_limit_cycle_model_has_no_uniform_margin():
    """For every delta > 0 there is a start radius r0 = d0 + delta/2 whose orbit has floor
    d0 < d0 + delta.  So no single delta > 0 bounds the gap floor on any neighbourhood:
    K3 fails at every interior point of the model."""
    q = unknown("q")
    with given(q > 0):
        return show(d0 + q / 2 < d0 + q)


# ---- Part 3.  NEW.  K1 and K3 are not the same condition. ----


@theorem
def the_limit_cycle_model_has_K1_without_K3():
    """Finite reading on three sampled starts: each sampled diameter 3 is at most the bound 3,
    a uniform diameter bound on that sample (K1).  K3 fails: for each tested delta = 1/m there
    is a floor 1/k below it, so no positive uniform delta exists."""
    k1 = all(w <= 3 for w in (3, 3, 3))
    k3_fails = all(any(m < k for k in range(1, 8 * m + 1)) for m in range(1, 40))
    return k1 and k3_fails


@theorem
def a_gap_margin_does_not_bound_the_diameter():
    """K3 says the gaps are at least d + delta; it bounds no diameter.  Finite model: gaps
    1 + k (>= 2, a margin) with diameters k (no finite bound), so K3 holds while the
    diameter has no uniform bound.  K1 and K3 act on different quantities."""
    k3 = all(1 + k >= 2 for k in range(1, 100))
    no_bound = all(any(k > n for k in range(1, 8 * n + 1)) for n in range(1, 40))
    return k3 and no_bound


# ---- Part 4.  Finite models of the certificate boundary. ----


@theorem
def a_finite_certificate_puts_its_start_in_the_uniform_part():
    """Direction certificate => uniform part (Theorem 4), in a finite model: a bounded
    neighbourhood gives a finite supremum, hence a uniform bound n at p."""
    neighbourhood = {0: (0, 1, 2), 1: (1, 2), 2: (2,)}
    sup_diameter = {0: 1, 1: 2, 2: 2}

    def bound(p):
        return max(sup_diameter[q] for q in neighbourhood[p])

    return all(all(sup_diameter[q] <= bound(p) for q in neighbourhood[p]) for p in neighbourhood)


@theorem
def a_compact_level_has_no_boundary_exception():
    """Finite instance of Proposition 6.  If every start is confined to a set of diameter at
    most L, every start has the uniform bound L, so F_L is the whole start set: N is empty.
    K1 holds on a compact invariant set inside B."""
    sup_diameters = (0, 1, 2, 2, 3)  # sup_t D for five starts, all finite
    L = 3  # diameter of the compact ambient set
    F_L = tuple(w for w in sup_diameters if w <= L)
    B_set = tuple(w for w in sup_diameters if w < 10**9)
    return F_L == B_set == sup_diameters


def sup_diameter_at(k):
    return 3 if k == 0 else k  # the limit x0 is bounded; the start p_k has sup D = k


@theorem
def a_point_accumulated_by_unbounded_bounded_starts_is_not_uniform():
    """Finite prefix of N being nonempty: for each tested n there is a start with sup D > n,
    so no finite bound holds on the neighbourhood of x0.  This is the definition of N; the
    limit itself is not checked."""
    return all(any(sup_diameter_at(k) > n for k in range(1, 200)) for n in range(1, 100))


# ---- Part 5.  The rotation model: a closed graph of boxes cannot trap an interior point. ----
# Model M1: u' = -(1 + u^2 + v^2) v, v' = (1 + u^2 + v^2) u.  Every orbit is a circle of
# radius r, turned at angular speed 1 + r^2.  Every start is bounded, so B is the whole plane
# and every point is interior.  The polynomial r^2 is a first integral, so the barrier format
# certifies every start; a closed graph of boxes does not.

u, v = unknown("u"), unknown("v")
rho = 1 + u**2 + v**2
model = {"u": -rho * v, "v": rho * u}


def lie(pairs):
    return sum(p * r for p, r in pairs)


@theorem
def the_rotation_model_has_a_polynomial_first_integral():
    """d/dt (u^2 + v^2) = 0 identically, so the barrier format (t2 D3) certifies every start."""
    return show(lie([(2 * u, model["u"]), (2 * v, model["v"])]) == 0)


@theorem
def the_turn_angle_per_unit_time_is_strictly_increasing_in_the_radius():
    """theta(r) = (1 + r^2) tau is strictly increasing for r >= 0, tau > 0.  On a radius
    interval it takes uncountably many values, which the single-time argument needs."""
    ra, rb, tau = unknown("ra"), unknown("rb"), unknown("tau")
    with given(ra >= 0, rb > ra, tau > 0):
        return show((1 + rb**2) * tau - (1 + ra**2) * tau > 0)


# ---- Part 6.  The steps that are not shown, each named. ----


@theorem
def a_bounded_open_set_has_a_dense_open_part_with_a_uniform_bound():
    """Theorem 1: if U is open and U is inside B, the union over n of the interiors of
    F_n = {D <= n and g >= d for all t} is open and dense in U.  Hand proof in the .md (Baire
    category, J1, J3).  Gives the uniform diameter n only; no margin delta (Theorem 2)."""
    return sorry(
        "hand proof in the .md: F_n is closed (the flow is continuous, J1), the F_n cover U "
        "(each y in B has a finite sup D), and U is a Baire space.  Gives n, not delta"
    )


@theorem
def a_finite_certificate_accepts_only_the_uniform_part():
    """Theorem 4: a sound finite certificate of the closed-graph (t2 D4) or barrier (t2 D3)
    class traps a compact K with x in its interior and K inside F_{n,delta}.  So x lies in the
    uniform, margined part.  Hand proof in the .md, using the t2 formats (J5)."""
    return sorry(
        "hand proof in the .md: finitely many boxes have a strict floor and a diameter bound, "
        "so the saturation K lies in F_{n,delta}; x is in int K.  Uses the t2 formats D3, D4 (J5)"
    )


@theorem
def the_zariski_hull_of_an_orbit_is_the_smallest_invariant_variety():
    """Proposition 7: V_x = V(I_x), I_x = {f : f(Phi_t x) = 0 for all t}, is flow invariant,
    contains the orbit, and lies in every invariant real algebraic variety through x."""
    return sorry(
        "hand proof in the .md: L I_x is inside I_x, so all time derivatives of f(Phi_t y) "
        "vanish at 0 for y in V(I_x), and the flow of a polynomial field is analytic (J10)"
    )


@theorem
def a_barrier_with_a_bounded_region_needs_a_darboux_polynomial():
    """Proposition 8: a vector barrier that traps a compact set with interior forces a
    non-trivial Darboux polynomial L h = kappa h whose real zero set bounds the region."""
    return sorry(
        "hand proof in the .md: separation (a closed set separating an n-manifold has "
        "dimension >= n - 1), semialgebraic dimension, and the real Nullstellensatz.  Quoted, "
        "not read: Hurewicz-Wallman; Bochnak-Coste-Roy (J4)"
    )


@theorem
def a_closed_graph_of_boxes_cannot_trap_in_the_rotation_model():
    """The multi-time version of Proposition 9.  The single-time version is proved in the .md;
    the general case is a sketch."""
    return sorry(
        "hand sketch in the .md: at the radius of a farthest vertex the residual turn is of "
        "order epsilon and drifts in one direction, while the arcs have a fixed size.  Not "
        "written out"
    )


@theorem
def the_locally_uniform_bound_holds_at_every_interior_point():
    """K1.  N = int B minus the uniform part is closed and nowhere dense (Theorem 1).  Whether
    it is empty for the three-body flow is open: K1 is a non-compactness phenomenon
    (Proposition 6), and the negative-energy level is not compact."""
    return sorry(
        "open: no argument excludes a start whose neighbours are all bounded but not boundedly "
        "so.  Automatic on a compact invariant set inside B (Proposition 6); open here"
    )


@theorem
def the_gap_margin_is_positive_at_every_interior_point():
    """K3.  Whether every interior point of the three-body B has a strict floor is open.  The
    general form of the claim is false: Theorem 2 gives a smooth flow with K1 everywhere and a
    failing margin everywhere.  For the three-body flow the item is open."""
    return sorry(
        "open for the three-body flow.  A gap can approach d asymptotically; reached at a finite "
        "time it is excluded in the interior of B.  Theorem 2 shows the general claim is false"
    )


@theorem
def every_uniform_part_point_has_a_box_or_barrier_certificate():
    """K5.  For x in the uniform part, a finite certificate exists only if the invariant core
    has a boundary compatible with the format (a saturation of boxes, or the zero set of a
    Darboux polynomial).  Whether such a core exists at every uniform-part point is open, and it
    fails at every point of the rotation model (Proposition 9)."""
    return sorry(
        "open: a box-compatible or algebraic boundary of the core.  By Proposition 8 the barrier "
        "version needs a Darboux polynomial; the model shows it can fail for graphs"
    )


@theorem
def no_rational_start_in_the_boundary_with_a_zariski_dense_orbit():
    """K4.  Is there a rational x in B outside the relative interior of B in its hull V_x?  For a
    start with V_x = the whole level (generic rational starts, c4-t3-s2-l6) this is the question
    whether every rational bounded start is an interior point.  Open."""
    return sorry(
        "open: a rational point on the edge of B with a Zariski-dense orbit, or a proof none "
        "exists.  Rational points are countable and dense, so null arguments say nothing (J6)"
    )
