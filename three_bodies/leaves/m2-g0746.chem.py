"""Micro-obligation g0746, serving MS-09 (child m1o-no-summable-shortcut).

Exact hypotheses: R_k > 0; abs(d_k) <= C R_k^(-3) for all k >= 0; s_n = sum_{k=0}^{n-1} R_k^(-3);
u_n = u_0 + sum_{k=0}^{n-1} d_k; C > 0.

Exact conclusion: for every n >= 0, abs(u_n - u_0) <= C s_n.

This is the canonical micro-obligation g0746 for the consumer MS-09 (child
m1o-no-summable-shortcut, under parent M2). The single step is
abs(u_n - u_0) = abs(sum d_k) <= sum abs(d_k) <= C sum R_k^(-3) = C s_n, by induction.

The induction is written as a `repeats` proof: `diff` starts at 0 and gains one term `d` per step;
`s` starts at 0 and gains one term `rate`, standing for `R_k^(-3)`, per step. Each step carries
`|d| <= C rate` and `rate > 0` from the hypotheses. The kept claim is the two inequalities
`diff <= C s` and `-diff <= C s`, which together state `|diff| <= C s`; it holds at n = 0 and is
kept by every step, so it holds after any number of steps, that is for every n >= 0.

Joins made by reading: none. The whole claim is order arithmetic and field algebra on real
numbers under the stated hypotheses. There is no flow, no geometry, no cited source, no integral
(A06), no trigonometry (A15) and no wave-integral composition. No float run is used; no `sorry`
is used.
"""

from chemlean import *

_C = unknown("C")  # the constant in |d_k| <= C R_k^(-3); hypothesis C > 0 is taken as given
_diff = unknown("u_n minus u_0")  # the running sum of the d_k
_s = unknown("s_n")  # the running sum of the R_k^(-3)
_d = unknown("d_k")  # the next term added to u
_rate = unknown("R_k^ minus 3")  # the next term added to s


@theorem
def g0746_the_running_sum_is_at_most_C_times_s_n():
    """From |d_k| <= C R_k^(-3) with R_k > 0 and C > 0: for every n >= 0, |u_n - u_0| <= C s_n.

    The program starts diff = 0 and s = 0 and adds d_k to diff and R_k^(-3) to s at each step.
    The kept claim `diff <= C s` and `-diff <= C s` says `|diff| <= C s`. At the start both sides
    are 0. A step keeps it, because d <= C rate and -d <= C rate give
    diff + d <= C s + C rate = C (s + rate) and -(diff + d) <= C (s + rate). After any number of
    steps diff is u_n - u_0 and s is s_n, which is the conclusion.
    """
    with given(_C > 0):
        return repeats(
            [(_diff, _diff + _d), (_s, _s + _rate)],
            start=[(_diff, 0), (_s, 0)],
            keeps=[_diff <= _C * _s, -_diff <= _C * _s],
            new=[_d, _rate],
            each=[_d <= _C * _rate, -_d <= _C * _rate, _rate > 0],
        )
