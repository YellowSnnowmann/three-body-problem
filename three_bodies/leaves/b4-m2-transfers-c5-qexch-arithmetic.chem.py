"""Leaf b4-m2-transfers-c5-qexch-arithmetic: Q_exch, the explicit Case I coboundary, and the exact
Case I / Case II arithmetic of a start.

Group m2-transfers, residual id **m2-transfers-r29** (Q_exch, the compact-passage exchange as a
state coboundary).  Serves node M2 of LEAF_B.md.  This file supersedes the earlier reduction of the
same name: it keeps the telescoping identity, Theorem C and the no-sign correction, and records the
Case I arithmetic, an exact-arithmetic coboundary in Case I (the trivial floor => coboundary
direction; it does not close Q_exch).

Setting (the frozen case of r2-g3-s2-caseII-restated-trichotomy).  G = 1, exact rational masses,
E = -W < 0, the pair {i,j} frozen by the note-107 gate, k the far body, R = |Q| its Jacobi
distance.  c = m_k mu, mu = m_i + m_j, d the hit distance, b the gate width, S = max(S1, 6 b).
A turn is a local maximum of R above S.  With E_pair the Kepler energy of {i,j} and
u = E_pair - E the margin, at every turn (2/21) c / R <= u <= c / (R - b).  The step is
D_n = u_{n+1} - u_n.

WHAT THIS PROGRAM CHECKS, exactly (algebra and exact rational arithmetic; no float, no root):

  A. Telescoping.  D_n = u_{n+1} - u_n gives u_N = u_0 + sum D_n exactly (checked at N = 3).
  B. Theorem C, restated: a state function G with |G(x)| <= C u(x)^3 and D = G o Phi - G, together
     with C u_n^2 <= 1/2, forces u_n >= u_0/3 at every turn.
  C. A DATA floor u* > 0 on the turn section -- a constant fixed by the datum, not by the orbit --
     makes G(x) := u(x) - u* a genuine SECTION state coboundary with |G(x)| <= C u(x)^3 and
     C = 1/u*^2.  The step of G is exactly D.  So Q_exch HOLDS at the section level for every datum
     that carries a data floor.  This is the trivial floor => coboundary direction (b8's (B)); it
     does NOT give Q_II, because Theorem C also needs C u^2 <= 1/2, which C = 1/u*^2 cannot meet.
  D. THE EXACT CASE ARITHMETIC.  Case I is delta := W - m_i m_j/(2 d) > 0; Case II is delta <= 0.
     Both are exact predicates.  The trichotomy supplies a DATA floor in Case I (R_n <= R_max for
     every turn, hence u_n >= (2/21) c / R_max) and NO data floor in Case II.  So C and D give:
     Case I  =>  section coboundary with explicit C = (21 R_max / (2 c))^2.  This is the TRIVIAL
     floor => coboundary direction (b8), NOT a route to Q_II: Theorem C also needs C u_n^2 <= 1/2,
     which FAILS here (C u*^2 = 1), and Q_II in Case I is Theorem OI (the floor itself).  Checked on
     two exact data.
  E. The parenthetical "(so it has no step-local sign)" corrected.  Two exact facts: a coboundary
     step OBEYS a step-local MAGNITUDE bound |D| <= C (u_n^3 + u_{n+1}^3); and a coboundary step
     NEED NOT have a sign (an exact positive step).  The no-one-sided-sign LAW is the reversal
     Delta(rho Phi x) = -Delta(x), which holds unconditionally and does NOT use Q_exch.
  F. The strata telescope trivially.  On a homographic (rigid-rotation) start u is constant, so
     D = 0 and G = 0 is a section coboundary with every C.  The classical strata are where the
     exchange telescopes, not where it fails.

WHAT IT DOES NOT CHECK (hand or reading in the .md; each a named `sorry` below):

  - the trichotomy Case I turn bound R_n <= R_max and the floor u_n >= (2/21) c / R_max (its own
    joins J1 to J7);
  - that a rigid rotation has a constant margin (the Lagrange/Euler values are quoted, not here);
  - A1: the GMPS real kind-O orbit (Guardian, Martin, Paradela, Seara; read in outline);
  - the Case II section coboundary, which IS Q_II (open);
  - that the passes are forced onto a rational stratum (statement P; open, false over the reals).

No float run is used as proof.  Every number here is exact.
"""

from fractions import Fraction as Q

from chemlean import *

# ==================================================================================================
# A. The turn differences telescope.  D_n = u_{n+1} - u_n is a definition; its sum is u_N - u_0.
# ==================================================================================================


@theorem
def the_turn_differences_telescope():
    """With D_n = u_{n+1} - u_n for n = 0, 1, 2, one has u_3 = u_0 + (D_0 + D_1 + D_2).  The step
    is a definition, not a law: the identity carries no sign and no bound."""
    u0, u1, u2, u3, D0, D1, D2 = (unknown(n) for n in ("u0", "u1", "u2", "u3", "D0", "D1", "D2"))
    with given(
        u1 - u0 == D0,
        u2 - u1 == D1,
        u3 - u2 == D2,
        example=[
            u0 == 1,
            u1 == Q(9, 8),
            u2 == Q(5, 4),
            u3 == Q(11, 8),
            Q(1, 8) == D0,
            Q(1, 8) == D1,
            Q(1, 8) == D2,
        ],
    ):
        return show(u3 == u0 + (D0 + D1 + D2))


# ==================================================================================================
# B. Theorem C, restated.  A small state coboundary gives a positive floor.
# ==================================================================================================


@theorem
def a_state_coboundary_gives_a_margin():
    """Theorem C.  Suppose |G(x)| <= C u(x)^3 on the turn section, u_{n+1} - u_n = G_{n+1} - G_n,
    and C u_n^2 <= 1/2.  Then w = u - G is constant along the orbit, w_0 >= u_0/2, and
    u_n >= u_0/3.  Two rewrites: the starting margin, then the induction step."""
    u0, G0, C, w = (unknown(n) for n in ("u0", "G0", "C", "w"))
    with given(
        C >= 0,
        u0 > 0,
        w == u0 - G0,
        C * u0**3 >= G0,
        C * u0**2 <= Q(1, 2),
        example=[C == 1, u0 == Q(1, 4), Q(1, 64) == G0, w == Q(15, 64)],
    ):
        base = show(w >= u0 / 2)
    un = unknown("un")
    with given(
        un > 0,
        C >= 0,
        un * (1 + C * un**2) >= u0 / 2,
        C * un**2 <= Q(1, 2),
        example=[C == 1, u0 == Q(1, 4), un == Q(1, 8)],
    ):
        step = show(un >= u0 / 3)
    return base and step


# ==================================================================================================
# C. The new positive step: a DATA floor makes the shifted margin a SECTION state coboundary.
# ==================================================================================================


@theorem
def a_data_floor_gives_a_section_coboundary():
    """The positive step.  If the margin u(x) is bounded below by a constant u* > 0 that is fixed
    by the datum at every turn of the section, then G(x) := u(x) - u* is a state function on the
    WHOLE section with |G(x)| <= C u(x)^3, C = 1/u*^2: both sides are exact.  Shown as the two
    one-sided bounds |G| * u*^2 <= u^3 that make up |G| <= C u^3."""
    u, us = unknown("u"), unknown("u times")
    with given(us > 0, u >= us, example=[u == 1, us == Q(1, 2)]):
        upper = show((u - us) * us**2 <= u**3)
        lower = show((us - u) * us**2 <= u**3)
        return upper and lower


@theorem
def the_shifted_margin_is_a_coboundary():
    """With G(x) := u(x) - u*, the step of G is exactly the step of u: G(x_{n+1}) - G(x_n) =
    u_{n+1} - u_n = D_n.  So a data floor makes D a coboundary of a section state function, not
    merely of a sequence read off the orbit."""
    uc, un, us, Gc, Gn = (unknown(n) for n in ("uc", "un", "us", "Gc", "Gn"))
    with given(
        Gc == uc - us,
        Gn == un - us,
        example=[uc == 1, un == Q(5, 4), us == Q(1, 2), Gc == Q(1, 2), Gn == Q(3, 4)],
    ):
        return show(Gn - Gc == un - uc)


# ==================================================================================================
# D. The exact Case I / Case II arithmetic, and the Case I coboundary constant.
# ==================================================================================================


@theorem
def the_case_split_is_an_exact_predicate():
    """Case I is delta := W - m_i m_j/(2 d) > 0; Case II is delta <= 0.  On the rational Case I
    datum masses (1, 1/2, 1/100), W = 1, d = 1/2: 2 W d = 1 > m_i m_j = 1/2 (Case I) and
    delta = 1/2 > 0.  Both are exact comparisons of rationals; no turn state enters."""
    mi, mj, mk, W, d = (unknown(n) for n in ("mi", "mj", "mk", "W", "d"))
    with given(
        mi == 1,
        mj == Q(1, 2),
        mk == Q(1, 100),
        W == 1,
        d == Q(1, 2),
        example=[mi == 1, mj == Q(1, 2), mk == Q(1, 100), W == 1, d == Q(1, 2)],
    ):
        case_one = show(2 * W * d > mi * mj)
        delta_pos = show(W - mi * mj / (2 * d) > 0)
        return case_one and delta_pos


@theorem
def the_case_two_rational_datum():
    """The A2 datum is in Case II and this is exact: masses (1, 1/2, 1/100), W = 1, d = 1/8 gives
    2 W d = 1/4 <= m_i m_j = 1/2 and delta = 1 - (1/2)/(2 * 1/8) = -1 <= 0, and m_i = 1 > 2 m_k =
    1/50 (necessary in Case II).  No data floor is available from the Case I inequality."""
    mi, mj, mk, W, d = (unknown(n) for n in ("mi", "mj", "mk", "W", "d"))
    with given(
        mi == 1,
        mj == Q(1, 2),
        mk == Q(1, 100),
        W == 1,
        d == Q(1, 8),
        example=[mi == 1, mj == Q(1, 2), mk == Q(1, 100), W == 1, d == Q(1, 8)],
    ):
        case_two = show(2 * W * d <= mi * mj)
        delta_nonpos = show(W - mi * mj / (2 * d) <= 0)
        heavy = show(mi > 2 * mk)
        return case_two and delta_nonpos and heavy


@theorem
def the_case_one_coboundary_constant_is_explicit():
    """Case I floor and constant, exact on the rational datum.  masses (1, 1/2, 1/100), W = 1,
    d = 1/2, b = 17/33, c = m_k (m_i + m_j) = 3/200, delta = 1/2.  The Case I turn floor is
    u* = (2/21) c / R_max with R_max a datum constant; on this datum R_max = 32 M =
    32 * 151/100 = 1208/25, so u* = (2/21) (3/200) / (1208/25) = 1/33824, and
    C = 1/u*^2 = 33824^2 = 1144062976.  These are exact rationals."""
    c, Rmax = unknown("c"), unknown("Rmax")
    with given(
        c == Q(3, 200),
        Rmax == Q(1208, 25),
        example=[c == Q(3, 200), Rmax == Q(1208, 25)],
    ):
        ustar = show(2 * c / (21 * Rmax) == Q(1, 33824))
        C = show(1 / ((2 * c / (21 * Rmax)) ** 2) == 1144062976)
        return ustar and C


# ==================================================================================================
# E. The parenthetical corrected: a magnitude bound, and no sign law.
# ==================================================================================================


@theorem
def a_coboundary_step_has_a_magnitude_bound():
    """Q_exch DOES give a step-local MAGNITUDE bound: if the coboundary is small, |G| <= C u^3 at
    the two ends, then |D| = |G_{n+1} - G_n| <= C (u_n^3 + u_{n+1}^3).  So the exchange is not
    free of step-local content; it is free only of a step-local SIGN."""
    Gc, Gn, C, uc, un = (unknown(n) for n in ("Gc", "Gn", "C", "uc", "un"))
    with given(
        C >= 0,
        Gn <= C * un**3,
        -Gn <= C * un**3,
        Gc <= C * uc**3,
        -Gc <= C * uc**3,
        example=[C == 1, uc == Q(1, 4), un == Q(1, 4), Gc == Q(1, 64), Gn == Q(1, 64)],
    ):
        up = show(Gn - Gc <= C * (un**3 + uc**3))
        dn = show(Gc - Gn <= C * (un**3 + uc**3))
        return up and dn


@theorem
def a_coboundary_step_can_be_positive():
    """A coboundary step is NOT sign-free.  Exact datum: u_0 = 1, G_0 = 0, u_1 = 9/8, G_1 = 1/8.
    Then D_0 = G_1 - G_0 = 1/8 > 0 while |G_1| = 1/8 <= 1 * u_1^3 = 729/512.  So the step is
    positive and the coboundary is small: the implication '(coboundary) so (no step-local sign)'
    fails, because a single step may be one-signed."""
    u0, u1, G0, G1, C = (unknown(n) for n in ("u0", "u1", "G0", "G1", "C"))
    with given(
        u0 == 1,
        u1 == Q(9, 8),
        G0 == 0,
        Q(1, 8) == G1,
        C == 1,
        example=[u0 == 1, u1 == Q(9, 8), G0 == 0, Q(1, 8) == G1, C == 1],
    ):
        positive = show(G1 - G0 > 0)
        small = show(C * u1**3 >= G1)
        return positive and small


@theorem
def the_reversal_no_sign_law():
    """The genuine no-one-sided-sign LAW, unconditionally.  With rho the reversal, rho Phi rho =
    Phi^-1 and u o rho = u, so Delta(rho Phi x) = -Delta(x) at every state with a next turn.
    Hence if Delta >= 0 held at every state then Delta = 0.  This is a statement about the map
    Phi and does NOT use Q_exch."""
    D = unknown("D")
    with given(D >= 0, D == -D, example=[D == 0]):
        return show(D == 0)


# ==================================================================================================
# F. The strata telescope trivially.
# ==================================================================================================


@theorem
def a_rigid_rotation_has_zero_step():
    """On a homographic (rigid-rotation) start the pair configuration is constant up to rotation,
    so the margin u is constant: u_1 = u_0 gives D = 0, and G = 0 is a section coboundary
    (0 <= C (u_0^3 + u_1^3) for every C >= 0).  The classical rational strata are where the
    exchange telescopes, not where it fails."""
    u0, u1, D, C = (unknown(n) for n in ("u0", "u1", "D", "C"))
    with given(
        u0 > 0,
        u0 == u1,
        u1 - u0 == D,
        C >= 0,
        example=[u0 == Q(5, 4), u1 == Q(5, 4), D == 0, C == 1],
    ):
        zero = show(D == 0)
        small = show(C * (u0**3 + u1**3) >= 0)
        return zero and small


# ==================================================================================================
# The named sorry steps: the imported joins, the literature input, and the open statements.
# ==================================================================================================


@theorem
def the_case_one_turn_floor_is_a_data_constant():
    """The imported Case I floor (r2-g3-s2-caseII-restated-trichotomy section 8.3, on its joins
    J1 to J7): for a frozen Case I orbit (delta > 0), every turn has R_n <= R_max, a datum
    constant, and so u_n >= (2/21) c / R_max.  Since the bound holds at every turn of every such
    orbit, u* := (2/21) c / R_max is a DATA floor on the turn section.  Not re-derived here."""
    return sorry(
        "Case I turn bound: every turn of a frozen Case-I orbit has R_n <= R_max and"
        " u_n >= (2/21) c / R_max.  Imported from the trichotomy leaf; its joins J1-J7 not redone"
    )


@theorem
def a_homographic_start_has_a_constant_margin():
    """A rigid-rotation (homographic) start has u = E_pair - E constant, so D = 0 identically.
    The Lagrange value u = 5/4 and the Euler value u = 9/16 of the symmetric rigid rotations are
    read from r2-g3-s2-margin-as-state-function section 4; not re-derived here."""
    return sorry(
        "homographic start has a constant pair margin: configuration constant up to rotation, so"
        " E_pair is constant.  Read from r2-g3-s2-margin-as-state-function; not re-derived"
    )


@theorem
def a_gmps_real_kind_o_orbit_exists():
    """A1.  Guardia, Martin, Paradela and Seara (arXiv 2207.14351) construct a real planar orbit
    of kind OS+ at negative energy and large angular momentum.  Read only through
    c5-s2tail-A2 / b4-o-oscillatory-real-case-split, whose readings of GMPS are partial.  Used
    ONLY for the refutation over the reals; nothing about a rational start rests on it."""
    return sorry(
        "A1 literature join: GMPS give a real kind-O orbit in the frozen Case II (masses"
        " (1, 1/2, 1/100), W = 1, d = 1/8).  Read in outline, not in the paper"
    )


@theorem
def q_two_is_false_over_the_reals_from_a1():
    """Conditional on A1: the A2 real orbit meets every hypothesis of Q_II with sup R = infinity,
    so Q_II is false over the reals for that datum.  Reading and logic join, not a program
    result."""
    return sorry(
        "conditional on A1: the c5-s2tail-A2 real orbit is in the frozen Case II and has"
        " sup R = infinity, so Q_II is false over the reals for that datum"
    )


@theorem
def the_case_two_section_coboundary_is_q_two():
    """The Case II section coboundary (Q_exch, residual m2-transfers-r29).  Outside Case I there
    is no data floor: the pointwise bound u >= (2/21) c / R has infimum 0 on the section, so the
    construction of part C gives nothing.  A section-level coboundary with one constant C would
    force, by b8's (C), the uniform floor u_n^2 >= 1/C on every orbit through the section, i.e.
    Q_II itself.  (Theorem C / part B is NOT the tool here: its extra hypothesis C u_n^2 <= 1/2
    is unavailable for a section constant, and the floor it would deliver is u_n >= u_0/3 only
    under a per-orbit constant, not across the section.)  It is OPEN for rational starts and
    false over the reals if A1 holds.  Not closed here."""
    return sorry(
        "open Q_exch in Case II: a section state coboundary G with |G| <= C u^3 gives Q_II"
        " (b8's (C): u_n^2 >= 1/C), is false over the reals if A1 holds, and is undecided for"
        " rational starts"
    )


@theorem
def the_passes_are_forced_to_a_specific_rational_stratum():
    """The lemma's second disjunct read as a stratum: if the exchange fails to telescope, are the
    passes forced onto a specific rational stratum?  Not established, and false over the reals:
    the A2 kind-O orbit is hierarchical, not collinear, isosceles or homographic.  For a rational
    start this is statement P of CORE-c5-s2tail (under C3*, class-K certificates decide exactly
    the homographic starts), open.  Named open."""
    return sorry(
        "open and false over the reals: failure of the exchange to telescope is equivalent on the"
        " orbit to inf u_n = 0 (b8's (E), join J-B8), a dynamical condition, not an algebraic"
        " stratum"
    )


@theorem
def is_kind_O_empty_in_case_II():
    """Q_II (residual m2-transfers-r3), the parent.  Open for exact rational starts: neither a
    proof (the Case II section coboundary) nor an exact rational kind-O start is produced.  Not
    closed here."""
    return sorry(
        "open Q_II for exact rational starts: the positive branch (the section coboundary) and the"
        " negative branch (an exact rational kind-O start) are both undecided"
    )


@theorem
def the_qexch_arithmetic_verdict():
    """The leaf.  Clause (a) Q_exch: the Case-I floor writes as a section coboundary
    G(x) = u(x) - (2/21) c / R_max with C = (21 R_max / (2 c))^2 -- the trivial floor => coboundary
    direction of b8, NOT a route to Q_II (Theorem C's extra hypothesis C u_n^2 <= 1/2 fails, since
    C u*^2 = 1).  The residue is exactly Case II, where the section coboundary is Q_II (open).
    Clause (b): corrected (part E) -- a magnitude bound holds, a sign does not, and the no-sign LAW
    is the unconditional reversal.  Clause (c): the exhaustive dichotomy is Case I (telescopes,
    Q_II) versus Case II (Q_II-rat), not 'telescopes versus a stratum' (part F)."""
    return (
        the_turn_differences_telescope()
        and a_state_coboundary_gives_a_margin()
        and a_data_floor_gives_a_section_coboundary()
        and the_shifted_margin_is_a_coboundary()
        and the_case_split_is_an_exact_predicate()
        and the_case_two_rational_datum()
        and the_case_one_coboundary_constant_is_explicit()
        and a_coboundary_step_has_a_magnitude_bound()
        and a_coboundary_step_can_be_positive()
        and the_reversal_no_sign_law()
        and a_rigid_rotation_has_zero_step()
        and the_case_one_turn_floor_is_a_data_constant()
        and a_homographic_start_has_a_constant_margin()
        and a_gmps_real_kind_o_orbit_exists()
        and q_two_is_false_over_the_reals_from_a1()
        and the_case_two_section_coboundary_is_q_two()
        and the_passes_are_forced_to_a_specific_rational_stratum()
        and is_kind_O_empty_in_case_II()
    )


# Prints:
#
#     b4-m2-transfers-c5-qexch-arithmetic: Q_exch, the explicit Case I coboundary, and the exact
#     Case I / Case II arithmetic of a start
#
@main
def b4_m2_transfers_c5_qexch_arithmetic():
    print(
        "b4-m2-transfers-c5-qexch-arithmetic: Q_exch, the explicit Case I coboundary,"
        " and the exact Case I / Case II arithmetic of a start"
    )
