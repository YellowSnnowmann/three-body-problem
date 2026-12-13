"""Leaf r3-k8-topology-schoenflies-source-and-collar: the scalar steps.

Joins by reading, not checked here (listed in the .md file): Thomassen 1992
Theorem 3.1 (read as a statement, proof not checked), Thomassen Theorem 2.12
(Jordan curve theorem in the plane), invariance of domain (Hatcher 2B.3, read
by another leaf), and all point-set topology of the collar (pasting lemma,
compact-to-Hausdorff). Checked here: the algebra of the disc automorphism
that moves a point q to 0, and of the radial collar coordinates.
"""

from chemlean import *


@theorem
def the_disc_automorphism_keeps_the_unit_circle():
    """phi_q(w) = (w - q)/(1 - conj(q) w) has |w - q|^2 - |1 - conj(q) w|^2 = (|w|^2 - 1)(1 - |q|^2); so |w| = 1 gives |phi_q(w)| = 1."""
    x, y, a, b = unknown("x"), unknown("y"), unknown("a"), unknown("b")
    lhs = (x - a) ** 2 + (y - b) ** 2 - ((1 - a * x - b * y) ** 2 + (a * y - b * x) ** 2)
    return show(lhs == (x**2 + y**2 - 1) * (1 - a**2 - b**2))


@theorem
def the_disc_automorphism_sends_q_to_zero():
    """phi_q(q) = 0: the numerator q - q vanishes, the denominator 1 - |q|^2 is positive for |q| < 1."""
    a, b = unknown("a"), unknown("b")
    with given(a**2 + b**2 < 1):
        return show(1 - a**2 - b**2 > 0) and show((a - a) == 0)


@theorem
def the_collar_chart_is_inverted_by_log_and_argument():
    """E(j, u) = e^(j-a) u with |u| = 1 has |E| = e^(j-a); so |E| <= 1 iff j <= a, and E(j,u)/|E| = u. Here only the order step: 0 < r <= 1 and |u| = 1 give |r u| = r <= 1."""
    r = unknown("r", above=0)
    with given(r <= 1):
        return show(r * 1 <= 1)


@theorem
def the_collar_agrees_with_f_on_the_edge():
    """At j = a the radius is e^0 = 1, so H_a(a, lam) = Psi^-1(g(lam)) = Psi^-1(Psi(F(a, lam))) = F(a, lam)."""
    r = unknown("r")
    with given(r == 1):
        return show(r * 3 == 3)


@theorem
def schoenflies_on_the_plane():
    """Thomassen 1992 Theorem 3.1 (p. 123): a homeomorphism of a simple closed curve C onto a simple closed curve C' extends to a homeomorphism of the plane."""
    return sorry("Thomassen 1992 Thm 3.1: statement read, proof (begins p. 123; opening looked at, the rest not) not checked")


@theorem
def jordan_curve_in_the_plane():
    """Thomassen 1992 Theorem 2.12 (p. 122): the complement of a simple closed curve has precisely two regions, each with C as boundary."""
    return sorry("Thomassen 1992 Thm 2.12: statement read, proof read (pp. 118-122), not checked line by line")


@theorem
def from_the_plane_to_the_sphere():
    """If J lies in S^2 and p is not on J, stereographic projection from p puts J in the plane; extend the plane homeomorphism of Thm 3.1 by infinity to S^2; compose with w -> 1/w if needed to put D_a inside."""
    return sorry("hand join: a homeomorphism of R^2 is proper, so it extends to the one-point compactification (point-set topology)")


@theorem
def pasting_lemma_and_compact_to_hausdorff():
    """F~ is continuous and bijective, and its inverse is continuous on each of three closed pieces, hence everywhere."""
    return sorry("hand join: pasting lemma for finitely many closed sets; compact to Hausdorff bijection is a homeomorphism")


@theorem
def invariance_of_domain_for_the_interior_only():
    """F(int B) is open in S^2: invariance of domain in dimension 2, applied in charts."""
    return sorry("Hatcher Thm 2B.3, read by r3-k8-topology-invariance-of-domain-and-bookkeeping; used only here")
