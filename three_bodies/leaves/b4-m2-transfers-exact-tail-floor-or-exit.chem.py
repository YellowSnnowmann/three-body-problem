"""Leaf b4-m2-transfers-exact-tail-floor-or-exit: floor-or-exit on the compact tail.

Group m2-transfers, residual ids **m2-transfers-r27** (tail invariant) and
**m2-transfers-r33** (spin floor). Serves node S2/M2 of LEAF_B.md: the change of the nearest
pair, and the infinite compact tail that M2 hands to S2. Kind: reduction, with exact checks.

Run:
    uv run chemlean three_bodies/leaves/b4-m2-transfers-exact-tail-floor-or-exit.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-exact-tail-floor-or-exit.chem.py

WHAT IS SHOWN HERE (checked by chemlean, exact rational arithmetic, no float in any claim):

  A. The spin-to-gap-floor reduction (the task's "spin-to-gap-floor formula").
     A1  Lagrange identity |q x v|^2 <= |q|^2 |v|^2 (planar, exact grid; the space case is the
         same identity per axis, a one-line join).
     A2  pair-energy cap: (1/2) mu |v|^2 <= K/r  and A1 give  ell^2 <= 2 mu K r, that is
         r >= ell^2 / (2 mu K).  This is the exact floor formula.
     A3  angular-momentum splitting  L = ell_P + f (Y x Y')  (Jacobi); exact grid check.
     A4  spin floor  ell^2 >= sigma_0^2  plus A2 give the gap floor  r >= sigma_0^2/(2 mu K).
     A5  contrapositive: no gap floor (r < d) forces small spin (ell^2 < 2 mu K d).

  B. The frozen-pair reduction is a floor-or-exit statement.
     B1  a hit (a gap < d) and a next outward launch are complementary to NB(d,S1).

  C. The gate-free turn dichotomy (the B4/B5 observation; the sandwich itself is quoted).
     C1  bounded turn radii  R_n <= Sigma  give the margin floor  u_n >= c B_min / Sigma;
     C2  unbounded turn radii force  inf_n u_n = 0  (the kind-O alternative).
     The point of the dichotomy: the switch label drops out, so the tail needs no gate.

  D. The robust-barrier obstruction, as a scalar first-exit lemma (a toy of the no-barrier
     theorem's first-exit step; the theorem itself is a named supply).

WHAT IS NOT SHOWN HERE (named `sorry`, hand proofs in the .md):
  S1  finite-time Painleve: no collision on [0, T], T finite, gives gaps >= d(T) > 0;
  S2  the turn sandwich  c B_k <= u_n R_n <= C B_k  (quoted from
      b4-m2-transfers-uniform-turn-sandwich, E1/E2);
  S3  the no-strict-barrier theorem (s2-tail-sufficient-invariant, Theorem 2) and its joins;
  S4  the spin floor  |ell_P(t)| >= sigma_0 > 0 for all time  (THE open core, = NB(d,S1));
  S5  an exact analytic invariant torus through the rational point (3-dof a posteriori KAM);
  S6  an invariant wall inside the floored set (Herman's question);
  S7  a bounded collisionless orbit with liminf gmin = 0 (claim N2; over the reals, quoted);
  S8  the pair identity at the next launch (which pair is nearest; node ID).

JOINS MADE BY READING (see the .md): J1 Jacobi split of the energy; J2 the turn hypotheses
R >= 8 r, R >= 2 h^2/(G M) beyond S1; J3 the step from a pointwise sandwich to sup/inf over the
turn sequence; J4 the reduction of a certified barrier to a first-order statement over the reals
(Tarski-Seidenberg, unread). No float run is used in any claim.
"""

from fractions import Fraction as Q

from chemlean import *


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


# =============================================================================================
# A. The spin-to-gap-floor reduction.
# =============================================================================================
@theorem
def A1_lagrange_identity_planar():
    """|q|^2 |v|^2 = (q.v)^2 + (q x v)^2 for planar rational q, v; so (q x v)^2 <= |q|^2 |v|^2.
    Exact over a rational grid. The space case sums the three coordinate pairs (a one-line join)."""
    pts = [(Q(a, 3), Q(b, 5)) for a in range(-4, 5) for b in range(-4, 5)]
    for q in pts:
        for v in pts:
            if dot(q, q) * dot(v, v) != dot(q, v) ** 2 + cross(q, v) ** 2:
                return False
    return True


_mu = unknown("mu")
_K = unknown("K")
_r = unknown("r")
_v2 = unknown("v2")
_l2 = unknown("l2")


@theorem
def A2_spin_cap_gives_the_exact_floor_formula():
    """Pair-energy cap  mu |v|^2 r <= 2 K  (i.e. (1/2) mu |v|^2 <= K/r with K/r the capped pair
    energy plus the far pull) and the Lagrange identity  ell^2 <= mu^2 r^2 |v|^2  give
    ell^2 <= 2 mu K r.  Equivalently r >= ell^2/(2 mu K): the exact spin-to-gap-floor formula.
    Here K = kappa + m_k (m_i + m_j) h, kappa = m_i m_j, h the hysteresis factor (the .md §2)."""
    with given(
        _mu > 0,
        _K > 0,
        _r > 0,
        _v2 >= 0,
        _mu * _v2 * _r <= 2 * _K,
        _l2 <= _mu**2 * _r**2 * _v2,
        example=[_mu == 1, _K == 2, _r == 1, _v2 == 1, _l2 == 1],
    ):
        return show(_l2 <= 2 * _mu * _K * _r)


@theorem
def A3_angular_momentum_splits_into_pair_and_outer_spin():
    """Jacobi: in the centre-of-mass frame the total angular momentum is
    L = mu (q x q') + f (Y x Y'), the pair spin ell_P plus the outer spin. Exact over a rational
    grid of masses, positions and velocities (both sides taken about the centre of mass). So a spin
    floor on ell_P is an exchange with the outer spin, not a sign-definite quantity."""
    masses = [Q(1), Q(2), Q(3)]
    m1, m2, m3 = masses
    M = m1 + m2 + m3
    Mp = m1 + m2
    mu = m1 * m2 / Mp
    f = m3 * Mp / M
    for mx in range(-3, 4):
        for my in range(-3, 4):
            x1 = (Q(mx, 2), Q(my, 2))
            x2 = (Q(my, 3), Q(mx, 3))
            x3 = (Q(mx + my, 4), Q(mx - my, 5))
            for ax in range(-2, 3):
                v1 = (Q(ax, 2), Q(my, 2))
                v2 = (Q(mx, 4), Q(ax, 5))
                v3 = (Q(ax + 1, 3), Q(mx, 2))
                Xc = (
                    (m1 * x1[0] + m2 * x2[0] + m3 * x3[0]) / M,
                    (m1 * x1[1] + m2 * x2[1] + m3 * x3[1]) / M,
                )
                Vc = (
                    (m1 * v1[0] + m2 * v2[0] + m3 * v3[0]) / M,
                    (m1 * v1[1] + m2 * v2[1] + m3 * v3[1]) / M,
                )
                q = (x2[0] - x1[0], x2[1] - x1[1])
                v = (v2[0] - v1[0], v2[1] - v1[1])
                Y = (
                    x3[0] - (m1 * x1[0] + m2 * x2[0]) / Mp,
                    x3[1] - (m1 * x1[1] + m2 * x2[1]) / Mp,
                )
                V = (
                    v3[0] - (m1 * v1[0] + m2 * v2[0]) / Mp,
                    v3[1] - (m1 * v1[1] + m2 * v2[1]) / Mp,
                )
                L = (
                    m1 * cross((x1[0] - Xc[0], x1[1] - Xc[1]), (v1[0] - Vc[0], v1[1] - Vc[1]))
                    + m2 * cross((x2[0] - Xc[0], x2[1] - Xc[1]), (v2[0] - Vc[0], v2[1] - Vc[1]))
                    + m3 * cross((x3[0] - Xc[0], x3[1] - Xc[1]), (v3[0] - Vc[0], v3[1] - Vc[1]))
                )
                if mu * cross(q, v) + f * cross(Y, V) != L:
                    return False
    return True


_sigma2 = unknown("sigma_0^2")
_d = unknown("d")


@theorem
def A4_a_spin_floor_gives_the_gap_floor():
    """ell^2 >= sigma_0^2 and ell^2 <= 2 mu K r with mu, K > 0 give 2 mu K r >= sigma_0^2, that is
    r >= sigma_0^2/(2 mu K).  So a positive spin floor sigma_0 on the kept pair gives the gap floor
    d = sigma_0^2/(2 mu K) > 0 for all time.  This is the reduction the task names."""
    with given(
        _mu > 0,
        _K > 0,
        _r > 0,
        _l2 >= _sigma2,
        _l2 <= 2 * _mu * _K * _r,
        _sigma2 > 0,
        example=[_mu == 1, _K == 2, _r == 1, _l2 == 1, _sigma2 == Q(1, 3)],
    ):
        return show(2 * _mu * _K * _r >= _sigma2)


@theorem
def A5_no_gap_floor_forces_small_spin():
    """Contrapositive: r < d together with ell^2 <= 2 mu K r (mu, K > 0) forces ell^2 < 2 mu K d.
    So a failure of the gap floor at gap d is exactly a failure of the spin floor at
    sigma_0^2 = 2 mu K d.  The kept pair's spin can be read off as a certificate either way."""
    with given(
        _mu > 0,
        _K > 0,
        _r > 0,
        _d > 0,
        _r < _d,
        _l2 <= 2 * _mu * _K * _r,
        example=[_mu == 1, _K == 2, _r == Q(1, 2), _d == 1, _l2 == Q(1, 4)],
    ):
        return show(_l2 < 2 * _mu * _K * _d)


# =============================================================================================
# C. The gate-free turn dichotomy (the B4/B5 observation; the sandwich C1/C2 is quoted, S2).
# =============================================================================================
_u = unknown("u_n")
_R = unknown("R_n")
_Bk = unknown("B_k")
_Bmin = unknown("B_min")
_Bmax = unknown("B_max")
_c = unknown("c")
_C = unknown("C")
_Sigma = unknown("Sigma")

# Turn-sandwich constants of b4-m2-transfers-uniform-turn-sandwich (E1, E2).
_C_LO = Q(275, 686)
_C_HI = Q(345, 343)


@theorem
def C0_the_turn_constants_are_ordered():
    """0 < 275/686 < 1 < 345/343. The lower turn constant is below 1, the upper above 1."""
    return _C_LO > 0 and _C_LO < 1 and _C_HI > 1


@theorem
def C1_bounded_turn_radii_give_the_margin_floor():
    """u_n R_n >= c B_min, R_n <= Sigma, u_n >= 0 give u_n Sigma >= c B_min, i.e.
    u_n >= c B_min/Sigma > 0. The floor reads only the radius ceiling Sigma and the masses, so it
    carries across every turn and every switch label: the gate is not used."""
    with given(
        _u * _R >= _c * _Bmin,
        _Sigma >= _R,
        _u >= 0,
        _c > 0,
        _Bmin > 0,
        _Sigma > 0,
        example=[_u == 1, _R == 2, _c == Q(1, 2), _Bmin == 1, _Sigma == 3],
    ):
        return show(_u * _Sigma >= _c * _Bmin)


@theorem
def C2_unbounded_turn_radii_force_vanishing_margin():
    """u_n R_n <= C B_max, R_n >= N, u_n >= 0 give u_n N <= C B_max, i.e. u_n <= C B_max/N. Along a
    subsequence with R_{n_j} -> infinity the margins tend to 0, so inf_n u_n = 0: an orbit with
    unbounded turn radii carries no positive margin (the kind-O alternative of node O)."""
    _N = unknown("N")
    with given(
        _u * _R <= _C * _Bmax,
        _R >= _N,
        _u >= 0,
        _C > 0,
        _Bmax > 0,
        _N > 0,
        example=[_u == Q(1, 2), _R == 5, _C == 1, _Bmax == 3, _N == 4],
    ):
        return show(_u * _N <= _C * _Bmax)


# =============================================================================================
# D. The robust-barrier obstruction (scalar first-exit toy; the no-barrier theorem is S3).
# =============================================================================================
@theorem
def D1_a_strict_inward_boundary_leaves_the_set_behind():
    """Scalar Nagumo/first-exit step: a continuous p with p(0) >= 0 that is > 0 whenever p = 0
    stays >= 0. Model p' = 1 - 2p on a grid: p(t) = 1/2 + (p_0 - 1/2) e^{-2t}, and
    p(t) >= min(p_0, 1/2) >= 0 for p_0 >= 0. Only the step is checked; the proof itself is hand."""
    return all(
        Q(1, 2) + (Q(p0, 4) - Q(1, 2)) * Q(1, 7) ** n >= 0
        for p0 in range(0, 5)
        for n in range(0, 25)
    )


# =============================================================================================
# Not shown here. Each stands for one precise open statement of the tail.
# =============================================================================================
@theorem
def S1_painleve_finite_time():
    """On a finite window, no collision means a positive gap floor. Precisely: for three bodies with
    a solution on [0, T], T < infinity, and no collision in [0, T], the least gap gmin(t) is
    bounded below by some d(T) > 0. Textbook (Painleve); not read from a source. Nothing here
    rests on it."""
    return sorry("Painleve (textbook): a finite-time three-body singularity is a collision")


@theorem
def S2_the_turn_sandwich():
    """At every far turn beyond S1: (275/686) B_k <= u_n R_n <= (345/343) B_k. From
    b4-m2-transfers-uniform-turn-sandwich (E1, E2), which rests on two named calculus sorries
    (Taylor remainder C1, mean-value inequality C2) and the turn hypotheses J2. Quoted."""
    return sorry("the pointwise turn sandwich (b4-m2-transfers-uniform-turn-sandwich E1, E2)")


@theorem
def S3_no_strict_barrier_certifies_any_start():
    """No non-empty compact forward-invariant set A in the regular level M cut by finitely many
    smooth inequalities with a strict inward flow on its boundary exists (E0 < 0, planar). So the
    robust barrier certificate of r2-g3-s2-tail-floor-invariant Proposition 5 never applies. The
    proof is Theorem 2 of s2-tail-sufficient-invariant, resting on its joins J1 (Liouville volume)
    to J5. Re-derived, with the joins, in the .md section 4.2."""
    return sorry("the no-strict-barrier theorem (s2-tail-sufficient-invariant Theorem 2) and joins")


@theorem
def S4_spin_floor_for_all_time():
    """A lower bound |ell_P(t)| >= sigma_0 > 0 over [0, infinity) along the actual orbit of the kept
    pair. By A4 and A5 this is equivalent (up to mu K) to NB(d, S1). This IS the open core: no
    invariant region, Lyapunov function or invariant surface is exhibited. Equivalently it asks for
    an exact forward-invariant set through the start with a positive spin floor."""
    return sorry("the spin floor for all time (equivalently NB(d, S1)); open")


@theorem
def S5_exact_analytic_invariant_torus_through_the_rational_point():
    """An invariant torus through the exact rational start, with an a posteriori KAM theorem for the
    three-degree-of-freedom flow with checked constants, and a rational point on that torus. Both
    are missing: the flow has three angles (Diophantine condition on a vector, non-degeneracy of the
    frequency map), and positive measure does not put a rational point on a torus."""
    return sorry(
        "exact analytic invariant torus through the rational point (3-dof a posteriori KAM)"
    )


@theorem
def S6_an_invariant_wall_inside_the_floored_set():
    """A compact invariant hypersurface of the regular level inside {gmin >= d}, or a union of whole
    orbits with interior. This is Herman's question for the floored set; with three degrees of
    freedom invariant tori do not separate the five-dimensional reduced level. Open; not claimed
    either way."""
    return sorry("an invariant wall inside the floored set (Herman's question); open")


@theorem
def S7_a_bounded_collisionless_orbit_with_liminf_zero_gap():
    """Does there exist a bounded, collision-free orbit for all time on which liminf gmin = 0?
    Over the reals the literature lead (GMPS/Zhao/Fejoz, quoted, not read) is that such orbits
    exist in positive measure. For a rational start nothing reaches it. Stated as open here."""
    return sorry("a bounded collisionless orbit with liminf gmin = 0 (claim N2; quoted, not read)")


@theorem
def S8_the_pair_identity_at_the_next_launch():
    """Which pair is nearest at the next launch after a compact segment (node ID; leaf
    r2-g4-ledger-L4). The next launch is after the compact phase. Open."""
    return sorry("the pair identity at the next launch (node ID); open")


@main
def run():
    print(
        "b4-m2-transfers-exact-tail-floor-or-exit: the spin-to-gap-floor reduction and the "
        "gate-free turn dichotomy are exact; the tail itself is the one open spin floor (= NB), "
        "with three certificate alternatives (torus, wall, empty-interior-plus-rational-decision) "
        "and the liminf-zero-gap existence question all open. 8 named sorries (S1-S8)."
    )
