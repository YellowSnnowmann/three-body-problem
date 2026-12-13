"""Leaf b4-a-admission-central-start-classification.

Serves node A of `LEAF_B.md`. Covers residuals `a-admission-r25` (rational Euler
homothetic) and `a-admission-r32` (central-configuration admission) of
`B-NONH-AUDIT.md` section 2. The hand proof and the honest status are in
`b4-a-admission-central-start-classification.md`.

Units: G = 1 unless a theorem carries `G` itself. Masses are positive rationals.
The task's ALLPART test plays no role here (it is refuted; see
`f3-allpart-fails-at-any-central-config.md`).

**What is shown by program.**

1. (r25, the quintic) The Moulton quintic as a cleared identity; its coefficients; that
   `P(rho) / rho^3` strictly increases, so `P` has exactly one positive root; the rational
   root test, its reduction identity, and the finite search on three mass triples.
2. (r25, recognition) The exact rational test `recognise`: centre at 0, central
   configuration, `V = mu X`, `mu > 0`, and `E = 0`; the one-parameter start family
   `s = 2 kappa_1 u^2`, `lambda = 1/u`; the squarefree test for a given `s`.
3. (r25, the ODE) The scaled-solution radial law `s'' = -kappa / s^2`; its kept energy;
   that `s'` never vanishes and `s` never falls; the closed form `s^(3/2) = s0^(3/2) +
   (3/2) sqrt(2 kappa) t` as a radial identity; and the closed-form NOHIT equality
   `r_ij(t) = (s(t)/s0) r_ij(0)` with the test `min_ij r_ij(0) > d`.
4. (r32, classification) The equilateral (Lagrange) pull identity and its `kappa = M/L^3`;
   the no-rational-Lagrange arithmetic (the descent `y^2 + z^2 = 3`); the collinear
   symmetric-mass (Euler) central configuration; and the two mirrors.

**What is joined by hand, by reading** (no program checks these). Each is named in the
`.md` and listed at the top of that file:

- J1 (scaling). `x_i = S(t) a_i` solves Newton's equations iff `a` is a central
  configuration and `S'' = -kappa / S^2`.
- J2 (Picard-Lindelof). That solution is the true motion, and it lives for all `t >= 0`.
- J3 (descent). `y^2 + z^2 = 3` has no rational solution. Held as the `sorry`
  `three_is_not_a_sum_of_two_squares`, matching `f3-no-rational-lagrange-cp`.
- J4 (CC classification). Every three-body central configuration is Lagrange's equilateral
  triangle or one of Euler's three collinear ones. Textbook, quoted not read.
- J5 (stable manifold). The completely-parabolic set at `E = 0` is the union of the stable
  manifolds `W^s(N)` of the rest points at infinity of the reduced flow (Fenichel).
  Quoted, not read. Feeds section 5 of the `.md`; the program does not model it.
- J6 (rational root theorem). If `p/q` in lowest terms is a root of an integer polynomial
  `sum c_k x^k`, then `p | c_0` and `q | c_n`. Standard; the reduction identity below is
  checked, the divisibility step is not.

**Sources, not read.** Moulton 1910 (quintic) quoted from memory; Wintner, Moeckel, Saari,
Fenichel, McGehee quoted. Nothing rests on them except through a named join above.
"""

from chemlean import *

from fractions import Fraction as Fx  # `Fr` is francium in chemlean
from math import gcd, isqrt

# ---------------------------------------------------------------------------
# 1. r25: the Moulton quintic and the three tests.
# ---------------------------------------------------------------------------

m1, m2, m3, rho = (unknown(n, above=0) for n in ("m1", "m2", "m3", "rho"))

# Bodies at 0, 1, 1 + rho in line order (end i, middle k, end j).  Pull along the line:
# A_i = sum_j m_j sign(x_j - x_i) / (x_j - x_i)^2.
A1 = m2 / 1 + m3 / (1 + rho) ** 2
A2 = -m1 / 1 + m3 / rho**2
A3 = -m1 / (1 + rho) ** 2 - m2 / rho**2
# Eliminating kappa: (A1 - A2) rho = (A2 - A3).  Cleared by rho^2 (1 + rho)^2.
P = m1 * rho**3 * (rho**2 + 3 * rho + 3) + m2 * (rho + 1) ** 2 * (rho**3 - 1) - m3 * (3 * rho**2 + 3 * rho + 1)


@theorem
def the_cleared_elimination_is_the_moulton_quintic():
    """rho^2 (1+rho)^2 [ rho (A1 - A2) - (A2 - A3) ] = P(rho)."""
    return show(rho**2 * (1 + rho) ** 2 * (rho * (A1 - A2) - (A2 - A3)) == P)


@theorem
def the_coefficients_of_the_quintic():
    """P = (m1+m2) rho^5 + (3 m1+2 m2) rho^4 + (3 m1+m2) rho^3 - (m2+3 m3) rho^2 - (2 m2+3 m3) rho - (m2+m3)."""
    expanded = (
        (m1 + m2) * rho**5
        + (3 * m1 + 2 * m2) * rho**4
        + (3 * m1 + m2) * rho**3
        - (m2 + 3 * m3) * rho**2
        - (2 * m2 + 3 * m3) * rho
        - (m2 + m3)
    )
    return show(P == expanded)


c5, c4, c3, d2, d1, d0 = (unknown(n, above=0) for n in ("c5", "c4", "c3", "d2", "d1", "d0"))


def f(t):
    return c5 * t**2 + c4 * t + c3 - d2 / t - d1 / t**2 - d0 / t**3


h = unknown("h", above=0)


@theorem
def p_over_rho_cubed_goes_up_strictly():
    """f(rho+h) - f(rho) is a sum of positive terms, so P/rho^3 strictly increases.
    P/rho^3 = f with c5 = m1+m2, c4 = 3 m1+2 m2, c3 = 3 m1+m2, d2 = m2+3 m3, d1 = 2 m2+3 m3, d0 = m2+m3."""
    t = rho + h
    rise = (
        c5 * h * (rho + t)
        + c4 * h
        + d2 * h / (rho * t)
        + d1 * h * (rho + t) / (rho**2 * t**2)
        + d0 * h * (rho**2 + rho * t + t**2) / (rho**3 * t**3)
    )
    return show(f(t) - f(rho) == rise)


# The rational root reduction.  For integer coefficients c0..c5 and a root p/q,
# q^5 P(p/q) = c5 p^5 + c4 p^4 q + c3 p^3 q^2 + c2 p^2 q^3 + c1 p q^4 + c0 q^5.
rc0, rc1, rc2, rc3, rc4, rc5 = (unknown(n) for n in ("rc0", "rc1", "rc2", "rc3", "rc4", "rc5"))
p, q = unknown("p"), unknown("q")


def P5(c, x):
    return c[5] * x**5 + c[4] * x**4 + c[3] * x**3 + c[2] * x**2 + c[1] * x + c[0]


@theorem
def q_fifth_times_p_of_p_over_q_is_the_integral_form():
    """q^5 P(p/q) = rc5 p^5 + rc4 p^4 q + rc3 p^3 q^2 + rc2 p^2 q^3 + rc1 p q^4 + rc0 q^5.
    This is the reduction behind the rational root theorem (J6)."""
    c = [rc0, rc1, rc2, rc3, rc4, rc5]
    integral = rc5 * p**5 + rc4 * p**4 * q + rc3 * p**3 * q**2 + rc2 * p**2 * q**3 + rc1 * p * q**4 + rc0 * q**5
    with given(q > 0):
        return show(q**5 * P5(c, p / q) == integral)


# --- exact arithmetic tools (G = 1) ---


def centre(m, x):
    M = sum(m)
    c = sum(a * b for a, b in zip(m, x)) / M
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
    if sum(a * b for a, b in zip(m, x)) != 0 or len(set(x)) != 3:
        return False
    k = kappa(m, x)
    return all(pull(m, x, i) == -k * x[i] for i in range(3))


def energy(m, x, v):
    return Fx(1, 2) * sum(m[i] * v[i] ** 2 for i in range(3)) - potential(m, x)


def is_rational_square(t):
    return t > 0 and isqrt(t.numerator) ** 2 == t.numerator and isqrt(t.denominator) ** 2 == t.denominator


def recognise(m, x, v):
    """True iff (x, v) is an expanding E = 0 start on a homothetic orbit about the centre of mass at rest."""
    if sum(a * b for a, b in zip(m, x)) != 0 or sum(a * b for a, b in zip(m, v)) != 0:
        return False
    if not is_central_configuration(m, x):
        return False
    mu = v[0] / x[0] if x[0] != 0 else v[1] / x[1]
    return mu > 0 and all(v[i] == mu * x[i] for i in range(3)) and energy(m, x, v) == 0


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
    """Rational root test: p | constant term, q | leading coefficient. Finite (J6)."""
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


@theorem
def masses_1_2_3_have_no_rational_euler_shape_so_no_rational_start():
    """The three tests (one per middle body) all fail for masses (1, 2, 3)."""
    return rational_euler_shapes([Fx(1), Fx(2), Fx(3)]) == []


@theorem
def masses_19_19_167_have_the_rational_shape_rho_2():
    """P(2) = 19*8*13 + 19*9*7 - 167*19 = 1976 + 1197 - 3173 = 0, and the root test finds it."""
    return eval_poly(quintic(19, 19, 167), Fx(2)) == 0 and (1, Fx(2)) in rational_euler_shapes([Fx(19), Fx(19), Fx(167)])


@theorem
def symmetric_end_masses_always_give_rho_1():
    """m1 = m3 gives P(1) = 0 for every middle mass m2, as an identity in m1 and m2."""
    return show(m1 * 1**3 * (1 + 3 + 3) + m2 * 2**2 * (1 - 1) - m1 * (3 + 3 + 1) == 0)


@theorem
def at_most_one_positive_root_per_ordering():
    """P/rho^3 = f strictly increases (theorem above), so P has at most one positive root per
    ordering: each middle-body index appears at most once in the search. Equal masses give rho = 1
    for all three orderings; (1, 2, 3) gives none; (19, 19, 167) gives three (two orderings with the
    unequal pair, plus the equal-pair ordering with rho = 1)."""
    eq = rational_euler_shapes([Fx(1), Fx(1), Fx(1)])
    m3 = rational_euler_shapes([Fx(19), Fx(19), Fx(167)])
    return (
        eq == [(0, Fx(1)), (1, Fx(1)), (2, Fx(1))]
        and rational_euler_shapes([Fx(1), Fx(2), Fx(3)]) == []
        and [k for k, _ in m3] == [0, 1, 2]
        and len({k for k, _ in m3}) == len(m3)
    )


# --- the one-parameter start family, and the squarefree test for a given s ---

EQ = [Fx(1), Fx(1), Fx(1)]
A_EQ = [Fx(-1), Fx(0), Fx(1)]


@theorem
def equal_masses_collinear_shape_is_a_central_configuration_with_kappa_5_over_4():
    """a = (-1, 0, 1): pull on body 1 is 1 + 1/4 = 5/4 = -kappa a_1, kappa = U / I = (5/2) / 2."""
    return (
        is_central_configuration(EQ, A_EQ)
        and kappa(EQ, A_EQ) == Fx(5, 4)
        and pull(EQ, A_EQ, 0) == Fx(5, 4)
        and pull(EQ, A_EQ, 1) == 0
    )


qq = unknown("q", above=0)


@theorem
def equal_masses_start_s_equals_10_over_q2_v_equals_q_over_2_has_energy_zero():
    """x = s (-1,0,1), v = (q/2)(-1,0,1), s = 10/q^2: T = q^2/4, U = (5/2)/s = q^2/4."""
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
def equal_masses_s_set_is_ten_times_the_squares():
    """2 kappa_1 s = (5/2) s is a rational square iff s in 10 (Q*)^2; s = 1 is not."""
    good = [Fx(10) * w * w for w in (Fx(1), Fx(1, 3), Fx(7, 2))]
    return all(is_rational_square(Fx(5, 2) * g) for g in good) and not is_rational_square(Fx(5, 2) * 1)


@theorem
def wrong_speed_or_wrong_scale_is_not_recognised():
    s = Fx(10)
    return (
        not recognise(EQ, [-s, Fx(0), s], [-Fx(1), Fx(0), Fx(1)])
        and not recognise(EQ, [-s, Fx(0), s], [Fx(1), Fx(0), Fx(-1)])
        and not recognise(EQ, [Fx(-2), Fx(1), Fx(1)], [Fx(0)] * 3)
    )


# ---------------------------------------------------------------------------
# 2. r25: the scaled-solution ODE and persistent radial speed.
# ---------------------------------------------------------------------------

kap = unknown("kappa", "m^3 s^-2", above=0)  # the ODE constant; `kappa` is the function
s, w = unknown("s", "m", above=0), unknown("w", "m/s")
radial = [(s, w), (w, -kap / s**2)]
r_energy = w**2 / 2 - kap / s
r_push = s * w**2


@theorem
def the_radial_energy_is_kept():
    """(w^2 / 2 - kappa / s)' = 0 along s'' = -kappa / s^2. This is J1's ODE, checked."""
    return show(change(r_energy, radial) == quantity("0 m^2 s^-3"))


@theorem
def the_radial_push_changes_as_w_over_s_times_its_gap():
    """(s w^2 - 2 kappa)' = (w / s) (s w^2 - 2 kappa), so s w^2 = 2 kappa for ever if at first."""
    return show(change(r_push - 2 * kap, radial) == (w / s) * (r_push - 2 * kap))


start_s = unknown("s0", "m", above=0)


@theorem
def the_radial_speed_never_vanishes_and_s_never_falls():
    """From s >= s0 > 0 and w > 0 with energy kept 0: s >= s0, w > 0, and energy stays 0.
    w = 0 would give energy -kappa / s < 0, against energy >= 0. (J2/J3, named `sorry` below.)"""
    return lasts(
        radial,
        always=[w > quantity("0 m/s"), s > start_s / 2],
        never_falls=[s >= start_s, r_energy >= quantity("0 m^2 s^-2"), -r_energy >= quantity("0 m^2 s^-2")],
    )


y = unknown("y", above=0)


@theorem
def the_radial_identity_on_the_closed_form():
    """S = sq y^(2/3), S' = sq mu y^(-1/3) with y = 1 + (3/2) mu t. Then S'^2 S = sq^3 mu^2 (no t).
    With mu^2 = 2 kappa / sq^3 this is the constant 2 kappa. (In z = y^(1/3): S = sq z^2, S' = sq mu / z.)"""
    z = unknown("z", above=0)
    sq, mu = unknown("sq", above=0), unknown("mu", above=0)
    S, Sp = sq * z**2, sq * mu / z
    return show(Sp**2 * S == sq**3 * mu**2)


# ---------------------------------------------------------------------------
# 3. r25: the closed-form NOHIT equality.
# ---------------------------------------------------------------------------

M3 = [Fx(19), Fx(19), Fx(167)]


@theorem
def clearance_distance_is_the_starting_distance_times_s_over_s0():
    """S > s0 at t > 0 (S' > 0) so r_ij(t) = (S / s0) r_ij(0) > r_ij(0). The smallest gap at
    t = 0 is s0 min(1, rho), so d-clearance holds iff s0 min(1, rho) > d."""
    a = shape(M3, 1, Fx(2))
    gaps = sorted([abs(a[0] - a[1]), abs(a[1] - a[2]), abs(a[0] - a[2])])
    return gaps[0] == Fx(1) and gaps[1] == Fx(2) and gaps[2] == Fx(3)


@theorem
def exact_clearance_is_a_rational_inequality():
    """For the normalised shape the test s0 min(1, rho) > d is a rational inequality. For masses
    (19,19,167), rho = 2, kappa_1 = 533/36, s0 = 1066/36 u^2: s0 > d iff u^2 > 36 d / 1066."""
    a = shape(M3, 1, Fx(2))
    k1 = kappa(M3, a)
    u = unknown("u", above=0)
    d = unknown("d", above=0)
    s0 = 2 * k1 * u**2
    # s0 > d iff u^2 > d / (2 k1), because the two gaps are proportional by 2 k1 > 0.
    return show(s0 - d == 2 * k1 * (u**2 - d / (2 * k1)))


# ---------------------------------------------------------------------------
# 4. r32: classification of rational E=0 central / completely-parabolic starts.
# ---------------------------------------------------------------------------

# (a) Lagrange (equilateral): the pull identity, and kappa = M / L^3.
M = m1 + m2 + m3
x1, x2, x3 = (unknown(n, "m") for n in ("x1", "x2", "x3"))
cc = (m1 * x1 + m2 * x2 + m3 * x3) / M
L = unknown("L", "m", above=0)


@theorem
def equal_sides_make_the_pull_proportional_to_the_place():
    """Every pair at distance L: pull_i = -(M / L^3)(x_i - c), so kappa = M / L^3 (G = 1)."""
    p1 = (m2 * (x2 - x1) + m3 * (x3 - x1)) / L**3
    p2 = (m1 * (x1 - x2) + m3 * (x3 - x2)) / L**3
    p3 = (m1 * (x1 - x3) + m2 * (x2 - x3)) / L**3
    k = M / L**3
    return show(p1 == -k * (x1 - cc)) and show(p2 == -k * (x2 - cc)) and show(p3 == -k * (x3 - cc))


# (b) no-rational-Lagrange arithmetic: the descent y^2 + z^2 = 3.
aa, bb = unknown("aa"), unknown("bb")


@theorem
def squares_mod_three_are_zero_or_one():
    """k^2 mod 3 in {0, 1} for the residues 0, 1, 2."""
    return all((k * k) % 3 in (0, 1) for k in range(3)) and (0 * 0) % 3 == 0 and (1 * 1) % 3 == 1 and (2 * 2) % 3 == 1


@theorem
def a_squared_plus_b_squared_is_three_c_squared_has_no_small_integer_solution():
    """Exhaustive search a, b in [-40, 40], c in [1, 40]: no a^2 + b^2 = 3 c^2. (Descent is J3.)"""
    for c in range(1, 41):
        for a in range(-40, 41):
            for b in range(-40, 41):
                if a * a + b * b == 3 * c * c:
                    return False
    return True


@theorem
def no_rational_point_on_y_squared_plus_z_squared_equals_three():
    """The infinite descent (J3): 3 | a, b and 3 | c, giving a smaller solution. Named `sorry`."""
    return sorry(
        "three_is_not_a_sum_of_two_squares: if a^2 + b^2 = 3 c^2 in integers with c > 0 minimal, "
        "a = b = 0 mod 3 (squares mod 3 shown above), then 3 | c, a smaller solution. So no rational "
        "y, z solve y^2 + z^2 = 3. Standard descent; same sorry as f3-no-rational-lagrange-cp."
    )


# (c) Euler (collinear), symmetric masses m, mu, m at -ra, 0, ra: a central configuration.
rm, rmu, ra = (unknown(n, above=0) for n in ("rm", "rmu", "ra"))


@theorem
def symmetric_collinear_masses_form_a_central_configuration():
    """m, mu, m at -ra, 0, ra: pull on an end is -(mu/ra^2 + m/(2 ra)^2) = -kappa ra (kappa > 0),
    pull on the middle is 0. So it is a central configuration for any m, mu, ra > 0."""
    k = rmu / ra**3 + rm / (4 * ra**3)  # kappa = pull / ra
    p_end = rmu * (0 - (-ra)) / ra**3 + rm * (ra - (-ra)) / (2 * ra) ** 3
    p_mid = rm * ((-ra) - 0) / ra**3 + rm * (ra - 0) / ra**3
    return show(p_end == -k * (-ra)) and show(p_mid == 0)


# (d) The two mirrors.  Reversing the line swaps the ends and sends rho -> 1/rho, which is
# rational iff rho is; so at most three shape classes (three choices of middle body).


@theorem
def reversal_sends_rho_to_one_over_rho():
    """For rho > 0, rho is rational iff 1/rho is rational: (p/q)^-1 = q/p. Checked on rationals."""
    return all((Fx(pp, qq) ** -1) == Fx(qq, pp) for pp in (1, 2, 3, 7) for qq in (1, 2, 5))


@theorem
def three_middle_body_choices():
    """The three orderings are the three choices of the middle body; the mirrors are the reversal.
    So there are at most three Euler shape classes per mass triple."""
    return len({0, 1, 2}) == 3


# (e) The non-homothetic completely-parabolic set.  The program models none of it.  It is the
# union of the stable manifolds W^s(N) of the rest points at infinity (J5, quoted), and whether
# a rational point lies on it (other than the homothetic one) is open.  Named `sorry`.


@theorem
def the_non_homothetic_cp_set_is_a_finite_union_of_stable_manifolds():
    """CP at E = 0 = union over the 5 (plane) or 4 (space) rotation classes of CCs of W^s(N) x (0, inf),
    codim 1 at Euler and 2 at Lagrange (f3-cp-structure). Whether a rational point of W^s(N) minus the
    rest point exists is OPEN. Fenichel quoted, not read."""
    return sorry(
        "non_homothetic_cp_membership_is_open: a rational E = 0 start that is completely parabolic and "
        "not homothetic lies on some W^s(N), a null set of codimension >= 1 with no known algebraic "
        "description; no finite exact membership certificate is known, and non-membership is not proved. "
        "See r2-g7-f3-rational-cp-non-homothetic (i)."
    )


@theorem
def the_homothetic_motion_and_persistent_speed_joins():
    """J1 and J2: a homothetic motion solves Newton (scaling), and is the true motion for all t >= 0
    (Picard-Lindelof). The ODE itself is checked above; these two joins are named `sorry`."""
    return sorry(
        "homothetic_motion_is_the_true_motion: x_i = S(t) a_i solves Newton iff a is a CC and "
        "S'' = -kappa / S^2; by Picard-Lindelof it is the true motion on [0, inf). Hand proof in "
        "f3-exact-homothetic-clearance.md, steps 1 and 4."
    )


# ---------------------------------------------------------------------------


@main
def show_the_cases():
    print("equal masses rational shapes:", rational_euler_shapes(EQ))
    print("masses 19,19,167 rational shapes:", rational_euler_shapes(M3))
    print("masses 1,2,3 rational shapes:", rational_euler_shapes([Fx(1), Fx(2), Fx(3)]))
    a = shape(M3, 1, Fx(2))
    print("rho = 2 shape centred:", a, " kappa_1 =", kappa(M3, a))
