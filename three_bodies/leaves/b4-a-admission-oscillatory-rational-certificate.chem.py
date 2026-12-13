"""Lemma b4-a-admission-oscillatory-rational-certificate: exact arithmetic for the
first-return oscillatory rule (FOR).

The hand proofs are in b4-a-admission-oscillatory-rational-certificate.md. The flow, the
section, the flux measure, the first-return map F = G|_N and the peak M are not modelled
here. What is checked, in exact rational form, is:

  1. the peak-growth (N3) consequence used by r2-g8-o Theorem 1: a peak that has grown
     for K steps from a start above S1 clears any bound B once K (lam - 1) S1 >= B;
  2. the counting step: n disjoint copies of measure v > 0 do not fit in a set of
     measure mu once n >= mu / v + 1;
  3. the geometric-sequence step of Proposition 6.2: mu > 1 and E * mu == E give E == 0,
     and likewise L2 * mu == L2 gives L2 == 0 (exact self-similarity is parabolic);
  4. the scaling covariance on a configuration: the potential of a collinear rational
     configuration is rational, and homothety by mu divides it by mu;
  5. sqrt 2 is not a rational square (the nesting warning, section 7 4c).

Joins by reading (no program checks them), also listed in the md:
  - `the_flux_measure_is_finite`: L-flux. N lies in the bounded part of the section
    (gaps >= d, E < 0 fixed, R = S1), so its flux measure is finite.
  - `the_return_time_and_peak_are_borel`: L-meas. N is Borel; the first-return time
    and the peak are Borel functions.
  - `two_is_not_a_rational_square` holds its descent as a sorry (L-descent).
Sources: leaves r2-g8-o-rational-start-in-N, r2-g8-o-finite-cycle-rule, o7, o1, r7, a1
(read in this repository); note 143 (read through those leaves); Chazy, Sitnikov,
Alekseev (quoted, not read).
"""

from chemlean import *

# --- 1. Peak growth clears any bound (Bernoulli form), as in r2-g8-o -----------

M_w, M_u, S1, B = (unknown(x) for x in ("M_w", "M_u", "S1", "B"))
K, lam = unknown("K", above=-1), unknown("lam", above=1)


@theorem
def a_grown_peak_clears_the_bound():
    """M_w > S1 > 0, M_u >= (1 + K (lam - 1)) M_w and K (lam - 1) S1 >= B give M_u > B.

    This is (N3) iterated K times: with lam > 1 the peak is forced past every bound.
    """
    with given(
        M_w > S1,
        S1 > 0,
        M_u >= (1 + K * (lam - 1)) * M_w,
        K * (lam - 1) * S1 >= B,
        K >= 0,
        lam > 1,
        example=[M_w == 3, S1 == 2, K == 1, lam == 2, M_u == 6, B == 2],
    ):
        return show(M_u > B)


# --- 2. Counting: too many disjoint copies overfill the set --------------------

mu, v, n, q = (unknown(x) for x in ("mu", "v", "n", "q"))


@theorem
def too_many_disjoint_copies_overfill_the_set():
    """mu <= q v, n >= q + 1, v > 0 give n v > mu: n disjoint copies of measure v do not fit."""
    with given(
        mu <= q * v,
        n >= q + 1,
        v > 0,
        example=[mu == 4, v == 1, q == 4, n == 6],
    ):
        return show(n * v > mu)


# --- 3. Proposition 6.2: exact self-similarity is parabolic --------------------

E, mu_s = unknown("E"), unknown("mu", above=1)
L2 = unknown("L2")


@theorem
def scaling_forces_zero_energy():
    """mu > 1 and E * mu == E give E == 0.

    A self-similar orbit has E(Phi_{mu^k} x0) = E(x0) on one hand and mu^{-k} E(x0) on
    the other (Lemma 6.1), so E(x0)(mu^{-k} - 1) = 0 for all k. The k = 1 instance is
    this theorem.
    """
    with given(mu_s > 1, E * mu_s == E):
        return show(E == 0)


@theorem
def scaling_forces_zero_spin_squared():
    """mu > 1 and L2 * mu == L2 give L2 == 0. The same instance for L^2 (mu^{k} L^2 = L^2)."""
    with given(mu_s > 1, L2 * mu_s == L2):
        return show(L2 == 0)


# --- 4. Scaling covariance on a configuration ----------------------------------


def pair_U(masses, xs):
    """Sum_{i<j} m_i m_j / |x_i - x_j| for collinear rational xs (G = 1)."""
    total = 0
    for i in range(3):
        for j in range(i + 1, 3):
            total += exact(str(masses[i] * masses[j])) / abs(xs[i] - xs[j])
    return total


masses = [1, 1, 1]
xs = [0, -1, 1]


@theorem
def a_collinear_rational_configuration_has_rational_potential():
    """The collinear configuration 0, -1, 1 with masses 1,1,1 has U == 5/2 exactly."""
    return pair_U(masses, xs) == exact("5/2")


@theorem
def homothety_scales_the_potential_by_the_factor():
    """U(mu q) == U(q) / mu (Lemma 6.1, mu == 4 instance). U is homogeneous of degree -1."""
    return pair_U(masses, [4 * x for x in xs]) == pair_U(masses, xs) / 4


def kinetic(ms, vs):
    """(1/2) sum m_i |v_i|^2 for 3-vectors vs."""
    total = 0
    for i in range(3):
        vx, vy, vz = vs[i]
        total += exact(str(ms[i])) * (vx * vx + vy * vy + vz * vz) / 2
    return total


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


qs = [(0, 0, 0), (-1, 0, 0), (1, 0, 0)]
vs = [(0, 0, 0), (0, 0, 1), (0, 0, -1)]


@theorem
def a_rational_start_with_rational_energy_exists():
    """masses 1,1,1, positions (0,0,0),(-1,0,0),(1,0,0), velocities (0,0,0),(0,0,1),(0,0,-1):
    T == 1, U == 5/2, E == -3/2, momentum == 0, L == (0,2,0) -- all rational (W2)."""
    T = kinetic(masses, vs)
    U = pair_U(masses, [q[0] for q in qs])
    momentum = tuple(sum(v[k] for v in vs) for k in range(3))
    L = tuple(sum(cross(qs[i], vs[i])[k] for i in range(3)) for k in range(3))
    return (
        T == 1
        and exact("5/2") == U
        and exact("-3/2") == T - U
        and momentum == (0, 0, 0)
        and L == (0, 2, 0)
    )


# --- 5. sqrt 2 is not a rational square (the nesting warning) ------------------


def squarefree_part(n):
    """The square-free part s of a positive whole number n = s * m * m."""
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


def isqrt_exact(n):
    r = 0
    while (r + 1) * (r + 1) <= n:
        r += 1
    return r


def no_small_solution(bound):
    """True if 2 b^2 is never a perfect square for 1 <= b <= bound."""
    return all(isqrt_exact(2 * b * b) ** 2 != 2 * b * b for b in range(1, bound + 1))


assert no_small_solution(400)
assert squarefree_part(2) == 2
assert squarefree_part(8) == 2
assert squarefree_part(18) == 2


@theorem
def two_is_not_a_rational_square():
    """No rational x has x^2 == 2, so the nested rational boxes about sqrt 2 meet no rational."""
    return sorry(
        "L-descent: if (a/b)^2 == 2 with b > 0 then a^2 == 2 b^2; a is even, then b is even, "
        "an infinite descent. Standard; held here as the join, with the residue check "
        "no_small_solution(400) run above"
    )


# --- joins (no program checks them) --------------------------------------------


@theorem
def the_flux_measure_is_finite():
    """L-flux: for FOR, N lies in the bounded part of the section, so mu(N) < infinity."""
    return sorry(
        "L-flux: gaps >= d give U <= P/d, E < 0 gives bounded speeds, R = S1 with a "
        "nearest gap < a = P/(-E) gives bounded positions, so N is bounded and the flux "
        "measure of a bounded region is finite (md Proposition 3.1)"
    )


@theorem
def the_return_time_and_peak_are_borel():
    """L-meas: N is Borel; the first-return time and the peak are Borel functions."""
    return sorry(
        "L-meas: N is semialgebraic; the first-hitting time of a Borel set by a continuous "
        "flow has Borel sublevel sets, and the peak is a maximum of the continuous R over a "
        "Borel interval (md Proposition 4.1)"
    )
