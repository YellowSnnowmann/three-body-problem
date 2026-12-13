"""K4 dwell time and count: the mechanical inequalities, one obligation each.

These are the proved parts B1 and B3 of
three_bodies/leaves/r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md,
in exact form.  The old program checks single algebraic steps; this file adds the
derivation of the dwell inequality from the mean-value bound, the strict speed
bound, and the two inductions that carry the count and the summable loss to every
number of changes.

What is checked: exact algebra, exact rational inequalities, and the two
`repeats` inductions.  What is NOT checked, and is the named join:
  * the mean-value inequality |f(t2) - f(t1)| <= 2V (t2 - t1) from |f'| <= 2V,
    and the V-Lipschitz bound on each gap from |gap'| <= V.  These are the
    one-variable mean-value steps (K7-A13); the file takes the resulting
    inequality as `given`, so the arithmetic below is what is new.
  * H1 (the note 107 gate), H2 (the table of levels), H5 (the figure-eight
    counterexample) are untouched.  Case (A) on the ungated levels stays open:
    nothing here claims it.

No float is used.  No `sorry`, no new rule, no claim weakened.
"""

from chemlean import *


@theorem
def dwell_from_mean_value():
    """If f(t2) - f(t1) <= 2 V (t2 - t1) (mean-value inequality, the named join),
    f(t2) - f(t1) >= (h-1) d, h > 1, d > 0 and V > 0, then t2 - t1 >= (h-1) d/(2V).

    This is the dwell time tau of K4 section 2, step 3.
    """
    f1, f2, t1, t2, V, h, d = (unknown(n) for n in ("f1", "f2", "t1", "t2", "V", "h", "d"))
    with given(
        f2 - f1 <= 2 * V * (t2 - t1),
        f2 - f1 >= (h - 1) * d,
        h > 1,
        d > 0,
        V > 0,
        example=[f1 == 0, f2 == 1, t1 == 0, t2 == 1, V == 1, h == 2, d == 1],
    ):
        return show(t2 - t1 >= (h - 1) * d / (2 * V))


@theorem
def tau_is_the_dwell_time():
    """2 V tau = (h-1) d, V > 0 give tau = (h-1) d/(2V), the declared tau."""
    tau, V, h, d = (unknown(n) for n in ("tau", "V", "h", "d"))
    with given(
        2 * V * tau == (h - 1) * d,
        V > 0,
        example=[tau == 1, V == 1, h == 3, d == 1],
    ):
        return show(tau == (h - 1) * d / (2 * V))


@theorem
def gap_speed_is_below_V():
    """One half mu v^2 <= T, T d < S and V^2 mu d = 2 S give v^2 < V^2.

    This is the Lagrange-identity speed bound behind the V-Lipschitz gaps of K4
    section 2, step 1.  It gives |v| < V, so each gap changes by less than V in
    one unit of time.
    """
    mu, v, T, S, d, V = (unknown(n) for n in ("mu", "v", "T", "S", "d", "V"))
    with given(
        mu * v * v / 2 <= T,
        T * d < S,
        V * V * mu * d == 2 * S,
        mu > 0,
        d > 0,
        S > 0,
        V > 0,
        example=[mu == 1, v == 1, T == 1, S == 2, d == 1, V == 2],
    ):
        return show(v * v < V * V)


@theorem
def nth_change_is_after_n_minus_one_dwells():
    """t_1 >= 0, each t_{n+1} = t_n + tau, tau >= 0 give (n-1) tau <= t_n, by induction.

    This is the count half of K4 section 2, step 4, for every n.
    """
    t, k, tau = (unknown(n) for n in ("t", "k", "tau"))
    t1 = unknown("t1")
    with given(t1 >= 0, tau >= 0):
        return repeats(
            [(t, t + tau), (k, k + 1)],
            start=[(t, t1), (k, 1)],
            keeps=[t >= t1 + (k - 1) * tau],
        )


@theorem
def nth_change_is_after_n_minus_one_dwells_explicit():
    """t >= t1 + (k-1) tau and t1 >= 0 give (k-1) tau <= t."""
    t, t1, k, tau = (unknown(n) for n in ("t", "t1", "k", "tau"))
    with given(
        t >= t1 + (k - 1) * tau,
        t1 >= 0,
        example=[t == 4, t1 == 0, k == 5, tau == 1],
    ):
        return show((k - 1) * tau <= t)


@theorem
def count_bound_is_one_plus_T_over_tau():
    """(N-1) tau <= T and tau > 0 give N <= 1 + T/tau: at most 1 + T/tau changes in [0,T]."""
    N, tau, T = (unknown(n) for n in ("N", "tau", "T"))
    with given(
        tau > 0,
        (N - 1) * tau <= T,
        example=[N == 5, tau == 1, T == 4],
    ):
        return show(1 + T / tau >= N)


@theorem
def summable_loss_keeps_the_margin_for_every_number_of_changes():
    """u' = u - eps, s' = s + eps, eps >= 0, each partial sum s + eps <= S, and u0 > S:
    u >= u0 - s > 0 after any number of changes.

    This is K4 B3 for every n: the induction is the whole content, and the partial-sum
    bound is the summable-loss hypothesis `sum eps_i <= S`.
    """
    u, s, eps, S = (unknown(n) for n in ("u", "s", "eps", "Stot"))
    u0 = unknown("u0")
    with given(u0 > S, S >= 0):
        return repeats(
            [(u, u - eps), (s, s + eps)],
            start=[(u, u0), (s, 0)],
            keeps=[u >= u0 - s, s <= S],
            new=[eps],
            each=[eps >= 0, s + eps <= S],
        )


@theorem
def summable_loss_leaves_a_positive_margin():
    """u >= u0 - s and u0 > S >= s give u > 0."""
    u, u0, s, S = (unknown(n) for n in ("u", "u0", "s", "Stot"))
    with given(
        u >= u0 - s,
        s <= S,
        u0 > S,
        example=[u == 4, u0 == 5, s == 1, S == 2],
    ):
        return show(u > 0)


# Prints:
#
#     h5-k4-dwell-and-count: 8 exact dwell/count/summable-loss steps checked
#
@main
def main():
    print("h5-k4-dwell-and-count: 8 exact dwell/count/summable-loss steps checked")
