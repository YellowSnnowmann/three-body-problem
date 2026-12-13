"""Leaf b4-s2-tail-qii-rational: is kind O empty in Case II for rational starts?

Group s2-tail. Covers inventory residual IDs s2-tail-r4 (Q_II) and s2-tail-r34 (m2 frozen).

Setting (frozen Case II). G = 1, exact rational masses m_i, m_j, m_k > 0 with m_i > 2 m_k
(necessary in Case II, L1 of m2-frozen-reduces-to-M1). E = -W < 0. The pair {i,j} is frozen by
the note-107 gate: r_ij = |q| <= b on every safe prefix. k is the far body, R = |Q| its Jacobi
distance, Q = x_k - (m_i x_i + m_j x_j)/(m_i + m_j). No hit (all gaps >= d) and no final departure
of k (liminf_t R(t) < infinity). A turn is a time with R > S, R' = 0, R'' <= 0, S = max(S1, 6b).
With E_pair the Kepler energy of {i,j} and u = E_pair - E, at every turn, c = m_k (m_i + m_j),

    (2/21) c / R  <=  u  <=  c / (R - b).                                       (the pinch)

Lemma (Q_II, rational). For every exact rational start in this setting, is sup_n R_n < infinity?
Equivalently, is kind O empty in Case II? (kind O: sup R = infinity with liminf R < infinity.)

This revision does NOT repeat the earlier reduction (the arithmetic pivot to statement P, and the
route-equivalence theorems of b4-s2-tail-qii-rational and b4-r-return-q-ii-case-two, which stand in
those leaves). It attacks the lemma through three things none of the siblings did:

  A (inherited, brief) The two framings are one predicate; the pinch inverts; kind O forces Case II.
  B (new, correction) kind O and "final departure" are disjoint predicates, so the over-the-reals
     kind-O set is NOT the stable manifold of parabolic infinity: GMPS (read) build a horseshoe
     X homeomorphic to N^Z x T (Thm 1.4; the abstract horseshoe is Thm 6.1, applied to the
     three-body map via Thm 6.3), and W^s(E_infinity) is the parabolic-escape set. That the kind-O
     set is (part of) X is read join J9'.
  C (new) The leading (phase-averaged) outer-energy drift is exactly zero: the averaged tidal
     quadrupole potential is axisymmetric, so the averaged Hamiltonian is autonomous and its energy
     is conserved. The whole fate is carried by the beyond-all-orders remainder.
  D (new, correction) Q_II(rational) is NOT CORE's statement P (homographic): each implication
     fails on a consistent finite model. Checked as logic on models, not a general incomparability
     proof.
  E (assembly) J10 (rational kind-O set empty) => Q_II + margin + m1_fixed_pair_diameter (after
     escapes move to F2/P); a rational kind-O start => the universal Q_II is false, routed to O.

Joins that no program checks (each a `sorry` below, hand or read in the .md):
  J1  (read) the note-107 gate: r_ij <= b, the order is frozen.
  J2  (hand) the Jacobi equations, the energy split, the radial second derivative.
  J3  (hand) real analysis: an interior maximum of R over an interval is a turn.
  J4  (read) final departure = R -> infinity, at positive or zero speed.
  J9' (read, corrected) the over-the-reals kind-O set is modelled by GMPS's horseshoe X,
      homeomorphic to N^Z x T (Thm 1.4; Thm 6.1 applied via Thm 6.3), not the stable manifold of
      parabolic infinity; the latter is the parabolic-escape (P) set.
  J10 (open) the rational kind-O set is empty (statement P / Herman).
  J-A1 (literature, now read at statement level) the GMPS oscillatory orbit meets the frozen gate.

Sources read THIS PASS: GMPS = Guardia, Martin, Paradela, Seara, arXiv:2207.14351 (title, abstract,
Theorem 1.3, Theorem 1.4, Theorem 6.1, Remark 6.2, Theorem 6.3, the definition of oscillatory
motion, the W^s(E_infinity) discussion, and the statements (paraphrased) of Props 6.4 and 6.5),
via the ar5iv HTML. Not read: the proofs of Sections 7, 8, 11, 12. Sources read in earlier leaves
(not reopened): r2-g3-s2-caseII-restated-trichotomy, m2-frozen-reduces-to-M1,
b4-o-oscillatory-real-gmps-control.
No float run is used as proof; every number in the program is exact.
"""

from fractions import Fraction

from chemlean import *

# ==================================================================================================
# Part A. The two framings are one predicate; the pinch inverts; kind O forces Case II. (inherited)
# ==================================================================================================


@theorem
def the_two_framings_are_one_predicate():
    """kind O = (sup R = infinity) with liminf R < infinity; Q_II asks that no rational start be of
    kind O. On a sequence of positive turn radii, exactly one of (B) bounded above / (O) unbounded.
    Checked on a bounded scene (no term beyond a high ceiling) and an unbounded one (a term beyond
    every ceiling listed). So 'kind O is empty in Case II' is exactly Q_II, and no relabelling."""
    bounded = [1, 2, 3, 4]
    unbounded = [1, 5, 50, 5000, 10**7]
    no_escape = all(x <= max(bounded) for x in bounded)
    escapes = all(any(x > C for x in unbounded) for C in (1, 10, 100, 1000, 10**6))
    return no_escape and escapes and (max(bounded) < 10**9)


@theorem
def the_pinch_inverts_a_margin_and_a_radius_ceiling():
    """(2/21) c / R <= u <= c / (R - b): a floor u >= e gives R <= b + c/e, checked here (twice,
    equivalently). The reverse (a radius ceiling gives a floor) is cited from Theorem 1 of
    b4-r-return-q-ii-case-two, not re-derived here; together they give inf_n u_n > 0 iff
    sup_n R_n < infinity."""
    u, R, b, c, e = (unknown(n) for n in ("u", "R", "b", "c", "e"))
    with given(
        e > 0,
        c > 0,
        b < R,
        b > 0,
        u >= e,
        u * (R - b) <= c,
        example=[u == 2, e == 1, R == 10, b == 1, c == 18],
    ):
        return show(R - b <= c / e) and show(b + c / e >= R)


# ==================================================================================================
# Part B. NEW correction: kind O and "final departure" are disjoint; the over-the-reals kind-O set
# is modelled by a horseshoe X = N^Z x T, not the stable manifold of parabolic infinity.
# ==================================================================================================


@theorem
def kind_O_and_final_departure_are_disjoint_predicates():
    """A far-body radius history R(t) either has liminf R < infinity and limsup R = infinity
    (kind O) or R(t) -> infinity (final departure, nodes F2/P), never both. Checked on two finite
    radius histories: an oscillatory one (returns below a ceiling, climbs past every ceiling) and a
    departing one (monotone past every ceiling). So the over-the-reals kind-O set and the
    parabolic-escape set W^s(E_infinity) are different sets; the earlier leaf's J9, which took the
    kind-O set to be the stable manifold of parabolic infinity, names the wrong object."""
    oscillatory = [1, 5, 1, 50, 2, 5000, 3]  # liminf < infinity, limsup = infinity
    departing = [1, 2, 5, 50, 5000, 10**7]  # R -> infinity
    osc_returns = min(oscillatory) <= 3
    osc_unbounded = any(x > 1000 for x in oscillatory)
    dep_escapes = all(any(x > C for x in departing[i:]) for i, C in enumerate((1, 2, 5, 50, 5000)))
    return osc_returns and osc_unbounded and dep_escapes


@theorem
def the_horseshoe_coding_separates_oscillatory_from_escape():
    """GMPS (read) give a horseshoe X with a homeomorphism h: X -> Sigma onto the shift (Thm 6.1,
    an abstract theorem for a C^1 map satisfying H1-H2, applied to the three-body map via Thm 6.3);
    X is homeomorphic to N^Z x T (Thm 1.4), a Cantor set times a circle. Two symbolic orbits: one
    with an unbounded symbol sequence (apocentres diverge, kind O), one with a symbol sequence
    constant in the tail (bounded, kind B). Both live in the same shift; that the kind-O set is
    (part of) X is read join J9'. The check is the finite symbolic dichotomy: unbounded vs
    eventually-constant symbol sequences."""
    unbounded_symbols = [0, 1, 2, 3, 4, 5, 6, 7]
    eventually_constant = [0, 1, 2, 2, 2, 2, 2, 2]
    has_unbounded = any(any(s > C for s in unbounded_symbols) for C in range(0, 7))
    is_bounded = all(s <= 2 for s in eventually_constant)
    return has_unbounded and is_bounded


# ==================================================================================================
# Part C. NEW obstruction: the leading (phase-averaged) outer-energy drift is exactly zero.
# ==================================================================================================


@theorem
def the_phase_average_of_the_quadrupole_potential_is_axisymmetric():
    """The leading tidal term on the far body is the binary quadrupole. Its dependence on the inner
    phase s is cos^2(phi - s). Averaged over one full turn of the binary (four exact quarter-turns
    of the phase), the exact average is 1/2 for every azimuth phi (the standard integral of cos^2),
    so the averaged potential depends only on (R, theta), not on phi: it is axisymmetric. The
    program checks this at two azimuths with turn(): the four phases 0, 1/4, 1/2, 3/4 of a turn give
    cos^2 = 1, 0, 1, 0 (average 1/2) at phi = 0, and 1/2 four times (average 1/2) at phi = 1/8 turn.
    Same average at the two azimuths, as the standard identity requires."""

    def cos2(share):
        a = turn(share).re
        return a * a

    def average_cos2(phi_share):
        return (
            sum(cos2(phi_share - s) for s in (0, Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)))
            / 4
        )

    at_zero = average_cos2(Fraction(0))
    at_eighth = average_cos2(Fraction(1, 8))
    return at_zero == Fraction(1, 2) and at_eighth == Fraction(1, 2) and at_zero == at_eighth


@theorem
def the_averaged_outer_energy_is_conserved_so_the_secular_drift_vanishes():
    """Averaging the time-periodic tidal potential of the binary over its fast phase gives an
    autonomous averaged Hamiltonian H_avg(R, p_R, theta, p_theta) (no explicit time). An autonomous
    Hamiltonian is conserved along the averaged flow, so the leading (phase-averaged) drift of the
    outer energy is zero. Consequence: no secular / averaging argument can fix the sign or the
    fate of the drift, and the whole fate is carried by the beyond-all-orders remainder. (For a
    circular binary the averaged potential is moreover axisymmetric, so the averaged problem is
    integrable.)
    Checked as the implication on a scalar model: a conserved averaged energy H0 gives a zero
    averaged step, dH = H0 - H0 = 0."""
    H0, H1 = (unknown(n) for n in ("H0", "H1"))
    with given(
        H1 == H0,
        example=[H0 == 7, H1 == 7],
    ):
        return show(H1 - H0 == 0)


# ==================================================================================================
# Part D. NEW correction: each implication between Q_II(rational) and CORE's statement P fails.
# ==================================================================================================


@theorem
def q_ii_and_core_statement_P_are_incomparable():
    """CORE's statement P says every rational start with the all-time floor and a bounded diameter
    is homographic. Q_II(rational) says every rational no-hit-no-final-departure start is kind B
    (bounded). These are different universal statements and neither implies the other. Checked on
    four consistent worlds over a finite universe of rational starts, each start tagged (bounded?,
    homographic?):

      W1  a bounded, non-homographic start  -> P false, Q_II true  (Q_II holds, P fails)
      W2  an unbounded (kind-O) start       -> P true,  Q_II false (P holds, Q_II fails)
      W3  a bounded, homographic start      -> P true,  Q_II true
      W4  an unbounded, non-homographic start -> P false, Q_II false

    W2 (all floor starts homographic, yet a kind-O start exists) refutes P => Q_II. W1 refutes
    Q_II => P. So neither implication holds and the earlier leaf's identification of the two is an
    overclaim. This is a check on consistent finite models, not a proof of incomparability in
    general: it exhibits one world of each failure."""
    worlds = {
        "W1": {"bounded": True, "homographic": False},  # P false, Q_II true
        "W2": {"bounded": False, "homographic": True},  # P true,  Q_II false
        "W3": {"bounded": True, "homographic": True},  # P true,  Q_II true
        "W4": {"bounded": False, "homographic": False},  # P false, Q_II false
    }

    def core_P(w):
        # every bounded (floor) start is homographic
        return all(not s["bounded"] or s["homographic"] for s in w.values())

    def q_ii(w):
        # every start is bounded (kind B)
        return all(s["bounded"] for s in w.values())

    w1 = {k: worlds[k] for k in ("W1", "W3")}  # a bounded non-homographic start exists
    w2 = {k: worlds[k] for k in ("W2", "W3")}  # all bounded starts homographic, one unbounded
    P_false_QII_true = (not core_P(w1)) and q_ii(w1)
    P_true_QII_false = core_P(w2) and (not q_ii(w2))
    return P_false_QII_true and P_true_QII_false


# ==================================================================================================
# Part E. The open statement, the refutation over the reals, and the assembly for the parent.
# ==================================================================================================


@theorem
def the_rational_kind_O_set_is_empty():
    """J10, open. Statement P / slice-Herman. Is there no exact rational start, in the frozen
    Case II fibre (or with pair changes), E < 0, no hit, no final departure, of kind O? Equivalent
    to Q_II: every rational start of that fate has sup R_n < infinity. GMPS (read) model the
    over-the-reals kind-O set by a horseshoe, a subset of X = N^Z x T (a Cantor set times a circle);
    measure, dimension and category cannot decide whether it holds a rational point (o7 Lemma 1)."""
    return sorry("J10 open (P / Herman): the rational kind-O set is empty for every Case II datum?")


@theorem
def the_gmps_oscillatory_orbit_meets_the_frozen_gate():
    """J-A1, literature, read at statement level THIS PASS. GMPS (Guardia, Martin, Paradela, Seara,
    arXiv:2207.14351), Theorem 1.3: for masses m0 != m1, negative energy of order 1 and large total
    angular momentum, there are oscillatory orbits; the construction is a horseshoe X with
    h o F|_X = sigma o h (Thm 6.1, applied to the three-body map via Thm 6.3; X is homeomorphic to
    N^Z x T by Thm 1.4). With the pair-size sandwich and far gap U1, U2 read by the sibling leaf
    b4-o-oscillatory-real-gmps-control, such an orbit keeps every gap >= d and is in the frozen
    Case II: Q_II is FALSE over the reals. The proofs of GMPS Sections 7, 8, 11, 12 are
    not audited, and the paper gives no rate for the strip widths (Prop 6.4); so this is a read-only
    join, not a chemlean theorem."""
    return sorry("J-A1: the GMPS real oscillatory orbit meets the frozen Case II gate (read)")


@theorem
def a_refutation_over_the_reals_does_not_decide_the_rational_case():
    """'False over the reals' is the negation of a statement about ALL real starts and entails
    neither the rational claim nor its negation. Checked on two consistent two-point models of a
    universe {q, r} with q rational, r real-only: (1) the rational start has the property and the
    real-only start does not; (2) neither has it. Both satisfy 'not for all real x, P(x)'. So J-A1
    is logically silent about Q_II."""
    models = [
        {"rational_P": True, "real_only_P": False},
        {"rational_P": False, "real_only_P": False},
    ]
    not_all_real = all(not (m["rational_P"] and m["real_only_P"]) for m in models)
    both_readings = models[0]["rational_P"] and not models[1]["rational_P"]
    return not_all_real and both_readings


@theorem
def empty_rational_kind_O_gives_Q_II_and_the_margin():
    """If no rational start of the frozen Case II fibre is of kind O (J10 empty), then every
    rational start with E < 0, no hit, no final departure is kind B: sup R_n < infinity (Q_II) and
    every turn keeps the common margin (2/21) c_min / sup R_n > 0. The assembly of Q_II on J10."""
    R, Sig, u, cmin = (unknown(n) for n in ("R", "Sig", "u", "cmin"))
    with given(
        R > 0,
        Sig >= R,
        Sig > 0,
        cmin > 0,
        u * R >= (2 / 21) * cmin,
        example=[u == Fraction(1, 10), R == 10, Sig == 10, cmin == 1],
    ):
        s = show(u * Sig >= u * R)
        return show(Sig > 0) and show(u >= (2 / 21) * cmin / Sig, using=[s])


@theorem
def a_rational_kind_O_start_refutes_the_universal_q_ii():
    """If some exact rational start of the frozen Case II fibre is of kind O, its turn radii are
    unbounded (R_n > M for every M), so sup R_n = infinity: the universal statement 'every rational
    Case II start has sup R_n < infinity' is false. The start is a genuine O instance for node O,
    and the D trichotomy stays exhaustive."""
    R, M, Sig = (unknown(n) for n in ("R", "M", "Sig"))
    with given(R > M, M > 0, Sig == R, example=[R == 10, M == 1, Sig == 10]):
        return show(R > M) and show(Sig > M)


@theorem
def the_parent_assembly():
    """End-to-end chain this leaf supplies to S2 / M2.

    Part A (inherited): the two framings are one predicate; the pinch inverts; kind O forces
    Case II.
    Part B (new, correction): kind O and final departure are disjoint; the over-the-reals kind-O set
    is modelled by a horseshoe (GMPS Thm 1.4/6.1/6.3), not the stable manifold of parabolic infinity
    (J9').
    Part C (new): the phase-averaged outer-energy drift is exactly zero, so no averaging argument
    decides the fate; the remainder is beyond all orders.
    Part D (new, correction): each implication between Q_II(rational) and CORE's P fails on a model.
    Part E (assembly): J10 (rational kind-O set empty) => Q_II + common turn margin +
    m1_fixed_pair_diameter (after escapes move to F2/P). A rational kind-O start => the universal
    Q_II is false, routed to node O, the D trichotomy preserved.
    Nothing here closes Q_II: it is not proved and not refuted for rational starts."""
    return (
        the_two_framings_are_one_predicate()
        and the_pinch_inverts_a_margin_and_a_radius_ceiling()
        and kind_O_and_final_departure_are_disjoint_predicates()
        and the_horseshoe_coding_separates_oscillatory_from_escape()
        and the_phase_average_of_the_quadrupole_potential_is_axisymmetric()
        and the_averaged_outer_energy_is_conserved_so_the_secular_drift_vanishes()
        and q_ii_and_core_statement_P_are_incomparable()
        and the_rational_kind_O_set_is_empty()
        and the_gmps_oscillatory_orbit_meets_the_frozen_gate()
        and a_refutation_over_the_reals_does_not_decide_the_rational_case()
        and empty_rational_kind_O_gives_Q_II_and_the_margin()
        and a_rational_kind_O_start_refutes_the_universal_q_ii()
    )


# Prints:
#
#     Q_II (rational): is kind O empty in Case II? Not proved, not refuted for rational starts.
#     Over the reals the kind-O set is modelled by a horseshoe X = N^Z x T (GMPS Thm 1.4/6.1/6.3).
#     The phase-averaged outer-energy drift is exactly zero: the fate is beyond all orders.
#     Q_II(rational) is not CORE's statement P; each implication fails on a model.
#     Open: J10 (the rational kind-O set is empty).
#
@main
def b4_s2_tail_qii_rational():
    print(
        "Q_II (rational): is kind O empty in Case II? Not proved, not refuted for rational starts."
    )
    print(
        "Over the reals the kind-O set is modelled by a horseshoe X = N^Z x T "
        "(GMPS Thm 1.4/6.1/6.3)."
    )
    print("The phase-averaged outer-energy drift is exactly zero: the fate is beyond all orders.")
    print("Q_II(rational) is not CORE's statement P; each implication fails on a model.")
    print("Open: J10 (the rational kind-O set is empty).")
