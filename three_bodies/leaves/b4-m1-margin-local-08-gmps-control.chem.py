"""b4-m1-margin-local-08-gmps-control: extract or refute (U), (LS), (J-top), (J-WIN/J-LS+) and SEC
from the proofs of Guardia-Martin-Paradela-Seara, arXiv:2207.14351 (GMPS), and run an exact regime
test on the 195 repo starts.

Covers residual ids m1-margin-r10, r11, r14, r15, r16 (node M1 outside H, the GMPS control lemma).

What this file does, and what it does NOT do
--------------------------------------------
It (1) reproduces, with exact rational arithmetic, the necessary-condition regime test of the 195
starts of `any_start_map.py`; (2) mechanizes the exact algebra the extraction rests on (dimension of
eq (8), the energy-level invariant, the scaling of the conserved size, the circle test, the SEC
comparison); (3) records, as named `sorry`s, the dictionary steps whose proof lives in GMPS sections
5, 7, 9-12 and Appendices A-B (read for this leaf) and the one step GMPS do not supply (SEC).

It does NOT prove any dynamical statement about a real orbit. Every dynamical step is a named
`sorry` or a join by reading, listed in the `.md`. The `@theorem`s that return `True` are the exact
arithmetic and the counts.

Read for this leaf: the GMPS paper text via pdftotext (sections 5, 6, 9, 10, 11, 12.1-12.2, 12.4 and
Appendices A-B). The GMPS statements in sections 1, 3, 4 were read earlier (a2, a5). Sources are
marked read/quoted in the `.md`.

Joins by reading (no program checks them); each is a named `sorry`:
  J-level  X lies on one energy level K = -nu/(2 L0^2); the physical energy is E = -mu1 (m0 m1)^2 /
           (2 L0^2).
  J-U      (U): time- and symbol-uniform pair-size, nearest-pair and gap bounds on X; GMPS sec 5, 7,
           9.2, 10-12 give them at fixed Theta with no explicit Theta_*, rho_*, kappa~, M.
  J-LS     (LS): bounded symbols give bounded apocentres, unbounded symbols give R_max -> infinity;
           GMPS sec 6.2 + Prop 6.4 (sec 12.2) give this with no rate (no explicit r_-, r_+).
  J-top    (J-top): h : X -> N^Z x T is a homeomorphism; GMPS Thm 1.4/6.1 (Wig90 Thm 2.3.3, 2.3.5).
  J-WIN    (J-WIN/J-LS+): the horizontal/vertical windows H_n -> {p=0}, V_n -> {tau=0} of Prop 6.4.
  SEC      (SEC): GMPS's section radius r_Sigma exceeds the repo's S1; NOT in GMPS.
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


# ================================================================ 0. exact intervals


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
    """A rational r with r >= 0 and r^2 <= x, for rational x >= 0 (checked by squaring)."""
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
    """An interval holding sqrt(t) for every t >= 0 in the box (sqrt is increasing)."""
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


# ================================================================ 1. the 195 starts, exactly


def _rows(name):
    with (HERE / "data" / name).open(newline="") as file:
        return {int(r["number"]): r for r in csv.DictReader(file)}


LONGER = _rows("any_start_longer.csv")
CASES = _rows("b_anypair_cases.csv")
NUMBERS = sorted(LONGER)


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
    """Exact data of start n: planarity, energy, and for each far body k the conserved size TE^2.

    For far body k the pair is (i, j), with mu = m_i m_j / M, M = m_i + m_j, q = x_j - x_i,
    w = v_j - v_i, eps = |w|^2/2 - M/|q| (Kepler energy per reduced mass), h = q x w,
    Theta = |total angular momentum|, E = energy. Then the conserved size (GMPS level units) is
      TE^2 = 2 |E| Theta^2 / (mu^3 M^2),
    the osculating size is T^2 = Theta^2 (-2 eps)/(mu^2 M^2), the squared eccentricity is
    e^2 = 1 + 2 eps |h|^2 / M^2, and the outer angular momentum size is
    GE^2 = 2 |E| |Lvec - mu h|^2 / (mu^3 M^2).
    """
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
        q = [b - a for a, b in zip(x[i], x[j], strict=True)]
        w = [b - a for a, b in zip(v[i], v[j], strict=True)]
        h = cross(q, w)
        eps = dot(w, w) / 2 - Box(M) / root(Box(dot(q, q)))
        outer = [L[c] - mu * h[c] for c in range(3)]
        p = dict(k=k, equal=m[i] == m[j])
        p["TE2"] = (-E) * (2 * theta2 / (mu**3 * M**2))
        p["GE2"] = (-E) * (2 * dot(outer, outer) / (mu**3 * M**2))
        p["bound"] = True if eps.hi < 0 else (False if eps.lo >= 0 else None)
        if p["bound"]:
            p["T2"] = (-2 * eps) * (theta2 / (mu**2 * M**2))
            p["e2"] = 1 + 2 * eps * (dot(h, h) / M**2)
        pairs.append(p)
    return dict(n=n, rank=rank(x + v), E=E, theta2=theta2, pairs=pairs)


TABLE = {n: scalars(n) for n in NUMBERS}
PLANAR = [n for n in NUMBERS if TABLE[n]["rank"] == 2]


def unequal_pairs(n):
    return [p for p in TABLE[n]["pairs"] if not p["equal"]]


# ================================================================ 2. exact facts about the starts


@theorem
def there_are_195_starts_30_planar_165_spatial():
    """GMPS is planar; spatial starts are outside it for every Theta*."""
    ranks = [TABLE[n]["rank"] for n in NUMBERS]
    return len(NUMBERS) == 195 and ranks.count(2) == 30 and ranks.count(3) == 165


@theorem
def every_start_has_energy_below_zero():
    """Exact: the upper end of the interval for E is negative (no table read)."""
    return all(TABLE[n]["E"].hi < 0 for n in NUMBERS)


EQUAL = [n for n in NUMBERS if any(p["equal"] for p in TABLE[n]["pairs"])]


@theorem
def fifteen_starts_hold_one_equal_pair_and_none_two():
    """Exact on the masses; two equal pairs would force all three masses equal."""
    twice = [n for n in NUMBERS if sum(p["equal"] for p in TABLE[n]["pairs"]) > 1]
    return len(EQUAL) == 15 and twice == []


@theorem
def every_pair_is_decided_bound_or_not():
    """The interval for eps never holds 0 at these digits, over all 585 (start, far body) pairs."""
    return all(p["bound"] is not None for n in NUMBERS for p in TABLE[n]["pairs"])


# ================================================================ 3. exact algebra


@theorem
def the_printed_equation_eight_needs_the_squares():
    """The time scaling is c = mu2 m2^2 (m0+m1)^2 (GMPS sec 3.1). The level invariant needs
    c * nu = mu1 (m0 m1)^2 (a5 J-level, derived by hand). This holds for
    nu = mu1 m0^2 m1^2 / (mu2 m2^2 (m0+m1)^2) (eq (8) with squares), and is off by the factor
    m2 (m0+m1)/(m0 m1) for nu = mu1 m0 m1 / (mu2 m2 (m0+m1)) (eq (8) as printed). So the printed
    (8) is a misprint; nothing rests on it."""
    m0, m1, m2 = unknown("m0", above=0), unknown("m1", above=0), unknown("m2", above=0)
    mu1, mu2 = unknown("mu1", above=0), unknown("mu2", above=0)
    with given(m0 > 0, m1 > 0, m2 > 0, mu1 > 0, mu2 > 0):
        c = mu2 * m2**2 * (m0 + m1) ** 2
        nu_squared = mu1 * m0**2 * m1**2 / (mu2 * m2**2 * (m0 + m1) ** 2)
        nu_printed = mu1 * m0 * m1 / (mu2 * m2 * (m0 + m1))
        level = c * nu_squared == mu1 * (m0 * m1) ** 2
        off = c * nu_printed * (m0 * m1) == c * nu_squared * (m2 * (m0 + m1))
        return level and off


@theorem
def the_conserved_size_is_scale_free():
    """x -> lam x, t -> lam^(3/2) t sends Theta^2 -> lam Theta^2 and E -> E/lam, so
    TE^2 = 2 |E| Theta^2 / (mu^3 M^2) is unchanged. TE is fixed by the start."""
    lam, th2, E, c = (
        unknown("lam", above=0),
        unknown("th2", above=0),
        unknown("E"),
        unknown("c", above=0),
    )
    with given(lam > 0, E < 0, c > 0):
        return show(2 * (-(E / lam)) * (lam * th2) / c == 2 * (-E) * th2 / c)


@theorem
def a_level_start_needs_L0_times_TE_at_least_theta_star():
    """On X, Theta_GMPS = L0 * TE (a5 J-level). So L0*TE >= Theta*(L0) for some L0 in [1/2,2],
    and since L0 <= 2 this forces 4 TE^2 >= Theta*(L0)^2 for that L0."""
    L0, TE2, ts = unknown("L0", above=0), unknown("TE2", above=0), unknown("ts", above=0)
    with given(L0 > 0, L0 <= 2, TE2 >= 0, ts > 0, ts * ts <= L0 * L0 * TE2):
        return show(ts * ts <= 4 * TE2)


@theorem
def one_minus_root_is_at_least_half_the_square():
    """s = 1 - sqrt(1 - u) >= u/2 for 0 <= u < 1 (u = e^2)."""
    u, r = unknown("u"), unknown("r")
    with given(u >= 0, u < 1, r >= 0, r * r == 1 - u):
        return show(1 - r >= u / 2)


@theorem
def the_circle_test_in_level_units():
    """With kappa = L0 / L_E the action scale, |eta|^2 = kappa L_osc s and Theta_G = kappa Theta,
    so |eta|^2 Theta_G^3 = L0^4 s TE^4 / T. For L0 >= 1/2 this is >= s TE^4 / (16 T). If that
    exceeds rho^2, no L0 in [1/2,2] passes the pair-size test of the GMPS domain."""
    L0, s, A, rho = (
        unknown("L0", above=0),
        unknown("s", above=0),
        unknown("A", above=0),
        unknown("rho", above=0),
    )
    with given(L0 >= 1 / 2, L0 <= 2, s >= 0, A >= 0, s * A / 16 > rho**2):
        return show(L0**4 * s * A > rho**2)


@theorem
def SEC_is_exactly_a_small_enough_section_parameter():
    """SEC comparison (GMPS sec 5.1 + repo spin lemma, a2 sec 4). The GMPS section sits at
    r_Sigma = 2 Kstar/a^2 with Kstar = K0^(2/3) > 0, K0 = L0^3/(4 nu), and a the free section
    parameter. SEC is r_Sigma >= S1, i.e. a^2 <= 2 Kstar/S1. The repo's spin lemma only bounds S1
    from below (kappa S1 >= 4 Theta^2, kappa = mu2^2 M), so it decides SEC neither way: a smaller a
    always pushes r_Sigma out, and GMPS fix a without comparing it with S1. Algebra only."""
    Kstar, a, S1 = unknown("Kstar", above=0), unknown("a", above=0), unknown("S1", above=0)
    r_sigma = 2 * Kstar / a**2
    with given(Kstar > 0, a > 0, S1 > 0, a**2 * S1 <= 2 * Kstar):
        return show(r_sigma >= S1)


# ================================================================ 4. the dictionary steps (joins)


@theorem
def gmps_level_and_energy_dictionary():
    return sorry(
        "GMPS sec 3.1, 4.1 (read): X lies on the level K = -nu/(2 L0^2) with Theta = G + Gamma "
        "fixed; the physical energy is E = -mu1 (m0 m1)^2/(2 L0^2) with c nu = mu1 (m0 m1)^2"
    )


@theorem
def U_uniform_pair_size_nearest_pair_and_gap_bounds():
    return sorry(
        "(U) time- and symbol-uniform control on X: |q0-q1| in [c1 L0^2, c2 L0^2] and "
        "|Q| >= 2|q0-q1| for all t. GMPS: L = L0 + (x^2-y^2)/(2 nu) + O2 (sec 5.1), pair size "
        "from the Kepler formula (11), nearest pair from the triangle inequality; sections 5, 7, "
        "9.2, 10-12 give them at fixed Theta. No effective Theta_*, rho_*, kappa~, M is printed. "
        "read, not coded"
    )


@theorem
def LS_symbol_rate_and_windows():
    return sorry(
        "(LS) bounded symbols give bounded apocentres, unbounded symbols give R_max -> infinity. "
        "GMPS sec 6.2 (paragraph after Prop 6.5) states it qualitatively; Prop 6.4 / Lemma 12.2 "
        "(sec 12.2) prove h_{1,n} -> 0 and v_n -> 0 with O(delta), O(kappa~) bounds that do NOT "
        "depend on n. No explicit r_-(omega), r_+(omega) is given. read, not coded"
    )


@theorem
def J_top_homeomorphism_and_window_topology():
    return sorry(
        "(J-top) h : X -> N^Z x T is a homeomorphism and P^M|X is topologically conjugate to the "
        "shift. GMPS Thm 1.4 and Thm 6.1 (read), which is Wig90 Thm 2.3.3 and 2.3.5; the topology "
        "is the one generated by J_j = {s : s_k = s*_k, |k| < j} (GMPS sec 6.2). Quote, not "
        "proved in GMPS"
    )


@theorem
def J_WIN_horizontal_and_vertical_windows():
    return sorry(
        "(J-WIN/J-LS+) the window structure: horizontal rectangles H_n with H_n -> {p = 0} and "
        "vertical V_n with V_n -> {tau = 0}, F(V_n) = H_n homeomorphically, lipschitz constants "
        "Lip h_n = O(delta)+O(kappa~), Lip v_n = O(1) (Prop 6.4, sec 12.2). read, not coded"
    )


@theorem
def SEC_or_the_corrected_dictionary_c_prime():
    return sorry(
        "(SEC) the section radius r_Sigma of GMPS can be taken beyond the repo's S1. NOT in GMPS: "
        "sec 5.1 fixes r_Sigma = 2 K0^(2/3)/a^2 (1+O(a)) with a free but fixed, and no leaf read a "
        "comparison with S1. Without SEC use (c') of a2: unbounded-symbol orbits keep infinitely "
        "many same-pair trips beyond S1 with liminf u_n = 0"
    )


@theorem
def effective_thresholds_are_not_printed():
    return sorry(
        "effective Theta*, rho*, kappa~0, M and every hidden constant. GMPS print none: Prop 4.2 "
        "and Thm 4.3, 4.5 say 'there exists Theta* >> 1'; Thm 4.7 'take Theta >> 1 large enough'; "
        "Thm 5.2 'for any N >= 1, there exists a neighborhood'; Thm 5.4 'there exists rho in "
        "(0,1) and C > 0'; Lemma 9.1 'for Theta large enough'; block size kappa~ << 1 and M in "
        "[1/(4 b1 kappa~), 1/(2 b1 kappa~)]; Appendix B constant K with zeta0 G0^(3/2) << 1. "
        "read, not coded"
    )


# ================================================================ 5. the exact regime test


A1 = Q(1653)
A2 = Q(777, 100)


@theorem
def theorem_A1_by_conserved_size_only():
    """If Theta*(L0) > 1653 for every L0 in [1/2, 2], then no planar start of the 195 lies on an
    orbit of X, for any of its unequal pairs. Needs only J-level and the conserved size:
    4 TE^2 < 1653^2 for every planar start and unequal pair (largest: start 726, k = 0, TE about
    826.5). TE is conserved, so this holds at every point of the orbit. Spatial starts are outside
    GMPS by rank."""
    small = all(4 * p["TE2"].hi < A1 * A1 for n in PLANAR for p in unequal_pairs(n))
    return (
        small
        and a_level_start_needs_L0_times_TE_at_least_theta_star()
        and gmps_level_and_energy_dictionary()
    )


def excluded_by_circle(p):
    """Lower end of s TE^4 / (16 T) > 1, with s = 1 - sqrt(1 - e^2) enclosed exactly."""
    s = 1 - root(1 - p["e2"])
    T = root(p["T2"])
    value = s * p["TE2"] * p["TE2"] / (16 * T)
    return value.lo > 1


def candidates(numbers):
    return [
        (n, p)
        for n in numbers
        for p in unequal_pairs(n)
        if p["bound"] and not excluded_by_circle(p)
    ]


CAND = candidates(PLANAR)


@theorem
def theorem_A2_with_the_circle_test():
    """If Theta*(L0) > 7.77 for every L0 and rho* <= 1, then no planar start lies on an orbit of X.
    Adds J-ecc: a pair unbound at the start, or with s TE^4 / (16 T) > 1, is never the pair of X.
    The largest TE of a pair that passes is start 341, k = 1 (TE about 3.88, a late start)."""
    small = all(4 * p["TE2"].hi < A2 * A2 for n, p in CAND)
    return (
        small
        and the_circle_test_in_level_units()
        and one_minus_root_is_at_least_half_the_square()
        and theorem_A1_by_conserved_size_only()
    )


@theorem
def the_regime_test_decides_no_start_below_theta_star_777():
    """The test only bites above a threshold. Start 341 (k = 1) has 2 TE = 7.76 and passes the
    other tests, so it is not excluded for Theta* in (7.48, 7.76]; the earlier 'none for
    Theta* > 7.48' was false. Monotonicity: a larger Theta* only removes starts (a5)."""
    a, b, th = unknown("a"), unknown("b"), unknown("th")
    with given(a <= b, th >= b):
        return show(th >= a)


# ================================================================ 6. summary


def two_places(box):
    x = box.hi
    c = -((-x.numerator * 100) // x.denominator)
    return f"{c // 100}.{c % 100:02d}"


@main
def regime_summary():
    n_planar = len(PLANAR)
    n_cand = len(CAND)
    n_cand_starts = len({n for n, _ in CAND})
    max_te_planar = max((p["TE2"].hi for n in PLANAR for p in unequal_pairs(n)), default=Q(0))
    max_te_cand = max((p["TE2"].hi for _, p in CAND), default=Q(0))
    te_a1 = two_places(root(Box(max_te_planar)) * 2)
    te_a2 = two_places(root(Box(max_te_cand)) * 2)
    print(f"starts: {len(NUMBERS)}; planar: {n_planar}; spatial: {len(NUMBERS) - n_planar}")
    print(f"equal-pair starts: {len(EQUAL)}")
    print(
        f"A2 candidates (planar unequal pairs passing the circle test): {n_cand} in {n_cand_starts}"
    )
    print(f"A1 (conserved size only): max 2*TE over planar unequal pairs = {te_a1}")
    print(f"A2 (circle test):         max 2*TE over candidates        = {te_a2}")
