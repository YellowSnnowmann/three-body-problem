"""Leaf c4-t3-s1-l5: no robust hardness under Herman.

What the program shows (exact arithmetic, no float): finite checks of the hand steps.
  1. First-return map on the recurrent part of a partial injection is injective and returns
     (all 1546 partial injections of 5 points, all 31 non-empty sets C).
  2. Case split of the reduction theorem: for any union K of kinds, a point inside K and one
     outside K have different kinds, so one of them is B or O (all proper non-empty K).
  3. The Euler start (rational, bounded): exact energy, kinetic energy, and the bound KE <= sum m m / d.
  4. Two toys on why the hypotheses are what they are: a translation has an invariant
     full-support measure and no recurrence; a rotation of a finite circle is all recurrent
     (the periodic-orbit variety is admissible and Herman fails on it).
Everything that is the real argument is a named sorry, listed at the foot. The hand proof is
in c4-t3-s1-l5-no-robust-hardness-under-herman.md.

Joins by reading (no program checks them):
  J-L. Liouville for the flow on the level. Textbook, recalled, NOT read.
  J-ADM. That a given invariant variety V carries an invariant Radon measure with full support
       and finite mass on C_S (hypothesis ADM). Hand, per V. Verified (by hand) only for the
       energy level.
  J-T. Herman's reparametrisation keeps the conclusion (c2-m1-c1 section 6). Herman ICM 1998
       section 7.3: NOT read (snippet only, via c2-m1-c1).
  J-LS. Lusin-Souslin (injective Borel image is Borel). Textbook, NOT read.
  J-K. Kinds B, P, O and X as in t3-necessary-semidecidability.md (read).
Sources: c2-m1-c1 (read), t2 Theorem 5 and Corollary 3.1 via r2-g9-t3-bounded-certificate-boundary (read),
r2-g9-t3-hardness-or-collapse sections 2, 3 (read). Moore 1990, Miranda-Ramos 2026: abstracts only,
nothing rests on them.
"""

from fractions import Fraction as Q
from itertools import combinations, permutations

from chemlean import *

# --- 1. First return map, exhaustive on small finite models. ---


def partial_injections(n):
    """All partial injections of range(n) as dicts."""
    pts = list(range(n))
    for k in range(n + 1):
        for dom in combinations(pts, k):
            for img in permutations(pts, k):
                yield dict(zip(dom, img, strict=True))


def recurrent_part(T, n):
    """Points whose forward orbit is defined for ever."""
    out = set()
    for y in range(n):
        z = y
        ok = True
        for _ in range(n + 1):
            if z not in T:
                ok = False
                break
            z = T[z]
        if ok:
            out.add(y)
    return out


@theorem
def the_first_return_map_is_injective_and_returns():
    """For every partial injection T on 5 points and non-empty C: on Lam = {y in C with an
    infinite forward orbit} the first return R is defined, injective, maps Lam into Lam, and
    every point of Lam comes back to itself under some power of R (finite Poincare)."""
    n = 5
    for T in partial_injections(n):
        X = recurrent_part(T, n)
        for size in range(1, n + 1):
            for C in combinations(range(n), size):
                Cs = set(C)
                lam = X & Cs
                R = {}
                for z in lam:
                    w = T[z]
                    while w not in Cs:
                        w = T[w]
                    R[z] = w
                if not all(R[z] in lam for z in lam):
                    return False
                if len(set(R.values())) != len(lam):
                    return False
                for z in lam:
                    w = R[z]
                    for _ in range(len(lam) + 1):
                        if w == z:
                            break
                        w = R[w]
                    else:
                        return False
    return True


# --- 2. The case split of the reduction theorem. ---

KINDS = ("B", "P", "O")


@theorem
def a_point_in_K_and_a_point_outside_K_have_different_kinds_one_of_them_B_or_O():
    """K a union of kinds, proper and non-empty. kind(f(n)) in K, kind(f(n')) not in K. They differ,
    and two different kinds from {B, P, O} cannot both be P, so one is B or O."""
    for r in (1, 2):
        for K in combinations(KINDS, r):
            for a in K:
                for b in (k for k in KINDS if k not in K):
                    if a == b or not (a in ("B", "O") or b in ("B", "O")):
                        return False
    return True


# --- 3. The Euler start, exact. ---


@theorem
def the_euler_start_has_exact_energy_and_a_kinetic_bound():
    """Equal masses 1, G = 1, gaps 5, 5, 10, speeds 1/2 for bodies 1 and 3, body 2 at rest.
    KE = 1/4, U = 1/5 + 1/5 + 1/10 = 1/2, E = KE - U = -1/4. For d = 5 the bound
    KE = E + U <= u_d = (sum of m_i m_j) / d = 3/5 holds, so speeds are at most sqrt(2 u_d)."""
    ke = Q(1, 2) * (Q(1, 2) ** 2 + Q(1, 2) ** 2)
    u = Q(1, 5) + Q(1, 5) + Q(1, 10)
    e = ke - u
    u_d = Q(3, 5)
    return ke == Q(1, 4) and u == Q(1, 2) and e == Q(-1, 4) and ke <= u_d


# --- 4. Toys on the hypotheses. ---


@theorem
def a_translation_has_a_full_support_invariant_measure_and_no_recurrence():
    """T x = x + 1 on the window 0..199 (counting measure is invariant and charges every point),
    yet no point returns. So an invariant full-support measure alone gives no recurrence. What
    the lemma uses is: the orbit visits a set C of FINITE mass infinitely often."""
    window = range(200)
    return not any((x + k) == x for x in window for k in range(1, 50))


@theorem
def a_rotation_of_a_finite_circle_is_all_recurrent():
    """T x = x + 1 mod 20: every point returns, the nonwandering set is the whole circle. This is
    the model of V = the circle of the rational Euler start: admissible, and Herman fails on it."""
    n = 20
    return all(any((x + k) % n == x for k in range(1, n + 1)) for x in range(n))


# --- 5. The real steps, not shown. ---


@theorem
def liouville_keeps_the_measure_of_the_level():
    return sorry("J-L: textbook, as c2-m1-c1 F3; NOT read")


@theorem
def the_energy_level_is_admissible():
    return sorry("J-ADM for V = the energy level: smooth positive density, finite mass on C_S (compact). Hand, md section 2")


@theorem
def levels_of_first_integrals_are_admissible():
    return sorry("J-ADM for the joint level of E and L and the centre of mass: Leray measure is invariant. Finite mass on C_S near singular points of the level is NOT shown. md section 6")


@theorem
def lemma_R_recurrence_for_B_or_O_open_pieces():
    return sorry("Lemma R: hand proof in md section 3 (integer times, first return map, finite Poincare). Needs J-L, J-ADM, J-LS. Not coded beyond the finite toys")


@theorem
def herman_reparametrisation_keeps_the_conclusion():
    return sorry("J-T: c2-m1-c1 section 6; new time grows because phi_e is bounded on the compact K_S (md section 4); Herman's text NOT read")


@theorem
def the_main_theorem():
    """Under Herman on the admissible class A_H, no start of kind B or O is robust, and every
    reduction with all targets robust forces a failure of Herman."""
    return (
        the_first_return_map_is_injective_and_returns()
        and a_point_in_K_and_a_point_outside_K_have_different_kinds_one_of_them_B_or_O()
        and liouville_keeps_the_measure_of_the_level()
        and the_energy_level_is_admissible()
        and herman_reparametrisation_keeps_the_conclusion()
        and lemma_R_recurrence_for_B_or_O_open_pieces()
    )
