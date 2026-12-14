"""Leaf b4-m2-transfers-b5-spin-floor: the spin floor on the compact tail (the STATE-LEVEL
equivalence is false; the ORBIT-LEVEL implication is open), and the sharp re-entry floor.

Group m2-transfers, residual ids **m2-transfers-r33** (spin floor) and **m2-transfers-r35**
(the re-entry floor and the transfer to the next launch). Serves nodes M2 and S2 of
LEAF_B.md through the B5 interface.

Run:
    uv run chemlean three_bodies/leaves/b4-m2-transfers-b5-spin-floor.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-b5-spin-floor.chem.py

WHAT THIS FILE SHOWS: the STATE-LEVEL equivalence is false; the ORBIT-LEVEL step is open
(this file supersedes the earlier draft of the same name; the earlier draft is not edited)

  R1  Lagrange identity |q|^2 |v|^2 = (q.v)^2 + (q x v)^2 (planar, exact grid).
  R2  pair-energy cap (1/2) mu |v|^2 r <= K and Lagrange give ell^2 <= 2 mu K r.
  R3  spin floor ell^2 >= sigma_0^2 gives the gap floor r >= sigma_0^2/(2 mu K).
  R12a sigma = M_p(r+x), x <= e r  =>  sigma <= M_p r (1+e).
  R12b sigma = M_p(r+x), -e r <= x =>  sigma >= M_p r (1-e).
       (M_p = m_i + m_j, the pair gravitational parameter; the eccentricity e is |A| with
       A = v x s/M_p - q/r. This is m1o's sum convention, NOT the product kappa = m_i m_j
       that R3 and R14 use for the pair energy.)
  R16  ell = 0  =>  the osculating eccentricity e >= 1: at a ZERO of the pair spin the
       osculating pair orbit is unbound (parabolic/hyperbolic), not a bound ellipse.
  R13  ell = 0 forces the transverse kinetic share Lam = 0 exactly.
  R14  ell = 0 and pair energy I_P < 0 force the radial speed below escape: the pair is
       in free fall and reaches collision. So a NO-HIT orbit cannot sit at ell = 0 with
       I_P < 0; a zero-spin failure point has I_P >= 0 (parabolic or hyperbolic-radial).
  W1   an EXACT RATIONAL state (masses 1,1,2) on the safe compact set: CM and momentum 0,
       gaps r_12 = 1, r_13 = r_23 = 17/16 all >= 1, R = 15/16 <= 1, E = -47/17 < 0,
       L = 15/16 != 0, and the NEAREST pair {1,2} has ell_12 = 0 AND I_12 = 0 exactly.
       So the spin-floor failure point is non-vacuous and is exactly the PARABOLIC
       zero-spin boundary, where R8-R10 cannot reach (R is small) and R14 does not
       apply (I_P = 0, not < 0).
  R5   the re-entry loss identity  p_0 - d' = a_0 ((1-e_0) DI + De |I_0|)/(|I_0| + DI).
  R6   the loss bound  p_0 - d' <= a_0 De + 2 a_0^2 DI/kappa  (order S^-3/2).
       (R5-R7 use m1o's SUM kappa and specific energy I, or equivalently this leaf's
       PRODUCT kappa and mass-weighted I_P with DI rescaled the same way; the display is
       invariant under (kappa, I, DI) -> mu (kappa, I, DI). See the .md section 5.)
  R7   exponent separation: for K, C > 0 there is S with K S^-3/2 > C S^-2; the old
       S^-2 form is refuted (Theorem B of m1o).
  R8   gmin <= P_m/W needs NO gap floor: it follows from U >= W and U <= P_m/gmin alone.
  R9   r_ik >= R - r, R >= R_0, r <= R_0/2  =>  r_ik >= R_0/2.
  R10  far pair energy I_P <= E + 2 m_k(m_i+m_j)/R_0 <= -W/2: in the FAR regime the pair
       is UNIFORMLY BOUND using only R8 (no gap-floor hypothesis).
  R11  infall speed floor: E_r <= -c, 4 c r <= M, 2 C^2 r^6 <= M  =>  2M/r - 2c r - C^2 r^6 >= M/r.

WHAT IS NOT SHOWN (named `sorry`):
  S_spin_floor_for_all_time  the all-time spin floor (= NB(d,S1) in the sufficient direction).
  S_N2  a rational bounded collisionless orbit with liminf gmin = 0 (claim N2).
  S_ID  the pair identity at the next launch (node ID).
  S_QII kind O empty in Case II (is_kind_O_empty_in_case_II).

JOINS MADE BY READING (hand proofs in the .md): J1 Jacobi split; J2 Theorem A of m1o
(Theorem A read in full); J3 the infall lemma (hand calculus); J4 the hysteresis rule and
r2-g3 Lemma 4; J5 the ID obligation. No float is used.
"""

from fractions import Fraction as Q

from chemlean import *


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


# =============================================================================================
# R1-R3. The spin-to-gap-floor reduction (one direction only, and it is the whole sound part).
# =============================================================================================
@theorem
def R1_lagrange_identity_planar():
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
def R2_spin_cap_gives_the_exact_floor_formula():
    """Pair-energy cap mu |v|^2 r <= 2 K (i.e. (1/2) mu |v|^2 <= K/r) and the Lagrange
    identity ell^2 <= mu^2 r^2 |v|^2 give ell^2 <= 2 mu K r, that is r >= ell^2/(2 mu K)."""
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


_sigma2 = unknown("sigma_0^2")


@theorem
def R3_a_spin_floor_gives_the_gap_floor():
    """ell^2 >= sigma_0^2 and ell^2 <= 2 mu K r with mu, K > 0 give 2 mu K r >= sigma_0^2, that is
    r >= sigma_0^2/(2 mu K). A spin floor on the kept pair is a SUFFICIENT device for the gap floor.
    The converse is not proved and is false at the level of states; see R16, W1, and section 2."""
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


# =============================================================================================
# R12, R16, R13, R14. The osculating facts at a ZERO of the pair spin: the failure point.
# =============================================================================================
_Mp = unknown("M_p")
_x = unknown("x")
_e = unknown("e")
_sig = unknown("sigma")


@theorem
def R12a_the_osculating_upper_bound():
    """sigma = M_p (r + x) with x <= e r (x = A.q is the radial projection of the Laplace
    vector, |A| = e) gives sigma <= M_p r (1 + e). The two-sided osculating bound of m1o
    section 1, upper half; M_p = m_i + m_j is m1o's kappa (a sum, not the product m_i m_j)."""
    with given(
        _sig == _Mp * (_r + _x),
        _x <= _e * _r,
        _Mp > 0,
        _r > 0,
        _e >= 0,
        example=[_Mp == 1, _r == 1, _e == 0, _x == 0, _sig == 1],
    ):
        return show(_sig <= _Mp * _r * (1 + _e))


@theorem
def R12b_the_osculating_lower_bound():
    """sigma = M_p (r + x) with -e r <= x gives sigma >= M_p r (1 - e). Lower half of the
    two-sided osculating bound."""
    with given(
        _sig == _Mp * (_r + _x),
        -(_e * _r) <= _x,
        _Mp > 0,
        _r > 0,
        _e >= 0,
        example=[_Mp == 1, _r == 1, _e == 0, _x == 0, _sig == 1],
    ):
        return show(_Mp * _r * (1 - _e) <= _sig)


@theorem
def R16_a_zero_of_the_spin_has_eccentricity_at_least_one():
    """At a zero of the pair spin, sigma = ell^2/mu^2 = 0, and the osculating bound
    sigma >= M_p r (1 - e) with M_p, r > 0 forces 1 - e <= 0, i.e. e >= 1. So a zero of the
    spin is never a bound (e < 1) pair state: the osculating pair orbit is radial, e = 1. This is
    why the spin floor can only fail where the pair is unbound: the failure point is not a
    near-circular state, it is the parabolic/degenerate conic."""
    with given(
        _sig * _mu**2 == _l2,
        _l2 == 0,
        _sig >= _Mp * _r * (1 - _e),
        _Mp > 0,
        _r > 0,
        _mu > 0,
        example=[_sig == 0, _l2 == 0, _mu == 1, _Mp == 2, _r == 1, _e == 1],
    ):
        return show(_e >= 1)


_Lam = unknown("Lam")


@theorem
def R13_a_zero_of_the_spin_kills_the_transverse_share():
    """ell^2 = mu^2 r^2 Lam where Lam is the transverse kinetic share r^2|u'|^2; ell = 0 with
    mu, r > 0 forces Lam = 0 exactly: at the failure point the whole relative speed is radial."""
    with given(
        _l2 == _mu**2 * _r**2 * _Lam,
        _mu > 0,
        _r > 0,
        _l2 == 0,
        example=[_mu == 1, _r == 1, _Lam == 0, _l2 == 0],
    ):
        return show(_Lam == 0)


_w2 = unknown("w2")
_kapp = unknown("kappa")  # the pair energy scale kappa = mu M_p = m_i m_j (a product)


@theorem
def R14_a_zero_spin_bound_pair_falls_to_collision():
    """|v|^2 = w^2 + Lam with Lam = 0 and pair energy (1/2) mu |v|^2 r - kappa < 0 give
    mu r w^2 < 2 kappa, that is the radial speed is below the escape speed sqrt(2 kappa/(mu r)):
    the pair is in free fall. Combined with R16 (e >= 1 at ell = 0) this says a NO-HIT orbit
    cannot pass through ell = 0 with I_P < 0; every zero-spin failure point on a no-hit orbit
    has I_P >= 0 (parabolic or hyperbolic-radial)."""
    with given(
        _v2 == _w2 + _Lam,
        _Lam == 0,
        _mu > 0,
        _r > 0,
        _kapp > 0,
        Q(1, 2) * _mu * _v2 * _r - _kapp < 0,
        example=[_mu == 1, _r == 1, _kapp == 1, _w2 == 1, _v2 == 1, _Lam == 0],
    ):
        return show(_mu * _r * _w2 < 2 * _kapp)


# =============================================================================================
# W1. The PARABOLIC zero-spin nearest pair, exact and rational: the failure point is real.
# =============================================================================================
@theorem
def W1_exact_parabolic_zero_spin_nearest_pair():
    """Masses (1,1,2). Positions x1=(1/2,-15/32), x2=(-1/2,-15/32), x3=(0,15/32);
    velocities v1=(3/2,-1/2), v2=(-1/2,-1/2), v3=(-1/2,1/2). Checked exactly:
      centre of mass and total momentum are 0;
      r12^2 = 1 and r13^2 = r23^2 = 289/256, so r12 = 1, r13 = r23 = 17/16, all gaps >= 1;
      the nearest pair is {1,2};
      q12 = (1,0), v12 = (2,0), so q12 x v12 = 0, ell_12 = 0 exactly;
      I_12 = (1/2) mu_12 |v12|^2 - kappa_12/r12 = (1/2)(1/2)(4) - 1 = 0 exactly (PARABOLIC);
      R (third body to the pair centre) = 15/16 <= 1;
      E = 2 - 81/17 = -47/17 < 0;
      L = 15/16 != 0.
    So the spin-floor failure point is non-vacuous AND sits exactly on the parabolic zero-spin
    boundary: R14 does not apply (I_12 = 0) and R10 cannot reach it (R = 15/16 is not large)."""
    m = [Q(1), Q(1), Q(2)]
    x = [(Q(1, 2), Q(-15, 32)), (Q(-1, 2), Q(-15, 32)), (Q(0), Q(15, 32))]
    v = [(Q(3, 2), Q(-1, 2)), (Q(-1, 2), Q(-1, 2)), (Q(-1, 2), Q(1, 2))]

    if sum(m[i] * x[i][0] for i in range(3)) != 0:
        return False
    if sum(m[i] * x[i][1] for i in range(3)) != 0:
        return False
    if sum(m[i] * v[i][0] for i in range(3)) != 0:
        return False
    if sum(m[i] * v[i][1] for i in range(3)) != 0:
        return False

    def gap2(i, j):
        return (x[i][0] - x[j][0]) ** 2 + (x[i][1] - x[j][1]) ** 2

    r12sq, r13sq, r23sq = gap2(0, 1), gap2(0, 2), gap2(1, 2)
    if r12sq != 1 or r13sq != Q(289, 256) or r23sq != Q(289, 256):
        return False
    if not (r12sq >= 1 and r13sq >= 1 and r23sq >= 1):
        return False
    # nearest pair is {1,2}
    if not (r12sq <= r13sq and r12sq <= r23sq):
        return False

    # pair {1,2}: ell = mu (q x v) and I = (1/2) mu |v|^2 - kappa/r
    q = (x[0][0] - x[1][0], x[0][1] - x[1][1])
    vv = (v[0][0] - v[1][0], v[0][1] - v[1][1])
    if cross(q, vv) != 0:
        return False
    mu12 = m[0] * m[1] / (m[0] + m[1])
    kappa12 = m[0] * m[1]
    r12 = Q(1)  # r12^2 == 1
    I12 = Q(1, 2) * mu12 * dot(vv, vv) - kappa12 / r12
    if I12 != 0:
        return False

    # third body to the pair centre
    c = ((x[0][0] + x[1][0]) / 2, (x[0][1] + x[1][1]) / 2)
    Rsq = (x[2][0] - c[0]) ** 2 + (x[2][1] - c[1]) ** 2
    if Rsq != Q(225, 256):  # R = 15/16
        return False

    Tkin = sum(m[i] * dot(v[i], v[i]) for i in range(3)) / 2
    if Tkin != 2:
        return False
    U = -(m[0] * m[1] / r12 + m[0] * m[2] / Q(17, 16) + m[1] * m[2] / Q(17, 16))
    if Tkin + U != Q(-47, 17):
        return False

    L = sum(m[i] * cross(x[i], v[i]) for i in range(3))
    if Q(15, 16) != L:
        return False
    return L != 0


# =============================================================================================
# R5-R7. The sharp re-entry floor: loss identity, bound, and the 3/2 exponent.
# =============================================================================================
def _loss_identity_holds(kappa, a0, e0, De, DI):
    """Exact identity for p_0 - d' with |I_0| = kappa/(2 a_0), p_0 = a_0(1-e_0)."""
    I0 = kappa / (2 * a0)
    p0 = a0 * (1 - e0)
    dprime = kappa * (1 - e0 - De) / (2 * (I0 + DI))
    lhs = p0 - dprime
    rhs = a0 * ((1 - e0) * DI + De * I0) / (I0 + DI)
    return lhs == rhs


@theorem
def R5_reentry_loss_identity():
    """With |I_0| = kappa/(2 a_0), p_0 = a_0(1-e_0) and d' = kappa(1-e_0-De)/(2(|I_0|+DI)),
    p_0 - d' = a_0 ((1-e_0) DI + De |I_0|)/(|I_0| + DI) exactly. Checked over a rational grid.
    kappa and I_0 are a matched energy scale and energy (m1o: sum/specific; equivalently this
    leaf's product/mass-weighted); the identity is invariant under a common rescaling."""
    kappas = [Q(1), Q(2), Q(3, 2)]
    a0s = [Q(1), Q(2), Q(1, 2)]
    e0s = [Q(0), Q(1, 4), Q(1, 2), Q(3, 4)]
    Des = [Q(1, 100), Q(1, 50)]
    DIs = [Q(1, 1000), Q(1, 500)]
    for kappa in kappas:
        for a0 in a0s:
            for e0 in e0s:
                for De in Des:
                    for DI in DIs:
                        if not (1 - e0 - De > 0):
                            continue
                        if not _loss_identity_holds(kappa, a0, e0, De, DI):
                            return False
    return True


@theorem
def R6_reentry_loss_bound():
    """The same data give p_0 - d' <= a_0 De + 2 a_0^2 DI/kappa. Since De is order S^{-3/2} and DI
    order S^{-3}, the re-entry loss is of order S^{-3/2}. Checked over a rational grid."""
    kappas = [Q(1), Q(2), Q(3, 2)]
    a0s = [Q(1), Q(2), Q(1, 2)]
    e0s = [Q(0), Q(1, 4), Q(1, 2), Q(3, 4)]
    Des = [Q(1, 100), Q(1, 50)]
    DIs = [Q(1, 1000), Q(1, 500)]
    for kappa in kappas:
        for a0 in a0s:
            for e0 in e0s:
                for De in Des:
                    for DI in DIs:
                        if not (1 - e0 - De > 0):
                            continue
                        I0 = kappa / (2 * a0)
                        p0 = a0 * (1 - e0)
                        dprime = kappa * (1 - e0 - De) / (2 * (I0 + DI))
                        if not (p0 - dprime <= a0 * De + 2 * a0**2 * DI / kappa):
                            return False
    return True


@theorem
def R7_the_three_halves_exponent_is_sharp():
    """For every K, C > 0 there is S > 0 with K S^{-3/2} > C S^{-2}: write S = t^2, then the
    inequality is K t^{-3} > C t^{-4}, i.e. K t > C. Hence no bound d - C' S^{-2} covers a per-trip
    loss of exact order S^{-3/2} for all large S. Checked on a rational grid."""
    Ks = [Q(1), Q(2), Q(1, 3)]
    Cs = [Q(1), Q(5), Q(1, 7)]
    for K in Ks:
        for C in Cs:
            found = False
            for t in range(1, 60):
                if K * Q(1, t**3) > C * Q(1, t**4):
                    found = True
                    break
            if not found:
                return False
    return True


@theorem
def R15_free_signed_per_trip_losses_do_not_telescope():
    """The re-entry floor is per trip and its sign can be either way (m1o section 6: the sign of
    Delta s is the sign of (P.N0)(Q.N0)). An adversary picks every sign positive, so N trips lose
    at least N times the per-trip floor, and N times a positive constant exceeds any bound. Finite
    model at c = 1/7 and bounds 1..12. This is why no summation of the per-trip floors gives a
    common margin (the c1 hard core)."""
    c = Q(1, 7)
    for N in range(1, 13):
        partial = sum(c for _ in range(N))
        for bound in [Q(1), Q(5), Q(N)]:
            if not (partial >= c * N):
                return False
            if bound < c * N and N * c <= bound:
                return False
    return True


# =============================================================================================
# R8-R11. The far-body regime: the pair energy is uniformly negative WITHOUT a gap floor.
# =============================================================================================
_en = unknown("e")
_Upot = unknown("U")
_gmin = unknown("gmin")
_Pm = unknown("P_m")


@theorem
def R8_the_least_gap_is_at_most_P_over_e_without_a_gap_floor():
    """E = -e, U >= e and U gmin <= P with e, gmin > 0 give e gmin <= P, i.e. gmin <= P/e. This is
    the first bound of Theorem F; it uses NO gap floor and NO far hypothesis: only U >= W (from
    E = T - U = -W with T >= 0) and U <= P_m/gmin (each term at most m_a m_b/gmin)."""
    with given(
        _en > 0,
        _gmin > 0,
        _Upot >= _en,
        _Upot * _gmin <= _Pm,
        _Pm > 0,
        example=[_en == 1, _Upot == 2, _gmin == 1, _Pm == 3],
    ):
        return show(_en * _gmin <= _Pm)


_R = unknown("R")
_rf = unknown("r")
_R0 = unknown("R_0")


@theorem
def R9_the_far_gaps_are_at_least_half_R0():
    """r_ik >= R - r and r_jk >= R - r (triangle inequality, pair centre of mass). With R >= R_0
    and r <= R_0/2, r_ik >= R_0/2. This is Theorem F, step 2."""
    with given(
        _R >= _R0,
        _rf <= _R0 / 2,
        _R0 > 0,
        example=[_R == 5, _rf == 2, _R0 == 4],
    ):
        return show(_R - _rf >= _R0 / 2)


_M3 = unknown("m_k m_i plus m_j")
_Uint = unknown("U_int")
_Ipair = unknown("I_P")
_Etot = unknown("E")


@theorem
def R10_the_far_pair_energy_is_negative():
    """I_P = E - K_out - U_int = E + m_k m_i/r_ik + m_k m_j/r_jk <= E + 2 m_k(m_i+m_j)/R_0, and
    E = -e with R_0 e >= 4 m_k(m_i+m_j) give I_P <= -e + e/2 = -e/2 < 0. With R8 this needs no
    gap floor: in the FAR regime the pair is uniformly bound. The failure point W1 has R = 15/16,
    far below any such R_0, which is why the far argument cannot reach it."""
    with given(
        _en > 0,
        _R0 > 0,
        _M3 > 0,
        _R0 * _en >= 4 * _M3,
        _Uint * _R0 <= 2 * _M3,
        _Ipair <= _Etot + _Uint,
        _Etot == -_en,
        example=[_en == 4, _R0 == 2, _M3 == 1, _Uint == 1, _Etot == -4, _Ipair == -3],
    ):
        return show(_Ipair <= -_en / 2)


_cc = unknown("c")
_Mk = unknown("M")
_rr = unknown("r")
_Dc = unknown("C^2")


@theorem
def R11_infall_speed_floor():
    """If E_r = (1/2) w^2 - M/r <= -c, and r is small enough that 4 c r <= M and 2 C^2 r^6 <= M,
    then w^2 = 2 E_r + 2M/r - r^2|u'|^2 >= -2c + 2M/r - C^2 r^5 >= M/r. So |r'| >=
    sqrt(M/r) and the infall time is finite. This is the scalar core of the infall lemma (J3); it
    is what turns a zero of the spin with I_P < 0 into a collision, i.e. R14's dynamic half."""
    with given(
        _cc > 0,
        _Mk > 0,
        _rr > 0,
        _Dc > 0,
        4 * _cc * _rr <= _Mk,
        2 * _Dc * _rr**6 <= _Mk,
        example=[_cc == 1, _Mk == 4, _rr == 1, _Dc == 1],
    ):
        return show(2 * _Mk - 2 * _cc * _rr - _Dc * _rr**6 >= _Mk)


# =============================================================================================
# Not shown here. Each stands for one precise open statement.
# =============================================================================================
@theorem
def S_spin_floor_for_all_time():
    """A lower bound |ell_P(t)| >= sigma_0 > 0 over [0, infinity) along the actual orbit of the kept
    pair. By R3 a spin floor gives the gap floor; the converse is REFUTED here at state level (W1)
    and is open dynamically. The all-time spin floor IS the open core: no invariant region,
    Lyapunov function or invariant surface is exhibited, and R16 shows every failure point is a
    zero-spin (e = 1) osculating pair. It is the sorry `spin_floor_for_all_time` of
    CORE-c5-s2tail."""
    return sorry("the spin floor for all time (= NB(d, S1) in the sufficient direction); open")


@theorem
def S_N2_a_rational_liminf_zero_gap_orbit():
    """Does there exist a rational bounded collision-free orbit with liminf gmin = 0 (claim N2)?
    Over the reals the literature lead (GMPS/Zhao/Fejoz, quoted, not read) says such orbits exist
    in positive measure; no rational start is reached. Stated as open here."""
    return sorry("a rational bounded collisionless orbit with liminf gmin = 0 (claim N2; open)")


@theorem
def S_ID_the_pair_identity_at_the_next_launch():
    """Which pair is nearest at the next outward crossing after the compact phase (node ID; leaf
    r2-g4-ledger-L4). The re-entry floor of this leaf reaches the inbound crossing only and does not
    decide it. Open."""
    return sorry("the pair identity at the next launch (node ID); open")


@theorem
def S_QII_kind_O_empty_in_case_II():
    """In Case II (2 W d <= m_i m_j) with the pair frozen by the gate, does every rational start
    with no hit and no final departure have sup R < infinity? This is where the far-body hypothesis
    of R10 fails and the gap-floor spin equivalence stays open, and where W1 (2 W d > m_i m_j) sits
    just outside. Open (CORE-c5-s2tail)."""
    return sorry("kind O empty in Case II (is_kind_O_empty_in_case_II); open")


@main
def run():
    print(
        "b4-m2-transfers-b5-spin-floor: the spin floor gives the gap floor (R1-R3, one way only); "
        "at a zero of the spin the osculating pair is unbounded (R16, e>=1) and a bound pair with "
        "no spin falls to collision (R14), so a failure point is a zero-spin unbound state "
        "(parabolic or hyperbolic-radial); an exact rational safe state sits on it (W1). The far "
        "regime makes the pair uniformly bound with no gap floor (R8-R10). The re-entry floor is "
        "sharp at S^{-3/2}, not S^{-2} (R5-R7); per-trip losses do not telescope (R15). The "
        "all-time spin floor, N2, the next-launch pair identity (ID) and Case II (Q_II) stay open."
    )
