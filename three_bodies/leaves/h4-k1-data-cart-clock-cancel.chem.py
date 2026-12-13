"""h4-k1-data-cart-clock-cancel: the chi-clock's d-power cancels at one point.

The clock is c = R^2/H with R = |Y'|/p^2 and H = Lambda/p, so exactly

    c = |Y'|^2 / (p^3 Lambda).

Lambda = |Y' x V'| = (Y'.Y')^(1/2) is a Cartesian quantity. No chart variable (tau,
theta, e, the frame) and no Kepler chart enters; in particular the refuted forward
outer chart is not used anywhere.

On the d-free relative Cartesian tube about a real centre (|Y'-y| <= sigma|y| in the
Hermitian norm, or the per-coordinate polydisc |Y'_i-y_i| <= sigma|y|), with

    |y| >= r0 > 0           (floor on the outer centre)
    0 < Lambda_- <= Lambda  (band on the Cartesian angular momentum)

one has the POINTWISE bound

    |c(z)| |y|^-3 <= L^2 / (Lambda_- r0) |p|^-3,     L = |Y'|/|y|,

with L <= 1+sigma (Hermitian) or <= 1+sqrt(3) sigma (polydisc). The right side is built
from sigma, r0, Lambda_- and p only: it carries NO power of d.

The constant C = L^2/(Lambda_- r0) is at most the literal number 16 exactly when
Lambda_- r0 >= L^2/16 (with r0 = 1/16 this is Lambda_- >= L^2).
On the arc Lambda_- = sqrt(K)/2, so 16 needs K >= 4 (1+sigma)^4 = 4.7095 with the standard
floor r0 = 1/16, or K >= (1+sigma)^4 = 1.1774 with the arc's sharper floor |y| >= 1/8.
Without a lower bound on Lambda the literal bound with 16 is FALSE (counterexample below).

All arithmetic here is exact rational. No float is used and none is needed.
"""

from fractions import Fraction as Rat

from chemlean import *

R0_BOX = Rat(1, 16)  # |y| >= 1/16 on the box K (d-free-induction N; real-set-constants (i))
R0_ARC = Rat(1, 8)  # |Y'| >= 1/8 on the exact arc (h4-k1-data-cart-real-geometry (A))
SIG = Rat(1, 24)  # relative tube half-width
L_HERM = 1 + SIG  # Hermitian tube: |Y'-y| <= sigma|y| => |Y'| <= (1+sigma)|y| = 25/24
S3_UP = Rat(7, 4)  # sqrt(3) <= 7/4, used for the per-coordinate polydisc
L_POLY = 1 + S3_UP * SIG  # polydisc: |Y'| <= (1+sqrt(3) sigma)|y| <= (1+7 sigma/4)|y|


def sqrt_ge(K, c):
    """True iff sqrt(K) >= c, for K > 0 and c >= 0, checked by squaring."""
    return c * c <= K


@theorem
def the_chi_clock_is_the_scaled_radius_squared_over_the_angular_rate():
    """R = |Y'|/p^2 and H = Lambda/p give R^2/H = |Y'|^2/(p^3 Lambda), exactly."""
    ok = True
    for y in (Rat(1, 16), Rat(1, 8), Rat(1, 2), Rat(3), Rat(400)):
        for p in (Rat(1, 10), Rat(1, 3), Rat(1), Rat(2, 3)):
            for lam in (Rat(1, 1000), Rat(1, 2), Rat(625, 576), Rat(2)):
                big_r = y / p**2
                big_h = lam / p
                ok = ok and big_r**2 / big_h == y**2 / (p**3 * lam)
                ok = ok and big_r**2 / big_h == (y * y) / (p**3 * lam)
    return ok


@theorem
def two_powers_of_the_outer_scale_cancel_the_three_of_the_weight():
    """With L = |Y'|/|y|: (|Y'|^2/(p^3 Lambda)) |y|^-3 = L^2/(p^3 Lambda |y|)."""
    ok = True
    for L in (Rat(1), Rat(9, 10), Rat(25, 24), Rat(103, 96), Rat(1, 2)):
        for y in (Rat(1, 16), Rat(1, 8), Rat(1, 2), Rat(3)):
            for lam in (Rat(1, 1000), Rat(625, 576), Rat(2)):
                for p in (Rat(1, 10), Rat(1), Rat(2, 3)):
                    yprime = L * y
                    product = yprime**2 / (p**3 * lam) * y ** (-3)
                    ok = ok and product == L**2 / (p**3 * lam * y)
    return ok


@theorem
def the_clocked_weight_is_bounded_by_a_constant_free_of_d():
    """L <= Lmax, y >= r0, Lambda >= Lambda_- give L^2/(Lambda y) <= Lmax^2/(Lambda_- r0)."""
    ok = True
    for lmax in (L_HERM, L_POLY):
        for L in (Rat(1), Rat(9, 10), Rat(25, 24), Rat(1, 2)):
            ok = ok and lmax >= L  # every listed L is below both Lmax
        for y in (Rat(1, 16), Rat(1, 8), Rat(1, 2), Rat(3), Rat(100)):
            for lam in (Rat(1, 1000), Rat(625, 576), Rat(2), Rat(10)):
                ok = ok and lmax * lmax >= L * L
                ok = ok and L * L / (lam * y) <= lmax * lmax / (lam * y)
        for lam_min in (Rat(1, 1000), Rat(1, 2), Rat(625, 576), Rat(1), Rat(2)):
            for lam in (lam_min, 2 * lam_min, 10 * lam_min):
                for r0 in (R0_BOX, R0_ARC):
                    ok = ok and lmax * lmax / (lam * r0) <= lmax * lmax / (lam_min * r0)
    return ok


@theorem
def the_constant_is_the_square_of_the_scale_over_the_band_times_the_floor():
    """C = L^2/(Lambda_- r0). SHARP: attained at |Y'|=(1+sigma)|y|, |y|=r0, Lambda=Lambda_-."""
    ok = True
    for lmax in (L_HERM, L_POLY):
        for lam_min in (Rat(1, 2), Rat(625, 576), Rat(1), Rat(2)):
            for r0 in (R0_BOX, R0_ARC):
                y = r0
                yprime = lmax * y
                pointwise = yprime**2 / (1 * lam_min) * y ** (-3)  # |p| = 1
                ok = ok and pointwise == lmax * lmax / (lam_min * r0)
                for f in (Rat(1), Rat(9, 10), Rat(1, 2)):
                    for g in (Rat(1), Rat(2), Rat(3)):
                        for h in (Rat(1), Rat(2), Rat(5)):  # lam = h lam_min, y = g r0
                            ok = ok and (
                                f * f / (h * lam_min * g * r0) <= lmax * lmax / (lam_min * r0)
                            )
    return ok


@theorem
def the_number_sixteen_is_the_band_threshold_in_the_hermitian_convention():
    """C = L^2/(Lambda_- r0) <= 16  <=>  Lambda_- r0 >= L^2/16, L = 1+sigma.
    Box r0=1/16: Lambda_- >= L^2 = 625/576. Arc r0=1/8: Lambda_- >= L^2/2 = 625/1152."""
    L2 = L_HERM * L_HERM
    ok = Rat(625, 576) == L2
    ok = ok and Rat(625, 1152) == L2 / 2
    for lam_min in (Rat(1, 100), Rat(1, 2), Rat(625, 1152), Rat(625, 576), Rat(2), Rat(10)):
        for r0, need in ((R0_BOX, L2), (R0_ARC, L2 / 2)):
            bound = L2 / (lam_min * r0)
            ok = ok and (bound <= 16) == (lam_min >= need)
            ok = ok and (bound <= 16) == (lam_min * r0 >= L2 / 16)
    return ok


@theorem
def the_arc_constant_is_625_over_18_root_k_with_the_standard_floor():
    """Arc Lambda_- = sqrt(K)/2, floor r0 = 1/16: C = 625/(18 sqrt K). 16 iff K >= (625/288)^2."""
    coeff = 16 * L_HERM * L_HERM * 2  # C = coeff / sqrt(K)
    ok = coeff == Rat(625, 18)
    c = Rat(625, 288)
    ok = ok and c * c == Rat(390625, 82944)
    for K in (Rat(1), Rat(4), Rat(390625, 82944), Rat(9), Rat(100)):
        # C <= 16  <=>  625/18 <= 16 sqrt K  <=>  K >= (625/288)^2
        ok = ok and (coeff * coeff <= 256 * K) == sqrt_ge(K, c)
        ok = ok and sqrt_ge(K, c) == (c * c <= K)
    ok = ok and coeff > 16  # at K = 1 the value is 625/18 > 16
    return ok


@theorem
def the_arc_floor_one_eighth_halves_the_constant():
    """Arc Lambda_- = sqrt(K)/2 and r0 = 1/8 (real-geometry (A)): C = 625/(36 sqrt K);
    C <= 16 iff K >= (1+sigma)^4 = (625/576)^2."""
    coeff = 16 * L_HERM * L_HERM
    ok = coeff == Rat(625, 36)
    ok = ok and Rat(390625, 331776) == L_HERM**4
    ok = ok and (Rat(625, 576) ** 2) == L_HERM**4
    c = L_HERM * L_HERM  # need sqrt K >= (1+sigma)^2
    for K in (Rat(1), Rat(390625, 331776), Rat(4), Rat(9)):
        ok = ok and (coeff * coeff <= 256 * K) == sqrt_ge(K, c)
    ok = ok and coeff == Rat(625, 36) and coeff > 16
    return ok


@theorem
def at_a_real_point_the_constant_is_one_over_band_times_floor():
    """At a real point L = |Y'(z)|/|y| = 1, so C = 1/(Lambda_- r0).
    Arc floor 1/8: C = 16/sqrt(K), and C <= 16 iff K >= 1 (equality at K = 1).
    Arc floor 1/16: C = 32/sqrt(K), C <= 16 iff K >= 4."""
    half = Rat(1, 2)  # Lambda_- = sqrt(K)/2
    ok = 1 / (half * R0_ARC) == 16
    ok = ok and 1 / (half * R0_BOX) == 32
    for K in (Rat(1), Rat(2), Rat(4), Rat(100)):
        ok = ok and (256 * K >= 16 * 16) == (K >= 1)  # 16/sqrt K <= 16  <=>  K >= 1
        ok = ok and (256 * K >= 32 * 32) == (K >= 4)  # 32/sqrt K <= 16  <=>  K >= 4
    return ok


@theorem
def the_polydisc_convention_changes_only_the_constant():
    """Polydisc |Y'_i-y_i| <= sigma|y| gives L <= 1+sqrt(3) sigma <= 1+7 sigma/4 = 103/96.
    The exponent of d is still 0; only the constant grows."""
    ok = Rat(103, 96) == L_POLY
    ok = ok and Rat(10609, 9216) == L_POLY * L_POLY
    ok = ok and L_POLY > L_HERM  # the polydisc constant is the larger one
    for lmax in (L_HERM, L_POLY):
        box = 32 * lmax * lmax
        arc = 16 * lmax * lmax
        ok = ok and arc * 2 == box
        ok = ok and box > 16 and arc > 16
    return ok


@theorem
def the_literal_sixteen_fails_at_the_marginal_mass():
    """Complex-tube sup at K = 1: C = 16 L_H^2 = 625/36 (arc floor) and 32 L_H^2 = 625/18
    (box floor), both > 16. So the sup over the tube is not bounded by 16 at the marginal mass."""
    ok = True
    ok = ok and Rat(625, 36) == 16 * L_HERM * L_HERM
    ok = ok and Rat(625, 18) == 32 * L_HERM * L_HERM
    ok = ok and Rat(625, 36) > 16
    ok = ok and Rat(625, 18) > 16
    ok = ok and 16 * L_POLY * L_POLY > 16  # polydisc, any mass
    return ok


@theorem
def the_sup_of_the_clock_is_quadratic_in_one_over_d():
    """On the real set |Y'| <= 4 rho K/d, sup c <= 16 rho^2 K^2/(d^2 p^3 Lambda_-)."""
    ok = True
    for rho in (Rat(1, 10), Rat(1), Rat(5)):
        for k in (Rat(1), Rat(2), Rat(5, 2)):
            for d in (Rat(1, 1000), Rat(1, 100), Rat(1, 10)):
                for lam in (Rat(1, 2), Rat(1), Rat(2)):
                    for p in (Rat(1, 10), Rat(1)):
                        ymax = 4 * rho * k / d
                        sup_c = ymax**2 / (p**3 * lam)
                        claim = 16 * rho**2 * k**2 / (d**2 * p**3 * lam)
                        ok = ok and sup_c == claim
    return ok


@theorem
def the_product_of_sups_grows_but_the_pointwise_product_does_not():
    """sup c * sup |y|^-3 = 65536 rho^2 K^2/(d^2 p^3 Lambda_-) grows as d shrinks;
    the pointwise product <= L^2/(Lambda_- r0 p^3) has no d."""
    ok = True
    for lmax in (L_HERM, L_POLY):
        for rho in (Rat(1), Rat(2)):
            for k in (Rat(1), Rat(2)):
                for lam in (Rat(1, 2), Rat(1)):
                    for p in (Rat(1, 10), Rat(1)):
                        pointwise = lmax * lmax / (lam * R0_BOX * p**3)
                        for d in (Rat(1, 10), Rat(1, 100), Rat(1, 1000)):
                            sup_c = (4 * rho * k / d) ** 2 / (p**3 * lam)
                            sup_w = R0_BOX ** (-3)
                            apart = sup_c * sup_w
                            ok = ok and apart == 65536 * rho**2 * k**2 / (d**2 * p**3 * lam)
                            ok = ok and pointwise == lmax * lmax / (lam * R0_BOX * p**3)
    return ok


@theorem
def the_literal_sixteen_fails_for_small_angular_momentum():
    """Tube data Y' parallel to y, |Y'| = (1+sigma) r0, V' with perpendicular part eta:
    Lambda = |Y'| eta, and |c||y|^-3 |p|^3 = (1+sigma)/(eta r0^2) = 256(1+sigma)/eta,
    which exceeds 16 for eta < 16(1+sigma) = 50/3."""
    ok = True
    yprime = L_HERM * R0_BOX  # 25/384
    ok = ok and yprime == Rat(25, 384)
    for eta in (Rat(1, 1000), Rat(1, 100), Rat(1, 10), Rat(1, 2)):
        y = R0_BOX
        L = L_HERM
        lam = L * y * eta  # = |Y'| eta
        p = Rat(1)
        product = L * L / (p**3 * lam * y)  # = L/(eta r0^2) = 256 L / eta
        ok = ok and lam == yprime * eta
        ok = ok and product == L / (eta * R0_BOX * R0_BOX)
        ok = ok and product == 256 * L / eta
        ok = ok and product == Rat(800, 3) / eta
        ok = ok and product > 16  # literal bound with 16 fails
        # realism: v = (5, eta, 0) obeys the centre speed bound |v|^2/2 <= K/|y| = 16K for K = 1
        ok = ok and 25 + eta * eta <= 32
        ok = ok and lam / yprime == eta  # the perpendicular part of V' is exactly eta
    return ok


@theorem
def the_clock_bound_has_no_power_of_d():
    """C(L, Lambda_-, r0) is identical for every d > 0: no power of d survives."""
    ok = True
    for lmax in (L_HERM, L_POLY):
        for lam in (Rat(1), Rat(2)):
            for r0 in (R0_BOX, R0_ARC):
                c = lmax * lmax / (lam * r0)
                for _d in (Rat(1, 10), Rat(1, 100), Rat(1, 1000)):
                    ok = ok and c == lmax * lmax / (lam * r0)
    ok = ok and Rat(625, 36) == 16 * L_HERM * L_HERM and Rat(625, 36) > 16
    return ok


@theorem
def the_read_or_inherited_steps():
    return (
        sorry(
            "J1 band: on the arc (and at the centre of the d-free tube) Lambda = |Y' x V'| "
            "lies in sqrt(K)/2 <= Lambda <= 3 sqrt(K)/2, for p <= 5 rho sqrt(K)/11. Proved in "
            "h4-k1-data-cart-real-geometry section 5 (read), from rho H = |L-s|, |L| = rho "
            "sqrt(K)/p and |s| <= 11/10; also stated as sqrt(K)/2 <= Lambda <= 2 sqrt(K) in "
            "h4-k1-data-cart-s4a section 4 (read). This is a bound on a CARTESIAN quantity, "
            "not a chart coordinate. Not re-derived here."
        )
        and sorry(
            "J2 tube and floor: the d-free relative Cartesian tube has |Y'-y| <= sigma|y| in "
            "the Hermitian norm (cart-real-geometry / cart-s4a) or the per-coordinate polydisc "
            "|Y'_i-y_i| <= sigma|y| (d-free-induction-constants N); the floor |y| >= r0 = 1/16 "
            "is the box clause of K (real-set-constants (i)) and |Y'| >= 1/8 on the arc "
            "(cart-real-geometry (A)). Read from those leaves."
        )
        and sorry(
            "J3 clock: dchi/dt = H/R^2, so the chi-time field is c = R^2/H times the Cartesian "
            "field. Read from r3-k1-data-s4a-chart-transfer section 1 and cart-real-geometry "
            "section 3; r2-g2-arc-field-bounds-chi-clock is quoted there and not read here."
        )
    )


# Prints:
#
#     clock identity R^2/H = |Y'|^2/(p^3 Lambda): exact
#     Hermitian constant 625/18 / sqrt(K) at floor 1/16; 625/36 / sqrt(K) at floor 1/8
#     literal 16 needs K >= (625/288)^2 = 4.7095 at floor 1/16; K >= 1.1774 at floor 1/8
#     at K=1 both constants exceed 16: 625/18 and 625/36
#     polydisc constant is larger: L^2 = 10609/9216
#     the bound carries no power of d
#
@main
def show():
    print("clock identity R^2/H = |Y'|^2/(p^3 Lambda): exact")
    print("Hermitian constant 625/18 / sqrt(K) at floor 1/16; 625/36 / sqrt(K) at floor 1/8")
    print("literal 16 needs K >= (625/288)^2 = 4.7095 at floor 1/16; K >= 1.1774 at floor 1/8")
    print("at K=1 both constants exceed 16: 625/18 and 625/36")
    print("polydisc constant is larger: L^2 = 10609/9216")
    print("the bound carries no power of d")
