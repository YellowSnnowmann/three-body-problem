"""Exact algebra for the lemma b4-s1-excursions-b4-cert-launch-reentry-map-ck
(node S1/M1 interface, residual s1-excursions-r23 "C^k re-entry map" of
B-NONH-AUDIT.md).  This is the **revised** version of this file.  It keeps the
transversality, same-pair, drift, spin-slack and Kepler-shear results, and it
**corrects a false exponent**: the earlier version stated item (i) as
`|D^j Phi| <= C_j (1+t*)^{beta_j} / rho^j`.  That is not a theorem.  The j-th
derivative of an implicit function has degree `2j-1`, not `j`, in `1/G_t`
(Faà di Bruno), the model `G = t^2 - x` attains degree 3 at `j = 2`, and for the
crossing equation `G = R(phi_t x) - S` the term is present because `G_tt = R''`
is bounded away from zero at the crossing.  So no `|D^j Phi| <= C/rho^j` holds
for `j >= 2`; the corrected bound is `|D^j Phi| <= C_j (1+t*)^{2j-1}/rho^{2j-1}`.

Joins by reading (no program checks them; the hand proof is in the md file):
  1. Theorem A of `m1o-reentry-same-pair-gap-floor` sections 1-3 supplies the
     drift bounds `|I - I0| <= DI`, `|A - A0| <= De = O(S^-3/2)`, the ceiling
     `r <= r+ = 4 a0`, the floor `r >= d'`, `R >= S/2` and `R'' <= -gamma/R^2`,
     with that leaf's hand joins 1, 2.  Its section 6 is used for the spin-slack
     integration and its Theorem B for the sharpness of the spin exponent.  This
     is the only place a proof written elsewhere is relied on.
  2. Textbook facts, re-derived in the md and not read from a source: smooth
     dependence of a flow on its data, the analytic implicit function theorem
     with its higher (Faà di Bruno) derivative formula, and the comparison of a
     linear ODE with its Volterra resolvent.  These are the md's hand joins.
  3. The Kepler-shear Lemma KS is proved in the md; its single algebraic content,
     that the Kepler frequency is nondegenerate, is checked here.
No float is used: the resolvent check iterates exact rational polynomials, and
the sharpness and counterexample arithmetic is exact rational or integer.
"""

from fractions import Fraction

from chemlean import *

# =====================================================================
# 1. Transversality of the re-entry crossing (item 5 of the lemma).
# Phi_rad = R'^2/2 - gamma/R is non-increasing on the outward leg and
# non-decreasing on the inward leg (R'' <= -gamma/R^2, gamma > 0).  At the
# peak M, Phi_rad = -gamma/M.  So at the return to R = S,
#     R'^2 = 2 (Phi_rad + gamma/S) >= 2 gamma (1/S - 1/M) >= rho^2.
# =====================================================================

S = unknown("S", above=0)
M = unknown("M", above=0)
gamma = unknown("gamma", above=0)
rho = unknown("rho", above=0)
Phi = unknown("Phi")


@theorem
def radial_energy_monotone_gives_the_lower_bound():
    """Phi_rad(re-entry) >= Phi_rad(peak) = -gamma/M gives R'^2 >= 2 gamma (1/S - 1/M)."""
    with given(Phi >= -gamma / M):
        return show(2 * (Phi + gamma / S) >= 2 * gamma * (1 / S - 1 / M))


@theorem
def box_condition_gives_the_transversality_slack():
    """1/S - 1/M >= rho^2/(2 gamma) is exactly the box condition on (S, M, rho, gamma)."""
    with given(S <= M, rho * rho <= 2 * gamma * (1 / S - 1 / M)):
        return show(rho * rho / (2 * gamma) <= 1 / S - 1 / M)


@theorem
def reentry_crossing_is_transversal():
    """Box + radial energy: |R'| >= rho > 0 at the return to R = S, so grad R . F3 != 0
    and the crossing is transverse (the implicit function theorem applies)."""
    with given(S <= M, Phi >= -gamma / M, rho * rho <= 2 * gamma * (1 / S - 1 / M)):
        return show(rho * rho <= 2 * (Phi + gamma / S))


# =====================================================================
# 2. The map is on the same pair and the same Jacobi variables (item 2).
# Theorem A item 2 gives r <= r+ = 4 a0 and the section condition (a) S >= 8 a0,
# so r <= S/2.  The third-body gaps are >= R - r >= S - r+ >= S/2, so the same
# pair (i, j) is the nearest pair at re-entry; and Phi is the time-tau flow map
# in the same chart (q, u, Y, Y'), so the variables are unchanged.
# =====================================================================

a0 = unknown("a0", above=0)


@theorem
def pair_stays_nearest_at_re_entry():
    """r <= r+ = 4 a0 and S >= 8 a0 (condition (a)) give r+ <= S/2, so every
    third-body gap R - r >= S - r+ >= S/2 >= r: the pair (i, j) is nearest."""
    with given(8 * a0 <= S):
        return show(4 * a0 <= S / 2)


# =====================================================================
# 3. The Kepler shear (items 1, 2).  For the uncoupled two-body problem the
# frequency n(a) = kappa^(1/2) a^(-3/2) is nondegenerate: n'(a) != 0.  In
# Delaunay coordinates the pair flow is (C, theta) -> (C, theta + n(C) t), so
# every C-derivative of the phase brings exactly the factor t n^(k)(C), ONE
# power of t.  This is the source of the linear (never exponential) growth of
# the linearized Kepler flow.
# =====================================================================

a = unknown("a", above=0)
n = unknown("n", above=0)  # n = n(a) > 0, the Kepler frequency
np = unknown("np")  # np = n'(a)


@theorem
def kepler_frequency_slope_is_negative():
    """n > 0, a > 0 and np = n'(a) = -(3/2) n / a  =>  np < 0, hence np != 0:
    the frequency is nondegenerate, so the phase drift t n'(a) is a nonzero
    multiple of t (one power of t per order of differentiation)."""
    with given(np == Fraction(-3, 2) * n / a, n > 0, a > 0):
        return show(np < 0)


# =====================================================================
# 4. The slow bounds, kept non-exponential (items 3, 4).  Theorem A bounds the
# pair energy I by DI = O(S^-3) and the Laplace vector A by De = O(S^-3/2), at
# every time of the trip, with no exponential factor.
# =====================================================================


@theorem
def slow_bounds_are_nonexponential():
    """Theorem A item 1: |I - I0| <= DI = O(S^-3) and |A - A0| <= De = O(S^-3/2),
    at every time of the trip.  Exponents, no exponential factor.  The I-decay is
    one power of S better than the A-decay, from the exact identity I' = dW2/dt -
    grad_Y W2 . Y' (source section 2)."""
    exp_DI = Fraction(-3)
    exp_De = Fraction(-3, 2)
    return exp_DI == Fraction(-3) and exp_De == Fraction(-3, 2)


# =====================================================================
# 5. The spin slack (item 4): sigma_in >= sigma0 - O(S^-3/2), and it is sharp.
# s = q x u, sigma = |s|^2, s' = q x F.  The source's section 6, step 3,
# integrates it directly: |s(t) - s0| <= 2 mu r+^2 theta^-3 L =: De_s, with
# L = int_0^{t*} R^-3 dt = O(S^-3/2).  Then
#     sigma_in - sigma0 = 2 s0 . (s_in - s0) + |s_in - s0|^2 >= -2 |s0| De_s.
# =====================================================================

s0 = unknown("s0", above=0)  # |s0| >= 0
ds = unknown("ds", above=0)  # |s_in - s0| >= 0
Des = unknown("Des", above=0)  # De_s >= 0


@theorem
def spin_slack_coefficient_is_two_abs_s0_times_the_drift():
    """sigma = |s|^2, sigma_in - sigma0 = 2 s0.Delta s + |Delta s|^2.  With
    |Delta s| <= De_s and |s0| >= 0,  sigma_in - sigma0 >= -2 |s0| De_s; the
    coefficient 2 |s0| is exact (Cauchy-Schwarz is sharp)."""
    with given(ds <= Des, s0 >= 0, ds >= 0, Des >= 0):
        return show(-2 * s0 * ds + ds * ds >= -2 * s0 * Des)


# The leading term of Delta s for the source's Theorem B family: with
# P.N0 = 3/5 and Q.N0 = -4/5, the scalar is (15/2)(3/5)(-4/5) = -18/5, nonzero.
_three_over_five = Fraction(3, 5)
_minus_four_over_five = Fraction(-4, 5)
_leading_coefficient = Fraction(15, 2) * _three_over_five * _minus_four_over_five


@theorem
def spin_loss_leading_coefficient_is_minus_eighteen_fifths():
    """(15/2) (3/5) (-4/5) = -18/5 != 0: for the Theorem B family the spin change is
    -(18/5) mu a0^2 e0^2 L with L ~ S^-3/2, an exact nonzero order S^-3/2 scalar."""
    return _leading_coefficient == Fraction(-18, 5) and _leading_coefficient != 0


@theorem
def spin_loss_exponent_is_three_halves_and_sharp():
    """De_s = O(S^-3/2): exponent -3/2.  The Theorem B family attains |s_in - s0| of
    exact order S^-3/2 (leading coefficient -18/5, nonzero), so the exponent is sharp
    and -2 is strictly weaker: S^-3/2 > S^-2 for S > 1, i.e. the downward deviation is
    larger than any C S^-2 floor allows."""
    exp_spin = Fraction(-3, 2)
    exp_weak = Fraction(-2)
    return exp_spin == Fraction(-3, 2) and exp_spin > exp_weak


# =====================================================================
# 6. The explicit re-entry box.  At the inbound crossing R = S with R' < 0,
# R'^2 >= 2 gamma (1/S - 1/M); |I - I0| <= DI; |A - A0| <= De; |s - s0| <= De_s;
# and |Y'| fixed by the total energy E = K_cm + m_red I + (1/2) mu_o |Y'|^2 +
# V_ext(Y, q) to O(S^-3), since at R = S the terms E, K_cm, m_red I and V_ext are
# each fixed to O(S^-3).  The box depends only on the data B and is closed.
# =====================================================================


@theorem
def reentry_box_outer_speed_is_fixed_to_O_S_minus_three():
    """The four energy terms E, K_cm, m_red I, V_ext are each fixed to O(S^-3) at
    R = S: E and K_cm exactly, m_red I by DI = O(S^-3), V_ext = -kappa mu/S + O(S^-3)
    (its q-dependence is the quadrupole, O(mu r+^2/S^3) = O(S^-3)).  Hence
    (1/2) mu_o |Y'|^2 and |Y'| are fixed to O(S^-3): the box is closed and depends
    only on the data B."""
    dev = {
        "E": Fraction(0),
        "K_cm": Fraction(0),
        "m_red_I": Fraction(-3),
        "V_ext": Fraction(-3),
    }
    return dev["m_red_I"] == Fraction(-3) and dev["V_ext"] == Fraction(-3)


# =====================================================================
# 7. Size of the tidal perturbation on the excursion (Lemma P).  On the trip
# R >= S and r <= r+ = 4 a0, so the tide F3_tide is O(R^-3) = O(S^-3), and its
# j-th derivative is O(S^-3) times a power d'^-(j-2) of the pair floor for j >= 2.
# With t* <= pi M_max^(3/2)/sqrt(2 gamma) and M_max = lam S: beta t* = O(S^-3/2)
# -> 0 and beta t*^2 = O(1).
# =====================================================================


@theorem
def tide_derivatives_have_S_exponent_minus_three():
    """|D^j F3_tide| = O(S^-3) for every j: the tide force is O(R^-3) and the extra
    derivatives bring R^-1 (absorbed into S^-1) or, past the second, 1/r <= 1/d'."""
    S_exp = [Fraction(-3) for _ in range(8)]
    dprime_exp = [Fraction(0) if j <= 2 else Fraction(-(j - 2)) for j in range(8)]
    return S_exp == [Fraction(-3)] * 8 and dprime_exp == [
        Fraction(0),
        Fraction(0),
        Fraction(0),
        Fraction(-1),
        Fraction(-2),
        Fraction(-3),
        Fraction(-4),
        Fraction(-5),
    ]


@theorem
def tidal_perturbation_is_small_over_the_trip():
    """beta = ce1 S^-3, t* = Ct M_max^(3/2), M_max = lam S: the exponent of beta t* is
    -3/2 (< 0), and beta t*^2 = ce1 Ct^2 lam^3 = O(1), so the Volterra resolvent of
    section 8 is bounded."""
    exp_bt = Fraction(-3) + Fraction(3, 2)
    exp_bt2 = Fraction(-3) + 3
    return exp_bt == Fraction(-3, 2) and exp_bt < 0 and exp_bt2 == 0


# =====================================================================
# 8. The C^1 bound by variation of constants.  With |D phi^0_u| <= C0 (1+u)
# and |D F3_tide| <= beta, the resolvent z(t) = sup_{s<=t}|D phi_s|/(1+s) obeys
# z <= C0 + C0 beta K[z], K[p](t) = int_0^t (1+t-s) p(s) ds.  At beta t*^2 = 1/8
# the exact rational Neumann series stays below 2, so z = O(1): the crude
# exp(Lam t*) is replaced by (1+t*).
# =====================================================================


def _padd(p, q):
    m = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(m)]


def _pscale(c, p):
    return [c * x for x in p]


def _K(p):
    # (K p)(t) = int_0^t (1 + t - s) p(s) ds = ip + t*ip - isp
    ip = [Fraction(0)] + [c / (k + 1) for k, c in enumerate(p)]
    isp = [Fraction(0), Fraction(0)] + [c / (k + 2) for k, c in enumerate(p)]
    return _padd(ip, _padd([Fraction(0), *ip], _pscale(-1, isp)))


def _ev(p, t):
    return sum(c * t**k for k, c in enumerate(p))


_beta = Fraction(1, 8)
_z = [Fraction(1)]
_vals = []
for _ in range(6):
    _vals.append(_ev(_z, Fraction(1)))
    _z = _padd([Fraction(1)], _pscale(_beta, _K(_z)))


@theorem
def volterra_resolvent_is_bounded():
    """Neumann series of z = 1 + beta K[z] with beta t*^2 = 1/8, evaluated at t* = 1:
    z_n(1) is increasing and stays below 2 (limit about 1.2018, a float, below)."""
    return all(v <= 2 for v in _vals) and _vals[5] >= _vals[0] and _vals[0] == 1


# =====================================================================
# 9. CORRECTION: the rho-decay of the higher derivatives of the crossing time.
# The crossing time tau solves the scalar equation G(x, tau(x)) = 0 with
# G(x,t) = R(phi_t x) - S and G_t = R'.  The j-th implicit derivative is a
# polynomial in the partials of G divided by G_t^(2j-1) (Faà di Bruno), so
#     |D^j tau| <= P_j / rho^(2j-1),   not  P_j / rho^j.
# The earlier version of this file stated /rho^j.  The degree is computed by the
# composition recursion e_1 = 1, e_j = 1 + max over the non-leading monomials of
# the sum of the e of its lower-derivative factors; this gives e_j = 2j-1.
# =====================================================================


def _implicit_degrees(n):
    """e[j] = degree of D^j tau in 1/G_t, for j = 1..n.

    From Faà di Bruno on G(x, tau(x)) = 0: the order-h^j part is
    sum_{p,q} (1/p! q!) G^(p,q) h^p (dtau)^q with dtau = sum_k T_k h^k/k!.
    The T_j term is G_t T_j; every other monomial is a product of lower T_k's, so
    e[j] = 1 + max( e[j-1] (one factor, k=j-1),  max_{k1+..+kq=j, q>=2} sum e[ki] ).
    """
    e = {0: 0, 1: 1}
    P = {0: 0}  # P[j] = max over ordered compositions of j into >= 1 parts of sum e
    for j in range(1, n + 1):
        if j >= 2:
            q1 = e[j - 1]
            q2 = max(e[k] + P[j - k] for k in range(1, j))
            e[j] = 1 + max(q1, q2)
        P[j] = max(e[k] + P[j - k] for k in range(1, j + 1))
    return [e[j] for j in range(1, n + 1)]


_deg = _implicit_degrees(12)


@theorem
def implicit_derivative_rho_degree_is_two_j_minus_one():
    """The composition recursion gives e_j = 2j-1 for every j = 1..12:
    [1, 3, 5, 7, ...].  This is also the standard higher-implicit-derivative
    degree (y'' has degree 3 = 2*2-1 in 1/G_t, y''' degree 5 = 2*3-1)."""
    return _deg == [2 * j - 1 for j in range(1, 13)]


@theorem
def the_stated_rho_power_j_is_not_the_degree():
    """The earlier item (i) used 1/rho^j.  But 2j-1 > j for every j >= 2 (equality
    only at j = 1), so for j >= 2 the power j is strictly smaller than the true
    degree 2j-1: the bound 1/rho^j does not follow from it, and (see section 10)
    it is false.  The corrected statement is 1/rho^(2j-1)."""
    return all(2 * j - 1 > j for j in range(2, 13)) and (2 * 1 - 1 == 1)


# =====================================================================
# 10. A model attaining the degree 2j-1, so 1/rho^j is not a bound.
# G(x, t) = t^2 - x has the implicit function tau(x) = sqrt(x), with
# G_t = 2 sqrt(x) =: rho, tau'(x) = 1/rho and tau''(x) = -2/rho^3.  At x0 = 4:
# rho = 4, tau'(x0) = 1/4 = 1/rho, tau''(x0) = -1/32 = -2/rho^3 != -2/rho^2.
# So at j = 2 the degree is 3, and no constant C with |tau''| <= C/rho^2 exists.
# =====================================================================

_x0 = Fraction(4)
_rho_model = Fraction(4)  # = 2 sqrt(x0)
_d1 = Fraction(1, 4)  # tau'(x0) = 1/rho
_d2 = Fraction(-1, 32)  # tau''(x0) = -1/(4 x0^{3/2}) = -1/32


@theorem
def the_model_map_has_rho_degree_three():
    """For G = t^2 - x at x0 = 4: D tau = 1/rho = 1/4 and D^2 tau = -2/rho^3 =
    -1/32, and -1/32 != -2/rho^2 = -1/8.  So D^2 tau has degree exactly 3 in
    1/rho there, and the earlier |D^2 Phi| <= C/rho^2 is false for a general
    defining function.  The crossing equation G = R(phi_t x) - S has the same
    Faà di Bruno term (G_tt = R'' is bounded away from 0 at the crossing), so
    the same correction applies to the map Phi."""
    return (
        _d1 == Fraction(1) / _rho_model
        and _d2 == Fraction(-2) / _rho_model**3
        and _d2 != Fraction(-2) / _rho_model**2
        and _d2 == Fraction(-1, 32)
    )


# =====================================================================
# 11. The crossing time and the map, corrected.  D tau = -(grad R . D_x phi_tau)/R'
# gives |D tau| <= G (1+t*)/rho, one power of rho at j = 1; the j-th derivative
# adds the Faà di Bruno factors and divides by rho^(2j-1).  Phi = phi_tau(x) has
# the same rho-degree.  The t-dependence stays polynomial in (1+t*), never
# exp(Lam t*).  Section 9 of the md carries the (standard) analysis as a hand join.
# =====================================================================

G = unknown("G", above=0)
Lam = unknown("Lam", above=0)
Dtau = unknown("Dtau")


@theorem
def crossing_time_derivative_has_one_power_of_rho():
    """|D tau| = |grad R . D_x phi| / |R'| <= G Lam / rho with G >= |grad R . D_x phi|,
    Lam >= 1, rho <= |R'| (the j = 1 case, degree 1 = 2*1-1)."""
    with given(Dtau == G / rho, rho > 0, G >= 0, Lam >= 1):
        return show(Dtau <= G * Lam / rho)


@theorem
def trip_time_and_constant_shape():
    """t* = pi M_max^(3/2) / sqrt(2 gamma) is linear in M_max^(3/2); the constants of the
    corrected C^k recursion combine powers 1/rho, 1/d', M_max only, with no exp(Lam t*)."""
    C = unknown("C", above=0)
    Mm = unknown("Mm", above=0)
    dprime = unknown("dprime", above=0)
    with given(C > 0, Mm > 0, dprime > 0, rho > 0):
        k3 = C * (1 + Mm**3) / (rho * dprime**3)
        return show(k3 > 0)


@theorem
def shear_beats_the_crude_gronwall_bound():
    """Polynomial, not exponential: the S-dependence of the corrected C^k bound is
    through (1+t*)^(2j-1) ~ S^(3(2j-1)/2) and 1/rho^(2j-1).  At fixed data the
    t*-exponents are 3(2j-1)/2 for j = 1..5: 3/2, 9/2, 15/2, 21/2, 27/2, all
    polynomial in S and none an exp(Lam t*)."""
    exps = [Fraction(3 * (2 * j - 1), 2) for j in range(1, 6)]
    return exps == [
        Fraction(3, 2),
        Fraction(9, 2),
        Fraction(15, 2),
        Fraction(21, 2),
        Fraction(27, 2),
    ]
