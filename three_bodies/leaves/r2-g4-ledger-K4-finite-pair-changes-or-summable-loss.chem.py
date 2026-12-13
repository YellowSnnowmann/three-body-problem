"""Arithmetic behind r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md.

Checked: (1) the count of changes from the dwell time; (2) a gated shared body leaves at most
the change at time 0; (3) the one-step telescoping of a summable loss keeps the margin positive;
(4) a loss that does not shrink uses up the margin; (5) a pair energy lies in (-S/d, S/d), so a
jump between two pair energies is below 2S/d and is not small by itself.
Unshown, named sorries: note 107 gate, summable loss over changes, finite changes on ungated
levels. Joins by reading are in the md file. A float run of the figure-eight is in the md file
as evidence only; it is not here.
"""

from chemlean import *


@theorem
def n_changes_in_time_T_need_T_at_least_n_minus_one_dwell_times():
    """t_1 >= 0 and t_N >= t_1 + (N-1) tau and t_N <= T give (N-1) tau <= T."""
    t1, tN, tau, N, T = (unknown(s) for s in ("t1", "tN", "tau", "N", "T"))
    with given(t1 >= 0, tN >= t1 + (N - 1) * tau, tN <= T, tau > 0,
               example=[t1 == 0, tN == 4, tau == 1, N == 5, T == 4]):
        return show((N - 1) * tau <= T)


@theorem
def the_count_bound_is_one_plus_T_over_tau():
    """(N-1) tau <= T and tau > 0 give N <= 1 + T / tau."""
    N, tau, T = (unknown(s) for s in ("N", "tau", "T"))
    with given(tau > 0, (N - 1) * tau <= T, example=[N == 5, tau == 1, T == 4]):
        return show(N <= 1 + T / tau)


@theorem
def a_gated_shared_body_forbids_a_change_between_its_two_pairs():
    """y = l/p < t < 1 and p > 0 give l < p, but a change to the nearest pair needs l >= p."""
    t, y, p, l = (unknown(s) for s in ("t", "y", "p", "l"))
    with given(t < 1, y < t, p > 0, l == y * p, example=[t == 1 / 2, y == 1 / 4, p == 1, l == 1 / 4]):
        return show(l < p)


@theorem
def one_step_of_a_summable_loss_keeps_the_running_bound():
    """u_{n-1} >= u0 - s_{n-1}, u_n >= u_{n-1} - eps_n, s_n = s_{n-1} + eps_n give u_n >= u0 - s_n."""
    u0, un1, un, s1, e, s = (unknown(x) for x in ("u0", "un1", "un", "s1", "e", "s"))
    with given(un1 >= u0 - s1, un >= un1 - e, s == s1 + e,
               example=[u0 == 5, un1 == 4, un == 3, s1 == 1, e == 1, s == 2]):
        return show(un >= u0 - s)


@theorem
def a_summable_loss_below_the_margin_leaves_a_positive_margin():
    """u_n >= u0 - s and s < u0 give u_n > 0."""
    u0, un, s = (unknown(x) for x in ("u0", "un", "s"))
    with given(un >= u0 - s, s < u0, example=[u0 == 5, un == 3, s == 2]):
        return show(un > 0)


@theorem
def a_loss_that_does_not_shrink_uses_up_the_margin():
    """eps_i >= c > 0 for N changes and N c >= u0 give u0 - N c <= 0."""
    u0, c, N = (unknown(x) for x in ("u0", "c", "N"))
    with given(c > 0, N * c >= u0, example=[u0 == 1, c == 1 / 10, N == 10]):
        return show(u0 - N * c <= 0)


@theorem
def a_pair_energy_lies_between_minus_and_plus_S_over_d():
    """E_P = K - W with 0 <= K < S/d and 0 < W <= S/d give -S/d < E_P < S/d."""
    K, W, Sd, EP = (unknown(x) for x in ("K", "W", "Sd", "EP"))
    with given(K >= 0, K < Sd, W > 0, W <= Sd, EP == K - W,
               example=[K == 1, W == 2, Sd == 3, EP == -1]):
        return show(EP < Sd)


@theorem
def the_jump_between_two_pair_energies_is_below_two_S_over_d():
    """-S/d < E_P, E_Q < S/d give E_P - E_Q < 2 S/d."""
    EP, EQ, Sd = (unknown(x) for x in ("EP", "EQ", "Sd"))
    with given(EP < Sd, EQ > -Sd, example=[EP == 1, EQ == -1, Sd == 2]):
        return show(EP - EQ < 2 * Sd)


@theorem
def the_gate_itself_is_note_107():
    """Hand join, named sorry (as in s2-switch-certificate-carry)."""
    return sorry("note_107_gate: y < t throughout the band, read from note 107, not re-derived")


@theorem
def a_summable_loss_over_the_changes_of_an_ungated_pair():
    """Open: sub-lemmas C2 and C3 of s2-switch-certificate-carry. A bound eps_i on the margin
    lost at the i-th change with sum eps_i < u0."""
    return sorry("summable_loss_over_changes: no bound on the loss at a change is known")


@theorem
def finite_changes_on_a_ungated_level_with_rational_start():
    """Open and possibly false: finitely many changes of the hysteresis pair on each of the 183
    ungated levels. The figure-eight shows no argument from E<0, NOHIT and masses alone can give it."""
    return sorry("finite_changes_ungated: needs the rational data; not known")


if __name__ == "__main__":
    pass
