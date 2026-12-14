"""Micro-obligation g3519 for consumer H23-E05 (see m2-g3519.md).

The exact claim:

    H: a0 = 3 g/(4 s);  rho = g/(s^2 n);  s^2 = K.
    C: 2 a0/(rho s) = 3 n/2.
    Step: substitute, (3 g/(2 s)) * (s^2 n/(g s)) = 3 n/2; g and s cancel.

How the claim is carried.  a0, rho, K, g, s and n are six reals, with no order assumed.
The three antecedent equations are given literally: they fix a0 and rho in terms of
g, s and n, and K as s^2.  The only further givens are the nonzero conditions s != 0, n != 0 and
rho != 0.  Those are not extra mathematical hypotheses: they are exactly what makes the
quotients written in the hypothesis `a0 = 3 g/(4 s)` (needs s != 0), in the hypothesis
`rho = g/(s^2 n)` (needs s != 0 and n != 0), and in the conclusion `2 a0/(rho s)` (needs
rho != 0 and s != 0) have values.  No positivity or other ordering is imposed, so negative
g, s and n are included wherever the expressions are defined.

The two claims in the `using` list of the main theorem are not extra hypotheses: 4 s a0 =
3 g is the first antecedent cleared of its division, and rho s^2 n = g is the second one
cleared, and both are shown first from the three equations.

JOINS MADE BY READING: none.  Every step is exact rational algebra on the unknowns below.
No source is used, no float is used, there is no definite integral (A06), no trigonometry
(A15), no wave-integral or other composition, and no `sorry`.
"""

from chemlean import *


@theorem
def two_a0_is_three_g_over_two_s():
    """From a0 = 3 g/(4 s), with s != 0: 2 a0 = 3 g/(2 s)."""
    g, s, a0 = unknown("g"), unknown("s"), unknown("a0")
    with given(s != 0), given(a0 == 3 * g / (4 * s)):
        return show(2 * a0 == 3 * g / (2 * s))


@theorem
def rho_times_s_is_g_over_s_n():
    """From rho = g/(s^2 n), with s != 0 and n != 0: rho s = g/(s n)."""
    g, s, n, rho = unknown("g"), unknown("s"), unknown("n"), unknown("rho")
    with given(s != 0, n != 0), given(rho == g / (s**2 * n)):
        return show(rho * s == g / (s * n))


@theorem
def the_product_cancels_to_three_n_over_two():
    """(3 g/(2 s)) * (s^2 n/(g s)) = 3 n/2 for nonzero g, s, n: g and s cancel."""
    g, s, n = unknown("g"), unknown("s"), unknown("n")
    with given(g != 0, s != 0, n != 0):
        return show((3 * g / (2 * s)) * (s**2 * n / (g * s)) == 3 * n / 2)


@theorem
def the_logH_constant():
    """g3519 exactly, as the literal implication.

    Given a0 = 3 g/(4 s), rho = g/(s^2 n) and s^2 = K, and the nonzero conditions under which
    the quotients in those equations and in the conclusion are defined, show
    2 a0/(rho s) = 3 n/2.

    The two `using` claims are shown first from the givens and so are not hypotheses:
    4 s a0 = 3 g is the first equation cleared of its division by 4 s, and rho s^2 n = g is
    the second cleared of its division by s^2 n.  Substituting them,
    2 a0/(rho s) = (3 g/(2 s)) * (s^2 n/(g s)) = 3 n/2, which is the one ledger step.
    """
    g, s, n, a0, rho, K = (unknown(t) for t in ("g", "s", "n", "a0", "rho", "K"))
    with (
        given(s != 0, n != 0, rho != 0),
        given(a0 == 3 * g / (4 * s), rho == g / (s**2 * n), s**2 == K),
    ):
        return show(
            2 * a0 / (rho * s) == 3 * n / 2,
            using=[4 * s * a0 == 3 * g, rho * s**2 * n == g],
        )


@theorem
def the_logH_constant_with_a0_and_rho_substituted():
    """The same identity with a0 and rho written out: a cross-check on the encoding.

    With a0 = 3 g/(4 s) and rho = g/(s^2 n) put in, the left side is
    (3 g/(2 s)) * (s^2 n/(g s)) = 3 n/2.  The three equations introduce a0, rho and K and fix
    them; there is no other a0 or rho in the claim, so this is the same implication, not a
    different or weaker one.
    """
    g, s, n, K = (unknown(t) for t in ("g", "s", "n", "K"))
    with given(g != 0, s != 0, n != 0), given(s**2 == K):
        a0 = 3 * g / (4 * s)
        rho = g / (s**2 * n)
        return show(2 * a0 / (rho * s) == 3 * n / 2)
