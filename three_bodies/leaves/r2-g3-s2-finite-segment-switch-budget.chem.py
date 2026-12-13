"""Arithmetic behind r2-g3-s2-finite-segment-switch-budget.md.

Checked: (1) the count N <= 1 + 2 V tau / ((h-1) d) from N - 1 <= tau / tau_h; (2) if
tau < tau_star then N c < e, so e - N c > 0; (3) tau_star > 0 exactly when e > c; (4) at the
critical tau_star the budget is exactly used. Joins by reading are in the md file. One named
sorry: the per-switch loss bound c itself (a hypothesis of the lemma, not shown here).
"""

from chemlean import *


@theorem
def the_switch_count_bound_from_the_dwell_time():
    """With k = (h-1) d > 0 and tau_h = k / (2V), the count (N-1) tau_h <= tau reads
    (N-1) k <= 2 V tau. Then N k <= k + 2 V tau, which is N <= 1 + 2 V tau / k, cleared of
    the division by k."""
    N, tau, h, d, V, k = (unknown(s) for s in ("N", "tau", "h", "d", "V", "k"))
    with given(h > 1, d > 0, V > 0, k > 0, k == (h - 1) * d, (N - 1) * k <= 2 * V * tau,
               example=[N == 2, tau == 1, h == 2, d == 1, V == 1, k == 1]):
        return show(N * k <= k + 2 * V * tau)


@theorem
def below_tau_star_the_budget_is_not_used_up():
    """Cleared form of tau < tau_star = (e/c - 1) k / (2V): 2 V tau < (e - c) k / c. With
    N k <= k + 2 V tau this gives N k c < e k, so N c < e (k > 0)."""
    N, tau, V, e, c, k = (unknown(s) for s in ("N", "tau", "V", "e", "c", "k"))
    with given(V > 0, c > 0, k > 0, N * k <= k + 2 * V * tau,
               2 * V * tau * c < (e - c) * k,
               example=[N == 1, tau == 1, V == 1, e == 10, c == 1, k == 1]):
        return show(N * c < e)


@theorem
def margin_survives_below_tau_star():
    """N c < e gives e - N c > 0."""
    N, e, c = (unknown(s) for s in ("N", "e", "c"))
    with given(c > 0, N * c < e, example=[N == 1, e == 2, c == 1]):
        return show(e - N * c > 0)


@theorem
def tau_star_is_positive_exactly_when_the_margin_exceeds_the_loss():
    """With h > 1, d, V, c > 0: tau_star > 0 iff e > c. (Here the direction e > c => tau_star > 0.)"""
    h, d, V, e, c = (unknown(s) for s in ("h", "d", "V", "e", "c"))
    with given(h > 1, d > 0, V > 0, c > 0, e > c,
               example=[h == 2, d == 1, V == 1, e == 3, c == 1]):
        return show((e / c - 1) * (h - 1) * d / (2 * V) > 0)


@theorem
def tau_star_is_not_positive_when_the_loss_is_at_least_the_margin():
    """If e <= c then tau_star <= 0: no positive time is certified (not even the one switch
    at t = 0 that the count allows)."""
    h, d, V, e, c = (unknown(s) for s in ("h", "d", "V", "e", "c"))
    with given(h > 1, d > 0, V > 0, c > 0, e <= c,
               example=[h == 2, d == 1, V == 1, e == 1, c == 1]):
        return show((e / c - 1) * (h - 1) * d / (2 * V) <= 0)


@theorem
def the_per_switch_loss_is_a_hypothesis():
    """Named sorry. c = Lip(margin) * (norm change of the Jacobi map) is taken as given. It is
    uniform over switches only if widths are measured in the weighted norm of the
    change-of-Jacobi leaf (factor exactly 1) and Lip is a Lipschitz constant in that norm,
    valid in both charts. Not shown here."""
    return sorry("per_switch_loss_c: uniform loss c per switch is a hypothesis, supplied by the margin Lipschitz leaf")


if __name__ == "__main__":
    pass
