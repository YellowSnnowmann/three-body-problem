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
  4. `sign_pattern_with_unbounded_oscillation` (2026-12-18), md section 4. (a) Naming: block j
     is (N_(j-1), N_j] with N_0 = 1 and d_n = (-1)^j C/n on it, so |d_n| = C/x_n with x_n = n
     (the class of section 2 with n0 = 0); b_j = C (H_(N_j) - H_(N_(j-1))), H_n = sum of 1/k for
     k <= n; S_j = sum of (-1)^i b_i over i <= j; u_(N_j) = u_0 + d_1 + S_j (n = 1 comes before
     block 1; take d_1 = C or -C). (b) Each N_j exists: H passes every bound
     (`divergence_for_every_unbounded_growth_rate_of_the_partial_sums`, at the bound
     H_(N_(j-1)) + (2 |S_(j-1)| + C)/C), and H rises, so some N_j > N_(j-1) has
     b_j >= 2 |S_(j-1)| + C; take the least. (c) The state after m steps of
     `the_block_sums_alternate_and_grow` is (S_(2m), S_(2m-1), m), and its new b1, b2 are
     b_(2m+1), b_(2m+2), whose choice in (b) is its `each`. (d) The `each` of the two
     `for_each_n` theorems is what that induction keeps after m steps, with u0 = u_0 + d_1. So
     u at the block ends is bounded neither above nor below, and a sequence not bounded above
     has infinitely many terms above each X (else the finitely many and X bound it): limsup
     u = +infinity, and likewise liminf u = -infinity.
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


# The oscillating member of md section 4: C > 0, the block sums b1, b2 of two blocks, the sums S
# after an even number 2m of blocks and T after the odd block before it, and u0 = u_0 + d_1.
_cc = unknown("C", above=0)
_even, _odd, _pairs = unknown("S"), unknown("T"), unknown("m")
_down, _up = unknown("b1"), unknown("b2")
_start, _bound = unknown("u0"), unknown("X")


@theorem
def the_block_sums_alternate_and_grow():
    """Two blocks a step, the odd one down and the even one up: T = S - b1, then S - b1 + b2. Each
    block sum is at least 2 |the sum before it| + C. Then after m steps S >= 2 m C and
    T <= -(2 m - 1) C: the signs alternate and the sizes grow by C a block (md section 4).
    Induction on the steps (`repeats`)."""
    return repeats(
        [(_odd, _even - _down), (_even, _even - _down + _up), (_pairs, _pairs + 1)],
        start=[(_odd, 0), (_even, 0), (_pairs, 0)],
        keeps=[_even >= 2 * _pairs * _cc, _odd <= -(2 * _pairs - 1) * _cc, _pairs >= 0],
        new=[_down, _up],
        each=[
            _down >= 2 * _even + _cc,
            _down >= -2 * _even + _cc,
            _up >= 2 * (_even - _down) + _cc,
            _up >= -2 * (_even - _down) + _cc,
        ],
    )


@theorem
def the_margin_has_no_upper_bound_along_the_even_block_ends():
    """If u0 + S <= X after each number m of steps, where S >= 2 m C, then C <= 0, against C > 0:
    no X bounds u at the even block ends from above (`for_each_n`)."""
    with given(2 * _cc > 0):
        return for_each_n(
            _pairs,
            _cc <= 0,
            each=[_start + _even <= _bound, _even >= 2 * _pairs * _cc],
            varying=[_even],
            large=[2 * _cc * _pairs - _bound + _start - _cc >= 0],
        )


@theorem
def the_margin_has_no_lower_bound_along_the_odd_block_ends():
    """If u0 + T >= X after each number m of steps, where T <= -(2 m - 1) C, then C <= 0, against
    C > 0: no X bounds u at the odd block ends from below (`for_each_n`)."""
    with given(2 * _cc > 0):
        return for_each_n(
            _pairs,
            _cc <= 0,
            each=[_start + _odd >= _bound, _odd <= -(2 * _pairs - 1) * _cc],
            varying=[_odd],
            large=[2 * _cc * _pairs + _bound - _start - 2 * _cc >= 0],
        )


@theorem
def sign_pattern_with_unbounded_oscillation():
    """Same class, signs alternating over blocks whose ends are chosen recursively (md section 4): both
    limsup u = +infinity and liminf u = -infinity. Shown since 2026-12-18, with join 4: each block
    end exists as the harmonic sums pass every bound, the block sums alternate and grow, and u at
    the block ends is bounded neither above nor below."""
    return (
        divergence_for_every_unbounded_growth_rate_of_the_partial_sums()
        and the_block_sums_alternate_and_grow()
        and the_margin_has_no_upper_bound_along_the_even_block_ends()
        and the_margin_has_no_lower_bound_along_the_odd_block_ends()
    )


@theorem
def a_real_orbit_realises_a_divergent_member():
    """NOT claimed. Whether T0 (the true trip map) has such a member is exactly what leaf 4/5 must decide."""
    return sorry("realisability of the divergent class member by the actual averaged map; deliberately open")
