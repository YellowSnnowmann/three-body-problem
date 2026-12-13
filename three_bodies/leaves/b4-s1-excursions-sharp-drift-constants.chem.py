"""Leaf b4-s1-excursions-sharp-drift-constants: the scalar arithmetic of the S1 excursion drift.

This program checks only SCALAR algebra: the arithmetic of the matched constants of the four
statements (H3, Theorem A, the two-sided |s| estimate, Corollary C), the pointwise DR inputs, the
sharpness inputs (exponent 3/2 attained, 5/2 false), the vector form at e0 = 0, and the constants
as monotone functions of a general angular-momentum bound H.

Notation. Normalised units a0 = 1, G M_total = 1. y = S^(-1/2), so 1/S = y^2 and S >= 10^12 is
y <= 10^-6. rho = max(1, (H+1)/5) is the normalised angular-momentum height, so |h| <= 5 rho and
rho y <= 10^-6. All four statements keep their H = 5 constants once rho y <= 10^-6; the explicit
H dependence is the line rho = max(1, (H+1)/5).

The analytic content (the tidal force/potential bounds H1 of note 87 section 2, and the explicit
zero-mean Kepler primitive W1 with its bound) is a hand proof in the .md beside this file. Each
such step is a named `sorry` at the bottom. No evidence claim is made here; no float run is used.
"""

from chemlean import *

y = unknown("y", above=0)
rho = unknown("rho", above=0)
H = unknown("H", above=0)


# ---------------------------------------------------------------------------
# 1. The radial clock and Lemma I, with the general-H angular momentum.
#    The only place H enters is |Lambda - 1| <= (H^2+1)/S = (H^2+1) y^2.
# ---------------------------------------------------------------------------


@theorem
def angular_momentum_height_bound():
    """rho >= (H+1)/5 gives H^2 + 1 <= 26 rho^2, the same form 26/S as the H = 5 case."""
    with given(rho >= (H + 1) / 5, H >= 0, rho >= 0):
        # 26 rho^2 - (H^2+1) >= 26(H+1)^2/25 - H^2 - 1 = (H^2 + 52 H + 1)/25 >= 0
        return show(H**2 + 1 <= 26 * rho**2)


@theorem
def lambda_slack_general_h():
    """|Lambda - 1| <= 26 rho^2 y^2 = 26 rho^2 / S; times the variation of 1/R (<= 2 y^2) is 52 rho^2 y^4."""
    with given(rho * y <= exact("1e-6"), y > 0, rho >= 0):
        # 26 rho^2 y^2 * 2 y^2 = 52 rho^2 y^4, and 52 rho^2 y^4 <= y^2/10 since rho y <= 1e-6
        return show(52 * rho**2 * y**4 <= exact("1/10") * y**2)


v0 = unknown("v0", above=0)
W = unknown("W", above=0)
I2 = unknown("I2", above=0)
I3 = unknown("I3", above=0)


@theorem
def speed_drop_general_h():
    """(J2) W v0 <= 2 y^2 + 52 rho^2 y^4 and W <= v0 give W <= (3/2) y, for every v0 and any H."""
    with given(
        W >= 0,
        W <= v0,
        W * v0 <= 2 * y**2 + 52 * rho**2 * y**4,
        rho * y <= exact("1e-6"),
        y > 0,
        example=[y == exact("1e-7"), rho == 1, W == exact("1e-7"), v0 == exact("1e-7")],
    ):
        sq = W**2 <= W * v0
        small = 52 * rho**2 * y**4 <= exact("1/100") * y**2
        return show(W**2 <= (exact("3/2") * y) ** 2, using=[sq, small])


@theorem
def angular_clock_general_h():
    """dt/R^2 = dw/Lambda, so I2 (1 - 26 rho^2 y^2) <= W; with W <= (3/2) y, I2 <= 3.3 y."""
    with given(
        I2 * (1 - 26 * rho**2 * y**2) <= W,
        W <= exact("3/2") * y,
        rho * y <= exact("1e-6"),
        example=[y == exact("1e-7"), rho == 1, I2 == exact("1e-8"), W == exact("1e-7")],
    ):
        slack = I2 * (1 - 26 * rho**2 * y**2) >= I2 * exact("99/100")
        return show(I2 <= exact("33/10") * y, using=[slack])


@theorem
def moments_general_h():
    """R >= S gives I3 <= S^-1 I2 <= 3.3 y^3 and I4 <= S^-2 I2 <= 3.3 y^5, uniformly in H and B."""
    with given(
        I3 <= y**2 * I2,
        I2 <= exact("33/10") * y,
        y > 0,
        example=[y == exact("1e-7"), I2 == exact("1e-8"), I3 == exact("1e-23")],
    ):
        return show(I3 <= exact("33/10") * y**3)


# ---------------------------------------------------------------------------
# 2. Theorem A: the energy drift constant is 270, for every H with rho y <= 10^-6.
# ---------------------------------------------------------------------------


@theorem
def theorem_A_constant_general_h():
    """|eps - eps0| <= 64 y^6 + 300 (2/3 y^6 + H y^6 I2) <= 270 y^6, using 990 H y <= 6."""
    with given(
        I2 <= exact("33/10") * y,
        H * y <= exact("1/165"),
        y > 0,
        example=[y == exact("1e-7"), H == 1, I2 == exact("1e-8")],
    ):
        return show(
            64 * y**6 + 300 * (exact("2/3") * y**6 + H * y**6 * I2) <= 270 * y**6
        )


# ---------------------------------------------------------------------------
# 3. H3: the |s|^2 remainder after subtracting the true integral A = 15 mu |s0| e0^2 Gamma.
#    Sharp constant 7950 y^5 (was 10^5 in note 87). The matched terms are:
#      octupole 1200 I4 <= 3960 y^5; boundary/weight/perturbed flow <= C_W-terms;
#      freezing <= C I3 y^3; squared increment <= 25091 y^6; leading |s0| factor.
# ---------------------------------------------------------------------------


s0 = unknown("s0", above=0)
mu = unknown("mu", above=0)
e0 = unknown("e0", above=0)


@theorem
def h3_remainder_sharp_constant():
    """|s0| (7920+1) y^5 + 25091 y^6 <= 7950 y^5 for |s0| <= 1, y <= 10^-6."""
    with given(s0 >= 0, s0 <= 1, y <= exact("1e-6"), y > 0,
               example=[y == exact("1e-7"), s0 == 1]):
        small = 25091 * y**6 <= 29 * y**5
        return show(s0 * (7920 + 1) * y**5 + 25091 * y**6 <= 7950 * y**5, using=[small])


@theorem
def h3_component_octupole():
    """The octupole torque term: |int q x T1| <= r |T1| I4 <= 4 * 300 I4 <= 1200 * 3.3 y^5 <= 3960 y^5."""
    with given(I3 <= exact("33/10") * y**3, y > 0,
               example=[y == exact("1e-7"), I3 == exact("1e-23")]):
        i4 = I3 * y**2  # I4 <= S^-1 I3 <= y^2 I3
        return show(1200 * i4 <= 3960 * y**5)


@theorem
def h3_component_squared_increment():
    """The quadratic term: |Delta s|^2 <= (48 I3)^2 <= (48 * 3.3)^2 y^6 <= 25091 y^6."""
    with given(I3 <= exact("33/10") * y**3, y > 0,
               example=[y == exact("1e-7"), I3 == exact("1e-23")]):
        return show((48 * I3) ** 2 <= 25091 * y**6)


# ---------------------------------------------------------------------------
# 4. The two-sided |s| estimate: | |s| - |s0| - A/(2|s0|) | <= 17000 y^5, for |s0| >= y.
# ---------------------------------------------------------------------------


@theorem
def two_sided_s_sharp_constant():
    """(7921/2) y^5 + (25091/2) y^6/s0 + (25 y^3)^2 s0^2/(2 s0^3) <= 17000 y^5, for s0 >= y."""
    with given(s0 >= y, y > 0, y <= exact("1e-6"), s0 <= 1,
               example=[y == exact("1e-7"), s0 == exact("1e-7")]):
        a = exact("7921") / 2 * y**5
        b = exact("25091") / 2 * y**6 / s0
        c = (25 * y**3) ** 2 * s0**2 / (2 * s0**3)
        small = y**6 / s0 <= y**5
        return show(a + b + c <= 17000 * y**5, using=[small])


# ---------------------------------------------------------------------------
# 5. Corollary C: the quartic Q(w) = int P(z)(F + z F1) dz agrees with the true
#    Gamma(t) to C_C y^5, for EVERY launch speed, using v0 W <= 5/S. The three pieces:
#      (i)   1/Lambda for 1:          27 y^2 * (1/2) I3 <= 50 y^5
#      (ii)  1/R for P(w):            (1/2) 300 y^4 W <= 500 y^5, W <= 3.2 y
#      (iii) (N.i)(N.j) for F+w F1:   4000 y^2 I3 <= 1.4e4 y^5
#    times the common factor 15 mu |s0| e0^2 <= 15 (mu <= 1, |s0|, e0 <= 1).
# ---------------------------------------------------------------------------


@theorem
def corollary_C_piece_clock():
    """(i) Replacing 1/Lambda by 1 costs 27 y^2 * (1/2) I3 <= 27 y^2 * (1/2) * 3.3 y^3 <= 50 y^5."""
    with given(I3 <= exact("33/10") * y**3, y > 0,
               example=[y == exact("1e-7"), I3 == exact("1e-23")]):
        return show(27 * y**2 * exact("1/2") * I3 <= 50 * y**5)


@theorem
def corollary_C_piece_radial():
    """(ii) |1/R - P(w)| <= 300 y^4 and v0 W <= 5/S give cost (1/2) 300 y^4 W <= 480 y^5 <= 500 y^5."""
    with given(W <= exact("32/10") * y, y > 0,
               example=[y == exact("1e-7"), W == exact("1e-7")]):
        return show(exact("1/2") * 300 * y**4 * W <= 500 * y**5)


@theorem
def corollary_C_piece_angle():
    """(iii) N - N0 - w D = O(1/S) with |w| <= W <= 3.2 y costs 4000 y^2 I3 <= 1.4e4 y^5."""
    with given(I3 <= exact("33/10") * y**3, y > 0,
               example=[y == exact("1e-7"), I3 == exact("1e-23")]):
        return show(4000 * y**2 * I3 <= 14000 * y**5)


@theorem
def corollary_C_total_constant():
    """|A - 15 mu |s0| e0^2 Q| <= 15 mu |s0| e0^2 (50 + 500 + 14000) y^5 <= 15 * 14550 y^5 <= 2.2e5 y^5."""
    with given(mu <= 1, mu >= 0, s0 >= 0, s0 <= 1, e0 >= 0, e0 <= 1,
               example=[mu == 1, s0 == 1, e0 == 1]):
        piece = 15 * mu * s0 * e0**2 * (50 + 500 + 14000) * y**5
        return show(piece <= exact("220000") * y**5)


# ---------------------------------------------------------------------------
# 6. The pointwise DR inputs: (a) energy, (b) axis, (c) spin magnitude.
# ---------------------------------------------------------------------------


@theorem
def pointwise_dr_inputs():
    """(a) |eps-eps0| <= 270 y^6; (b) da = 540 a_hi^2 y^6/kappa; (c) ds = 48 I3 <= 158.4 y^3 <= 160 y^3."""
    kappa = unknown("kappa", above=0)
    a_hi = unknown("a_hi", above=0)
    with given(I3 <= exact("33/10") * y**3, y > 0,
               example=[y == exact("1e-7"), I3 == exact("1e-23"), kappa == 1, a_hi == 1]):
        c = show(48 * I3 <= 160 * y**3)
        b = show(2 * a_hi**2 * 270 * y**6 / kappa == 540 * a_hi**2 * y**6 / kappa)
        return c and b


# ---------------------------------------------------------------------------
# 7. Sharpness: the exponent 3/2 is attained, and 5/2 is false.
#    The interfacing inputs are Lemma I (speed cap, I3 lower bound) and Theorem B (two-sided).
# ---------------------------------------------------------------------------


m = unknown("m", above=0)


@theorem
def speed_cap_on_excursion():
    """A turn with v0 <= (3/2) y and J2 give |v| <= 1.52 y on the whole excursion."""
    vr = unknown("vr", above=0)
    with given(v0 <= exact("3/2") * y, vr**2 <= v0**2 + 104 * rho**2 * y**4,
               rho * y <= exact("1e-6"), y > 0,
               example=[y == exact("1e-7"), v0 == exact("1e-7"), vr == exact("1e-7"), rho == 1]):
        small = 104 * rho**2 * y**4 <= exact("1/100") * y**2
        return show(vr**2 <= (exact("152/100") * y) ** 2, using=[small])


@theorem
def i3_lower_constant():
    """On a turn radius B >= 2S, each leg crosses [S,2S], so I3 >= 2 (3/8) S^-2/(1.52 y) >= 0.49 y^3."""
    with given(y > 0, example=[y == exact("1e-7")]):
        # 2 * (3/8) / 1.52 = 0.75/1.52 = 0.4934... >= 0.49
        return show(2 * exact("3/8") / exact("152/100") >= exact("49/100"))


@theorem
def spin_lower_bound_sharp():
    """Theorem B two-sided: | |s|(T) - |s0| | >= (15/2) m y^3 - 3e5 y^5 - 4851 y^7 >= 3 m y^3
    for m >= 1e6 y^2 and y <= 1e-6. So the exponent 3/2 on the spin change is ATTAINED."""
    with given(m >= exact("1e6") * y**2, y <= exact("1e-6"), y > 0,
               example=[y == exact("1e-7"), m == exact("1e-8")]):
        # 0.675 m y^3 >= 3e5 y^5 + 4851 y^7
        rhs = 3 * exact("100000") * y**5 + 4851 * y**7
        lhs = exact("675/1000") * m * y**3
        small = 4851 * y**7 <= exact("100000") * y**5  # y^2 <= 1/48.51 * 1/1000
        return show(lhs >= rhs, using=[small])


@theorem
def five_halves_is_false():
    """For C > 0 and C y^2 < 3 m: 3 m y^3 > C y^5, so no bound C S^-5/2 can hold. 5/2 is FALSE."""
    C = unknown("C", above=0)
    with given(C * y**2 < 3 * m, y > 0, m > 0,
               example=[y == exact("1e-7"), m == 1, C == 1]):
        return show(3 * m * y**3 > C * y**5)


# ---------------------------------------------------------------------------
# 8. The vector form at e0 = 0: the leading term is polynomial in b0, s0.
#    With i = b0/e0, k = s0/|s0|, j = k x i: |s0| e0^2 (N.i)(N.j) = (N.b0)(N.(s0 x b0)).
# ---------------------------------------------------------------------------


@theorem
def vector_form_is_polynomial():
    """X = N.i, Y = N.j: |s0| e0^2 X Y == (e0 X)(|s0| e0 Y) == (N.b0)(N.(s0 x b0)). Smooth at e0 = 0."""
    X = unknown("X")
    Yv = unknown("Yv")
    with given(example=[X == 1, Yv == 1, s0 == 1, e0 == 1]):
        return show(s0 * e0**2 * X * Yv == (e0 * X) * (s0 * e0 * Yv))


@theorem
def vector_form_vanishes_at_e0_zero():
    """At e0 = 0 the leading term is zero, so no division by e0 is needed; A(t) = 15 mu Gamma(t)."""
    with given(example=[s0 == 1]):
        return show(s0 * 0**2 == 0)


# ---------------------------------------------------------------------------
# 9. Named analytic inputs (hand proofs in the .md beside this file).
# ---------------------------------------------------------------------------


@theorem
def note_87_section_2_tidal_bounds():
    """H1: the tidal force/potential bounds, re-derived by hand in the .md and in b4-s1-excursions-tidal-source-audit."""
    return sorry(
        "note 87 section 2 tidal bounds |T|<=2 m3 r/(R-r)^3, |T-T0|<=3 m3 r^2/(R-r)^4, "
        "|U|<=(3/4) m_tot r^2/(R-r)^4, |Psi*|<=m3 r^2/(R-r)^3; hand proof (Taylor remainders of "
        "F(z)=z/|z|^3); scalar algebra checked in b4-s1-excursions-tidal-source-audit.chem.py, "
        "the analytic Taylor step not re-run here"
    )


@theorem
def kepler_zero_mean_primitive_bound():
    """The explicit zero-mean Kepler primitive W1 (trig polynomial in eccentric anomaly), |W1| <= 10 a^(7/2)/sqrt(kappa)."""
    return sorry(
        "closed-form W1 with L W1 = q q^T - M and |W1| <= 10 a^(7/2)/sqrt(kappa); the coefficient "
        "sum 1/2+2+4+1+5/3 < 10 is checked in b4-s1-excursions-tidal-source-audit.chem.py; the "
        "explicit integral int tau (q q^T - M) d tau along the Kepler orbit is a hand step here"
    )


@main
def show_it():
    print("scalar arithmetic of b4-s1-excursions-sharp-drift-constants checked")
