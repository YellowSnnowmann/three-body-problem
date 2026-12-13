"""Scalar and algebraic steps of h4-k6-herman-constant-type-to-diophantine (see the markdown beside it).

Round-4 escalation. The leaf has three parts. The program checks the first two completely and the
scalar arithmetic of the third; this pass adds an induction over all n for the continued-fraction
core and a sharpening of the threshold.

  Part 1, elementary continued fractions (finite, no limits, no reading):
    CF2/CF3  alpha = (p_n x_{n+1} + p_{n-1})/(q_n x_{n+1} + q_{n-1}), and
             q_n x_{n+1} - p_n = +-1/(q_n x_{n+1} + q_{n-1}); checked at n = 1, 2.
    CF1      determinant p_n q_{n-1} - p_{n-1} q_n = +-1; checked at n = 1, 2.
    CF1+CF5  the determinant identity and the sign/error identity for EVERY n, by induction
             (`the_convergent_recurrence_and_sign_for_every_n`, added this pass).
    CF4      theta_n = a_{n+1} + 1/theta_{n+1}, theta_{n+1} >= 1 give theta_n <= a_{n+1} + 1,
             and a_{n+1} >= 1, theta_{n+1} >= 1 give theta_n > 1.
  Part 2, the dictionary (both directions):
    D1  partial quotients <= A give the Diophantine bound 1/(A + 2).
    D2  a Diophantine bound 1/gamma gives partial quotients <= 1/gamma.
  Part 3a, the golden mean's exact Markoff constant:
    G1  g0 = (3 - s)/2 in (0.3819, 0.382) and > 1/4;
    G2  conjugate sum and product identities;
    G3  the abstract real lower-bound lemma (two branches);
    G4  q = p = 1 attains g0; and the direct Diophantine bound 1/4.
    Q2  the independent q >= 2 route (nearest integer), checked against G3.
    GAIN  using the exact Markoff constant g0 rather than the admissible 1/4 multiplies the
          theorem's threshold C1 gamma^2 by (4 g0)^2 > 2 (added this pass).
  Part 3b, the smallness constant of the finite-smoothness twist theorem:
    the threshold eps0 = C1 gamma^2, where C1 = C1(k+beta), is > 0 and increasing in gamma
    (pure scalar arithmetic), and E1 turns a positive eps0 into a p-free, d-free threshold in p.
  Part 3c, the obstruction at the interface (added this pass):
    the constant shear F_eps(theta, r) = (theta + r + gc, r + eps) is exact area-preserving in the
    h43 normal form with frequency gc, arbitrarily small displacement, a translated graph, and NO
    invariant circle (r_k = r_0 + k eps drifts to infinity). So T's positivity is a genuinely
    dynamical quantity and the parent's intersection-property input is indispensable.

Read statement, not shown (the one named sorry):
  T  Herman, Asterisque 103-104 (1983), ch. IV, Theoreme 5.4 (k >= 4) and 5.6 (k = 3): for alpha
     of constant type with Markoff constant gamma, constants C1, C2 <= 1 depending only on k + beta
     such that ||phi||_{C^{k+beta}} <= C1 gamma^2 on T x [-delta, delta] gives a translated
     C^{k-1+beta} graph. Statement read from the Numdam text (sibling read-russmann-finite-smooth);
     this leaf does not re-read the proof body (5.5, pp. 199-204), which the sibling transcribes and
     which itself rests on Herman's chapter II-III lemmas, Schauder-Tychonoff and the Russmann 1976
     reduction of Scolie 5.3, all named sorries there. The statement is enough for the eps0 note:
     only the positivity of C1 gamma^2 is used. The statement says "translated graph", not
     "invariant graph"; the two differ (see the constant-shear family in the markdown, section 7).

Joins made by hand or by reading that no program checks:
  CFalg  the two convergents and the tail are defined by the elementary continued-fraction algorithm
         x_{n+1} = 1/(x_n - floor(x_n)); the tail identities C3, C4, C5 hold for every n by induction
         over the state (p_n, p_{n-1}, q_n, q_{n-1}, beta_n, beta_{n-1}, (-1)^{n-1}), and
         q_n -> infinity (so an n with q_n <= q < q_{n+1} exists for every q >= 1). The algebraic
         half (CF1 and the sign identity) IS machine-checked for every n this pass; the tail
         (C3) is not, because the prover has no division by an unknown.
  BA     the best-approximation lemma (best approximation of the second kind), proved by hand in the
         markdown from the Z-basis {v_n, v_{n+1}} and the alternating signs.
  Int    p^2 + p q - q^2 is a nonzero integer for every integer p and every integer q >= 1: proved by an
         infinite descent modulo 5 (markdown, section 5), not by "the roots are irrational".
  Inst   the abstract real lemmas are instantiated at g = g0, w = g0 + s, s^2 = 5; and the theorem's
         data (k, beta, gamma, delta) are the h43 values (4, beta, g0, 1).

Not rested on (leads for a future pass): the obtainable, published finite-smoothness KAM theorems
for Hamiltonian systems (Salamon 2004; Koudjinan, JDE 2020; Bounemoura, JEP 2020) and the suspension
from exact symplectic twist maps to time-2 pi maps of periodic one-degree-of-freedom Hamiltonians
(Bounemoura, arXiv:1801.03343, "The case of a twist map"; Schliessauf's thesis, Koeln 2022). Their
applicability to the h43 map at C^5 is NOT verified here.
"""

from chemlean import *

# ---------------------------------------------------------------- elementary continued fractions


@theorem
def the_cf_formula_at_the_second_convergent():
    """(CF-C, n = 1) alpha = (p1 x2 + p0)/(q1 x2 + q0), cross-multiplied. p0 = a0, q0 = 1,
    p1 = a1 a0 + 1, q1 = a1; x1 (x0 - a0) = 1, x2 (x1 - a1) = 1. No limit is used."""
    a0, a1, x0, x1, x2 = (unknown("a0"), unknown("a1"), unknown("x0"), unknown("x1"), unknown("x2"))
    p1 = a1 * a0 + 1
    q1 = a1
    with given(x1 * (x0 - a0) == 1, x2 * (x1 - a1) == 1):
        return show((q1 * x2 + 1) * x0 == p1 * x2 + a0)


@theorem
def the_cf_formula_at_the_third_convergent():
    """(CF-C, n = 2) alpha = (p2 x3 + p1)/(q2 x3 + q1), cross-multiplied."""
    a0, a1, a2, x0, x1, x2, x3 = (
        unknown("a0"),
        unknown("a1"),
        unknown("a2"),
        unknown("x0"),
        unknown("x1"),
        unknown("x2"),
        unknown("x3"),
    )
    p0, q0 = a0, 1
    p1, q1 = a1 * a0 + 1, a1
    p2, q2 = a2 * p1 + p0, a2 * q1 + q0
    with given(x1 * (x0 - a0) == 1, x2 * (x1 - a1) == 1, x3 * (x2 - a2) == 1):
        return show((q2 * x3 + q1) * x0 == p2 * x3 + p1)


@theorem
def the_determinant_identity_at_n_one():
    """(CF1, n = 1) p1 q0 - p0 q1 = +1."""
    a0, a1 = unknown("a0"), unknown("a1")
    return show((a1 * a0 + 1) * 1 - a0 * a1 == 1)


@theorem
def the_determinant_identity_at_n_two():
    """(CF1, n = 2) p2 q1 - p1 q2 = -1."""
    a0, a1, a2 = unknown("a0"), unknown("a1"), unknown("a2")
    p0, q0 = a0, 1
    p1, q1 = a1 * a0 + 1, a1
    p2, q2 = a2 * p1 + p0, a2 * q1 + q0
    return show(p2 * q1 - p1 * q2 == -1)


@theorem
def the_convergent_error_formula_at_n_one():
    """(CF3, n = 1) q1 x0 - p1 = -1/(q1 x2 + q0), cross-multiplied with theta_1 = x2.
    This is the exact, finite form of |beta_1| = 1/(q1 theta_1 + q0); no infinite object."""
    a0, a1, x0, x1, x2 = (unknown("a0"), unknown("a1"), unknown("x0"), unknown("x1"), unknown("x2"))
    p1, q1 = a1 * a0 + 1, a1
    with given(x1 * (x0 - a0) == 1, x2 * (x1 - a1) == 1):
        return show((q1 * x0 - p1) * (q1 * x2 + 1) == -1)


@theorem
def the_convergent_recurrence_and_sign_for_every_n():
    """(CF1 + CF5 for EVERY n, by induction; added this pass.) Carry the convergents
    (p_n, p_{n-1}, q_n, q_{n-1}), the errors beta_k = q_k alpha - p_k for k = n-1, n, and the sign
    m = (-1)^{n-1}, under the recurrence p_{n+1} = a_{n+1} p_n + p_{n-1} (same for q and beta) and
    m_{n+1} = -m_n. Two invariants are kept for every n:
      (i)  m (p_n q_{n-1} - p_{n-1} q_n) = 1, i.e. p_n q_{n-1} - p_{n-1} q_n = (-1)^{n-1}  (CF1);
      (ii) q_{n-1} beta_n - q_n beta_{n-1} = -m = (-1)^n, the cross-multiplied error formula
           beta_n (q_n theta_n + q_{n-1}) = (-1)^n with theta_n = -beta_{n-1}/beta_n  (CF5).
    The old leaf checked these only at n = 1, 2; this shows them for every n. It is polynomial, so
    the prover takes it; the tail theta_n itself is not carried (division by an unknown)."""
    alpha = unknown("alpha")
    a0 = unknown("a0")
    P, Pprev, Q, Qprev, B, Bprev, m = (
        unknown("P"),
        unknown("Pprev"),
        unknown("Q"),
        unknown("Qprev"),
        unknown("B"),
        unknown("Bprev"),
        unknown("m"),
    )
    a = unknown("a")
    return repeats(
        [
            (P, a * P + Pprev),
            (Pprev, P),
            (Q, a * Q + Qprev),
            (Qprev, Q),
            (B, a * B + Bprev),
            (Bprev, B),
            (m, -m),
        ],
        start=[
            (P, a0),
            (Pprev, 1),
            (Q, 1),
            (Qprev, 0),
            (B, alpha - a0),
            (Bprev, -1),
            (m, -1),
        ],
        keeps=[m * (P * Qprev - Pprev * Q) == 1, Qprev * B - Q * Bprev == -m],
        new=[a],
    )


@theorem
def the_tail_is_at_most_the_next_partial_quotient_plus_one():
    """(CF4) theta_n = a_{n+1} + 1/theta_{n+1}, theta_{n+1} >= 1, a_{n+1} <= A give
    theta_n <= A + 1. This is the only place a tail bound is used, and it is a one-step fact."""
    A, a = unknown("A"), unknown("a")
    thnp1 = unknown("thnp1", above=0)
    thn = unknown("thn")
    with given(
        a <= A,
        thnp1 >= 1,
        thn == a + 1 / thnp1,
        example=[A == 3, a == 2, thnp1 == 2, thn == exact("5/2")],
    ):
        return show(thn <= A + 1)


@theorem
def the_tail_is_above_one():
    """(CF4) a_{n+1} >= 1 and theta_{n+1} >= 1 give theta_n > 1."""
    a = unknown("a")
    thnp1 = unknown("thnp1", above=0)
    thn = unknown("thn")
    with given(
        a >= 1, thnp1 >= 1, thn == a + 1 / thnp1, example=[a == 2, thnp1 == 2, thn == exact("5/2")]
    ):
        return show(thn > 1)


# ---------------------------------------------------------------- the dictionary, both directions


@theorem
def the_tail_and_denominator_give_the_diophantine_bound():
    """(D1) With theta_n <= A + 1, q_{n-1} <= q_n and q_n <= q:
    |beta_n| = 1/(q_n theta_n + q_{n-1}) >= 1/((A + 2) q_n) >= 1/((A + 2) q), so
    q^2 |alpha - p/q| = q |q alpha - p| >= 1/(A + 2): the Diophantine condition with gamma = 1/(A+2)."""
    A, th, x, qn, q = unknown("A"), unknown("th"), unknown("x"), unknown("qn"), unknown("q")
    with given(A >= 1, th > 0, th <= A + 1, x >= 0, x <= 1, qn > 0, q >= qn):
        return (
            show(th + x <= A + 2)
            and show(exact(1) / (th + x) >= exact(1) / (A + 2))
            and show(exact(1) / qn >= exact(1) / q)
            and show((exact(1) / qn) / (th + x) >= exact(1) / ((A + 2) * q))
        )


@theorem
def the_diophantine_bound_bounds_the_partial_quotient():
    """(D2) If |q alpha - p| >= gamma/q for all p, q >= 1, then for the convergent p_n/q_n,
    1 = q_{n+1}|beta_n| + q_n|beta_{n+1}| >= gamma (q_{n+1}/q_n + q_n/q_{n+1}) >= gamma q_{n+1}/q_n,
    so q_{n+1}/q_n <= 1/gamma; with a_{n+1} <= q_{n+1}/q_n, a_{n+1} <= 1/gamma: the partial quotients
    are bounded. Scalar core: th <= b - x, x >= 0, a <= th, a > 0 give a <= b, where b = 1/gamma."""
    gam, b, th, x, a = unknown("gam"), unknown("b"), unknown("th"), unknown("x"), unknown("a")
    with given(
        gam > 0,
        b > 0,
        gam * b == 1,
        th > 0,
        x >= 0,
        th + x <= b,
        a > 0,
        a <= th,
        example=[
            gam == 2,
            b == exact("1/2"),
            th == exact("1/4"),
            x == exact("1/8"),
            a == exact("1/8"),
        ],
    ):
        return show(a <= b)


@theorem
def the_dictionary_both_ways():
    """The dictionary as a single statement. D1: bounded partial quotients give the Diophantine
    condition with an explicit constant. D2: the Diophantine condition bounds the partial
    quotients. Together: alpha is of constant type iff the partial quotients are bounded iff the
    Diophantine condition holds for some gamma > 0. Combines D1 and D2 (no new content)."""
    return (
        the_tail_and_denominator_give_the_diophantine_bound()
        and the_diophantine_bound_bounds_the_partial_quotient()
    )


# ---------------------------------------------------------------- the golden mean's exact Markoff constant


@theorem
def the_golden_constant_g0_lies_in_the_stated_interval():
    """(G1) g0 = (3 - s)/2, s = sqrt 5 in (2.23606, 2.23607): g0 > 0, g0 > 1/4, and
    0.3819 < g0 < 0.382."""
    s = unknown("s")
    with given(s > exact("2.23606"), s < exact("2.23607")):
        g0 = (3 - s) / 2
        return (
            show(g0 > 0)
            and show(g0 > exact("1/4"))
            and show(g0 > exact("0.3819"))
            and show(g0 < exact("0.382"))
        )


@theorem
def the_golden_conjugate_identities():
    """(G2) gc = (s - 1)/2, gc' = -(s + 1)/2: gc + gc' = -1, gc - gc' = s, gc gc' = (1 - s^2)/4."""
    s = unknown("s")
    gc = (s - 1) / 2
    gcp = -(s + 1) / 2
    return show(gc + gcp == -1) and show(gc - gcp == s) and show(gc * gcp == (1 - s**2) / 4)


@theorem
def the_golden_product_identity():
    """(G2) (q gc - p)(q gc' - p) = p^2 + p q - q^2 + q^2 (5 - s^2)/4 (a polynomial identity).
    At s^2 = 5 the last term vanishes, so the product is the nonzero integer p^2 + p q - q^2 (join Int)."""
    s, p, q = unknown("s"), unknown("p"), unknown("q")
    gc = (s - 1) / 2
    gcp = -(s + 1) / 2
    return show((q * gc - p) * (q * gcp - p) == p**2 + p * q - q**2 + q**2 * (5 - s**2) / 4)


@theorem
def the_golden_markoff_lower_bound():
    """(G3) Abstract real lemma: from g > 0, w > g, g w <= 1, q >= 1, u > 0, v > 0,
    v <= u + (w - g), u v q^2 >= 1, show q^2 u >= g (branches u >= g and u < g)."""
    g, w, q, u, v = unknown("g"), unknown("w"), unknown("q"), unknown("u"), unknown("v")
    with given(g > 0, q >= 1, u > 0, u >= g):
        big = show(q**2 * u >= g)
    with given(
        g > 0,
        w > g,
        g * w <= 1,
        q >= 1,
        u > 0,
        u < g,
        v > 0,
        v <= u + (w - g),
        u * v * q**2 >= 1,
        example=[g == exact("1/2"), w == 2, q == 4, u == exact("1/4"), v == 1],
    ):
        small = show(v < w) and show(q**2 * u * w > 1) and show(q**2 * u > g)
    return big and small


@theorem
def the_golden_markoff_attains_g0_at_q_one():
    """(G4) At q = p = 1: q^2 |gc - p/q| = 1 - gc = g0. So the infimum is at most g0, and with G3 it is g0."""
    s = unknown("s")
    gc = (s - 1) / 2
    g0 = (3 - s) / 2
    return show(1 - gc == g0)


@theorem
def the_markoff_constant_for_q_at_least_two():
    """(Q2) The independent q >= 2 route, the nearest-integer proof of
    r3-k6-herman-qualitative-suffices sec 2. alpha = (s - 1)/2, alpha' = -(1 + s)/2. For q >= 2 and
    p the nearest integer, e = |q alpha - p| <= 1/2 and v = |q alpha' - p| <= e + q s. The integer
    |p^2 + p q - q^2| = e v is at least 1 (join Int). Then q e >= q/(1/2 + q s) >= 2/(1/2 + 2 s)
    > (3 - s)/2. It agrees with G3/G4, which cover q = 1."""
    s, q, e, v = unknown("s"), unknown("q"), unknown("e"), unknown("v")
    with given(s > exact("2236/1000"), s < exact("2237/1000")):
        small = show(s < exact("25/11"))
    with given(
        s > exact("2236/1000"),
        s < exact("25/11"),
        q >= 2,
        e > 0,
        e <= exact("1/2"),
        v > 0,
        v <= e + q * s,
        e * v >= 1,
        example=[s == exact("9/4"), q == 2, e == exact("1/2"), v == 4],
    ):
        return (
            small
            and show(e * (exact("1/2") + q * s) >= 1)
            and show(q * e * (exact("1/2") + q * s) >= q)
            and show(q * (7 - 3 * s) >= 2 * (7 - 3 * s))
            and show(2 * (7 - 3 * s) > (3 - s) / 2)
            and show(q * e > (3 - s) / 2)
        )


@theorem
def markoff_constant_of_the_golden_number_for_q_equal_one():
    """(Q1) The q = 1 half, from r3-k6-herman-qualitative-suffices sec 2. For q = 1 and integer p:
    p <= 0 gives |alpha - p| >= alpha = (s - 1)/2 > (3 - s)/2; p >= 1 gives |alpha - p| >= 1 - alpha
    = (3 - s)/2. So the q = 1 minimum is (3 - s)/2, attained at p = 1, and no p does better."""
    s = unknown("s")
    with given(s > 2, s < 3):
        alpha = (s - 1) / 2
        return show(alpha > (3 - s) / 2) and show(1 - alpha == (3 - s) / 2) and show((3 - s) / 2 > 0)


@theorem
def the_golden_markoff_constant_is_exactly_g0():
    """gamma(gc) = inf over q >= 1, p of q^2 |gc - p/q| equals g0 = (3 - sqrt 5)/2 for
    gc = (sqrt 5 - 1)/2. Combines G1, G2, G3, G4, and the independent q = 1 / q >= 2 routes Q1, Q2."""
    return (
        the_golden_constant_g0_lies_in_the_stated_interval()
        and the_golden_conjugate_identities()
        and the_golden_product_identity()
        and the_golden_markoff_lower_bound()
        and the_golden_markoff_attains_g0_at_q_one()
        and markoff_constant_of_the_golden_number_for_q_equal_one()
        and the_markoff_constant_for_q_at_least_two()
    )


@theorem
def the_golden_number_is_diophantine_with_constant_a_quarter():
    """Direct: for every p, q >= 1, q |q gamma0 - p| >= 1/4 (since gamma(gamma0) = g0 > 1/4).
    Scalar core: x >= g0 and g0 > 1/4 give x > 1/4. The golden mean meets the theorem's
    Diophantine hypothesis with the exact constant g0, and a fortiori with 1/4."""
    x, g0 = unknown("x"), unknown("g0")
    with given(g0 > exact("1/4"), x >= g0):
        return show(x > exact("1/4"))


@theorem
def the_threshold_gain_from_the_exact_markoff_constant():
    """(GAIN, added this pass.) The theorem's threshold is C1 gamma^2. Using the exact Markoff
    constant gamma = g0 instead of the admissible 1/4 multiplies it by (g0/(1/4))^2 = (4 g0)^2 > 2.
    Scalar: g0 = (3 - s)/2 with s < 9/4 gives 16 g0^2 = 4 (3 - s)^2 > 2. So the exact constant does
    not merely have the right order; it buys a factor above two in the licensed smallness."""
    s = unknown("s")
    with given(s > 2, s < exact("9/4")):
        g0 = (3 - s) / 2
        return show(16 * g0**2 > 2)


# ---------------------------------------------------------------- the smallness constant eps0

# The obstruction at the interface (added this pass): the constant-shear family F_eps(theta, r) =
# (theta + r + gc, r + eps) is an exact area-preserving twist map in the h43 normal form with
# frequency gc, has an arbitrarily small displacement phi = eps, DOES have a translated graph (the
# circle r = c is translated to r = c + eps, which is exactly T's conclusion), and has NO invariant
# circle: its orbits drift r_k = r_0 + k eps. So smallness plus the normal form plus constant type
# never gives invariance; T is consistent, and the parent's intersection-property input (4) is
# indispensable. This is checked below for the drift and the area form.


@theorem
def the_constant_shear_is_area_preserving_and_drifts_vertically():
    """(Obs, added this pass.) F_eps(theta, r) = (theta + r + gc, r + eps): the linear part
    [[1, 1], [0, 1]] has determinant 1 (exact area form), and the vertical coordinate obeys
    r_k = r_0 + k eps, so |r_k| -> infinity for eps != 0: no essential circle is invariant."""
    area = show(1 * 1 - 1 * 0 == 1)
    r0, eps = unknown("r0"), unknown("eps")
    k, r = unknown("k"), unknown("r")
    drift = repeats(
        [(k, k + 1), (r, r + eps)],
        start=[(k, 0), (r, r0)],
        keeps=[r == r0 + k * eps],
    )
    return area and drift


@theorem
def herman_103_104_iv_5_4_translated_curve_theorem():
    """(T, READ, not proved) Herman, Asterisque 103-104 (1983), ch. IV, Theoreme 5.4 (k >= 4) and
    5.6 (k = 3). alpha of constant type with Markoff constant gamma; there are C1, C2 <= 1 depending
    only on k + beta such that if 2 >= delta >= gamma and F(theta, r) = (theta + r + alpha,
    r + phi(theta, r)) on T x [-delta, delta] is C^{k+beta} with ||phi||_{C^{k+beta}} <= C1 gamma^2,
    then F translates a circle C = graph of psi in C^{k-1+beta}, |psi| + |lambda| <= C2 gamma^-1 ||phi||.
    The statement (not the proof) is read; the sibling read-russmann-finite-smooth reads and
    transcribes the proof body (5.5) and lands on Herman's chapter II-III lemmas and Schauder-Tychonoff.
    For the h43 map the first component is already theta + r + gamma0, so phi_1 = 0 and (5.4) applies
    as printed. Note "translates", not "leaves invariant": the two differ (markdown section 7). Only
    the positivity of C1 gamma^2 is used downstream."""
    return sorry(
        "Herman Asterisque 103-104 (1983), ch. IV, Theoreme 5.4 (+ 5.6 for k = 3): "
        "||phi||_{C^{k+beta}} <= C1 gamma^2, C1 = C1(k+beta) <= 1, gives a translated "
        "C^{k-1+beta} graph. Statement read, proof not shown here"
    )


@theorem
def the_smallness_constant_is_positive_and_increasing_in_gamma():
    """Given the theorem's form eps0 = C1 gamma^2 with C1 in (0, 1] and gamma > 0: (i) eps0 > 0;
    (ii) gamma1 >= gamma2 > 0 gives eps0(gamma1) >= eps0(gamma2). Pure scalar arithmetic, proved
    here; it does not itself use the read theorem."""
    C1, g, g1, g2 = unknown("C1"), unknown("g"), unknown("g1"), unknown("g2")
    with given(C1 > 0, C1 <= 1, g > 0, example=[C1 == exact("1/2"), g == 2]):
        pos = show(C1 * g**2 > 0)
    with given(C1 > 0, C1 <= 1, g1 >= g2, g2 > 0, example=[C1 == exact("1/2"), g1 == 2, g2 == 1]):
        incr = show(C1 * g1**2 >= C1 * g2**2)
    return pos and incr


@theorem
def the_note_about_the_smallness_constant():
    """The note the lemma states: eps0 depends only on the listed data, is > 0, and is monotone
    increasing in gamma. Combines the read threshold (eps0 = C1 gamma^2) with the scalar theorem.
    Its positivity and its dependence are the theorem's existence content (a read statement); only
    the scalar consequences are shown here."""
    return (
        herman_103_104_iv_5_4_translated_curve_theorem()
        and the_smallness_constant_is_positive_and_increasing_in_gamma()
    )


@theorem
def a_positive_threshold_survives_the_smallness_constant():
    """(E1) If eps0 > 0 is fixed (arguments free of p and d) and ||phi_p||_{C^5} <= K p for
    0 < p <= 1, put p0 = min(1, eps0/(3K)). Then p0 > 0 and for 0 < p <= p0, 3 ||phi_p||_{C^5} <= eps0,
    so the C^{4+beta} norm (at most three times the C^5 norm) is below the threshold. d-free, p-free."""
    eps, K, p, p0, N, B = (
        unknown("eps"),
        unknown("K"),
        unknown("p"),
        unknown("p0"),
        unknown("N"),
        unknown("B"),
    )
    with given(
        eps > 0, K > 0, p0 > 0, p0 <= 1, 3 * K * p0 <= eps, p > 0, p <= p0, N >= 0, N <= K * p
    ):
        pos = show(p0 > 0) and show(3 * K * p0 <= eps) and show(3 * N <= eps)
    with given(
        eps > 0,
        K > 0,
        p0 > 0,
        3 * K * p0 <= eps,
        p > 0,
        p <= p0,
        N >= 0,
        N <= K * p,
        B >= 0,
        B <= 3 * N,
    ):
        bound = show(B <= eps)
    return pos and bound


# ---------------------------------------------------------------- what the leaf claims


@theorem
def the_lemma_h4_k6_constant_type_to_diophantine():
    """The collecting theorem. PROVED here: the elementary continued-fraction core (CF), including
    the determinant and sign identities for every n by induction; the dictionary both ways (D1, D2);
    the exact golden Markoff constant g0 by two independent routes (G1 to G4, Q1, Q2); the direct
    Diophantine bound (1/4); and the threshold gain (4 g0)^2 > 2. READ, not proved: the
    finite-smoothness twist theorem (T, Herman 103-104 IV.5.4) and hence the smallness note. The
    lemma is proved-conditional, not strictly closed."""
    return (
        the_cf_formula_at_the_second_convergent()
        and the_cf_formula_at_the_third_convergent()
        and the_determinant_identity_at_n_one()
        and the_determinant_identity_at_n_two()
        and the_convergent_error_formula_at_n_one()
        and the_convergent_recurrence_and_sign_for_every_n()
        and the_tail_is_at_most_the_next_partial_quotient_plus_one()
        and the_tail_is_above_one()
        and the_dictionary_both_ways()
        and the_golden_markoff_constant_is_exactly_g0()
        and the_golden_number_is_diophantine_with_constant_a_quarter()
        and the_threshold_gain_from_the_exact_markoff_constant()
        and the_note_about_the_smallness_constant()
        and a_positive_threshold_survives_the_smallness_constant()
        and the_constant_shear_is_area_preserving_and_drifts_vertically()
    )


@main
def report():
    print("cf core (all n), dictionary, golden Markoff constant + gain, shear obstruction proved; T read")
