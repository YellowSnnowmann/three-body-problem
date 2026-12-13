"""Exact sign of the energy, and the separation equivalence for P2 equality.

Lemma b4-t-termination-exact-sign-p2-separation (node T; residual ids
`t-termination-r17`, `-r18`, `-r56`). The markdown of the same name states the
lemma and carries the proof. This program checks the exact arithmetic, the
symbolic algebra (with `unknown`, for every case) and the finite combinatorics,
and records the analytic / arithmetic inputs as named `sorry`s.

A second pass over `b4-t-termination-exact-sign-p2-separation` (same two files).
What changed from the first pass:

  * Part A. The scaling substitution `U = 2^b V` that was the reading join
    `J-stop` of the first pass is gone. The sign test is now stated directly on
    the merged sum `sum_s C_s sqrt(s)`, with the bracket `L_s <= sqrt(s) < U_s`
    as a hypothesis of the enclosure theorem. The composition
    `lo <= V`, `lo > 0`  =>  `V > 0` is one machine-checked theorem. No symbolic
    step of the program is left to reading.
  * Part B2 (`bracketing cannot prove equality`) is now a for-every-case
    statement (`box_around_a_graph_point_has_both_signs`,
    `no_nonempty_box_lies_in_the_graph`), not a grid shadow.
  * Part C. The separation equivalence is stated with its hypothesis (`Delta`
    admits a computable approximation) made explicit, and the hypothesis is
    shown necessary (`the_separation_equivalence_needs_a_computable_value` and
    the two countermodels in the markdown); the first pass named the
    hypothesis only as a `sorry`.

Groups:

  A. Exact sign of the total energy E for rational data, including E = 0:
     squarefree reduction, coefficient merging, and the independence fact.

  B. The enclosure and the sign, for every case:
       - the bracket t <= 2^b sqrt(s) < t + 1 (isqrt correctness on a grid);
       - per term and for four terms in every sign pattern: lo <= V <= hi;
       - the width hi - lo = sum |C_s| (four terms, sign patterns);
       - lo > 0 gives V > 0 and hi < 0 gives V < 0;
       - termination: an interval that never separates forces V = 0.

  C. Part B of the t1 lemma, corrected to B1, B2, B3:
       - B2 (for every case): a box around a graph point holds both signs of
         Delta, so no nonempty open set lies in the graph;
       - B3: equality with an algebraic comparison value is decidable, shown on
         radical sums (merge + coefficient test).

  D. The section equivalence for Z_sec = {Delta = 0}, with its hypothesis:
       - the two directions, each in its algebraic core;
       - the hypothesis (a computable approximation of Delta) is necessary:
         two countermodels, whose finite part is checked here.

No float is used. Every number is an exact rational or a symbolic `unknown`.
Joins by reading are listed in the markdown. Nothing here proves a three-body
dynamical fact; those are the named sorries at the end.
"""

from fractions import Fraction
from math import isqrt

from chemlean import *

# ---------------------------------------------------------------------------
# Helpers: the algorithm of t1-sign-and-equality-verifier, re-written here so
# this leaf does not depend on that file.
# ---------------------------------------------------------------------------


def squarefree_part(n):
    """The squarefree part s of a positive whole number n, where n = s * m * m."""
    s, p = 1, 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2 == 1:
            s *= p
        p += 1
    return s * n


def is_squarefree(n):
    p = 2
    while p * p <= n:
        if n % (p * p) == 0:
            return False
        p += 1
    return True


def split_rational(x):
    """x > 0 rational -> (s, m): x = s * m * m, s a squarefree positive integer, m > 0."""
    n, d = x.numerator, x.denominator
    s = squarefree_part(n * d)
    k = isqrt((n * d) // s)
    assert k * k * s == n * d
    return s, Fraction(k, d)


def merge_terms(terms):
    """terms: (a, x) meaning a * sqrt(x), x a positive rational. Returns {s: coefficient}."""
    out = {}
    for a, x in terms:
        if a == 0 or x == 0:
            continue
        s, m = split_rational(x)
        out[s] = out.get(s, 0) + a * m
    return {s: c for s, c in out.items() if c != 0}


def sign_of_radical_sum(terms):
    """Exact sign of sum a * sqrt(x). Zero by merged coefficients; else enclosures."""
    merged = merge_terms(terms)
    if not merged:
        return 0
    bits = 8
    while True:
        lo = sum(c * isqrt(s << (2 * bits)) for s, c in merged.items() if c > 0) + sum(
            c * (isqrt(s << (2 * bits)) + 1) for s, c in merged.items() if c < 0
        )
        hi = sum(c * (isqrt(s << (2 * bits)) + 1) for s, c in merged.items() if c > 0) + sum(
            c * isqrt(s << (2 * bits)) for s, c in merged.items() if c < 0
        )
        if lo > 0:
            return 1
        if hi < 0:
            return -1
        bits *= 2


def energy_terms(m, pos, vel, G):
    """Total energy E as a list of (a, x): a * sqrt(x), a rational, x positive rational."""
    terms = []
    kin = sum(Fraction(1, 2) * m[i] * sum(c * c for c in vel[i]) for i in range(len(m)))
    terms.append((kin, Fraction(1)))
    for i in range(len(m)):
        for j in range(i + 1, len(m)):
            q = sum((a - b) ** 2 for a, b in zip(pos[i], pos[j], strict=False))
            if q == 0:
                raise ValueError("collision: potential undefined")
            terms.append((-G * m[i] * m[j] / q, q))
    return terms


def energy_sign(m, pos, vel, G):
    return sign_of_radical_sum(energy_terms(m, pos, vel, G))


ONE = [Fraction(1)] * 3
# 3-4-5 triangle: distances 5, 3, 4; potential -(1/5 + 1/3 + 1/4) = -47/60.
P345 = [(Fraction(0), Fraction(0)), (Fraction(3), Fraction(4)), (Fraction(3), Fraction(0))]
# Right isosceles: distances 1, 1, sqrt 2; potential -(2 + sqrt(1/2)).
PISO = [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(0), Fraction(1))]


# ---------------------------------------------------------------------------
# A. Squarefree reduction and coefficient merging (exact, finite check)
# ---------------------------------------------------------------------------


@theorem
def the_reduction_reproduces_every_rational_in_the_grid():
    """For x = n/d, 1 <= n,d <= 40: split gives (s, m), s squarefree, s m^2 = x."""
    ok = True
    for n in range(1, 41):
        for d in range(1, 41):
            x = Fraction(n, d)
            s, m = split_rational(x)
            ok = ok and is_squarefree(s) and s * m * m == x
    return ok


@theorem
def the_squarefree_part_is_squarefree_on_a_grid():
    """squarefree_part(n) has no square factor, for 1 <= n <= 400."""
    return all(is_squarefree(squarefree_part(n)) for n in range(1, 401))


@theorem
def the_merge_collects_equal_square_classes():
    """sqrt 8 - 2 sqrt 2 + sqrt(1/2) - sqrt(2)/2 = 0 by the merge alone."""
    return sign_of_radical_sum([(1, 8), (-2, 2), (1, Fraction(1, 2)), (Fraction(-1, 2), 2)]) == 0


@theorem
def distinct_squarefree_classes_do_not_cancel():
    """The enclosing sign test is exact where the merge leaves a nonzero class."""
    return (
        sign_of_radical_sum([(1, 2), (1, 3), (-1, 5)]) == 1
        and sign_of_radical_sum([(1, 2), (1, 3), (-1, 6)]) == 1
        and sign_of_radical_sum([(-1, 2), (-1, 3)]) == -1
    )


@theorem
def the_energy_has_at_most_four_square_classes():
    """The energy is K sqrt(1) plus three pair terms, so at most four classes; the
    four-term enclosure below therefore covers every three-body energy."""
    many = [(Fraction(1), Fraction(0)), (Fraction(1), Fraction(2)), (Fraction(0), Fraction(1))]
    settings = [
        ([Fraction(1)] * 3, many),
        ([Fraction(1), Fraction(2), Fraction(3)], many),
        (ONE, [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(0)), (Fraction(0), Fraction(0))]),
    ]
    return all(
        len(merge_terms(energy_terms(m, P345, vel, Fraction(1)))) <= 4
        and len(merge_terms(energy_terms(m, PISO, vel, Fraction(3, 2)))) <= 4
        for m, vel in settings
    )


@theorem
def the_exact_zero_energy_state_is_found():
    """3-4-5 triangle, unit masses, G = 30/47: E = 0 exactly; G = 1 gives E < 0."""
    vel = [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(0)), (Fraction(0), Fraction(0))]
    return (
        energy_sign(ONE, P345, vel, Fraction(30, 47)) == 0
        and energy_sign(ONE, P345, vel, Fraction(1)) == -1
    )


@theorem
def the_irrational_potential_is_never_cancelled():
    """On the 1-1-sqrt2 triangle E has a sqrt 2 part, so E != 0 for rational data."""
    ok = True
    for num in range(1, 30):
        vel = [
            (Fraction(num, 7), Fraction(0)),
            (Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(0)),
        ]
        for g in (Fraction(1), Fraction(1, 3), Fraction(5, 2)):
            ok = ok and energy_sign(ONE, PISO, vel, g) != 0
    return ok


@theorem
def the_close_call_sign_is_exact():
    """E = K - (2 + sqrt(2)/2): the exact test separates K = 2.7071 from K = 2.7072."""
    low = [(Fraction(27071, 10000), Fraction(1)), (-2, Fraction(1)), (Fraction(-1, 2), Fraction(2))]
    high = [
        (Fraction(27072, 10000), Fraction(1)),
        (-2, Fraction(1)),
        (Fraction(-1, 2), Fraction(2)),
    ]
    return sign_of_radical_sum(low) == -1 and sign_of_radical_sum(high) == 1


@theorem
def sqrt_independence_for_zero_test():
    """Distinct squarefree integers have Q-independent square roots, so a nonzero merged
    sum is a nonzero real and 'coefficients vanish' is an exact test for zero."""
    return sorry(
        "sqrt_independence_for_zero_test: hand proof in a1-sqrt-independence.md "
        "sections 2 to 5 (sign characters, induction on the primes); the t1 leaf "
        "restates it. Not machine-checked; the algebra around it is checked here."
    )


# ---------------------------------------------------------------------------
# B. The bracket, the enclosure for every case, the sign, and termination
# ---------------------------------------------------------------------------


@theorem
def the_bracket_isqrt_grid_is_exact():
    """t = isqrt(s 4^b) satisfies t^2 <= s 4^b < (t+1)^2 (bracket t <= 2^b sqrt(s) < t+1)."""
    ok = True
    for s in (1, 2, 3, 5, 6, 7, 10, 30, 210):
        for b in (0, 1, 2, 8, 16, 32):
            N = s << (2 * b)
            t = isqrt(N)
            ok = ok and t * t <= N and (t + 1) * (t + 1) > N
    return ok


@theorem
def each_term_between_its_endpoints():
    """For every case: with L = min(C t, C(t+1)), U = max(C t, C(t+1)) and t <= r < t+1,
    L <= C r <= U and U - L = |C|. This is the two endpoint step of the algorithm."""
    C, t, r = unknown("C"), unknown("t"), unknown("r")
    with given(r >= t, r < t + 1):
        lo = min(C * t, C * (t + 1))
        hi = max(C * t, C * (t + 1))
        return show(lo <= C * r) and show(C * r <= hi) and show(hi - lo == abs(C))


@theorem
def four_term_enclosure_for_every_sign_pattern():
    """For every sign pattern of four coefficients C0..C3, with L_k <= r_k < U_k,
    the endpoint sums bracket V = C0 r0 + C1 r1 + C2 r2 + C3 r3: sum L <= V <= sum U.
    The energy has at most four classes (the last theorem), so this covers every case."""
    C0, C1, C2, C3 = tuple(unknown(f"C{i}") for i in range(4))
    t0, t1, t2, t3 = tuple(unknown(f"t{i}") for i in range(4))
    r0, r1, r2, r3 = tuple(unknown(f"r{i}") for i in range(4))
    with given(
        r0 >= t0, r0 < t0 + 1, r1 >= t1, r1 < t1 + 1, r2 >= t2, r2 < t2 + 1, r3 >= t3, r3 < t3 + 1
    ):
        if C0 >= 0:
            lo0, hi0 = C0 * t0, C0 * (t0 + 1)
        else:
            lo0, hi0 = C0 * (t0 + 1), C0 * t0
        if C1 >= 0:
            lo1, hi1 = C1 * t1, C1 * (t1 + 1)
        else:
            lo1, hi1 = C1 * (t1 + 1), C1 * t1
        if C2 >= 0:
            lo2, hi2 = C2 * t2, C2 * (t2 + 1)
        else:
            lo2, hi2 = C2 * (t2 + 1), C2 * t2
        if C3 >= 0:
            lo3, hi3 = C3 * t3, C3 * (t3 + 1)
        else:
            lo3, hi3 = C3 * (t3 + 1), C3 * t3
        V = C0 * r0 + C1 * r1 + C2 * r2 + C3 * r3
        return show(lo0 + lo1 + lo2 + lo3 <= V) and show(hi0 + hi1 + hi2 + hi3 >= V)


@theorem
def four_term_width_is_the_sum_of_the_sizes():
    """For every sign pattern, (U0 - L0) + ... + (U3 - L3) = |C0| + ... + |C3|: the
    enclosure width is a rational that does not move with the precision."""
    C0, C1, C2, C3 = tuple(unknown(f"C{i}") for i in range(4))
    t0, t1, t2, t3 = tuple(unknown(f"t{i}") for i in range(4))
    if C0 >= 0:
        w0, a0 = C0 * (t0 + 1) - C0 * t0, C0
    else:
        w0, a0 = C0 * t0 - C0 * (t0 + 1), -C0
    if C1 >= 0:
        w1, a1 = C1 * (t1 + 1) - C1 * t1, C1
    else:
        w1, a1 = C1 * t1 - C1 * (t1 + 1), -C1
    if C2 >= 0:
        w2, a2 = C2 * (t2 + 1) - C2 * t2, C2
    else:
        w2, a2 = C2 * t2 - C2 * (t2 + 1), -C2
    if C3 >= 0:
        w3, a3 = C3 * (t3 + 1) - C3 * t3, C3
    else:
        w3, a3 = C3 * t3 - C3 * (t3 + 1), -C3
    return (
        show(w0 + w1 + w2 + w3 == a0 + a1 + a2 + a3)
        and show(a0 == abs(C0))
        and show(a1 == abs(C1))
        and show(a2 == abs(C2))
        and show(a3 == abs(C3))
    )


@theorem
def a_positive_lower_enclosure_gives_a_positive_value():
    """lo <= V, lo > 0  =>  V > 0. The whole of the first pass's reading join J-stop was
    this composition; it is checked here for every case."""
    V, lo = unknown("V"), unknown("lo")
    with given(lo <= V, lo > 0):
        return show(V > 0)


@theorem
def a_negative_upper_enclosure_gives_a_negative_value():
    """hi >= V, hi < 0  =>  V < 0."""
    V, hi = unknown("V"), unknown("hi")
    with given(hi >= V, hi < 0):
        return show(V < 0)


_count = unknown("2^b", above=0)


@theorem
def an_enclosure_that_never_separates_forces_zero():
    """If |V| is inside a window of fixed width 2D at every precision 2^-b, then V = 0.
    This is the Archimedean core of the termination of the sign loop."""
    Vabs, D = unknown("Vabs"), unknown("D")
    if Vabs > 0:
        return for_each_n(
            _count,
            Vabs <= 0,
            each=[Vabs * _count <= 2 * D],
            large=[Vabs * _count - 4 * D >= 0],
        )
    return show(Vabs <= 0)


# ---------------------------------------------------------------------------
# C. Part B, corrected to B1, B2, B3
# ---------------------------------------------------------------------------


@theorem
def box_around_a_graph_point_has_both_signs():
    """B2 (for every case). Delta(d, v) = v - v*(d) at fixed data d has a zero at
    v = v*(d) and is strictly increasing in v. So any box around a graph point
    (half-width c > 0 in the speed) holds a state with Delta > 0 and one with Delta < 0.
    Continuity of v* is not used."""
    v0, c = unknown("v0"), unknown("c")
    with given(c > 0):
        return show((v0 + c / 2) - v0 > 0) and show((v0 - c / 2) - v0 < 0)


@theorem
def no_nonempty_box_lies_in_the_graph():
    """B2, the consequence. A state with Delta = u > 0 is not in the graph {Delta = 0}.
    So no box of positive speed-width lies inside the graph: Sigma has empty interior."""
    v0, u = unknown("v0"), unknown("u")
    with given(u > 0):
        return show((v0 + u) - v0 > 0) and show(0 - ((v0 + u) - v0) < 0)


@theorem
def no_uniform_separation_exists_near_sigma():
    """B2, the separation form. For every c > 0 there is a state off Sigma with
    0 < |Delta| < c, so no uniform positive lower bound on |Delta| holds near Sigma.
    A separation proves equality only if it is pointwise, never uniform."""
    c = unknown("c")
    with given(c > 0):
        return show(c / 2 > 0) and show(c / 2 < c)


@theorem
def the_graph_zero_test_is_exact_where_the_value_is_algebraic():
    """B3. When the value u and the comparison g are radical sums, u = g is decided
    exactly: merge u - g and test the coefficients. (t1 Theorem 3 shape.)"""
    # u = 1 + sqrt(2), g = sqrt(2) + 1: equal (merge of the difference is zero).
    u_minus_g_zero = [(1, Fraction(1)), (1, Fraction(2)), (-1, Fraction(2)), (-1, Fraction(1))]
    # u = sqrt(2), g = 3/2: not equal, and the difference has a definite sign.
    u_minus_g_nonzero = [(1, Fraction(2)), (Fraction(-3, 2), Fraction(1))]
    return sign_of_radical_sum(u_minus_g_zero) == 0 and sign_of_radical_sum(u_minus_g_nonzero) == -1


@theorem
def note16_defines_the_critical_speed_geometrically():
    """B1. The inequality u != v* is witnessed in finite time; the critical speed v* is
    the unique outward speed with the outer leg tending to infinity at speed zero."""
    return sorry(
        "note16: H16. v* is defined by the flow (note 16 sections 1 and 2), not by an "
        "algebraic identity; the open TURN / FAST searches halt off Sigma. Quoted, not read."
    )


@theorem
def a_bracket_admits_an_equal_and_a_nonequal_state():
    """B2, the bracket form, for every case. Given a bracket vlo < v* < vhi, the bracket
    holds a state with Delta < 0 (v between vlo and v*), the state Delta = 0 (v = v*),
    and a state with Delta > 0 (v between v* and vhi). So no bracket proves Delta = 0;
    the corrected P2 claim is that the exact-zero test of Part A cannot certify P2, which
    needs a structural (trapping or stable-manifold) proof instead."""
    vlo, vs, vhi = unknown("vlo"), unknown("vs"), unknown("vhi")
    with given(vlo < vs, vs < vhi):
        mid_lo = (vlo + vs) / 2
        mid_hi = (vs + vhi) / 2
        return show(vlo < mid_lo) and show(mid_lo < vs) and show(vs < mid_hi) and show(mid_hi < vhi)


# ---------------------------------------------------------------------------
# D. The section equivalence for Z_sec = {Delta = 0}, and its hypothesis
# ---------------------------------------------------------------------------


@theorem
def a_valid_separation_decides_equality_at_zero():
    """Step B, equality case: if Delta = 0 and |Delta - A| <= phi/3 then |A| < phi/2."""
    A, phi = (unknown(n) for n in ("A", "phi"))
    with given(phi > 0, phi / 3 >= A, phi / 3 >= -A):
        return show(abs(A) < phi / 2)


@theorem
def a_valid_separation_rejects_a_positive_deviation():
    """Step B, Delta >= phi case: |Delta - A| <= phi/3 forces A >= 2 phi/3 > phi/2."""
    A, Delta, phi = (unknown(n) for n in ("A", "Delta", "phi"))
    with given(phi > 0, Delta - phi >= 0, A - Delta <= phi / 3, Delta - A <= phi / 3):
        return show(phi / 3 <= A) and show(A - phi / 2 > 0)


@theorem
def a_valid_separation_rejects_a_negative_deviation():
    """Step B, Delta <= -phi case, by symmetry of the previous case."""
    A, Delta, phi = (unknown(n) for n in ("A", "Delta", "phi"))
    with given(phi > 0, -Delta - phi >= 0, A - Delta <= phi / 3, Delta - A <= phi / 3):
        return show(phi / 3 <= 0 - A) and show(0 - A - phi / 2 > 0)


@theorem
def a_nonzero_value_is_strictly_above_a_close_approximation():
    """Step C, the search halts. If |Delta - A| <= e and e < |Delta|/2 then |A| > e,
    so the loop for the first n with |A_n| > 2^-n stops as soon as 2^-n < |Delta|/2.
    Every case is shown."""
    A, Delta, e = unknown("A"), unknown("Delta"), unknown("e")
    with given(Delta - A <= e, A - Delta <= e, e >= 0, e < abs(Delta) / 2):
        if Delta >= 0:
            return show(abs(A) > e)
        return show(abs(A) > e)


@theorem
def the_approximation_minus_its_error_is_below_the_value():
    """Step C, validity: |Delta - A| <= e gives |A| - e <= |Delta|. So phi(x) = |A_n| - 2^-n
    is a positive rational below |Delta|."""
    A, Delta, e = unknown("A"), unknown("Delta"), unknown("e")
    with given(Delta - A <= e, A - Delta <= e, e >= 0):
        if A >= 0:
            return show(A - e <= abs(Delta))
        return show(0 - A - e <= abs(Delta))


def _finite_section(N):
    """States j = 0..N with Delta_j = j/N - 1/3 on a rational section."""
    return [Fraction(j, N) - Fraction(1, 3) for j in range(N + 1)]


@theorem
def a_separation_reconstructs_the_decision():
    """Step B over a finite model: the test |A| < phi/2 answers 'Delta = 0' exactly."""
    ok = True
    for N in (2, 3, 5, 7, 11):
        for j, delta in enumerate(_finite_section(N)):
            phi = abs(delta) if delta != 0 else Fraction(1)
            A = delta + (phi / 10 if j % 2 == 0 else Fraction(0))
            if abs(delta - A) > phi / 3:
                A = delta
            if (abs(A) < phi / 2) != (delta == 0):
                ok = False
    return ok


@theorem
def a_decision_reconstructs_a_separation():
    """Step C over a finite model: from a decision of Z, the first n with |A_n| > 2^-n
    gives a valid phi."""
    ok = True
    for N in (2, 3, 5, 6, 11):
        for delta in _finite_section(N):
            if delta == 0:
                continue
            n = 0
            while not (abs(delta) > Fraction(1, 2**n)):
                n += 1
                if n > 200:
                    break
            phi = abs(delta) - Fraction(1, 2**n)
            if not (phi > 0 and phi <= abs(delta)):
                ok = False
    return ok


@theorem
def a_complete_certificate_scheme_is_a_separation():
    """Corollary C1 (finite shadow): a sound and complete scheme for Z_sec, on a finite
    universe, is exactly a decision of Z_sec, hence a separation."""
    ok = True
    for n in range(1, 6):
        for mask in range(1 << n):
            Z = frozenset(i for i in range(n) if mask >> i & 1)
            for a in range(1 << n):
                accept = frozenset(i for i in range(n) if a >> i & 1)
                sound = accept <= Z
                complete = accept >= Z
                ok = ok and ((sound and complete) == (accept == Z))
    return ok


@theorem
def a_coarse_separation_is_valid_when_a_positive_value_is_detected():
    """The finite core of the first countermodel. In the model the state 1 has value 0
    (a machine halts) or a value at least 1 (it does not); the coarse phi = 1 is a valid
    separation of the nonzero case, although which case holds is undecidable."""
    d = unknown("d")  # the value at the second state; the model gives d = 0 or d >= 1
    with given(d == 0 or d >= 1):
        if d != 0:
            return show(abs(d) >= 1)
        return show(1 > 0)


@theorem
def delta_is_a_computable_real_on_rational_section_states():
    """The equivalence's hypothesis, made explicit: Delta(x) = v - v*(d) admits a
    computable approximation A(x, n) with |Delta(x) - A(x, n)| <= 2^-n, on rational
    section states (the dovetail for v* of c3-p2-s2-l1 Step A)."""
    return sorry(
        "delta_is_a_computable_real_on_rational_section_states: H16(a+), H16(c), J1, "
        "J3, J5; the dovetail of c3-p2-s2-l1 section 2. Open analytic input."
    )


@theorem
def v_star_has_a_computable_modulus_of_continuity():
    """J6: v* is continuous in d with a computable modulus, so the global version at the
    k-th crossing follows. (H16(f) with a computable constant.)"""
    return sorry(
        "J6: a computable Lipschitz / continuity modulus for d -> v*(d) on K. "
        "Without it the global Z_glob equivalence is open (c3-p2-s2-l1 section 5)."
    )


@theorem
def some_separation_is_valid_on_all_rational_states():
    """The remaining arithmetic core: a computable phi with Delta != 0 => |Delta| >= phi,
    or a genuine arithmetic exclusion of Z_sec. Equivalent to Z_sec decidable."""
    return sorry(
        "valid phi on all rational section states: a Pi_1 statement about every start; "
        "open (CORE-c3-p2; the arithmetic core, no source supplies it)."
    )


# Prints:
#
#     exact sign and separation core checked
@main
def run():
    print("exact sign and separation core checked")
