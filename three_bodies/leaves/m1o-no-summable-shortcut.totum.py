"""Exact checks for the lemma m1o-no-summable-shortcut (node M1 of LEAF_B.md).

Joins by reading (no program checks them; they are in m1o-no-summable-shortcut.md):
  0. The two inductions of `divergence_for_every_unbounded_growth_rate_of_the_partial_sums`
     speak of states, not of indices: the state after j steps is (N + j, the sum of 1/n for
     n = N+1..N+j), so after N steps it is the block; and the b of a block step is the block
     at N = 2^k, which the first induction bounds (2026-12-17).
  1. The abstract class A(R, c, p, C): margins u_{n+1} = u_n + d_n with
     c R_n^-p <= |d_n| <= C R_n^-3. That this class is what notes 105-109 give for M1 is read.
  2. That a divergent member of A is not shown to be a real orbit. The lemma only says the
     stated bounds do not exclude it.
  3. All sums are exact Fractions in the variable x_n = R_n^3, so no float enters.
No outside source was used. Notes 108 sec 5 and 109 were read, not rechecked.
"""

from fractions import Fraction as Q

from totum import *

C = Q(1)  # upper constant; the lower constant c = C and p = 3 below


def step(n, n0):
    """|d_n| = C / x_n with x_n = R_n^3 = n + n0. Largest step the class allows."""
    return C / (n + n0)


@theorem
def the_step_lies_in_the_error_class():
    """Tautology at p = 3 (c = C): both bounds are equality, so this checks only the arithmetic. For p >= 3 and R >= 1
    the lower bound c R^-p <= c R^-3 also holds, checked here for R^3 = x, p = 3 only."""
    return all(C / x <= step(n, n0) <= C / x for n0 in range(1, 6) for n in range(1, 60) for x in [n + n0])


@theorem
def each_dyadic_block_drops_at_least_half_C():
    """sum_{n=N+1}^{2N} C/n >= C/2 (n0 = 0), checked for N < 300."""
    for N in range(1, 300):
        s = sum(step(n, 0) for n in range(N + 1, 2 * N + 1))
        if s < C / 2:
            return False
    return True


@theorem
def margin_crosses_zero_from_any_start_in_the_examples():
    """u_0 = M, d_n = -C/n. First n with u_n < 0 exists for M = 1, 2, 3 (exact)."""
    for M in (1, 2, 3):
        u = Q(M)
        n = 0
        while u >= 0 and n < 100000:
            n += 1
            u -= step(n, 0)
        if u >= 0:
            return False
    return True


@theorem
def a_summable_radius_sequence_does_not_diverge_here():
    """Contrast: x_n = n^2 (R_n = n^(2/3)). Then sum C/x_n < 2C, and u_0 = 2C keeps u_n > 0.
    Finite range only. Sharpness of the dichotomy is the hand proof (section 3 of the md)."""
    u = 2 * C
    for n in range(1, 3000):
        u -= C / (n * n)
        if u <= 0:
            return False
    return True


@theorem
def divergence_for_every_unbounded_growth_rate_of_the_partial_sums():
    """For all N: sum_{n=N+1}^{2N} 1/n >= 1/2, hence the partial sums of 1/n exceed any bound.

    Shown for every N >= 1 by induction on the terms (`repeats`, a sum of any length). The state
    (n, s) starts at (N, 0), and each step adds the next term: n + 1 and s + 1/(n + 1). Every
    state keeps n >= N, s >= 0 and n s >= n - N, that is s >= 1 - N/n. After N steps n = 2N
    and s is the block sum, so s >= 1/2. (The md, section 2, takes each of the N terms
    >= 1/(2N); the invariant gives the same bound and holds at every n.) Then h starts at
    H_1 = 1 and each step adds a block b >= 1/2, so after k blocks h = H_(2^k) >= 1 + k/2, and
    h > B once k >= 2B. Joined by reading: the state after j steps is (N + j, the sum of 1/n
    for n = N+1..N+j), and the b of a step is the block at N = 2^k, which the first induction
    bounds. Checked above with exact sums for N < 300.
    """
    N, n, s = unknown("N"), unknown("n"), unknown("s")
    h, k, b, bound = unknown("h"), unknown("k"), unknown("b"), unknown("B")
    with given(n + 1 > 0):
        # Only to write the next term: every state of the induction has n >= N >= 1.
        term = 1 / (n + 1)
    with given(N >= 1):
        block = repeats(
            [(n, n + 1), (s, s + term)],
            start=[(n, N), (s, 0)],
            keeps=[n >= N, s >= 0, n * s >= n - N],
        )
        with given(n == 2 * N, n * s >= n - N):
            half = show(s >= Q(1, 2))
    blocks = repeats(
        [(h, h + b), (k, k + 1)],
        start=[(h, 1), (k, 0)],
        keeps=[h >= 1 + k / 2],
        new=[b],
        each=[b >= Q(1, 2)],
    )
    with given(k >= 2 * bound, h >= 1 + k / 2):
        past_any_bound = show(h > bound)
    return block and half and blocks and past_any_bound


@theorem
def sign_pattern_with_unbounded_oscillation():
    """Same class, signs alternating over blocks whose ends are chosen recursively (md section 4): both
    limsup u = +infinity and liminf u = -infinity. Not checked here."""
    return sorry("block alternation: block ends chosen recursively so b_j >= 2|S_{j-1}| + C; md section 4")


@theorem
def a_real_orbit_realises_a_divergent_member():
    """NOT claimed. Whether T0 (the true trip map) has such a member is exactly what leaf 4/5 must decide."""
    return sorry("realisability of the divergent class member by the actual averaged map; deliberately open")
