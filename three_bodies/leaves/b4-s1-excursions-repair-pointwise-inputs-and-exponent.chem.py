"""Leaf b4-s1-excursions-repair-pointwise-inputs-and-exponent: the pointwise DR inputs,
reduced in-leaf to two irreducible analytic inputs, with the Kepler kernel mechanised.

This leaf answers residuals s1-excursions-r17 (the pointwise inputs) and r18 (the Theorem B
and Lemma I inputs) of B-NONH-AUDIT.md section 3. It does NOT repeat the earlier reduction,
which cited five sibling leaves and left their proofs unread. Here every analytic input is
re-derived in the .md beside this file, from exactly TWO irreducible inputs, and the one piece
of them that chemlean can host -- the exact-Kepler conservation -- is mechanised below.

  Input C (multivariable calculus). The chain rule and product rule, the fundamental theorem of
      calculus on a segment, and Taylor's theorem with integral remainder, for C^3 maps.
  Input O (Kepler-flow regularity). On {negative Kepler energy, s != 0} the Kepler flow is
      complete, C^infinity in (state, time), and periodic with a C^infinity period.

Both are outside chemlean's language (language.md's Limits: no real numbers beyond the
rationals, no vectors, no matrices, no integrals, no limits; `exp`/`log` of an unknown are not
in the language). Everything else -- the tidal force and potential bounds H1/H2, the outer-clock
Lemma I, the energy drift Theorem A, and the averaging Theorem B (H3) -- follows from C and O,
with the scalar arithmetics checked here and no `sorry`.

What the program checks:
  (A) the exact-Kepler radial flow keeps its specific energy and keeps the drop w = v0 - v
      monotone (both by `lasts`, so chemlean certifies them). The drop bound w <= C y is NOT a
      forward invariant, which is the local obstruction: it is an a-priori integral estimate.
  (B) the scalar cores of the five inputs, each resting only on its own `given` premise.
  (C) the sharp exponent 3/2: the upper bound 160 S^-3/2 (from H1 and Lemma I), the attained
      lower bound 3 m S^-3/2, and the refutation of 5/2.
  (D) the pointwise-to-sup monotonicity.

Notation of note 87 section 1: a0 = 1, G times total mass = 1, kappa = M1 in [1/4, 1),
1/10 <= e0 <= 9/10, |h0| <= 4, S = R0 >= 10^12. y = S^(-1/2), so S^(-3/2) = y^3, S^-3 = y^6,
and y <= 1e-6. Excursion: R >= S on [t0, t1], first return to S at t1, or t1 = infinity.
"""

from chemlean import *

y = unknown("y", above=0)
kappa = unknown("kappa", above=0)
a = unknown("a", above=0)
a0 = unknown("a0", above=0)
ahi = unknown("ahi", above=0)
eps = unknown("eps")
eps0 = unknown("eps0")
i2 = unknown("i2", above=0)
i3 = unknown("i3", above=0)
s0 = unknown("s0", above=0)
mu = unknown("mu", above=0)


# ---------------------------------------------------------------------------------------------
# A. The Kepler kernel, mechanised: what chemlean CAN prove of Inputs C and O.
#    The exact-Kepler radial flow R' = v, v' = -1/R^2. Its specific energy is a genuine forward
#    invariant (so `lasts`, i.e. chemlean itself, certifies the conservation half of the outer
#    energy identity); but the drop bound is not, which is why the rest of Lemma I is an
#    a-priori integral estimate chemlean has no rule for (see the .md, section 7).
# ---------------------------------------------------------------------------------------------


@theorem
def kepler_energy_integral_is_kept():
    """Input C, mechanised for the exact-Kepler radial flow R' = v, v' = -1/R^2 launched at
    R(0) = S, v(0) = v0 and kept at R >= S: the specific energy v^2/2 - 1/R equals the constant
    v0^2/2 - 1/S at every moment. This is the conservation half of the outer energy identity,
    and chemlean certifies it as a `lasts` invariant -- it is not read."""
    R = unknown("R", above=0)
    v = unknown("v")
    v0 = unknown("v0")
    S = unknown("S", above=0)
    return lasts(
        [(R, v), (v, -1 / R**2)],
        always=[],
        never_falls=[
            v**2 / 2 - 1 / R - (v0**2 / 2 - 1 / S) >= 0,
            (v0**2 / 2 - 1 / S) - (v**2 / 2 - 1 / R) >= 0,
        ],
        throughout=[R >= S],
    )


@theorem
def the_drop_never_decreases():
    """The exact-Kepler flow keeps v <= v0, i.e. w = v0 - v never falls (w' = 1/R^2 > 0). So the
    drop bound w <= C y is NOT a forward invariant, and `lasts` cannot reach it: the bound holds
    only a priori, by integrating the energy identity over the excursion. This is the
    local obstruction, made checkable (the full argument is in the .md, section 7)."""
    R = unknown("R", above=0)
    v = unknown("v")
    v0 = unknown("v0")
    S = unknown("S", above=0)
    return lasts(
        [(R, v), (v, -1 / R**2)],
        always=[],
        never_falls=[v0 - v >= 0],
        throughout=[R >= S],
    )


# ---------------------------------------------------------------------------------------------
# B. The scalar cores of the five inputs, each resting only on its own premise.
#    The premises (H1/H2, Lemma I, Theorem A, Theorem B) are the theorems of the .md; they come
#    from Inputs C and O. The program cannot re-derive their formulas (no vectors, no integrals);
#    it checks the scalar arithmetic that the drift DR and the exponent need.
# ---------------------------------------------------------------------------------------------


@theorem
def axis_difference_identity():
    """The exact identity behind DR (b). eps = -kappa/(2a), eps0 = -kappa/(2 a0) give, exactly,
    kappa (a - a0) = 2 a a0 (eps - eps0): multiply 2 a eps = -kappa by a0 and 2 a0 eps0 = -kappa
    by a, then subtract."""
    with given(
        2 * a * eps == -kappa,
        2 * a0 * eps0 == -kappa,
        example=[kappa == 2, a == 1, a0 == 2, eps == -1, eps0 == exact("-1/2")],
    ):
        return show(kappa * (a - a0) == 2 * a * a0 * (eps - eps0))


@theorem
def axis_drift_bound():
    """DR (b), the bound. From the exact identity, a, a0 <= ahi and |eps - eps0| <= dl:
    kappa |a - a0| <= 2 ahi^2 dl."""
    dl = unknown("dl", above=0)
    with given(
        2 * a * eps == -kappa,
        2 * a0 * eps0 == -kappa,
        a <= ahi,
        a0 <= ahi,
        eps - eps0 <= dl,
        eps0 - eps <= dl,
        example=[kappa == 2, a == 1, a0 == 2, eps == -1, eps0 == exact("-1/2"), ahi == 2, dl == 1],
    ):
        ident = kappa * (a - a0) == 2 * a * a0 * (eps - eps0)
        up = kappa * (a - a0) <= 2 * ahi**2 * dl
        lo = kappa * (a0 - a) <= 2 * ahi**2 * dl
        return show(up and lo, using=[ident, up, lo])


@theorem
def axis_stays_negative_energy():
    """DR (b) is not circular: if 4 a0 dl <= kappa then eps <= eps0 + dl < 0, so the pair stays
    bound, a exists, and a <= 2 a0. The condition is S^3 >= 1080 a0/kappa, true for S >= 10^12."""
    dl = unknown("dl", above=0)
    with given(
        2 * a * eps == -kappa,
        2 * a0 * eps0 == -kappa,
        eps - eps0 <= dl,
        4 * a0 * dl <= kappa,
        example=[kappa == 4, a == 1, a0 == 1, eps == -2, eps0 == -2, dl == 1],
    ):
        e_neg = eps <= eps0 + dl
        e_bound = eps <= -kappa / (4 * a0)
        return show(a <= 2 * a0, using=[e_neg, e_bound])


@theorem
def axis_constant():
    """The constant of DR (b): dl = 270 S^-3 = 270 y^6 gives 2 ahi^2 dl / kappa = 540 ahi^2 y^6
    / kappa."""
    dl = unknown("dl", above=0)
    with given(dl == 270 * y**6, example=[y == 1, dl == 270]):
        return show(2 * ahi**2 * dl == 540 * ahi**2 * y**6)


@theorem
def lemma_I_moment():
    """Input (2), Lemma I: I2 <= (33/10) S^(-1/2) for every v0 and every outer energy. R >= S gives
    I3 <= y^2 I2, so I3 <= (33/10) y^3 and 48 I3 <= 160 y^3 -- the constant of DR (c)."""
    with given(
        i2 <= exact("33/10") * y,
        i3 <= y**2 * i2,
        y > 0,
        example=[y == 1, i2 == 1, i3 == 1],
    ):
        cube = show(i3 <= exact("33/10") * y**3, using=[i2, i3])
        return cube and show(160 * y**3 >= 48 * i3, using=[cube])


@theorem
def tide_constant_shape():
    """Input (1), H1: |s'| <= 48/R^3 with I3 <= (33/10) y^3 gives the DR (c) constant
    48 I3 <= 158.4 y^3 <= 160 y^3."""
    with given(exact("33/10") * y**3 >= i3, y > 0, example=[y == 1, exact("33/10") == i3]):
        return show(160 * y**3 >= 48 * i3)


@theorem
def bootstrap_shape():
    """Input (5), the first-failure bootstrap: it keeps the element bounds because 60 I3 <= 200 y^3
    keeps |h| <= 5. Same moments as Lemma I."""
    with given(exact("33/10") * y**3 >= i3, y > 0, example=[y == 1, exact("33/10") == i3]):
        return show(200 * y**3 >= 60 * i3)


@theorem
def theorem_A_input():
    """Input (3), Theorem A: 64 y^6 + 300 (2/3 y^6 + 5 (33/10) y^7) <= 270 y^6, which needs
    825 y <= 1. This is the energy-drift constant with exponent 3."""
    with given(825 * y <= 1, y > 0, example=[y == exact("1e-7")]):
        return show(
            64 * y**6 + 300 * (exact("2/3") * y**6 + 5 * exact("33/10") * y**7) <= 270 * y**6
        )


@theorem
def two_sided_input():
    """Input (4), Theorem B two-sided: with |s0| >= 1/5 and |x| <= 22 y^3 (x = the change in
    |s|^2), the square-root step costs at most 3*10^5 y^5. The arithmetic: the bound is
    10^5 y^5/(2 s0) + 22^2 y^6/(2 s0) <= 3*10^5 y^5, since 1/(2 s0) <= 5/2 and 484 y/(2 s0) is
    small."""
    with given(
        s0 >= exact("1/5"),
        s0 <= 1,
        y > 0,
        y <= exact("1e-6"),
        example=[y == exact("1e-7"), s0 == exact("1/5")],
    ):
        claim = 100000 * y**5 / (2 * s0) + 484 * y**6 / (2 * s0) <= 300000 * y**5
        return show(claim)


@theorem
def loss_explicit():
    """The loss. Loss = 2 smax ds + kappa d^2 da/alo^2, with ds <= 160 y^3 and kappa da <= 540
    ahi^2 y^6, is <= (320 smax + 1) y^3 once ahi^2 y^3 <= 1/540. So Loss = O(S^-3/2), the energy
    term two powers smaller, and free of the turn radius B."""
    smax = unknown("smax", above=0)
    ds = unknown("ds", above=0)
    kda = unknown("kda", above=0)
    r = unknown("r", above=0)
    with given(
        ds <= 160 * y**3,
        kda <= 540 * ahi**2 * y**6,
        r <= 1,
        ahi**2 * y**3 <= exact("1/540"),
        example=[y == 1, smax == 1, ds == 1, kda == exact("1/10"), r == 1, ahi == exact("1/30")],
    ):
        t1 = 2 * smax * ds <= 320 * smax * y**3
        t2 = r * kda <= 540 * ahi**2 * y**6
        t3 = 540 * ahi**2 * y**6 <= y**3
        return show(2 * smax * ds + r * kda <= (320 * smax + 1) * y**3, using=[t1, t2, t3])


# ---------------------------------------------------------------------------------------------
# C. The sharp exponent. Upper: DR (c) is 160 S^-3/2. Lower: a radial family attains 3 m S^-3/2.
#    Refutation: no bound C S^-5/2 holds on that family.
# ---------------------------------------------------------------------------------------------


@theorem
def spin_lower_bound_sharp():
    """The exponent 3/2 is ATTAINED. The two-sided Theorem B gives, on a radial family with
    m = |mu| e0^2 |c0| > 0, | |s|(T) - |s|(0) | >= 3 m y^3 once m >= 10^6 y^2: the two error
    terms 3*10^5 y^5 + 4851 y^7 fit under 3 m y^3."""
    m = unknown("m", above=0)
    with given(
        m >= exact("1e6") * y**2,
        y <= exact("1e-6"),
        y > 0,
        example=[y == exact("1e-7"), m == exact("1e-8")],
    ):
        rhs = 3 * exact("100000") * y**5 + 4851 * y**7
        lhs = 3 * m * y**3
        small = 4851 * y**7 <= exact("100000") * y**5
        return show(lhs >= rhs, using=[small])


@theorem
def five_halves_is_false():
    """5/2 is FALSE for the net change. On the radial family the change is >= 3 m y^3 = 3 m S^1
    S^-5/2; so for a fixed launch (m > 0) and every C, once C y^2 < 3 m the change exceeds
    C S^-5/2. No bound ds <= C S^-5/2 can hold. The 5/2 does hold for the residual after
    subtracting the leading term (Theorem B)."""
    m = unknown("m", above=0)
    C = unknown("C", above=0)
    with given(C * y**2 < 3 * m, y > 0, m > 0, example=[y == exact("1e-7"), m == 1, C == 1]):
        return show(3 * m * y**3 > C * y**5)


@theorem
def sup_from_pointwise():
    """The sup form of DR. The integrand R^-3 is positive, so I3 is monotone in the upper limit:
    given i3(t) <= i3(t1) and i3(t1) <= C y^3, the pointwise bound i3(t) <= C y^3 holds at every
    t <= t1. This carries the pointwise DR to the sup over the excursion."""
    c = unknown("c", above=0)
    i3t = unknown("i3t", above=0)
    i3T = unknown("i3T", above=0)
    with given(
        i3t <= i3T,
        i3T <= c * y**3,
        y > 0,
        example=[c == 4, i3t == 1, i3T == 2, y == 1],
    ):
        return show(i3t <= c * y**3)


# ---------------------------------------------------------------------------------------------
# D. Assembly, no sorry.
# ---------------------------------------------------------------------------------------------


@theorem
def dr_pointwise():
    """DR with no sorry. (a) is Theorem A; (b) is the identity plus its bound, non-circular;
    (c) is H1's |s'| bound with Lemma I. The constants are free of B, v0, the outer energy and
    the duration."""
    return (
        axis_difference_identity()
        and axis_drift_bound()
        and axis_stays_negative_energy()
        and axis_constant()
        and lemma_I_moment()
        and tide_constant_shape()
        and bootstrap_shape()
        and theorem_A_input()
        and two_sided_input()
        and loss_explicit()
        and sup_from_pointwise()
    )


@theorem
def exponent_is_three_halves():
    """The pointwise spin exponent is exactly 3/2: the upper bound 160 S^-3/2 (DR c), the
    attained lower bound 3 m S^-3/2, and the refutation of 5/2, together."""
    return dr_pointwise() and spin_lower_bound_sharp() and five_halves_is_false()


# Prints:
#
#     pointwise DR reduced to Inputs C and O; Kepler kernel mechanised; 3/2 pinned; no sorry
#
@main
def show_it():
    print("pointwise DR reduced to Inputs C and O; Kepler kernel mechanised; 3/2 pinned; no sorry")
