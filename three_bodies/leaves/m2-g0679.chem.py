"""Micro-obligation g0679 for consumer H23-E16 (see m2-g0679.md).

The exact claim:

    H: 0 < p <= 1;  |Omega| <= C p^4.
    C: |Omega^2| <= C^2 p^8  and  p^8 <= p^5.
    Step: square the bound; p^8 = p^5 p^3 <= p^5, so the Omega^2/(1 - Omega) term is
    O(p^5)-negligible.

How the claim is carried.  Every symbol is a real unknown with no value chosen for it, so each
theorem below holds for every case that meets its hypotheses.  `p`, `Omega` and `C` are the
three symbols of the micro-obligation.  The size `|Omega|` is chemlean's `abs(Omega)`, which
the prover reads as `sqrt(Omega^2)`; on the real line that is the usual absolute value.  The
bound `|Omega| <= C p^4` is squared to `|Omega|^2 <= C^2 p^8`, and `|Omega^2| = |Omega|^2`,
so the first conclusion follows.  The second is `p^8 = p^5 p^3 <= p^5`, using `0 < p <= 1`.

The three antecedents are placed in `given` inside the theorem `g0679_exactly`, one for one:
`p > 0` (the left half of `0 < p`), `p <= 1` (the right half), and `abs(Omega) <= C * p**4`.
Nothing else is assumed.  In particular the desired conclusion is not among the givens and no
positivity of `C` is assumed: `C p^4 >= 0` is derived from `|Omega| >= 0` and the bound,
never posited.

JOINS MADE BY READING: none.  Every step is exact real arithmetic checked by chemlean's own
search: `squaring_a_nonnegative_bound` is the monotonicity of the square on nonnegative
reals; `the_omega_bound_squares` derives `C p^4 >= 0`, squares, and uses
`|Omega^2| = |Omega|^2`; `the_eighth_power_is_below_the_fifth` multiplies `p^5 >= 0` by
`p^3 <= 1`.  No source is used as a step of proof, no float appears, there is no definite
integral (A06), no trigonometry (A15), no wave-integral or other composition, and no `sorry`.
"""

from chemlean import *

p, Omega, C = (unknown(name) for name in ("p", "Omega", "C"))


@theorem
def squaring_a_nonnegative_bound():
    """If 0 <= a <= b then a^2 <= b^2.

    This is the `square the bound` step in general form.  It needs `a >= 0`, because the
    square is not monotone on all reals; here `a` will be `|Omega|`.
    """
    a, b = unknown("a"), unknown("b")
    with given(a >= 0, b >= a):
        return show(a**2 <= b**2)


@theorem
def the_omega_bound_squares():
    """From `0 < p <= 1` and `|Omega| <= C p^4`: `|Omega^2| <= C^2 p^8`.

    The bound has a nonnegative right side, because `C p^4 >= |Omega| >= 0`.  Squaring the
    nonnegative inequality gives `|Omega|^2 <= (C p^4)^2 = C^2 p^8`, and `|Omega^2|` is
    `|Omega|^2` on the real line.
    """
    with given(p > 0, p <= 1, abs(Omega) <= C * p**4):
        size_nonneg = show(abs(Omega) >= 0)
        right_nonneg = show(C * p**4 >= 0)
        squared = show(abs(Omega) ** 2 <= (C * p**4) ** 2)
        expands = show((C * p**4) ** 2 == C**2 * p**8)
        same = show(abs(Omega**2) == abs(Omega) ** 2)
        return size_nonneg and right_nonneg and squared and expands and same


@theorem
def the_eighth_power_is_below_the_fifth():
    """From `0 < p <= 1`: `p^8 <= p^5`.

    `p^8 = p^5 p^3`, `p^5 >= 0` and `p^3 <= 1`, so `p^5 p^3 <= p^5`.
    """
    with given(p > 0, p <= 1):
        factor = show(p**3 <= 1)
        nonneg = show(p**5 >= 0)
        product = show(p**5 * p**3 <= p**5 * 1)
        ident = show(p**8 == p**5 * p**3)
        return factor and nonneg and product and ident and show(p**8 <= p**5)


@theorem
def g0679_exactly():
    """g0679, exactly: with `0 < p <= 1` and `|Omega| <= C p^4`, both
    `|Omega^2| <= C^2 p^8` and `p^8 <= p^5` hold.

    The two conclusions are the two halves of the single step in the ledger.  The first is
    the squared `Omega` bound; the second lets the `Omega^2/(1 - Omega)` term be treated as
    `O(p^5)`-negligible by its consumer.  The `1/(1 - Omega)` split itself is a different
    micro-obligation (H23-E15, g2479), and is not assumed or used here.
    """
    with given(p > 0, p <= 1, abs(Omega) <= C * p**4):
        squared = show(abs(Omega**2) <= C**2 * p**8)
        power = show(p**8 <= p**5)
        return squared and power
