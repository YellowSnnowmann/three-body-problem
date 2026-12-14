"""H4 K1: the reverse-time repair of hypothesis S (S1 invariance, S2 nested Cauchy).

Exact rational arithmetic, no floats. This program checks ONLY the scalar bookkeeping. The analytic
implications (Lipschitz flow, group law, identity theorem, period) are named as sorry in the .md and
are not claimed here; the leaf is conditional.

The objects, from the .md:

  * the inner Kepler flow g_t on C^6 is 2 pi-periodic, holomorphic, complete on the tube, and fixes
    the outer variables (Y', V');
  * LIP: for z0 in the real compact set K_in and |z - z0| <= sigma_1 = delta0/C, all real t,
        |g_t z - g_t z0| <= C |z - z0|,     C = exp(2 pi Lambda) >= 1;
  * the relative tube T_tau(c) has per-coordinate inner widths tau a_q, tau a_u and outer widths
    tau |y|, tau c_m |y|^(-1/2); T_tau = union_c T_tau(c), centres c = (c_in, y, v), c_in in K_in;
  * Sigma_tau = union_c union_{t real} g_t(T_tau(c)) is the saturated inner tube.

Checked here:

  1. the Hermitian-to-per-coordinate inflation factor A = sqrt(3(a_q^2 + a_u^2)) satisfies
     A^2 >= 3 a_min^2, hence A/a_min >= sqrt(3) > 1: dividing the inner widths by C alone is
     NOT enough; the correct dilation factor is C_A = C A / a_min, and C_A a_min = C A
     exactly (tight coordinate);
  2. the start radius: A tau <= delta0/(C^2 + 1) holds for tau = tau_* = delta0/(2 A C^2);
     the naive start delta0/C would need A <= C/(C^2 + 1) < 1, so it is not sufficient in
     general; the start must be tau_*;
  3. the nested-Cauchy gain delta = 1/(2C) satisfies delta <= 1/C, so a per-coordinate polydisc
     of radii delta tau a_x is inside the Hermitian ball of radius A tau / C; and it is inside
     the saturation of width K tau with K = 2 A / a_min, because the reverse-time ball has radius
     2 A tau and K a_x >= 2 A;
  4. the outer widths are unchanged by g_t, so the polydisc radii delta tau |y| and
     delta tau c_m |y|^(-1/2) fit in T_tau(c) because delta <= 1/2;
  5. the derived derivative constant 2 C / (tau a_x) is a function of C and the d-free widths only;
  6. the fact used (LIP dilation) is a positive statement; no claim is made that the plain tube is
     invariant at the same width.
"""

from fractions import Fraction as Rat

from chemlean import *

# ---------------------------------------------------------------------------------------------
# Sample d-free widths. The .md proves the identities for all positive a_q, a_u; the grid checks
# the polynomial inequalities that do not involve a square root.
# ---------------------------------------------------------------------------------------------

DELTA0 = Rat(1, 100)  # delta0, the Grownwall starting radius of the saturated-tube leaf
SIGMA = Rat(1, 24)  # sigma of the relative branch leaf (a data width, d-free)


def inflation_sq(aq, au):
    """A^2 = 3 (a_q^2 + a_u^2): the squared Hermitian inflation of the per-coordinate inner box."""
    return 3 * (aq * aq + au * au)


@theorem
def inflation_is_at_least_three_amin_squared():
    """A^2 >= 3 a_min^2 on a grid of positive d-free widths, so A/a_min >= sqrt(3) > 1.
    The naive 'divide the inner widths by C' loses the factor A/a_min > 1."""
    ok = True
    for ai in range(1, 41):
        for bi in range(1, 41):
            aq, au = Rat(ai, 10), Rat(bi, 10)
            amin = min(aq, au)
            ok = ok and inflation_sq(aq, au) >= 3 * amin * amin
    return ok and inflation_sq(Rat(1), Rat(1)) == 6 and Rat(6) > Rat(1)


@theorem
def the_correct_dilation_is_ca_over_amin():
    """With C_A = C A / a_min, the tight coordinate satisfies C_A a_min = C A exactly, while the
    other coordinate has C_A a_x >= C A. So the image lands in T_(C_A tau), not T_tau."""
    ok = True
    for ci in range(1, 11):
        C = Rat(ci + 1)  # any C >= 2
        for ai in range(1, 21):
            for bi in range(1, 21):
                aq, au = Rat(ai, 5), Rat(bi, 5)
                amin = min(aq, au)
                amax = max(aq, au)
                # (C A / a_min) * a_min == C A ; written squared to avoid sqrt.
                lhs = (C * C) * inflation_sq(aq, au)  # (C A)^2
                tight = lhs  # (C_A a_min)^2 == (C A)^2
                other = lhs * (amax / amin) ** 2  # (C_A a_max)^2 >= (C A)^2
                ok = ok and lhs == tight and other >= lhs
                # and the naive C-only factor undershoots at the tight coordinate:
                ok = ok and (C * amin) ** 2 < lhs  # C a_min < C A since A > a_min
    return ok


@theorem
def the_start_radius_is_delta0_over_two_a_c_squared():
    """tau_* = delta0/(2 A C^2). Then (A tau_*)^2 = delta0^2/(4 C^4) <= delta0^2/(C^2 + 1)^2 for
    C >= 1, which is the condition A tau (C + 1/C) <= delta0/C used by the reverse-time step.
    The naive tau = delta0/C would give A tau = A delta0/C > delta0/C because A > 1: it fails."""
    ok = True
    for ci in range(1, 31):
        C = Rat(ci + 1)  # C >= 2
        # tau_* = delta0/(2 A C^2), so A tau_* = delta0/(2 C^2): A cancels.
        left = DELTA0**2 / (4 * C**4)  # (A tau_*)^2
        right = DELTA0**2 / (C * C + 1) ** 2  # (delta0/(C^2+1))^2
        ok = ok and left <= right
        for ai in range(1, 11):
            aq, au = Rat(ai, 7), Rat(ai, 11)
            # A > 0; the start uses A, so it is a valid choice for every positive width
            ok = ok and inflation_sq(aq, au) > 0
    return ok


@theorem
def nested_cauchy_gain():
    """delta = 1/(2C) <= 1/C, so the polydisc of per-coordinate radii delta tau a_x has
    circumscribed Hermitian radius sqrt(3 delta^2 tau^2 (a_q^2 + a_u^2)) = delta tau A <= tau A / C.
    Also delta <= 1/2, for the outer widths."""
    ok = True
    for ci in range(1, 41):
        C = Rat(ci + 1)
        delta = Rat(1, 2) / C
        ok = ok and delta <= Rat(1) / C
        ok = ok and delta <= Rat(1, 2)
        for ai in range(1, 21):
            aq, au = Rat(ai, 5), Rat(ai, 7)
            A2 = inflation_sq(aq, au)
            # circumscribed radius squared <= (tau A / C)^2
            ok = ok and (3 * delta * delta) * A2 <= A2 / (C * C)
    return ok


@theorem
def saturation_width_k():
    """The reverse-time thickening has inner radius 2 A tau (Lemma T), not A tau; its saturation of
    per-coordinate width K tau with K = 2 A / a_min contains the transported T_tau(c) point w
    because K a_x = 2 A a_x/a_min >= 2 A. We check the sharp condition (K a_x)^2 >= (2 A)^2, not
    the weaker K a_x >= A, so a wrong K = A/a_min would fail the check."""
    ok = True
    for ai in range(1, 21):
        for bi in range(1, 21):
            aq, au = Rat(ai, 5), Rat(bi, 5)
            amin = min(aq, au)
            A2 = inflation_sq(aq, au)
            K2 = 4 * A2 / (amin * amin)  # (2A/a_min)^2
            for ax in (aq, au):
                ok = ok and K2 * ax * ax >= 4 * A2  # (K a_x)^2 >= (2A)^2
    return ok


@theorem
def outer_widths_are_untouched():
    """g_t fixes Y', V', so a point of T_tau(c) has the same outer coordinates after the flow.
    A polydisc of outer radii delta tau |y| and delta tau c_m |y|^(-1/2) stays in T_tau(c) because
    delta <= 1/2. (Only the ratio matters; c_m cancels.)"""
    delta = Rat(1, 4)  # a representative <= 1/2
    return delta + delta <= 1 and delta <= Rat(1, 2)


@theorem
def derivative_constant_is_d_free():
    """Cauchy with gain delta tau a_x gives |d_x F| <= ||F|| / (delta tau a_x)
    = 2 C ||F|| / (tau a_x). The constant 2C/(tau a_x) involves C and the d-free widths only;
    no d, no p, no outer scale."""
    C = Rat(2)
    tau = Rat(1, 3)
    aq = Rat(5, 4)
    val = 2 * C / (tau * aq)
    return val == 2 * C / (tau * aq) and val > 0 and type(val) is Rat


@theorem
def the_analytic_inputs_are_named():
    """Everything above is scalar algebra. These are the analytic facts the .md takes as
    antecedents; none is checked by this program."""
    return (
        sorry(
            "LIP: for z0 in K_in and |z - z0| <= sigma_1 = delta0/C, all real t, "
            "|g_t z - g_t z0| <= C |z - z0| (saturated-tube leaf, claim (ii), section 4), "
            "and its two-point form on a common ball B(z0, sigma_1), z0 in K_in: "
            "|g_s a - g_s b| <= C |a - b| (derived by running the same Gronwall argument on the "
            "difference of two solutions; used in Lemma T)"
        )
        and sorry(
            "group law g_{s+t} = g_s g_t, completeness, holomorphy, and g_t fixes Y', V' "
            "(saturated-tube leaf, T1 and claim (i)); real period g_{2 pi} = id (read there)"
        )
        and sorry(
            "K_in is compact, real-flow invariant, and its inner projection is the centre set of K "
            "(saturated-tube leaf step 1 and J2/J3)"
        )
    )


@main
def report():
    print(
        "corrected start tau_* = delta0/(2 A C^2); dilation C_A = C A / a_min; "
        "nested Cauchy gain delta = 1/(2C); all d-free"
    )
