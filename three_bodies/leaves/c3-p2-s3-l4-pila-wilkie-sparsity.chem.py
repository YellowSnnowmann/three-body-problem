"""Leaf c3-p2-s3-l4-pila-wilkie-sparsity: scalar checks and named sorries.

The hand proofs are in c3-p2-s3-l4-pila-wilkie-sparsity.md. Joins by reading, which no program checks:
  J1. Pila-Wilkie as stated in the introduction of Binyamini-Jones-Schmidt-Thomas (arXiv 2301.09883),
      read for this note. The original Pila-Wilkie paper was not read.
  J2. Sigma is invariant under rotations of the plane (a Newtonian symmetry), by reading.
  J3. The corrected statement AN of leaf c3-p2-s3-l1 (itself conditional on H16 and on BFM, whose
      proof that leaf did not read).
  J4. Restricted analytic functions are definable in R_an; definable sets have finitely many connected
      components (textbook o-minimality, not looked up for this note).
  J5. Theorem O of leaf c3-p2-s3-l3 (no semialgebraic arc along an orbit of a final escape).
  J6. The count of coprime pairs in section 2 of the .md: only its arithmetic is checked here.
No float run is used. Every check below is on unknowns or exact numbers.
"""

from chemlean import *


@theorem
def pythagorean_rotation_is_exact():
    """cos = (a^2 - b^2)/(a^2 + b^2), sin = 2ab/(a^2 + b^2): cos^2 + sin^2 = 1 as a polynomial identity."""
    a, b = unknown("a"), unknown("b")
    return show((a * a - b * b) ** 2 + (2 * a * b) ** 2 == (a * a + b * b) ** 2)


@theorem
def cosine_numerator_is_at_most_the_denominator():
    """0 <= a^2 - b^2 <= a^2 + b^2 for a > b > 0 (the pairs used have b < a)."""
    a, b = unknown("a", above=0), unknown("b", above=0)
    return show(a * a - b * b <= a * a + b * b)


@theorem
def sine_numerator_is_at_most_the_denominator():
    """2ab <= a^2 + b^2. With the cosine bound, each rotated numerator is at most 2 n P."""
    a, b = unknown("a", above=0), unknown("b", above=0)
    return show(2 * a * b <= a * a + b * b)


@theorem
def telescoping_term():
    """1/(n(n-1)) = 1/(n-1) - 1/n, so the sum over n >= 3 is 1/2 and sum 1/p^2 over primes is <= 1/4 + 1/2."""
    n = unknown("n", above=2)
    return show(1 / (n * (n - 1)) == 1 / (n - 1) - 1 / n)


@theorem
def coprime_pairs_below_the_diagonal_are_many():
    """At least L^2/4 coprime ordered pairs in [1, L]^2; one sits on the diagonal; half the rest have
    b < a. For L >= 3: (L^2/4 - 1)/2 >= L^2/16."""
    L = unknown("L", above=0)
    with given(L >= 3):
        return show((L * L / 4 - 1) / 2 >= L * L / 16)


@theorem
def the_unreduced_count_is_linear_in_H():
    """With M = H/(2P), L = floor(sqrt(M/2)) and L^2 >= M/8: L^2/16 >= H/(256 P)."""
    L, H, P = unknown("L", above=0), unknown("H", above=0), unknown("P", above=0)
    with given(L * L >= (H / (2 * P)) / 8):
        return show(L * L / 16 >= H / (256 * P))


@theorem
def a_linear_count_beats_every_power_below_one():
    """For eps < 1 and h = H^(1 - eps) > 1: c H >= c H^eps * h with h unbounded. Scalar core: h^2 > h."""
    h = unknown("h", above=1)
    return show(h * h > h)


@theorem
def scaling_keeps_the_energy_sign():
    """r -> s^2 r, v -> v/s: both energy terms scale by 1/s^2."""
    s = unknown("s", above=0)
    V, R, m = unknown("V", above=0), unknown("R", above=0), unknown("m", above=0)
    return show((V / (s * s)) / 2 - m / (s * s * R) == ((V / 2) - m / R) / (s * s))


@theorem
def inversion_keeps_height():
    """x -> 1/x keeps the height of a rational a/b: the pair (|a|, |b|) is swapped. So Pila-Wilkie on an
    unbounded set reduces to a bounded one; checked here as (a/b) * (b/a) = 1 for a, b != 0."""
    a, b = unknown("a", above=0), unknown("b", above=0)
    return show((a / b) * (b / a) == 1)


@theorem
def pila_wilkie():
    """X in R^n definable in an o-minimal expansion of the real field: #X^tr(Q, H) <= c(X, eps) H^eps."""
    return sorry("PW: Pila-Wilkie 2006, as stated in the BJST introduction (read); the original not read")


@theorem
def sigma_is_an_analytic_graph_in_the_family():
    """Leaf l1: v* is real analytic on D° x (S0', infinity), so Sigma there is one analytic graph."""
    return sorry("L1-AN: the corrected statement of c3-p2-s3-l1, conditional on H16, BFM, its J2 to J4")


@theorem
def restricted_analytic_sets_are_definable():
    """A function analytic on a neighbourhood of a compact box, restricted to it, is definable in R_an;
    images by polynomial maps of definable sets are definable; definable sets have finitely many components."""
    return sorry("OMIN: textbook o-minimality (Denef-van den Dries, van den Dries' book), not looked up here")


@theorem
def reduced_sigma_has_no_transverse_semialgebraic_arc():
    """Leaf l3, part (T): no connected infinite semialgebraic subset of reduced Sigma off the flow direction."""
    return sorry("H-ARC: TRANSVERSE of c3-p2-s3-l3, open; only the orbit direction (Theorem O) is shown there")


@theorem
def sigma_is_definable_up_to_infinity():
    """The function (d, x) -> v*/x, x = S^(-1/2), on D' x (0, x1] is definable in some o-minimal expansion
    of R_an. Expected route: multisummability of the BFM parametrisation in x, uniform in the parameters."""
    return sorry("SUM-DEF: open; Gevrey type of this manifold not shown, summability not shown")


@theorem
def bounded_time_flow_is_restricted_analytic():
    """The flow (t, x) -> phi_t(x), 0 <= t <= T, is analytic and collision free on a neighbourhood of
    [0, T] x closure(box), and lands in the analytic region of Sigma."""
    return sorry("FLOW-T: a hypothesis per box and per T; not checked for any box")


@theorem
def bounded_time_saturation_is_sub_pfaffian():
    """For the effective BJST bound: the time-T saturation of Sigma has explicit Pfaffian format and degree."""
    return sorry("S-PF: open; the Newton flow is not a triangular Pfaffian chain in the initial data")


@main
def show_the_state():
    print("unreduced count >= c H; reduced count <= c(eps) H^eps if L1-AN, H-ARC (box) or SUM-DEF (cone)")
