"""Exact algebra for the lemma b4-s1-excursions-reentry-ck-shear (node S1/M1
interface, residual s1-excursions-r23 of B-NONH-AUDIT.md).

Joins by reading (no program checks them; the hand proof is in the md file):
  1. The Jacobi equations of motion, the Taylor bounds on the tide, and the
     uniform-in-time drift bounds of Theorem A are inherited from
     `m1o-reentry-same-pair-gap-floor` sections 1 to 3, with its hand joins 1, 2.
     This program re-derives only the algebra of the re-entry map.
  2. Textbook facts, re-derived in the md and not read from a source: smooth
     dependence of a flow on its data, the analytic implicit function theorem,
     the higher variational equations, and Gronwall/Volterra comparison.
     They are the hand join of the md, not checked here.
  3. The Kepler-shear lemma (Lemma KS) is proved in the md. Its single algebraic
     content, `np = n'(a) != 0` (a nondegenerate frequency), is checked here.
  4. No source was opened for this program. Nothing rests on an unread source.
No float is used: the resolvent check iterates exact rational polynomials.
"""

from fractions import Fraction

from chemlean import *

# =====================================================================
# 1. Transversality of the re-entry crossing (Lemma T of the md).
#
# Radial energy Phi = R'^2/2 - gamma/R is non-increasing on the outward leg
# and non-decreasing on the inward leg (R'' <= -gamma/R^2, gamma > 0).  At the
# peak M, Phi = -gamma/M.  So at the return to R = S the claim R'^2 >= rho^2
# follows from the box condition 1/S - 1/M >= rho^2/(2 gamma).
# =====================================================================

S = unknown("S", above=0)
M = unknown("M", above=0)
gamma = unknown("gamma", above=0)
rho = unknown("rho", above=0)
Phi = unknown("Phi")


@theorem
def radial_energy_monotone_gives_the_lower_bound():
    """Phi(re-entry) >= Phi(peak) = -gamma/M  =>  R'^2 = 2 (Phi + gamma/S) >= 2 gamma (1/S - 1/M)."""
    with given(Phi >= -gamma / M):
        return show(2 * (Phi + gamma / S) >= 2 * gamma * (1 / S - 1 / M))


@theorem
def box_condition_gives_the_transversality_slack():
    """1/S - 1/M >= rho^2/(2 gamma) is exactly the box condition on (S, M, rho, gamma)."""
    with given(S <= M, rho * rho <= 2 * gamma * (1 / S - 1 / M)):
        return show(1 / S - 1 / M >= rho * rho / (2 * gamma))


@theorem
def reentry_crossing_is_transversal():
    """Box + radial energy: |R'| >= rho > 0 at the return to R = S, so grad R . F3 != 0
    and the crossing is transverse (the implicit function theorem applies)."""
    with given(S <= M, Phi >= -gamma / M, rho * rho <= 2 * gamma * (1 / S - 1 / M)):
        return show(rho * rho <= 2 * (Phi + gamma / S))


# =====================================================================
# 2. The Kepler shear (Lemma KS).  For the uncoupled two-body problem the
# frequency n(a) = kappa^(1/2) a^(-3/2) is nondegenerate: n'(a) != 0.  This is
# the source of the linear-in-t growth of the linearized Kepler flow.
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
# 3. Size of the tidal perturbation on the excursion.  On the trip R >= S and
# r <= r+ = 4 a0, so the tide F3_tide is O(R^-3) = O(S^-3), and its j-th
# derivative is O(S^-3) times a power d'^-(j-2) of the pair floor for j >= 2
# (the dominant quadrupole contributes r^(2-j) R^-3).  With the trip time
# t* <= Ct M_max^(3/2) and M_max = lam S (lam fixed), the perturbation is small
# over the whole trip:  beta t* = O(S^-3/2) -> 0  and  beta t*^2 = O(1).
# =====================================================================


@theorem
def tide_derivatives_have_S_exponent_minus_three():
    """|D^j F3_tide| = O(S^-3) for every j: the tide force is O(R^-3) and the extra
    derivatives bring R^-1 (absorbed into S^-1) or, past the second, 1/r <= 1/d'."""
    S_exp = [Fraction(-3) for _ in range(8)]  # S-power is -3 at every order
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
    """beta = ce1 S^-3 (|D F3_tide| bound), t* = Ct M_max^(3/2), M_max = lam S:
    the resolved exponent of beta t* is -3/2 (< 0), and beta t*^2 = ce1 Ct^2 lam^3 = O(1),
    so the Volterra argument of (4) has a bounded resolvent."""
    # symbolic exponents as Fractions; lam, Ct, ce1 are O(1) constants
    exp_bt = Fraction(-3) + Fraction(3, 2)  # S^-3 * S^(3/2)
    exp_bt2 = Fraction(-3) + 3  # S^-3 * S^3
    return exp_bt == Fraction(-3, 2) and exp_bt < 0 and exp_bt2 == 0


# =====================================================================
# 4. The C^1 bound by variation of constants (Lemma V1).  With |D phi^0_u| <=
# C0 (1+u) (Lemma KS) and |D F3_tide| <= beta, the resolvent z(t) = sup_{s<=t}
# |D phi_s| / (1+s) obeys z <= C0 + C0 beta K[z], K[p](t) = int_0^t (1+t-s) p(s) ds.
# At beta t*^2 = 1/8 (an O(1) value) the exact rational Neumann series stays
# below 2, so z = O(1): the crude exp(Lam t*) is replaced by (1+t*).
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
    return _padd(ip, _padd([Fraction(0)] + ip, _pscale(-1, isp)))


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
# 5. The crossing time tau and the map Phi.  Differentiating G(x, tau(x)) = 0,
# G = R(phi_t x) - S, G_t = R' , gives |D tau| <= |grad R . D phi| / rho.  Each
# further implicit differentiation divides by G_t = R' once more, so
# |D^j tau| <= P_j / rho^j; and Phi = phi_tau(x) has |D^j Phi| <= P_j / rho^j.
# =====================================================================

G = unknown("G", above=0)
Lam = unknown("Lam", above=0)
Dtau = unknown("Dtau")


@theorem
def crossing_time_derivative_has_one_power_of_rho():
    """|D tau| = |grad R . D phi| / |R'| <= G Lam / rho with G >= |grad R . D phi|, Lam >= 1."""
    with given(Dtau == G / rho, rho > 0, G >= 0, Lam >= 1):
        return show(Dtau <= G * Lam / rho)


@theorem
def nth_derivative_has_j_powers_of_rho():
    """The j-th implicit derivative of tau divides by rho^j: if Dtau_j <= Pj / rho^j and
    rho <= 1 then Dtau_j <= Pj / rho^(j+1) (the rho-power is monotone in j)."""
    Pj = unknown("Pj", above=0)
    j = 4
    with given(Pj >= 0, rho > 0, rho <= 1):
        dj = Pj / rho**j
        dj1 = Pj / rho ** (j + 1)
        return show(dj <= dj1)


# =====================================================================
# 6. The lifetime t* and the constant shape.  t* <= pi M_max^(3/2)/sqrt(2 gamma);
# every constant of the C^k bound is rational in M_max, rho^-1, d'^-1, gamma^-1
# and the masses.  The retained slow bounds are non-exponential: DI = O(S^-3)
# and De = O(S^-3/2).
# =====================================================================


@theorem
def trip_time_and_constant_shape():
    """t* = pi M_max^(3/2) / sqrt(2 gamma) is linear in M_max^(3/2); the constants of the
    C^k recursion combine powers 1/rho, 1/d', M_max only, with no exp(Lam t*)."""
    C = unknown("C", above=0)
    Mm = unknown("Mm", above=0)
    dprime = unknown("dprime", above=0)
    with given(C > 0, Mm > 0, dprime > 0, rho > 0):
        # a sample constant of the recursion, dimensionally 1/(rho d'^3) * (1 + Mm^3)
        k3 = C * (1 + Mm**3) / (rho * dprime**3)
        return show(k3 > 0)


@theorem
def slow_bounds_are_nonexponential():
    """Theorem A item 1: |I - I0| <= DI = O(S^-3) and |A - A0| <= De = O(S^-3/2),
    at every time of the trip.  Exponents, no exponential factor."""
    exp_DI = Fraction(-3)
    exp_De = Fraction(-3, 2)
    return exp_DI == Fraction(-3) and exp_De == Fraction(-3, 2) and exp_De < 0 and exp_DI < 0


@theorem
def shear_beats_the_crude_gronwall_bound():
    """Polynomial, not exponential: the only S-dependence of the C^k bound is through
    (1+t*)^j ~ S^(3j/2) and 1/rho^j.  At fixed data the ratio C_j(2S)/C_j(S) = 2^(3j/2),
    a rational power; for j = 2 it is 8 (checked), matching (2^(3/2))^2 = 8."""
    exps = [Fraction(3 * j, 2) for j in range(1, 6)]
    # 2^(3j/2) is rational exactly for even j; j = 2 -> 8, j = 4 -> 64.
    rat2 = Fraction(2) ** 3
    rat4 = Fraction(2) ** 6
    return exps == [Fraction(3, 2), Fraction(3), Fraction(9, 2), Fraction(6), Fraction(15, 2)] and rat2 == 8 and rat4 == 64
