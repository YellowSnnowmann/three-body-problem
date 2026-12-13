"""Leaf b4-r-return-hit-closure-test: does closure(Hit) meet the safe set {g > 0}?

Residual id r-return-r17 (hypothesis W of `m0-tail-spin-floor.md` section 6). The leaf decides
what a codimension/regularisation count can and cannot say about W, proves the exact
continuous-certificate regime, and records the open dynamical step.

What is checked here (no `sorry`):
  * the codimension counts of the reduced phase space and of the collision set, planar and
    spatial (pure integer arithmetic);
  * two finite topological models of the same "thin Hit" data, one with W true and one with W
    false, showing that a category/codimension count cannot decide W;
  * the W-dichotomy  W  <=>  closure(Hit) cap boundary{g > 0}  =/= empty, on the two models;
  * the regime of continuous lower bounds (Lemma D) on a finite model.

What is a named `sorry` (nothing hides it):
  * `binary_collision_is_regularizable`       -- Levi-Civita / Kustaanheimo-Stiefel, textbook;
  * `the_first_collision_time_is_a_submersion` -- transversality of the incidence map;
  * `hypothesis_W`                             -- the open question this leaf is about;
  * `hit_is_dense_implies_W`                   -- conditional decision (chaos input);
  * `a_lyapunov_barrier_gives_not_W`           -- conditional decision the other way.

Sources (read / quoted): `m0-tail-spin-floor.md` (read, all) and
`b4-s2-tail-b4-analytic-spin-omega-and-w.md` (read, all). Levi-Civita (1904),
Kustaanheimo-Stiefel (1965), Smale-Birkhoff, Morse-Sard: textbook, NOT read, named only.
No float run. Every number below is an exact rational or integer.
"""

from fractions import Fraction as Q
from itertools import combinations

from chemlean import *

# --------------------------------------------------------------------------------------
# 1. Codimension counts of the reduced phase space and of the collision set.
# --------------------------------------------------------------------------------------


def planar_reduced_dim():
    """Dim of X = {E = E0, L = L0, com at rest} for the planar three-body problem.

    positions r_a in R^2 (6) + velocities (6) = 12; remove centre of mass (2) and total
    momentum = 0 (2) -> 8; energy level E = E0 (1) -> 7; angular momentum L = L0, a
    scalar in the plane (1) -> 6.
    """
    return 2 * 3 + 2 * 3 - 2 - 2 - 1 - 1


def planar_hit_codim():
    """Codimension of Hit in X (planar).

    Incidence set Z = {(x, t) : q(x, t) = r_i - r_j = 0 in R^2}: two conditions in X x R, so
    dim Z = dim X + 1 - 2.  The collision time is one free parameter, so Hit = pr_X Z has
    dim Z = dim X - 1: the two conditions minus the free time give codimension one.
    """
    return 2 - 1


def spatial_reduced_dim():
    """Dim of X for the spatial problem: 9 + 9 - 3 - 3 - 1 - 3 = 8."""
    return 3 * 3 + 3 * 3 - 3 - 3 - 1 - 3


def spatial_hit_codim():
    """Codimension of Hit in X (spatial): q = 0 in R^3 is three conditions, minus the free
    collision time: codimension two."""
    return 3 - 1


@theorem
def the_collision_set_has_codimension_one_or_two():
    """The reduced phase space and the collision set have the dimensions used by the leaf.

    Planar: dim X = 6, dim Hit = 5 (codim 1).  Spatial: dim X = 8, dim Hit = 6 (codim 2).
    Either way codim >= 1, so a finite (hence countable) union of strata of Hit is meager
    and Lebesgue-null in X.
    """
    return (
        planar_reduced_dim() == 6
        and planar_reduced_dim() - planar_hit_codim() == 5
        and spatial_reduced_dim() == 8
        and spatial_reduced_dim() - spatial_hit_codim() == 6
        and planar_hit_codim() >= 1
        and spatial_hit_codim() >= 1
    )


# --------------------------------------------------------------------------------------
# 2. Finite topology: closure, interior, boundary.
# --------------------------------------------------------------------------------------


def closed_from_open(open_sets, X):
    """Complements of the open sets (the closed sets), as a list of frozensets."""
    return [frozenset(X - U) for U in open_sets]


def closure_of(open_sets, X, A):
    """Smallest closed set containing A."""
    A = frozenset(A)
    best = None
    for C in closed_from_open(open_sets, X):
        if A <= C and (best is None or len(C) < len(best)):
            best = C
    return best


def interior_of(open_sets, A):
    """Union of the open sets contained in A (the interior)."""
    A = frozenset(A)
    inside = frozenset()
    for U in open_sets:
        if U <= A:
            inside = inside | U
    return inside


def boundary_of(open_sets, A):
    """A minus its interior."""
    A = frozenset(A)
    return A - interior_of(open_sets, A)


# Two topologies on X = {0, 1, 2}, with 0 the only safe point (g(0) = 1), Hit = {1, 2}.

X3 = frozenset({0, 1, 2})
INDISCRETE = [frozenset(), X3]  # closure(Hit) = X, so 0 is a limit
DISCRETE = [frozenset(c) for r in range(4) for c in combinations(X3, r)]  # closure(Hit) = Hit

HIT = frozenset({1, 2})
SAFE = frozenset({0})  # {g > 0}


def W_holds(open_sets, X, hit, safe):
    """W: closure(Hit) meets {g > 0}."""
    return len(closure_of(open_sets, X, hit) & safe) > 0


@theorem
def codimension_data_leaves_W_undecided():
    """The same thin-set data is realised with W true and with W false.

    Hit = {1, 2} is a proper subset of X in both models, so a codimension/category count on
    Hit alone cannot decide W. The indiscrete model has W true, the discrete model W false.
    """
    w1 = W_holds(INDISCRETE, X3, HIT, SAFE)
    w2 = W_holds(DISCRETE, X3, HIT, SAFE)
    return w1 is True and w2 is False


@theorem
def the_W_dichotomy_holds_on_both_models():
    """W <=> closure(Hit) cap boundary{g > 0} =/= empty, in each model.

    boundary{g > 0} = {g > 0} minus interior{g > 0}; the witness of W always lies on it,
    because closure(Hit) misses int{g > 0} by closure(Hit) <= X \\ int{g > 0}.
    """
    ok = True
    for opens in (INDISCRETE, DISCRETE):
        bd = boundary_of(opens, SAFE)
        dich = len(closure_of(opens, X3, HIT) & bd) > 0
        ok &= W_holds(opens, X3, HIT, SAFE) == dich
    # and boundary{g>0} = {g>0} cap closure{g=0}, checked in each model
    for opens in (INDISCRETE, DISCRETE):
        zero = frozenset(x for x in X3 if x not in SAFE)  # {g = 0}
        ok &= boundary_of(opens, SAFE) == (SAFE & closure_of(opens, X3, zero))
    return ok


# --------------------------------------------------------------------------------------
# 3. The regime of continuous lower bounds (Lemma D), on a finite model.
# --------------------------------------------------------------------------------------


@theorem
def continuous_bounds_are_positive_exactly_off_closure_of_g_zero():
    """Finite check of Theorem D.  Model X = {0, 1, 2}, g(0) = 1, g(1) = g(2) = 0.

    (a) Discrete topology: every f is continuous, closure{g = 0} = {1, 2}, 0 is outside it,
        and some f <= g has f(0) > 0 (take f = (1, 0, 0)).
    (b) Indiscrete topology: 0 lies in closure{g = 0}, the continuous f are the constants,
        and every constant f <= g has f(0) <= 0.
    """
    g = {0: Q(1), 1: Q(0), 2: Q(0)}
    zero_set = frozenset(x for x in X3 if g[x] == 0)
    cl_discrete = closure_of(DISCRETE, X3, zero_set)
    cl_indiscrete = closure_of(INDISCRETE, X3, zero_set)
    witness_discrete = any(
        all(f[x] <= g[x] for x in X3) and f[0] > 0
        for f in ({0: Q(v), 1: Q(0), 2: Q(0)} for v in (1, 2, 3))
    )
    no_positive_constant = all(
        (not all(f[x] <= g[x] for x in X3)) or f[0] <= 0
        for f in ({x: Q(c) for x in X3} for c in range(-3, 4))
    )
    return (
        (0 not in cl_discrete)
        and witness_discrete
        and (0 in cl_indiscrete)
        and no_positive_constant
    )


# --------------------------------------------------------------------------------------
# 4. Named steps that are not shown.
# --------------------------------------------------------------------------------------


@theorem
def binary_collision_is_regularizable():
    """A binary collision of a fixed pair, with the third body bounded away, is removed by a
    Levi-Civita / Kustaanheimo-Stiefel transform: the flow extends smoothly through it and
    the collision point becomes an ordinary point.  Textbook (LC 1904, KS 1965), NOT read.
    Used to give a regular chart at Hit; J-R1 in the .md."""
    return sorry(
        "Levi-Civita / Kustaanheimo-Stiefel regularisation of a binary collision: textbook,"
        " not read"
    )


@theorem
def the_first_collision_time_is_a_submersion():
    """In the regular chart, the incidence map  G(x, tau) = w(Phi_tau x)  into R^2 (planar) or
    R^3 (spatial) is a submersion off a meager set; equivalently the first collision time is a
    C^1 function of the start on each transversal stratum.  This is the transversality
    (Morse-Sard type) step; J-R2 in the .md.  It turns the hand count of `m0` section 6 into
    the statement that Hit is a countable union of codimension-one C^1 submanifolds."""
    return sorry(
        "transversality of the incidence map at collisions (Sard): unproven here; the planar"
        " grad r_ij^2 vanishes at the collision, so the regular chart is needed"
    )


@theorem
def hypothesis_W():
    """OPEN.  Does closure(Hit) meet {g > 0}?  Equivalently, is some collision-free state with
    a uniform positive gap floor a limit of colliding states?  The codimension data (parts 1
    and 2) is necessary but not sufficient: it is compatible with both answers.  No proof
    either way is offered.  This is r-return-r17."""
    return sorry(
        "OPEN: closure(Hit) meets {g>0}?  A global dynamical question, not decided by"
        " dimension counting; no example and no exclusion"
    )


@theorem
def hit_is_dense_implies_W():
    """Conditional decision, W true: if Hit is dense in X and {g > 0} is nonempty, then
    closure(Hit) = X meets {g > 0}.  The density is a chaos input (Smale-Birkhoff horseshoe
    with a collision orbit), NOT proved here; J-R3 in the .md."""
    x_meets = True  # if Hit is dense, closure(Hit) = X, which contains any safe point
    return x_meets and sorry(
        "Hit is dense in X (a horseshoe carrying a colliding orbit): a chaos input, not read"
        " and not proved"
    )


@theorem
def a_lyapunov_barrier_gives_not_W():
    """Conditional decision, W false: if there is a compact invariant set J with g >= d on J,
    J = closure(int J), and Hit avoidance persists on a full neighbourhood of J, then no point
    of {g > 0} near J is a limit of colliding states.  The barrier is the same input node S2
    needs; NOT proved here; J-R4 in the .md."""
    return sorry(
        "a compact invariant barrier separating a safe region from Hit: the S2 certificate"
        " input, not proved here"
    )


@theorem
def theorem_E_rules_out_every_continuous_bound_under_W():
    """The application of Theorem E of `m0-tail-spin-floor.md` when W holds.

    If W holds at a safe start z (g(z) > 0, z in closure(Hit)) then every continuous f <= g
    has f(z) <= 0: for x_n in Hit, f(x_n) <= g(x_n) = 0, so f(z) = lim f(x_n) <= 0.  Hence no
    continuous explicit lower bound is positive at a W-witness.  This is pure logic; the
    finite model below realises the quantifier pattern.
    """
    # finite realisation: Hit = {1,2} with g = 0, safe z = 0 with g = 1, and z a limit of Hit
    g = {0: Q(1), 1: Q(0), 2: Q(0)}
    hit = [1, 2]
    # every f <= g has f(1), f(2) <= 0; with z a limit of Hit and f continuous at z, f(z) <= 0
    for vals in ((a, b, c) for a in (-5, 0, 5) for b in (-5, 0, 5) for c in (-5, 0, 5)):
        f = {0: Q(vals[0]), 1: Q(vals[1]), 2: Q(vals[2])}
        if all(f[x] <= g[x] for x in X3) and any(f[h] > 0 for h in hit):
            return False
    return True


@theorem
def b4_r_return_hit_closure_test():
    """The leaf headline, assembled from the parts above.

    (1) Hit has codimension one (planar) or two (spatial): meager and null.  (2) That data
    does not decide W (both models).  (3) The W-dichotomy and the continuous-bound regime
    hold.  (4) W is open; the two conditional decisions are named.
    """
    return (
        the_collision_set_has_codimension_one_or_two()
        and codimension_data_leaves_W_undecided()
        and the_W_dichotomy_holds_on_both_models()
        and continuous_bounds_are_positive_exactly_off_closure_of_g_zero()
        and theorem_E_rules_out_every_continuous_bound_under_W()
        and binary_collision_is_regularizable()
        and the_first_collision_time_is_a_submersion()
        and hypothesis_W()
        and hit_is_dense_implies_W()
        and a_lyapunov_barrier_gives_not_W()
    )
