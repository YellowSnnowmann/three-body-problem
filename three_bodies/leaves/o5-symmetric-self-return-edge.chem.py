"""Exact checks for the lemma o5-symmetric-self-return-edge (serves O3).

Joins by reading (no program checks them; the proofs are in o5-symmetric-self-return-edge.md):
  1. That the three-body field commutes with reflections and with equal-mass relabelling, so
     S = (reflection, time reversal, optional swap) maps orbits to orbits (md section 2).
  2. That the limit Z of a parabolic leg exists (note 41 section 2) and that S acts on it as
     computed below (md section 3).
  3. Everything about the passage P, the derivative test and existence of a solution (md 5, 6).
No float is used.
"""

from fractions import Fraction
from itertools import permutations

from chemlean import *


def cr(a, b):
    return a[0] * b[1] - a[1] * b[0]


RAD = {(3, 4): 5, (5, 12): 13, (8, 15): 17}


def pair_A(q, u, kap):
    """A = u x (s n) - kap q / r, with s = q x u."""
    s = cr(q, u)
    r = RAD[(abs(q[0]), abs(q[1]))]
    return s, [s * u[1] - kap * Fraction(q[0], r), -s * u[0] - kap * Fraction(q[1], r)]


SAMPLES = [
    ([3, 4], [Fraction(1, 2), Fraction(-1, 3)]),
    ([5, 12], [Fraction(-1, 5), Fraction(1, 2)]),
    ([8, 15], [Fraction(1, 4), Fraction(1, 7)]),
    ([-3, 4], [Fraction(2, 3), Fraction(1, 5)]),
]


def refl(a):
    """reflection about the x axis"""
    return [a[0], -a[1]]


@theorem
def plain_reflection_with_time_reversal_fixes_s_and_reflects_A():
    """Class 1 (md section 3). (q,u) -> (refl q, -refl u): s unchanged, A -> refl A.
    Fixed Z needs A on the axis."""
    for q, u in SAMPLES:
        for kap in (Fraction(1), Fraction(5, 2)):
            s, A = pair_A(q, u, kap)
            s2, A2 = pair_A(refl(q), [-x for x in refl(u)], kap)
            if s2 != s or A2 != refl(A):
                return False
    return True


@theorem
def swap_reflection_time_reversal_fixes_s_and_negates_reflected_A():
    """Class 2, equal pair (md section 3). q -> -refl q, u -> +refl u (swap, reflection, time
    reversal): s unchanged, A -> -refl A. Fixed Z needs A perpendicular to the axis."""
    for q, u in SAMPLES:
        for kap in (Fraction(1), Fraction(5, 2)):
            s, A = pair_A(q, u, kap)
            s2, A2 = pair_A([-x for x in refl(q)], refl(u), kap)
            if s2 != s or A2 != [-x for x in refl(A)]:
                return False
    return True


@theorem
def mirror_isosceles_pair_has_zero_spin_so_no_safe_leg():
    """Refutation of the isosceles candidate (md section 4). Bodies 1,2 mirror images across the
    y axis give q = (2x, 0), u = (2x', 0), so s = q x u = 0 on every state of an orbit invariant
    under swap-reflection. s = 0 forces |A| = kappa, eccentricity 1, pericentre 0 < d."""
    for x, xd in [(Fraction(1, 2), Fraction(3, 7)), (Fraction(5, 3), Fraction(-2, 5))]:
        if cr([2 * x, 0], [2 * xd, 0]) != 0:
            return False
    return True


@theorem
def collinear_pair_has_zero_spin():
    """Same for the collinear (Euler axis) class: all positions and velocities on one line."""
    return cr([Fraction(3, 2), 0], [Fraction(-7, 5), 0]) == 0


@theorem
def reversible_flow_model_is_closed_by_the_symmetric_passage():
    """Finite model of md section 2. S an involution, F a bijection with F^-1 = S F S. Then
    S F is an involution. Checked on all pairs (S, G) of involutions of 5 points, F = S G."""
    n = 5
    idx = range(n)
    invs = [p for p in permutations(idx) if all(p[p[i]] == i for i in idx)]
    for S in invs:
        for G in invs:
            F = tuple(S[G[i]] for i in idx)
            Finv = [0] * n
            for i in idx:
                Finv[F[i]] = i
            if tuple(Finv) != tuple(G[S[i]] for i in idx):
                return False
    return True


@theorem
def existence_of_a_matched_symmetric_orbit():
    """Open: a bi-parabolic S-symmetric safe orbit with Z in the fixed set of S (two equations in
    the two free parameters of the slice at fixed E, L)."""
    return sorry("zero of (beta_inf, A_perp) on the symmetric slice, with floor d")


@theorem
def sign_test_of_note_143_section_7_for_the_cycle():
    """Open: F(psi) = outgoing binding of P(0, z0, psi) takes positive values near psi0."""
    return sorry("positive values of F near the reference phase for the found orbit")


@theorem
def interval_certificate_of_the_orbit():
    """Open: interval enclosure of the orbit, the stable-manifold tail, and a Miranda test."""
    return sorry("validated tail of a parabolic leg (note 41 (2), leaf r1) and a Miranda box")
