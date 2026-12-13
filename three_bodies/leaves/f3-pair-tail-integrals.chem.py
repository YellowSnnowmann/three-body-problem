"""Leaf f3-pair-tail-integrals: closed-form tails for the spin and energy drift of a loose pair.

G = 1, so m3 stands for G m3. Units: length m, time s, m3 in m^3 s^-2, speeds in m s^-1.

Setting (after time t0, tau = t - t0): pair separation r <= A + u tau, leaver distance R >= R0 + w tau,
u < w, R0 > A, r >= rmin > 0. Write D0 = R0 - A, d = w - u (both positive), M = m1 + m2.

Joins made by reading (no program here checks them), all listed in f3-pair-tail-integrals.md:
- TIDAL: |f| <= 2 m3 r / (R - r)^3 (mean value bound on z/|z|^3, operator norm of its derivative is 2/|z|^3).
- SPIN: |L|' <= r |f| for L = x cross x'.   ENERGY: h' <= |x'| |f|.
- The integral of a bounded-by-integrand is bounded by the integral of the bound; the fundamental theorem
  of calculus for the primitives checked below; the continuity (open and closed) step of the bootstrap.
Sources: Brouwer and Clemence, Methods of Celestial Mechanics: NOT read, quoted from the task text only;
nothing rests on it, the tidal bound is derived by hand in the .md. Everything else is derived there.
"""

from chemlean import *

_A = unknown("A", "m", above=0)
_u = unknown("u", "m/s", above=0)
_d = unknown("d", "m/s", above=0)
_D0 = unknown("D0", "m", above=0)
_tau = unknown("tau", "s", above=0)

# s = D0 + d tau, and A + u tau = al + be s, with be = u/d and al = A - u D0/d.
_s = _D0 + _d * _tau
_be = _u / _d
_al = _A - _u * _D0 / _d


@theorem
def the_numerator_is_affine_in_the_shifted_denominator():
    """A + u tau = al + be s: the change of variable that makes both integrals elementary."""
    return show(_A + _u * _tau == _al + _be * _s)


@theorem
def the_energy_primitive_differentiates_to_the_integrand():
    """P(tau) = -(al/(2 s^2) + be/s)/d has P' = (al + be s)/(d s^3) * d = (A + u tau)/s^3.

    With s' = d: d/dtau(-al/(2 s^2)) = al d / s^3 and d/dtau(-be/s) = be d / s^2. The sum over d, put over
    s^3, is checked here as an identity of fractions. That these are derivatives is a hand join (calculus).
    """
    lhs = (_al * _d / _s**3 + _be * _d / _s**2) / _d
    return show(lhs == (_A + _u * _tau) / _s**3)


@theorem
def the_energy_tail_integral_closed_form():
    """int_0^inf (A + u tau)/(D0 + d tau)^3 dtau = P(inf) - P(0) = (al/(2 D0^2) + be/D0)/d
    equals A/(2 d D0^2) + u/(2 d^2 D0)."""
    lhs = (_al / (2 * _D0**2) + _be / _D0) / _d
    return show(lhs == _A / (2 * _d * _D0**2) + _u / (2 * _d**2 * _D0))


@theorem
def the_spin_primitive_differentiates_to_the_integrand_when_u_is_zero():
    """u = 0: int A^2/(D0 + d tau)^3 has primitive -A^2/(2 d s^2); derivative A^2 / s^3."""
    return show((_A**2 * 2 * _d / (2 * _d * _s**3)) == _A**2 / _s**3)


# The bootstrap on the energy.
@theorem
def the_bootstrap_closes_strictly():
    """Q = K sv + 2 K^2 with sv^2 >= 2a satisfies 2 K^2 (a + Q) < Q^2, so K sqrt(2(a+Q)) < Q.

    Q^2 - 2K^2(a+Q) = 2 K^3 sv + K^2 (sv^2 - 2a) > 0. Units are those of a pure number here: K is the
    drift in h per unit speed, so K has unit of speed (h and v^2 are both m^2/s^2; K v is a h).
    K is taken as a speed here (K v is then an energy).
    """
    k = unknown("k", "m/s", above=0)
    s = unknown("s", "m/s", above=0)
    a = unknown("a2", "m^2 s^-2", above=0)
    with given(s * s >= 2 * a):
        q = k * s + 2 * k * k
        return show(q * q - 2 * k * k * (a + q) > 0) and show(q * q > 2 * k * k * (a + q))


@theorem
def the_integrand_comparison():
    """0 < r <= rho and R - r >= dd > 0 give r/(R-r)^3 <= rho/dd^3, so the integrand is below its envelope."""
    r = unknown("r", "m", above=0)
    rho = unknown("rho", "m", above=0)
    gap = unknown("gap", "m", above=0)
    dd = unknown("dd", "m", above=0)
    with given(r <= rho, gap >= dd):
        return show(r / gap**3 <= rho / dd**3)


@theorem
def the_example_value_of_K_is_a_fraction():
    A, u, D0, d, m3 = 1, exact("1/10"), 4, exact("2/5"), 1
    K = 2 * m3 * (A / (2 * d * D0**2) + u / (2 * d**2 * D0))
    # 1/(2*(2/5)*16) = 5/64 ; (1/10)/(2*(4/25)*4) = (1/10)/(32/25) = 5/64 ; K = 2*(10/64) = 5/16.
    return K == exact("5/16")


@theorem
def the_spin_integral_for_u_positive_is_not_summable():
    """With u > 0, (A + u tau)^2/(D0 + d tau)^3 >= u^2 tau^2/((D0 + d tau)^3) and for tau >= D0/d the
    denominator is <= (2 d tau)^3, so the integrand is >= u^2/(8 d^3 tau): a harmonic tail, divergent.
    Checked here: for tau >= D0/d, u^2 tau^2/(D0 + d tau)^3 >= u^2/(8 d^3 tau). The divergence itself
    (integral of 1/tau) is a hand join.
    """
    with given(_tau * _d >= _D0):
        return show(_u**2 * _tau**2 / _s**3 >= _u**2 / (8 * _d**3 * _tau))


@theorem
def the_whole_lemma():
    return (
        the_numerator_is_affine_in_the_shifted_denominator()
        and the_energy_primitive_differentiates_to_the_integrand()
        and the_energy_tail_integral_closed_form()
        and the_spin_primitive_differentiates_to_the_integrand_when_u_is_zero()
        and the_bootstrap_closes_strictly()
        and the_integrand_comparison()
        and the_example_value_of_K_is_a_fraction()
        and the_spin_integral_for_u_positive_is_not_summable()
    )


@theorem
def the_tidal_bound_and_the_spin_and_energy_rates():
    """Not shown: |f| <= 2 m3 r/(R-r)^3, |L|' <= r|f|, h' <= |x'||f| for the three-body pair equation."""
    return sorry("tidal bound and the two rate bounds: vector calculus, proved by hand in the .md")


@theorem
def the_integral_of_the_bound_bounds_the_drift():
    """Not shown: the fundamental theorem of calculus and the continuity (bootstrap) argument."""
    return sorry("integration of differential inequalities and the open-closed bootstrap step")
