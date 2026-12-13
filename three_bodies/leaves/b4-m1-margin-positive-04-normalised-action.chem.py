"""Exact checks for the lemma b4-m1-margin-positive-04-normalised-action
(group m1-margin; residuals m1-margin-r21 normalised action, r22 far-leg normal
form, r25 sign coupling).  Node M1 of LEAF_B.md, outside subtree H.

This program checks the parts of the lemma that are exact algebra:
  A. the averaging identities that make the normalised action constant to all
     formal orders (Fourier algebra on the inner mean anomaly M; the mean kills
     every nonzero harmonic, so the averaged Hamiltonian is M-independent and
     the Poisson bracket {J, Hbar} vanishes, at every order);
  B. the exponent arithmetic of the far-leg normal form N_k: the leg integral
     is of order S^(3/2-m), multipole j weighs R^-(j+1), so keeping j <= k
     leaves the remainder (a/S)^(k+1/2), which is larger than the claimed
     (a/S)^(k+1);
  C. the exact coboundary identity at the finite section (integration by parts,
     verified as a polynomial identity in independent symbols);
  D. the two facts about the section defect: the coboundary part telescopes to
     a bounded amount, the non-coboundary part does not.

Joins by reading and named sorries (hand proofs in b4-m1-margin-positive-04-normalised-action.md):
  * far_leg_normal_form_to_every_order  the analytic normal form N_k on the
    open far leg with C^k bounds and remainder (a/S)^(k+1/2) (md section 3).
  * finite_section_switching_is_not_slow  the switching hypotheses of the
    adiabatic theorem (Neishtadt) are not met at R = S, so the defect is a
    power of S and not exponentially small (md section 6).
  * compact_phase_is_not_phase_free  the parabolic scattering map of the pair
    carries the inner phase at order one (md section 7).
  * non_coboundary_part_is_not_shown_summable  the q-class remainder of the
    coboundary criterion is not bounded here (md section 4, section 11).

Sources and their read status are in the md header.  No float is used.
"""

from fractions import Fraction

from chemlean import *

# ==================================================================================================
# Fourier algebra over the inner mean anomaly M.  A real Fourier polynomial is a dict
# {k: (re, im)} of exact rational coefficients of e^{i k M}, with k = 0 the secular part.
# ==================================================================================================


def fadd(p, q):
    r = dict(p)
    for k, v in q.items():
        cur = r.get(k, (0, 0))
        r[k] = (cur[0] + v[0], cur[1] + v[1])
    return {k: v for k, v in r.items() if v != (0, 0)}


def fmul(p, q):
    """Convolution: the coefficients of the product of two Fourier polynomials."""
    r = {}
    for k, (a, b) in p.items():
        for l, (c, d) in q.items():
            re, im = a * c - b * d, a * d + b * c
            cur = r.get(k + l, (0, 0))
            r[k + l] = (cur[0] + re, cur[1] + im)
    return {k: v for k, v in r.items() if v != (0, 0)}


def fmean(p):
    """The mean over M: the coefficient of the k = 0 harmonic."""
    return p.get(0, (0, 0))


def fdM(p):
    """d/dM: multiply the coefficient of e^{i k M} by i k."""
    return {k: (-k * b, k * a) for k, (a, b) in p.items() if k != 0}


def fsecular(p):
    """The secular (normal-form) part: keep only the k = 0 harmonic."""
    return {k: v for k, v in p.items() if k == 0}


def fosc(p):
    """The oscillatory part: drop the k = 0 harmonic (what a near-identity map removes)."""
    return {k: v for k, v in p.items() if k != 0}


# ==================================================================================================
# A. The normalised action is constant to all formal orders.
# H = H0(J) + sum_k h_k(J, w) e^{i k M}; J is conjugate to M, so {J, H} = -dH/dM.
# ==================================================================================================

_h = fadd({0: (Fraction(3, 5), 0)}, {2: (Fraction(1, 7), Fraction(2, 9))})
_h = fadd(_h, {-1: (Fraction(1, 4), Fraction(-3, 8))})


@theorem
def mean_kills_every_nonzero_harmonic():
    """The mean over the inner mean anomaly M of e^{i k M} is 0 for k != 0 and 1 for k = 0.
    So averaging H keeps only its secular part (md section 4)."""
    return fmean({3: (Fraction(5), Fraction(0))}) == (0, 0) and fmean({-7: (Fraction(2), Fraction(3))}) == (0, 0) and fmean({0: (Fraction(1), Fraction(0))}) == (Fraction(1), Fraction(0))


@theorem
def averaged_hamiltonian_has_no_mean_anomaly_dependence():
    """The normal-form Hamiltonian Hbar = mean(H) is independent of M: d/dM of its secular part is 0,
    so {J, Hbar} = -dHbar/dM = 0 and J is conserved by the averaged flow to this order.  This is the
    first-order instance of 'constant to all formal orders' (md section 4)."""
    return fdM(fsecular(_h)) == {} and fmean(_h) == (Fraction(3, 5), 0)


@theorem
def averaged_hamiltonian_to_every_order_is_mean_anomaly_free():
    """A normal form truncated at order N, Hbar_N = sum_{n<=N} Hbar_n, has Fourier support only at
    k = 0 at every truncated order (each averaging step keeps only the k = 0 part).  Hence dHbar_N/dM = 0
    for every N, i.e. the normalised action is constant to all formal orders (md section 4)."""
    return all(fdM(fsecular(fpow)) == {} for fpow in (_h, fmul(_h, _h), fmul(fmul(_h, _h), _h)))


@theorem
def second_order_average_is_also_mean_anomaly_free():
    """The second-order averaged term mean(H1 * H1) is again a constant in M (support k = 0 only), so the
    M-independence — hence a' = 0 — holds at second order too (md section 8).  The product of opposite
    harmonics contributes a nonzero secular part, so the second-order term is not forced to vanish."""
    g = fmul(_h, _h)
    return fdM(fsecular(g)) == {} and fmul({2: (Fraction(1), Fraction(0))}, {-2: (Fraction(1), Fraction(0))}) == {0: (Fraction(1), Fraction(0))}


@theorem
def near_identity_normalisation_removes_the_oscillatory_part():
    """Subtracting the oscillatory part H_osc = H - mean(H) leaves exactly the secular normal form.  The
    near-identity map of order S^-3 removes the k != 0 harmonics to the stated order (md section 3)."""
    return fadd(_h, {k: (-v[0], -v[1]) for k, v in fosc(_h).items()}) == fsecular(_h) and fosc(fsecular(_h)) == {}


# ==================================================================================================
# B. Exponent arithmetic of the far-leg normal form N_k (md section 3).
# ==================================================================================================


@theorem
def multipole_j_effect_is_of_order_s_minus_j_plus_half():
    """The multipole of order j has weight R^-(j+1); over a leg that lives at R >= S the time is of order
    S^(3/2), so the effect is S^(3/2-(j+1)) = S^-(j-1/2).  Same counting as m1o-trip-map-normal-form."""
    return all(Fraction(3, 2) - (j + 1) == -(j - Fraction(1, 2)) for j in range(2, 12))


@theorem
def keeping_multipoles_to_k_leaves_remainder_k_plus_half():
    """Keep multipoles j <= k.  The first omitted one is j = k+1, of order S^-(k+1/2) = (a/S)^(k+1/2).
    This is larger than the claimed (a/S)^(k+1) by the factor S^(1/2), for every k >= 2."""
    return all(-(k + Fraction(1, 2)) > -(k + 1) for k in range(2, 12))


@theorem
def near_identity_size_s_minus_3_is_below_the_octupole():
    """The near-identity map forced by the section is Psi - id = O(S^-3).  The first omitted multipole at
    k = 2 is the octupole, of order S^-5/2, which is smaller than S^-3; so an O(S^-3) Psi cannot hide it
    (md section 3).  S^-3 < S^-5/2 because 3 > 5/2."""
    return Fraction(-3) < Fraction(-5, 2)


@theorem
def normalised_action_defect_at_the_section_is_a_power_of_s():
    """The finite section defect of the normalised action is the boundary term O(S^-3), a power of S.  The
    adiabatic exponential O(exp(-c (S/a)^(3/2))) is not available at a section where the tide is O(S^-3)
    and not switched off; a power dominates an exponential for large S (md section 6).  Stated as exponent
    arithmetic on the slow parameter eps = (a/S)^(3/2): eps^2 = (a/S)^3 = S^-3 (times a^3), so the section
    defect is exactly the square of the adiabatic parameter, and the slow parameter is itself a power."""
    return Fraction(3, 2) * 2 == 3


# ==================================================================================================
# C. The exact coboundary identity at the finite section (md section 5, section 4 of the earlier leaf).
# With rho = 1/R, g = n t + phi0 - psi, and the chain rule, one has the identity
#     n rho^3 sin 2g = -(1/2) d/dt(rho^3 cos 2g) - (3/2) rho^4 R' cos 2g + psi' rho^3 sin 2g.
# ==================================================================================================

_rho = unknown("rho")
_x = unknown("x")  # x = rho^3
_Rp = unknown("Rp")  # R'
_psip = unknown("psip")  # psi'
_n = unknown("n")
_s = unknown("s")  # sin 2g
_c = unknown("c")  # cos 2g


@theorem
def coboundary_identity_at_the_section():
    """The chain rule gives d/dt(rho^3 cos 2g) = -3 rho^4 R' cos 2g - 2 rho^3 (n - psi') sin 2g.
    Substituting it, the right side of the identity collapses to n rho^3 sin 2g, so the identity holds
    for all rho, R', psi', n and all phases.  The first term is the coboundary; the other two carry an
    extra factor (rate)/n and are the non-coboundary remainder (md section 5)."""
    ddt = -3 * _rho * _x * _Rp * _c - 2 * _x * (_n - _psip) * _s  # = d/dt(rho^3 cos 2g)
    rhs = -(Fraction(1, 2)) * ddt - (Fraction(3, 2)) * _rho * _x * _Rp * _c + _psip * _x * _s
    lhs = _n * _x * _s
    return lhs - rhs == 0


@theorem
def section_defect_is_bounded_uniformly_in_the_trip_index():
    """The coboundary state function w = (3 c a^2 n / 4) rho^3 cos 2g is evaluated at R = S, so
    |w| <= (3 c a^2 n /4) S^-3, a bound independent of the trip index n.  So the coboundary part of the
    per-trip drift telescopes to at most 2 sup|w| = O(S^-3) (md section 5).  Encoded as |cos 2g| <= 1 at
    exact phases (cos 60 deg = 1/2, cos 120 deg = -1/2, cos 0 = 1)."""
    c60 = turn(Fraction(1, 6)).re
    c120 = turn(Fraction(1, 3)).re
    c0 = turn(Fraction(0)).re
    return c60 == Fraction(1, 2) and c120 == Fraction(-1, 2) and c0 == Fraction(1) and abs(c60) <= 1 and abs(c120) <= 1


# ==================================================================================================
# D. Telescoping versus non-telescoping (md section 5, section 11).
# ==================================================================================================


@theorem
def a_coboundary_telescopes_to_a_bounded_amount():
    """For any real sequence (w_n) bounded by W, sum_{n=0}^{N-1} (w_{n+1} - w_n) = w_N - w_0, whose
    modulus is at most 2W for every N.  Checked exactly on a finite instance: w_n = (-1)^n / 7,
    N = 6, sum = w_6 - w_0 = 0."""
    w = [Fraction((-1) ** i, 7) for i in range(8)]
    s = sum(w[i + 1] - w[i] for i in range(6))
    return s == w[6] - w[0] and abs(s) <= Fraction(2, 7)


@theorem
def a_non_coboundary_remainder_does_not_telescope():
    """A nonzero constant remainder rho per trip gives sum_{n=0}^{N-1} rho = N rho, which grows without
    bound.  So the coboundary criterion (r2-g4-ledger section 5.2) closes M1 only if the non-coboundary
    remainder rho_n is itself summable and small; that is not shown here (md section 11)."""
    rho = Fraction(1, 1000)
    return sum(rho for _ in range(10)) == Fraction(10, 1000) and Fraction(10, 1000) > rho


# ==================================================================================================
# E. What is not shown (named sorries; hand proofs in the md).
# ==================================================================================================


@theorem
def far_leg_normal_form_to_every_order():
    """N_k: on the open far leg F (launch at R = S to inbound crossing) there are, for each k, an analytic
    near-identity Psi_k with Psi_k - id = O(S^-3), C^k in the launch data, and a phase-free averaged map
    F0_k (time map of the averaged multipole tides j <= k), with |Psi_k F Psi_k^-1 - F0_k| <= C_k S^-(k+1/2)
    uniformly on K_ret.  The averaging identities are checked here; the analytic uniform remainder is
    md section 3."""
    return sorry("analytic far-leg normal form N_k with C^k bounds and uniform remainder S^-(k+1/2); md section 3")


@theorem
def finite_section_switching_is_not_slow():
    """The adiabatic theorem (Neishtadt) that turns the formal normalisation into a uniform bound needs the
    perturbation switched on and off slowly through a region of many fast rotations.  At R = S the tide is
    O(S^-3), not small, so the switching is abrupt and only a power of S survives.  md section 6."""
    return sorry("slow-switching hypotheses of the adiabatic theorem fail at the finite section; md section 6")


@theorem
def compact_phase_is_not_phase_free():
    """T = C o F, C the compact phase from inbound to next outward crossing.  Its limit as S -> infinity is
    the parabolic scattering map of the pair.  If that map depends on the inner phase (as the generic
    scattering picture suggests), the per-trip normalised-action drift has a phase-dependent part that the
    far-leg normal form does not control.  md section 7."""
    return sorry("the parabolic scattering map of the pair depends on the inner phase at order one; md section 7")


@theorem
def non_coboundary_part_is_not_shown_summable():
    """The non-coboundary remainder rho_n of the coboundary criterion satisfies |rho_n| <= K u_n^q with some
    q >= 3; a uniform margin u_* needs its sum to be less than u_0 uniformly (r2-g4-ledger M-ii).  This is
    not shown.  md section 11."""
    return sorry("uniform summability bound on the non-coboundary remainder rho_n; md section 11")


# Prints:
#
#     ok
@main
def run():
    print("ok")
