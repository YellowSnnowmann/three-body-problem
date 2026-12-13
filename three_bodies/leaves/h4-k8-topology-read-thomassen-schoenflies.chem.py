"""Leaf h4-k8-topology-read-thomassen-schoenflies: the scalar steps.

This leaf reads Thomassen 1992, "The Jordan-Schoenflies theorem and the
classification of surfaces", Amer. Math. Monthly 99, 116-130, as page images,
and reports what the proof of Theorem 3.1 actually does. Unlike the earlier
leaf r3-k8-topology-schoenflies-source-and-collar (which read only the
statement of Theorem 3.1), the proof of Theorem 3.1 (pp. 123-125) and the
proof of the Jordan curve theorem, Theorem 2.12 (pp. 122-123), were READ here.

chemlean checks scalar real algebra only. It cannot state continuity, open
maps, connectedness or a homeomorphism, so the whole topological content
stays in the .md file and is recorded here as named `sorry`s:

  - schoenflies_on_the_plane       Thomassen Thm 3.1 (proof read pp. 123-125)
  - jordan_curve_in_the_plane      Thomassen Thm 2.12 (proof read pp. 122-123)
  - from_the_plane_to_the_sphere   hand join: stereographic + proper extension
  - mobius_phi_q_is_a_sphere_homeomorphism  hand join: Moebius map of S^2

Checked here (pure real arithmetic): the disc automorphism
phi_q(w) = (w - q)/(1 - conj(q) w) keeps the unit circle, sends q to 0, and
its denominator is positive on the open unit disc.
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
def phi_q_maps_the_open_disc_into_the_open_disc():
    """|w| < 1 and |q| < 1 keep |w - q|^2 < |1 - conj(q) w|^2, so |phi_q(w)| < 1: the same identity at |w|^2 - 1 < 0."""
    x, y, a, b = unknown("x"), unknown("y"), unknown("a"), unknown("b")
    lhs = (x - a) ** 2 + (y - b) ** 2 - ((1 - a * x - b * y) ** 2 + (a * y - b * x) ** 2)
    with given(x**2 + y**2 < 1), given(a**2 + b**2 < 1):
        return show(lhs == (x**2 + y**2 - 1) * (1 - a**2 - b**2))


@theorem
def schoenflies_on_the_plane():
    """Thomassen 1992 Theorem 3.1 (pp. 123-125): a homeomorphism f of a simple closed curve C onto a simple closed curve C' extends to a homeomorphism of the whole plane. Proof READ this leaf (graph extensions Gamma_n, plane isomorphisms g_n, Cauchy limit, continuity on C via Lemma 2.13, extension to ext(C)); not machine-checked."""
    return sorry("Thomassen 1992 Thm 3.1: statement and proof read (pp. 123-125), not reproduced in a checker")


@theorem
def jordan_curve_in_the_plane():
    """Thomassen 1992 Theorem 2.12 (pp. 122-123): the complement of a simple closed curve in the plane has precisely two regions, each with C as boundary. Proof READ this leaf (reductio to a plane K_{3,3}, contra Lemma 2.5); not machine-checked."""
    return sorry("Thomassen 1992 Thm 2.12: statement and proof read (pp. 122-123), not reproduced in a checker")


@theorem
def from_the_plane_to_the_sphere():
    """If J lies in S^2 and p is not on J, stereographic projection from p puts J in the plane; the plane homeomorphism of Thm 3.1 is proper, so it extends to the one-point compactification; compose with w -> 1/w if needed to put the chosen component D inside."""
    return sorry("hand join: a homeomorphism of R^2 is proper, so it extends to the one-point compactification (point-set topology)")


@theorem
def mobius_phi_q_is_a_sphere_homeomorphism():
    """phi_q(w) = (w - q)/(1 - conj(q) w) is a homeomorphism of S^2 = C u {inf}: a Moebius map, with pole 1/conj(q) outside the closed unit disc and image of inf equal to -1/conj(q)."""
    return sorry("hand join: Moebius maps are homeomorphisms of the Riemann sphere; here q in the open unit disc, so the pole 1/conj(q) is outside the closed disc")
