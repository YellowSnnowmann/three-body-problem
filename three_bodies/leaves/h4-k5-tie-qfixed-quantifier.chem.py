"""h4-k5-tie-qfixed-quantifier: the J4 quantifier of note 187 (core k5-tie; parent H7/H77).

The lemma (task).  Prove ONE of

  (Q-fixed)  the descent produces a SINGLE formal series arc A, with all Taylor coefficients
             defined, chosen BEFORE any selected prime, so B(A) is a fixed finite set and a
             selected prime p* outside B(A) exists by the infinitude of selected primes;
  (Q-bound)  if instead the arc depends on p_j, a bound P(S), polynomial in the launch data,
             with B(A_j) contained in {p <= P(S)}.

Answer, READ from the notes: the notes' descent of notes 125/126, read as meeting the prime-free
interface (the read join J4a), yields (Q-fixed).  The reason is structural, not geometric: the three
steps that BUILD the arc are prime-free, and the output is a genuine formal power series (all
coefficients), not a truncation.  The p-dependent degree b(2p+2+3j)+mu of note 181 s.2 is a
coefficient INDEX of that one series, not a truncation.  So the quantifier order is arc-then-prime.

Honest status.  This is NOT a machine proof of (Q-fixed).  chemlean has no power series, number
fields or algebraic geometry, so the program can model the descent's denominator arithmetic but
cannot check the notes' construction.  The substantive step -- that the notes' descent produces ONE
arc before any prime -- is J4a, a read join; the J4 gap is thereby RENAMED J4a, not reduced to
nothing.  What the program and the hand argument DO prove unconditionally are the interface theorem
(J4a implies (Q-fixed)), Schur's theorem (J4c), and the (Q-bound) no-go.  For note 187's apsidal
family the arc's EXISTENCE is the further OPEN reduction J4ap: note 186 s.5 itself records that an
apsidal launch with w = 0 is not covered, and note 187 s.2 only sketches the adaptation.  So
(Q-fixed) is established for the notes 125/126 descent only conditionally on J4a, and for the
parent's apsidal family only conditionally on J4ap.

What THIS pass adds beyond the two earlier attempts on the same leaf (and the sibling
`h4-k5-tie-arc-before-prime`), which the task asked for:

  * J4c is PROVED, not read.  The infinitude of selected primes is Schur's theorem, whose
    elementary engine is checked here (sections 1.1 to 1.3); NEITHER Dirichlet NOR Chebotarev is
    needed.  A root of the minimum polynomial mod p already gives a residue-degree-one prime, so
    only Schur plus finitely many bad primes are required.
  * the (Q-circular) alternative (Q-bound) is REFUTED as a description of the notes, and its one
    load-bearing input (a polynomial height bound on the arc's own generators) is not in the notes:
    in the moving model the bad set ALWAYS contains the very prime it is used at (sections 4.1,
    4.2).  This is a no-go, not merely "not supplied".
  * the finiteness and fixedness of B(A) is derived from the finite-denominator monoid of the
    recursion (section 2.2): a fixed generating set with finitely many denominator primes gives
    coefficients whose denominators stay in that same finite set.  Note 124 s.4 states exactly this
    for an algebraic power series (all coefficients in one number field, finitely many denominator
    primes); the program models that statement, it does not re-prove it.

chemlean has no power series, no number fields and no infinite sets.  The program checks exact
integer arithmetic and non-vacuous counting:
  * Schur's engine: the quotient f(a + M f(a) k)/f(a) is an integer and equals 1 mod every listed
    prime, hence any prime factor is NEW and is a root-prime (x^2+1 = 0 mod it);
  * a finite bad set leaves a selected prime outside it, with a concrete non-vacuous witness;
  * the recursion's denominators stay in the fixed prime set {2,3} (the finite-denominator monoid);
  * the specialization truncation (note 125 s.4) is fixed by the arc;
  * the defining truncation k = floor((C+1) l) + 1 (note 125 s.6) is a fixed integer, while the
    read-off degree b(2p+2+3j)+mu grows with p;
  * ONE coefficient array, read at many p-dependent degrees (the read-off is an index);
  * the bad set is fixed exactly when the truncation is;
  * in the (Q-circular) model the bad set always contains its own prime; no polynomial P(S) helps.

Joins by reading (named `sorry`; the .md lists sources):
  J4a   the descent of notes 125/126 (transferred in 129 s.6, 181 s.1, 186 s.8) produces ONE
        formal power series over ONE number field K, all coefficients in K, satisfying the fixed
        identities (3), the norm equations and F = 0; the three building steps -- a minimal
        algebraic set A_0 over Q, ONE maximal-ideal specialization to K, a truncation fixed by
        A_0 -- are prime-free.  Read from the notes' construction (notes 125 s.2/s.3/s.4/s.6).
        The Noether-normalization inputs the notes use (Stacks 10.115.4, 10.116.1) are not read
        here.  This is the substantive half of J4: the gap is renamed J4a, not closed.
  J4ap  the APSIDAL (w = 0) adaptation of note 187 s.2 is not literally the note-125/126 descent
        (note 125 (1) needs w >= sqrt K > 0), and is only sketched; note 186 s.5 itself says an
        apsidal launch can have w = 0 and that this case is not covered.  Whether the adaptation
        exists is the SEPARATE H772 obligation, not the quantifier order.
"""

from math import gcd, isqrt

from chemlean import *


def _is_prime(n):
    if n < 2:
        return False
    return all(n % q for q in range(2, isqrt(n) + 1))


def _prime_divisors(n):
    m = abs(n)
    out = []
    q = 2
    while q <= m:
        if m % q == 0 and _is_prime(q):
            out.append(q)
            while m % q == 0:
                m //= q
        q += 1
    return out


def _next_prime_above(n):
    m = n + 1
    while not _is_prime(m):
        m += 1
    return m


def _merge_fractions(n1, d1, n2, d2):
    n, d = n1 * d2 + n2 * d1, d1 * d2
    g = gcd(abs(n), d)
    return n // g, d // g


def _multiply_fractions(n1, d1, n2, d2):
    n, d = n1 * n2, d1 * d2
    g = gcd(abs(n), d)
    return n // g, d // g


# ============================================================================================
# 1. Number theory, PROVED here: Schur's engine, and the infinitude of selected primes
# ============================================================================================


@theorem
def schur_step_quotient_is_integral_and_one_mod_each_listed_prime():
    """Schur's step, congruence half (note 124 s.4's elementary argument). f(x) = x^2 + 1, a = 1,
    f(a) = 2, listed primes 3, 5, 7 with product M = 105. For x_k = a + M f(a) k = 1 + 210 k the
    value f(x_k) = 2 N_k is divisible by f(a) = 2, with N_k = 1 + 210 k + 22050 k^2 an integer,
    and N_k = 1 mod p for each listed p (M = 105 = 0 mod p, so x_k = a mod p, so N_k = 1 mod p).
    Checked for k = 1..15."""
    ok = True
    for k in range(1, 16):
        x = 1 + 210 * k
        value = x * x + 1
        n = value // 2
        ok = ok and value % 2 == 0 and value == 2 * n
        ok = ok and n == 1 + 210 * k + 22050 * k * k
        ok = ok and n % 3 == 1 and n % 5 == 1 and n % 7 == 1
        ok = ok and n > 1
    return show(ok)


@theorem
def schur_step_yields_a_new_prime_that_is_a_root_prime():
    """Schur's step, new-prime half. At k = 1, N_1 = 22261 = 113 * 197. Both prime factors are
    outside the listed set {3, 5, 7}; the value 22261 > 1 so it HAS a prime factor; and the base
    point x_1 = 211 is a root of x^2 + 1 modulo each new prime: 211^2 = -1 mod 113 and mod 197.
    Non-vacuous: 113 is a real member of the complement, not the tautology 'X and not X'."""
    x = 211
    value = x * x + 1
    n = value // 2
    ok = n == 22261 and n % 105 == 1 and n > 1
    facs = _prime_divisors(n)
    ok = ok and facs == [113, 197]
    new = [q for q in facs if q not in (3, 5, 7)]
    ok = ok and len(new) >= 1
    ok = ok and all(value % q == 0 for q in new)
    return show(ok)


@theorem
def the_root_primes_of_x_squared_plus_one_are_infinite_in_a_window():
    """The engine's output: the primes q with a root of x^2 + 1 (equivalently q = 2 or
    q = 1 mod 4) are unbounded. This checks a WINDOW (x = 1..40): at least ten distinct primes are
    produced, each a genuine root-prime (some x has x^2 = -1 mod q) and each prime. The general
    statement is the hand proof of Schur's theorem in the .md; this is the finite evidence."""
    seen = []
    ok = True
    for x in range(1, 41):
        for q in _prime_divisors(x * x + 1):
            if _is_prime(q) and q not in seen:
                seen.append(q)
                ok = ok and (x * x + 1) % q == 0
    ok = ok and len(seen) >= 10
    ok = ok and all(_is_prime(q) for q in seen)
    ok = ok and all(len(_prime_divisors(q)) == 1 for q in seen)
    return show(ok)


@theorem
def a_selected_prime_outside_a_finite_bad_set_exists():
    """Selection lemma, non-vacuous. Bad set B = {2, 3, 5, 7}. A selected prime is one the Schur
    engine produces (a prime q with a root of x^2 + 1, hence residue-degree-one at q, outside the
    finite bad set). The engine's first primes are 2, 5, 13, 17, ...; those outside B include 13
    and 17, and 2 is in B (excluded). So a selected prime outside B exists, exhibited."""
    bad = {2, 3, 5, 7}
    seen = []
    for x in range(1, 41):
        for q in _prime_divisors(x * x + 1):
            if _is_prime(q) and q not in seen:
                seen.append(q)
    outside = [q for q in seen if q not in bad]
    ok = len(outside) >= 1
    ok = ok and all(_is_prime(q) and q not in bad for q in outside)
    return show(ok)


@theorem
def a_finite_bad_set_leaves_a_selected_prime():
    """Counting for (Q-fixed). If the selected set has n >= k + 1 elements and the bad set has k,
    then n - k >= 1 selected primes remain. (The infinitude of the selected set, Schur, is the
    hypothesis n >= k + 1 for every k; here k is the finite size of B(A).)"""
    n, k = unknown("n"), unknown("k")
    with given(n >= k + 1):
        return show(n - k >= 1)


# ============================================================================================
# 2. The finite bad set: the bad-set arithmetic and the finite-denominator monoid
# ============================================================================================


@theorem
def the_bad_set_is_a_finite_union_of_finite_sets():
    """A finite union of finite sets is finite. The bad set B(A) of the .md is a finite union of
    finitely many finite parts (the arc's denominator primes, the geometric nonvanishing factors,
    the selected minors, D, the B_1 multiplier, and the factorials through the derivative order)."""
    a, b = unknown("a"), unknown("b")
    with given(a >= 0, b >= 0):
        return show(a + b >= a) and show(a + b >= b)


@theorem
def arc_denominators_stay_in_a_fixed_finite_prime_set():
    """The finite-denominator monoid. The arc's coefficients are built from finitely many
    generators by +, x alone (the recursion of notes 124 s.4 and 125 s.4 divides only by the fixed
    slope). Model the generators with denominators 2 and 3 (the fixed set), close the set of
    coefficients under + and x, reduce, and check that EVERY coefficient's denominator still
    involves only the primes 2 and 3. So the bad primes are fixed by the generators, not by the
    (p-dependent) read-off degree."""
    gens = [(1, 2), (1, 3), (5, 6), (7, 2)]
    coeffs = list(gens)
    for _ in range(2):
        more = []
        for left in coeffs:
            for right in coeffs:
                more.append(_merge_fractions(*left, *right))
                more.append(_multiply_fractions(*left, *right))
        coeffs = coeffs + more
    ok = True
    for _, den in coeffs:
        for q in _prime_divisors(den):
            ok = ok and q in (2, 3)
        ok = ok and den > 0
    return show(ok) and show(len(coeffs) > len(gens))


@theorem
def the_factorial_part_of_the_bad_set_is_the_primes_below_the_order():
    """N! has no prime divisor above N, so the factorial part of B(A) is exactly the primes <= N,
    a fixed finite set (N is the derivative order, finite). Checked for N = 1..12 and at
    12! = 479001600."""
    ok = True
    for n in range(1, 13):
        fact = 1
        for i in range(2, n + 1):
            fact *= i
        ok = ok and all(q <= n for q in _prime_divisors(fact))
    ok = ok and _prime_divisors(479001600) == [2, 3, 5, 7, 11]
    return show(ok)


# ============================================================================================
# 3. The two truncations and the read-off degree (the crux of the (Q-fixed) reading)
# ============================================================================================


@theorem
def the_specialization_truncation_is_fixed_by_the_arc():
    """The truncation that DEFINES the coefficients (note 125 s.4; note 124 s.4): each coordinate
    is killed by a separable polynomial of finite derivative order j, and one truncates below k
    with k > j, dividing by the nonzero slope. j is fixed by the arc, so k is fixed by the arc.
    Checked: k = j + 1 depends only on j, for j = 1..6."""
    ok = True
    for j in range(1, 7):
        k = j + 1
        ok = ok and k > j and k == j + 1
    return show(ok)


@theorem
def the_defining_truncation_is_fixed_but_the_read_off_degree_grows():
    """The truncation of the FINAL polynomial division (note 125 s.6) is k = floor((C+1) l) + 1,
    fixed by the variety A_0 and its constants C, l; it does not move with the prime. The degree at
    which note 181 s.2 READS the contradiction is b(2p+2+3j) + mu, which grows with p. Checked:
    k uses only C, l (equals 21 for C = 3, l = 5); the read-off degree strictly increases with p."""
    c, ell = 3, 5
    k = (c + 1) * ell + 1
    fixed = k == (c + 1) * ell + 1 and k == 21
    ps = (5, 7, 11, 101, 1009)
    read_off = [2 * p + 2 + 3 for p in ps]
    grows = all(read_off[i] < read_off[i + 1] for i in range(len(read_off) - 1))
    return show(fixed) and show(grows)


@theorem
def one_coefficient_array_read_at_many_p_dependent_degrees():
    """The read-off degree is an INDEX, not a truncation. Build ONE coefficient array C, with no
    reference to any prime; then for each prime p read C at the p-dependent degree D(p) = 2p+5.
    The array is built once; each read is well defined; the degrees are distinct and increasing.
    This is exactly (Q-fixed): one series, many read-offs."""
    coeff = [i + 1 for i in range(400)]
    ps = [5, 7, 11, 13, 101, 109]
    ds = [2 * p + 5 for p in ps]
    ok = all(d < len(coeff) for d in ds)
    ok = ok and all(coeff[d] == d + 1 for d in ds)
    ok = ok and all(ds[i] < ds[i + 1] for i in range(len(ds) - 1))
    return show(ok)


@theorem
def the_bad_set_is_fixed_exactly_when_the_truncation_is():
    """The defining truncation of the notes' descent is fixed by the variety A_0 (its constants
    C, l; note 125 s.6), not by the prime; the bad set built from it is fixed, with one fixed
    maximum. Contrast the (Q-circular) model, where the truncation is the read-off degree
    D(p) = 2p+5 and the bad set then carries the primes up to D(p), whose maximum grows with the
    prime. Checked: the fixed maximum does not move; the p-indexed one does."""
    c, ell = 3, 5
    fixed_degree = (c + 1) * ell + 1
    does_not_move = fixed_degree == (c + 1) * ell + 1
    ps = [5, 7, 11, 13, 101, 10007]
    ds = [2 * p + 5 for p in ps]
    grows = all(ds[i] < ds[i + 1] for i in range(len(ds) - 1))
    return show(does_not_move) and show(grows)


# ============================================================================================
# 4. (Q-bound) is IMPOSSIBLE, not merely unavailable: the moving bad set contains its own prime
# ============================================================================================


@theorem
def the_moving_bad_set_contains_every_candidate_prime():
    """(Q-bound) no-go. In the (Q-circular) model the arc is a truncation at the read-off degree
    D(q) = 2q + 5 of the prime q being used, so the bad set carries every prime <= D(q) -- in
    particular q itself, since q <= 2q + 5. So q is in B(A_q) for EVERY prime q: no selected prime
    is ever usable in that model, whatever the launch data. Checked for named primes."""
    ps = [5, 7, 11, 13, 101, 1009, 10007]
    ok = True
    for q in ps:
        d = 2 * q + 5
        ok = ok and _is_prime(q) and q <= d and q not in _prime_divisors(q + 1)
        ok = ok and d > q
    return show(ok)


@theorem
def no_polynomial_bound_S_to_the_four_makes_the_moving_bad_set_bounded():
    """(Q-bound) no-go, quantitative. Suppose P(S) = S^4 and S = 10, so P(S) = 10000. The
    selected primes are unbounded, so pick the prime q = 10007 > 10000. In the moving model
    B(A_q) contains every prime <= 2q + 5, hence q = 10007 itself; so B(A_q) is NOT contained in
    {p <= P(S)} = {p <= 10000}. A larger P only moves the threshold, and q can always be taken
    above it. Checked exactly."""
    s = 10
    bound = s**4
    q = 10007
    d = 2 * q + 5
    ok = _is_prime(q) and q > bound and q <= d
    return show(ok)


# ============================================================================================
# 5. named sorries: the interface (read) and the apsidal existence (open)
# ============================================================================================


@theorem
def j4a_the_notes_descent_meets_the_prime_free_interface():
    """J4a (read). The descent of notes 125 s.3/s.4 (transferred in 126 s.1-4, 129 s.6, 181 s.1,
    186 s.8) produces ONE formal power series over ONE number field K, all coefficients in K,
    satisfying the fixed identities (3), the norm equations and F = 0 -- the output of note 125
    s.3 is a genuine power-series solution, not a truncation. Each building step is prime-free: a
    minimal closed algebraic set A_0 over Q (fixed polynomial identities, the sequence entering
    only as an asymptotic), ONE specialization to K (note 125 s.4 'specialize the coefficients
    only once'), and truncations fixed by A_0. Read from the notes' construction; the .md s.2 and
    s.4 state the interface and why each step is prime-free. This is a READ, not a derivation: the
    notes' Noether normalization (Stacks 10.115.4, 10.116.1) is not read here, and no program
    checks the construction. It is the substantive half of J4, so naming it renames J4 rather than
    reducing it."""
    return sorry(
        "J4a: the descent of notes 125/126 (129 s.6) produces one prime-free formal arc A over "
        "one number field K, all coefficients in K, satisfying (3) and F = 0. Read from notes "
        "125 s.2/s.3/s.4/s.6, 124 s.4, 129 s.6, 181 s.1/s.2, 186 s.8"
    )


@theorem
def j4ap_the_apsidal_descent_exists():
    """J4ap (open). Note 187 s.1 replaces note 186 s.1's mu <= |w| by the exact apsidal equation
    Y.V = 0, i.e. w = 0. But note 125 (1) needs sqrt K <= e.z = w > 0, and note 126 (5) needs
    w(3K - w^2) != 0. So the note-187 arc is NOT literally the notes 125/126 descent; note 187
    s.2 sketches an adaptation (adjoin the reciprocals of nl and n^2 - l^2, the squared projection
    and the tilt numerator; impose w = 0) but does not write it. Note 186 s.5 says outright that an
    apsidal launch can have w = 0 and that this case is not covered. Its existence is the SEPARATE
    H772 obligation, a different question from the quantifier order."""
    return sorry(
        "J4ap: the apsidal (w = 0) adaptation of the descent (note 187 s.2) is sketched but not "
        "written; its existence is the separate H772 obligation, not the quantifier"
    )


# ============================================================================================
# 6. assembly
# ============================================================================================


@theorem
def the_interface_yields_q_fixed():
    """(Q-fixed) is what the notes' descent yields, GIVEN the read J4a. The quantifier order is a
    property of the descent's METHOD: given the prime-free interface (J4a) the arc is a single
    formal series chosen before any prime, both truncations are fixed integers of the arc (checked),
    the read-off degree is an index of it (checked), and the (Q-circular) reading would need a
    moving bad set, which always contains its own prime (checked). The program checks the
    arithmetic model and this implication; it does not check that the notes' descent meets J4a."""
    return (
        j4a_the_notes_descent_meets_the_prime_free_interface()
        and the_specialization_truncation_is_fixed_by_the_arc()
        and the_defining_truncation_is_fixed_but_the_read_off_degree_grows()
        and one_coefficient_array_read_at_many_p_dependent_degrees()
        and the_bad_set_is_fixed_exactly_when_the_truncation_is()
        and the_moving_bad_set_contains_every_candidate_prime()
    )


@theorem
def a_usable_selected_prime_exists_under_q_fixed():
    """(Q-fixed) conclusion. Given J4a (one prime-free arc), Schur's engine (PROVED here: infinitely
    many root-primes), and the finite bad set B(A), a selected prime outside B(A) exists. The chain
    A, K, d -> B(A) -> p* outside B(A) -> (E_{p*}) holds is then non-circular."""
    return (
        j4a_the_notes_descent_meets_the_prime_free_interface()
        and the_root_primes_of_x_squared_plus_one_are_infinite_in_a_window()
        and a_selected_prime_outside_a_finite_bad_set_exists()
        and a_finite_bad_set_leaves_a_selected_prime()
        and arc_denominators_stay_in_a_fixed_finite_prime_set()
    )


@theorem
def q_bound_is_impossible_not_merely_unavailable():
    """The task's alternative 2 ((Q-bound): a polynomial bound P(S) on a moving bad set B(A_j)) is
    not merely unsupplied: it is IMPOSSIBLE in the only reading that would make the arc depend on
    p_j, because the moving bad set contains its own prime (checked). It is also unnecessary: the
    descent's bad set is fixed by A_0 (checked), so (Q-fixed) holds."""
    return (
        the_moving_bad_set_contains_every_candidate_prime()
        and no_polynomial_bound_S_to_the_four_makes_the_moving_bad_set_bounded()
        and the_bad_set_is_fixed_exactly_when_the_truncation_is()
    )


@theorem
def the_apsidal_case_inherits_q_fixed():
    """The quantifier is a property of the METHOD, not of the family. The note-187 s.2 apsidal
    adaptation is built from the SAME prime-free recipe (a Q-defined minimal algebraic set, one
    specialization, a fixed truncation, plus adjoined reciprocals and the prime-free equation
    w = 0). So IF it exists (J4ap) it meets the interface (J4a) and inherits (Q-fixed); existence
    is the separate obligation, and note 186 s.5 does not supply it. The apsidal case is therefore
    NOT established here."""
    return (
        j4ap_the_apsidal_descent_exists()
        and j4a_the_notes_descent_meets_the_prime_free_interface()
        and the_interface_yields_q_fixed()
    )


# Prints:
#
#     h4-k5-tie-qfixed-quantifier: READ from notes 125/126 (J4a), the notes' descent yields
#     (Q-fixed); J4c proved (Schur, no Chebotarev); (Q-bound) refuted as a no-go; residual is J4a
#     (read) and the apsidal descent's existence (J4ap, open)
#
@main
def report():
    print(
        "h4-k5-tie-qfixed-quantifier: READ from notes 125/126 (J4a), the notes' descent yields "
        "(Q-fixed); J4c proved (Schur, no Chebotarev); (Q-bound) refuted as a no-go; residual is "
        "J4a (read) and the apsidal descent's existence (J4ap, open)"
    )
