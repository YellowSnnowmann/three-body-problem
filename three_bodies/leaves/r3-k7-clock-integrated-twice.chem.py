"""Scalar steps of the leaf r3-k7-clock-integrated-twice (see the markdown beside it).

Joins by reading, which no program here checks: (1) Fubini on the triangle and the inner integral
int_z^T sin(tau - z) dtau = 1 - cos(T - z); (2) monotonicity of the integral for a non-negative kernel;
(3) the elementary calculus facts int_0^T (1 - cos u) du = T - sin T and T - sin T <= 2 pi on [0, 2 pi].
These are the named sorries below, shown by hand in the markdown. Each other theorem is a real-number step.
"""

from chemlean import *


@theorem
def kernel_is_nonnegative_from_cosine_at_most_one():
    """1 - c >= 0 when c <= 1 (c = cos(T - z))."""
    c = unknown("c")
    with given(c <= 1, example=[c == 0]):
        return show(1 - c >= 0)


@theorem
def sup_times_kernel_integral_bound():
    """If |I| <= M K with K = T - s and K <= 2 pi, M >= 0, then |I| <= 2 pi M."""
    I, M, K, T, s, pi = (unknown(n) for n in ("I", "M", "K", "T", "s", "pi"))
    with given(M >= 0, K == T - s, K <= 2 * pi, I <= M * K, -M * K <= I,
               example=[M == 1, K == 1, T == 1, s == 0, pi == 4, I == 0]):
        return show(I <= 2 * pi * M) and show(-2 * pi * M <= I)


@theorem
def time_bound_is_below_7():
    """2 pi (1 + 39.2 lam) < 7 for 0 <= lam <= 1/1000 and pi < 3.1416."""
    lam, pi = unknown("lam"), unknown("pi")
    with given(lam >= 0, lam <= exact("1/1000"), pi > 0, pi < exact("31416/10000"),
               example=[lam == 0, pi == 3]):
        return show(2 * pi * (1 + exact("392/10") * lam) < 7)


@theorem
def sorry_fubini_triangle():
    """int_0^T int_0^tau f(z) sin(tau - z) dz dtau = int_0^T f(z) int_z^T sin(tau - z) dtau dz = int_0^T f(z)(1 - cos(T - z)) dz."""
    return sorry("Fubini for a continuous integrand on the triangle 0 <= z <= tau <= T; markdown sections 1 and 2")


@theorem
def sorry_kernel_integral_over_a_turn():
    """int_0^T (1 - cos u) du = T - sin T <= 2 pi for T in [0, 2 pi]."""
    return sorry("antiderivative u - sin u, and T - sin T increasing with value 2 pi at 2 pi; markdown section 3")
