"""Exact checks for b4-p-parabolic-b3-robustness-barrier, second pass. Read the .md first.

Covers residuals p-parabolic-r73 (a robust sound verifier accepts no start of P), r85
(continuous dependence, empty interior, sign dichotomy), r86 (H16(a+) strict slack,
continuous dependence, enclosure convergence) and r91 (the both-signs witness was not
produced).

The theorem this file supports is **Theorem R**: no robust sound verifier accepts a start
of P. The second pass sharpens it to its exact content. Writing `IntQ(P)` for the
*rational-interior* points of P (those `x` in P with a ball `U` and `U meet Q` contained in
P), Theorem R is *equivalent* to `IntQ(P) = {}` (Section 2 of the .md, over all verifiers).
So its whole content is a statement about the set P, not about verifiers: the only
dynamical input is

    (H-dense)   every start of P is a limit of positive-speed leavers,

which note 16 (H16), through the sign dichotomy, the section structure, the openness of the
leaver set and continuous dependence, supplies.

What is checked here, in exact arithmetic or by finite enumeration:

  1. The sign dichotomy at a section state: an outward push of the speed raises Delta by
     the push (Step 1), and a small push stays inside the section.
  2. Empty interior and a rational point other than the graph point, on a real-valued toy
     section (r85, and the density step).
  3. The exact finite equivalence of Section 2: over every P on a 9-point model space, a
     nonempty robust set that is sound for P exists iff a cell lies inside P. The model's
     points are clopen, so "a cell lies inside P" is the model of `IntQ(P) != {}`; this is
     Theorem R read as a statement about P.
  4. A concrete P with a cell inside, that admits a robust sound verifier (so Theorem R is
     *not* a formal consequence of robustness and soundness: it needs no cell inside P). And
     the one-point P, which admits none.
  5. The point verifier: sound for P and not robust, so soundness alone does not force
     emptiness.

Joins by reading, not checked here (all named in the .md, Section 0):

  - (J-Z) a start of P has a last outward crossing on Sigma, and a section state on Sigma
    parabolically escapes (conditional on note 16, a hand proof under review);
  - (CD) the finite-time flow depends continuously on the start, so a strict finite-time
    inequality holds on an open set of starts (textbook);
  - (LEAVE-open) a section state with Delta > 0 has an open neighbourhood of positive-speed
    leavers (FAST soundness, conditional on H16(a+), J1, J3);
  - (density) the rational starts are dense (a complete elementary proof, not a sorry).

No outside source was read. No float run. Every number is an exact Fraction.
"""

from fractions import Fraction as Frac

from chemlean import *


def must(claim: bool) -> bool:
    """`show` ignores a false bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ============================================================ 1. the sign dichotomy (Step 1)


@theorem
def an_outward_push_of_the_speed_raises_delta_by_the_push():
    """Step 1. At fixed section data d0, Delta = v - v*(d0). If y0 = (d0, v0) is on Sigma
    then v0 = v*(d0), so Delta(d0, v0 + w) = (v0 + w) - v0 = w for every w. With w > 0 the
    pushed section state has Delta > 0."""
    v0, w = unknown("v0"), unknown("w")
    with given(w > 0):
        return show((v0 + w) - v0 == w) and show((v0 + w) - v0 > 0, using=[w > 0])


@theorem
def a_small_push_stays_inside_the_section():
    """H16 (d): v0 > 0 and v0 < 3/sqrt(S) = vmax. For 0 < w < vmax - v0 the pushed speed
    v0 + w is still in (0, vmax). Concrete S = 4, so vmax = 3/2; take v0 = 1, w = 1/4."""
    S = Frac(4)
    vmax = 3 / sqrt(S)
    v0, w = Frac(1), Frac(1, 4)
    return must(vmax == Frac(3, 2) and v0 + w < vmax and v0 + w > 0)


# ============================================================ 2. empty interior and density


STAR = Frac(1, 3)  # the toy graph point v*(d0) on the section
GRID = [Frac(k, 96) for k in range(97)]
CELLS = [(Frac(a, 8), Frac(b, 8)) for a in range(8) for b in range(a + 1, 9)]


def delta(x):
    return x - STAR


def inside(x, cell):
    return cell[0] < x < cell[1]


@theorem
def the_graph_point_is_a_grid_point():
    """STAR = 1/3 = 32/96 is one of the grid points, so the toy section carries the graph
    point exactly."""
    return must(STAR == Frac(32, 96) and STAR in GRID)


@theorem
def every_cell_through_the_graph_point_has_both_signs():
    """r85. Every open cell containing STAR contains grid points with Delta < 0 and with
    Delta > 0. So Sigma = {STAR} has empty interior in the section, and every open
    neighbourhood of the graph point meets both sides of Sigma."""
    for c in CELLS:
        if inside(STAR, c):
            pts = [x for x in GRID if inside(x, c)]
            if not (any(delta(x) < 0 for x in pts) and any(delta(x) > 0 for x in pts)):
                return False
    return must(any(inside(STAR, c) for c in CELLS))


@theorem
def every_cell_through_the_graph_point_holds_a_rational_other_than_it():
    """(density). Every open cell containing STAR holds a grid point (a rational section
    state) other than STAR. So a ball through the graph point holds a rational start off
    Sigma. This is the toy form of `rational starts are dense`."""
    for c in CELLS:
        if inside(STAR, c):
            if not any(x != STAR for x in GRID if inside(x, c)):
                return False
    return True


# ============================================================ 3. the barrier as a statement about P


N = 9
POINTS = list(range(N))
STAR_I = 4  # the graph point in the finite model
CELLS_I = [(a, b) for a in range(N) for b in range(N) if b - a >= 3]


def cell_points(a, b):
    """The points strictly inside the cell (a, b): a clopen model of an open set."""
    return [i for i in POINTS if a < i < b]


def cells_through(i):
    return [(a, b) for (a, b) in CELLS_I if i in cell_points(a, b)]


def robust(acc):
    """A set of points is robust when each accepted point has a cell through it, all of
    whose points are accepted. The finite model of `a verifier that accepts a point accepts
    every start close enough to it`."""
    return all(any(set(cell_points(a, b)) <= acc for (a, b) in cells_through(i)) for i in acc)


def interior(P):
    """The points of P that a robust set can accept while staying inside P: those with a
    whole cell inside P."""
    return {i for i in P if any(set(cell_points(a, b)) <= P for (a, b) in cells_through(i))}


def subsets():
    return [{i for i in POINTS if mask >> i & 1} for mask in range(1 << N)]


@theorem
def the_barrier_holds_exactly_when_no_cell_lies_inside_P():
    """Theorem R, finite model, as an equivalence. Over every subset P of the 9-point
    space: a nonempty robust set that is sound for P exists iff a cell lies inside P (that
    is, `interior(P)` is nonempty). The points of the model are clopen, so "a cell lies
    inside P" is the model of `IntQ(P) != {}` of Theorem R0.
    Proof. (<=) if a cell lies in P, take its points as the accepting set; each has the cell
    through it, so it is robust, and it is sound and nonempty. (=>) if a robust set A is
    inside P and nonempty, some x in A has a cell through it inside A, hence inside P, so x
    is an interior point. So Theorem R (no such set) is exactly `no cell lies inside P`:
    the theorem is about P, not about verifiers."""
    for P in subsets():
        sound_and_robust_exists = any(robust(A) and A and A <= P for A in subsets())
        if sound_and_robust_exists != (interior(P) != set()):
            return False
    return True


@theorem
def a_P_with_a_cell_inside_admits_a_robust_sound_verifier():
    """The equivalence is not vacuous. Take P = {3,4,8}: the cell (2,5) has points {3,4}
    inside P, so interior(P) = {3,4}; the point 8 is on the rim and has no cell. Then
    A = {3,4} is nonempty, robust (the cell (2,5) carries both points) and sound for P, and
    it accepts the start 3 of P. So a robust sound verifier does exist whenever a cell lies
    inside P: Theorem R genuinely needs `no cell inside P`, i.e. `IntQ(P) = {}`
    ((H-dense))."""
    P = {3, 4, 8}
    A = {3, 4}
    return must(A and A <= P and robust(A) and interior(P) == A)


@theorem
def a_one_point_P_admits_no_robust_sound_verifier():
    """The case of the leaf: P = {STAR_I} has no interior, and the only subsets of it are
    {} and {STAR_I}; the first is empty and the second is not robust (no cell through
    STAR_I has all its points equal to STAR_I). So Theorem R holds here, and soundness
    alone does not exclude the point: robustness does."""
    P = {STAR_I}
    return must(interior(P) == set() and not robust(P) and P <= P)


@theorem
def a_robust_set_through_the_graph_point_has_an_off_graph_point():
    """Theorem R read the contrapositive way on the one-point P. Every robust set that
    contains the graph point contains an off-graph point, so it cannot be sound for P."""
    for A in subsets():
        if robust(A) and STAR_I in A:
            if not any(x != STAR_I for x in A):
                return False
    return True


@theorem
def the_point_verifier_is_sound_and_not_robust():
    """Proposition E, direction (<=). The point verifier `accept x iff x == STAR` is sound
    for P and halts on STAR, but no cell around STAR is inside its accepting set. So
    soundness alone does not force divergence on Z; robustness does (Theorem R)."""
    accepted = {x for x in GRID if x == STAR}
    sound = all(x == STAR for x in accepted)
    not_robust = all(
        any(y != STAR for y in GRID if inside(y, c)) for c in CELLS if inside(STAR, c)
    )
    return must(sound and accepted == {STAR} and not_robust)


# ============================================================ 4. the named steps (sorries)


@theorem
def a_start_of_P_has_a_last_outward_crossing_on_sigma():
    """(J-Z). A start of P has a last outward crossing of each large section S at a finite
    time, at a state on Sigma = {Delta = 0}; and a section state on Sigma is of kind P.
    Read from p1 and g5-p2 J2, conditional on H16 (note 16, a hand proof under review). Its
    own clause `Delta = 0` is justified by the two sides of the sign dichotomy: Delta > 0
    would be a positive-speed escape (contradicting R' -> 0), and Delta < 0 would turn and
    return to the section, so the crossing was not the last."""
    return sorry(
        "(J-Z) a start of kind P has a last outward crossing of a large section at a"
        " finite time, at a state on Sigma = {Delta = 0}; and a section state on Sigma,"
        " taken as a start, is of kind P (p1 and g5-p2 J2, conditional on H16)"
    )


@theorem
def the_finite_time_flow_depends_continuously_on_the_start():
    """(CD). The flow from a start exists on a finite interval with no hit and depends
    continuously on the start; a strict finite-time inequality on the flow holds on an open
    set of starts. Textbook."""
    return sorry(
        "(CD) the finite-time noncollision flow depends continuously on the start, and a"
        " strict finite-time inequality on the flow holds on an open set of starts"
        " (textbook)"
    )


@theorem
def a_positive_delta_section_state_has_an_open_neighbourhood_of_leavers():
    """(LEAVE-open). A section state with Delta > 0 positively escapes, and the escape is
    witnessed by strict finite-time inequalities, so a whole neighbourhood of section
    states also positively escapes. FAST soundness (open-searches leaf), conditional on
    H16(a+), J1 and J3."""
    return sorry(
        "(LEAVE-open) a section state with Delta > 0 has an open neighbourhood of section"
        " states that all positively escape, witnessed by strict finite-time inequalities"
        " (FAST soundness, conditional on H16(a+), J1, J3)"
    )


@theorem
def every_start_of_P_has_a_positive_speed_leaver_nearby():
    """(H-dense), the single dynamical input. It is the hand join of Section 3: (J-Z)
    gives the last crossing y0 on Sigma, the sign dichotomy (checked above) gives the push
    y_{w'} with Delta > 0, (LEAVE-open) makes y_{w'} a leaver, and (CD) pulls it back into
    every neighbourhood of the start. This theorem calls the three steps, so it rests on
    their sorries transitively; it adds none of its own."""
    return (
        a_start_of_P_has_a_last_outward_crossing_on_sigma()
        and the_finite_time_flow_depends_continuously_on_the_start()
        and a_positive_delta_section_state_has_an_open_neighbourhood_of_leavers()
    )
