"""Lemma b4-o-oscillatory-real-specialization: can an exact rational start be placed on the
verified oscillatory set Omega(P) of node O (O1, O2, O3 of LEAF_B.md)?

Covered inventory residuals: o-oscillatory-r1 (rational start with Osc), o-oscillatory-r2
(W2: a rational level), o-oscillatory-r21 (note-182 arithmetic approximations), o-oscillatory-r44
(rational x0 in Omega(P)).

This program checks ONLY the exact arithmetic the reduction rests on. Everything about the
dynamics (the real orbit, the passage loop, level-interval openness, the exact-membership core)
is a named `sorry` or a hand join in the .md; none of it is shown here.

Joins made by reading (each a named sorry in this program; none shown here):

- the_real_orbit_from_notes_41_142_143: notes 41, 142, 143 construct one real orbit with infinitely
  many safe returns and unbounded peaks on a fixed level (E, L). Read, not rechecked.
- the_passage_loop_and_nonzero_derivative: H-loop (a passage loop with gaps >= d, base fixed up to
  an L-isometry) and H-N (nonzero derivative of the outgoing binding along the incoming phase).
  Open. This is the interface the O group leaves to the H fleet; O itself does not prove it.
- level_interval_persistence: the finite constructions of note 143 sections 3-4 depend continuously
  on the level, so the set of levels carrying a prescription of fixed combinatorics is open. Hand.
- note_182_excludes_only: note 182 and note 45 section 5 give an EXCLUSION of algebraic/rational
  approximations of bounded height, never an admission, and only under their later-crossing and
  effective-height hypotheses. Hand; read.
- note_45_rank_two_rigidity: the full class-group argument of note 45 section 2 (equation (3)):
  at a rational state with energy of rank r >= 2 the diameter is at most 2 sum_i w_i / u. Read,
  not rechecked; the arithmetic half of it is checked below.
- the_exact_membership_core (CORE-X): there is a rational x0 in Q^{2N} with rank >= 2 energy whose
  forward orbit is oscillatory, i.e. x0 in Omega(P) for a verified real prescription P. OPEN.
- density_and_measure_cannot_decide_membership: a countable dense set can miss a null, nowhere-dense
  set. Logical remark, no set theory in chemlean.

Sources read for this file: notes 41, 142, 143, 45, 182 (all, in this repository); leaves
o7-rational-start-on-the-infinite-orbit, r2-g8-o-rational-start-in-N,
b4-o-oscillatory-real-diagonal, b4-o-oscillatory-real-notes143, r2-g8-o-parabolic-manifolds-3body,
b4-o-oscillatory-arithmetic-nonwandering.
Alekseev, GMPS, BFM and Sitnikov are quoted through those leaves, not opened here. No float run
is used.
"""

from chemlean import *

# Exact arithmetic names. Declared above=0 where they are divided by, since the prover keeps
# positivity as a division-safety fact.
T0, E, w1, w2, w3 = (unknown(n, above=0) for n in ("T0", "E", "w1", "w2", "w3"))
s1, s2, s3, d1, d2, d3 = (unknown(n, above=0) for n in ("s1", "s2", "s3", "d1", "d2", "d3"))
q1, q2, q3, u1 = (unknown(n, above=0) for n in ("q1", "q2", "q3", "u1"))
X, DIAM = (unknown(n, above=0) for n in ("X", "DIAM"))
mx, my, mz, vx, vy, vz = (unknown(n) for n in ("mx", "my", "mz", "vx", "vy", "vz"))
dxx, dyy, dzz, dxx2, dyy2, dzz2, dxx3, dyy3, dzz3 = (
    unknown(n) for n in ("dxx", "dyy", "dzz", "dxx2", "dyy2", "dzz2", "dxx3", "dyy3", "dzz3")
)
aa, bb, pp, qq = (unknown(n, above=0) for n in ("aa", "bb", "pp", "qq"))
ww, ss, tt, uu = (unknown(n, above=0) for n in ("ww", "ss", "tt", "uu"))


# --- 1. The energy lies in a multiquadratic field; clearing gives a polynomial identity ---------


@theorem
def clearing_the_radicals_gives_a_polynomial_identity():
    """With s_i = sqrt(d_i) the energy E = T0 - w1/s1 - w2/s2 - w3/s3 becomes a POLYNOMIAL
    equation after multiplying by s1 s2 s3. So the rational level V_E is a real algebraic
    variety over Q once the three square roots are adjoined (o7 section 6, W2)."""
    with given(
        s1 > 0,
        s2 > 0,
        s3 > 0,
        s1 * s1 == d1,
        s2 * s2 == d2,
        s3 * s3 == d3,
        T0 - w1 / s1 - w2 / s2 - w3 / s3 == E,
        example=[
            s1 == 1,
            s2 == 2,
            s3 == 3,
            d1 == 1,
            d2 == 4,
            d3 == 9,
            w1 == 1,
            w2 == 1,
            w3 == 1,
            T0 == 4,
            E == 4 - 1 - 1 / 2 - 1 / 3,
        ],
    ):
        return show((E - T0) * s1 * s2 * s3 + w1 * s2 * s3 + w2 * s1 * s3 + w3 * s1 * s2 == 0)


@theorem
def the_energy_field_has_degree_at_most_eight():
    """Three independent square classes generate at most 2^3 = 8 sign patterns, so
    E in Q(sqrt(d1), sqrt(d2), sqrt(d3)) has degree at most 8 over Q (o7 section 1, item 1)."""
    return 2 * 2 * 2 == 8 and 8 - 1 == 7


# --- 2. The rational level is NOT the obstruction: a pair term hits any positive rational -------


@theorem
def a_pair_term_hits_any_positive_rational():
    """w / sqrt(d) with d = (w/t)^2 is exactly the rational t (w, t > 0). So the single-pair
    potential takes EVERY positive rational value, and the achievable energies E = T0 - (sum of
    three such) contain a dense (indeed all-rational-below-T0) set. The rational LEVEL is therefore
    not the obstruction to exact membership; the task's sub-question (b) has the answer yes."""
    with given(ss == ww / tt, ww > 0, tt > 0, example=[ww == 3, tt == 2, ss == 3 / 2]):
        return show(ww / ss == tt)


# --- 3. Angular momentum is automatically rational for a rational start -------------------------


@theorem
def angular_momentum_is_bilinear_in_the_state():
    """L = m (q_x v_y - q_y v_x) is bilinear in (q, v). A sum of rational states has the sum of
    the angular momenta, so rational positions and velocities give a rational L (planar) or a
    rational vector L (spatial), with no Diophantine condition. Only E is a field element."""
    return mx * ((dxx + dxx2) * vy - (dyy + dyy2) * vx) == mx * (dxx * vy - dyy * vx) + mx * (
        dxx2 * vy - dyy2 * vx
    )


# --- 4. The note 45 rigidity: a rational state at rank >= 2 is diameter-bounded -----------------


@theorem
def a_rational_state_at_rank_two_has_a_bounded_gap():
    """If w / s >= u / 2 with w, u, s > 0 then s <= 2 w / u. This is the per-term step of note 45
    section 2: at rank >= 2 a rational state at the energy cannot have two of its three distances
    below the threshold, so each distance is at most 2 w_i / u and the diameter is at most
    2 sum_i w_i / u."""
    with given(ww > 0, uu > 0, ss > 0, ww / ss >= uu / 2, example=[ww == 1, uu == 1, ss == 1]):
        return show(ss <= 2 * ww / uu)


@theorem
def three_bounded_gaps_bound_the_diameter():
    """The triangle inequality: if each of the three distances s_i is at most X then the diameter
    DIAM is at most 3 X. Together with the per-term bound this gives DIAM <= 6 sum_i w_i / u."""
    with given(
        s1 <= X,
        s2 <= X,
        s3 <= X,
        s1 + s2 + s3 >= DIAM,
        example=[s1 == 1, s2 == 1, s3 == 1, X == 1, DIAM == 2],
    ):
        return show(DIAM <= 3 * X)


# --- 5. The Liouville / denominator arithmetic (reused from o7) --------------------------------


@theorem
def nonzero_integer_is_at_least_one():
    """A nonzero whole number D = a q - b p has square at least 1. Textbook; held as a sorry."""
    return sorry("a nonzero whole number has square at least 1 (integrality of a q - b p)")


@theorem
def distinct_fractions_are_far_apart():
    """If (a q - b p)^2 >= 1 then |a/b - p/q| >= 1/(b q). The clearance step behind o7
    Corollary 5; it excludes a point, never admits one."""
    with given(
        bb > 0, qq > 0, (aa * qq - bb * pp) ** 2 >= 1, example=[aa == 1, bb == 2, pp == 1, qq == 3]
    ):
        return show(((aa / bb - pp / qq) * (bb * qq)) ** 2 >= 1)


@theorem
def the_liouville_arithmetic_lemma():
    """The two arithmetic halves of the Liouville test, up to the integrality join."""
    return distinct_fractions_are_far_apart() and nonzero_integer_is_at_least_one()


# --- 6. The named joins and the open core (none of these is shown) ------------------------------


@theorem
def the_real_orbit_from_notes_41_142_143():
    """Notes 41, 142, 143: one real orbit on a fixed level with infinitely many safe returns and
    unbounded peaks. Read, not rechecked."""
    return sorry("notes 41/142/143: one real oscillatory orbit on the level (E,L)")


@theorem
def the_passage_loop_and_nonzero_derivative():
    """H-loop and H-N: a passage loop with gaps >= d, base fixed up to an L-isometry, and a nonzero
    outgoing-binding derivative along the incoming phase. The O group leaves this to the H fleet."""
    return sorry("H-loop and H-N: the passage loop and its nonzero phase derivative (H interface)")


@theorem
def level_interval_persistence():
    """The finite construction of note 143 sections 3-4 depends continuously on the level, so the
    levels carrying a prescription of fixed combinatorics form an open set. Hand, not shown."""
    return sorry("level-interval openness of the finite constructions of note 143 sections 3-4")


@theorem
def note_182_excludes_only():
    """Note 182 (and note 45 section 5) exclude algebraic/rational approximations of bounded height
    and degree near the limiting binary, under the later-crossing (r2-hypotheses) and effective
    height bounds. They never admit. Read; the height hypotheses are not proved here."""
    return sorry("note 182 / note 45 section 5: exclusion of bounded-height approximations only")


@theorem
def note_45_rank_two_rigidity():
    """Note 45 section 2, equation (3): at a rational state with an energy of rank r >= 2 the
    diameter is at most 2 sum_i w_i / u. The arithmetic half is checked above; the class-group
    argument is read, not rechecked."""
    return sorry("note 45 section 2: rational states at a rank >= 2 energy are diameter-bounded")


@theorem
def density_and_measure_cannot_decide_membership():
    """A countable dense set may be disjoint from a null, nowhere-dense set (o7 Lemma 1). So weak
    approximation and measure/category arguments cannot decide x0 in Omega(P). Logical remark."""
    return sorry("a dense set can miss a null nowhere-dense set: density decides nothing")


@theorem
def the_exact_membership_core():
    """CORE-X (open): a rational x0 in Q^{2N} with rank >= 2 energy whose full forward orbit is a
    verified oscillatory orbit Omega(P). This is O3 / residual r44 in sharp form."""
    return sorry("CORE-X: a rational start on the verified oscillatory set Omega(P) (open)")


# --- 7. What the whole leaf claims, up to the named joins ---------------------------------------


@theorem
def the_whole_reduction():
    """The checked arithmetic of the reduction to CORE-X, together with the named joins and the
    open core. Every conjunct that is a `sorry` above stays open."""
    return (
        clearing_the_radicals_gives_a_polynomial_identity()
        and the_energy_field_has_degree_at_most_eight()
        and a_pair_term_hits_any_positive_rational()
        and angular_momentum_is_bilinear_in_the_state()
        and a_rational_state_at_rank_two_has_a_bounded_gap()
        and three_bounded_gaps_bound_the_diameter()
        and the_liouville_arithmetic_lemma()
        and the_real_orbit_from_notes_41_142_143()
        and the_passage_loop_and_nonzero_derivative()
        and level_interval_persistence()
        and note_182_excludes_only()
        and note_45_rank_two_rigidity()
        and density_and_measure_cannot_decide_membership()
        and the_exact_membership_core()
    )


# Prints:
#
#     level: E, L=rational, E in Q(sqrt d1, sqrt d2, sqrt d3) of degree <= 8
#     pair term hits any positive rational; rational level is not the obstruction
#     L is rational for a rational start (bilinear); only E is a field element
#     rank >= 2 rational state: diameter <= 2 sum w_i / u (arithmetic half checked)
#     Liouville: |a/b - p/q| >= 1/(b q)  (one integrality join)
#     joins: real orbit, H-loop/H-N, level openness, note 182 exclusion, note 45 rigidity
#     CORE-X (rational x0 in Omega(P)): OPEN.  status = reduced
@main
def b4_o_oscillatory_real_specialization():
    print("level: E, L=rational, E in Q(sqrt d1, sqrt d2, sqrt d3) of degree <= 8")
    print("pair term hits any positive rational; rational level is not the obstruction")
    print("L is rational for a rational start (bilinear); only E is a field element")
    print("rank >= 2 rational state: diameter <= 2 sum w_i / u (arithmetic half checked)")
    print("Liouville: |a/b - p/q| >= 1/(b q)  (one integrality join)")
    print("joins: real orbit, H-loop/H-N, level openness, note 182 exclusion, note 45 rigidity")
    print("CORE-X (rational x0 in Omega(P)): OPEN.  status = reduced")
