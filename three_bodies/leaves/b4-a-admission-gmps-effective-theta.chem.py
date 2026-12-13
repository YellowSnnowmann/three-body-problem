"""b4-a-admission-gmps-effective-theta: the program for the .md of the same stem.

Node A (admission), inventory residual ID a-admission-r16 (GMPS regime membership). Serves the
M1 core c2 and the Q/T interfaces. The lemma decides the GMPS regime question: (a) is the
threshold Theta* effective with the joins U (uniform control) and LS (symbol size) discharged, or
(b) is there no effective Theta*? And in either case, does any rational start lie in X?

What this program CHECKS (exact rational arithmetic and exact rational intervals, no floats):

  * the 195 repository starts: planarity rank, the equal-mass pairs, and the conserved GMPS size
    TE of every far-body pair (TE^2 = 2|E| Theta^2/(mu^3 M^2), an exact interval);
  * the sharp arithmetic of the regime test: it depends on the start only through TE, its best
    L0-endpoint is 2 TE, monotonicity in Theta*, and that no start is decided without a value;
  * the scale-invariance of TE (the homogeneity identity);
  * the A1 exclusion: 4 TE^2 < 1653^2 for every planar unequal pair;
  * that a finite chain of bounds has one effective threshold (the reduction of branch (a) to a
    finite computation).

What this program does NOT check. Every step that reads GMPS is a named sorry below. The paper is
Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1. Read for this revision: sections 1, 2.6,
3.1-3.2, 4.1-4.3 (Lemma 4.1, Prop 4.2, Thms 4.3/4.5/4.7, Remark 4.4, Prop 4.6, and the u=0
remark after Thm 4.3), 5.1-5.2 (Thm 5.2, Thm 5.4), 6.1-6.2 (Thm 6.1, Thm 6.3, Props 6.4,6.5,
H1-H2), 7.1-7.5 (domains (81),(112),(115) and the three u=0 remarks), 9.1 (Lemmas 9.1-9.4),
9.2, 10.3, 11 (Lemma 11.1 with (202)-(209), proof of Thm 5.4), 12.1, 12.2, and Appendices B and
C. U is NOT discharged: the graph parameterizations are undefined in a fixed neighbourhood of
u=0 (the far-body pericentre) and no printed estimate bounds the far distance below there. LS is
half-discharged: r_- -> infinity follows from Lemma 11.1 and Prop 6.4, but a finite r_+ needs an
unprinted positive lower bound on h^-_{1,n}. The joins U, LS and the membership frontier are
named sorries. No float is used as proof.
"""

import csv
import sys
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

from chemlean import *

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

import any_start_map  # noqa: E402

DIGITS = 10**30


# --------------------------------------------------------------------------------------------------
# 0. Exact rational intervals (sqrt), and the start data.
# --------------------------------------------------------------------------------------------------


class Box:
    """A closed interval [lo, hi] with exact rational ends."""

    def __init__(self, lo, hi=None):
        self.lo, self.hi = Q(lo), Q(lo if hi is None else hi)
        if self.lo > self.hi:
            raise ValueError("empty interval")

    def __add__(self, o):
        o = o if isinstance(o, Box) else Box(o)
        return Box(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Box) else Box(o)))

    def __rsub__(self, o):
        return Box(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, Box) else Box(o)
        p = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return Box(min(p), max(p))

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = o if isinstance(o, Box) else Box(o)
        if not (o.lo > 0 or o.hi < 0):
            raise ZeroDivisionError("interval holds 0")
        return self * Box(1 / o.hi, 1 / o.lo)


def root_below(x):
    """A rational r >= 0 with r^2 <= x, for rational x >= 0 (checked by squaring)."""
    x = Q(x)
    r = Q(isqrt(x.numerator * DIGITS * DIGITS // x.denominator), DIGITS)
    if not (r >= 0 and r * r <= x):
        raise ArithmeticError("root_below")
    return r


def root_above(x):
    r = root_below(x) + Q(1, DIGITS)
    if not r * r >= Q(x):
        raise ArithmeticError("root_above")
    return r


def root(box):
    """An interval holding sqrt(t) for every t >= 0 in the box."""
    return Box(root_below(max(box.lo, Q(0))), root_above(max(box.hi, Q(0))))


def dot(a, b):
    return sum((x * y for x, y in zip(a, b, strict=True)), Q(0))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def rank(vectors):
    rows, r = [list(v) for v in vectors], 0
    for c in range(3):
        pivot = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c] / rows[r][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def _rows(name):
    with (HERE / "data" / name).open(newline="") as file:
        return {int(r["number"]): r for r in csv.DictReader(file)}


NUMBERS = sorted(_rows("any_start_longer.csv"))
CASES = _rows("b_anypair_cases.csv")


def start(n):
    """Masses, places and velocities in the centre-of-mass frame, padded to three directions."""
    drawn = any_start_map.draw("litmas", n)
    m = [row[0] for row in drawn]
    x = [list(row[1]) + [Q(0)] * (3 - len(row[1])) for row in drawn]
    v = [list(row[2]) + [Q(0)] * (3 - len(row[2])) for row in drawn]
    M = sum(m)
    xc = [sum(m[b] * x[b][c] for b in range(3)) / M for c in range(3)]
    vc = [sum(m[b] * v[b][c] for b in range(3)) / M for c in range(3)]
    x = [[a - b for a, b in zip(p, xc, strict=True)] for p in x]
    v = [[a - b for a, b in zip(p, vc, strict=True)] for p in v]
    return m, x, v


def scalars(n):
    """Exact start facts. For far body k the pair is (i, j); TE^2 = 2 (-E) Theta^2 / (mu^3 M^2) is
    the squared conserved GMPS size of that pair (an interval; Theta is the total angular
    momentum, mu and M the reduced and total mass of the pair)."""
    m, x, v = start(n)
    kinetic = sum((m[b] * dot(v[b], v[b]) for b in range(3)), Q(0)) / 2
    potential = Box(0)
    for a, b in ((0, 1), (0, 2), (1, 2)):
        d = [p - q for p, q in zip(x[a], x[b], strict=True)]
        potential = potential + Box(m[a] * m[b]) / root(Box(dot(d, d)))
    E = kinetic - potential
    L = [sum(m[b] * cross(x[b], v[b])[c] for b in range(3)) for c in range(3)]
    theta2 = dot(L, L)
    pairs = []
    for k in range(3):
        i, j = [b for b in range(3) if b != k]
        M, mu = m[i] + m[j], m[i] * m[j] / (m[i] + m[j])
        pairs.append(dict(k=k, equal=m[i] == m[j], TE2=(-E) * (2 * theta2 / (mu**3 * M**2))))
    return dict(n=n, rank=rank(x + v), pairs=pairs)


TABLE = {n: scalars(n) for n in NUMBERS}
PLANAR = [n for n in NUMBERS if TABLE[n]["rank"] == 2]
SPATIAL = [n for n in NUMBERS if TABLE[n]["rank"] == 3]
EQUAL_ONE = [n for n in NUMBERS if sum(p["equal"] for p in TABLE[n]["pairs"]) == 1]
EQUAL_MORE = [n for n in NUMBERS if sum(p["equal"] for p in TABLE[n]["pairs"]) >= 2]


def unequal_pairs(n):
    return [p for p in TABLE[n]["pairs"] if not p["equal"]]


# A1's constant: 4 TE^2 over every planar unequal pair is below 1653^2.
A1_BOUND = 1653**2
PLANAR_UNEQUAL = [(n, p) for n in PLANAR for p in unequal_pairs(n)]
MAX_4TE2 = max(4 * p["TE2"].hi for _, p in PLANAR_UNEQUAL)
A1_AT = [n for n, p in PLANAR_UNEQUAL if 4 * p["TE2"].hi == MAX_4TE2]

assert len(NUMBERS) == 195
assert len(PLANAR) == 30
assert len(SPATIAL) == 165
assert all(TABLE[n]["rank"] in (2, 3) for n in NUMBERS)
assert len(EQUAL_ONE) == 15
assert EQUAL_MORE == []
assert EQUAL_ONE == [
    317,
    341,
    431,
    497,
    626,
    805,
    829,
    906,
    1146,
    1211,
    1558,
    1664,
    1749,
    1783,
    1917,
]
# A1: the strongest exclusion that holds along the whole orbit without the eccentricity join.
assert MAX_4TE2 < A1_BOUND
assert A1_AT == [726]


# --------------------------------------------------------------------------------------------------
# 1. Proved exact cores: the arithmetic of the effectiveness question.
# --------------------------------------------------------------------------------------------------


@theorem
def the_regime_verdict_depends_on_the_start_only_through_TE():
    """The test L0*TE >= Theta*(L0) reads the start only through its conserved size TE (for fixed
    L0 and masses, since Theta* = Theta*(masses, L0)). Two starts of one system with the same TE
    and the same L0 get the same regime verdict, so the test cannot separate two starts of equal
    TE whose orbits differ (one on X, one not): passing the regime test is not membership in X.
    What is proved here is only the substitution step. The regime test is a function of
    (TE, L0, masses), not of TE alone as the previous docstring said."""
    T1, T2, L0, star = (unknown(name) for name in ("T1", "T2", "L0", "star"))
    with given(T1 == T2, star <= L0 * T1):
        return show(star <= L0 * T2)


@theorem
def the_best_L0_endpoint_is_TE_times_two():
    """Over the energy-level parameter L0 in [1/2, 2], the GMPS size L0*TE is largest at L0 = 2. So
    a start passes the necessary test for some L0 only if Theta*(L0) <= 2 TE at that L0; the
    strongest exclusion is 'Theta* > 2 TE', which is A1 with 2 in place of 1653."""
    L0, TE = (unknown(name) for name in ("L0", "TE"))
    with given(L0 <= 2, TE >= 0):
        return show(L0 * TE <= 2 * TE)


@theorem
def the_worst_L0_endpoint_is_TE_over_two():
    """By the same monotonicity the smallest GMPS size over L0 in [1/2, 2] is TE/2, at L0 = 1/2."""
    L0, TE = (unknown(name) for name in ("L0", "TE"))
    with given(L0 >= 1 / 2, TE >= 0):
        return show(L0 * TE >= TE / 2)


@theorem
def theta_star_above_twice_TE_excludes_every_L0():
    """If Theta* > 2 TE for a pair, then L0*TE < Theta* for every L0 in [1/2, 2]: the start lies
    on no X of the planar GMPS theorem, at any energy level. (Squared form, all ends positive.)"""
    L0, TE2, star = (unknown(name) for name in ("L0", "TE2", "star"))
    with given(L0 >= 1 / 2, L0 <= 2, TE2 >= 0, star > 0, star * star > 4 * TE2):
        return show(star * star > L0 * L0 * TE2)


@theorem
def regime_test_is_monotone_in_theta_star():
    """A start of conserved GMPS size L0*TE passes the necessary test L0*TE >= Theta*(L0) iff
    Theta* <= L0*TE. A larger Theta* can only remove starts; the test is monotone in Theta*."""
    T, a, b = (unknown(name) for name in ("T", "a", "b"))
    with given(a <= b, b <= T):
        return show(a <= T)


@theorem
def regime_test_decides_no_start_without_a_value():
    """For a start of size T the surviving thresholds are exactly (-inf, T]. Since the theorem only
    asserts 'there exists Theta* >> 1', no start is excluded until a numeric Theta* is supplied:
    the answer differs with the (free) choice of Theta*."""
    T, star, small = (unknown(name) for name in ("T", "star", "small"))
    with given(T > 0, small <= T, star > T):
        return show(small <= T) and show(star > T)


@theorem
def conserved_size_is_scale_invariant():
    """The physical scaling x -> lam x, t -> lam^{3/2} t sends E -> E/lam and Theta -> lam^{1/2}
    Theta and fixes the masses. The a5 conserved size TE obeys TE^2 = 2|E| Theta^2/(mu^3 M^2), so
    it is scale-invariant: with s = lam^{1/2}, (E/lam)(s Theta)^2 = E Theta^2. No choice of units
    turns a start that fails the test into one that passes."""
    E, Th, lam, s = (unknown(name) for name in ("E", "Th", "lam", "s"))
    with given(E > 0, lam > 0, s > 0, s * s == lam):
        return show((E / lam) * (s * Th) ** 2 == E * Th**2)


@theorem
def a_spatial_start_lies_on_no_planar_X():
    """GMPS Thm 1.4 is a theorem of the planar problem. A start whose six place-and-velocity
    vectors span three dimensions is not planar, so no orbit through it lies on an X of that
    theorem, for every Theta* and every mass triple."""
    r = unknown(name="r")
    with given(r == 3):
        return show(r != 2)


@theorem
def a_finite_chain_of_bounds_has_one_effective_threshold():
    """The GMPS proof concludes 'Theta >= t_i works' for finitely many thresholds t_1,...,t_n, each
    a constant produced by an earlier estimate. A single Theta* = max_i t_i then works for all of
    them, so effectiveness reduces to the computability of the finite list t_i -- a finite, not an
    infinitary, question. Each t_i is a bound produced by a contraction (sections 7, 9.2, 10), a
    KAM small-divisor estimate (9.1-9.2), a time bound (11), or an integral (Appendices B, C).
    What this program checks is only the max step. The computability of each t_i is NOT shown here;
    see the sorry gmps_bounds_are_suprema_over_explicit_compacta."""
    a, b, T = (unknown(name) for name in ("a", "b", "T"))
    with given(a <= T, b <= T):
        return show(a <= T) and show(b <= T)


# --------------------------------------------------------------------------------------------------
# 2. What is not shown: each remaining read-step or frontier is a named sorry.
# --------------------------------------------------------------------------------------------------


@theorem
def gmps_theorem_1_4_statement():
    """GMPS Thm 1.4 (statement read; proof 6.2, 12.2-12.4 via the general horseshoe Thm 6.1 of
    Wiggins, [Wig90, Thms 2.3.3, 2.3.5]). For m0 != m1, L0 in [1/2, 2], Theta >= Theta*, the
    Poincare map P has an iterate P^M with an invariant set X, homeomorphic to N^Z x T, on which
    P^M is conjugated to the shift. X is given by existence only."""
    return sorry("gmps-theorem-1-4: arXiv:2207.14351 v1, statement read; 6.2/12.2-12.4 unread")


@theorem
def gmps_bounds_are_suprema_over_explicit_compacta():
    """The effectivity reading, and its two gaps. Every unnamed GMPS constant is a bound that the
    paper obtains from a supremum of an explicit expression over an explicit compact set: K of
    Lemma B.1 bounds the integral (278)-(279) over the compact (a, ec, (eta0+alpha), (xi0+beta))
    domain by a sup of explicit functions; C(i,j), C(i,j,k) of Prop 4.2 bound the same way
    (Appendix C, with the explicit integrals N(q,m,n) of (282)); the C~i of Thm 5.4 are
    contraction/section constants; the KAM smallness of Thm 9.3 is Herman's quantitative theorem
    ([Her83],[Her86]). This does NOT close the gap between 'there exists K' (as printed) and 'K is
    computable', for two reasons. (1) A supremum of a computable function over a compactum is
    computable only when the function is effectively uniformly continuous, i.e. has a computable
    modulus; analyticity alone does not give one (the derivative bound sup|f'| on the compactum
    need not be computable, and the GMPS expressions are built from the implicitly defined
    homoclinic parameterization r_h(u), phi_h(u), not from a computable power series). So K and
    C(i,j) are left-computable (approximable from below) but their computability is not
    established by this reading. (2) The chain also imports Herman's KAM smallness (Thm 9.3); the
    paper quotes only 'sigma sufficiently small', and the claim that this smallness is effective
    comes from Herman/[DdlLS00], a source this leaf did not read. So branch (b) ('no effective
    Theta* exists') is NEITHER proved NOR refuted here. The previous revision of this leaf called
    this step a refutation of branch (b); it is not."""
    return sorry("effectivity: sup over explicit compactum, computability not shown")


@theorem
def gmps_uniform_control_U_from_the_isolating_block():
    """Join U / J-G / c5-s2tail-A1. On every orbit of X, for all real t, c1 L0^2 <= |q0-q1| <=
    c2 L0^2 and |Q| >= 2 |q0-q1| (in GMPS scaling c1 L0^2 <= rho_tilde <= c2 L0^2 and
    r_tilde >= 2 kappa rho_tilde / (mu1 m0 m1)). What the paper gives: at the returns and on the
    graph-parametrized invariant manifolds the pair action is near L0 (section 5.1 identity in the
    McGehee chart, x, y = O(a) on the local passage; Lemma 4.1 gives r_tilde = G0^2 r_h(u) with
    r_h = (tau^2+1)/2 >= 1/2). The named failure: the graph parameterizations (80) are NOT defined
    in a neighbourhood of u = 0 (section 7.2 p.34; section 7.5 p.43), and the common real domain
    D_kappa,delta (115) is the bounded interval ((1/6-delta)/tan beta2, (1/3-kappa G0^-3)/tan
    beta1), whose lower endpoint is a positive constant independent of G0. That excluded interval
    is a fixed neighbourhood of the unperturbed pericentre, because r_h is least at u = 0
    (tau = 0, u = (tau + tau^3/3)/2). No estimate in sections 5, 7, 9-12 bounds the perturbed far
    distance below there; the orbit-level sentence after Thm 6.3 bounds it above. So the needed
    uniform lower bound is absent, not merely its constant: the missing statement is
    r_tilde(t) >= c Theta^2 for all orbits and all t (equivalently |h_o| <= C/Theta^2), and the
    weaker r_tilde >= c L0^2 would already give both halves of U. U is OPEN at this step."""
    return sorry("U: open at u=0; graph domains (81),(112),(115) exclude a fixed neighbourhood")


@theorem
def gmps_symbol_size_LS_from_the_strips():
    """Join LS / J-sym / gmps_symbol_size. Increasing r_-, r_+ : N -> (0, inf) with r_-(w) ->
    infinity, bounding the far-body apocentre on the k-th return of a symbol sequence. The symbol
    in N indexes the horizontal rectangles H_n of H1 / Prop 6.4, H_n = {h^-_{1,n} <= p <=
    h^+_{1,n}}, with h^-_{1,n}, h^+_{1,n} -> 0 uniformly as n -> infinity. Lower half, by reading:
    Lemma 11.1 (202)-(209) bounds a local passage by powers of the incoming q0 (q0^{1+Ca} <= p1 <=
    q0^{1-Ca}, and the q, p exponential bounds), and with r_tilde = 2/x^2, x = q+p+O2, x^2 >= 4qp
    the apocentre obeys a two-sided power bound in q0 up to the free choice of rho (C rho < 1/3
    suffices, not the printed 3/5 alone). Since q0 is the strip coordinate p in [h^-_{1,n},
    h^+_{1,n}] and h^+_{1,n} -> 0, r_-(n) -> infinity. This is a hand derivation, not a printed
    theorem. Upper half, open: a finite r_+(n) needs a uniform positive lower bound on h^-_{1,n},
    which Prop 6.4 does not print; a strip meeting {p = 0} = W^s(E_inf) gives r_+ = +infinity."""
    return sorry("LS: lower half from Lemma 11.1+Prop 6.4; finite r_+ needs unprinted h^- bound")


@theorem
def membership_frontier_X_is_not_closed_but_has_no_robust_verifier():
    """The frontier, two exact facts about X as a set, the first corrected.
    (1) cl(X) is closed and co-semi-decidable; X is NOT closed. The alphabet N is infinite (the
        Bernoulli shift has 'infinite symbols'; H1 of section 6.2 has infinitely many rectangles
        H_n), so X ~ N^Z x T is NON-COMPACT. The strips H_n -> {p = 0} = W^s(E_inf) give points of
        X arbitrarily close to {p = 0} in cl(X), which is not in X; hence X is not closed. The
        previous revision called X the maximal invariant set of the isolating block R of Thm
        4.7(2) and hence closed: R is a 2D block for the scattering map, while X is the horseshoe
        set of Thm 6.1, so that identification is wrong. What is closed is cl(X). A start outside
        cl(X) leaves a compact block at a finite computable time, so membership in cl(X) is
        co-semi-decidable; membership in X is not (a point of cl(X) \\ X never leaves).
    (2) X has empty interior and no robust verifier. X ~ N^Z x T is totally disconnected times a
        circle, so it has empty interior in the section: for every start and every eps > 0 there
        is a start within eps with a different itinerary. Hence no open-in-the-section certificate
        exists and no robust (ball/interval) verifier can accept membership. Decidability can only
        come from an exact-arithmetic non-open certificate: the symbol sequence of the start. That
        is J5, the computable conjugacy, open in the sibling leaf."""
    return sorry("frontier: cl(X) closed, X not closed, no robust verifier")


@theorem
def no_rational_start_is_known_to_lie_in_X():
    """No start of the 195 is shown to lie on X, in W^s(X), or outside cl(X) with a non-open
    certificate. The class of repo starts PROVED to lie in X is empty. 165 are excluded
    unconditionally by planarity rank; the 30 planar ones are undecided. No rational start is
    decided either way, and nothing excludes all rational starts."""
    return sorry("rational-membership: no start decided either way; 165 spatial outside by rank")


@theorem
def b4_a_admission_gmps_effective_theta():
    """The lemma, assembled. Proved: the start facts (30 planar / 165 spatial; 15 one-equal-pair);
    the regime test depends on the start only through TE and L0, with endpoints 2 TE and TE/2; it
    is monotone in Theta* and decides no start without a value; TE is scale-invariant; the finite
    chain reduces effectiveness to a finite list; the A1 rank exclusion. Neither branch of the
    effectivity question is settled: branch (a) is reduced to evaluating the finite list (not
    done), and branch (b) is neither proved nor refuted (the effectivity reading is unproved and
    imports an unread source). U is open at the u=0 passage, where the graph domains exclude a
    fixed neighbourhood of the pericentre and no printed estimate bounds the far distance below;
    LS's lower half follows from Lemma 11.1 and Prop 6.4, but a finite r_+ is unprinted. The
    membership frontier (cl(X) closed, X not closed, no robust verifier) and the rational-start
    test are open. The lemma is reduced, not closed."""
    return (
        the_regime_verdict_depends_on_the_start_only_through_TE()
        and the_best_L0_endpoint_is_TE_times_two()
        and the_worst_L0_endpoint_is_TE_over_two()
        and theta_star_above_twice_TE_excludes_every_L0()
        and regime_test_is_monotone_in_theta_star()
        and regime_test_decides_no_start_without_a_value()
        and conserved_size_is_scale_invariant()
        and a_spatial_start_lies_on_no_planar_X()
        and a_finite_chain_of_bounds_has_one_effective_threshold()
        and gmps_theorem_1_4_statement()
        and gmps_bounds_are_suprema_over_explicit_compacta()
        and gmps_uniform_control_U_from_the_isolating_block()
        and gmps_symbol_size_LS_from_the_strips()
        and membership_frontier_X_is_not_closed_but_has_no_robust_verifier()
        and no_rational_start_is_known_to_lie_in_X()
    )


# Prints:
#
#     195 starts: 30 planar, 165 spatial; 15 with one equal pair, 0 with more.
#     planar unequal pairs: 87; max 4 TE^2 = 2732287.7 (start 726) < 2732409: A1 needs no
#     eccentricity join.
#     chemlean: not finished (9 assertions, 16 theorems; resting 7 on sorry, 10 on assumptions)
#
@main
def run():
    print(
        f"{len(NUMBERS)} starts: {len(PLANAR)} planar, {len(SPATIAL)} spatial; "
        f"{len(EQUAL_ONE)} with one equal pair, {len(EQUAL_MORE)} with more."
    )
    print(
        f"planar unequal pairs: {len(PLANAR_UNEQUAL)}; max 4 TE^2 = {float(MAX_4TE2):.1f} "
        f"(start {A1_AT[0]}) < {A1_BOUND}: A1 needs no eccentricity join."
    )
