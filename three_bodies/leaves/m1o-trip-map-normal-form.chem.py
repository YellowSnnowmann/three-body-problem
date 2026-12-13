"""Exact checks for the lemma m1o-trip-map-normal-form (node M1 of LEAF_B.md).

Joins by reading (no program checks them; hand proofs are in m1o-trip-map-normal-form.md):
  1. The torque formulas s'/(3c) = T2/R^3 + lam T3/(2 R^4) are READ from note 105 section 1
     (and the Kepler time mean is recomputed here). That they are the right tide is a join by reading.
  2. The S^(3/2-m) size of the integral of R^-m dt is a hand argument (md section 4).
  3. The normal form for the far legs, the phase dependence of the compact phase, and the regularity
     of the next-launch map are named sorries below.
No float is used.
"""

from fractions import Fraction

from chemlean import *

# --------------------------------------------- exact time means over one Kepler period
# Polynomials in (cos E, sin E) are dicts {(i, j): coef}. Time weight is (1 - e cos E) dE / 2 pi.


def dfact(n):
    r = 1
    while n > 1:
        r *= n
        n -= 2
    return r


def moment(i, j):
    """Mean over E in [0, 2 pi) of cos^i sin^j: zero unless i and j are even, else (i-1)!!(j-1)!!/(i+j)!!."""
    if i % 2 or j % 2:
        return Fraction(0)
    return Fraction(dfact(i - 1) * dfact(j - 1), dfact(i + j))


def pmul(p, q):
    r = {}
    for (a, b), x in p.items():
        for (c, d), y in q.items():
            r[(a + c, b + d)] = r.get((a + c, b + d), 0) + x * y
    return r


def padd(p, q, k=1):
    r = dict(p)
    for key, v in q.items():
        r[key] = r.get(key, 0) + k * v
    return r


def pscale(p, k):
    return {key: k * v for key, v in p.items()}


def kepler_mean(p, e):
    """Time mean over one period of the polynomial p in (cos E, sin E)."""
    return sum(v * moment(*key) for key, v in pmul(p, {(0, 0): Fraction(1), (1, 0): -e}).items())


E35 = Fraction(3, 5)  # e = 3/5, so sqrt(1 - e^2) = 4/5 is rational; a = 1


def orbit(e, root):
    """q = (x, y) with x = cos E - e, y = root * sin E, root = sqrt(1 - e^2)."""
    return padd({(1, 0): Fraction(1)}, {(0, 0): -e}), {(0, 1): root}


def torques(e, root, N):
    """z components of T2(q, N) and T3(q, N), the time means (note 105 section 1). Planar N = (Nx, Ny)."""
    x, y = orbit(e, root)
    qN = padd(pscale(x, N[0]), pscale(y, N[1]))
    qq = padd(pmul(x, x), pmul(y, y))
    cz = padd(pscale(x, N[1]), pscale(y, N[0]), -1)  # (q x N)_z = x Ny - y Nx
    t2 = pmul(qN, cz)
    t3 = pmul(padd(pscale(pmul(qN, qN), 5), qq, -1), cz)
    return kepler_mean(t2, e), kepler_mean(t3, e)


N0 = (Fraction(3, 5), Fraction(4, 5))


@theorem
def quadrupole_mean_matches_the_secular_spin_rate():
    """The mean z torque of T2 is (5/2) a^2 e^2 (N.P)(N.Q) = 54/125 at e = 3/5, N = (3/5, 4/5)
    (the formula of m1o-reentry-same-pair-gap-floor section 5, recomputed here from the moments)."""
    t2, _ = torques(E35, Fraction(4, 5), N0)
    return t2 == Fraction(5, 2) * E35 * E35 * N0[0] * N0[1] and t2 == Fraction(54, 125)


@theorem
def octupole_secular_torque_does_not_vanish():
    """The mean z torque of T3 is -498/625, not zero, at e = 3/5, N = (3/5, 4/5). With lam = alpha - beta
    nonzero the octupole spin rate lam T3/2 is nonzero, so the next multipole has a nonzero secular effect.
    This is the term that fixes the exponent of the remainder (md section 4)."""
    _, t3 = torques(E35, Fraction(4, 5), N0)
    return t3 == Fraction(-498, 625) and t3 != 0


@theorem
def octupole_mean_is_not_a_multiple_of_the_quadrupole_mean():
    """At a second unit outer direction N = (5/13, 12/13) the pair (T2, T3) is not proportional to the pair at
    N = (3/5, 4/5), so no single rescaling of the quadrupole term can absorb the octupole term (md section 4)."""
    a2, a3 = torques(E35, Fraction(4, 5), N0)
    b2, b3 = torques(E35, Fraction(4, 5), (Fraction(5, 13), Fraction(12, 13)))
    return a2 * b3 - a3 * b2 != 0


# --------------------------------------------- exponent counting (md section 4)


@theorem
def order_of_the_far_leg_effect_of_multipole_j():
    """The multipole of order j has torque weight R^-(j+1). Its integral over a leg that lives at R >= S for
    a time of order S^(3/2) is of order S^(3/2 - (j+1)) = S^-(j - 1/2). So j = 2 gives S^-3/2 and j = 3
    gives S^-5/2 (md section 4)."""
    return all(Fraction(3, 2) - (j + 1) == -(Fraction(2 * j - 1, 2)) for j in range(2, 12)) and Fraction(
        3, 2
    ) - 3 == Fraction(-3, 2) and Fraction(3, 2) - 4 == Fraction(-5, 2)


@theorem
def truncation_after_multipole_k_leaves_order_k_plus_half():
    """Keep multipoles j <= k. The first omitted one is j = k + 1, of order S^-(k + 1/2). The claimed
    remainder S^-(k+1) is smaller than this by S^-1/2, for every k >= 2. So the claimed exponent is
    too strong by 1/2 whenever the multipole k + 1 has a nonzero secular part (md section 4)."""
    return all(-(Fraction(2 * (k + 1) - 1, 2)) == -(k + Fraction(1, 2)) and -(k + Fraction(1, 2)) > -(k + 1) for k in range(2, 12))


@theorem
def oscillatory_boundary_term_is_of_order_s_minus_3():
    """By parts, the oscillatory part of the quadrupole contributes the boundary term w G at R = S, of
    order S^-3 (m1o-reentry-same-pair-gap-floor, Lemma AV). That is smaller than S^-5/2 by S^-1/2, so
    the near-identity map can be of order S^-3 and cannot absorb the S^-5/2 secular term (md section 4)."""
    return Fraction(-3) < Fraction(-5, 2) and Fraction(-5, 2) - Fraction(-3) == Fraction(1, 2)


# ---------------------------------------------------------------------- what is not shown


@theorem
def far_leg_normal_form_to_every_order():
    """The corrected statement N_k of md section 6: for the launch-to-re-entry map F there are analytic
    Psi_k = id + O(S^-3) and a reduced map F0_k, the time map of the averaged multipole tides j <= k,
    with remainder O(S^-(k + 1/2)) uniformly on K_ret. Only the spin part at k = 2 is argued (md section 5)."""
    return sorry("averaging to every order with explicit exponent over a leg of length S^(3/2); md section 5")


@theorem
def compact_phase_is_not_removable_by_averaging():
    """The compact phase from the inbound crossing to the next outward crossing reaches R of order of the
    outer pericentre, which does not grow with S. The limit S -> infinity map is the parabolic
    scattering map of the pair, and it is not shown here to depend on the inner phase (md section 3)."""
    return sorry("the parabolic scattering map of the pair depends on the inner phase at order one; md section 3")


@theorem
def next_launch_map_regularity():
    """The next outward crossing of R = S can appear or disappear at a tangency, so T is not continuous
    on all of K (s2-transversal-exit-section, read). An analytic Psi on K needs the domain restricted to
    an open set where the crossing is transversal and the label is stable (md section 2)."""
    return sorry("domain of T: the open set of transversal next crossings with the same pair nearest")
