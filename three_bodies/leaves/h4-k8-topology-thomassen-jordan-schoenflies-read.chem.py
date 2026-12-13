"""Leaf h4-k8-topology-thomassen-jordan-schoenflies-read: the scalar steps.

This leaf proves Claim S (sphere Schoenflies with a chosen side) from ONE input,
Thomassen 1992, "The Jordan-Schoenflies theorem and the classification of
surfaces", Amer. Math. Monthly 99, 116-130, Theorem 3.1 (plane Jordan-Schoenflies),
printed pp. 123-125, read this pass as page images. Theorem 2.12 (the Jordan
curve theorem) is read but shown to be redundant: on the sphere it is a corollary
of Theorem 3.1. The converse is also proved (Claim S implies plane Schoenflies,
via the coning lemma), so Claim S is exactly the classical theorem.

Two things are new in this escalation pass and are checked or named below:

  * the elementary shear proves Claim S outright for the circles that are
    GRAPHS j = c(lambda) in a cylindrical chart of S^2 (md section 6); this is
    exactly the class the k8 barrier uses, and it needs no Schoenflies;
  * the degree +-1 hypothesis on a band map's edge curve does NOT make it a
    graph (md section 7), so the shear does not reach the collar's edge curves.

chemlean checks scalar real algebra only. It cannot state continuity, open maps,
connectedness, components or a homeomorphism, so the topological content stays in
the .md file and is recorded here as named `sorry`s:

  - plane_schoenflies                 the single read input: Thomassen Thm 3.1
  - claim_s                           hand proof (md section 5)
  - coning_lemma                      hand proof (md Lemma 6)
  - relative_transitivity             hand proof (md Lemma 7)
  - plane_schoenflies_from_claim_s    hand proof (md section 5), the converse

Checked here (pure real arithmetic), eight theorems in all: the disc
automorphism identity (`disc_identity`) and its variant with both factors
negative (`disc_identity_with_both_factors_negative`), the positive denominator
on the open disc (`denominator_is_positive`), that psi_q sends q to 0
(`psi_q_sends_q_to_zero`), that the coning map r * xi -> r * phi(xi) rescales
the radius only (`coning_preserves_the_radius`), and the three scalar facts
behind the shear of section 6 (the graph maps to the zero level and the two
sides keep their sign: `the_shear_sends_a_graph_point_to_the_zero_level`,
`the_shear_keeps_the_low_side_low`, `the_shear_keeps_the_high_side_high`).
"""

from chemlean import *


@theorem
def disc_identity():
    """|w - q|^2 - |1 - conj(q) w|^2 = (|w|^2 - 1)(1 - |q|^2).

    In real coordinates w = x + i y, q = a + i b. So |w| = 1 gives
    |psi_q(w)| = 1 and |w| < 1, |q| < 1 give |psi_q(w)| < 1.
    """
    x, y, a, b = unknown("x"), unknown("y"), unknown("a"), unknown("b")
    lhs = (x - a) ** 2 + (y - b) ** 2 - ((1 - a * x - b * y) ** 2 + (a * y - b * x) ** 2)
    return show(lhs == (x**2 + y**2 - 1) * (1 - a**2 - b**2))


@theorem
def disc_identity_with_both_factors_negative():
    """Same identity, under |w| < 1 and |q| < 1, so |phi_q(w)| < 1.

    The right side is (negative)(positive) < 0, i.e. |w - q|^2 < |1 - conj(q) w|^2.
    """
    x, y, a, b = unknown("x"), unknown("y"), unknown("a"), unknown("b")
    lhs = (x - a) ** 2 + (y - b) ** 2 - ((1 - a * x - b * y) ** 2 + (a * y - b * x) ** 2)
    with given(x**2 + y**2 < 1), given(a**2 + b**2 < 1):
        return show(lhs == (x**2 + y**2 - 1) * (1 - a**2 - b**2))


@theorem
def denominator_is_positive():
    """1 - |q|^2 > 0 for |q| < 1: the pole 1/conj(q) lies outside cl Delta."""
    a, b = unknown("a"), unknown("b")
    with given(a**2 + b**2 < 1):
        return show(1 - a**2 - b**2 > 0)


@theorem
def psi_q_sends_q_to_zero():
    """phi_q(q) = 0: the numerator q - q vanishes; the denominator is 1 - |q|^2 > 0."""
    a, b = unknown("a"), unknown("b")
    with given(a**2 + b**2 < 1):
        return show((a - a) == 0) and show(1 - a**2 - b**2 > 0)


@theorem
def coning_preserves_the_radius():
    """|r * phi(xi)| = r for xi on T: (r x)^2 + (r y)^2 = r^2 (x^2 + y^2).

    Lemma 6 uses this to get Phi(Delta) = Delta and continuity at 0.
    """
    r, x, y = unknown("r"), unknown("x"), unknown("y")
    return show((r * x) ** 2 + (r * y) ** 2 == r**2 * (x**2 + y**2))


@theorem
def the_shear_sends_a_graph_point_to_the_zero_level():
    """sigma(j, lam) = (j - c(lam), lam): on the graph j = c this reads level 0.

    md section 6: the shear homeomorphism of the cylinder carries the graph
    circle {j = c(lam)} onto the equator {j = 0}.
    """
    j, c = unknown("j"), unknown("c")
    with given(j == c):
        return show(j - c == 0)


@theorem
def the_shear_keeps_the_low_side_low():
    """The side j < c maps to the side j - c < 0, the low half-cylinder."""
    j, c = unknown("j"), unknown("c")
    with given(j < c):
        return show(j - c < 0)


@theorem
def the_shear_keeps_the_high_side_high():
    """The side c < j maps to the side 0 < j - c, the high half-cylinder."""
    j, c = unknown("j"), unknown("c")
    with given(c < j):
        return show(j - c > 0)


@theorem
def plane_schoenflies():
    """Thomassen 1992 Theorem 3.1 (pp. 123-125): the single input.

    A homeomorphism f between simple closed plane curves extends to a
    homeomorphism of the whole plane. Statement and full proof READ as page
    images this leaf (graph extensions Gamma_n, plane isomorphisms g_n, the
    Cauchy limit on int(C), continuity on C via Lemma 2.13, extension to ext(C));
    not machine-checked. This is the only read-only join of the leaf.
    """
    return sorry(
        "Thomassen 1992 Thm 3.1: statement and proof read (pp. 123-125), "
        "not reproduced in a checker"
    )


@theorem
def claim_s():
    """Claim S: for an embedded circle J in S^2 and a chosen side D there is a
    homeomorphism Psi of S^2 with Psi(J) = T, Psi(D) = Delta, Psi(cl D) = cl Delta.

    Proved by hand in the .md (section 5) from plane_schoenflies alone:
    stereographic passage, proper extension, component counting, inversion for
    the side. Thomassen Thm 2.12 is NOT used. Cannot be stated in chemlean.
    """
    return sorry("hand proof: md section 5, from plane_schoenflies")


@theorem
def coning_lemma():
    """A homeomorphism phi of T extends to a homeomorphism Phi of cl Delta by
    Phi(r xi) = r phi(xi), Phi(0) = 0, with Phi(Delta) = Delta.

    Proved by hand in the .md (Lemma 6). Weaker than Schoenflies; cannot be
    stated in chemlean.
    """
    return sorry("hand proof: md Lemma 6")


@theorem
def relative_transitivity():
    """For a homeomorphism phi of T and p, q in Delta there is a homeomorphism
    Phi of cl Delta with Phi|T = phi and Phi(p) = q.

    Proved by hand in the .md (Lemma 7) from the coning lemma and the disc
    automorphism. Cannot be stated in chemlean.
    """
    return sorry("hand proof: md Lemma 7")


@theorem
def plane_schoenflies_from_claim_s():
    """The converse: Claim S implies plane Schoenflies.

    Proved by hand in the .md (section 5): inner coning on cl D_1, outer coning
    on cl D_1^ext made to fix inf by relative transitivity, then pasting along C.
    Makes Claim S equivalent to the classical theorem (the precise obstruction).
    Cannot be stated in chemlean.
    """
    return sorry("hand proof: md section 5")
