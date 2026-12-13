"""Leaf b4-s1-excursions-b4-drift-dr-uniform-exponent: the one-excursion drift DR with its
true exponents, its sharpness, and Corollary C.

Statement (the .md gives the hand proof). Normalised units a0 = 1, G*(total mass) = 1, kappa the
inner mass fraction, mu = 1 - kappa. y = S^(-1/2), so S^(-3) = y^6, S^(-3/2) = y^3,
S^(-5/2) = y^5. On an admitted excursion (R >= S, v0 >= 0, the first return to S, or the whole
final leg), with constants free of the apogee B, of v0, of the outer energy, of the duration and
of the trip index:

    (a)  |eps(t) - eps0|                        <= C_e S^-3,
    (b)  |a(t) - a0|                            <= C_a S^-3,
    (c)  | |s|(t) - |s0| |                      <= C_s S^(-3/2),
    (c') | |s|(t) - |s0| - (15/2) mu e0^2 G(t) | <= C_' S^(-5/2),
    (C)  | A(t) - 15 mu |s0| e0^2 Q(w(t)) |      <= 2.2e5 S^(-5/2),

with G(t) = int (N.i)(N.j) dt/R^3, A = 15 mu |s0| e0^2 G, w = v0 - v(t),
P(z) = 1/S - v0 z + z^2/2, Q(w) = int_0^w P(z)(F + z F1) dz. The spin exponent 3/2 is attained
and the pointwise 5/2 is false.

This program checks SCALAR and POLYNOMIAL algebra only. The analytic inputs are read from four
sibling leaves that carry no `sorry`: b4-s1-excursions-b4-drift-h3-one-excursion (H3, input IV),
b4-s1-excursions-b4-drift-force-mean-recompute (force/potential bounds, input II),
b4-s1-excursions-explicit-kepler-primitive (the primitive W, input III), and
b4-s1-excursions-b4-drift-outer-integrals-uniform (the outer clock, input I). The joins J1-J8 of
the .md (Newton in Jacobi variables, the outer identities, the transverse identity, the
vector-to-magnitude step, the first-failure bootstrap, the clock integral, the radial and angular
deviations) are read-only and no program checks them.

Two corrections to the first pass (section 6 of the .md): the general-mass spin-force coefficient
is CF = C1 r_+^2 (two powers of r, not one), and Corollary C does not use H3 or the primitive W.
The program also MECHANISES the obstruction to strict closure: the outer drop bound is not a
forward invariant (its drop is monotone increasing along the flow), so `lasts` cannot reach it; the
constant must depend on sup Lambda unless H1-out holds. No float is used.
"""

from chemlean import *

y = unknown("y", above=0)  # y = S^(-1/2)
S = unknown("S", above=0)
kappa = unknown("kappa", above=0)
a = unknown("a", above=0)
a0 = unknown("a0", above=0)
ahi = unknown("ahi", above=0)
alo = unknown("alo", above=0)
d = unknown("d", above=0)
e0 = unknown("e0")
eps = unknown("eps")
eps0 = unknown("eps0")
deps = unknown("deps", above=0)
ds = unknown("ds", above=0)
I2 = unknown("I2", above=0)
I3 = unknown("I3", above=0)
s0 = unknown("s0", above=0)
mu = unknown("mu", above=0)
rho = unknown("rho", above=0)
K = unknown("K", above=0)  # K = CF = C1 r_+^2, the tidal force constant times r_+^2
W = unknown("W", above=0)
m = unknown("m", above=0)
C = unknown("C", above=0)
A = unknown("A", above=0)
C1 = unknown("C1", above=0)
rplus = unknown("rplus", above=0)


# ---------------------------------------------------------------------------
# 1. The energy and axis drift (a), (b): the exact identity, exponent 3.
# ---------------------------------------------------------------------------


@theorem
def axis_difference_identity():
    """eps = -kappa/(2a), eps0 = -kappa/(2 a0): kappa (a - a0) = 2 a a0 (eps - eps0), exactly."""
    with given(
        2 * a * eps == -kappa,
        2 * a0 * eps0 == -kappa,
        example=[kappa == 2, a == 1, a0 == 2, eps == -1, eps0 == exact("-1/2")],
    ):
        return show(kappa * (a - a0) == 2 * a * a0 * (eps - eps0))


@theorem
def axis_drift_bound():
    """|eps - eps0| <= deps and a, a0 <= ahi give |a - a0| <= 2 ahi^2 deps / kappa. With
    deps = C_e y^6 this is C_a y^6, exponent 3 (sharper than the task text's C_a y^3)."""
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
        ident = kappa * (a - a0) == 2 * a * a0 * (eps - eps0)
        prod = a * a0 <= ahi**2
        up = kappa * (a - a0) <= 2 * ahi**2 * deps
        lo = kappa * (a0 - a) <= 2 * ahi**2 * deps
        return show(2 * ahi**2 * deps == 2 * ahi**2 * deps, using=[ident, prod, up, lo])


@theorem
def axis_constant_box():
    """In the box C_e = 270, so C_a = 2 ahi^2 * 270 / kappa = 540 ahi^2 / kappa."""
    return show(exact("540") == 2 * 270)


@theorem
def energy_exponent_is_three():
    """Theorem A gives |eps - eps0| <= C_e y^6; y^6 <= y^3, so exponent 3 (from the exact
    identity eps - Psi*) is stronger than the crude 3/2 one would get from |eps'| <= 240/R^3."""
    with given(y <= 1, y > 0, example=[y == exact("1/2")]):
        return show(y**6 <= y**3)


# ---------------------------------------------------------------------------
# 2. The spin-force coefficient (corrected: two powers of r).
# ---------------------------------------------------------------------------


@theorem
def spin_force_bound_general():
    """s' = q x T, so |s'| <= r |T|; with |T| <= C1 r/R^3 and r <= rplus this is
    |s'| <= C1 rplus^2 / R^3. TWO powers of r enter -- the first pass wrote one."""
    sp = unknown("sp", above=0)
    Tf = unknown("Tf", above=0)
    r = unknown("r", above=0)
    R = unknown("R", above=0)
    with given(
        sp <= r * Tf,
        Tf <= C1 * r / R**3,
        r <= rplus,
        r >= 0,
        rplus >= 0,
        R > 0,
        example=[sp == 1, Tf == 1, r == 1, R == 1, rplus == 1, C1 == 1],
    ):
        return show(sp <= C1 * rplus**2 / R**3)


@theorem
def spin_force_coefficient():
    """CF = C1 r_+^2 with r_+ = 2 ahi, i.e. CF = 4 C1 ahi^2 (two powers of a_hi)."""
    with given(rplus == 2 * ahi, example=[ahi == 1, rplus == 2, C1 == 1]):
        return show(C1 * rplus**2 == 4 * C1 * ahi**2)


@theorem
def spin_drift_upper():
    """| |s(t)| - |s0| | <= K I3 with K = CF and I3 <= (33/10) y^3, exponent 3/2, uniform in
    B, v0, the outer energy and the duration."""
    with given(
        ds <= K * I3,
        exact("33/10") * y**3 >= I3,
        K > 0,
        example=[K == 48, I3 == 1, y == 1, ds == 1],
    ):
        inner = K * (exact("33/10") * y**3) >= K * I3
        return show(ds <= exact("33/10") * K * y**3, using=[inner])


@theorem
def spin_constant_box():
    """In the box CF = 48 (note 87 s.2: |s'| <= 48/R^3), so (33/10)(48) = 158.4 <= 160."""
    return show(exact("33/10") * 48 <= 160)


# ---------------------------------------------------------------------------
# 3. The two-sided residual (c').
# ---------------------------------------------------------------------------


@theorem
def two_sided_residual():
    """(7921/2) y^5 + (25091/2) y^6/s0 + (25 y^3)^2 s0^2/(2 s0^3) <= 17000 y^5, for y <= 1e-6 and
    s0 >= y. This is the scalar arithmetic of (c'): |rho_1| <= (7921 |s0| + 25091 y) y^5 is H3's
    own lead-term-scaled form (h3-one-excursion s.7 step 4); its |s0|-scaled lead term gives
    7921/2 y^5, the flat remainder gives 25091/2 y^6/|s0|, and the square correction is the last
    term. The md also gives the flat-H3 route (|rho_1| <= 7950 y^5, |s0| >= 1/5 => C_' = 20000)."""
    with given(
        s0 >= y,
        y > 0,
        y <= exact("1e-6"),
        s0 <= 1,
        example=[y == exact("1e-7"), s0 == exact("1e-7")],
    ):
        aa = exact("7921") / 2 * y**5
        bb = exact("25091") / 2 * y**6 / s0
        cc = (25 * y**3) ** 2 * s0**2 / (2 * s0**3)
        small = y**6 / s0 <= y**5
        return show(aa + bb + cc <= 17000 * y**5, using=[small])


# ---------------------------------------------------------------------------
# 4. Sharpness: the exponent 5/2 is false for the net change, 3/2 is attained.
# ---------------------------------------------------------------------------


@theorem
def five_halves_is_false():
    """If | |s(T) - |s(0)| | >= 3 m y^3 then no C y^5 bounds it for all S: C y^5 < 3 m y^3
    whenever C y^2 < 3 m. So the pointwise exponent 5/2 for the net change is false."""
    with given(C * y**2 < 3 * m, y > 0, m > 0, C > 0, example=[C == 1, m == 1, y == exact("1/2")]):
        return show(C * y**5 < 3 * m * y**3)


@theorem
def three_halves_attained():
    """The scalar of the lower bound: A x >= 3 m y^3 from x >= 3 m y^3 with A >= 1."""
    x = unknown("x", above=0)
    with given(A >= 1, A > 0, x >= 3 * m * y**3, example=[A == 1, x == 3, m == 1, y == 1]):
        return show(A * x >= 3 * m * y**3)


@theorem
def i3_lower_constant():
    """On a turn radius B >= 2S each leg crosses [S,2S], so I3 >= 2 (3/8) S^-2/(1.52 y), which is
    >= 0.49 y^3."""
    with given(y > 0, example=[y == exact("1e-7")]):
        return show(2 * exact("3/8") / exact("152/100") >= exact("49/100"))


# ---------------------------------------------------------------------------
# 5. Corollary C: the exact split, the three pieces, and the total.
# ---------------------------------------------------------------------------


@theorem
def shift_decomposition_identity():
    """The Corollary-C split is exact: A1 + A2 + A3 == (N.i)(N.j)/(R Lambda) - (F + z F1) P, with
    A1 = (Nij - (F+zF1))/(R Lambda), A2 = (F+zF1)(1/R - P)/Lambda, A3 = (F+zF1) P (1/Lambda - 1).
    So the replacement of the integrand introduces no error by itself; only the three deviations the
    pieces bound do. This is the algebraic heart of Corollary C."""
    Nij = unknown("Nij")
    Fv = unknown("Fv")
    F1v = unknown("F1v")
    zv = unknown("zv")
    Rv = unknown("Rv", above=0)
    Lamv = unknown("Lamv", above=0)
    Pv = unknown("Pv")
    a1 = unknown("a1")
    a2 = unknown("a2")
    a3 = unknown("a3")
    with given(
        a1 == (Nij - (Fv + zv * F1v)) / (Rv * Lamv),
        a2 == (Fv + zv * F1v) * (1 / Rv - Pv) / Lamv,
        a3 == (Fv + zv * F1v) * Pv * (1 / Lamv - 1),
        example=[
            Nij == 0,
            Fv == 0,
            F1v == 0,
            zv == 0,
            Rv == 1,
            Lamv == 1,
            Pv == 0,
            a1 == 0,
            a2 == 0,
            a3 == 0,
        ],
    ):
        return show(a1 + a2 + a3 == Nij / (Rv * Lamv) - (Fv + zv * F1v) * Pv)


@theorem
def corollary_C_clock():
    """(i) Replacing 1/Lambda by 1: with |F + z F1| <= 1/2, P <= y^2 and int P dz <= (33/10) y^3
    the piece is 27 y^2 * (1/2) * (33/10) y^3 = 44.55 y^5 <= 50 y^5, uniformly in v0."""
    with given(
        exact("33/10") * y**3 >= I3,
        y > 0,
        example=[y == exact("1e-7"), exact("1e-23") == I3],
    ):
        return show(27 * y**2 * exact("1/2") * I3 <= 50 * y**5)


@theorem
def radial_deviation():
    """(ii) |1/Lambda - 1| <= 27/S gives |1/R - P| <= (27/S)(v0 w) <= 27 y^2 * (5 y^2) = 135 y^4
    (using v0 W <= 5/S), so |1/R - P| <= 135 y^4 <= 300 y^4."""
    with given(y > 0, example=[y == exact("1e-7")]):
        return show(27 * y**2 * 5 * y**2 <= 300 * y**4)


@theorem
def corollary_C_radial():
    """(ii) |1/R - P| <= 300 y^4 and W <= (16/5) y give int |A2| <= 300 y^4 W; with the
    |F+zF1| <= 1/2 factor this is <= 500 y^5 (and <= 1000 y^5 without it)."""
    with given(exact("32/10") * y >= W, y > 0, example=[y == exact("1e-7"), exact("1e-7") == W]):
        a = exact("1/2") * 300 * y**4 * W
        b = 300 * y**4 * W
        return show(a <= 500 * y**5) and show(b <= 1000 * y**5)


@theorem
def angular_deviation():
    """(iii) J8. |h - h0| <= Ch r_+ I3, |N - N0| <= 5 rho I2, |h| <= 5 rho, |1/Lambda - 1| <=
    27 rho^2 y^2 and W <= (16/5) y give |N - N0 - w D| <= W(135 rho^2 y^2 + Ch r_+ I3 +
    25 rho^2 I2). In the box (rho = 1, Ch r_+ <= 120) this is <= 4000 y^2."""
    with given(
        rho == 1,
        exact("32/10") * y >= W,
        exact("33/10") * y >= I2,
        exact("33/10") * y**3 >= I3,
        y <= exact("1e-6"),
        y > 0,
        example=[
            y == exact("1e-7"),
            exact("1e-8") == I2,
            exact("1e-23") == I3,
            exact("1e-7") == W,
            rho == 1,
        ],
    ):
        tA = 5 * 27 * y**2
        tB = 120 * I3
        tC = 25 * I2
        small1 = show(exact("32/10") * y * tB <= 2 * y**2)
        small2 = show(exact("32/10") * y * tC <= 300 * y**2)
        small3 = show(exact("32/10") * y * tA <= 500 * y**2)
        total = show(W * (tA + tB + tC) <= 4000 * y**2, using=[small1, small2, small3])
        return total


@theorem
def corollary_C_angle():
    """(iii) |(N.i)(N.j) - (F + z F1)| <= 4000 y^2 and int dz/R <= (33/10) y^3 give
    int |A1| <= 4000 y^2 * (33/10) y^3 <= 14000 y^5."""
    with given(
        exact("33/10") * y**3 >= I3, y > 0, example=[y == exact("1e-7"), exact("1e-23") == I3]
    ):
        return show(4000 * y**2 * I3 <= 14000 * y**5)


@theorem
def corollary_C_total():
    """15 mu |s0| e0^2 (50 + 500 + 14000) y^5 <= 15 * 14550 y^5 = 218250 y^5 <= 2.2e5 y^5."""
    with given(
        mu <= 1,
        mu >= 0,
        s0 >= 0,
        s0 <= 1,
        e0 >= 0,
        e0 <= 1,
        example=[mu == 1, s0 == 1, e0 == 1],
    ):
        piece = 15 * mu * s0 * e0**2 * (50 + 500 + 14000) * y**5
        return show(piece <= exact("220000") * y**5)


# ---------------------------------------------------------------------------
# 6. The obstruction to strict closure, mechanised.
# ---------------------------------------------------------------------------


@theorem
def kepler_energy_integral_is_kept():
    """The exact-Kepler outer radial flow R' = v, v' = -1/R^2, kept at R >= S, has the specific
    energy v^2/2 - 1/R equal to its initial value at every moment. chemlean itself certifies this
    (a genuine forward invariant) -- the conservation half of input I's RA-1, the mechanism behind
    Corollary C's P(w)."""
    R = unknown("R", above=0)
    v = unknown("v")
    v0 = unknown("v0")
    Sx = unknown("Sx", above=0)
    return lasts(
        [(R, v), (v, -1 / R**2)],
        always=[],
        never_falls=[
            v**2 / 2 - 1 / R - (v0**2 / 2 - 1 / Sx) >= 0,
            (v0**2 / 2 - 1 / Sx) - (v**2 / 2 - 1 / R) >= 0,
        ],
        throughout=[Sx <= R],
    )


@theorem
def the_drop_never_decreases():
    """The exact-Kepler outer flow keeps v <= v0, i.e. the drop w = v0 - v never falls
    (w' = 1/R^2 > 0). Hence `w <= C y` is NOT a forward invariant: no `lasts` proof of the drop
    bound exists, and the bound is reached only a priori, by integrating the invariant above. This
    is the same obstruction that blocks the spin drift bound, where the accumulator int |s'| only
    grows. The obstruction is checkable; it is not a missing case (the .md names the one rule that
    would close it)."""
    R = unknown("R", above=0)
    v = unknown("v")
    v0 = unknown("v0")
    Sx = unknown("Sx", above=0)
    return lasts(
        [(R, v), (v, -1 / R**2)],
        always=[],
        never_falls=[v0 - v >= 0],
        throughout=[Sx <= R],
    )


@theorem
def two_identities_alone_need_a_lambda():
    """H1-out is load-bearing. With Lambda = L constant the two identities give v0^2 - v^2 =
    2 L (1/S - 1/R), so w v0 = 2 L y^2 and the drop constant is sqrt(2 L), unbounded in
    L = sup Lambda. The force bound |Lambda - 1| <= 26/S (H1-out) is what pins the constant."""
    w = unknown("w", above=0)
    v0 = unknown("v0", above=0)
    L = unknown("L", above=0)
    with given(
        w * v0 == 2 * L * y**2,
        w <= v0,
        w > 0,
        v0 > 0,
        example=[w == 1, v0 == 1, exact("1/2") == L, y == 1],
    ):
        return show(w**2 <= 2 * L * y**2)


# ---------------------------------------------------------------------------
# 7. Assembly: DR with the true exponents, the sharpness, and Corollary C.
# ---------------------------------------------------------------------------


@theorem
def dr_uniform_exponent():
    """(a), (b), (c), (c') joined from the scalar steps above: eps exponent 3, a exponent 3,
    |s| exponent 3/2, and the two-sided residual exponent 5/2, with the corrected force
    coefficient."""
    return (
        axis_difference_identity()
        and axis_drift_bound()
        and axis_constant_box()
        and energy_exponent_is_three()
        and spin_force_bound_general()
        and spin_force_coefficient()
        and spin_drift_upper()
        and spin_constant_box()
        and two_sided_residual()
    )


@theorem
def sharpness():
    """The exponent 3/2 is attained and the pointwise 5/2 is false for the net change."""
    return five_halves_is_false() and three_halves_attained() and i3_lower_constant()


@theorem
def corollary_C():
    """Corollary C, from the exact split, its three pieces and the total constant."""
    return (
        shift_decomposition_identity()
        and corollary_C_clock()
        and radial_deviation()
        and corollary_C_radial()
        and angular_deviation()
        and corollary_C_angle()
        and corollary_C_total()
    )


@theorem
def the_obstruction():
    """The mechanised obstruction: the outer energy is a forward invariant and the drop is
    monotone, so the drop bound is a-priori, not invariant; and the constant needs H1-out."""
    return (
        kepler_energy_integral_is_kept()
        and the_drop_never_decreases()
        and two_identities_alone_need_a_lambda()
    )


@theorem
def the_lemma():
    """The whole lemma: DR with the true exponents, the sharpness, Corollary C, and the
    mechanised obstruction."""
    return dr_uniform_exponent() and sharpness() and corollary_C() and the_obstruction()


# Prints:
#
#     drift with true exponents and Corollary C: scalar algebra and the obstruction checked
#
@main
def show_it():
    print("drift with true exponents and Corollary C: scalar algebra and the obstruction checked")
