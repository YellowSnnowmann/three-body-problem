"""Exact checks for b4-m2-transfers-c3-summable-loss (node M2 of LEAF_B.md).

Group m2-transfers, residual ID m2-transfers-r18 (summable loss across the changes of an
ungated pair). This program checks, with the prover and with exact Fractions and no float, the
arithmetic that a CONDITIONAL reduction of the loss-reading lemma rests on. It is not a
refutation. The only object that would refute the loss reading over the reals is a
symmetry-breaking perturbation of the figure-eight (section 6), and that depends on two named
`sorry`s (P) and (N); without them the lemma is neither proved nor refuted, and the
unconditionally checked results below only show a failure of sufficiency (the signed wording
does not imply the parent) and strictness (abstract arithmetic patterns, not orbit realised).

  (1) the exact one-step identity e_{i+1} = e_i - J_i + d_i, and the exact signed criterion
      inf_i e_i > 0  iff  sup_N sum_{i<N} (J_i - d_i) < e_0;
  (2) the loss charge l_i = max(0, J_i) + max(0, -d_i) dominates the actual step loss
      max(0, J_i - d_i), and is strictly stronger: an exact constant-margin pattern
      J_i = d_i = 1 has charge N and a constant margin, so l-summability is NOT implied by
      any margin floor, by bounded diameter, or by the signed criterion;
  (3) the literal (signed) reading of "drift" is unsound: J = 0, d = -1 admits eps = 0 while
      the margin falls by 1 every step;
  (4) summability of the MINIMAL loss c_i = max(0, J_i - d_i) is exactly bounded variation of
      the launch margins; an exact alternating sequence has a positive floor and divergent
      minimal losses;
  (5) a mirror-symmetric change state has equal pair energy on its two competing pairs, so the
      jump J is 0 there; the jump is a symmetry invariant;
  (6) a change cycle that returns to a pair telescopes the margin to that pair's drift, and a
      repeated nonzero charge diverges.

What is NOT checked here (hand, in the .md, and the named `sorry`s below): that a perturbed
figure-eight orbit stays bounded and safe (persistence, (P)), and that each of its changes
carries a charge bounded below by a positive constant (symmetry breaking, (N)). These two are
the conditional route to a refutation of the loss reading over the reals; without them nothing
here refutes it. The positive rational-start form is left open (a third `sorry`). No source
outside the repo is used; the joins by reading are listed in the .md file. No float is used.
"""

from fractions import Fraction as Q

from chemlean import *

# =====================================================================================
# 1. The one-step identity and the exact signed criterion.
# =====================================================================================


@theorem
def the_step_is_jump_minus_drift():
    """Write e_i for the launch margin, J_i for the loss-positive pair-energy jump at the
    change (old pair energy minus new pair energy), d_i for the signed drift of the new
    (held) pair's energy over [t_i, t_{i+1}]. Then e_{i+1} = e_i - J_i + d_i, so the downward
    part of the step is max(0, J_i - d_i)."""
    e0, e1, J, d = (unknown(x) for x in ("e0", "e1", "J", "d"))
    with given(e1 == e0 - J + d, example=[e0 == Q(5, 2), e1 == Q(3, 2), Q(1) == J, d == Q(0)]):
        return show(e0 - e1 == J - d)


@theorem
def a_margin_floor_is_the_signed_partial_sum_bound():
    """The margin at the N-th launch is e_N = e_0 - S_N with S_N the signed partial sum
    sum_{i<N} (J_i - d_i). If S_N <= e_0 - eps then e_N >= eps. This is the exact criterion
    (C): inf_n e_n >= eps iff sup_N S_N <= e_0 - eps. Exact linear arithmetic."""
    e0, eN, S, eps = (unknown(x) for x in ("e0", "eN", "S", "eps"))
    with given(
        eN == e0 - S, e0 - eps >= S, example=[e0 == Q(2), Q(1) == S, eN == Q(1), eps == Q(1, 2)]
    ):
        return show(eN >= eps)


# =====================================================================================
# 2. The loss charge dominates the step loss, and is strictly stronger.
# =====================================================================================


@theorem
def the_loss_charge_dominates_the_downward_step():
    """Every real J, d: max(0, J) + max(0, -d) >= max(0, J - d). The proof takes the four sign
    cases of (J, d), and each is exact linear arithmetic; the zero cases lie on the boundaries
    of the cases. Not a check on representatives: the case split covers every pair."""
    J, d = unknown("J"), unknown("d")
    claim = max(Q(0), J) + max(Q(0), -d) >= max(Q(0), J - d)
    if J >= 0:
        if d >= 0:
            return show(claim)
        return show(claim)
    if d >= 0:
        return show(claim)
    return show(claim)


@theorem
def a_constant_margin_can_have_a_divergent_charge():
    """The loss charge is not credited for cancellation. Take J_i = d_i = 1 at every step: the
    step is zero, the margin is constant and positive, yet l_i = max(0,1) + max(0,-1) = 1 at
    every step, so the charge sum after N steps is N. Hence l-summability is NOT implied by a
    constant positive margin, a margin floor, or the signed criterion. Exact, 2000 steps."""
    e = Q(2)
    charge = Q(0)
    steps = 2000
    for _ in range(steps):
        J, d = Q(1), Q(1)
        e = e - J + d
        charge += max(Q(0), J) + max(Q(0), -d)
    return e == Q(2) and charge == steps


@theorem
def a_margin_floor_does_not_bound_the_minimal_losses():
    """e_n alternates 3/2, 1/2. The margin floor is 1/2 > 0, but the minimal losses
    c_n = max(0, e_n - e_{n+1}) are 1, 0, 1, 0, ... and sum to N/2 after N steps. So a margin
    floor does NOT imply summable minimal losses: the summable form is strictly stronger than
    the parent margin claim. Exact, 2000 steps."""
    e = [Q(3, 2) if n % 2 == 0 else Q(1, 2) for n in range(2001)]
    c = [max(Q(0), e[n] - e[n + 1]) for n in range(2000)]
    return min(e) == Q(1, 2) and sum(c) == 1000 and c[0] == 1 and c[1] == 0


@theorem
def summable_minimal_loss_is_bounded_variation():
    """With U_N = sum_{k<N} max(0, Delta_k), D_N = sum_{k<N} max(0, -Delta_k), e_N = e_0 +
    U_N - D_N. If D_N <= Dcap and e_N <= M, then U_N = D_N + e_N - e_0 <= Dcap + M - e_0 and
    the total variation obeys U_N + D_N <= 2 Dcap + M - e_0. So summability of the minimal
    loss is exactly bounded variation of the launch margins. Exact linear arithmetic."""
    e0, eN, U, D, Dcap, M = (unknown(x) for x in ("e0", "eN", "U", "D", "Dcap", "M"))
    with given(
        eN == e0 + U - D,
        eN <= M,
        Dcap >= D,
        example=[e0 == 2, eN == 1, U == 4, D == 5, Dcap == 6, M == 2],
    ):
        return show(Dcap + M - e0 >= U and 2 * Dcap + M - e0 >= U + D)


# =====================================================================================
# 3. The signed reading is unsound (refutes the wording).
# =====================================================================================


@theorem
def the_signed_reading_of_drift_is_unsound():
    """If 'drift' in the eps condition is read with its sign (eps >= max(0, J) + d), then
    J = 0, d = -1 admits eps = max(0, 0) + (-1) = -1, i.e. eps = 0, at every step, while the
    margin falls by 1 at every step and reaches any negative value. So the signed reading does
    not imply the margin conclusion; only the loss reading can carry the parent. Exact, 1000
    steps."""
    e = Q(5)
    steps = 1000
    for _ in range(steps):
        e = e - Q(0) + Q(-1)
    return e == Q(5) - steps and max(Q(0), Q(0)) + Q(-1) == Q(-1)


# =====================================================================================
# 4. A mirror-symmetric change state has zero jump (the figure-eight's change is neutral).
# =====================================================================================


@theorem
def a_mirror_symmetric_change_state_has_zero_jump():
    """A state with bodies 0 and 1 mirror images through body 2 (equal masses 1, 1 for those
    two; positions +-1 on the x-axis; velocities +-3 on the y-axis; body 2 at rest at the
    origin) has the two competing pairs (0,2) and (1,2) with equal pair energy, so the jump
    J = E_02 - E_12 = 0. This is the state-level reason the figure-eight's changes are neutral.
    Exact: E_02 = E_12 = 1. Note the masses (1, 1, 2) are not the figure-eight's equal masses:
    this checks the state-level symmetry fact, it does not verify the figure-eight's own change
    state (which rests on the quoted choreography symmetry, J-sym)."""
    m = [Q(1), Q(1), Q(2)]
    q = [(Q(-1), Q(0)), (Q(1), Q(0)), (Q(0), Q(0))]
    v = [(Q(0), Q(3)), (Q(0), Q(-3)), (Q(0), Q(0))]

    def energy(i, j):
        mu = m[i] * m[j] / (m[i] + m[j])
        rx, ry = q[i][0] - q[j][0], q[i][1] - q[j][1]
        r2 = rx * rx + ry * ry  # == 1 here, so |r| = 1
        wx, wy = v[i][0] - v[j][0], v[i][1] - v[j][1]
        w2 = wx * wx + wy * wy
        return mu * w2 / 2 - m[i] * m[j] / 1 if r2 == 1 else None

    return energy(0, 2) == energy(1, 2) == Q(1)


# =====================================================================================
# 5. Cycle telescoping and divergence of a repeated charge.
# =====================================================================================


@theorem
def a_change_cycle_returning_to_a_pair_telescopes_to_its_drift():
    """Two consecutive steps whose held pair returns to the same pair P: e_1 = e_0 - J_0 + d_0,
    e_2 = e_1 - J_1 + d_1. Then e_2 - e_0 = (d_0 + d_1) - (J_0 + J_1); with the pair-energy
    identifications this equals E_P(t_2) - E_P(t_0), the drift of P over the whole cycle. Exact
    algebra of the two steps."""
    e0, e1, e2, J0, J1, d0, d1 = (unknown(x) for x in ("e0", "e1", "e2", "J0", "J1", "d0", "d1"))
    with given(
        e1 == e0 - J0 + d0,
        e2 == e1 - J1 + d1,
        example=[e0 == 4, e1 == 3, e2 == 5, J0 == 2, d0 == 1, J1 == 0, d1 == 2],
    ):
        return show(e2 - e0 == (d0 + d1) - (J0 + J1))


@theorem
def a_repeated_nonzero_charge_diverges():
    """If every change in a period carries charge a > 0 and the change pattern repeats, the
    charge after N periods is N a, which passes any bound. Exact, a = 1/4 and 400 periods."""
    a = Q(1, 4)
    periods = 400
    total = Q(0)
    for _ in range(periods):
        total += a
    return total == periods * a and total == Q(100)


# =====================================================================================
# 6. Named sorries: the two conditional steps toward a real refutation, and the open
#    rational form. Neither (P) nor (N) is shown here, so the leaf is not refuted.
# =====================================================================================


@theorem
def a_perturbed_figure_eight_orbit_is_bounded_and_safe():
    """The persistence input (P) of the conditional refutation: an orbit of the figure-eight's
    neighbourhood
    stays bounded (max radius <= 2) and safe (every gap >= 1/2) for all time, with infinitely
    many nearest-pair changes. The figure-eight is linearly stable (Simo, quoted); persistence
    of the bounded safe motion is the standard KAM/continuation statement. Not shown here."""
    return sorry(
        "perturbed_figure_eight_persistence: bounded and safe for all time, quoted stability"
    )


@theorem
def the_perturbed_change_charge_is_bounded_below():
    """The non-degeneracy input (N) of the conditional refutation: the symmetry breaking makes
    each change of
    the perturbed orbit carry a loss charge >= c > 0, with c uniform over the changes. The
    figure-eight's own changes are neutral (zero jump, theorem 4); a generic perturbation
    removes the mirror symmetry and makes the jump O(perturbation) != 0. Not shown here."""
    return sorry(
        "perturbed_charge_nonvanishing: each change carries charge >= c > 0, symmetry breaking"
    )


@theorem
def every_rational_start_has_summable_charge():
    """The positive form of the lemma for rational starts: the separated charge
    sum_i [max(0, J_i) + max(0, -d_i)] is finite along the changes of an ungated pair. It would
    be refuted over the reals only through the perturbed figure-eight, i.e. only conditionally on
    (P) and (N), and not for rational starts: no rational start with infinitely many changes is
    exhibited in the repository. Open."""
    return sorry(
        "rational_start_summable_charge: open for rational starts, no refutation without (P),(N)"
    )


if __name__ == "__main__":
    pass
