"""Leaf b4-x-integration-source-fejoz-zhao: discharge the Fejoz/Zhao inputs of c5-s2tail-A3 and -A4.

Group x-integration (inventory residual r90: "note 179 / Fejoz"). The two literature inputs of the
S2 leaves were read only in excerpts or abstracts before this leaf:

  Z. Lei Zhao, Quasi-periodic almost-collision orbits in the spatial three-body problem,
     Comm. Pure Appl. Math. 68 (2015) / arXiv:1308.2484, Theorem 1.1.
  F. J. Fejoz, Averaging the planar three-body problem in the neighborhood of double inner
     collisions, J. Differential Equations 175 (2001), Theorem 4.1; and
     Quasiperiodic motions in the planar three-body problem, J. Differential Equations 183 (2002),
     Theorem 3.2, Theorem 3.3 and Theorem 3.5.

This leaf reads them in full and puts them into firm statements. It proves no new dynamical theorem:
the KAM statements are read, not rechecked, so they stay named sorries. What the program checks is the
exact algebra the reading needs and, in Part C, the quantifier fact at the centre of the task's claim.

The task's claim, and what the sources actually say (the record this leaf corrects). The task, the A4
adversarial check and CORE-c5-s2tail refutation 8 all say "A4's positive measure is in mass-times-phase
space, so 'for some rational masses' does not follow". Two halves:

  * the STATEMENT of Fejoz 2002 Theorem 3.3 is in P x M (Part D, theorem
    fejoz_2002_theorem_3_3_statement_lives_in_P_times_M): the perturbing region Pi^{...}_eps is an
    open subset of P x M (Definition 2.1), and the abstract says the region is defined "in the direct
    product of the phase and parameter spaces". Read ALONE the statement gives only a positive-measure
    set of masses (Part C), which can miss every rational mass. This half of the task's claim is right.
  * the conclusion "'for some rational masses' does not follow" is WRONG. Fejoz proves Theorem 3.3
    from Theorem 3.2 applied with the parameter h = (a1, a2, c) at fixed masses (Part D, theorem
    the_per_fixed_mass_reading_follows_from_theorem_3_2), and Theorem 3.2 is uniform in h. So at each
    fixed mass there is a positive-measure set of surviving tori; and the mass fibre of the perturbing
    region is nonempty at every mass (Part B). Hence for EVERY rational mass triple a positive-measure
    set of starts survives, and "for some rational masses" DOES follow.

The genuine residual is not the masses but the START: positive measure does not put a rational point on
a Cantor-like union of tori (Part D, a_rational_start_on_a_torus_is_still_open). That is statement R of
c5-s2tail-A3 / A4-rational of c5-s2tail-A4, open.

Note 179 (read in full, all five sections) is node R arithmetic with no link to Fejoz or Zhao; the
residual r90 bundles them. Its own gaps are reported in Part D (note_179_residual).

Joins made by reading (no program here checks them; the full list is in the .md):
  J1. Fejoz 2001 Theorem 4.1 is stated "for any given set of masses"; its promised proof is the 2002
      paper (2001, last paragraph, reference [5]).
  J2. Fejoz 2002 Theorem 3.3 applies Theorem 3.2 with h = (a1, a2, c), the masses held fixed; the
      abstract's "phase and parameter space" names the domain of the perturbing region.
  J3. Zhao, Section 4.2: "the masses m0, m1, m2 are (arbitrarily) fixed". Theorem 1.1 is per fixed mass.
  J4. The persistence step itself (Fejoz Theorem 3.2, Zhao Theorem 6.1) is quoted, not re-derived.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# Part A. The algebra of Zhao's perturbing region P*. These are the numbers the source needs.
# ---------------------------------------------------------------------------------------------

_s0, _s1 = unknown("sigma0", above=0), unknown("sigma1", above=0)
_e = unknown("e2cap", above=0)


@theorem
def the_alpha_cap_is_the_eighty_branch_for_every_mass():
    """Zhao 4.2: alpha_cap = min{(1-e)/80, (1-e)/(2 sigma0), (1-e)/(2 sigma1)}, with the inner-pair
    masses giving sigma0 = m0/(m0+m1), sigma1 = m1/(m0+m1), sigma0 + sigma1 = 1 and each in (0,1).
    For 0 < e < 1 the 80 branch is the least for every mass, so alpha < alpha_cap is exactly
    80 alpha < 1 - e. Whole-line claim over the unknowns; no example is the argument."""
    with given(_s0 + _s1 == 1, _e < 1, example=[_s0 == (1 / 3), _s1 == (2 / 3), _e == (1 / 2)]):
        a1 = show(2 * _s0 < 80)
        a2 = show(2 * _s1 < 80)
        a3 = show((1 - _e) / 80 < (1 - _e) / (2 * _s0))
        a4 = show((1 - _e) / 80 < (1 - _e) / (2 * _s1))
    return a1 and a2 and a3 and a4


_q1, _q2 = unknown("Q1", above=0), unknown("Q2", above=0)
_al = unknown("alpha", above=0)
_sg = unknown("sigma", above=0)


@theorem
def the_hierarchical_ratio_keeps_the_far_gaps_open():
    """Zhao, inside the proof of Lemma A.2: in P*, |Q1|/|Q2| <= 4 alpha / (1 - e2cap); with
    80 alpha < 1 - e2cap this gives |Q1| < |Q2|/20. The third body sits at |Q2 +- sigma Q1| with
    0 < sigma < 1, so those gaps are at least (1 - sigma) |Q2| > 19/20 |Q2| > 0. Hence the only
    gap that can shrink is the inner one. Exact for every positive value."""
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


# ---------------------------------------------------------------------------------------------
# Part B. The lunar (perturbing) region is nonempty at every fixed mass vector. This is what makes
# the per-fixed-mass reading have content for every rational mass triple.
# ---------------------------------------------------------------------------------------------

_m0, _m1, _m2 = unknown("m0", above=0), unknown("m1", above=0), unknown("m2", above=0)


@theorem
def the_lunar_inequality_is_satisfiable_at_every_fixed_mass():
    """Fejoz 2.1: with the outer eccentricity bounded below 1, a sufficient condition for the
    perturbing region is (mu1 + m2) M2 / M1^2 * (a1/a2) < eps, where mu1 = m0 m1/(m0+m1),
    M1 = m0+m1, M2 = m0+m1+m2. For ANY fixed positive mass triple and any eps > 0,
    alpha = eps M1^2 / (2 (mu1+m2) M2) is positive and meets the inequality. So the mass fibre of
    the perturbing region is nonempty at every mass, and the per-fixed-mass reading has content for
    every rational mass triple."""
    with given(_m0 > 0, _m1 > 0, _m2 > 0, _e > 0, example=[_m0 == 1, _m1 == 2, _m2 == 3, _e == 1]):
        M1 = _m0 + _m1
        M2 = _m0 + _m1 + _m2
        mu1 = _m0 * _m1 / (_m0 + _m1)
        mu = (mu1 + _m2) * M2 / M1 ** 2
        alpha = _e * M1 ** 2 / (2 * (mu1 + _m2) * M2)
        r = show(mu * alpha < _e) and show(alpha > 0) and show(mu > 0)
    return r


_aa, _bb = unknown("a", above=0), unknown("b", above=0)
_M = unknown("M", above=0)


@theorem
def the_frequency_map_is_monotone_in_the_axes():
    """Fejoz 3.2's hypothesis needs the frequency map to be a local diffeomorphism. For the two
    Keplerian frequencies nu_j^2 = M_j / a_j^3: if 0 < a < b then b^3 > a^3 > 0, so M/b^3 < M/a^3.
    The squared frequencies are strictly decreasing in their own axes, so the map (a1, a2) -> (nu1,
    nu2) is a local diffeomorphism at fixed masses (its (a1, a2)-block is diagonal with nonzero
    entries). Exact for every positive a, b, M."""
    with given(_aa < _bb, _M > 0, example=[_aa == 1, _bb == 2, _M == 1]):
        a1 = show(_aa ** 3 < _bb ** 3)
        a2 = show(_M / _bb ** 3 < _M / _aa ** 3)
    return a1 and a2


# ---------------------------------------------------------------------------------------------
# Part C. The quantifier model: what "positive measure in P x M" does and does not give. This is the
# exact content of the task's claim, separated into its true half and its false half.
# ---------------------------------------------------------------------------------------------


@theorem
def positive_product_measure_does_not_give_a_nonempty_fibre():
    """A 2 x 2 model of (phase X mass). A surviving set E with |E| = 1 > 0 can have an empty fibre
    at a mass: here the fibre at y = 1 is empty although the total is positive. So the bare reading
    "positive measure in P x M" alone does not give a nonempty mass fibre, and a fortiori does not
    give a positive-measure mass fibre. This is the true half of the task's claim."""
    total = 1
    fibre_y0 = 1
    fibre_y1 = 0
    return show(total > 0) and show(fibre_y1 == 0) and show(fibre_y0 + fibre_y1 == total)


@theorem
def uniformity_in_the_parameter_gives_every_fibre():
    """The other direction. If the surviving set is X x Z (the parameter enters uniformly, as
    Theorem 3.2 gives it: an invariant torus for EVERY parameter in a positive-measure set), then
    |E_y| = |X| for y in Z and 0 otherwise. This is the form that yields a positive-measure fibre at
    every mass, hence at every rational mass. It is what repairs the false half of the task's claim."""
    x_size = 2
    total = x_size
    fibre_y0 = x_size
    fibre_y1 = 0
    return show(total > 0) and show(fibre_y0 == x_size) and show(fibre_y0 + fibre_y1 == total)


# ---------------------------------------------------------------------------------------------
# Part D. The source theorems, carried as named sorries, and the consequence.
# ---------------------------------------------------------------------------------------------


@theorem
def fejoz_theorem_3_2_uniformity_in_the_parameter():
    """Fejoz 2002, Theorem 3.2 (read; proof outline read, not rechecked). A parametrised KAM
    theorem: for a parameter h in a ball B^t_eps (t = p+q), if the frequency map h -> (a0,b0) is a
    local diffeomorphism whose image contains a t-ball, and the perturbation is O(eps^{1+n}), then
    whenever the shifted frequency (a1(h), b1(h)) is Diophantine the Hamiltonian has an invariant
    isotropic p-torus. The Diophantine vectors are full measure, so the set of h with a surviving
    torus has positive measure. THIS UNIFORMITY IN h IS THE ENGINE: it turns "positive measure in
    P x M" into "positive measure at each fixed mass"."""
    return sorry(
        "Fejoz JDE 183 (2002) Theorem 3.2: parametrised KAM theorem, uniform in h. Statement read, "
        "proof outline read; Herman's Theorem 3.1 behind it not re-derived. Not rechecked."
    )


@theorem
def zhao_theorem_1_1_per_fixed_masses():
    """Zhao CPAM 68 (2015) / arXiv:1308.2484, Theorem 1.1 (read: abstract, introduction, sections
    2-7, start of appendix A). In the spatial three-body problem there is a set of positive measure
    of quasi-periodic almost-collision orbits ON EACH negative energy surface; hence positive
    measure in the phase space. Section 4.2 opens "the masses m0, m1, m2 are (arbitrarily) fixed",
    so this is per fixed mass directly, for every mass triple. Read, not rechecked."""
    return (
        the_alpha_cap_is_the_eighty_branch_for_every_mass()
        and the_hierarchical_ratio_keeps_the_far_gaps_open()
        and sorry(
            "Zhao Theorem 1.1: iso-energetic KAM tori of the regularised Hamiltonian meet the "
            "collision set transversally; a.e. orbit of the linear flow on an ergodic torus misses "
            "a codimension >= 2 submanifold. Statement and proof read, not rechecked."
        )
    )


@theorem
def fejoz_2001_theorem_4_1_per_fixed_masses():
    """Fejoz JDE 175 (2001), Theorem 4.1, read VERBATIM: "In the planar three-body problem, for any
    given set of masses, there exists a transversally Cantor set of positive Liouville measure which
    consists of diophantine quasiperiodic punctured tori, such that along its trajectories the two
    inner bodies get arbitrarily close to one another an infinite number of times." The paper names
    the 2002 paper (reference [5]) as the complete proof. "For any given set of masses" is the
    per-fixed-mass form. Statement read verbatim; proof not read."""
    return sorry(
        "Fejoz JDE 175 (2001) Theorem 4.1: per-fixed-mass punctured tori, stated verbatim. Its proof "
        "is Fejoz JDE 183 (2002); the KAM engine there is Theorem 3.2. Not rechecked."
    )


@theorem
def fejoz_2002_theorem_3_3_statement_lives_in_P_times_M():
    """Fejoz JDE 183 (2002), Theorem 3.3, read as STATED: "inside the perturbing region
    Pi^{k+n(tau+4)}_eps: a positive measure of ... tori ... survive". Definition 2.1 puts Pi^k_eps
    in P x M (P the restricted planar phase space, M ~ R^3 the masses), and the abstract says the
    region is defined "in the direct product of the phase and parameter spaces". So the bare statement
    places the positive measure in P x M. Read ALONE it gives only a positive-measure set of masses
    (Part C), which can miss every rational mass. The fixed-mass reading is not in the statement; it
    is in the proof (see the_per_fixed_mass_reading_follows_from_theorem_3_2)."""
    return sorry(
        "Fejoz 2002 Theorem 3.3, statement: positive measure of surviving tori inside Pi^{...}_eps, "
        "Pi a subset of P x M. Statement read; the bare statement is insufficient for fixed masses."
    )


@theorem
def the_per_fixed_mass_reading_follows_from_theorem_3_2():
    """The consequence. Fejoz 2002 proves Theorem 3.3 from Theorem 3.2 applied with p = 2, q = 1 and
    the parameter h = (a1, a2, c) (two semi-major axes and the angular momentum), the masses entering
    F only as fixed coefficients; Fejoz writes "Rather than adjusting the semi major axes, it would be
    possible to adjust the masses of the bodies." So h runs over PHASE coordinates at fixed masses,
    and Theorem 3.2's uniformity in h gives, at each fixed mass, a positive-measure set of surviving
    tori. By Part B the mass fibre is nonempty at every mass. Hence for EVERY rational mass triple a
    positive-measure set of starts survives, and "for some rational masses" DOES follow. The
    combination is by hand (a join), not shown in this program."""
    return (
        fejoz_theorem_3_2_uniformity_in_the_parameter()
        and fejoz_2002_theorem_3_3_statement_lives_in_P_times_M()
        and the_lunar_inequality_is_satisfiable_at_every_fixed_mass()
        and uniformity_in_the_parameter_gives_every_fibre()
    )


@theorem
def a_rational_start_on_a_torus_is_still_open():
    """The genuine residual. Positive measure does not put a RATIONAL START on any of the tori: the
    surviving set is a Cantor-like union of tori and the rationals are countable, so they can miss
    it. Both A3 and A4 name this (statement R of c5-s2tail-A3; A4-rational of c5-s2tail-A4). What
    the sources settle is the rational MASSES, not the rational start."""
    return sorry(
        "statement R of c5-s2tail-A3 / A4-rational of c5-s2tail-A4: a rational start on a "
        "punctured/KAM torus of the Fejoz/Zhao class, with a floor read from the source. Open."
    )


@theorem
def note_179_residual():
    """Note 179 (read in full, all five sections). It is node R arithmetic (the trace of
    v^2 = u(u-1)(u-xi^2) at degree-one primes), with NO link to Fejoz or Zhao. Its unproved inputs:
    the three quoted Sutherland theorems (Hasse, Frobenius on torsion, Chebotarev), proofs unread;
    the reduction at every degree-one prime (not stated in note 124); and, for section 5, FL-eq, SP,
    G131 and note 123. Audited by r2-g6-r-note179-sec1-2, -sec3-4, -sec5."""
    return sorry(
        "note 179: Hasse (Sutherland 18.783 thm 8.3), Frobenius on torsion (18.786 cor 22.2), "
        "Chebotarev (18.785 thm 28.9) - statements read, proofs unread; the every-degree-one-prime "
        "reduction join; the section-5 transfer's FL-eq, SP, G131 and note 123."
    )


@theorem
def the_leaf():
    return (
        the_per_fixed_mass_reading_follows_from_theorem_3_2()
        and zhao_theorem_1_1_per_fixed_masses()
        and fejoz_2001_theorem_4_1_per_fixed_masses()
        and a_rational_start_on_a_torus_is_still_open()
        and note_179_residual()
    )
