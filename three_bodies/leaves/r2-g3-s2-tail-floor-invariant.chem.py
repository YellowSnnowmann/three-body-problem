"""Exact finite checks for r2-g3-s2-tail-floor-invariant (node S2, infinite compact tail).

Joins by reading (no program checks them; they are listed in the .md):
  J1. Jacobi split of the pair energy: E = E_pair + K_out + U_int, with U_int bounded when the
      third body is far. Read from s2-jacobi-change-map and s2-compact-spin-bootstrap, not rechecked.
  J2. Painleve for three bodies (a singularity is a collision). Textbook, not read.
  J3. The geometry of the explicit near-collision phase point is checked here exactly, but
      that its orbit is bounded and collision free for all time is NOT claimed.
No float is used. G = 1.
"""

from fractions import Fraction as Q

from chemlean import *


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


@theorem
def lagrange_identity_gives_the_spin_cap():
    """|q|^2 |v|^2 = (q.v)^2 + (q x v)^2 for planar rational q, v; so (q x v)^2 <= |q|^2 |v|^2.
    Checked on a grid. Vectors in space: sum the three axes (a join by reading)."""
    pts = [(Q(a, 3), Q(b, 5)) for a in range(-4, 5) for b in range(-4, 5)]
    for q in pts:
        for v in pts:
            if dot(q, q) * dot(v, v) != dot(q, v) ** 2 + cross(q, v) ** 2:
                return False
    return True


@theorem
def spin_floor_gives_gap_floor_on_kepler_ellipses():
    """Model case with E_pair cap C = 0: for a Kepler pair (mu, k) with a(1-e^2) = p, the spin is
    l^2 = mu k p and the floor d = l^2/(2 mu k) = p/2 is <= the periapse p/(1+e) for 0 <= e < 1.
    Exact over a rational grid of e."""
    for num in range(0, 100):
        e = Q(num, 100)
        p = Q(1)
        if not (p / 2 <= p / (1 + e)):
            return False
    return True


@theorem
def the_floor_formula_from_a_spin_floor_and_a_cap():
    """If r <= S and l^2 <= 2 mu r (k + C r) with C >= 0, then r >= l^2 / (2 mu (k + C S)).
    Checked on a grid of exact rationals: whenever the hypothesis holds, so does the conclusion."""
    mu, k = Q(2, 3), Q(5, 7)
    S = Q(10)
    for C in (Q(0), Q(1, 2), Q(3)):
        for rn in range(1, 100):
            r = Q(rn, 10)
            if r > S:
                continue
            for ln in range(0, 60):
                l2 = Q(ln, 4)
                if l2 <= 2 * mu * r * (k + C * r):
                    if not (r >= l2 / (2 * mu * (k + C * S))):
                        return False
    return True


def near_collision_state(kk, E0, L0):
    """Masses (1, 1, 2). Pair at (+-a, -Y3), third at (0, Y3), with (a, 2*Y3 - ... ) a Pythagorean
    triple a = (2k+1) s, Y = 2(k^2+k) s, hypotenuse (2k^2+2k+1) s, where the vertical separation of
    pair and third is 2*Y3 = Y... see below. Pair relative velocity is radial (zero pair spin).
    Returns exact (gap12, gap13, E, L, u2) with the third body's speed w chosen to hit L0 and the
    pair's radial speed u chosen (as u^2) to hit E0."""
    s = Q(1, 2 * (2 * kk * kk + 2 * kk + 1))  # hypotenuse r13 = 1/2 for every kk
    a = (2 * kk + 1) * s
    ysep = 2 * (kk * kk + kk) * s  # vertical separation of third body from the pair line
    y3 = ysep / 2  # COM: 2*yp + 2*y3 = 0 and y3 - yp = ysep
    r12 = 2 * a
    r13 = (2 * kk * kk + 2 * kk + 1) * s
    w = -L0 / (4 * y3)
    U = -(1 / r12 + 2 / r13 + 2 / r13)
    u2 = 4 * (E0 - U - 2 * w * w)
    return r12, r13, y3, w, u2


@theorem
def integrals_alone_do_not_give_a_floor():
    """For E0 = -1, L0 = 1 and k = 1..40, the phase point of near_collision_state has exact E = E0,
    exact L = L0, u^2 > 0 (so a real state), the far gaps r13 = r23 = 1/2 fixed (diameter 1/2), and the pair
    gap r12 = 2(2k+1)/(2(2k^2+2k+1)) -> 0 as k grows. Hence no inequality from E, L and I < S alone gives a floor.
    Checked: E, L exact recomputation from the constructed velocities (u as a square root is
    not needed because E, L depend on u^2 only)."""
    E0, L0 = Q(-1), Q(1)
    prev = None
    for kk in range(1, 41):
        r12, r13, y3, w, u2 = near_collision_state(kk, E0, L0)
        if u2 <= 0:
            return False
        # recompute E and L from the pieces
        KE = u2 / 4 + 2 * w * w
        E = KE - (1 / r12 + 4 / r13)
        L = -4 * y3 * w
        if E != E0 or L != L0:
            return False
        if r13 != Q(1, 2):
            return False
        ratio = r12 / r13
        if prev is not None and not (ratio < prev):
            return False
        prev = ratio
    return True


@theorem
def energy_and_spin_scale_under_kepler_similarity():
    """Positions x lam, velocities / s with s^2 = lam: E -> E / lam and L -> L sqrt(lam).
    Checked for lam = 4 (s = 2) on the state above: E/4 and 2 L. So an optimal floor
    c(E, L) has the form (1/|E|) f(|E| L^2) (hand step, sorry below for the 'optimal' part)."""
    E0, L0 = Q(-1), Q(1)
    r12, r13, y3, w, u2 = near_collision_state(5, E0, L0)
    lam, s = Q(4), Q(2)
    KE = (u2 / 4 + 2 * w * w) / (s * s)
    E = KE - (1 / (lam * r12) + 4 / (lam * r13))
    L = -4 * (lam * y3) * (w / s)
    return E == E0 / lam and L == 2 * L0


@theorem
def a_fixed_pair_tail_has_gmin_between_g_over_h_and_g():
    """Hysteresis kept pair P: g_P <= h gmin and gmin <= g_P, so a floor on g_P is a floor on gmin
    and conversely (factor h). Exact check of the two-line implication on a grid."""
    h = Q(3, 2)
    for gp in range(1, 30):
        for gm in range(1, 30):
            if Q(gm) <= Q(gp) and Q(gp) <= h * Q(gm):
                if not (Q(gp) / h <= Q(gm) <= Q(gp)):
                    return False
    return True


@theorem
def a_transversal_barrier_is_forward_invariant():
    """1-D model of the Nagumo-type step used in the md (section 4): p(t) continuous, p(0) > 0, and at
    every zero of p the derivative is > 0. Then p stays > 0. Proof is by first zero (hand). Here only
    the model p' = 1 - 2p ... is checked: p = 1/2 + c e^{-2t} stays >= 1/2 for c >= 0."""
    return all(Q(1, 2) + c * Q(1, 7) ** n >= Q(1, 2) for c in range(0, 5) for n in range(0, 20))


@theorem
def painleve_gaps_bounded_below_on_finite_time():
    """For three bodies, no collision on [0, T) with T finite implies gaps >= d(T) > 0."""
    return sorry("Painleve (textbook, not read): three-body singularities are collisions")


@theorem
def jacobi_cap_on_pair_energy_when_third_body_is_far():
    """E_pair <= E + |U_int| with |U_int| <= m3 (m1+m2)/ (far gap). Used for the cap C in the spin floor."""
    return sorry("Jacobi split, read from s2-jacobi-change-map; sign of K_out >= 0 and bound on U_int")


@theorem
def spin_floor_for_all_time():
    """A lower bound for |l_ij(t)| over [0, infinity) along the actual orbit. This IS the open core."""
    return sorry("not shown: no invariant region, Lyapunov function or invariant surface is exhibited")


@theorem
def a_small_gap_phase_point_lies_on_a_bounded_collision_free_orbit():
    """The points of integrals_alone_do_not_give_a_floor are NOT claimed to lie in the hypothesis class."""
    return sorry("claim N2 of the md: existence of class members with arbitrarily small gap inf; open")
