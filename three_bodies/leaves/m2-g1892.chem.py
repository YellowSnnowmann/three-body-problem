"""Micro-obligation g1892, serving consumer MS-18 (child m1o-no-summable-shortcut).

Exact hypotheses: C > 0; u_0 = 2C; u_N = u_0 - C sum_{n=1}^{N} 1/n^2; N >= 1.
Exact conclusion: u_N > 0 for every N >= 1.
Single step: the partial sum is below 2 (MS-16), so C * sum < 2C = u_0; subtract.

The partial sum in the hypotheses is a sum with a variable number of terms. chemlean has no
Greek-sigma term former, but it has `repeats`, the proof word for "and so on, for every number
of steps": a running value is shown at the start and is shown to be kept by one step, hence
holds after any number of steps. That is exactly a variable-length sum. So the program models
u_N and the partial sum by their recurrences

    u_1 = u_0 - C * 1            (the n = 1 term is 1/1^2 = 1)
    u_{N+1} = u_N - C / (N+1)^2  (add the next term of the sum)

and runs `N` from 1 upward. The recurrence is the definition of the finite sum
sum_{n=1}^{N} 1/n^2, so no identity is assumed: starting at u_0 - C and subtracting
C/(N+1)^2 at step N builds u_0 - C sum_{n=1}^{N} 1/n^2 exactly.

What is proved is slightly stronger than the bare `u_N > 0`, and it is exactly the sharp form
of the MS-16 step. Writing s_N = sum_{n=1}^{N} 1/n^2, the telescoping bound is
s_N <= 2 - 1/N. Multiply by C > 0 and subtract from u_0 = 2C:

    u_N = 2C - C s_N >= 2C - C (2 - 1/N) = C / N > 0.

The program carries `u >= C/N` and `u > 0` together through the induction. Both hold at N = 1
(C >= C and C > 0) and one step keeps both, so both hold after any number of steps, i.e. for
every N >= 1. The conclusion `u_N > 0` is the second kept claim; it is not among the givens.

Joins made by reading: none. The whole claim is order arithmetic and field algebra on real
numbers under the stated hypotheses. There is no flow, no geometry, no normal form, no remainder
estimate, no cited source, no integral (A06), no trigonometry (A15) and no wave-integral
composition. No float is used: every quantity is an exact unknown. No `sorry` is used.
"""

from chemlean import *

# `cap` is the print name for the constant C.  The Python name avoids the element symbol C,
# while the unknown it creates is printed `C`; only its positivity `C > 0` is given.
cap = unknown("C")
u_0 = unknown("u_0")  # the start value, given equal to 2C
u = unknown("u_N")  # the running value u_N
clock = unknown("N")  # the running count N, starting at 1
term = unknown(
    "1 over N plus 1 ^2"
)  # the next term of the partial sum, another number at each step


@theorem
def g1892():
    """From C > 0 and u_0 = 2C: u_N = u_0 - C sum_{n=1}^{N} 1/n^2 is positive for every N >= 1.

    The running value `u` starts at u_0 - C, which is u_1 (the n = 1 term of the sum is 1),
    and at step N it becomes u - C * term, where `term` is the next partial-sum term
    term = 1/(N+1)^2.  Two claims are kept: `N * u >= C` (equivalently u >= C/N, which is the
    sharp MS-16 telescoping bound s_N <= 2 - 1/N multiplied by C and subtracted from 2C), and
    `u > 0` (the conclusion).

    * Start, N = 1: u = u_0 - C = 2C - C = C, so 1 * C >= C and C > 0.
    * Step, N -> N+1: with term * (N+1)^2 = 1 and N >= 1,
          u - C * term > 0            (because u >= C/N > C/(N+1)^2 = C * term), and
          (N+1) * (u - C * term) >= C (because (N+1) u >= C (N+1)/N = C + C/N, and
                                       (N+1) C * term = C/(N+1), so the new margin is
                                       C + C/N - C/(N+1) = C + C/(N(N+1)) > C).

    Since N starts at 1 and every step advances it by one, `N` takes every whole value >= 1 and
    no case is dropped.  The hypotheses are exactly C > 0 and u_0 = 2C; N >= 1 is the range of
    the induction, carried as `each`, and the per-step term is the definition of the partial sum.
    """
    with given(cap > 0, u_0 == 2 * cap):
        return repeats(
            [(u, u - cap * term), (clock, clock + 1)],
            start=[(u, u_0 - cap), (clock, 1)],
            keeps=[u > 0, clock * u >= cap],
            new=[term],
            each=[term * (clock + 1) ** 2 == 1, clock >= 1],
            example=[cap == 1, u_0 == 2, u == 1, clock == 1, term == 1 / 4],
        )
