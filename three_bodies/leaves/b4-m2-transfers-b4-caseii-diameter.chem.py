"""Leaf b4-m2-transfers-b4-caseii-diameter: Q_II, the Case II bounded-diameter step of M2.

Group `m2-transfers`, residual id m2-transfers-r7.  Serves node M2 of LEAF_B.md.  This revision
supersedes the earlier reduction of the same leaf and does not repeat it.  Run:

    uv run chemlean three_bodies/leaves/b4-m2-transfers-b4-caseii-diameter.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b4-caseii-diameter.chem.py

Setting.  G = 1, positive rational masses, centre of mass at rest, E = -W < 0, hit floor d > 0.
NOHIT(d): the forward solution exists for all t >= 0 and every pair gap is >= d.  NFD: no final
departure, liminf_t Rmax(t) < infinity.  The pair {i,j} has third body k, q = x_j - x_i,
r = |q|, Q = x_k - centre of mass of {i,j}, R = |Q|, c = m_k (m_i + m_j), u = E_pair(i,j) - E.
Case II is 2 W d <= m_i m_j.  A turn is a local maximum of Rmax beyond the section
S = max(S1, 6 b0, 2 b0/delta).  At a turn (2/21) c_min/R <= u <= c_max/(R - b0).  MAC = a common
positive margin at every turn; BR = sup_n R_n < infinity; BD = bounded diameter.  Q_II = kind O
empty in Case II.

WHAT THE PROGRAM CHECKS (exact rational or exact symbolic):

  Part A  the Case II window is the sign of the pair-virial gap; the gate forces m_i > 2 m_k;
          the exact datum (1, 1/2, 1/100), W = 1, d = 1/8 passes the note-107 gate at L = 1.
  Part B  NEW.  The far-passage theorem.  At a turn the outer kinetic energy is |Lo|^2/(2 nu R^2)
          (the Lagrange identity, checked as a polynomial identity); the outer orbit is a bound
          Kepler orbit, so its perihelion is >= h^2/(2M) = Lo^2/(2 nu^2 M); the outer angular
          momentum has the data floor |L| - mr b V; hence the far body's perihelion at a turn is
          >= R_peri := (|L| - mr b V)^2/(2 nu^2 M).  For the exact datum, R_peri > 300 b: the
          "compact passage" is a passage at distance > 300 b, i.e. a far passage.
  Part C  NEW.  The no-state-function-certificate theorem.  Time reversal reverses the turn map
          and keeps u; hence any velocity-even function of the turn state that is non-increasing
          along every step is a first integral of the turn map, so no even state function can be a
          Lyapunov certificate for boundedness.
  Part D  the two-sided margin/radius inversions; the B/O/P partition; the sharp pinch
          104/441; the assembly, whose one per-orbit gap is the far-passage exchange Q_exch.

WHAT IS NOT SHOWN BY THE PROGRAM (named hand joins, complete hand proofs in the .md):

  J1  beyond S the nearest pair is strict and locally constant and no far turn sits on a
      nearest-pair change (b1 section 3; section-and-kink-repair 4.3, 5.1);
  J2  the compact-maximum real analysis that turns the two-sided turn bounds into the B xor O
      dichotomy and "common margin iff B" (b3 Lemma B4; r2-g3 Theorem T);
  J3  under NFD, bounded turn radii give a bounded diameter retaining the NFD constant (b1 s. 5);
  J4  the outer Lagrange identity at a turn, R' = 0 gives |Q'| tangential (hand calculus);
  J_rev  the exact time reversal of the three-body flow maps the turn map to its inverse and
      keeps u (a standard reversing involution of the section);
  S_A1  the conditional no-go of A2 section 4 (literature, GMPS, read in outline only);
  S_QII  the open question: is kind O empty in Case II for exact rational starts?

No float run is used.  Every number checked is an exact rational or a symbolic bound.
"""

from fractions import Fraction

from chemlean import *

# ==========================================================================================
# Named hand joins and the open step.
# ==========================================================================================


@theorem
def J1_the_far_set_is_kink_free_beyond_the_section():
    """Beyond S the nearest pair is unique and locally constant, Rmax = R_k for one fixed far
    body there, and an interior maximum of Rmax above S is a smooth apocentre of one fixed pair.
    Hence no far turn sits on a change of the nearest pair.  Hand proof: b1 section 3 (Lemma F1,
    Corollary F2), quoting section-and-kink-repair Lemmas 4.3 and 5.1."""
    return sorry(
        "J1 hand: beyond S the nearest pair is strict and locally constant, so no far turn sits "
        "on a nearest-pair change (b1 section 3)"
    )


@theorem
def J2_the_turn_dichotomy_from_the_two_sided_bounds():
    """At every far turn (2/21) c_min/R_n <= u_n <= c_max/(R_n - b0); u_n > 0.  Standard
    compact-maximum real analysis then gives exactly one of B or O, and a common turn margin
    holds iff B.  Hand proof: b3 Lemma B4, r2-g3 Theorem T."""
    return sorry(
        "J2 hand real analysis: the compact-maximum dichotomy of the turn sequence from the "
        "two-sided bounds (b3 Lemma B4)"
    )


@theorem
def J3_bounded_turn_radii_give_bounded_diameter_under_NFD():
    """Under NOHIT(d) and NFD, sup_n R_n < infinity iff sup_t Rmax(t) < infinity; the diameter is
    then at most sup_n R_n + b0, and the NFD constant is retained.  Hand proof: b1 section 5
    (J-NFD, K6, K6b), Prop. B4' of b3."""
    return sorry("J3 hand: under NFD, bounded turn radii give a bounded diameter (b1 section 5)")


@theorem
def J4_the_outer_lagrange_identity_at_a_turn():
    """At a turn R' = 0, so Q' is tangential and |Lo| = nu R |Q'|; the kinematic splitting
    nu^2 R^2 |Q'|^2 = nu^2 R^2 R'^2 + |Lo|^2 reduces to K_out = |Lo|^2/(2 nu R^2).  Hand
    calculus (Lagrange's identity; the algebra is also checked in Part C)."""
    return sorry(
        "J4 hand: at a turn R' = 0, so Q' is tangential and K_out = |Lo|^2/(2 nu R^2) "
        "(Lagrange's identity applied to the outer vector)"
    )


@theorem
def J_rev_the_turn_map_is_reversed_by_time_reversal():
    """The exact time reversal rho of the three-body flow (positions fixed, velocities negated)
    maps an apocentre to an apocentre, keeps the total energy and every even function of the turn
    state, and satisfies rho Phi rho = Phi^-1 on the turn section.  Standard reversing involution;
    hand."""
    return sorry(
        "J_rev hand: time reversal reverses the turn map and keeps u (a reversing involution of "
        "the turn section)"
    )


@theorem
def S_A1_no_data_and_flow_proof():
    """Conditional on the GMPS A1 real oscillatory orbit (arXiv 2207.14351; read in outline
    only): for a datum in the A1 region there is a real start of kind O with the same
    (masses, W, L, d).  Hence no proof that a given start is not kind O can use only the
    equations of motion, the Q_II hypotheses and the datum.  Hand logic: A2 section 4.  Nothing
    else in this file rests on it."""
    return sorry(
        "S_A1 (literature, outline only): if the GMPS A1 oscillation exists, no proof from the "
        "data and the flow alone can show a start is not kind O (A2 section 4)"
    )


@theorem
def S_QII_kind_O_is_empty_in_case_II():
    """Open Q_II.  For every exact rational Case II start (m_i > 2 m_k, d > G0,
    2 W d <= m_i m_j, E = -W < 0, no hit, no final departure), is sup_n R_n < infinity?  It is
    neither proved nor refuted here, and no rational start is decided either way."""
    return sorry(
        "Open Q_II: is kind O empty in Case II (2 W d <= m_i m_j) for exact rational starts with "
        "no hit and no final departure?  Neither branch is closed."
    )


# ==========================================================================================
# Part A. The Case II window, the heavy pair member, and the exact datum.
# ==========================================================================================


@theorem
def the_case_two_window_is_the_sign_of_the_virial_gap():
    """2 W d <= m_i m_j is exactly W - m_i m_j/(2d) <= 0 (Case II); 2 W d > m_i m_j is exactly
    W - m_i m_j/(2d) > 0 (Case I).  The Case II window is the half-line d <= a_W = m_i m_j/(2W)."""
    W, d, mi, mj = (unknown(n) for n in ("W", "d", "mi", "mj"))
    with given(W > 0, d > 0, mi > 0, mj > 0, 2 * W * d <= mi * mj):
        nonpos = show(W - mi * mj / (2 * d) <= 0)
        axis = show(mi * mj / (2 * W) > 0) and show(d <= mi * mj / (2 * W))
        return nonpos and axis


@theorem
def the_case_two_window_needs_a_heavy_pair_member():
    """With A = m_j m_k and d W > A (the gate), and 2 W d <= m_i m_j with m_j > 0, one gets
    2 m_k < m_i: the pair {i,j} carries a heavy member (L1 of m2-frozen, re-derived)."""
    W, d, mi, mj, mk, A = (unknown(n) for n in ("W", "d", "mi", "mj", "mk", "A"))
    with given(
        W > 0,
        d > 0,
        mi > 0,
        mj > 0,
        mk > 0,
        A > 0,
        mj * mk == A,
        d * W > A,
        2 * W * d <= mi * mj,
        example=[
            W == 1,
            d == Fraction(1, 8),
            mi == 1,
            mj == Fraction(1, 2),
            mk == Fraction(1, 100),
            Fraction(1, 200) == A,
        ],
    ):
        doubled = show(2 * mj * mk < mi * mj)
        return doubled and show(2 * mk < mi, using=[doubled])


@theorem
def the_exact_case_two_datum_passes_the_gate_at_L_one():
    """Exact rational datum: masses (m_i, m_j, m_k) = (1, 1/2, 1/100), W = 1, d = 1/8, L = 1.
    a_W = 1/4, 2 W d = 1/4 <= m_i m_j = 1/2 (Case II), m_i = 1 > 2 m_k = 1/50, and the note-107
    gate holds at L = 1 (t = 1/2, h = 1): K = 2 W M L^2 exceeds both gate polynomials,
    B^2 D < K, and d > G0.  Exact fractions."""
    mi, mj, mk = Fraction(1), Fraction(1, 2), Fraction(1, 100)
    W, t, h, L, d = Fraction(1), Fraction(1, 2), Fraction(1), Fraction(1), Fraction(1, 8)
    A = mj * mk
    B = mi * (mj + mk)
    M = mi + mj + mk
    K = 2 * W * M * L * L
    D = B + A * t * t
    y1, y2 = t, 1 + h
    p1 = (A / y1 + B) ** 2 * (A * y1 * y1 + B * h * h)
    p2 = (A / y2 + B) ** 2 * (A * y2 * y2 + B * h * h)
    G0 = A / (W * (1 - B * B * D / K))
    return (
        p1 < K
        and p2 < K
        and B * B * D < K
        and d > G0
        and 2 * W * d <= mi * mj
        and mi > 2 * mk
        and mi != mj
    )


# ==========================================================================================
# Part B. NEW.  The far-passage theorem: the outer perihelion floor.
# ==========================================================================================


@theorem
def the_bound_or_parabolic_orbit_perihelion_exceeds_h_over_two_M():
    """For a bound or parabolic Kepler orbit (eccentricity e <= 1) the perihelion
    h^2/(M(1+e)) is at least h^2/(2M).  So a small binding gives a perihelion no smaller than the
    parabolic value h^2/(2M)."""
    h, M, e = (unknown(n) for n in ("h", "M", "e"))
    with given(h > 0, M > 0, e >= 0, e <= 1):
        return show(h * h / (M * (1 + e)) >= h * h / (2 * M))


@theorem
def the_perihelion_is_non_decreasing_in_the_angular_momentum():
    """The perihelion h^2/(M(1+e)) is non-decreasing in h for fixed e <= 1, M > 0."""
    h1, h2, M, e = (unknown(n) for n in ("h1", "h2", "M", "e"))
    with given(h1 > 0, h1 <= h2, M > 0, e >= 0, e <= 1):
        return show(h1 * h1 / (M * (1 + e)) <= h2 * h2 / (M * (1 + e)))


@theorem
def the_outer_angular_momentum_is_at_least_the_total_minus_the_pair_bound():
    """In the plane L = Lp + Lo (scalars), with the pair angular momentum at most w in magnitude
    (Lp <= w), the outer angular momentum obeys Lo >= |L| - w.  With |L| > w it is positive."""
    Lo, Ltot, Lp, w = (unknown(n) for n in ("Lo", "Ltot", "Lp", "w"))
    with given(Lo == Ltot - Lp, Lp <= w, Ltot > w, w >= 0):
        return show(Lo >= Ltot - w) and show(Lo > 0)


@theorem
def the_far_body_perihelion_at_a_turn_has_the_data_floor():
    """The far body's perihelion at a turn is (Lo/nu)^2/(M(1+e)); with Lo >= |L| - w it is at
    least R_peri := (|L| - w)^2/(2 nu^2 M).  Exact symbolic."""
    Lo, Ltot, w, nu, M, e = (unknown(n) for n in ("Lo", "Ltot", "w", "nu", "M", "e"))
    with given(Lo >= Ltot - w, Ltot > w, w >= 0, nu > 0, M > 0, e >= 0, e <= 1):
        return show((Lo / nu) ** 2 / (M * (1 + e)) >= (Ltot - w) ** 2 / (2 * nu**2 * M))


@theorem
def the_exact_case_two_datum_outer_perihelion_floor_exceeds_three_hundred_b():
    """For the exact datum at L = 1: nu = 3/302, M = 151/100, mr = 1/3, b = 17/32,
    V^2 = 468/25 < (22/5)^2, so the pair angular momentum bound mr b V is below 187/240; hence
    Lo >= 53/240 and the outer perihelion floor is 424159/2592 > 300 b.  The far body's closest
    approach to the pair is over 300 times the pair's extent b.  Exact fractions."""
    mi, mj, mk = Fraction(1), Fraction(1, 2), Fraction(1, 100)
    W, d = Fraction(1), Fraction(1, 8)
    mu = mi + mj
    M = mu + mk
    nu = mu * mk / M
    mr = mi * mj / mu
    b = mi * (mj + mk) / (W - mj * mk / d)
    Um = (mi * mj + mi * mk + mj * mk) / d
    V2 = 2 * (Um - W) / mr
    V_ub = Fraction(22, 5)
    pair_momentum_ub = mr * b * V_ub
    Lo_lb = Fraction(1) - pair_momentum_ub
    floor = Lo_lb**2 / (2 * nu**2 * M)
    return (
        V_ub * V_ub > V2
        and pair_momentum_ub == Fraction(187, 240)
        and Lo_lb == Fraction(53, 240)
        and floor == Fraction(424159, 2592)
        and floor > 300 * b
    )


# ==========================================================================================
# Part C. NEW.  No state-function certificate; the Lagrange identity at a turn.
# ==========================================================================================


@theorem
def the_lagrange_identity_in_the_plane():
    """(Q x Q')^2 + (Q.Q')^2 = |Q|^2 |Q'|^2, as an exact polynomial identity.  This is the
    kinematic core of the outer radial identity."""
    x, y, u, w = (unknown(n) for n in ("x", "y", "u", "w"))
    return show((x * w - y * u) ** 2 + (x * u + y * w) ** 2 == (x * x + y * y) * (u * u + w * w))


@theorem
def the_outer_kinetic_energy_at_a_turn_is_angular():
    """At a turn R' = 0, so |Lo| = nu R v with v the outer speed; then K_out = nu v^2/2 =
    Lo^2/(2 nu R^2).  Exact algebra."""
    K, Lo, nu, R, v = (unknown(n) for n in ("K", "Lo", "nu", "R", "v"))
    with given(nu > 0, R > 0, Lo == nu * R * v, nu * v * v / 2 == K):
        return show(Lo * Lo / (2 * nu * R * R) == K)


@theorem
def the_reversal_pairs_a_step_with_its_negative():
    """With rho Phi rho = Phi^-1 and u even, the step change Delta = u(Phi x) - u(x) reverses:
    Delta(rho Phi x) = -Delta(x).  Exact algebra."""
    dx, drx = unknown("dx"), unknown("drx")
    with given(drx == -dx):
        return show(drx + dx == 0)


@theorem
def an_even_monotone_state_function_is_constant_along_the_step():
    """Given V(Phi x) <= V(x) and the reversed inequality V(x) <= V(Phi x) (which follows from the
    same monotonicity at rho x, using that V is even under rho and rho Phi rho = Phi^-1), V is
    constant along the step.  Exact algebra; the two inequalities are the hand join J_rev."""
    a, b = unknown("a"), unknown("b")
    with given(b <= a, a <= b):
        return show(a == b)


# ==========================================================================================
# Part D. The inversions, the partition, the pinch, and the assembly.
# ==========================================================================================


@theorem
def the_margin_radius_inversions():
    """A positive margin floors the turn radius: u >= e > 0 and u (R - b) <= c give
    R <= b + c/e.  A small margin forces a large radius: u R >= (2/21) c and u <= e give
    R >= (2/21) c/e."""
    u, R, b, c = (unknown(n) for n in ("u", "R", "b", "c"))
    with given(u > 0, b < R, b > 0, c > 0, u * (R - b) <= c):
        ceiling = show(b + c / u >= R)
    u2, e, c2, R2 = (unknown(n) for n in ("u2", "e", "c2", "R2"))
    with given(e > 0, c2 > 0, R2 > 0, u2 * R2 >= (2 / 21) * c2, u2 <= e):
        floor = show((2 / 21) * c2 / e <= R2)
    return ceiling and floor


@theorem
def the_B_O_split_is_total_and_exclusive():
    """On the patterns of (sup_n R_n, liminf_n R_n) with liminf <= sup, exactly one of B
    (sup finite), O (sup infinite, liminf finite), P (liminf infinite) holds."""
    inf = "inf"
    patterns = [(2, 2), (inf, 2), (inf, inf)]

    def classes(sup, low):
        return [
            name
            for name, ok in (
                ("B", sup != inf),
                ("O", sup == inf and low != inf),
                ("P", low == inf),
            )
            if ok
        ]

    return all(len(classes(sup, low)) == 1 for sup, low in patterns)


@theorem
def the_sharp_pinch_constant_is_104_over_441():
    """8/9 - 32/49 = 104/441 > 0.  Also 275/686 > 0 and 345/343 > 1 (the other pinch
    constants)."""
    return (
        Fraction(8, 9) - Fraction(32, 49) == Fraction(104, 441)
        and Fraction(104, 441) > 0
        and Fraction(275, 686) > 0
        and Fraction(345, 343) > 1
    )


@theorem
def the_M2_leaf_reduces_to_the_far_passage_exchange():
    """The M2 node is BR (sup_n R_n < infinity) and, under NFD, BD.  The far turns are not
    compact passages: by the far-passage theorem the far body's perihelion floor is an explicit
    data constant, so the exchange from turn to turn is a passage of the outer orbit at distance
    >= R_peri, governed by the tide there.  The classification depends only on whether R_n is
    bounded (an asymptotic property of the whole sequence, invisible to the state at one turn)."""
    return (
        J1_the_far_set_is_kink_free_beyond_the_section()
        and J2_the_turn_dichotomy_from_the_two_sided_bounds()
        and J3_bounded_turn_radii_give_bounded_diameter_under_NFD()
        and J4_the_outer_lagrange_identity_at_a_turn()
        and J_rev_the_turn_map_is_reversed_by_time_reversal()
        and the_far_body_perihelion_at_a_turn_has_the_data_floor()
        and the_outer_kinetic_energy_at_a_turn_is_angular()
        and the_margin_radius_inversions()
        and the_B_O_split_is_total_and_exclusive()
        and the_sharp_pinch_constant_is_104_over_441()
        and an_even_monotone_state_function_is_constant_along_the_step()
    )


@theorem
def the_residual_is_a_rational_point_on_the_parabolic_set():
    """The one per-orbit gap is Q_II, equivalently: no exact rational Case II start lies on the
    outer problem's kind-O set (the parabolic-infty stable set of the outer scattering map).  The
    no-go S_A1 shows a proof cannot use the data and the flow alone; and by the reversal theorem
    no even state function can be the certificate.  Q_II itself is S_QII, open."""
    return (
        the_M2_leaf_reduces_to_the_far_passage_exchange()
        and S_A1_no_data_and_flow_proof()
        and S_QII_kind_O_is_empty_in_case_II()
    )


# Prints:
#
#     b4-m2-transfers-b4-caseii-diameter: far-passage (outer perihelion floor) and
#     no-state-certificate obstructions to Q_II; the exchange over the far passage (Q_exch) is the
#     one open step; no rational start decided.
#
@main
def run():
    print(
        "b4-m2-transfers-b4-caseii-diameter: far-passage (outer perihelion floor) and "
        "no-state-certificate obstructions to Q_II; the exchange over the far passage (Q_exch) "
        "is the one open step; no rational start decided."
    )
