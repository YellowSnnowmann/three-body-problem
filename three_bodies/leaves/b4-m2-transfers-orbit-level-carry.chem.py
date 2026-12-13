"""Leaf b4-m2-transfers-orbit-level-carry: the margin carry at the level of one orbit.

Serves M2 (changes of the nearest pair), residual ids m2-transfers-r12 (orbit carry) and
m2-transfers-r13 (level-uniform psi). Kind: new math (orbit-level reduction).

Run:
    uv run chemlean three_bodies/leaves/b4-m2-transfers-orbit-level-carry.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-orbit-level-carry.chem.py

The claim. Fix an exact orbit of the three-body problem beyond S1, with NOHIT, and with the turn
hypotheses R >= 8 r and R >= 2 h^2/(G M) at every turn (J-hyp, quoted from fact_what_is_left).
Let R_n be the turn radii and u_n the turn margins (u_n = E_pair - E of the inner pair at turn n).

WHAT IS SHOWN HERE (checked by chemlean, linear arithmetic from the pointwise sandwich):
  T1  the three far-body constants B_k = G m_k (M - m_k) are positive;
  T2  the pointwise turn sandwich is independent of the switch label: the label enters only through
      B_k in [B_min, B_max], so c B_min <= u_n R_n <= C B_max at every turn, c = 275/686,
      C = 345/343 (this is the residual "independent of switch labels");
  T3  bounded branch: a single radius ceiling Sigma with R_n <= Sigma at every turn gives the single
      margin floor psi = c B_min / Sigma > 0 with u_n >= psi at every turn (uniform over compact
      stretches: it depends only on Sigma and the masses);
  T4  margin floor gives radius ceiling: a single floor psi > 0 gives the single ceiling
      Sigma = C B_max / psi. T3 and T4 are converses, so (UB)(e) <=> (UP)(e);
  T5  the constants are ordered 0 < 275/686 < 1 < 345/343;
  T6  unbounded branch: R_n >= N at a turn forces u_n <= C B_max / N; along a subsequence with
      R_{n_j} -> infinity the margins tend to 0, so inf_n u_n = 0 (the oscillatory alternative);
  T7  a finite turn set is on the bounded branch, with the floor c B_min / max_m R_m.

WHAT IS NOT SHOWN HERE (named `sorry`, hand proofs in the .md):
  S1  the signed exchange identity  u_{n+1} - u_n = integral of q'.tau over [t_n, t_{n+1}];
  S2  the absolute-exchange sum has no finite bound (so no sum of per-switch losses can carry);
  S3  the pointwise turn sandwich itself, quoted from the uniform-turn-sandwich leaf (E1, E2);
  S4  the uniform radius ceiling over a whole level (sup over orbits of sup_n R_n < infinity).

JOINS MADE BY READING (see the .md):
  J-sand  the two turn sandwiches of b4-m2-transfers-uniform-turn-sandwich, E1 and E2, at every
          turn beyond S1; that leaf rests on two named calculus sorries and the turn hypotheses;
  J-hyp   R >= 8 r and R >= 2 h^2 / (G M) at every turn beyond S1 (fact_what_is_left);
  J-turn  a turn is an apocentre of the far body, R' = 0 and R'' <= 0 (J-def of the sandwich leaf);
  J-label a change of the nearest pair happens between turns; the turn sandwich does not see it;
  J-seq   the step from the pointwise sandwich to sup, inf, liminf, limsup over the turn sequence,
          including the empty and finite sequences (.md section 4).
No float is used in any claim.
"""

from chemlean import *

# Sandwich constants of b4-m2-transfers-uniform-turn-sandwich, E1 and E2.
C_LO = 275 / 686
C_HI = 345 / 343

# One turn of one far body k: radius R_n, margin u_n, far-body constant B_k.
_un = unknown("u_n")
_Rn = unknown("R_n")
_Bk = unknown("B_k")
_Bmin = unknown("B_min")
_Bmax = unknown("B_max")


# =============================================================================================
# T5. The constants.
# =============================================================================================
@theorem
def T5_the_constants_are_ordered():
    """0 < 275/686 < 1 < 345/343. The lower constant is below 1 (a loss), the upper above 1."""
    return C_LO > 0 and C_LO < 1 and C_HI > 1


# =============================================================================================
# T1. The three far-body constants.
# =============================================================================================
@theorem
def T1_the_far_body_constants_are_positive():
    """B_k = G m_k (M - m_k) with G > 0, m_k > 0 and M - m_k = (sum of the other two masses) > 0.
    So each B_k > 0, and their least value B_min > 0."""
    g, m1, m2, m3 = (unknown(n) for n in ("G", "m1", "m2", "m3"))
    with given(g > 0, m1 > 0, m2 > 0, m3 > 0, example=[g == 1, m1 == 1, m2 == 2, m3 == 3]):
        M = m1 + m2 + m3
        return (
            show(g * m1 * (M - m1) > 0)
            and show(g * m2 * (M - m2) > 0)
            and show(g * m3 * (M - m3) > 0)
        )


# =============================================================================================
# T2. The pointwise sandwich, independent of the switch label.
# =============================================================================================
@theorem
def T2_the_pointwise_sandwich_is_independent_of_the_switch_label():
    """At one turn of far body k: c B_k <= u_n R_n <= C B_k together with B_min <= B_k <= B_max give
    c B_min <= u_n R_n <= C B_max. The switch label k enters only through B_k in [B_min, B_max], so
    the two numbers c B_min and C B_max bound every turn of every far body."""
    with given(
        C_LO * _Bk <= _un * _Rn,
        _un * _Rn <= C_HI * _Bk,
        _Bmin <= _Bk,
        _Bk <= _Bmax,
        example=[_Bk == 2, _Bmin == 1, _Bmax == 3, _un == 1, _Rn == 2],
    ):
        return show(_un * _Rn >= C_LO * _Bmin) and show(_un * _Rn <= C_HI * _Bmax)


# =============================================================================================
# T3. Bounded branch: a single radius ceiling gives a single margin floor.
# =============================================================================================
@theorem
def T3_a_uniform_radius_ceiling_gives_a_uniform_margin_floor():
    """u_n R_n >= c B_min, R_n <= Sigma, u_n >= 0 give u_n Sigma >= c B_min, i.e. u_n >= c B_min /
    Sigma =: psi > 0. The floor depends only on Sigma and the masses, so it is uniform over every
    turn with R_n <= Sigma, that is over every compact stretch, and free of switch labels."""
    _sig = unknown("Sigma")
    with given(
        _un * _Rn >= C_LO * _Bmin,
        _Rn <= _sig,
        _un >= 0,
        _Bmin > 0,
        _sig > 0,
        example=[_un == 1, _Rn == 2, _Bmin == 1, _sig == 3],
    ):
        return show(_un * _sig >= C_LO * _Bmin, using=[_un * _sig >= _un * _Rn])


# =============================================================================================
# T4. A single margin floor gives a single radius ceiling.
# =============================================================================================
@theorem
def T4_a_uniform_margin_floor_gives_a_uniform_radius_ceiling():
    """u_n R_n <= C B_max, u_n >= psi > 0, R_n >= 0 give psi R_n <= C B_max, i.e.
    R_n <= C B_max / psi =: Sigma. So a margin floor on every turn bounds every turn radius."""
    _psi = unknown("psi")
    with given(
        _un * _Rn <= C_HI * _Bmax,
        _un >= _psi,
        _psi > 0,
        _Rn >= 0,
        _Bmax > 0,
        example=[_un == 2, _Rn == 1, _psi == 1, _Bmax == 3],
    ):
        return show(_psi * _Rn <= C_HI * _Bmax, using=[_psi * _Rn <= _un * _Rn])


# =============================================================================================
# T6. Unbounded branch: a large turn radius forces a small margin.
# =============================================================================================
@theorem
def T6_a_turn_beyond_a_large_radius_has_a_small_margin():
    """u_n R_n <= C B_max and R_n >= N give u_n N <= C B_max, that is u_n <= C B_max / N. Along a
    subsequence with R_{n_j} -> infinity the margins u_{n_j} <= C B_max / R_{n_j} tend to 0, so
    inf_n u_n = 0: an unbounded-return orbit carries no positive margin (oscillatory branch)."""
    _N = unknown("N")
    with given(
        _un * _Rn <= C_HI * _Bmax,
        _Rn >= _N,
        _un >= 0,
        _N > 0,
        _Bmax > 0,
        example=[_un == 1 / 2, _Rn == 5, _N == 4, _Bmax == 3],
    ):
        return show(_un * _N <= C_HI * _Bmax, using=[_un * _N <= _un * _Rn])


# =============================================================================================
# T7. A finite turn set is on the bounded branch.
# =============================================================================================
@theorem
def T7_a_finite_turn_set_is_on_the_bounded_branch():
    """Two turns with radii R_1, R_2 <= S and margins u_1, u_2 >= 0 have u_1 S, u_2 S >= c B_min, so
    the floor c B_min / S holds at both. The general finite turn set is the same with S = max_m R_m
    (the two-turn case shown; the max is taken once, by induction on the number of turns)."""
    _R1 = unknown("R_1")
    _R2 = unknown("R_2")
    _u1 = unknown("u_1")
    _u2 = unknown("u_2")
    _S = unknown("S")
    with given(
        _u1 * _R1 >= C_LO * _Bmin,
        _u2 * _R2 >= C_LO * _Bmin,
        _R1 <= _S,
        _R2 <= _S,
        _u1 >= 0,
        _u2 >= 0,
        _Bmin > 0,
        _S > 0,
        example=[_R1 == 1, _R2 == 2, _S == 2, _u1 == 1, _u2 == 1, _Bmin == 1],
    ):
        return show(_u1 * _S >= C_LO * _Bmin, using=[_u1 * _S >= _u1 * _R1]) and show(
            _u2 * _S >= C_LO * _Bmin, using=[_u2 * _S >= _u2 * _R2]
        )


# =============================================================================================
# Not shown here. Each stands for a precise statement.
# =============================================================================================
@theorem
def S1_the_margin_change_between_turns_is_a_signed_exchange():
    """u_{n+1} - u_n = integral over [t_n, t_{n+1}] of q'.tau dt, the signed work of the tide on
    the inner pair. Hand: the pair-energy rate is e' = q'.tau (m2-frozen-reduces-to-M1, section 5),
    E is conserved, so u = E_pair - E has u' = e'; then the fundamental theorem of calculus.
    chemlean has no rule for the integral, so this is a named sorry."""
    return sorry("u_{n+1} - u_n = integral_t q'.tau dt (FTC plus the Jacobi pair-energy rate)")


@theorem
def S2_the_absolute_exchange_sum_has_no_finite_bound():
    """sum_n |u_{n+1} - u_n| has no finite bound from the gate or the section: the exchange has no
    definite sign, so a carry cannot be a sum of per-switch losses (cf. s2-switch-certificate-carry
    section 4 and m1o-reentry). The sandwich bypasses the sum by pinning u_n R_n at each turn."""
    return sorry("no summable bound on the per-switch absolute margin loss (oscillating sign)")


@theorem
def S3_the_pointwise_turn_sandwich_of_the_uniform_leaf():
    """J-sand. At every turn beyond S1: (275/686) B_k <= u_n R_n <= (345/343) B_k. From
    b4-m2-transfers-uniform-turn-sandwich (E1, E2), which rests on two named calculus sorries (the
    Taylor remainder C1 and the mean-value inequality C2) and the turn hypotheses R >= 8 r,
    R >= 2 h^2/(G M). Quoted as an input; not re-proved here."""
    return sorry("the pointwise turn sandwich (b4-m2-transfers-uniform-turn-sandwich E1, E2)")


@theorem
def S4_the_uniform_radius_ceiling_over_a_level():
    """The single ceiling Sigma*(e) = sup over qualifying orbits of sup_n R_n < infinity, needed
    for a level-uniform psi that is not assumed in advance. This is node R (no last outward leg)
    together with node O (no unbounded returns): open. Per-orbit boundedness does not give it."""
    return sorry("the uniform radius ceiling over a level (nodes R and O; open)")


@main
def run():
    print(
        "b4-m2-transfers-orbit-level-carry: the orbit-level carry is linear arithmetic from the "
        "pointwise sandwich; 4 named sorries (signed exchange, no summable loss, the sandwich, the "
        "level radius ceiling)."
    )
