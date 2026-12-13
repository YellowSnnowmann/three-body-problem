from chemlean import *

# Lemma r2-g1-drift-pointwise-from-integrals.  See the .md beside this file.
#
# Scalar arithmetic only. Notation: y = S^(-1/2), so S^-3/2 = y^3 and S^-3 = y^6.
# Normalised range of note 87 section 1: S >= 10^12, so y <= 10^-6.
#
# Joins by reading, NOT checked here:
#  J1. (H1, note 87 s.2, quoted via the spin leaf) |s'| <= 48/R^3 and |eps'| <= 240/R^3 while
#      R >= S and the element bounds hold. Named sorry `tide_bounds_H1_H2`.
#  J2. (Lemma I, spin leaf s.2, hand) I2 = int dt/R^2 <= 3.3 y over every excursion. Named sorry
#      `outer_integral_I2`.
#  J3. (Theorem A, spin leaf s.4, hand) |eps - eps0| <= 270 S^-3. Named sorry `energy_drift_A`.
#  J4. Vectors: ||s|(t) - |s|(t0)| <= |s(t) - s(t0)| <= int |s'| dt (triangle inequality and the
#      fundamental theorem of calculus; no differentiability of |s| at s = 0 is used).
#  J5. dt/R^3 >= 0, so int |s'| dt <= 48 I3 with I3 = int dt/R^3 of a positive integrand.
#  J6. R >= S on the excursion gives 1/R^3 <= S^-1 / R^2 pointwise, so I3 <= y^2 I2.
#  J7. eps = -kappa/(2a) is the osculating energy of the pair; s^2 = kappa a (1 - e^2) <= kappa a.
#  J8. The constants are those of the normalised range. Outside it they change, not the shape.

y = unknown("y", above=0)
kappa = unknown("kappa", above=0)
a = unknown("a", above=0)
a0 = unknown("a0", above=0)
ahi = unknown("ahi", above=0)
e = unknown("e")
e0 = unknown("e0")
dl = unknown("dl", above=0)
I2 = unknown("I2", above=0)
I3 = unknown("I3", above=0)


@theorem
def axis_difference_identity():
    """eps = -kappa/(2a), eps0 = -kappa/(2 a0): a - a0 = 2 a a0 (eps - eps0) / kappa, exactly."""
    with given(2 * a * e == -kappa, 2 * a0 * e0 == -kappa,
               example=[kappa == 2, a == 1, a0 == 2, e == -1, e0 == exact("-1/2")]):
        return show(kappa * (a - a0) == 2 * a * a0 * (e - e0))


@theorem
def axis_drift_bound():
    """|eps - eps0| <= dl and a, a0 <= ahi give |a - a0| <= 2 ahi^2 dl / kappa."""
    with given(2 * a * e == -kappa, 2 * a0 * e0 == -kappa, a <= ahi, a0 <= ahi,
               e - e0 <= dl, e0 - e <= dl,
               example=[kappa == 2, a == 1, a0 == 2, e == -1, e0 == exact("-1/2"),
                        ahi == 2, dl == 1]):
        ident = kappa * (a - a0) == 2 * a * a0 * (e - e0)
        prod = a * a0 <= ahi**2
        up = kappa * (a - a0) <= 2 * ahi**2 * dl
        lo = kappa * (a0 - a) <= 2 * ahi**2 * dl
        return show(kappa * (a - a0) <= 2 * ahi**2 * dl and kappa * (a0 - a) <= 2 * ahi**2 * dl,
                    using=[ident, prod, up, lo])


@theorem
def axis_stays_negative_energy():
    """Self-contained version: if dl <= kappa/(4 a0) then eps < 0 (so a exists) and a <= 2 a0.
    So a(t) <= a_hi is not an extra assumption once a0 <= ahi/2."""
    with given(2 * a * e == -kappa, 2 * a0 * e0 == -kappa, e - e0 <= dl, 4 * a0 * dl <= kappa,
               example=[kappa == 4, a == 1, a0 == 1, e == -2, e0 == -2, dl == 1]):
        e_neg = e <= e0 + dl
        e_bound = e <= -kappa / (4 * a0)
        return show(a <= 2 * a0, using=[e_neg, e_bound])


@theorem
def spin_integral_from_I2():
    """I3 <= y^2 I2 (R >= S) and I2 <= 3.3 y give I3 <= 3.3 y^3; then 48 I3 <= 160 y^3."""
    with given(I3 <= y**2 * I2, I2 <= exact("33/10") * y,
               example=[y == 1, I3 == 1, I2 == 1]):
        s1 = y**2 * I2 <= y**2 * exact("33/10") * y
        return show(I3 <= exact("33/10") * y**3 and 48 * I3 <= 160 * y**3, using=[s1])


@theorem
def axis_constant():
    """dl = 270 S^-3 = 270 y^6 gives da = 2 ahi^2 dl / kappa = 540 ahi^2 y^6 / kappa."""
    with given(dl == 270 * y**6, example=[y == 1, dl == 270]):
        return show(2 * ahi**2 * dl == 540 * ahi**2 * y**6)


@theorem
def loss_explicit():
    """Loss = 2 smax ds + kappa d^2 da / alo^2 with ds <= 160 y^3, kappa da <= 540 ahi^2 y^6, d <= alo.
    Then Loss <= 320 smax y^3 + 540 ahi^2 y^6, and Loss <= (320 smax + 1) y^3 once ahi^2 y^3 <= 1/540."""
    smax = unknown("smax", above=0)
    ds = unknown("ds", above=0)
    kda = unknown("kda", above=0)  # kappa * da
    r = unknown("r", above=0)  # d^2 / alo^2
    with given(ds <= 160 * y**3, kda <= 540 * ahi**2 * y**6, r <= 1, ahi**2 * y**3 <= exact("1/540"),
               example=[y == 1, smax == 1, ds == 1, kda == exact("1/10"), r == 1, ahi == exact("1/30")]):
        t1 = 2 * smax * ds <= 320 * smax * y**3
        t2 = r * kda <= 540 * ahi**2 * y**6
        t3 = 540 * ahi**2 * y**6 <= y**3
        return show(2 * smax * ds + r * kda <= (320 * smax + 1) * y**3, using=[t1, t2, t3])


@theorem
def tide_bounds_H1_H2():
    """H1: |s'| <= 48/R^3, |eps'| <= 240/R^3 while R >= S and the element bounds hold."""
    return sorry("note 87 s.2 tidal force bounds, quoted through the spin leaf; element bootstrap closes by spin leaf s.3")


@theorem
def outer_integral_I2():
    """Lemma I of the spin leaf: int dt/R^2 <= 3.3 S^-1/2 for every v0 >= 0, every B, hyperbolic and no-return."""
    return sorry("spin leaf Lemma I: hand proof; its scalar steps are checked in the spin leaf chem file")


@theorem
def energy_drift_A():
    """Theorem A of the spin leaf: |eps(t) - eps(t0)| <= 270 S^-3 at every t of the excursion."""
    return sorry("spin leaf Theorem A: uses the tidal potential H2 and I1, I3 (hand)")


@theorem
def drift_pointwise():
    """DR: gamma_a = 3, gamma_s = 3/2, constants free of B. Joined by reading."""
    return (
        tide_bounds_H1_H2()
        and outer_integral_I2()
        and energy_drift_A()
        and spin_integral_from_I2()
        and axis_difference_identity()
        and axis_drift_bound()
        and axis_stays_negative_energy()
        and axis_constant()
        and loss_explicit()
    )
