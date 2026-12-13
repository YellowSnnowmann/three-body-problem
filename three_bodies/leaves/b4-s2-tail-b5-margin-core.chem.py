"""Leaf b4-s2-tail-b5-margin-core: the B5 margin core of S2/M2, restated and proved.

Group s2-tail (S2 compact encounters and infinite tails), inventory residual s2-tail-r17
(the B5 margin core). Kind: reduction, with the three claims proved modulo the hand joins of the
.md (real analysis) and two reading joins. Program companions the .md proof.

G = 1, exact rational masses m_1, m_2, m_3 > 0, exact rational start, E = -W < 0 (e := W),
a fixed hit distance d, NOHIT(d) (every gap >= d for all t >= 0, so the motion is analytic).

    P = m_1 m_2 + m_1 m_3 + m_2 m_3,        b_0 = P / W,        S_1 = 8 P / e,
    S >= max(S_1, 6 b_0, 2 b_0 / delta),   delta = min over ordered pairs m_a/(m_a+m_b).

For a nearest pair {i,j} with far body k: q = x_j - x_i, r = |q|, Y = x_k - cm_{ij}, R = |Y|,
B_k = m_k (m_i + m_j), B_min <= B_k <= B_max over the three far-body choices,
u = E_pair(i,j) - E. A far turn is a time with R > S, R' = 0, R'' <= 0 for that fixed pair;
R_n, u_n are the values there. Sigma = sup_n R_n.

What the program checks: the exact arithmetic and order logic of every step of the three claims.
What it does NOT check, and the .md proves by hand: the far-set topology (J1), the Jacobi radial
equation and the turn bound (J2), the interior-maximum calculus (J3). What it reads: the
definitions NOHIT/NFD/far set/turn (J4) and the identification of the program's symbols with the
physical quantities (J5). The interface items NB(d,S1), ID and the S1 turn-margin feed are NOT
claims of this lemma: they are named in the .md and owned by other leaves. No sorry appears here.
"""

from fractions import Fraction as Q  # F is fluorine in chemlean

from chemlean import *


@theorem
def the_nearest_gap_is_at_most_b0():
    """(N) at every time g <= b_0 = P/e, with e = W. From U = W + T >= W and U <= P/g the gap
    bound is free: no gate, no hit distance, no history."""
    gap, en, pp = (unknown(n, above=0) for n in ("gap", "e", "P"))
    with given(gap * en <= pp, en > 0):
        return show(gap <= pp / en)


@theorem
def a_far_time_has_a_strict_nearest_pair():
    """Claim (i), first half (B5 Lemma 3.1). With r = g <= P/e and R >= S >= 8 P/e we get
    R >= 8 r, so the two other gaps d_ik, d_jk >= R - r >= 7R/8 > r: the nearest pair {i,j} is
    strict. Gaps and R are continuous, so it stays strict nearby: the pair is locally constant."""
    gap, gapr, en, pp = (unknown(n, above=0) for n in ("g", "r", "e", "P"))
    sec, rad = unknown("S", above=0), unknown("R", above=0)
    dik, djk = unknown("dik", above=0), unknown("djk", above=0)
    with given(
        gap * en <= pp,
        gapr == gap,
        sec >= 8 * pp / en,
        rad >= sec,
        dik >= rad - gapr,
        djk >= rad - gapr,
        example=[gap == 1, gapr == 1, en == 1, pp == 1, sec == 8, rad == 8, dik == 7, djk == 7],
    ):
        a1 = show(rad >= 8 * gapr)
        a2 = show(rad - gapr >= 7 * rad / 8)
        a3 = show(rad - gapr > gapr)
        a4 = show(dik > gapr)
        a5 = show(djk > gapr)
    return a1 and a2 and a3 and a4 and a5


@theorem
def the_sharp_far_turn_edge_is_104_over_441():
    """Claim (ii)/(iii), the far-turn edge (B2 / K3 section 3). The potential edge is 8/9 of B/R and
    the kinetic edge is 32/49 of B/R, so the exact constant is 8/9 - 32/49 = 104/441, positive."""
    return show(Q(8, 9) - Q(32, 49) == Q(104, 441)) and show(Q(8, 9) > Q(32, 49))


@theorem
def the_two_margin_constants_agree():
    """The weak constant 2/21 (from R >= 6 b_0, the frozen leaf (L)) lies below the sharp far-turn
    constant 104/441: 2/21 = 42/441 <= 104/441. Both are the same pinch; the sharp one is used."""
    return show(Q(2, 21) <= Q(104, 441)) and show(Q(104, 441) > 0)


@theorem
def the_lower_bound_from_the_potential_and_kinetic_edges():
    """Claim (ii), Claim A (B5 Theorem 4.1(a)). At a far turn Phi >= 8B/(9R) (potential, using
    d_i, d_j <= R + r <= 9R/8) and K <= 32B/(49R) (turn kinetic bound, using R - r >= 7R/8), and
    u = Phi - K, so u >= (104/441) B/R >= (104/441) B_min/R. Exact arithmetic of K3, section 3."""
    phi, kk, rad, bb, bmin, uu = (unknown(n, above=0) for n in ("Phi", "K", "R", "B", "Bmin", "u"))
    with given(
        phi >= 8 * bb / (9 * rad),
        kk <= 32 * bb / (49 * rad),
        uu == phi - kk,
        bb >= bmin,
        example=[
            rad == 8,
            bb == 1,
            bmin == 1,
            phi == Q(1, 9),
            kk == Q(1, 49),
            uu == Q(1, 9) - Q(1, 49),
        ],
    ):
        return show(uu >= 104 * bmin / (441 * rad))


@theorem
def the_turn_margin_is_pinched_between_two_over_R_laws():
    """Claim (ii)/(iii), the pinch (P). At a far turn with w = R - r, B_min <= B <= B_max,
    u >= 104 B/(441 R) and u <= B/w: 104 B_min/441 <= u R and u w <= B_max, hence u > 0. The pinch
    is identical for frozen pairs and for pair changes: no gate, switch time or pair label appears.
    Units are dropped so a concrete case can be named."""
    rad, rr, wid = (unknown(n, above=0) for n in ("R", "r", "w"))
    bb, bmin, bmax, uu = (unknown(n, above=0) for n in ("B", "Bmin", "Bmax", "u"))
    with given(
        rad >= 8 * rr,
        wid == rad - rr,
        bb >= bmin,
        bb <= bmax,
        uu >= 104 * bb / (441 * rad),
        uu <= bb / wid,
        example=[rad == 8, rr == 1, wid == 7, bb == 1, bmin == 1, bmax == 1, uu == Q(1, 10)],
    ):
        a1 = show(uu * rad >= 104 * bmin / 441)
        a2 = show(uu * wid <= bmax)
        a3 = show(uu > 0)
    return a1 and a2 and a3


@theorem
def a_bound_on_turn_radii_gives_a_common_margin():
    """Claim (ii), direction BR => MG (B5 Theorem 4.1(a)). R_n <= Sigma at a far turn gives the
    common margin u_n >= 104 B_min/(441 Sigma) =: u_star. No NFD is needed for this direction, and
    no pair history enters: every far turn is bounded by the same Sigma."""
    rad, bb, bmin, sig, uu, ustar = (
        unknown(n, above=0) for n in ("R", "B", "Bmin", "Sig", "u", "u_star")
    )
    with given(
        rad <= sig,
        bb >= bmin,
        uu >= 104 * bb / (441 * rad),
        ustar == 104 * bmin / (441 * sig),
        example=[rad == 1, sig == 2, bb == 1, bmin == 1, uu == 1, ustar == Q(52, 441)],
    ):
        return show(uu >= ustar) and show(ustar > 0)


@theorem
def a_common_margin_gives_a_bound_on_turn_radii():
    """Claim (ii), direction MG => BR (B5 Theorem 4.1(b)). u_n >= u_star > 0 and u_n <= B/(R_n-r_n)
    give R_n <= P/e + B_max/u_star, a finite bound on the turn radii, with no NFD. So MG and BR are
    the same statement, and the margin cannot be proved without proving boundedness."""
    rad, rr, wid = (unknown(n, above=0) for n in ("R", "r", "w"))
    bb, bmax, uu, ustar, pe = (unknown(n, above=0) for n in ("B", "Bmax", "u", "u_star", "pe"))
    with given(
        wid == rad - rr,
        uu >= ustar,
        uu <= bb / wid,
        bb <= bmax,
        rr <= pe,
        example=[
            rad == 3,
            rr == 1,
            wid == 2,
            bb == 1,
            bmax == 1,
            uu == Q(1, 2),
            ustar == Q(1, 2),
            pe == 1,
        ],
    ):
        a1 = show(wid <= bmax / ustar)
        a2 = show(rad <= pe + bmax / ustar)
    return a1 and a2


@theorem
def the_far_body_has_the_largest_radius():
    """The turn identification (B4 section 3, the J5 geometry). With D the largest gap, b_0 the gap
    bound and delta = min_a m_a/(m_a+m_b): R_k' >= D - b_0, R_i <= b_0 + (1 - delta) D, and
    D delta > 2 b_0 give R_k' > R_i. So beyond S the far body of Rmax is the third body of the
    unique nearest pair and Rmax = R of that pair: the 'R' of the claims is Rmax there. Arithmetic
    only; the distance estimates are J4/J5 of the .md."""
    dd, delta, b0, rk, ri = (unknown(n, above=0) for n in ("D", "delta", "b0", "Rk", "Ri"))
    with given(
        rk >= dd - b0,
        ri <= b0 + (1 - delta) * dd,
        dd * delta > 2 * b0,
        example=[dd == 3, delta == Q(1, 2), b0 == Q(1, 2), rk == Q(5, 2), ri == 2],
    ):
        return show(rk > ri)


@theorem
def the_nearest_pair_radius_and_the_diameter_differ_by_at_most_the_gap():
    """Claim (ii), Claim C (B5 4.1(c)). With rho = R of a nearest pair, rho <= diam <= rho + g and
    g <= P/e, so diam <= rho + P/e: a diameter bound is exactly a bound on rho, pair changes too."""
    rad, diam, gap, pp, en = (unknown(n, above=0) for n in ("R", "diam", "g", "P", "e"))
    with given(rad <= diam, diam <= rad + gap, gap <= pp / en):
        return show(diam <= rad + pp / en)


@theorem
def an_interior_maximum_is_a_far_turn_above_the_turn_bound():
    """Claim (ii), the NFD step (B5 Theorem 4.1(c)). With rho(T) = R(T) > max(Sigma, L, R(0), S) and
    both component ends s_1, s_2 having R <= max(L, R(0), S), R(T) exceeds both ends: the maximum of
    R on [s_1, s_2] is interior (so a far turn, by J3) and its value exceeds Sigma, a contradiction.
    The order logic is checked here; 'interior max has R' = 0, R'' <= 0' is J3."""
    sec, sig, ell, r0, rt, eend = (
        unknown(n, above=0) for n in ("S", "Sig", "L", "R0", "RT", "Eend")
    )
    with given(eend <= ell + r0 + sec, rt > sig, rt > ell + r0 + sec, sig > 0, sec > 0):
        return show(rt > eend) and show(rt > sig)


@theorem
def a_monotone_rise_to_a_finite_limit_needs_the_orbit_L():
    """Claim (ii), the honest residual of the diameter bound. A monotone rise of R to a finite limit
    L with no turn has sup rho = L; the constants give a bound only up to max(S, R(0), Sigma), which
    L strictly exceeds. So the equivalence with the diameter is not in the constants alone, and the
    proof needs L STRICTLY above S (see the .md), not merely >= S."""
    sec, sig, r0, ell = (unknown(n, above=0) for n in ("S", "Sig", "R0", "L"))
    with given(sec >= r0, sec >= sig, ell > sec):
        a1 = show(sec < ell)
        a2 = show(r0 <= sec)
        a3 = show(sig <= sec)
        a4 = show(max(sec, r0, sig) == sec)
    return a1 and a2 and a3 and a4


@theorem
def kind_o_pinches_u_times_R():
    """Claim (iii), the kind-O pinch (B5 Corollary 5.1). Along far turns with R_n -> infinity,
    u_n R_n is pinched, from below by 104 B_min/441 and from above by B_max plus a term that tends
    to 0: with w = R - r, r <= P/e, u <= B_max/w, one has u R <= B_max + B_max (P/e)/w. So
    u_n = Theta(1/R_n): no inequality on u alone can separate kind B from kind O."""
    rad, rr, wid = (unknown(n, above=0) for n in ("R", "r", "w"))
    bb, bmax, uu, pe = (unknown(n, above=0) for n in ("B", "Bmax", "u", "pe"))
    with given(
        wid == rad - rr,
        rr <= pe,
        bb <= bmax,
        uu >= 104 * bb / (441 * rad),
        uu <= bmax / wid,
        example=[rad == 100, rr == 1, wid == 99, bb == 1, bmax == 1, uu == Q(1, 200), pe == 1],
    ):
        a1 = show(uu * rad >= 104 * bb / 441)
        a2 = show(uu * rad <= bmax + bmax * pe / wid)
    return a1 and a2


@theorem
def the_no_go_no_margin_separates_kind_b_from_kind_o():
    """The precise obstruction, checked as the two-sided margin window and its monotone upper edge.
    At a far turn with w = R - r, r <= P/e, u <= B_max/w and u >= 104 B_min/(441 R):
    (a) u > 0 and u R >= 104 B_min/441 always; (b) u <= B_max/(R - P/e), so along turns with
    R -> infinity u -> 0 and the upper bound B_max R/(R - P/e) on u R falls with R. So the margin
    u* = 104 B_min/(441 Sigma) is Theta(1/Sigma): it depends on Sigma, not on the local turn data
    (R_n, r_n, B_k), and it exists exactly when Sigma < infinity (MG <=> BR, the other theorem)."""
    rad, rr, wid, rad2, wid2 = (unknown(n, above=0) for n in ("R", "r", "w", "R2", "w2"))
    bmin, bmax, uu, pe = (unknown(n, above=0) for n in ("Bmin", "Bmax", "u", "pe"))
    with given(
        wid == rad - rr,
        wid > 0,
        uu >= 104 * bmin / (441 * rad),
        uu <= bmax / wid,
        rr <= pe,
        rad > pe,
        rad2 >= rad,
        wid2 == rad2 - rr,
        wid2 > 0,
        example=[
            rad == 100,
            rr == 1,
            wid == 99,
            bmin == 1,
            bmax == 1,
            uu == Q(1, 200),
            pe == 1,
            rad2 == 100,
            wid2 == 99,
        ],
    ):
        a1 = show(uu > 0)
        a2 = show(uu * rad >= 104 * bmin / 441)
        a3 = show(uu * wid <= bmax)
        a4 = show(wid >= rad - pe)
        a5 = show(uu * rad <= bmax * rad / (rad - pe))
        a6 = show(bmax * rad2 / (rad2 - pe) <= bmax * rad / (rad - pe))
    return a1 and a2 and a3 and a4 and a5 and a6


# Prints:
#
#     b4-s2-tail-b5-margin-core checked
#     far-turn edge 8/9 - 32/49 = 104/441 = 104/441
#     the weak constant 2/21 = 2/21 <= 104/441 = 104/441
#
@main
def b5_margin_core():
    """Report the exact arithmetic of the three parts of the margin core."""
    print("b4-s2-tail-b5-margin-core checked")
    print("far-turn edge 8/9 - 32/49 =", Q(8, 9) - Q(32, 49), "= 104/441")
    print("the weak constant 2/21 =", Q(2, 21), "<= 104/441 =", Q(104, 441))
