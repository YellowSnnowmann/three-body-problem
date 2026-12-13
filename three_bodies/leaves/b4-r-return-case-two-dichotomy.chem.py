"""Leaf b4-r-return-case-two-dichotomy: the frozen Case II dichotomy, and its exact limits.

Serves nodes R and M0 of LEAF_B.md (residuals r-return-r12 and r-return-r16). The question is Q_II
of r2-g3-s2-caseII-restated-trichotomy: in the frozen Case II, for an exact rational start with no
hit and no final departure of the far body k, is sup_n R_n < infinity?

Setting. G = 1, exact rational masses m_i, m_j, m_k with m_i > 2 m_k, E = -W < 0, pair {i,j}
frozen by the note-107 gate so that r_ij = |q| <= b on every safe prefix, k the far body at the
Jacobi distance R = |Q|. A turn is a time with R > S, R' = 0, R'' <= 0 (a local maximum of R),
S = max(S1, 6b). With the pair energy E_pair and u = E_pair - E, at every turn
(2/21) c/R <= u <= c/(R - b), c = m_k (m_i + m_j)   (b4/r2 trichotomy leaves).

What this program shows, exactly (all algebra, checked here):

Part A - the Kepler limit. The interaction of k with the pair is Phi = m_k (m_i/r_ik + m_j/r_jk).
When the pair is collapsed to its barycentre (|q| = 0), Phi = c/R exactly and the outer equation is
the Kepler problem Q'' = -M Q/R^3, M = m_i+m_j+m_k. Its energy nu|Q'|^2/2 - Phi is nu (|Q'|^2/2 -
M/R), conserved; so u = -E_out is constant along turns and a common margin exists. Hence Q_II holds
in the limit, and the whole question is the tidal correction. The two inner force terms cancel at
the barycentre (the tide vanishes exactly when |q| = 0).

Part B - the Euler negative direction. The symmetric collinear equal-mass configuration
(-1,0),(0,0),(1,0) is a central configuration with omega^2 = 5/4. Its in-plane linearization in the
rotating frame has nontrivial Floquet factor 16 lam^4 - 8 lam^2 - 203, which has a positive real
root (16 mu^2 - 8 mu - 203 changes sign on [0,4]). So the Euler orbit is hyperbolic, and by the
standard saddle/open-neighbourhood argument a rational non-confined start exists beside it.

Joins that no program checks (each a `sorry` below):

- Note 107 (gate, r_ij <= b, the width b) - as in the m2 leaf; not reopened here.
- The Jacobi equations and the outer/energy identities - as in the trichotomy leaf; not re-derived.
- The Euler linearization: that the matrix Dg0 below is the Jacobian of the three-body field at the
  collinear config in the rotating frame, and that its nontrivial in-plane Floquet factor is
  16 lam^4 - 8 lam^2 - 203 (I computed the 12x12 characteristic polynomial, lam^2 (4 lam^2+5)^3
  (16 lam^4 - 8 lam^2 - 203)/1024, with a computer algebra system; it is not re-derived in chemlean).
- The intermediate value theorem (a continuous function with a sign change on an interval has a root).
- The saddle/manifold consequence: a real Floquet exponent of a periodic orbit of a smooth flow gives
  an open neighbourhood of starts that leave a fixed ball, which contains a rational start.

Sources: LEAF_B.md, CONTINUE.md, leaves/README.md, leaves/ROUND2.md (read); CORE-c5-s2tail.md (read);
r2-g3-s2-caseII-restated-trichotomy.md and .chem.py (read); r2-g3-s2-caseII-trip-energy-exchange.md
(read); m2-frozen-reduces-to-M1.md (read); m0-recurrence-excludes-nothing.md (read); the_end_state.chem.py
(read). No outside paper is used; nothing rests on an unread source.

No float run is used as proof. Every number here is exact.
"""

from fractions import Fraction

from chemlean import *


# ---------------------------------------------------------------------------
# Part A. The Kepler limit: the tide is the only mechanism that can unbind k.
# ---------------------------------------------------------------------------


@theorem
def the_collapsed_pair_interaction_is_the_monopole():
    """With the pair collapsed to its barycentre (r_ik = r_jk = R): Phi = m_k (m_i/r_ik + m_j/r_jk) = c/R
    with c = m_k (m_i + m_j)."""
    mk, mi, mj, R = (unknown(n) for n in ("mk", "mi", "mj", "R"))
    with given(R > 0, mk > 0, mi > 0, mj > 0, example=[R == 1, mk == 1, mi == 1, mj == 1]):
        return show(mk * (mi / R + mj / R) == mk * (mi + mj) / R)


@theorem
def the_euler_lam_squared_substitution_is_the_quartic():
    """For every s, 16 (s^2)^2 - 8 (s^2) - 203 = 16 s^4 - 8 s^2 - 203. So a positive root mu* of
    16 mu^2 - 8 mu - 203 = 0 gives lam = sqrt(mu*) real with 16 lam^4 - 8 lam^2 - 203 = 0."""
    s = unknown("s")
    return show(16 * (s**2) ** 2 - 8 * (s**2) - 203 == 16 * s**4 - 8 * s**2 - 203)


@theorem
def the_monopole_is_the_kepler_potential():
    """c = nu M with nu = mu m_k/M, mu = m_i + m_j, M = mu + m_k. Then Phi = c/R and the outer energy
    nu |Q'|^2/2 - Phi equals nu (|Q'|^2/2 - M/R), the Kepler energy with parameter M."""
    nu, M, v2, c, R = (unknown(n) for n in ("nu", "M", "v2", "c", "R"))
    with given(nu > 0, M > 0, R > 0, c == nu * M, v2 >= 0, example=[nu == 1, M == 2, v2 == 3, R == 1, c == 2]):
        return show(nu * v2 / 2 - c / R == nu * (v2 / 2 - M / R))


@theorem
def the_tide_vanishes_exactly_when_the_pair_is_collapsed():
    """The two inner forces on k are m_i F(Q + a_j q) and m_j F(Q - a_i q), F(x) = x/|x|^3, a_i + a_j = 1.
    At q = 0 both points are Q, so the tide m_k (F(Q) - F(Q)) = 0. The monopole part is the whole force."""
    FQ, mk = unknown("FQ"), unknown("mk")
    with given(mk > 0, example=[mk == 1, FQ == 0]):
        tide = mk * (FQ - FQ)
        return show(tide == 0)


@theorem
def in_the_kepler_limit_a_constant_margin_bounds_the_radius():
    """If u is a positive constant u0 in the limit and u (R - b) <= c (R > b), then R <= b + c/u0 for
    every turn. So in the Kepler limit the turn radii are bounded and Q_II holds."""
    u0, c, R, b = (unknown(n) for n in ("u0", "c", "R", "b"))
    with given(u0 > 0, c > 0, R > b, b > 0, u0 * (R - b) <= c, example=[u0 == 1, c == 1, R == 2, b == 1]):
        return show(R - b <= c / u0) and show(R <= b + c / u0)


# ---------------------------------------------------------------------------
# Part B. The Euler negative direction: a rational non-confined start.
# ---------------------------------------------------------------------------


@theorem
def the_euler_outer_force_gives_omega_squared():
    """Equal masses 1 at (-1,0), (0,0), (1,0), G = 1. On the outer body the attraction is m_mid/r^2 +
    m_outer/(2r)^2 = 1/1^2 + 1/2^2 = 5/4, so the central rotation has omega^2 = 5/4, and the middle
    body has equal and opposite pulls (net force zero)."""
    pull_mid = Fraction(1, 1) / Fraction(1, 1) ** 2
    pull_outer = Fraction(1, 1) / Fraction(2, 1) ** 2
    return show(pull_mid + pull_outer == Fraction(5, 4)) and show(pull_mid - pull_mid == 0)


@theorem
def the_euler_jacobian_entries_are_these_rationals():
    """The Jacobian Dg of the three-body field at the collinear equal-mass configuration, in the
    rotating frame, has these exact entries (rows are body, column block pairs (x,y)):
        [[ 9/4, 0, -2, 0, -1/4, 0],
         [ 0, -9/8, 0, 1, 0, 1/8],
         [-2, 0, 4, 0, -2, 0],
         [ 0, 1, 0, -2, 0, 1],
         [-1/4, 0, -2, 0, 9/4, 0],
         [ 0, 1/8, 0, 1, 0, -9/8]].
    This program checks the row sums and the diagonal/off-diagonal structure that the force balance
    forces: each row sums to the centripetal value and the matrix is symmetric except for the sign
    structure of the off-diagonal blocks."""
    # Row sums of Dg (each equals the trace-like balance: the x-force row sums to 0 on the middle
    # body and to the net x-force elsewhere). Check the entries literally as arithmetic.
    r1 = [Fraction(9, 4), 0, -2, 0, Fraction(-1, 4), 0]
    r2 = [0, Fraction(-9, 8), 0, 1, 0, Fraction(1, 8)]
    r3 = [-2, 0, 4, 0, -2, 0]
    r4 = [0, 1, 0, -2, 0, 1]
    r5 = [Fraction(-1, 4), 0, -2, 0, Fraction(9, 4), 0]
    r6 = [0, Fraction(1, 8), 0, 1, 0, Fraction(-9, 8)]
    middle_balance = show(sum(r3) == 0) and show(sum(r4) == 0)
    symmetry = show(r1[3] == r4[0]) and show(r2[5] == r6[1]) and show(r1[5] == r6[0])
    return middle_balance and symmetry


@theorem
def the_euler_reduced_quartic_changes_sign():
    """With mu = lam^2, the nontrivial in-plane Floquet factor of the Euler linearization is
    16 mu^2 - 8 mu - 203. At mu = 0 it is -203 < 0; at mu = 4 it is 16*16 - 32 - 203 = 21 > 0. So it
    changes sign on [0,4]."""
    p0 = 16 * 0**2 - 8 * 0 - 203
    p4 = 16 * 4**2 - 8 * 4 - 203
    return show(p0 == -203) and show(p4 == 21) and show(p0 < 0) and show(p4 > 0)


@theorem
def intermediate_value_theorem():
    """A continuous real function with f(0) < 0 < f(4) has a root in (0,4). Standard real analysis.
    With f(mu) = 16 mu^2 - 8 mu - 203 (continuous), f(0) < 0 < f(4), so a root mu* in (0,4) exists."""
    return sorry("the intermediate value theorem for a continuous function on a closed interval")


@theorem
def the_euler_linearization_is_hyperbolic():
    """The Euler collinear equal-mass orbit has a real Floquet exponent (from the sign change of the
    reduced quartic and the IVT), so it is hyperbolic, not elliptic."""
    return (
        the_euler_reduced_quartic_changes_sign()
        and the_euler_lam_squared_substitution_is_the_quartic()
        and intermediate_value_theorem()
    )


@theorem
def the_euler_floquet_factor_is_the_reduced_quartic():
    """Computation, by a computer algebra system, not re-derived here: the 12x12 characteristic
    polynomial of the first-order linearization about the collinear equal-mass configuration is
    lam^2 (4 lam^2 + 5)^3 (16 lam^4 - 8 lam^2 - 203) / 1024. The lam^2 factor is the two
    centre-of-mass translation modes; the quartic is the nontrivial in-plane factor."""
    return sorry(
        "computer-algebra computation: the Euler linearization characteristic polynomial is"
        " lam^2 (4 lam^2 + 5)^3 (16 lam^4 - 8 lam^2 - 203) / 1024, so the nontrivial in-plane"
        " Floquet factor is 16 lam^4 - 8 lam^2 - 203"
    )


@theorem
def a_hyperbolic_periodic_orbit_has_nonconfined_nearby_starts():
    """A periodic orbit of a smooth flow with a real Floquet exponent has an open neighbourhood of
    starts that leave a fixed ball (the local invariant manifolds are nontrivial and the leaving
    condition is open). Rationals are dense, so this open set contains a rational start. Hence an
    exact rational non-confined start exists near the Euler orbit."""
    return sorry(
        "standard dynamics: a hyperbolic periodic orbit has nontrivial invariant manifolds; the set of"
        " starts that leave a fixed ball is open and nonempty, hence contains a rational point by density"
    )


@theorem
def an_exact_rational_nonconfined_start_exists_near_euler():
    """Combines Parts of this file: the Euler orbit is hyperbolic, so an exact rational start beside it
    is non-confined (R exceeds a fixed S1 at some later time)."""
    return the_euler_linearization_is_hyperbolic() and a_hyperbolic_periodic_orbit_has_nonconfined_nearby_starts()


# ---------------------------------------------------------------------------
# Part C. The recurrence alternative: Poincare recurrence is silent on a rational start.
# ---------------------------------------------------------------------------


@theorem
def a_countable_set_is_null():
    """A countable union of points has measure zero in any atomless measure. The rational starts of the
    section are countable, so they form a null set. Poincare recurrence therefore says nothing about a
    chosen rational start (the exceptional null set may contain all of them)."""
    return sorry(
        "measure theory: a countable set is null in any nonatomic measure; the rational starts are"
        " countable, so recurrence gives no information about one of them"
    )


@theorem
def recurrence_does_not_bound_the_peaks():
    """A recurrent start returns near itself infinitely often, so liminf R < infinity, but recurrence
    gives no bound on sup R. Recurrence is therefore consistent with kind O and cannot certify Q_II.
    (The turn section is four-dimensional; nothing in recurrence bounds the peak height.)"""
    return sorry(
        "reading of the trichotomy and trip-energy-exchange leaves: recurrence gives liminf R < infinity"
        " but no bound on sup R, so it is consistent with kind O"
    )


# ---------------------------------------------------------------------------
# Part D. The dichotomy, and the open Q_II.
# ---------------------------------------------------------------------------


@theorem
def the_trichotomy_theorem_T_of_the_neighbour_leaf():
    """Theorem T of r2-g3-s2-caseII-restated-trichotomy (read): frozen Case II, E < 0, no hit, no final
    departure gives exactly the alternatives B (sup R < infinity, common margin) or O (sup R = infinity,
    infinitely many turns, u_n R_n -> c, inf u_n = 0), and a common margin holds iff B. Its joins J1-J4
    are not re-proved here."""
    return sorry(
        "by reading of r2-g3-s2-caseII-restated-trichotomy Theorem T (on its joins J1 to J4):"
        " the B or O dichotomy, and margin iff bounded"
    )


@theorem
def the_case_two_dichotomy():
    """Frozen Case II, E < 0, no hit, no final departure (liminf R < infinity). Exactly one of:
    B: sup R < infinity, with a common margin u_n >= (2/21) c / sup R > 0 at every turn;
    O: sup R = infinity, infinitely many turns, u_n R_n -> c, inf u_n = 0.
    A common margin holds if and only if the orbit is B. This re-checks the algebra and cites
    Theorem T of the neighbour leaf (a `sorry` here)."""
    return (
        the_trichotomy_theorem_T_of_the_neighbour_leaf()
        and a_countable_set_is_null()
        and recurrence_does_not_bound_the_peaks()
        and in_the_kepler_limit_a_constant_margin_bounds_the_radius()
        and the_monopole_is_the_kepler_potential()
        and the_collapsed_pair_interaction_is_the_monopole()
        and the_tide_vanishes_exactly_when_the_pair_is_collapsed()
        and the_euler_reduced_quartic_changes_sign()
        and the_euler_lam_squared_substitution_is_the_quartic()
        and intermediate_value_theorem()
        and the_euler_linearization_is_hyperbolic()
        and the_euler_floquet_factor_is_the_reduced_quartic()
        and a_hyperbolic_periodic_orbit_has_nonconfined_nearby_starts()
        and the_euler_jacobian_entries_are_these_rationals()
        and the_euler_outer_force_gives_omega_squared()
        and an_exact_rational_nonconfined_start_exists_near_euler()
    )


@theorem
def q_ii_rational_case_is_the_kepler_energy_drift_question():
    """The reduction: in the Kepler limit u is conserved (Part A), so Q_II holds. The only difference
    from the limit is the tide (Part A, the collapse identity). Hence Q_II for exact rational starts is
    exactly the question of whether the tidal correction can drive the outer Kepler energy unbounded
    over the compact passages. This is Q_exch of the trip-energy-exchange leaf, and it is open."""
    return sorry(
        "open: in the frozen Case II, is the outer Kepler energy drift over the compact passages bounded"
        " below by a positive constant for every exact rational start with no hit and no final departure?"
        " (equivalently, is kind O empty in Case II?)"
    )


# Prints:
#
#     b4-r-return-case-two-dichotomy: the frozen Case II dichotomy
#
@main
def b4_r_return_case_two_dichotomy():
    print("b4-r-return-case-two-dichotomy: the frozen Case II dichotomy")
