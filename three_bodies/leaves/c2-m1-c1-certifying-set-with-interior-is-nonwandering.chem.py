"""Leaf c2-m1-c1: a certifying set with interior is non-wandering.

What the program shows (exact arithmetic, no float): three toy checks of the hand steps.
  1. Quantitative finite Poincare recurrence, exhaustively (all permutations of 6 points, all
     non-empty subsets): U meets T^k U for some 1 <= k <= n / |U|.
  2. A kick and a drift of a 3-body collinear flow have Jacobian determinant 1 at a rational point
     (the unit block triangle), the exact form of "kicks and drifts keep volume".
  3. The hypotheses matter: a shift on a half line is forward invariant, loses a piece of measure,
     and has no recurrence (finite measure fails).
Everything that is the real argument is a named `sorry`, listed at the foot. The hand proof is in
the .md next to this file.

Joins by reading (no program checks them):
  J-L. Liouville: the flow of the 3-body problem keeps the Liouville measure of the energy level
       (also of the reparametrised flow, with density 1/phi). Textbook, recalled, NOT read.
       `fact_volume_is_kept.chem.py` shows kicks and drifts keep volume; its own joins stay.
  J-R. The energy level of the centre-of-mass reduced phase space has no critical point
       (q . grad U = -U != 0). Hand, one line, in the .md.
  J-P. Poincare recurrence. Textbook; a full hand proof is in the .md, not a program.
  J-B. Baire category theorem (used for the corollary on open verifiers). Textbook, NOT read.
  J-F. Flow box through a transversal piece of the turn section. Textbook.
  J-H. Herman ICM 1998 section 7.3: text seen in web search snippets (EMS Press, Documenta Math),
       the question as quoted there. Nothing rests on it beyond naming the question.
Sources: the_end_state.chem.py `what_j_has_to_be` (read in part), s2-tail-sufficient-invariant.md
Propositions 6, 7 (read).
"""

from fractions import Fraction as Q
from itertools import combinations, permutations

from chemlean import *

# --- 1. Finite Poincare recurrence, exhaustive. ---


@theorem
def finite_poincare_recurrence_with_the_measure_bound():
    """On n = 6 points with counting measure, every permutation T and every non-empty U have
    some 1 <= k <= n // |U| with T^k(U) meeting U. (Pigeonhole: U, TU, ..., T^m U, with
    m |U| > n, cannot be disjoint.) 720 permutations times 63 subsets."""
    n = 6
    for perm in permutations(range(n)):
        for size in range(1, n + 1):
            for U in combinations(range(n), size):
                S = set(U)
                cur = S
                found = False
                for _k in range(1, n // size + 1):
                    cur = {perm[x] for x in cur}
                    if cur & S:
                        found = True
                        break
                if not found:
                    return False
    return True


# --- 2. Kick and drift keep volume, exact at a rational point. ---


def det(m):
    """Determinant by Fraction elimination."""
    m = [row[:] for row in m]
    n = len(m)
    d = Q(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c] != 0), None)
        if p is None:
            return Q(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for k in range(c, n):
                m[r][k] -= f * m[c][k]
    return d


def hessian_collinear(masses, xs):
    """Jacobian of the acceleration g_i = sum_j m_j sign(x_j - x_i)/(x_j - x_i)^2 (G = 1)."""
    n = len(xs)
    h = [[Q(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j:
                r3 = abs(xs[j] - xs[i]) ** 3
                h[i][j] = -2 * masses[j] / r3
                h[i][i] += 2 * masses[j] / r3
    return h


@theorem
def a_kick_and_a_drift_have_determinant_one_at_a_rational_point():
    """Three collinear bodies, masses 1, 1/2, 1/3, places -1, 1/3, 2, step k = 1/7.
    Kick (x, v) -> (x, v + k g(x)) has matrix [[I, 0], [k Dg, I]]. Drift (x, v) -> (x + k v, v)
    has [[I, k I], [0, I]]. Both have determinant 1; so does their product."""
    masses = [Q(1), Q(1, 2), Q(1, 3)]
    xs = [Q(-1), Q(1, 3), Q(2)]
    k = Q(1, 7)
    h = hessian_collinear(masses, xs)
    n = 3
    kick = [[Q(int(i == j)) if i < n else k * h[i - n][j] for j in range(n)] + [Q(int(i == j + n)) if i >= n else Q(0) for j in range(n)] for i in range(2 * n)]
    drift = [[Q(int(i == j)) for j in range(n)] + [k * Q(int(i == j)) if i < n else Q(0) for j in range(n)] for i in range(2 * n)]
    # fix the lower-right block of drift to I and upper-right to k I
    for i in range(n, 2 * n):
        drift[i] = [Q(0)] * n + [Q(int(i - n == j)) for j in range(n)]
    prod = [[sum(kick[i][t] * drift[t][j] for t in range(2 * n)) for j in range(2 * n)] for i in range(2 * n)]
    return det(kick) == 1 and det(drift) == 1 and det(prod) == 1


# --- 3. The hypotheses matter. ---


@theorem
def a_shift_on_a_half_line_loses_measure_and_never_returns():
    """T x = x + 1 on {0, 1, 2, ...}: J = whole half line is forward invariant, J \\ T J = {0} has
    counting measure 1, not 0, and no point returns. Finite measure is what fails (the Liouville
    measure of a non-compact J can be infinite). Checked on the window 0..199."""
    J = range(200)
    image = {x + 1 for x in J}
    lost = [x for x in J if x not in image]
    returns = any(x + k == x for x in J for k in range(1, 50))
    return lost == [0] and not returns


# --- 4. The real steps, not shown. ---


@theorem
def liouville_keeps_the_measure_of_the_level():
    return sorry("J-L: mu(phi_t A) = mu(A) for A in the domain of phi_t, on the regular level; also for the reparametrised flow with mu/phi")


@theorem
def the_level_has_no_critical_point():
    return sorry("J-R: shown in the .md by q . grad U = -U; not coded")


@theorem
def poincare_recurrence_for_an_injective_measure_keeping_map_of_finite_measure():
    return sorry("J-P: textbook; hand proof in the .md; the program shows only the finite toy above")


@theorem
def the_forward_orbit_closure_of_a_certificate_is_compact_and_forward_invariant():
    return sorry("the diameter bound S and floor d give a compact region; closure of a forward invariant set is forward invariant (continuity of phi_t); .md section 3")


@theorem
def an_open_piece_of_the_turn_section_gives_an_open_set_of_the_level():
    return sorry("J-F: flow box; needs R'' != 0 on the piece (transversality); .md section 4")


@theorem
def a_sound_open_verifier_forces_a_closed_piece_with_interior():
    return sorry("J-B: Baire on a closed ball covered by countably many R_{n,1/n}; .md section 5")


@theorem
def the_time_change_of_herman_keeps_the_conclusion():
    return sorry("J-T: the reparametrised flow has the same orbits, preserves mu/phi, and J is forward invariant for it; .md section 6")


@theorem
def the_statement_of_the_lemma():
    """Chain: Liouville + no critical point => mu(J \\ phi_t J) = 0; Poincare => a.e. recurrent;
    open sets have positive measure => every point of int J is non-wandering; Omega is closed so
    Omega has interior. The program shows the toys; the links above are the sorries."""
    return (
        finite_poincare_recurrence_with_the_measure_bound()
        and a_kick_and_a_drift_have_determinant_one_at_a_rational_point()
        and liouville_keeps_the_measure_of_the_level()
        and poincare_recurrence_for_an_injective_measure_keeping_map_of_finite_measure()
    )
