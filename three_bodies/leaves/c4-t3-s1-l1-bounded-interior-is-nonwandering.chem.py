"""Leaf c4-t3-s1-l1: an open set of bounded, floored states is non-wandering.

What the program shows (exact arithmetic, no float):
  1. The pigeonhole step of the hand proof, exhaustively: for an injective, measure keeping S on
     6 points and every non-empty U, some power S^k with 1 <= k <= n / |U| has S^k(U) meeting U.
     The proof uses S = Phi_{n0} for an integer n0 > T0, so the return time k * n0 is above T0.
  2. Euler's identity q . grad U = -U for the pair potential U = sum m_i m_j / |q_i - q_j|, exact at
     rational collinear points. This is the one-line reason the energy level has no critical point.
  3. The weighted pigeonhole of the time change: with a positive weight w (the density 1 / phi),
     if S keeps the weighted measure, the same bound holds with w-mass. Exhaustive on 5 points
     with rational weights.
Everything that is the real argument is a named `sorry`, listed at the foot. The hand proof is in
the .md next to this file.

Joins by reading (no program checks them):
  J-L. Liouville: Phi_t keeps the Liouville measure mu of the level {H = e}, and mu / phi for the
       reparametrised flow. Textbook, recalled, NOT read.
  J-F. Flow facts: the domain D of the flow is open, Phi is continuous, Phi_t is a diffeomorphism
       of D_t onto an open image, and a solution that stays in a compact set of P exists for all
       t >= 0 (escape lemma). Textbook, NOT read.
  J-B. Baire: an open subset of a manifold is a Baire space. Textbook, NOT read.
  J-H. Herman ICM 1998 section 7: the time change H_e = phi_e (H - e) and the Question, as
       quoted in snippets seen through web search. The paper was NOT read. Nothing rests on it
       beyond the definition of the time change and the name of the question.
Sources: c2-m1-c1-certifying-set-with-interior-is-nonwandering.md (read), r2-g9-t3-bounded-
certificate-boundary.md (read, J4 bounded speeds), LEAF_B.md (read).
"""

from fractions import Fraction as Q
from itertools import combinations, permutations

from chemlean import *

# --- 1. Pigeonhole with a time step n0, exhaustive. ---


@theorem
def pigeonhole_return_for_every_power_step():
    """n = 6 points, counting measure. For every permutation T, every step n0 in 1..6 and every
    non-empty U, put S = T^n0. Then S^k(U) meets U for some 1 <= k <= n // |U|.
    (U, SU, ..., S^m U with m |U| > n cannot be pairwise disjoint, and S is injective.)"""
    n = 6
    for perm in permutations(range(n)):
        for n0 in range(1, n + 1):
            def step(x, p=perm, m=n0):
                for _ in range(m):
                    x = p[x]
                return x

            for size in range(1, n + 1):
                for U in combinations(range(n), size):
                    S = set(U)
                    cur = S
                    found = False
                    for _k in range(1, n // size + 1):
                        cur = {step(x) for x in cur}
                        if cur & S:
                            found = True
                            break
                    if not found:
                        return False
    return True


# --- 2. Euler identity, exact at rational collinear points. ---


def potential(masses, xs):
    return sum(masses[i] * masses[j] / abs(xs[i] - xs[j]) for i in range(len(xs)) for j in range(i + 1, len(xs)))


def grad_potential(masses, xs):
    """d U / d x_i for U = sum m_i m_j / |x_i - x_j|: -m_i m_j sign(x_i - x_j) / (x_i - x_j)^2."""
    g = []
    for i in range(len(xs)):
        s = Q(0)
        for j in range(len(xs)):
            if i != j:
                d = xs[i] - xs[j]
                sign = 1 if d > 0 else -1
                s += -masses[i] * masses[j] * sign / (d * d)
        g.append(s)
    return g


@theorem
def euler_identity_q_dot_grad_u_is_minus_u_at_rational_points():
    """Masses 1, 1/2, 1/3 at places -1, 1/3, 2; and masses 2, 3, 5 at 0, 1/5, 7/2. Both gives
    sum x_i dU/dx_i = -U exactly. Then grad U is not 0 where U > 0, so dH = 0 needs p = 0 and
    grad U = 0, which never happens. That is J-R of the c2 leaf, here at two points."""
    for masses, xs in (
        ([Q(1), Q(1, 2), Q(1, 3)], [Q(-1), Q(1, 3), Q(2)]),
        ([Q(2), Q(3), Q(5)], [Q(0), Q(1, 5), Q(7, 2)]),
    ):
        g = grad_potential(masses, xs)
        if sum(x * gi for x, gi in zip(xs, g)) != -potential(masses, xs):
            return False
        if all(gi == 0 for gi in g):
            return False
    return True


# --- 3. Weighted pigeonhole, the time change. ---


@theorem
def weighted_pigeonhole_with_a_positive_density():
    """5 points with weights w = 1, 2, 1, 3, 1/2, and the weight-keeping maps: the permutations
    that keep w (they map a point to a point of equal weight). For each such T and each U, some
    T^k U, 1 <= k <= W // w(U) (W the total weight), meets U. Rational weights, exact."""
    w = [Q(1), Q(2), Q(1), Q(3), Q(1, 2)]
    total = sum(w)
    n = 5
    for perm in permutations(range(n)):
        if any(w[perm[x]] != w[x] for x in range(n)):
            continue
        for size in range(1, n + 1):
            for U in combinations(range(n), size):
                mass = sum(w[x] for x in U)
                cur = set(U)
                found = False
                k = 1
                while k <= total / mass:
                    cur = {perm[x] for x in cur}
                    if cur & set(U):
                        found = True
                        break
                    k += 1
                if not found:
                    return False
    return True


# --- 4. The real steps, not shown. ---


@theorem
def liouville_keeps_the_measure_of_the_level():
    return sorry("J-L: mu(Phi_t A) = mu(A) for Borel A in the domain of Phi_t, on the regular level {H = e}; and mu / phi for the time change")


@theorem
def a_solution_in_a_compact_set_of_phase_space_exists_for_all_forward_time():
    return sorry("J-F: escape lemma; flow continuous on the open domain; Phi_t injective, a diffeomorphism onto an open image. Used to show F_R is compact, forward invariant, forward complete")


@theorem
def the_set_of_bounded_floored_states_is_a_countable_union_of_compact_forward_invariant_sets():
    return sorry("hand, md section 2: F_R = {y : Phi_t(y) defined, gap >= d, diam <= R for all t >= 0} is closed in the compact K_{d,R} (speeds bounded by the energy and the floor, J4), and B_d is the union of F_R over R in N")


@theorem
def baire_gives_a_dense_open_part_with_a_uniform_bound():
    return sorry("J-B: an open U inside the union of the closed F_R has a dense open union of interiors; md section 3")


@theorem
def an_open_subset_of_a_forward_invariant_compact_set_is_nonwandering():
    return sorry("hand, md section 4: the pigeonhole of part 1 with S = Phi_{n0} and the measure of Liouville; injectivity of Phi_t turns S^k(W) meeting S^j(W) into S^(k-j)(W) meeting W")


@theorem
def the_non_wandering_set_is_closed_so_a_dense_part_gives_all_of_u():
    return sorry("hand, md section 5, two lines")


@theorem
def the_time_change_of_herman_keeps_the_conclusion():
    return sorry("hand, md section 6: same orbits, same sets F_R, phi bounded above and below on K_{d,R}, measure mu / phi finite and positive on open sets; J-H for the definition of phi")


@theorem
def a_relative_interior_inside_an_invariant_variety_needs_an_invariant_measure():
    return sorry("hand, md section 8, the pendulum separatrix as a toy: without a flow-invariant measure positive on relatively open sets the statement is false")


@theorem
def the_statement_of_the_lemma():
    """Chain: closed forward invariant pieces F_R (J-F) => Baire (J-B) gives a dense open part W of
    U in some F_R => pigeonhole with Liouville (J-L) gives W in Omega => Omega closed gives U in
    Omega. The program shows the three exact toys; the links are the sorries above."""
    return (
        pigeonhole_return_for_every_power_step()
        and euler_identity_q_dot_grad_u_is_minus_u_at_rational_points()
        and weighted_pigeonhole_with_a_positive_density()
        and liouville_keeps_the_measure_of_the_level()
        and a_solution_in_a_compact_set_of_phase_space_exists_for_all_forward_time()
        and the_set_of_bounded_floored_states_is_a_countable_union_of_compact_forward_invariant_sets()
        and baire_gives_a_dense_open_part_with_a_uniform_bound()
        and an_open_subset_of_a_forward_invariant_compact_set_is_nonwandering()
        and the_non_wandering_set_is_closed_so_a_dense_part_gives_all_of_u()
    )
