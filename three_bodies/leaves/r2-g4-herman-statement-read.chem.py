"""Scalar steps of the lemma r2-g4-herman-statement-read (see the markdown beside it).

Joins by reading, which no program here checks: the statement of Herman's theorem is that of
Lazzarini-Marco-Sauzin arXiv:1507.02050 sec 3.6, READ from the extracted PDF text; its proof was NOT
read, nor was Herman's own text by this leaf (the sibling leaf r2-g4-herman-second-source read
Asterisque 144, VII.11.3 and the tables of 11.11 A; its findings are quoted here, not re-read).
The truth of the theorem is sorry S below. Hand steps (markdown, sections 4 and 5): H1 the rotation
lemma (f - gamma vanishes somewhere), H2 the Fourier bound for W^{3,2}, H3 no invariant graph under a
constant shift. Textbook facts used and not looked up: Parseval, Cauchy-Schwarz, the
Hermite-Hadamard inequality for a convex function, pi > 3, and (only for the exact LMS constant)
Euler's sum 1 + 2^-6 + 3^-6 + ... = pi^6 / 945. Each theorem below checks one real-number step.
"""

from chemlean import *

# The three (c1, C2) pairs: LMS print the first (Herman 11.11 A.1, phi periodic in r); the second is
# Herman's A.2 (general phi, intersection property); the third is A.4 (no intersection property used).
# Values as read by the sibling leaf r2-g4-herman-second-source, not by this one.
PAIRS = [(14, exact("0.097")), (exact("5.8"), exact("0.081")), (exact("5.04"), exact("0.153"))]


@theorem
def a_constant_shift_has_no_essential_circle_intersection():
    """F(theta, r) = (theta + gamma + r, r + c), c != 0, has phi = c: every i+j >= 1 derivative vanishes.

    So (3.54) holds for every c1 Gamma^2 > 0, yet F maps each horizontal circle r = s to r = s + c, which
    misses it. (3.54) does not control the C^0 size of phi.
    """
    s, c = unknown("s"), unknown("c")
    with given(c != 0):
        return show(s + c != s)


@theorem
def a_constant_shift_has_no_invariant_graph():
    """H3: psi(f(theta)) = psi(theta) + c at a maximum point theta0 of psi, c > 0, exceeds the maximum.

    P = psi(f(theta0)) and M = psi(theta0) = max psi. Invariance would give P = M + c, so P > M, which no
    value of psi can be. (For c < 0 take the minimum.) So the theorem is false without the intersection
    property, however small c is: no C^0 smallness of phi can stand in for that hypothesis.
    """
    P, M, c = unknown("P"), unknown("M"), unknown("c")
    with given(c > 0, P == M + c):
        up = show(P > M)
    with given(c < 0, P == M + c):
        down = show(P < M)
    return up and down


@theorem
def the_derivative_orders_counted_in_the_maximum():
    """Pairs (i, j) with i, j >= 0 and 1 <= i + j <= 4: 2 + 3 + 4 + 5 = 14 of them (orders 1, 2, 3, 4)."""
    return show(2 + 3 + 4 + 5 == 14)


@theorem
def gamma_capital_is_at_most_one_half():
    """(3.53) at q = 1 and p the integer nearest gamma: Gamma <= |gamma - p| <= 1/2."""
    G, d = unknown("G"), unknown("d")
    with given(G > 0, G <= d, d <= exact("1/2")):
        return show(G <= exact("1/2"))


@theorem
def the_rotation_lemma_telescopes():
    """H1 step: if f(x) - x - rho >= e at every point, the n-step average is at least rho + e.

    D = f^n(x) - x is a sum of n terms each >= rho + e, so D >= n (rho + e); then D / n >= rho + e, and the
    limit rho of D / n would satisfy rho >= rho + e, false for e > 0.
    """
    D, n, rho, e = unknown("D"), unknown("n"), unknown("rho"), unknown("e")
    with given(n > 0, e > 0, D >= n * (rho + e)):
        avg = show(D / n >= rho + e)
    with given(e > 0):
        gap = show(rho < rho + e)
    return avg and gap


@theorem
def euler_sum_gives_the_lms_embedding_constant():
    """H2 with Euler's sum: K^2 = 2 (pi^6 / 945) / (2 pi)^6 = 2 / (945 * 64) = 1 / 30240 = 1 / (144 * 210).

    So K = 1 / (12 sqrt 210), the constant LMS print after (3.55). pi^6 cancels; only Euler's value of
    the sum of k^-6 (textbook, not looked up) is used.
    """
    return show(2 * exact("1/945") / 64 == exact("1") / (144 * 210))


@theorem
def the_sum_of_inverse_sixth_powers_is_below_1_018():
    """H2 without Euler: 1 + 2^-6 + (sum over k >= 3 of k^-6) <= 1 + 1/64 + (2/5)^5 / 5 <= 1.018.

    The tail is at most the integral of x^-6 from 5/2 to infinity, which is (2/5)^5 / 5, because x^-6 is
    convex, so k^-6 is at most its mean over [k - 1/2, k + 1/2] (Hermite-Hadamard, textbook).
    """
    tail = exact("2/5") ** 5 / 5
    return show(tail == exact("32/15625")) and show(1 + exact("1/64") + tail <= exact("1.018"))


@theorem
def a_crude_embedding_constant():
    """H2: K^2 = 2 S / (2 pi)^6 with S <= 1.018 and 2 pi >= 6, so K^2 * 46656 <= 2.036 and K <= 0.0067."""
    q, K, S = unknown("q"), unknown("K"), unknown("S")
    with given(q >= 6):
        power = show(q**6 >= 46656)
    with given(K > 0, K**2 * 46656 <= exact("2.036")):
        root = show(K <= exact("0.0067"))
    return power and root and show(exact("0.0067") ** 2 * 46656 > exact("2.036"))


@theorem
def the_invariant_graph_is_inside_the_strip_by_the_stated_constants():
    """H2 + H1: |psi|_C0 <= 2 K |D^3 psi|_L2 <= 2 K C2 c1 Gamma, for each of the three (c1, C2) pairs.

    C2 c1 <= 1.358 for all three. With K <= 0.0067 that is <= 0.0182 Gamma, and delta >= 0.123 Gamma makes
    it <= 0.148 delta < delta. This uses no Herman lemma, only H1 and H2.
    """
    ok = all(show(c1 * C2 <= exact("1.358")) for c1, C2 in PAIRS)
    G, d = unknown("G"), unknown("d")
    with given(G > 0, d > 0, d >= exact("0.123") * G):
        return (
            ok
            and show(2 * exact("0.0067") * exact("1.358") * G <= exact("0.0182") * G)
            and show(exact("0.0182") * G <= exact("0.148") * d)
            and show(exact("0.148") * d < d)
        )


@theorem
def the_lift_integer_is_zero():
    """H1 if 'rotation number gamma' is only mod 1: psi - m vanishes somewhere for an integer m.

    |m| <= K |D^3 psi| + |mean psi| <= (1 + K) |psi|_W32 <= (1 + 0.0067) * 1.358 * Gamma, and Gamma <= 1/2,
    so |m| < 0.684 < 1 and m = 0. The two readings of the rotation number agree.
    """
    G, m = unknown("G"), unknown("m")
    with given(G > 0, G <= exact("1/2"), m <= (1 + exact("0.0067")) * exact("1.358") * G):
        return show(m < exact("0.684"))


@theorem
def the_threshold_for_the_note_gamma():
    """Gamma = 1/4 (the golden-ratio case of leaf h43): c1 Gamma^2 is 7/8 with LMS's 14, 29/80 with A.2's 5.8."""
    return show(14 * exact("1/4") ** 2 == exact("7/8")) and show(exact("5.8") * exact("1/4") ** 2 == exact("29/80"))


@theorem
def herman_theorem_is_true_as_read():
    """Sorry S: the theorem itself. Proof not read (Herman, ch. VII 11.3 and 11.11 A, quoted via LMS)."""
    return sorry(
        "Herman's invariant curve theorem as LMS (3.53)-(3.55) print it; c1 = 14, C2 = 0.097 are Herman's "
        "A.1 entry, which the sibling leaf reads as needing phi periodic in r; proof not read"
    )
