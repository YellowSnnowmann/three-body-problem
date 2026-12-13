"""Leaf b4-m2-transfers-m2-bounded-or-oscillatory-verdict: the M2 parent trichotomy.

Group m2-transfers, residual id m2-transfers-r1 (the M2 node). Serves node M2 of LEAF_B.md in its
parent-trichotomy form. Kind: new math (the verdict; a statement, up to named hand joins).

Run:
    uv run chemlean three_bodies/leaves/b4-m2-transfers-m2-bounded-or-oscillatory-verdict.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-m2-bounded-or-oscillatory-verdict.chem.py

WHAT THIS PROGRAM CHECKS (exact rational arithmetic):

  Constants and conversion
    V1  the turn-sandwich constants: 0 < 275/686 < 1 < 345/343, and 0 < 2/21;
    V2  the far-body constants B_k = G m_k (M - m_k) are positive, so B_min > 0;
    V3  the (2/21) pinch: for R >= 6 b, c/(R+b) - c R/(2 (R-b)^2) >= (2/21) c / R > 0;
    V4  bounded branch: u_n R_n >= c_lo B_k, B_k >= B_min, R_n <= Sigma, u_n >= 0 give the single
        margin u_n >= u* := c_lo B_min / Sigma > 0. The label k and the switch history do not enter;
    V5  margin -> ceiling: u_n >= u* > 0 and u_n R_n <= c_hi B_max, R_n >= 0 give
        R_n <= c_hi B_max / u*. V4 and V5 are converses at the orbit level;
    V6  unbounded branch: R_n >= N at a turn forces u_n <= c_hi B_max / N; as N -> infinity the
        margin tends to 0, so inf_n u_n = 0 (no positive common margin);
    V7  exhaustiveness and exclusivity of the three outcomes by the two indicators
        fch (finitely many pair changes) and bdd (bounded turn radii): the indicators
        isO = 1 - bdd, isF = bdd fch, isB = bdd (1 - fch) sum to exactly 1 and are pairwise
        mutually exclusive (they are 0/1 and multiply to 0).

WHAT IS NOT SHOWN HERE (hand joins and named `sorry`s; the .md lists each):
  S-turn  the per-turn sandwich c_lo B_k <= u_n R_n <= c_hi B_k at every turn beyond S, from
          b4-m2-transfers-uniform-turn-sandwich (E1, E2): it rests on two calculus sorries (the
          Taylor second-order remainder C1 and the mean-value inequality C2) and the turn
          hypotheses J-hyp. Quoted here, not re-proved.
  S-jac   the Jacobi split u = E_pair - E and the turn identity R R'' = |Q'|^2 + Q.Q'' (J2, J1 of
          c5-s2tail B4), hand calculus.
  S-turn-exists  that a turn (a local maximum of Rmax above S) occurs when the orbit recedes; this
          is node R / M0, not M2.
  S-O     the O-certificate: a validated infinite itinerary with unbounded peaks (O1, O2). M2 only
          routes to it.
  S-M1    the fixed-pair result (M1, incl. the polar band H) that outcome (F) hands off to.

Joins made by reading (no program checks them): J-hyp, J-turn, J-label, J-seq, J-O as in the .md.
No float is used in any claim.
"""

from chemlean import *

# Turn-sandwich constants of b4-m2-transfers-uniform-turn-sandwich (E1, E2) and the (2/21) pinch of
# c5-s2tail B4 / b4-m2-transfers-section-and-kink-repair (L).
C_LO = 275 / 686
C_HI = 345 / 343
C_PINCH = 2 / 21


# =============================================================================================
# V1. The constants.
# =============================================================================================
@theorem
def V1_the_sandwich_constants_are_ordered():
    """0 < 275/686 < 1 < 345/343 and 0 < 2/21. The lower constant is a loss (below 1), the upper a
    gain (above 1); the pinch constant is positive."""
    return (
        C_LO > 0
        and C_LO < 1
        and C_HI > 1
        and C_PINCH > 0
        and C_PINCH < C_LO
    )


# =============================================================================================
# V2. The far-body constants are positive.
# =============================================================================================
@theorem
def V2_the_far_body_constants_are_positive():
    """B_k = G m_k (M - m_k), M = m1 + m2 + m3, G > 0, m_k > 0 and M - m_k = (the other two masses)
    > 0. So each B_k > 0 and B_min = min_k B_k > 0. The value of B_k depends on the far body k, and
    on nothing else: it is fixed by the masses."""
    g, m1, m2, m3 = (unknown(n) for n in ("G", "m1", "m2", "m3"))
    with given(g > 0, m1 > 0, m2 > 0, m3 > 0, example=[g == 1, m1 == 1, m2 == 2, m3 == 3]):
        M = m1 + m2 + m3
        return (
            show(g * m1 * (M - m1) > 0)
            and show(g * m2 * (M - m2) > 0)
            and show(g * m3 * (M - m3) > 0)
        )


# =============================================================================================
# V3. The (2/21) pinch at a far turn.
# =============================================================================================
@theorem
def V3_the_two_over_twenty_one_pinch():
    """At a far turn with R >= 6 b, b > 0, c > 0: u = c/(R+b) - c R/(2 (R-b)^2) >= (2/21) c / R
    > 0. This is B4 (L) / the (2/21) c_k / R form; the same far pull c = c_k = m_k (m_i + m_j)."""
    R, b, c = (unknown(n) for n in ("R", "b", "c"))
    with given(b > 0, c > 0, R >= 6 * b, example=[R == 6, b == 1, c == 1]):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= C_PINCH * c / R) and show(C_PINCH * c / R > 0)


# =============================================================================================
# V4. Bounded branch: one common margin, label- and history-free.
# =============================================================================================
@theorem
def V4_a_turn_radius_ceiling_gives_one_common_margin():
    """At a turn n with far body k: u_n R_n >= c_lo B_k (the turn sandwich, lower side), B_k >= B_min,
    R_n <= Sigma, u_n >= 0. Then u_n Sigma >= u_n R_n >= c_lo B_min, so u_n >= u* := c_lo B_min /
    Sigma > 0. The label k enters only through B_k >= B_min, and no switch or earlier-time quantity
    enters, so u* is the SAME number at every turn of every pair: one common margin across every
    change, with no carry and no sum of per-change losses."""
    _un, _Rn, _Bk, _Bmin, _sig = (unknown(n) for n in ("u_n", "R_n", "B_k", "B_min", "Sigma"))
    with given(
        _un * _Rn >= C_LO * _Bk,
        _Bk >= _Bmin,
        _Bmin > 0,
        _Rn <= _sig,
        _sig > 0,
        _un >= 0,
        example=[_un == 1, _Rn == 2, _Bk == 3, _Bmin == 1, _sig == 4],
    ):
        return show(_un * _sig >= C_LO * _Bmin) and show(_un >= C_LO * _Bmin / _sig)


# =============================================================================================
# V5. Margin gives a ceiling (the converse at the orbit level).
# =============================================================================================
@theorem
def V5_a_common_margin_gives_a_turn_radius_ceiling():
    """At a turn n: u_n R_n <= c_hi B_max (turn sandwich, upper side), u_n >= u* > 0, R_n >= 0. Then
    u* R_n <= u_n R_n <= c_hi B_max, so R_n <= c_hi B_max / u*. So a common margin and a bounded
    radius are the same statement for the orbit: V4 and V5 are converses."""
    _un, _Rn, _Bmax, _ustar = (unknown(n) for n in ("u_n", "R_n", "B_max", "u_star"))
    with given(
        _un * _Rn <= C_HI * _Bmax,
        _un >= _ustar,
        _ustar > 0,
        _Bmax > 0,
        _Rn >= 0,
        example=[_un == 2, _Rn == 1, _Bmax == 3, _ustar == 1],
    ):
        return show(_ustar * _Rn <= C_HI * _Bmax) and show(_Rn <= C_HI * _Bmax / _ustar)


# =============================================================================================
# V6. Unbounded branch: the margin vanishes.
# =============================================================================================
@theorem
def V6_an_unbounded_turn_radius_forces_a_vanishing_margin():
    """At a turn n with R_n >= N: u_n R_n <= c_hi B_max gives u_n N <= c_hi B_max, that is
    u_n <= c_hi B_max / N. Along a subsequence R_{n_j} -> infinity the margins u_{n_j} <=
    c_hi B_max / R_{n_j} tend to 0, and every u_n > 0, so inf_n u_n = 0. So an orbit with unbounded
    turn radii (kind O) has NO positive common margin: the O branch of the verdict."""
    _un, _Rn, _Bmax, _N = (unknown(n) for n in ("u_n", "R_n", "B_max", "N"))
    with given(
        _un * _Rn <= C_HI * _Bmax,
        _Rn >= _N,
        _un >= 0,
        _N > 0,
        _Bmax > 0,
        example=[_un == 1 / 2, _Rn == 5, _Bmax == 3, _N == 4],
    ):
        return show(_un * _N <= C_HI * _Bmax) and show(_un <= C_HI * _Bmax / _N)


# =============================================================================================
# V7. The three outcomes are exhaustive and mutually exclusive.
# =============================================================================================
@theorem
def V7_the_verdict_cells_are_exhaustive_and_exclusive():
    """Encode the two indicators of an orbit as integers in {0, 1}: fch = 1 if the nearest pair
    changes only finitely often, bdd = 1 if the turn radii are bounded (sup_n R_n < infinity). Put
    isO = 1 - bdd (kind O), isF = bdd * fch (eventually fixed), isB = bdd * (1 - fch) (bounded
    changing). Then isO + isF + isB = 1 exactly, and every product isO*isF, isO*isB, isF*isB = 0:
    the three outcomes partition the four (fch, bdd) cells. So exactly one holds for every orbit."""
    fch, bdd = (unknown(n) for n in ("fch", "bdd"))
    with given(
        fch * (fch - 1) == 0,
        bdd * (bdd - 1) == 0,
        example=[fch == 1, bdd == 1],
    ):
        isO = 1 - bdd
        isF = bdd * fch
        isB = bdd * (1 - fch)
        return (
            show(isO + isF + isB == 1)
            and show(isO * isF == 0)
            and show(isO * isB == 0)
            and show(isF * isB == 0)
        )


# =============================================================================================
# Named hand joins and open interfaces. Each stands for a precise statement.
# =============================================================================================
@theorem
def S_turn_the_per_turn_sandwich():
    """J-sand. At every turn beyond S: c_lo B_k <= u_n R_n <= c_hi B_k, with u_n = E_pair - E and
    c_lo = 275/686, c_hi = 345/343. Quoted from b4-m2-transfers-uniform-turn-sandwich (E1, E2),
    which rests on two named calculus sorries (C1 Taylor remainder, C2 mean-value inequality) and
    the turn hypotheses R >= 8 r, R >= 2 h^2/(G M). Not re-proved here."""
    return sorry("the per-turn sandwich c_lo B_k <= u_n R_n <= c_hi B_k (uniform-turn-sandwich E1/E2)")


@theorem
def S_jac_the_jacobi_split_and_turn_identity():
    """J-jacobi / J-rad. u = E_pair - E (the Jacobi energy split) and, at a turn of the far body,
    R R'' = |Q'|^2 + Q.Q'' (the radial identity). Hand calculus, used through the sandwich. chemlean
    has no rule for the ODE identities, so this is a named sorry."""
    return sorry("the Jacobi energy split and the turn radial identity (hand calculus)")


@theorem
def S_turn_exists_turns_occur_or_the_tail_is_compact():
    """A turn (a local maximum of Rmax above S) occurs whenever the orbit recedes beyond S and
    returns; if no turn occurs, the orbit stays in R <= S (a compact tail). This is node R / M0, and
    the compact-tail certificate NB(d, S1) of S2. Not proved in M2."""
    return sorry("turns exist, or the orbit has a compact tail (node R / M0 and S2 NB)")


@theorem
def S_O_the_oscillatory_itinerary_certificate():
    """The O certificate: a validated infinite itinerary with unbounded peaks (O1 infinitely many
    safe returns and O2 a diverging subsequence of peaks). M2 only routes a kind-O orbit here; it
    does not build the certificate. Open (nodes O1, O2)."""
    return sorry("the O itinerary certificate with unbounded peaks (nodes O1, O2)")


@theorem
def S_M1_the_fixed_pair_result():
    """Outcome (F) hands off to M1: the fixed-pair result for the eventually-surviving pair, i.e. a
    common margin for the same pair on consecutive trips (including the polar band H). Stated as an
    interface only; the H fleet owns the H dependency."""
    return sorry("the fixed-pair (M1) result, incl. the polar band H (separate fleet)")


@main
def run():
    print(
        "b4-m2-transfers-m2-bounded-or-oscillatory-verdict: the M2 parent trichotomy is exact "
        "conversion arithmetic (sandwich <-> margin <-> radius ceiling), plus the 0/1 exhaustiveness "
        "of the three outcomes; the inputs are the per-turn sandwich and the turn/O/M1 interfaces "
        "(5 named sorries)."
    )
