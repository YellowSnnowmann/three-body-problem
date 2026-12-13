"""Leaf c4-t3-s3-l5: heuristic count of rational starts in the KAM region (evidence only).

What the program shows (exact integer and fraction arithmetic, no float):
  1. A toy where X is a Diophantine set of frequencies. Two frequency maps:
       omega = r (rational data gives a rational frequency): no rational start is in X.
       omega = sqrt(r), r = a/b (quadratic data): membership is DECIDED by a finite
       continued-fraction check, and a positive share of rational starts of height <= H is in X.
  2. The finite check is justified (Legendre) and cross-checked by brute force on a small range.
  3. A Liouville lower bound for the Diophantine constant, tested exhaustively on a small range.
  4. The share of rational starts in X matches the Lebesgue-type measure of X (exact enclosure).
  5. Arithmetic of the fat-set construction used in the .md (positive measure, no rational point).
  6. (new) A finite model of "the count is as hard as the decision": from the exact count N_X(H)
     and the dovetail, membership of every start of height <= H is recovered; finite-time counts
     are upper bounds that only fall.
  7. (new) The reference measure of the count is the limit law of the height, not Lebesgue: on
     [1, 4] with height max(a, b) the share of a/b <= 2 is near 2/3, not 1/3.
  8. (new) Toy 3, a wild frequency map: the exact parts of the construction in which rational
     start r_n is in X iff machine n never halts (sqrt 2 in the class, Pell convergents and
     their bounds, disjoint tents that miss sqrt 2, nonzero slopes, small total length).
The 3-body float run (restricted problem) is NOT in this file: it is a float, not a proof. It is
reported in the .md with its script described there.

Joins by reading (no program checks them):
  J-K. Kepler reduction: rational start gives a_i in Q(sqrt(rho_i)), the mean-motion ratio of
       degree <= 8 over Q; it is quadratic or rational when the distances r_i are rational.
       Hand, .md section 4. Not machine checked.
  J-F. Farey / lattice count of fractions in an interval. Textbook, NOT read.
  J-A. Arnold-Fejoz KAM (positive measure of quasi-periodic motion). Named by Herman, NOT read.
  J-H. Herman: X has empty interior. Quoted via S1-l2, NOT read.
  J-S. The secular frequencies of the real problem at a rational start: arithmetic unknown.
  J-P. Portmanteau theorem and equidistribution of rationals of bounded height. Textbook, NOT read.
  J-U. Halting problem undecidable; Toy 3's map is continuous and computable. Hand, .md section 5.
"""

from fractions import Fraction as Frac
from math import gcd, isqrt

from chemlean import *

EPS = Frac(1, 20)


def cf_terms(a, b):
    """Partial quotients of sqrt(a b)/b through the first repeat of the state; also the
    length of the pre-period. a b must not be a perfect square. Exact."""
    D = a * b
    s = isqrt(D)
    P, Q = 0, b
    seen = {}
    terms = []
    k = 0
    while (P, Q) not in seen:
        seen[(P, Q)] = k
        t = (P + s) // Q
        terms.append(t)
        P = t * Q - P
        Q = (D - P * P) // Q
        k += 1
    return terms, seen[(P, Q)]


def violates(p, q, a, b, eps):
    """Exact test of q^2 |q w - p| < eps for w = sqrt(a b)/b."""
    D = a * b
    N = abs(q * q * D - p * p * b * b)
    lhs = q * q * N
    L = lhs * eps.denominator - eps.numerator * b * p * b
    R = eps.numerator * b * q
    return L <= 0 or L * L < R * R * D


def in_sigma(a, b, eps=EPS):
    """True iff no convergent p/q of w = sqrt(a/b) has q^2 |q w - p| < eps. None if a b is a
    square (w rational). Convergents suffice because eps <= 1/2 (Legendre), and the loop ends
    because q^2 |q w - p| > q / (a_next + 2) grows."""
    D = a * b
    if isqrt(D) ** 2 == D:
        return None
    terms, pre = cf_terms(a, b)
    per = terms[pre:]
    bound = (max(terms) + 2) / eps

    def term(k):
        return terms[k] if k < len(terms) else per[(k - pre) % len(per)]

    p0, q0, p1, q1 = 1, 0, term(0), 1
    k = 0
    while True:
        if violates(p1, q1, a, b, eps):
            return False
        if q1 > bound:
            return True
        k += 1
        t = term(k)
        p0, q0, p1, q1 = p1, q1, t * p1 + p0, t * q1 + q0


def pairs(H):
    """Reduced a/b in [1, 4] with a <= H: the starts r = a/b of height <= H, w = sqrt(r) in [1, 2]."""
    return [(a, b) for a in range(1, H + 1) for b in range(1, H + 1) if gcd(a, b) == 1 and b <= a <= 4 * b]


def count(H):
    tot = zs = ins = 0
    for a, b in pairs(H):
        tot += 1
        r = in_sigma(a, b)
        if r is None:
            zs += 1
        elif r:
            ins += 1
    return tot, zs, ins


def brute_in_sigma(a, b, eps, qmax):
    """All q <= qmax, all p in [q, 2q]: no violation of |w - p/q| < eps/q^3."""
    for q in range(1, qmax + 1):
        for p in range(q, 2 * q + 1):
            if violates(p, q, a, b, eps):
                return False
    return True


def bad_measure_enclosure(Q):
    """Weighted measure (density (8/3) w^-3 on [1,2], the law of sqrt(a/b)) of the union of
    intervals |w - p/q| < eps/q^3, q <= Q, exactly; and a tail bound for q > Q."""
    iv = []
    for q in range(1, Q + 1):
        w = EPS / q**3
        for p in range(q, 2 * q + 1):
            if gcd(p, q) == 1:
                iv.append((max(Frac(1), Frac(p, q) - w), min(Frac(2), Frac(p, q) + w)))
    iv.sort()
    out = []
    for lo, hi in iv:
        if out and lo <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))

    def cdf(x):
        return Frac(4, 3) * (1 - 1 / (x * x))

    wm = sum(cdf(h) - cdf(lo) for lo, h in out)
    tail = Frac(8, 3) * 4 * EPS / Q
    return wm, wm + tail


@theorem
def rational_frequency_map_leaves_no_rational_start_in_X():
    """Model 1: w = r rational (r = a/b). The convergent a/b has |w - a/b| = 0 < eps/b^3, so w is
    in no Diophantine class. Exhaustive for height <= 30."""
    for a in range(1, 31):
        for b in range(1, 31):
            if gcd(a, b) == 1:
                if not (Frac(0) < EPS / b**3 and Frac(a, b) - Frac(a, b) == 0):
                    return False
    return True


@theorem
def square_ratio_stratum_is_exactly_the_rational_frequencies():
    """sqrt(a/b) is rational iff a b is a perfect square (for a/b reduced, iff a and b are both
    squares). Exhaustive for height <= 60."""
    for a in range(1, 61):
        for b in range(1, 61):
            if gcd(a, b) == 1:
                both = isqrt(a) ** 2 == a and isqrt(b) ** 2 == b
                if (isqrt(a * b) ** 2 == a * b) != both:
                    return False
    return True


@theorem
def convergent_test_equals_brute_force_on_a_small_range():
    """Legendre reduction (only convergents matter) against all q <= 150, all p. Height <= 12."""
    for a, b in pairs(12):
        r = in_sigma(a, b)
        if r is None:
            continue
        if r != brute_in_sigma(a, b, EPS, 150):
            return False
    return True


@theorem
def liouville_lower_bound_for_the_diophantine_constant():
    """For w = sqrt(a/b), a b not a square, height <= H, and every p/q with |w - p/q| <= 1:
    |w - p/q| >= 1/(3 H^2 q^2). Checked as 3 H^2 q |q sqrt(D) - p b| >= b, exactly, for q <= 40,
    height <= 10, all p with |p/q - w| <= 1 (p in [q - q, 3q])."""
    H = 10
    for a, b in pairs(H):
        D = a * b
        if isqrt(D) ** 2 == D:
            continue
        s = isqrt(D)
        for q in range(1, 41):
            for p in range(0, 3 * q + 1):
                # premise |w - p/q| <= 1, in a sufficient exact form: q (s+1) - b q <= p b <= q s + b q
                if not (q * (s + 1) - b * q <= p * b <= q * s + b * q):
                    continue
                N = abs(q * q * D - p * p * b * b)
                L = 3 * H * H * q * N - p * b * b
                if not (L >= 0 and L * L >= b * b * q * q * D):
                    return False
    return True


@theorem
def share_of_rational_starts_in_X_matches_the_measure_of_X():
    """Exact finite counts at height <= 80: 1476 starts, 12 on the square stratum Z, 1237 of
    the 1464 others in X (eps = 1/20, tau = 3). The measure of X under the law of sqrt(a/b) lies
    in an exact enclosure; the observed share 1237/1464 is within 0.02 of it."""
    tot, zs, ins = count(80)
    if (tot, zs, ins) != (1476, 12, 1237):
        return False
    lo_bad, hi_bad = bad_measure_enclosure(50)
    mu_lo, mu_hi = 1 - hi_bad, 1 - lo_bad
    share = Frac(ins, tot - zs)
    return mu_lo > Frac(81, 100) and mu_hi < Frac(83, 100) and abs(share - mu_hi) < Frac(2, 100)


@theorem
def the_square_stratum_is_thin_in_the_count():
    """Rows (starts, on Z, in X) at heights 20, 40, 80, 160, exact. The share of Z falls like 1/H;
    the share of X among the rest settles near the measure (about 0.83)."""
    rows = [count(H) for H in (20, 40, 80, 160)]
    return rows == [(98, 4, 84), (368, 7, 310), (1476, 12, 1237), (5856, 24, 4857)]


@theorem
def total_length_of_the_cover_is_below_two_eps():
    """Fat-set construction: balls of radius eps 2^-k around the k-th rational have total length
    < 2 eps (sum over k = 1..N, exact for N = 200)."""
    eps = Frac(1, 10)
    return sum(2 * eps * Frac(1, 2**k) for k in range(1, 201)) < 2 * eps


# ---- 6. the count is exactly as hard as the decision (finite model) ----


def recover_from_count(halt, n_in_X):
    """halt[i] is the step at which start i's dovetail halts (None: never, i.e. i in X).
    Knowing only n_in_X, run all searches in rounds until len(halt) - n_in_X have halted.
    The loop ends because the count is exact; it returns the starts that never halt."""
    need = len(halt) - n_in_X
    done = set()
    s = 0
    while len(done) < need:
        s += 1
        done |= {i for i, t in enumerate(halt) if t is not None and t <= s}
    return {i for i in range(len(halt)) if i not in done}


def all_tables(n, steps):
    if n == 0:
        yield ()
        return
    for rest in all_tables(n - 1, steps):
        for t in (None,) + tuple(range(1, steps + 1)):
            yield rest + (t,)


@theorem
def the_exact_count_recovers_membership_of_every_start():
    """All 625 tables of 4 starts with halting steps in {never, 1, 2, 3, 4}: the dovetail plus
    the exact count returns exactly the starts in X."""
    for halt in all_tables(4, 4):
        truth = {i for i, t in enumerate(halt) if t is None}
        if recover_from_count(halt, len(truth)) != truth:
            return False
    return True


@theorem
def finite_time_counts_are_upper_bounds_that_only_fall():
    """N_{X_T} = #{never halts or halts after T}: >= N_X, non-increasing in T, and equal to N_X
    from the last halting step on. A finite-time count never exceeds the truth from below."""
    for halt in all_tables(4, 4):
        nx = sum(t is None for t in halt)
        counts = [sum(t is None or t > T for t in halt) for T in range(0, 6)]
        if any(c < nx for c in counts) or any(counts[k + 1] > counts[k] for k in range(5)):
            return False
        last = max([t for t in halt if t is not None], default=0)
        if counts[last] != nx:
            return False
    return True


# ---- 7. the reference measure is the height law ----


@theorem
def the_count_follows_the_height_law_not_lebesgue():
    """Reduced a/b in [1, 4] with a <= 160 (height max(a, b) = a). The height law has density
    (4/3) r^-2, so it gives [1, 2] mass 2/3; Lebesgue gives 1/3. The exact share is within 0.01
    of 2/3."""
    ps = pairs(160)
    share = Frac(sum(1 for a, b in ps if a <= 2 * b), len(ps))
    return abs(share - Frac(2, 3)) < Frac(1, 100) and abs(share - Frac(1, 3)) > Frac(3, 10)


# ---- 8. Toy 3: a wild frequency map (exact parts) ----


def below_sqrt2(x):
    """x < sqrt 2, exactly, for rational x."""
    return x < 0 or x * x < 2


def pell(k):
    """k-th convergent p/q of sqrt 2: 1/1, 3/2, 7/5, 17/12, ..."""
    p, q = 1, 1
    for _ in range(k):
        p, q = p + 2 * q, p + q
    return p, q


def dist_sqrt2_between(p, q, lo, hi):
    """lo < |sqrt 2 - p/q| < hi, exactly. |sqrt 2 - p/q| = 1 / (q (p + q sqrt 2)) as p^2 - 2 q^2 = +-1,
    so the claim is 1/(hi q) < p + q sqrt 2 < 1/(lo q)."""
    a, b = 1 / (hi * q) - p, 1 / (lo * q) - p  # need a < q sqrt 2 < b
    return (a < 0 or a * a < 2 * q * q) and b > 0 and b * b > 2 * q * q


@theorem
def sqrt2_is_in_the_diophantine_class():
    """The value coded for 'never halts'. Exact, by the convergent check of toy 2."""
    return in_sigma(2, 1) is True


@theorem
def pell_convergents_lie_between_one_third_and_one_half_over_q_squared():
    """For k = 1..40: p^2 - 2 q^2 = +-1, p/q in [1, 2], and 1/(3q^2) < |sqrt 2 - p/q| < 1/(2q^2)."""
    for k in range(1, 41):
        p, q = pell(k)
        if abs(p * p - 2 * q * q) != 1 or not (q <= p <= 2 * q):
            return False
        if not dist_sqrt2_between(p, q, Frac(1, 3 * q * q), Frac(1, 2 * q * q)):
            return False
    return True


def tent_data(n):
    """Start r_n = pell(n), radius rho_n = 1/(10 q_n^2)."""
    p, q = pell(n)
    return Frac(p, q), Frac(1, 10 * q * q)


@theorem
def the_tents_are_disjoint_and_miss_sqrt2():
    """For n = 1..30 the intervals J_n = (r_n - rho_n, r_n + rho_n) are pairwise disjoint and do
    not hold sqrt 2. (Hand proof for all n in the .md, section 5.)"""
    J = [tent_data(n) for n in range(1, 31)]
    for r, rho in J:
        if below_sqrt2(r - rho) != below_sqrt2(r + rho):
            return False
    for i in range(len(J)):
        for j in range(i + 1, len(J)):
            (r1, h1), (r2, h2) = J[i], J[j]
            if abs(r1 - r2) <= h1 + h2:
                return False
    return True


@theorem
def a_halting_value_keeps_the_tent_slopes_nonzero():
    """If machine n halts at step t, v_n = pell(n + t + 1). For n = 1..20, t = 1..12:
    |v_n - r_n| > rho_n, so both slopes 1 +- (v_n - r_n)/rho_n of the tent are nonzero, and
    |v_n - r_n| < 1/q_n^2 (continuity at sqrt 2)."""
    for n in range(1, 21):
        r, rho = tent_data(n)
        _, q = pell(n)
        for t in range(1, 13):
            pv, qv = pell(n + t + 1)
            gap = abs(Frac(pv, qv) - r)
            if not (rho < gap < Frac(1, q * q)) or gap == rho:
                return False
    return True


@theorem
def the_tents_have_small_total_length():
    """sum_n 2 rho_n = sum 1/(5 q_n^2) < 1/10, far below the measure 0.71 of Sigma
    (n <= 40 exact; tail by q_n >= 2^n)."""
    head = sum(2 * tent_data(n)[1] for n in range(1, 41))
    tail = Frac(1, 5) * sum(Frac(1, 4**n) for n in range(41, 200)) + Frac(1, 4**199)
    return head + tail < Frac(1, 10)


def coded_member(halt_time):
    """r_n is in X_toy3 iff v_n in Sigma. v_n = sqrt 2 (in Sigma) if never halts, else a rational
    convergent (never in Sigma, toy 1)."""
    if halt_time is None:
        return in_sigma(2, 1)
    return False


@theorem
def a_coded_start_is_in_X_iff_its_machine_never_halts():
    """Bookkeeping on all tables of 4 machines with halting steps in {never, 1, 2, 3}."""
    for halt in all_tables(4, 3):
        if [coded_member(t) for t in halt] != [t is None for t in halt]:
            return False
    return True


# ---- named sorries: the steps not shown ----


@theorem
def portmanteau_window_for_the_count():
    return sorry("J-P: rationals of height <= H equidistribute to the height law nu; then limsup N_X/N <= nu(closure X) and liminf >= nu(interior X); textbook, not read")


@theorem
def halting_problem_reduces_to_rational_membership_in_toy3():
    return sorry("J-U: the halting problem is undecidable (textbook); toy 3's w is continuous and computable and X_toy3 is closed, nowhere dense, of positive measure (hand, .md section 5)")


@theorem
def an_analytic_frequency_map_can_be_wild():
    return sorry("open: is there a real-analytic computable w for which rational membership in w^-1(Sigma) is undecidable? Toy 3 uses tents, not analytic")



@theorem
def kepler_reduction_of_a_rational_start():
    return sorry("J-K: rational start -> a_i in Q(sqrt(rho_i)), mean-motion ratio algebraic of degree <= 8, quadratic if distances rational; hand, .md section 4")


@theorem
def farey_count_of_fractions_in_an_interval():
    return sorry("J-F: #{reduced a/b in an interval of length rho, b <= H} >= c rho H^2 for H >= C/rho; textbook, not read")


@theorem
def finite_time_survival_set_decreases_to_X():
    return sorry("X_T = {NOHIT_d and size <= R up to time T} decreases to X; closed in the level; Painleve and J-K of S1-l2; not rechecked here")


@theorem
def kam_positive_measure_for_the_planetary_problem():
    return sorry("J-A: Arnold-Fejoz positive measure of bounded quasi-periodic orbits; named by Herman, not read")


@theorem
def herman_empty_interior_of_X():
    return sorry("J-H: X has empty interior (S1-l2, which rests on Herman's theorem); quoted, not read")


@theorem
def arithmetic_of_secular_frequencies_at_a_rational_start():
    return sorry("J-S: no result is known to me on the arithmetic of the secular frequencies at rational data; this is the open core")


@theorem
def a_rational_start_of_the_real_system_lies_in_X_off_Z():
    return sorry("the S3 dichotomy itself: neither proved nor refuted here")
