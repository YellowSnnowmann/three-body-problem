"""Leaf r2-g7-f3: rational E = 0 starts on an expanding Euler homothetic orbit.

Serves node F3 / g7-f3. The hand proof and the corrected statement are in
`r2-g7-f3-rational-euler-homothetic-starts.md`. Units: G = 1. Masses are positive rationals.

**What is shown by program.**

1. The Moulton quintic, as an identity: for gaps (1, r) and masses (m1, m2, m3) in line order,
   the cleared central-configuration condition is
   P(r) = m1 r^3 (r^2+3r+3) + m2 (r+1)^2 (r^3-1) - m3 (3r^2+3r+1).
2. P(r) / r^3 is strictly increasing (an identity with positive terms), so P has one positive root.
3. Exact tools: central-configuration test, kappa, the rational root test, the recognition test.
4. Equal masses: kappa_1 = 5/4, the start s = 10/q^2, v = (q/2)(-1,0,1), E = 0 for every rational q.
5. Unequal masses (19, 19, 167) with rho = 2: the same, kappa_1 = 533/36 on the centred shape.
6. Masses (1, 2, 3): no ordering has a rational root, so there is no rational start.
7. The clearance distance, in closed form, and the radial identity S'^2 S = 2 kappa_1.

**What is joined by hand, by reading** (no program checks these):

- J1. A homothetic motion x_i = S(t) a_i solves Newton's equations iff a is a central
  configuration and S'' = -kappa / S^2. (Scaling of the pull. Same as f3-exact-homothetic-clearance.)
- J2. The true motion from the start is that one (Picard-Lindelof), and it lives for all t >= 0.
- J3. S' > 0 for all t >= 0 from energy 0 and continuity. Hand step in the .md, section 5.
- J4. The equivalence "X is a CC with these gaps iff P(rho) = 0" is algebra by hand
  (elimination of kappa, section 2 of the .md). The program checks the identity, not the equivalence.
- J5. An integer is a rational square iff it is an integer square (unique factorisation).

**Sources, not read.** Moulton 1910 (the quintic) is quoted from memory only. The quintic here
is derived, not taken from it. Equal-mass existence is read from f3-no-rational-lagrange-cp and
f3-no-open-clearance-near-euler-cp, and is re-checked here (item 4).
"""

from chemlean import *

from fractions import Fraction as Fx  # `Fr` is francium in chemlean
from math import gcd, isqrt

# --- 1. The quintic as an identity. ---

m1, m2, m3, r = (unknown(n, above=0) for n in ("m1", "m2", "m3", "r"))

# Positions 0, 1, 1 + r.  Pull on body i along the line: sum_j m_j sign(x_j - x_i) / (x_j - x_i)^2.
A1 = m2 / 1 + m3 / (1 + r) ** 2
A2 = -m1 / 1 + m3 / r**2
A3 = -m1 / (1 + r) ** 2 - m2 / r**2
# Eliminating kappa: (A1 - A2) (x3 - x2) = (A2 - A3) (x2 - x1), with x3 - x2 = r and x2 - x1 = 1.
P = m1 * r**3 * (r**2 + 3 * r + 3) + m2 * (r + 1) ** 2 * (r**3 - 1) - m3 * (3 * r**2 + 3 * r + 1)


@theorem
def the_cleared_elimination_is_the_moulton_quintic():
    """r^2 (1+r)^2 [ r (A1 - A2) - (A2 - A3) ] = P(r)."""
    return show(r**2 * (1 + r) ** 2 * (r * (A1 - A2) - (A2 - A3)) == P)


c5, c4, c3, d2, d1, d0, h = (unknown(n, above=0) for n in ("c5", "c4", "c3", "d2", "d1", "d0", "h"))


def f(t):
    return c5 * t**2 + c4 * t + c3 - d2 / t - d1 / t**2 - d0 / t**3


@theorem
def p_over_r_cubed_goes_up_strictly():
    """f(r+h) - f(r) is a sum of positive terms, so P(r)/r^3 strictly increases.
    Here P/r^3 = f with c5 = m1+m2, c4 = 3 m1+2 m2, c3 = 3 m1+m2, d2 = m2+3 m3, d1 = 2 m2+3 m3, d0 = m2+m3."""
    t = r + h
    rise = (
        c5 * h * (r + t)
        + c4 * h
        + d2 * h / (r * t)
        + d1 * h * (r + t) / (r**2 * t**2)
        + d0 * h * (r**2 + r * t + t**2) / (r**3 * t**3)
    )
    return show(f(t) - f(r) == rise)


@theorem
def the_coefficients_of_the_quintic():
    """Expanding P: (m1+m2) r^5 + (3 m1+2 m2) r^4 + (3 m1+m2) r^3 - (m2+3 m3) r^2 - (2 m2+3 m3) r - (m2+m3)."""
    expanded = (
        (m1 + m2) * r**5
        + (3 * m1 + 2 * m2) * r**4
        + (3 * m1 + m2) * r**3
        - (m2 + 3 * m3) * r**2
        - (2 * m2 + 3 * m3) * r
        - (m2 + m3)
    )
    return show(P == expanded)


# --- 2. Exact tools (rational arithmetic, G = 1). ---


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
    """x centred, distinct, collinear: pull_i = -kappa x_i for every body."""
    if sum(a * b for a, b in zip(m, x)) != 0 or len(set(x)) != 3:
        return False
    k = kappa(m, x)
    return all(pull(m, x, i) == -k * x[i] for i in range(3))


def energy(m, x, v):
    return Fx(1, 2) * sum(m[i] * v[i] ** 2 for i in range(3)) - potential(m, x)


def is_rational_square(q):
    """q a positive Fraction: both parts are perfect squares (J5)."""
    return q > 0 and isqrt(q.numerator) ** 2 == q.numerator and isqrt(q.denominator) ** 2 == q.denominator


def sqrt_exact(q):
    return Fx(isqrt(q.numerator), isqrt(q.denominator))


def recognise(m, x, v):
    """True iff (x, v) is an expanding E = 0 start on a homothetic orbit about the centre of mass at rest."""
    if sum(a * b for a, b in zip(m, x)) != 0 or sum(a * b for a, b in zip(m, v)) != 0:
        return False
    if not is_central_configuration(m, x):
        return False
    mu = v[0] / x[0] if x[0] != 0 else v[1] / x[1]
    return mu > 0 and all(v[i] == mu * x[i] for i in range(3)) and energy(m, x, v) == 0


def quintic(m1_, m2_, m3_):
    """Integer coefficients, highest power first, of P for masses in line order (m1_, m2_, m3_)."""
    den = 1
    for q in (Fx(m1_), Fx(m2_), Fx(m3_)):
        den = den * q.denominator // gcd(den, q.denominator)
    a, b, c = (int(Fx(q) * den) for q in (m1_, m2_, m3_))
    return [a + b, 3 * a + 2 * b, 3 * a + b, -(b + 3 * c), -(2 * b + 3 * c), -(b + c)]


def eval_poly(co, t):
    out = Fx(0)
    for k in co:
        out = out * t + k
    return out


def divisors(n):
    n = abs(n)
    return [d for d in range(1, n + 1) if n % d == 0]


def positive_rational_roots(co):
    """Rational root test: p | constant term, q | leading coefficient. Finite."""
    lead, const = co[0], co[-1]
    found = set()
    for p in divisors(const):
        for q in divisors(lead):
            t = Fx(p, q)
            if eval_poly(co, t) == 0:
                found.add(t)
    return sorted(found)


def rational_euler_shapes(m):
    """All (middle body k, rho) with rho > 0 rational and P = 0, ends in index order."""
    out = []
    for k in range(3):
        i, j = [t for t in range(3) if t != k]
        for rho in positive_rational_roots(quintic(m[i], m[k], m[j])):
            out.append((k, rho))
    return out


def shape(m, k, rho):
    """Normalised centred a with gaps 1 (end i to middle) and rho (middle to end j)."""
    i, j = [t for t in range(3) if t != k]
    pos = {i: Fx(0), k: Fx(1), j: 1 + rho}
    raw = [pos[t] for t in range(3)]
    return centre(m, raw)


def start(m, k, rho, u):
    """The start (x, v) = (s a, lambda a) with s = 2 kappa_1 u^2 and lambda = 1/u."""
    a = shape(m, k, rho)
    k1 = kappa(m, a)
    s, lam = 2 * k1 * u * u, 1 / u
    return [s * t for t in a], [lam * t for t in a], k1


# --- 3. Equal masses. ---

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


@theorem
def equal_masses_quintic_has_the_root_1_and_no_other_positive_rational_root():
    return quintic(1, 1, 1) == [2, 5, 4, -4, -5, -2] and positive_rational_roots(quintic(1, 1, 1)) == [Fx(1)]


q = unknown("q", above=0)


@theorem
def equal_masses_start_s_equals_10_over_q2_v_equals_q_over_2_has_energy_zero():
    """x = s (-1,0,1), v = (q/2)(-1,0,1), s = 10/q^2: T = q^2/4, U = (5/2)/s = q^2/4. The task's constant is right."""
    s = 10 / q**2
    T = (q / 2) ** 2 * 2 * 1 / 2 * 1  # two bodies of mass 1 and speed q/2: (1/2)(q/2)^2 * 2
    U = (1 + 1 + 1 / 2) / s
    return show(T == U)


@theorem
def equal_masses_starts_are_recognised_for_many_q():
    for qq in (Fx(1), Fx(2), Fx(3, 2), Fx(7, 5), Fx(10)):
        s = 10 / qq**2
        x = [-s, Fx(0), s]
        v = [-qq / 2, Fx(0), qq / 2]
        if not recognise(EQ, x, v):
            return False
    return True


@theorem
def equal_masses_s_set_is_ten_times_the_squares():
    """2 kappa_1 s = (5/2) s is a square iff s in 10 (Q*)^2: s = 10 w^2 gives 25 w^2."""
    return all(is_rational_square(Fx(5, 2) * 10 * w * w) for w in (Fx(1), Fx(1, 3), Fx(7, 2))) and not is_rational_square(
        Fx(5, 2) * 1
    )


@theorem
def equal_masses_wrong_speed_or_wrong_scale_is_not_recognised():
    s = Fx(10)
    return (
        not recognise(EQ, [-s, Fx(0), s], [-2 * Fx(1, 2), Fx(0), 2 * Fx(1, 2)])
        and not recognise(EQ, [-s, Fx(0), s], [Fx(1), Fx(0), -Fx(1)])
        and not recognise(EQ, [Fx(-2), Fx(1), Fx(1)], [Fx(0)] * 3)
    )


# --- 4. Unequal masses: (19, 19, 167) with rho = 2. ---

M3 = [Fx(19), Fx(19), Fx(167)]


def P_at(a, b, c, t):
    return a * t**3 * (t**2 + 3 * t + 3) + b * (t + 1) ** 2 * (t**3 - 1) - c * (3 * t**2 + 3 * t + 1)


@theorem
def masses_19_19_167_have_the_rational_shape_rho_2():
    """P(2) = 19 * 8 * 13 + 19 * 9 * 7 - 167 * 19 = 1976 + 1197 - 3173 = 0, and the root test finds it."""
    return P_at(19, 19, 167, 2) == 0 and (1, Fx(2)) in rational_euler_shapes(M3)


@theorem
def masses_19_19_167_shape_is_a_central_configuration_and_starts_have_energy_zero():
    shapes = rational_euler_shapes(M3)
    a = shape(M3, 1, Fx(2))
    k1 = kappa(M3, a)
    ok = k1 == Fx(533, 36) and is_central_configuration(M3, a) and (1, Fx(2)) in shapes
    for u in (Fx(1), Fx(1, 2), Fx(3, 7)):
        x, v, _ = start(M3, 1, Fx(2), u)
        ok = ok and recognise(M3, x, v) and energy(M3, x, v) == 0
    return ok


# --- 5. Masses with no rational shape. ---


@theorem
def masses_1_2_3_have_no_rational_euler_shape_so_no_rational_start():
    return rational_euler_shapes([Fx(1), Fx(2), Fx(3)]) == []


@theorem
def symmetric_end_masses_always_give_rho_1():
    """m1 = m3 gives P(1) = 0 for every middle mass m2, as an identity in m1 and m2."""
    return show(P_at(m1, m2, m1, 1) == 0)


# --- 6. Clearance, closed form. ---

k1_, s_, mu_ = (unknown(n, above=0) for n in ("k1", "s", "mu"))
y = unknown("y", above=0)


@theorem
def the_radial_identity_on_the_closed_form():
    """S = s y^(2/3), S' = s mu y^(-1/3) with y = 1 + (3/2) mu t. Then S'^2 S = s^3 mu^2 (no t).
    With mu^2 = 2 k1 / s^3 this is the constant 2 k1. (Written in z = y^(1/3): S = s z^2, S' = s mu / z.)"""
    z = unknown("z", above=0)
    S, Sp = s_ * z**2, s_ * mu_ / z
    return show(Sp**2 * S == s_**3 * mu_**2)


@theorem
def clearance_distance_is_the_starting_distance_times_s_over_s0():
    """If S > s at t > 0 (S' > 0) then r_ij(t) = (S / s) r_ij(0) > r_ij(0). The smallest gap at t = 0
    is s min(1, rho) for the normalised shape, so d-clearance holds iff s min(1, rho) > d."""
    a = shape(M3, 1, Fx(2))
    gaps = sorted([abs(a[0] - a[1]), abs(a[1] - a[2]), abs(a[0] - a[2])])
    return gaps[0] == Fx(1) and gaps[1] == Fx(2) and gaps[2] == Fx(3)


@theorem
def the_homothetic_motion_sorries():
    return (
        sorry(
            "homothetic_motion_is_the_true_motion: x_i = S(t) a_i solves Newton iff a is a CC and "
            "S'' = -kappa/S^2; by Picard-Lindelof it is the true motion, on [0, inf). Hand proof in "
            "f3-exact-homothetic-clearance.md, steps 1 and 4."
        )
        and sorry(
            "radial_speed_stays_positive: energy 0 gives S'^2 = 2 kappa / S > 0, so S' never vanishes, "
            "and S'(0) = lambda > 0 with continuity gives S' > 0 for all t >= 0."
        )
    )


@main
def show_the_cases():
    print("equal masses rational shapes:", rational_euler_shapes(EQ))
    print("masses 19,19,167 rational shapes:", rational_euler_shapes(M3))
    print("masses 1,2,3 rational shapes:", rational_euler_shapes([Fx(1), Fx(2), Fx(3)]))
    x, v, k1 = start(M3, 1, Fx(2), Fx(1))
    print("start x =", x, " v =", v, " kappa_1 =", k1)
