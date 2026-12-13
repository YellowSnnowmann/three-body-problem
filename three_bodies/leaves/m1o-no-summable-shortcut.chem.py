"""Exact finite checks for the lemma m1o-no-summable-shortcut (node M1 of LEAF_B.md).

Joins by reading (no program checks them; they are in m1o-no-summable-shortcut.md):
  1. The abstract class A(R, c, p, C): margins u_{n+1} = u_n + d_n with
     c R_n^-p <= |d_n| <= C R_n^-3. That this class is what notes 105-109 give for M1 is read.
  2. That a divergent member of A is not shown to be a real orbit. The lemma only says the
     stated bounds do not exclude it.
  3. All sums are exact Fractions in the variable x_n = R_n^3, so no float enters.
No outside source was used. Notes 108 sec 5 and 109 were read, not rechecked.
"""

from fractions import Fraction as Q

from chemlean import *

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
    Checked above for N < 300. The universal step is one line (N terms, each >= 1/(2N))."""
    return sorry("universal N in the dyadic block bound; hand proof md section 2, each term >= 1/(2N)")


@theorem
def sign_pattern_with_unbounded_oscillation():
    """Same class, signs alternating over blocks whose ends are chosen recursively (md section 4): both
    limsup u = +infinity and liminf u = -infinity. Not checked here."""
    return sorry("block alternation: block ends chosen recursively so b_j >= 2|S_{j-1}| + C; md section 4")


@theorem
def a_real_orbit_realises_a_divergent_member():
    """NOT claimed. Whether T0 (the true trip map) has such a member is exactly what leaf 4/5 must decide."""
    return sorry("realisability of the divergent class member by the actual averaged map; deliberately open")
