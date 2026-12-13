"""Scalar checks for H33: the scaled spin mismatch v vanishes (leaf h331).

Joins by reading (nothing here checks them): D0 C = O(p^4) and
D0 phi = C - sigma p + O(p^3) (notes 183 eq 2 and 184 sec 2); that phi stays
within eps of pi Z on a window of unit length in s = p^2 tau; that c = O(p).
This file checks only the elementary inequalities of the window argument in
h331-spin-mismatch-vanishes.md, sections 3 and 4. It proves no dynamics.
"""

from chemlean import *


@theorem
def small_mismatch_keeps_half_its_size_on_the_window():
    """V<=M, l=V/(2M): a slope-M function from V stays >= V/2 on [0,l]."""
    V, M = unknown("V"), unknown("M")
    with given(V > 0, M > 0, V <= M):
        l = V / (2 * M)
        return show(l <= 1 / 2) and show(V - M * l == V / 2) and show(
            l * (V / 2) == V * V / (4 * M)
        )


@theorem
def large_mismatch_keeps_half_its_size_on_half_unit_window():
    """V>=M, l=1/2: V - M/2 >= V/2, and the travel l*V/2 equals V/4."""
    V, M = unknown("V"), unknown("M")
    with given(V > 0, M > 0, V >= M):
        return show(V - M / 2 >= V / 2) and show(V / 4 > 0)


@theorem
def large_mismatch_is_excluded_when_eps_and_p_are_small():
    """V>=M and travel V/4 - c1 p <= 2 eps force 8 eps + 4 c1 p >= M."""
    V, M, eps, cp = (unknown(n) for n in ("V", "M", "eps", "cp"))
    with given(V >= M, M > 0, eps >= 0, cp >= 0, V / 4 - cp <= 2 * eps):
        return show(M <= 8 * eps + 4 * cp)


@theorem
def small_mismatch_is_quadratically_small():
    """V<=M and V^2 - 4 M c1 p <= 8 M eps (travel V^2/(4M) - c1 p <= 2 eps,
    multiplied by 4M) force V^2 <= 8 M eps + 4 M c1 p."""
    V, M, eps, cp = (unknown(n) for n in ("V", "M", "eps", "cp"))
    with given(M > 0, V >= 0, eps >= 0, cp >= 0, V * V - 4 * M * cp <= 8 * M * eps):
        return show(V * V <= 8 * M * eps + 4 * M * cp)


@theorem
def case_a_general_half_window_lam():
    """Any half window lam>0. V<=2 M lam, l=V/(2M): l<=lam, V-M l=V/2, and
    travel l V/2 - q lam <= 2 eps (q = c1 p) gives V^2 <= 8 M eps + 4 M q lam."""
    V, M, lam, eps, q = (unknown(n) for n in ("V", "M", "lam", "eps", "q"))
    with given(V > 0, M > 0, lam > 0, eps >= 0, q >= 0, V <= 2 * M * lam):
        l = V / (2 * M)
        ok = show(l <= lam) and show(V - M * l == V / 2)
        with given(l * V / 2 - q * lam <= 2 * eps):
            return ok and show(V * V <= 8 * M * eps + 4 * M * q * lam)


@theorem
def case_b_general_half_window_lam():
    """Any half window lam>0. V>2 M lam, l=lam: V-M lam>=V/2, and travel
    lam V/2 - q lam <= 2 eps forces M lam^2 < 2 eps + q lam (no division)."""
    V, M, lam, eps, q = (unknown(n) for n in ("V", "M", "lam", "eps", "q"))
    with given(
        M > 0,
        lam > 0,
        eps >= 0,
        q >= 0,
        V > 2 * M * lam,
        lam * V / 2 - q * lam <= 2 * eps,
    ):
        return show(V - M * lam >= V / 2) and show(M * lam * lam < 2 * eps + q * lam)
