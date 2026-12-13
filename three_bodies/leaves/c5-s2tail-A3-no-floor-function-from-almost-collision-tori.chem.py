"""Leaf c5-s2tail-A3: no floor function c(E, L, masses, S, h) from almost-collision tori.

G = 1. Masses m0, m1, m2 > 0. gmin(t) is the least of the three gaps. The class B(E, L, m, S) is the set
of real starts with energy E < 0, angular momentum L, diameter < S for all t >= 0, no collision on [0, oo).
The best floor is c*(E, L, m, S) = inf over B of inf_{t >= 0} gmin(t). The claim is c* = 0 on a set of
(E, L) of positive outer measure, once S is large (S |E| >= kappa_Z(m)).

Joins made by reading (no program here checks them). Full list and source status are in the .md.
  J1. Zhao, CPAM 68 (2015) / arXiv 1308.2484, Theorem 1.1 (spatial). READ: abstract, introduction,
      sections 2 to 7, appendix A start. The proof is read, not rechecked.
  J2. Fejoz, JDE 175 (2001) Theorem 4.1 and JDE 183 (2002) Theorem 3.5 (planar). The theorem
      statements were read in search excerpts; the proofs were NOT read. Nothing but the planar case rests on them.
  J3. A forward half-orbit of an irrational linear flow on a torus is dense (Kronecker); the
      physical time t = integral of |Q1| dtau diverges with tau. Hand join.
  J4. A real analytic map (E, L) of rank 2 on a connected phase space has a rank-2 set of full measure,
      and the preimage of a null set under a submersion is null. Hand join, textbook.
  J5. Jacobi split of the energy and the hysteresis rule are taken from r2-g3-s2-tail-floor-invariant.md.

No float is used. Everything checked here is algebra over all positive reals, never a numerical run.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# Part 1. Algebra that Zhao's region needs (checked for every mass and every eccentricity bound).
# ---------------------------------------------------------------------------------------------

_s0, _s1 = unknown("sigma0", above=0), unknown("sigma1", above=0)
_e = unknown("e2cap", above=0)
_one = unknown("one", above=0)


@theorem
def the_alpha_cap_is_always_the_eighty_branch():
    """Zhao section 4.2: alpha_cap = min{(1-e)/80, (1-e)/(2 sigma0), (1-e)/(2 sigma1)}. The two masses
    of the inner pair give sigma0 = m0/(m0+m1) and sigma1 = m1/(m0+m1), so sigma0 + sigma1 = 1 and each
    is below 1. Then (1-e)/(2 sigma) > (1-e)/80 for 0 < e < 1: the 80 branch is the least, for every mass."""
    with given(_s0 + _s1 == 1, _e < 1, example=[_s0 == (1 / 3), _s1 == (2 / 3), _e == (1 / 2)]):
        a1 = show(_s0 < 1)
        a2 = show(_s1 < 1)
        a3 = show(2 * _s0 < 80)
        a4 = show(2 * _s1 < 80)
    return a1 and a2 and a3 and a4


_q1, _q2 = unknown("Q1", above=0), unknown("Q2", above=0)
_al = unknown("alpha", above=0)
_sg = unknown("sigma", above=0)


@theorem
def the_hierarchical_ratio_keeps_the_far_gaps_open():
    """Zhao, inside the proof of Lemma A.2: |Q1|/|Q2| <= 4 alpha / (1-e2cap) in the region P* (e here is e2cap, the fixed cap). With 80 alpha < 1 - e this gives |Q1| < |Q2| / 20.
    The far gaps are |Q2 - sigma Q1| >= |Q2| - sigma |Q1| with 0 < sigma < 1, so they are at least 19/20 |Q2| > 0.
    So no collision with the outer body, and the only small gap is the inner one. Whole-line claim for every case."""
    with given(
        _e < 1,
        80 * _al < 1 - _e,
        _q1 * (1 - _e) <= 4 * _al * _q2,
        _sg < 1,
        example=[_e == (1 / 2), _al == (1 / 200), _q1 == (1 / 100), _q2 == 1, _sg == (1 / 2)],
    ):
        a1 = show(_q1 < _q2 / 20)
        a2 = show(_q2 - _sg * _q1 >= 19 * _q2 / 20)
        a3 = show(_q2 - _sg * _q1 > 0)
    return a1 and a2 and a3


_a1, _a2 = unknown("a1", above=0), unknown("a2", above=0)


@theorem
def the_class_has_a_diameter_far_above_the_inner_size():
    """With alpha = a1 / a2 < (1-e)/80 and 0 < e < 1: a2 (1-e) > 80 a1. The outer body is at least
    a2 (1-e) from the pair centre at the Kepler level, so the diameter is above 80 a1. Hence the
    class that Zhao and Fejoz reach has S |E| of order 80 times the inner size times |E|, not O(1).
    (The Kepler-level lower bound for |Q2| is a join; the algebra is shown.)"""
    with given(_e < 1, _a1 == _al * _a2, 80 * _al < 1 - _e, example=[_e == (1 / 2), _a1 == 1, _a2 == 400, _al == (1 / 400)]):
        a1 = show(80 * _a1 < _a2 * (1 - _e))
    return a1


# ---------------------------------------------------------------------------------------------
# Part 2. The reduction from a gap floor to a spin floor (Lemma 2 of r2-g3-s2-tail-floor-invariant).
# ---------------------------------------------------------------------------------------------

_l2 = unknown("ell2", above=-1)  # the square of the pair spin
_mu, _K, _g = unknown("mu", above=0), unknown("K", above=0), unknown("g", above=0)
_eps2 = unknown("eps2", above=0)


@theorem
def a_pair_spin_that_is_capped_by_the_gap_tends_to_zero_with_it():
    """Lemma 2 gives ell^2 <= 2 mu K g for the kept pair. If g <= eps^2 / (2 mu K), then ell^2 <= eps^2.
    So along times at which the inner gap tends to 0 the spin of the kept pair tends to 0: a spin floor
    fails exactly where the gap floor fails (Corollary 3 of the same file). Shown for every mu, K, g, eps."""
    with given(_l2 <= 2 * _mu * _K * _g, _g * 2 * _mu * _K <= _eps2, example=[_l2 == 0, _mu == 1, _K == 1, _g == 1, _eps2 == 2]):
        a1 = show(_l2 <= _eps2)
    return a1


# ---------------------------------------------------------------------------------------------
# Part 3. Scale: the class is invariant, so only dimensionless data matter.
# ---------------------------------------------------------------------------------------------

_lam = unknown("lam", above=0)
_Ea, _Ss, _Lv = unknown("Eabs", above=0), unknown("S", above=0), unknown("L", above=0)


@theorem
def the_floor_problem_depends_on_two_scale_free_numbers():
    """Positions x lam, velocities / sqrt(lam), time x lam^(3/2): |E| -> |E| / lam, S -> lam S, L -> L sqrt(lam).
    So s = S |E| and w = L^2 |E| do not change, and gmin / S does not change. Hence c*(E, L, m, S) = S f(S |E|, L^2 |E|, m)
    for one function f, and f = 0 on a set transfers to every energy by scaling. L^2 enters as (L sqrt(lam))^2 = lam L^2."""
    return (
        (_lam * _Ss) * (_Ea / _lam) == _Ss * _Ea
        and (_lam * _Lv**2) * (_Ea / _lam) == _Lv**2 * _Ea
    )


# ---------------------------------------------------------------------------------------------
# Part 4. The chain. Each step rests on a named sorry, or is shown above.
# ---------------------------------------------------------------------------------------------


@theorem
def zhao_spatial_existence():
    """Zhao Theorem 1.1: in the spatial problem, for every mass triple (section 4.2: masses arbitrarily fixed)
    and each negative energy, a set A of positive measure of starts whose orbit is collisionless and whose
    inner pair gets arbitrarily close, with the upper limit of the distance positive. Read as stated."""
    return (
        the_alpha_cap_is_always_the_eighty_branch()
        and the_hierarchical_ratio_keeps_the_far_gaps_open()
        and sorry("Zhao CPAM 2015 Theorem 1.1 (arXiv 1308.2484): KAM tori of the K.S.-regularised Hamiltonian meet the collision set transversally; a.e. orbit on them misses it. Read, not rechecked.")
    )


@theorem
def fejoz_planar_existence():
    """Fejoz JDE 175 (2001) Theorem 4.1: planar problem, any masses, a transversally Cantor set of positive Liouville
    measure of Diophantine quasi-periodic punctured tori along which the inner bodies get arbitrarily close infinitely often.
    The statement was read in an excerpt; the proof was not read."""
    return sorry("Fejoz JDE 175 (2001) Thm 4.1 and JDE 183 (2002) Thm 3.5, statements read in excerpts, proofs NOT read. Planar case only.")


@theorem
def those_orbits_are_bounded_collisionfree_and_have_liminf_gap_zero():
    """For an orbit on such a torus: (a) the torus is compact in the regularised space with Q2 != 0, so the positions
    are bounded; (b) far gaps stay open (the ratio theorem above); (c) the inner gap is zero only on a null
    set of orbits (Zhao Lemma 7.4); (d) a forward half-orbit of an irrational linear flow is dense on its ergodic subtorus, so
    it meets every neighbourhood of the collision set transversally met by the torus; (e) t = integral |Q1| dtau diverges.
    Hence liminf_{t -> oo} gmin(t) <= liminf r12(t) = 0."""
    return (
        the_hierarchical_ratio_keeps_the_far_gaps_open()
        and sorry("J3: Kronecker density of forward half-orbits on an ergodic subtorus, and t = integral of |Q1| dtau tends to infinity (time average of |Q1| is positive on the minimal torus)")
    )


@theorem
def positive_measure_of_starts_gives_positive_outer_measure_of_E_L_values():
    """A of positive Liouville measure, (E, L) analytic of rank 2 off an analytic null set (rank 2 at a point
    with p = 0 off central configurations, where dL = q x dp and dE = grad U . dq), so the set of values
    (E, L)(A) has positive outer measure in the plane: otherwise it lies in a Borel null set N and A minus the critical set
    lies in the preimage of N, which is null under a submersion."""
    return sorry("J4: preimage of a Lebesgue null set under a submersion is null, countable cover by charts and Fubini; rank 2 of (E, L) off a null analytic set")


@theorem
def no_floor_function_in_the_spatial_hierarchical_class():
    """Corollary: c*(E, L, m, S) = 0 for (E, L) in a set Lambda of positive outer measure, once S is large
    (larger than the diameter of one orbit of the family; by scale invariance S |E| >= kappa_Z(m) < oo).
    So no function c, positive at every (E, L), is a lower bound for inf gmin over the class."""
    return (
        zhao_spatial_existence()
        and those_orbits_are_bounded_collisionfree_and_have_liminf_gap_zero()
        and positive_measure_of_starts_gives_positive_outer_measure_of_E_L_values()
        and the_floor_problem_depends_on_two_scale_free_numbers()
        and a_pair_spin_that_is_capped_by_the_gap_tends_to_zero_with_it()
    )


@theorem
def no_floor_function_in_the_planar_hierarchical_class():
    """The same in the planar problem, resting on fejoz_planar_existence (proof not read)."""
    return (
        fejoz_planar_existence()
        and those_orbits_are_bounded_collisionfree_and_have_liminf_gap_zero()
        and positive_measure_of_starts_gives_positive_outer_measure_of_E_L_values()
        and the_floor_problem_depends_on_two_scale_free_numbers()
        and a_pair_spin_that_is_capped_by_the_gap_tends_to_zero_with_it()
    )


@theorem
def rational_starts_are_not_reached():
    """What is NOT shown: that some rational start lies in A. A is a positive-measure Cantor-like set of
    KAM tori; a countable dense set can miss it. So the universal statement is refuted for real starts only.
    The rational form is the open statement R: exists a rational start with liminf gmin = 0."""
    return sorry("statement R: a start with rational coordinates on a punctured KAM torus, or any rational start with liminf gmin = 0. Open; no argument here")
