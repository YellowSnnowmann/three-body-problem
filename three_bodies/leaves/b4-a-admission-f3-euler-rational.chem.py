"""Leaf b4-a-admission-f3-euler-rational.

Serves node A / node F3. Residual `a-admission-r25` of `B-NONH-AUDIT.md` section 2.
The hand proof, the honest status and the one remaining input are in
`b4-a-admission-f3-euler-rational.md`.

Units: G = 1 in the words; the program uses dimensionless symbols so that the
algebraic identities are exact and unit-free.

**What is shown by program (exact rational / polynomial arithmetic).**

1. The Moulton quintic as a cleared identity, its coefficients, and the strict
   monotonicity of `P(rho)/rho^3` (so at most one positive root per ordering).
2. The elimination equivalence "a collinear configuration is central iff the gap
   relation holds" (necessity and sufficiency, as identities), which the earlier
   leaf left as a hand join.  The three sufficiency steps are chained in one
   theorem by `using`, so the identification of their residuals is machine-checked
   too.
3. The rational root reduction, the three integer-quintic tests, and worked mass
   triples: (1,1,1) -> rho = 1; (19,19,167) -> rho = 2; (1,2,3) -> none.
4. The exact rational recogniser: centre at rest, central configuration (pull
   test), V = mu X with mu > 0, E = 0.  Both directions are also shown as
   identities in the abstract data (I, U, kappa_1, u), not only on samples.
5. The one-parameter start family s = 2 kappa_1 u^2, lambda = 1/u, and its
   converse: every E = 0 start has s = 2 kappa_1/lambda^2, so no square test is
   needed to describe the scales.
6. The scaling step: if a is a central configuration and S'' = -kappa/S^2, then
   x_i = S a_i solves Newton's equations, and conversely a homothetic motion
   forces a central configuration.  Scaling also carries the pull and kappa.
7. The radial ODE: the energy and s w^2 are kept; w > 0 lasts (the positive
   radial speed).  The closed form solves the radial ODE and keeps s w^2 = 2 kappa.
8. Clearance: r_ij(t) = (S(t)/s0) r_ij(0), so the minimum distance is the start
   minimum, and NOHIT at distance d is the rational inequality min r_ij(0) > d.

**What is joined by hand, by reading** (no program checks these).  One real input
and one standard-arithmetic fact remain.

- J2 (well-posedness).  The explicit homothetic curve is the true motion, and it
  lives for all t >= 0, by local existence-uniqueness of the Newton ODE and
  maximal continuation (Cauchy-Lipschitz / Picard-Lindelof).  This is the one
  standard-analysis input; the complete hand proof is in the .md, section 6.4.
  No rule of chemlean can express an existence or uniqueness theorem for a flow,
  so this cannot be discharged inside the language; see the .md, section 9.
  The assembly of the recogniser iff from its machine-checked algebraic cores is
  the hand argument of .md section 4, and its forward direction consumes J2; that
  logical assembly is part of this join.
- J4 (rational root theorem).  If p/q in lowest terms is a root of an integer
  polynomial, then p | c_0 and q | c_n.  The reduction identity is machine-
  checked; the divisibility step is standard.

**Missing steps, and what the file does not claim.**  No sorry remains in the
program.  Strict closure is impossible in chemlean while J2 stands (the .md,
section 9).  The generic F3 set (non-homothetic, or non-collinear homothetic) is
NOT covered here; see the .md, section 8.

**Sources, not read.**  Moulton 1910 (the quintic) is quoted from memory; the
quintic is derived here, nothing rests on the quote.  Wintner and Moeckel are not
read.  Cauchy-Lipschitz is standard and quoted (J2).
"""

from fractions import Fraction as Fx  # `Fr` is francium in chemlean
from math import gcd

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The Moulton quintic, its single positive root, and the three tests.
# ---------------------------------------------------------------------------

m1, m2, m3, rho = (unknown(n, above=0) for n in ("m1", "m2", "m3", "rho"))

# Bodies at 0, 1, 1 + rho in line order (end i, middle k, end j).  Pull along the line:
# A_i = sum_j m_j sign(x_j - x_i) / (x_j - x_i)^2.
A1 = m2 / 1 + m3 / (1 + rho) ** 2
A2 = -m1 / 1 + m3 / rho**2
A3 = -m1 / (1 + rho) ** 2 - m2 / rho**2
# Eliminating kappa: (A1 - A2) rho = (A2 - A3).  Cleared by rho^2 (1 + rho)^2.
P = (
    m1 * rho**3 * (rho**2 + 3 * rho + 3)
    + m2 * (rho + 1) ** 2 * (rho**3 - 1)
    - m3 * (3 * rho**2 + 3 * rho + 1)
)


@theorem
def the_cleared_elimination_is_the_moulton_quintic():
    """rho^2 (1+rho)^2 [ rho (A1 - A2) - (A2 - A3) ] = P(rho)."""
    return show(rho**2 * (1 + rho) ** 2 * (rho * (A1 - A2) - (A2 - A3)) == P)


@theorem
def the_coefficients_of_the_quintic():
    """P = (m1+m2) rho^5 + (3 m1+2 m2) rho^4 + (3 m1+m2) rho^3
    - (m2+3 m3) rho^2 - (2 m2+3 m3) rho - (m2+m3)."""
    expanded = (
        (m1 + m2) * rho**5
        + (3 * m1 + 2 * m2) * rho**4
        + (3 * m1 + m2) * rho**3
        - (m2 + 3 * m3) * rho**2
        - (2 * m2 + 3 * m3) * rho
        - (m2 + m3)
    )
    return show(expanded == P)


@theorem
def the_pulls_sum_to_zero():
    """m1 A1 + m2 A2 + m3 A3 = 0: the internal pulls of the three bodies cancel pair by pair.
    This is the additive condition in the sufficiency of the elimination below."""
    return show(m1 * A1 + m2 * A2 + m3 * A3 == 0)


@theorem
def p_over_rho_cubed_is_the_mass_form():
    """P/rho^3 = (m1+m2) rho^2 + (3 m1+2 m2) rho + (3 m1+m2) - (m2+3 m3)/rho
    - (2 m2+3 m3)/rho^2 - (m2+m3)/rho^3, with all six coefficients positive."""
    return show(
        rho**3
        * (
            (m1 + m2) * rho**2
            + (3 * m1 + 2 * m2) * rho
            + (3 * m1 + m2)
            - (m2 + 3 * m3) / rho
            - (2 * m2 + 3 * m3) / rho**2
            - (m2 + m3) / rho**3
        )
        == P
    )


c5, c4, c3, d2, d1, d0 = (unknown(n, above=0) for n in ("c5", "c4", "c3", "d2", "d1", "d0"))


def f(t):
    return c5 * t**2 + c4 * t + c3 - d2 / t - d1 / t**2 - d0 / t**3


h = unknown("h", above=0)


@theorem
def p_over_rho_cubed_goes_up_strictly():
    """f(rho+h) - f(rho) is a sum of positive terms, and that rise is positive; so P/rho^3
    strictly increases.  Both the identity and the strict inequality are machine-checked:
    the rise is a sum of positive coefficients times positive factors h, rho, t = rho+h.
    P/rho^3 = f with c5 = m1+m2, c4 = 3 m1+2 m2, c3 = 3 m1+m2,
    d2 = m2+3 m3, d1 = 2 m2+3 m3, d0 = m2+m3."""
    t = rho + h
    rise = (
        c5 * h * (rho + t)
        + c4 * h
        + d2 * h / (rho * t)
        + d1 * h * (rho + t) / (rho**2 * t**2)
        + d0 * h * (rho**2 + rho * t + t**2) / (rho**3 * t**3)
    )
    return show(f(t) - f(rho) == rise) and show(rise > 0)


# ---------------------------------------------------------------------------
# 2. Centrality of a collinear configuration is the gap relation (closes the
#    earlier hand join J3).  Necessity and sufficiency, as exact identities.
# ---------------------------------------------------------------------------

# Three collinear places y1 < y2 < y3 with the middle body at y2; gaps gA = y2 - y1,
# gB = y3 - y2; pulls q1, q2, q3 (scalars along the line); centre of mass at cc;
# masses cm1, cm2, cm3 and total cmm = cm1 + cm2 + cm3.
y1, y2, y3 = unknown("y1"), unknown("y2"), unknown("y3")
q1, q2, q3 = unknown("q1"), unknown("q2"), unknown("q3")
cc = unknown("cc")
gA, gB = unknown("gA", above=0), unknown("gB", above=0)
cm1, cm2, cm3, cmm = (unknown(n, above=0) for n in ("cm1", "cm2", "cm3", "cmm"))
the_kap = unknown("the_kap")


def _residual(i):
    """The shared pull residual e_i = q_i + kk (y_i - cc), kk = (q1 - q2)/gA.

    One expression for every body, so the three elimination theorems below are about the same
    unknowns and can be chained by `using` instead of by reading an identification."""
    kk = (q1 - q2) / gA
    return (q1, q2, q3)[i] + kk * ((y1, y2, y3)[i] - cc)


@theorem
def the_centre_vanishes_the_weighted_positions():
    """The centre of mass cc = (cm1 y1 + cm2 y2 + cm3 y3)/cmm satisfies
    cm1 (y1 - cc) + cm2 (y2 - cc) + cm3 (y3 - cc) = 0.  This is the centre condition in the
    sufficiency of the elimination below."""
    cc_avg = (cm1 * y1 + cm2 * y2 + cm3 * y3) / cmm
    with given(cmm == cm1 + cm2 + cm3, cmm > 0):
        return show(cm1 * (y1 - cc_avg) + cm2 * (y2 - cc_avg) + cm3 * (y3 - cc_avg) == 0)


@theorem
def a_central_configuration_satisfies_the_gap_relation():
    """If q_i = -kappa (y_i - cc) for every body, then gB (q1 - q2) = gA (q2 - q3).
    This is the necessity of the elimination the quintic clears."""
    with given(
        q1 == -the_kap * (y1 - cc),
        q2 == -the_kap * (y2 - cc),
        q3 == -the_kap * (y3 - cc),
        gA == y2 - y1,
        gB == y3 - y2,
    ):
        return show(gB * (q1 - q2) == gA * (q2 - q3))


@theorem
def the_gap_relation_has_equal_pull_residuals():
    """With kk = (q1 - q2)/gA and the shared residual e_i = q_i + kk (y_i - cc), the gap
    relation gB (q1-q2) = gA (q2-q3) with gA = y2-y1, gB = y3-y2 gives e1 = e2 and e2 = e3."""
    with given(gB * (q1 - q2) == gA * (q2 - q3), gA == y2 - y1, gB == y3 - y2):
        return show(_residual(0) == _residual(1)) and show(_residual(1) == _residual(2))


@theorem
def a_centred_configuration_has_zero_weighted_pull_residual():
    """With the shared residual e_i = q_i + kk (y_i - cc), kk = (q1-q2)/gA: the pulls summing
    to zero (cm1 q1 + cm2 q2 + cm3 q3 = 0) and the centre at cc
    (cm1(y1-cc)+cm2(y2-cc)+cm3(y3-cc) = 0) give cm1 e1 + cm2 e2 + cm3 e3 = 0."""
    with given(
        cm1 * q1 + cm2 * q2 + cm3 * q3 == 0,
        cm1 * (y1 - cc) + cm2 * (y2 - cc) + cm3 * (y3 - cc) == 0,
        gA == y2 - y1,
        gB == y3 - y2,
    ):
        return show(cm1 * _residual(0) + cm2 * _residual(1) + cm3 * _residual(2) == 0)


@theorem
def equal_pull_residuals_with_zero_weighted_sum_vanish():
    """A common value e of the three shared residuals, with the weighted sum
    cm1 e1 + cm2 e2 + cm3 e3 = 0 and cmm = cm1+cm2+cm3 > 0, is zero."""
    with given(
        _residual(0) == _residual(1),
        _residual(1) == _residual(2),
        cm1 * _residual(0) + cm2 * _residual(1) + cm3 * _residual(2) == 0,
        cmm == cm1 + cm2 + cm3,
        cmm > 0,
    ):
        return show(_residual(0) == 0)


@theorem
def the_gap_relation_and_the_centre_condition_give_a_central_configuration():
    """The sufficiency of the elimination, in one machine-checked chain.  Given the gap relation,
    the cancelling pulls and the centre at cc, the three residuals e_i of the shared expression
    vanish; so q_i = -kk (y_i - cc) for every i with kk = (q1-q2)/gA, which is centrality.
    The three steps above are used with `using`, so the identification of their residuals is
    checked here, not read."""
    kk = (q1 - q2) / gA
    help = [
        the_gap_relation_has_equal_pull_residuals,
        a_centred_configuration_has_zero_weighted_pull_residual,
        equal_pull_residuals_with_zero_weighted_sum_vanish,
    ]
    with given(
        gB * (q1 - q2) == gA * (q2 - q3),
        gA == y2 - y1,
        gB == y3 - y2,
        cm1 * q1 + cm2 * q2 + cm3 * q3 == 0,
        cm1 * (y1 - cc) + cm2 * (y2 - cc) + cm3 * (y3 - cc) == 0,
        cmm == cm1 + cm2 + cm3,
        cmm > 0,
    ):
        return (
            show(_residual(0) == 0, using=help)
            and show(_residual(1) == 0, using=help)
            and show(_residual(2) == 0, using=help)
            and show(q1 == -kk * (y1 - cc), using=help)
            and show(q2 == -kk * (y2 - cc), using=help)
            and show(q3 == -kk * (y3 - cc), using=help)
        )


# The rational root reduction.  For integer coefficients c0..c5 and a root p/q,
# q^5 P(p/q) = c5 p^5 + c4 p^4 q + c3 p^3 q^2 + c2 p^2 q^3 + c1 p q^4 + c0 q^5.
rc0, rc1, rc2, rc3, rc4, rc5 = (unknown(n) for n in ("rc0", "rc1", "rc2", "rc3", "rc4", "rc5"))
p, q = unknown("p"), unknown("q")


def P5(c, x):
    return c[5] * x**5 + c[4] * x**4 + c[3] * x**3 + c[2] * x**2 + c[1] * x + c[0]


@theorem
def q_fifth_times_p_of_p_over_q_is_the_integral_form():
    """q^5 P(p/q) = rc5 p^5 + rc4 p^4 q + rc3 p^3 q^2 + rc2 p^2 q^3 + rc1 p q^4 + rc0 q^5 (J4)."""
    c = [rc0, rc1, rc2, rc3, rc4, rc5]
    integral = (
        rc5 * p**5
        + rc4 * p**4 * q
        + rc3 * p**3 * q**2
        + rc2 * p**2 * q**3
        + rc1 * p * q**4
        + rc0 * q**5
    )
    with given(q > 0):
        return show(q**5 * P5(c, p / q) == integral)


# --- exact arithmetic tools (G = 1) ---


def centre(m, x):
    M = sum(m)
    c = sum(a * b for a, b in zip(m, x, strict=True)) / M
    return [a - c for a in x]


def potential(m, x):
    return sum(m[i] * m[j] / abs(x[i] - x[j]) for i in range(3) for j in range(i + 1, 3))


def inertia(m, x):
    return sum(m[i] * x[i] ** 2 for i in range(3))


def kappa(m, x):
    return potential(m, x) / inertia(m, x)


def pull(m, x, i):
    return sum(m[j] * (x[j] - x[i]) / abs(x[j] - x[i]) ** 3 for j in range(3) if j != i)


def is_central_configuration(m, x):
    """x centred, distinct, on a line: pull_i = -kappa x_i for every body, kappa = U/I."""
    if sum(a * b for a, b in zip(m, x, strict=True)) != 0 or len(set(x)) != 3:
        return False
    k = kappa(m, x)
    return all(pull(m, x, i) == -k * x[i] for i in range(3))


def energy(m, x, v):
    return Fx(1, 2) * sum(m[i] * v[i] ** 2 for i in range(3)) - potential(m, x)


def quintic(a, b, c):
    """Integer coefficients, highest power first, of P for masses in line order (a, b, c)."""
    den = 1
    for t in (Fx(a), Fx(b), Fx(c)):
        den = den * t.denominator // gcd(den, t.denominator)
    ai, bi, ci = (int(Fx(t) * den) for t in (a, b, c))
    return [ai + bi, 3 * ai + 2 * bi, 3 * ai + bi, -(bi + 3 * ci), -(2 * bi + 3 * ci), -(bi + ci)]


def eval_poly(co, t):
    out = Fx(0)
    for k in co:
        out = out * t + k
    return out


def divisors(n):
    n = abs(n)
    return [d for d in range(1, n + 1) if n % d == 0]


def positive_rational_roots(co):
    """Rational root test: p | constant term, q | leading coefficient. Finite (J4)."""
    lead, const = co[0], co[-1]
    found = set()
    for pp in divisors(const):
        for qq in divisors(lead):
            t = Fx(pp, qq)
            if eval_poly(co, t) == 0:
                found.add(t)
    return sorted(found)


def rational_euler_shapes(m):
    """All (middle body k, rho) with rho > 0 rational and P = 0, ends in index order."""
    out = []
    for k in range(3):
        i, j = [t for t in range(3) if t != k]
        for rr in positive_rational_roots(quintic(m[i], m[k], m[j])):
            out.append((k, rr))
    return out


def shape(m, k, rr):
    """Normalised centred a with gaps 1 (end i to middle) and rr (middle to end j)."""
    i, j = [t for t in range(3) if t != k]
    pos = {i: Fx(0), k: Fx(1), j: 1 + rr}
    raw = [pos[t] for t in range(3)]
    return centre(m, raw)


def start(m, k, rr, u):
    """The start (x, v) = (s a, lambda a) with s = 2 kappa_1 u^2 and lambda = 1/u."""
    a = shape(m, k, rr)
    k1 = kappa(m, a)
    s, lam = 2 * k1 * u * u, 1 / u
    return [s * t for t in a], [lam * t for t in a], k1


@theorem
def masses_1_2_3_have_no_rational_euler_shape_so_no_rational_start():
    """The three tests (one per middle body) all fail for masses (1, 2, 3)."""
    return rational_euler_shapes([Fx(1), Fx(2), Fx(3)]) == []


@theorem
def masses_19_19_167_have_the_rational_shape_rho_2():
    """P(2) = 19*8*13 + 19*9*7 - 167*19 = 1976 + 1197 - 3173 = 0, and the root test finds it."""
    return eval_poly(quintic(19, 19, 167), Fx(2)) == 0 and (1, Fx(2)) in rational_euler_shapes(
        [Fx(19), Fx(19), Fx(167)]
    )


@theorem
def symmetric_end_masses_always_give_rho_1():
    """m1 = m3 gives P(1) = 0 for every middle mass m2, as an identity in m1 and m2."""
    return show(m1 * 1**3 * (1 + 3 + 3) + m2 * 2**2 * (1 - 1) - m1 * (3 + 3 + 1) == 0)


@theorem
def worked_mass_triples_have_the_recorded_rational_roots():
    """The three worked triples, exactly. Equal masses give rho = 1 for all three orderings;
    (1, 2, 3) gives none; (19, 19, 167) gives one root per ordering (two with rho = 2 on the
    unequal pair, one with rho = 1 on the equal pair).  The general at-most-one-root-per-ordering
    is not a finite check: it is `p_over_rho_cubed_goes_up_strictly`, whose strict increase is
    machine-checked above."""
    eq = rational_euler_shapes([Fx(1), Fx(1), Fx(1)])
    m3m = rational_euler_shapes([Fx(19), Fx(19), Fx(167)])
    return (
        eq == [(0, Fx(1)), (1, Fx(1)), (2, Fx(1))]
        and rational_euler_shapes([Fx(1), Fx(2), Fx(3)]) == []
        and [k for k, _ in m3m] == [0, 1, 2]
        and len({k for k, _ in m3m}) == len(m3m)
    )


# ---------------------------------------------------------------------------
# 3. The exact rational recogniser, and the one-parameter start family.
# ---------------------------------------------------------------------------


def recognise(m, x, v):
    """True iff (x, v) is an expanding E = 0 start on an Euler (collinear) homothetic orbit about
    the centre of mass at rest. Exact rational arithmetic throughout."""
    if (
        sum(a * b for a, b in zip(m, x, strict=True)) != 0
        or sum(a * b for a, b in zip(m, v, strict=True)) != 0
    ):
        return False
    if not is_central_configuration(m, x):
        return False
    mu = v[0] / x[0] if x[0] != 0 else v[1] / x[1]
    return mu > 0 and all(v[i] == mu * x[i] for i in range(3)) and energy(m, x, v) == 0


# The two directions of the recogniser, in the abstract data.  `cap_I` is the inertia of the
# centred shape, `cap_U` its potential, `cap_k = cap_U / cap_I = kappa_1`.
cap_I, cap_U, cap_k = (unknown(n, above=0) for n in ("cap_I", "cap_U", "cap_k"))
uu = unknown("uu", above=0)
the_mu = unknown("the_mu", above=0)
the_tot = unknown("the_tot")


@theorem
def a_centred_central_start_at_zero_energy_has_mu_squared_two_kappa():
    """Soundness of the pull test: a centred start whose shape is central (U = kappa_1 I), whose
    velocity is V = mu X with mu > 0, and whose energy is
    (1/2) mu^2 I - U = 0, has mu^2 = 2 kappa_1.
    So the homothetic curve with S(0) = 1, S'(0) = mu has that energy and starts at (X, V)."""
    with given(cap_U == cap_k * cap_I, the_mu**2 * cap_I / 2 - cap_U == 0, cap_I > 0):
        return show(the_mu**2 == 2 * cap_k)


@theorem
def the_constructed_family_start_has_energy_zero():
    """Completeness, energy: with U = kappa_1 I and s = 2 kappa_1 u^2, lambda = 1/u,
    E = (1/2) lambda^2 I - U/s = 0 for every rational u > 0.  No sample is used."""
    s, lam = 2 * cap_k * uu**2, 1 / uu
    with given(cap_U == cap_k * cap_I, uu > 0, cap_k > 0):
        return show(lam**2 * cap_I / 2 - cap_U / s == 0)


@theorem
def the_constructed_family_start_has_v_equal_mu_times_x():
    """Completeness, velocity: with the same s and lambda, V = lambda a = mu (s a) = mu X with
    mu = 1/(2 kappa_1 u^3) > 0."""
    s, lam = 2 * cap_k * uu**2, 1 / uu
    mu = 1 / (2 * cap_k * uu**3)
    with given(uu > 0, cap_k > 0):
        return show(lam == mu * s)


@theorem
def scaling_keeps_a_centred_configuration():
    """A centred configuration stays centred under a scale: sum m a = 0 gives sum m (s a) = 0."""
    s = 2 * cap_k * uu**2
    with given(the_tot == 0):
        return show(s * the_tot == 0)


@theorem
def scaling_carries_the_pull_and_the_kappa():
    """If the pull of the shape a is q_i = -kappa a_i, then the scale s a has pull q_i/s^2 =
    -kappa_1 (s a_i) with kappa_1 = kappa/s^3.  So a scaled central configuration is central."""
    s1, s2, s3 = unknown("s1"), unknown("s2"), unknown("s3")
    sc = unknown("sc", above=0)
    with given(s1 == -the_kap * y1, s2 == -the_kap * y2, s3 == -the_kap * y3, sc > 0):
        return (
            show(s1 / sc**2 == -(the_kap / sc**3) * (sc * y1))
            and show(s2 / sc**2 == -(the_kap / sc**3) * (sc * y2))
            and show(s3 / sc**2 == -(the_kap / sc**3) * (sc * y3))
        )


the_s, the_lam = unknown("the_s", above=0), unknown("the_lam", above=0)


@theorem
def a_homothetic_start_satisfies_the_recogniser_velocity_condition():
    """Completeness of the velocity condition: if X = s a and V = lam a with s, lam > 0, then
    V = mu X with mu = lam/s > 0.  So every expanding homothetic start, whatever the shape,
    passes the V = mu X, mu > 0 branch of the recogniser."""
    with given(the_s > 0, the_lam > 0):
        return show(the_lam == (the_lam / the_s) * the_s) and show(the_lam / the_s > 0)


@theorem
def a_zero_energy_start_has_the_family_scale():
    """Necessity of the parametrisation, with no square test.  A start (s a, lambda a) with
    U = kappa_1 I and E = (1/2) lambda^2 I - U/s = 0 has s = 2 kappa_1/lambda^2,
    i.e. s = 2 kappa_1 u^2
    with u = 1/lambda > 0.  So the set of scales is exactly {2 kappa_1 u^2 : u in Q_{>0}}, by
    algebra; there is no integer-square join."""
    with given(
        the_s > 0,
        the_lam > 0,
        cap_I > 0,
        cap_U == cap_k * cap_I,
        the_lam**2 * cap_I / 2 - cap_U / the_s == 0,
    ):
        return show(the_s == 2 * cap_k / the_lam**2)


EQ = [Fx(1), Fx(1), Fx(1)]


@theorem
def equal_masses_start_s_equals_10_over_q2_v_equals_q_over_2_has_energy_zero():
    """x = s (-1,0,1), v = (q/2)(-1,0,1), s = 10/q^2: T = q^2/4, U = (5/2)/s = q^2/4."""
    qq = unknown("q", above=0)
    s = 10 / qq**2
    T = (qq / 2) ** 2 * 2 * 1 / 2
    U = (1 + 1 + Fx(1, 2)) / s
    return show(T == U)


@theorem
def equal_masses_starts_are_recognised_for_many_q():
    for qv in (Fx(1), Fx(2), Fx(3, 2), Fx(7, 5), Fx(10)):
        s = 10 / qv**2
        x = [-s, Fx(0), s]
        v = [-qv / 2, Fx(0), qv / 2]
        if not recognise(EQ, x, v):
            return False
    return True


@theorem
def wrong_speed_or_wrong_scale_is_not_recognised():
    s = Fx(10)
    return (
        not recognise(EQ, [-s, Fx(0), s], [-Fx(1), Fx(0), Fx(1)])
        and not recognise(EQ, [-s, Fx(0), s], [Fx(1), Fx(0), Fx(-1)])
        and not recognise(EQ, [Fx(-2), Fx(1), Fx(1)], [Fx(0)] * 3)
    )


@theorem
def equal_masses_scale_is_ten_times_a_square():
    """Equal masses give kappa_1 = 5/4, so s = 2 (5/4) u^2 = 10 (u/2)^2: the scales are ten times a
    rational square, shown as an identity in u, with no square test needed."""
    w = unknown("w", above=0)
    return show(2 * Fx(5, 4) * w**2 == 10 * (w / 2) ** 2)


# Unequal instance: masses (19,19,167), middle body 1, rho = 2, kappa_1 = 533/36.
M3 = [Fx(19), Fx(19), Fx(167)]


@theorem
def unequal_masses_19_19_167_starts_are_recognised():
    a = shape(M3, 1, Fx(2))
    k1 = kappa(M3, a)
    ok = k1 == Fx(533, 36) and is_central_configuration(M3, a)
    for u in (Fx(1), Fx(1, 2), Fx(3, 7)):
        x, v, _ = start(M3, 1, Fx(2), u)
        ok = ok and recognise(M3, x, v) and energy(M3, x, v) == 0
    return ok


kk, uu2 = unknown("kk", above=0), unknown("uu2", above=0)


@theorem
def the_start_data_meet_the_radial_hypotheses():
    """For the recognised start s = 2 kappa_1 u^2, lambda = 1/u (kappa_1, u > 0): s > 0,
    lambda > 0, and lambda^2/2 - kappa_1/s = 0. These are the start values that the radial
    ODE theorem takes, and they are the initial data of the IVP, not a gap."""
    s = 2 * kk * uu2**2
    lam = 1 / uu2
    return show(s > 0) and show(lam > 0) and show(lam**2 / 2 - kk / s == 0)


# ---------------------------------------------------------------------------
# 4. The ODE: scaling step, radial positivity, and the closed form.
# ---------------------------------------------------------------------------

# (a) The scaling step, per axis.  Positions a1 < a2 < a3 on a line; pull_i(a) is the
# acceleration of body i in the configuration a.  If a is central and S'' = -kappa/S^2,
# then S'' a_i = pull_i(a) / S^2: the homothetic curve solves Newton's equations.
a1, a2, a3 = unknown("a1"), unknown("a2"), unknown("a3")
pa1, pa2, pa3 = unknown("pa1"), unknown("pa2"), unknown("pa3")
kap = unknown("kap", above=0)
S, Spp = unknown("S", above=0), unknown("Spp")


@theorem
def the_scaling_step_on_one_axis():
    """Given pull_i(a) = -kappa a_i (central) and S'' = -kappa/S^2, then S'' a_i = pull_i(a)/S^2
    for each body. The scaling of the pull by S^-2 and the second derivative by S''."""
    with given(pa1 == -kap * a1, pa2 == -kap * a2, pa3 == -kap * a3, Spp == -kap / S**2):
        return (
            show(Spp * a1 == pa1 / S**2)
            and show(Spp * a2 == pa2 / S**2)
            and show(Spp * a3 == pa3 / S**2)
        )


@theorem
def a_homothetic_motion_forces_a_central_configuration():
    """Conversely: if x_i = S a_i solves Newton and S != 0, then pull_i(a) = (S^2 S'') a_i for
    each i, a common multiple of a_i. So a is a central configuration.
    (The necessity part of J1.)"""
    with given(Spp * a1 == pa1 / S**2, Spp * a2 == pa2 / S**2, Spp * a3 == pa3 / S**2, S != 0):
        return (
            show(pa1 == (S**2 * Spp) * a1)
            and show(pa2 == (S**2 * Spp) * a2)
            and show(pa3 == (S**2 * Spp) * a3)
        )


# (b) The radial equation S'' = -kappa/S^2 and its first integrals.
w = unknown("w")
radial = [(S, w), (w, -kap / S**2)]
r_energy = w**2 / 2 - kap / S
r_push = S * w**2


@theorem
def the_radial_energy_is_kept():
    """(w^2/2 - kappa/S)' = 0 along S'' = -kappa/S^2."""
    return show(change(r_energy, radial) == 0)


@theorem
def the_radial_push_changes_as_w_over_s_times_its_gap():
    """(S w^2 - 2 kappa)' = (w/S)(S w^2 - 2 kappa), so S w^2 = 2 kappa for ever if at first."""
    return show(change(r_push - 2 * kap, radial) == (w / S) * (r_push - 2 * kap))


S0 = unknown("S0", above=0)


@theorem
def the_radial_speed_never_vanishes():
    """From S >= S0 > 0 and w > 0 with energy kept 0: S >= S0, w > 0, and the energy stays 0.
    w = 0 would give energy -kappa/S < 0, against energy >= 0, so w never vanishes; with w
    continuous from w(0) > 0 it stays positive. This replaces the old `radial_speed_stays_positive`
    sorry. (Its start values are the initial data; chemlean lists them as assumptions.)"""
    return lasts(
        radial,
        always=[w > 0, S > S0 / 2],
        never_falls=[S >= S0, r_energy >= 0, -r_energy >= 0],
    )


# (c) The closed form.  Put z = S^(1/2), so S = z^2, S' = B/z with B^2 = 2 kappa.
# Then z' = B/(2 z^2), and the radial equation holds with S'' = d(B/z)/dt.
z = unknown("z", above=0)
B = unknown("B", above=0)


@theorem
def the_closed_form_solves_the_radial_equation():
    """With S = z^2, S' = B/z, z' = B/(2 z^2), B^2 = 2 kappa:
    S'' = d(B/z)/dt = -B^2/(2 z^4) = -kappa/S^2."""
    with given(2 * kap == B**2):
        return show(change(B / z, [(z, B / (2 * z**2))]) == -kap / (z**2) ** 2)


@theorem
def the_closed_form_keeps_the_radial_identity():
    """S'^2 S = (B/z)^2 z^2 = B^2 = 2 kappa, with no t in it."""
    with given(2 * kap == B**2):
        return show((B / z) ** 2 * z**2 == 2 * kap)


@theorem
def the_closed_form_speed_is_positive():
    """z > 0 and B > 0 give S' = B/z > 0: the orbit expands."""
    with given(z > 0, B > 0):
        return show(B / z > 0)


# ---------------------------------------------------------------------------
# 5. Clearance: the minimum distance is the start minimum.
# ---------------------------------------------------------------------------

# r_ij(t) = S(t) |a_i - a_j|.  S(t) >= S0 (lasts) and S(0) = S0, so r_ij(t) >= r_ij(0).
gap = unknown("gap", above=0)


@theorem
def the_clearance_ratio():
    """S >= S0 > 0 and gap > 0 give S gap >= S0 gap: every distance at time t is at least its
    value at the start. So min_{t >= 0} r_ij(t) = min_{i<j} r_ij(0)."""
    with given(S >= S0, S0 > 0, gap > 0):
        return show(S * gap >= S0 * gap)


@theorem
def rho_2_shape_gaps_are_one_two_three():
    """For the normalised shape (0,1,1+rho) the gaps are 1, rho, 1+rho, so the minimum is
    S0*min(1, rho). For rho = 2 (masses 19,19,167) the gaps are 1, 2, 3, so the minimum start
    gap is S0, and NOHIT at distance d is the exact rational inequality S0 > d."""
    a = shape(M3, 1, Fx(2))
    gaps = sorted([abs(a[0] - a[1]), abs(a[1] - a[2]), abs(a[0] - a[2])])
    return gaps[0] == Fx(1) and gaps[1] == Fx(2) and gaps[2] == Fx(3)


@theorem
def exact_clearance_is_a_rational_inequality():
    """For masses (19,19,167), rho = 2, kappa_1 = 533/36, S0 = (533/18) u^2: the smallest gap is
    S0, so NOHIT at d is S0 > d, an exact rational inequality in u and d."""
    a = shape(M3, 1, Fx(2))
    k1 = kappa(M3, a)
    u = unknown("u", above=0)
    d = unknown("d", above=0)
    s0 = 2 * k1 * u**2
    return show(s0 - d == 2 * k1 * (u**2 - d / (2 * k1)))


# ---------------------------------------------------------------------------


@main
def show_the_cases():
    print("equal masses rational shapes:", rational_euler_shapes(EQ))
    print("masses 19,19,167 rational shapes:", rational_euler_shapes(M3))
    print("masses 1,2,3 rational shapes:", rational_euler_shapes([Fx(1), Fx(2), Fx(3)]))
    a = shape(M3, 1, Fx(2))
    print("rho = 2 shape centred:", a, " kappa_1 =", kappa(M3, a))
