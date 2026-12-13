"""Leaf b4-x-integration-s1-drift: node S1 (inner passages during an excursion), assembled.

Node S1 of LEAF_B.md asks: an admitted exterior launch keeps every pair gap >= d up to re-entry,
or for the whole final leg. This program checks the scalar content of the S1 *gap floor* and, in
one place only, the sharpness that redirects the parent. The S1 floor is a strict-margin statement:
it uses the tidal force/potential bounds (H1/H2), the outer clock (Lemma I), the energy drift
(Theorem A) and the spin drift (Theorem B, upper bound) -- all elementary, and all re-derived by
hand in the .md beside this file with only the scalar algebra left to the program. It does NOT use
the averaging remainder (H3) or the grazing equality; those enter only the sharpness remark and the
launch-admission band, which are separate statements.

Joins made by reading, NOT checked here (see the .md beside this file):
 - J-instantiate. chemlean does not link the unknowns of different theorems; each named scalar below
   is the physical quantity of the chain, and the assembly joins the parts with `and`.
 - J-vec. The Newtonian equations in Jacobi variables, the vector identities R'' = |h|^2/R^3 -
   mt/R^2 + N.U, |N'| = |h|/R^2, V = v N + (h x N)/R, and s' = q x T. One-line hand algebra.
 - J-taylor. Taylor's theorem with integral remainder for F(z) = z/|z|^3 along the segment (the
   D^2F, D^3F norms are checked here; the remainder is textbook).
 - J-ode. Kepler flow smoothness / extension, and the swept angle Theta <= 2 pi < 7 (Kepler's
   second law for a conic arc outside the disc). Textbook; no named source read.
 - J-kepler. eps = -kappa/(2a), |s|^2 = kappa a (1-e^2), r >= qp and r <= Q on the osculating
   ellipse. Textbook.
 - J-mean. The Kepler mean tensor Mbar (normalisation and trace) is quoted from note 87 section 3;
   it is NOT used by the floor (only by the sharpness, through H3).

The single named sorry is `h3_averaging_remainder` (H3), used ONLY by `s1_sharpness_redirect`.
The floor theorem `s1_gap_floor_theorem` rests on no sorry. No float literal is used; every example
is an exact rational.
"""

from chemlean import *

# --- physical scalars (J-instantiate: each is the named quantity of the chain) ---
y = unknown("y", above=0)  # y = S^(-1/2)
S = unknown("S", above=0)  # the section radius
kappa = unknown("kappa", above=0)  # inner-pair GM
a = unknown("a", above=0)
a0 = unknown("a0", above=0)
a2 = unknown("a2", above=0)
ahi = unknown("ahi", above=0)
alo = unknown("alo", above=0)
d = unknown("d", above=0)  # the gap floor
e = unknown("e")
qp = unknown("qp", above=0)  # pericentre a(1-e)
qapo = unknown("qapo", above=0)  # apocentre a(1+e)
s0 = unknown("s0", above=0)
s2 = unknown("s2", above=0)
smax = unknown("smax", above=0)
ds = unknown("ds", above=0)
da = unknown("da", above=0)
deps = unknown("deps", above=0)
Cs = unknown("Cs", above=0)
Ca = unknown("Ca", above=0)
CL = unknown("CL", above=0)
j = unknown("j", above=0)  # the launch margin j_*
Loss = unknown("Loss", above=0)
J0 = unknown("J0")
J2 = unknown("J2")
cband = unknown("cband", above=0)  # order-k band half-width C_k y^(k+1)
x = unknown("x")  # order-k minimum min_w B_k
mk = unknown("mk")
m = unknown("m", above=0)
Cc = unknown("Cc", above=0)


# ---------------------------------------------------------------------------
# 1. J-peri: the launch margin factorises, and d <= a picks the pericentre factor.
# ---------------------------------------------------------------------------


@theorem
def J_factorisation():
    """qp = a(1-e), qapo = a(1+e): (kappa/a)(qp-d)(qapo-d) = kappa a(1-e^2) - 2 kappa d
    + kappa d^2/a = J."""
    with given(
        1 - e**2 == (1 - e) * (1 + e),
        example=[kappa == 1, a == 1, e == exact("1/2"), d == exact("1/4")],
    ):
        left = (kappa / a) * (a * (1 - e) - d) * (a * (1 + e) - d)
        right = kappa * a * (1 - e**2) - 2 * kappa * d + kappa * d**2 / a
        return show(left == right)


@theorem
def J_sign_rule_and_J_peri():
    """d <= a and qp >= d: qapo - d >= a - d >= 0, so J >= 0; and qapo - d <= 2a, so
    J <= 2 kappa (qp - d), i.e. qp - d >= J/(2 kappa). The pericentre gap floor from the
    launch margin (J-peri)."""
    with given(
        d <= a,
        e >= 0,
        e < 1,
        qp == a * (1 - e),
        qapo == a * (1 + e),
        qp >= d,
        example=[
            kappa == 1,
            a == 1,
            e == exact("1/2"),
            d == exact("1/4"),
            qp == exact("1/2"),
            qapo == exact("3/2"),
        ],
    ):
        apo = show(qapo - d >= 0)
        gap = show(qapo - d <= 2 * a)
        peri = show(qp - d >= (kappa / a) * (qp - d) * (qapo - d) / (2 * kappa), using=[apo, gap])
        return apo and gap and peri


# ---------------------------------------------------------------------------
# 2. The tidal bounds (H1/H2), inlined: the two norm polynomials and the constants.
# ---------------------------------------------------------------------------

_cc = unknown("cc")  # the cosine of the angle between z and h
_l1 = unknown("l1")
_l2 = unknown("l2")


@theorem
def tidal_second_derivative_bound():
    """|D^2F[h,h]|^2 = 45 cc^4 - 18 cc^2 + 9 <= 36 for |cc| <= 1 (z, h unit), so
    |D^2F(z)[h,h]| <= 6 |h|^2/r^4. Equality for h || z."""
    with given(_cc * _cc <= 1, _cc * _cc >= 0, example=[_cc == 0]):
        return show(45 * _cc**4 - 18 * _cc**2 + 9 <= 36)


@theorem
def tidal_third_derivative_bound():
    """With C2 = (15 cc^2-3)/2 and C3 = (15 cc-35 cc^3)/2 (the t^2, t^3 coefficients of
    (1+2cc t+t^2)^(-3/2)): C3^2 + 2 cc C3 C2 + C2^2 <= 16, so |D^3F(z)[h,h,h]| <= 24 |h|^3/r^5."""
    c2 = (15 * _cc**2 - 3) / 2
    c3 = (15 * _cc - 35 * _cc**3) / 2
    with given(_cc * _cc <= 1, _cc * _cc >= 0, example=[_cc == 0]):
        return show(c3**2 + 2 * _cc * c3 * c2 + c2**2 <= 16)


@theorem
def tidal_mass_fractions():
    """l1 + l2 = 1, l1, l2 > 0 give l1 l2 <= 1/4 and l1^2 + l2^2 = 1 - 2 l1 l2 <= 1, the mass
    factors in the C2, C3 constants."""
    with given(
        _l1 > 0,
        _l2 > 0,
        _l1 + _l2 == 1,
        example=[_l1 == exact("1/2"), _l2 == exact("1/2")],
    ):
        return show(_l1 * _l2 <= exact("1/4")) and show(_l1**2 + _l2**2 <= 1)


@theorem
def tidal_constants_at_half():
    """Segment cone theta = 1/2: 1/(1-theta)^3 = 8 and 1/(1-theta)^4 = 16, so C1 = 2 m3*8 = 16 m3
    (|T| <= C1 r/R^3), C4 = 8 m3 (|Psi*| <= C4 r^2/R^3), C5 = 3 m3*16 = 48 m3,
    C3 <= (3/4) m_tot*16 = 12 m_tot, with |grad_Y Psi*| <= C5 r^2/R^4 and
    |Y'' + mt N/R^2| <= C3 r^2/R^4."""
    th = exact("1/2")
    return (
        2 / (1 - th) ** 3 == 16
        and 1 / (1 - th) ** 3 == 8
        and 3 / (1 - th) ** 4 == 48
        and exact("3/4") / (1 - th) ** 4 == 12
    )


# ---------------------------------------------------------------------------
# 3. The outer clock (Lemma I): the constant arithmetic.
# ---------------------------------------------------------------------------


@theorem
def outer_clock_constants():
    """The outer clock is a function of the speed drop W = v0 - v alone. The speed-drop algebra
    gives W <= 3.2 y for every v0 >= 0 and every energy sign, and I2 = int dt/R^2 = int dw/Lambda
    <= W/(1-26/S). The numeric facts: 3.2/(1-26/1000) <= 3.3, (2/3) + 7 <= 8, and I2 <= 3.3 y
    pushes to I3 = int R^-3 dt <= S^-1 I2 <= 3.3 y^3 for R >= S."""
    c = exact("16/5") / (1 - exact("26") / 1000)
    return (
        c <= exact("33/10")  # I2 <= 3.3 y
        and exact("2/3") + 7 <= 8  # int(|R'|R^-4 + |N'|R^-3) dt <= 8 S^-3
        and exact("26") * exact("33/10") <= exact("86")  # 26 * 3.3 <= 86, the 26/S headroom
    )


# ---------------------------------------------------------------------------
# 4. Theorem A (energy, exponent 3) and Theorem B (spin upper bound, exponent 3/2).
# ---------------------------------------------------------------------------


@theorem
def energy_to_axis():
    """2 a eps = -kappa and 2 a0 eps0 = -kappa give the exact identity kappa (a - a0)
    = 2 a a0 (eps - eps0). With a, a0 <= ahi and |eps - eps0| <= deps:
    |a - a0| <= 2 ahi^2 deps/kappa."""
    eps = unknown("eps")
    eps0 = unknown("eps0")
    with given(
        2 * a * eps == -kappa,
        2 * a0 * eps0 == -kappa,
        a <= ahi,
        a0 <= ahi,
        eps - eps0 <= deps,
        eps0 - eps <= deps,
        example=[
            kappa == 2,
            a == 1,
            a0 == 2,
            eps == -1,
            eps0 == exact("-1/2"),
            ahi == 2,
            deps == 1,
        ],
    ):
        ident = show(kappa * (a - a0) == 2 * a * a0 * (eps - eps0))
        bound = show(kappa * ((a - a0) if a >= a0 else (a0 - a)) <= 2 * ahi**2 * deps)
        return ident and bound


@theorem
def spin_upper_bound():
    """|s'| = |q x T| <= r |T| <= C1 r^2/R^3 (the tidal bound |T| <= C1 r/R^3, r <= 2 ahi;
    the factor is r^2, NOT r), and I3 <= 3.3 y^3: ds <= Cs y^3 with Cs = 3.3 C1 (2 ahi)^2.
    Free of the turn radius B, v0, the outer energy and the duration."""
    C1 = unknown("C1", above=0)
    I3 = unknown("I3", above=0)
    with given(
        ds <= C1 * (2 * ahi) ** 2 * I3,
        exact("33/10") * y**3 >= I3,
        C1 > 0,
        ahi > 0,
        example=[ds == 1, C1 == 1, ahi == 1, I3 == 1, y == 1],
    ):
        return show(ds <= (exact("33/10") * C1 * (2 * ahi) ** 2) * y**3)


# ---------------------------------------------------------------------------
# 5. The loss, the threshold, and the re-entry margin.
# ---------------------------------------------------------------------------


@theorem
def loss_composition():
    """Loss = 2 smax ds + kappa d^2 da/alo^2. With ds <= Cs y^3, da <= Ca y^3 (da's y^6 raised to
    y^3 since y <= 1) and d^2/alo^2 <= 1: Loss <= CL y^3, CL = 2 smax Cs + kappa Ca."""
    with given(
        ds <= Cs * y**3,
        da <= Ca * y**3,
        y <= 1,
        d <= alo,
        alo > 0,
        kappa > 0,
        smax >= 0,
        example=[
            smax == 1,
            kappa == 1,
            d == 1,
            alo == 1,
            ds == 1,
            da == 1,
            Cs == 1,
            Ca == 1,
            y == 1,
        ],
    ):
        spin_part = show(2 * smax * ds <= 2 * smax * Cs * y**3)
        axis_frac = show(d**2 / alo**2 <= 1)
        axis_part = show(kappa * d**2 * da / alo**2 <= kappa * da, using=[axis_frac])
        tot = 2 * smax * ds + kappa * d**2 * da / alo**2
        return show(tot <= (2 * smax * Cs + kappa * Ca) * y**3, using=[spin_part, axis_part])


@theorem
def threshold_gives_the_quarter_margin():
    """Loss <= CL y^3 with y^3 = 1/S and j S >= 4 CL give Loss <= j/4; with j <= J0 and
    J0 - Loss <= J2, the re-entry margin is J2 >= 3 j/4 (>= j/2)."""
    with given(
        CL >= 0,
        j > 0,
        Loss <= CL * y**3,
        j * S >= 4 * CL,
        y**3 == 1 / S,
        S > 0,
        j <= J0,
        J0 - Loss <= J2,
        example=[CL == 1, j == 4, Loss == 1, S == 1, y == 1, J0 == 4, J2 == 3],
    ):
        quarter = show(Loss <= j / 4)
        margin = show(3 * j / 4 <= J2)
        return quarter and margin


@theorem
def fractional_power_orders():
    """y <= 1 (S >= 1): y^6 <= y^3, so the axis drift (exponent 3) is dominated by the spin drift in
    the loss; and y^3 >= y^4 >= y^5, so the parabolic (zero-speed) outer tail S^-3/2 dominates the
    hyperbolic tail S^-2."""
    with given(y <= 1, y > 0, example=[y == 1]):
        return show(y**6 <= y**3) and show(y**3 >= y**4) and show(y**3 >= y**5)


# ---------------------------------------------------------------------------
# 6. The sharpness that redirects the parent: 5/2 is false for the net spin change.
# ---------------------------------------------------------------------------


@theorem
def five_halves_is_false_for_net_spin():
    """A radial launch family has | |s(T)| - |s0| | >= 3 m S^-3/2 = 3 m y^3 with m = |mu| e0^2 |c0|.
    For any C with C y^2 < 3 m: C y^5 < 3 m y^3. So no bound C S^-5/2 holds for the net ds; the
    true exponent is 3/2, and 5/2 survives only as the residual after the secular term A(t)."""
    with given(
        Cc * y**2 < 3 * m,
        y > 0,
        y <= 1,
        m > 0,
        Cc > 0,
        example=[Cc == 1, m == 1, y == exact("1/2")],
    ):
        return show(Cc * y**5 < 3 * m * y**3)


# ---------------------------------------------------------------------------
# 7. The launch-admission band: the trichotomy and the order regress.
# ---------------------------------------------------------------------------


@theorem
def band_trichotomy():
    """For real x and c > 0 exactly one of x > c (clear), x < -c (hit), or |x| <= c (undecided)
    holds: the three-valued output of the launch test. Exhaustive and disjoint."""
    with given(cband > 0, example=[x == 0, cband == 1]):
        if x > cband:
            return show(not (x < -cband) and not (abs(x) <= cband))
        else:
            if x < -cband:
                return show(not (x > cband) and not (abs(x) <= cband))
            else:
                return show(abs(x) <= cband)


@theorem
def regress_slope():
    """min_w B_k = J0(d) + m_k with m_k independent of d, and J0(d) = (kappa/a0)d^2 - 2 kappa d
    + s0^2 has dJ0/dd = 2 kappa d/a0 - 2 kappa = -2 kappa (1 - d/a0) < 0 for 0 < d < a0. So the
    undecided band is a nonempty interval of width Theta(S^-(k+1)/2) in d at every finite order."""
    with given(kappa > 0, a0 > 0, d > 0, d < a0, example=[kappa == 1, a0 == 1, d == exact("1/2")]):
        slope = show(2 * kappa * d / a0 - 2 * kappa < 0)
        return slope and show(2 * kappa * d / a0 - 2 * kappa == -2 * kappa * (1 - d / a0))


# ---------------------------------------------------------------------------
# 8. The one named input: H3, needed ONLY for the sharpness.
# ---------------------------------------------------------------------------


@theorem
def h3_averaging_remainder():
    """H3 and Corollary C: | |s(t)|^2 - |s0|^2 - 15 mu |s0| e0^2 G(t) | <= C S^-5/2, with the
    explicit zero-mean Kepler primitive W and the mean tensor Mbar. Hand proof in
    r2-g1-drift-averaging-remainder-h3 and b4-s1-excursions-sharp-drift-constants. Needed ONLY for
    the sharpness direction; the floor theorem s1_gap_floor_theorem does not use it."""
    return sorry(
        "averaging remainder H3 and Corollary C (note 87 section 3, the zero-mean Kepler primitive "
        "W and the mean tensor Mbar): hand proof in r2-g1-drift-averaging-remainder-h3 and "
        "b4-s1-excursions-sharp-drift-constants; used only for the sharpness direction, not by the "
        "floor"
    )


# ---------------------------------------------------------------------------
# 9. The assembly: the floor (no sorry), the sharpness (H3), the band (node P).
# ---------------------------------------------------------------------------


@theorem
def s1_gap_floor_theorem():
    """Node S1, the gap floor (the obligation): for an admitted launch the excursion and the final
    leg keep every gap >= d and the re-entry margin is >= 3 j/4. Built from J-peri, the tidal
    norms, the outer clock, the energy/spin drifts and the loss composition. NO averaging
    remainder, NO grazing equality: the floor is a strict-margin statement. Rests on no sorry."""
    return (
        J_factorisation()
        and J_sign_rule_and_J_peri()
        and tidal_second_derivative_bound()
        and tidal_third_derivative_bound()
        and tidal_mass_fractions()
        and tidal_constants_at_half()
        and outer_clock_constants()
        and energy_to_axis()
        and spin_upper_bound()
        and loss_composition()
        and threshold_gives_the_quarter_margin()
        and fractional_power_orders()
    )


@theorem
def s1_sharpness_redirect():
    """The parent-redirecting sharpness: the net spin change ds has exact size S^-3/2, so the
    exponent 5/2 is FALSE. This is the ONE place H3 is needed, and the floor does not use it."""
    return h3_averaging_remainder() and five_halves_is_false_for_net_spin()


@theorem
def s1_band_structure():
    """The launch-admission decision: an exhaustive, disjoint trichotomy (clear / hit / undecided)
    with the order regress keeping the undecided band nonempty at every finite order. The exact
    equality min_t J = 0 is node P2/P3 (CORE-c3-p2), open; it is NOT a step of the floor."""
    return band_trichotomy() and regress_slope()


@theorem
def s1_drift_assembly():
    """The whole S1 drift leaf: the floor (proved, no sorry), the sharpness (needs H3), and the
    band structure (equality handed to node P)."""
    return s1_gap_floor_theorem() and s1_sharpness_redirect() and s1_band_structure()


# Prints:
#
#     Node S1 drift assembly: floor proved in-file; sharpness needs H3; band equality is node P
#
@main
def show_it():
    print(
        "Node S1 drift assembly: floor proved in-file; sharpness needs H3; band equality is node P"
    )
