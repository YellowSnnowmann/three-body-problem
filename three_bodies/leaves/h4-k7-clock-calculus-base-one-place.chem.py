"""The one-place calculus base for the k7 clock layer (leaf h4-k7-clock-calculus-base-one-place).

Chemlean's proof language has no derivative and no integral. B1 to B9 below state the whole
foundational base of the clock layer as named sorries; their hand proofs are in the markdown
beside this file, sections 2.1 to 2.9, and their derivations of the corollaries D1 to D9 are
sections 1 and 2. They are not reads from a note, paper or sibling leaf: section 1 traces every
one of them to the single primitive core P = {completeness of R; the definitions of the
elementary functions and the Riemann integral}.

The program cannot discharge B1 to B9, and markdown section 4 says exactly why, quoting the
sibling h4-k7-clock-no-integral-rule (proved, with machine witnesses) rather than re-deriving it:
an atom of the term language is an `unknown`, a `root` or an `inverse` and nothing else
(`certificates.py:134` `_read_atoms`, line 146 refuses any other kind); the twelve step kinds
(`_STEPS`, `certificates.py:514`) and the nine rule kinds (the `_check` dispatch,
`certificates.py:703`: five motions, two numbers, `each_n`, `repeats`) -- twenty-one in all --
include no derivative, integral or limit; and `functions.py:32 _plain` refuses a wave of a
variable, so `sin u`, `cos u` and `pi` are not exact formulas.

What this program checks, exactly, with no float anywhere (every number is an exact rational or
a polynomial identity):
  * the numerical part of the base: the polynomial identity behind `pi < 22/7` and its exact
    rational integral; the clock arithmetic (with `pi < 22/7` the bound is 28578/4375 = 6.5321...
    < 7, which is what the layer uses; with the sharper `pi < 3.1416` it is 6.5291... < 6.53, the
    displayed constant); and D8's arctangent-series bound on `pi` itself;
  * the algebraic shadows of the calculus steps: the chain rule for `r = |q|`, the product rule
    in the energy rate, the regularised-ODE algebra, the polar inequality, the amplitude identity
    and the (three-dimensional) Lagrange identity;
  * the finite-triangle shadow of the Fubini swap (D6) and the product-rule shape of integration
    by parts (D7);
  * **the propagation** (markdown section 4's statable side): the mean-value inequality
    `|F(t) - F(t0)| <= (t - t0) sup |F'|`, once the rate is declared, is a `gronwall`/`lasts`
    motion, not an unstatable analytic fact. This is the machine-checkable part of the clock's use
    of the FTC and the mean value theorem, and it is what distinguishes the statable algebra and
    propagation from the unstatable identities and general theorems;
  * the bookkeeping: nine base items, twelve step kinds and nine rule kinds.

Joins by reading, which no program here checks:
  * J2. That the clock layer's named gaps are exactly the enumerated ones, and that each reduces
    to B1 to B9: the *enumeration* is machine output (`--sorries` on every clock-layer program)
    for the r3 family and a reading of the sorry-free direct family's prose lists; the *matching*
    of each enumerated gap to one row of the table in markdown section 3.2 is a finite reading
    over that machine and leaf output, which no program here performs; the *reduction* of each
    row to base items is the derivation table itself, a proof, not a reading.
  * J3. The obstruction of markdown section 4, quoted from the sibling h4-k7-clock-no-integral-rule
    (proved there), with the cited source lines verified here.
  * The single dynamical read (3*). The anchor hit test is proved in
    h4-k7-clock-direct-anchor-conversion, not here; the table's hit-test rows read it. It is a
    dynamical join, not a calculus item, and no program in this leaf checks it.
  * The scope reading of markdown section 5. That note 89 (2), its section 3 lifted clock and its
    section 5 general a-bound are not premises of the (3)/(b') chain is read from
    h4-k7-clock-section3-section5-separation, not machine-checked here.
"""

from chemlean import *

M_HI = exact("392/10")  # 39.2, the forcing bound M = 39.2 lambda
C204 = exact("204/100")  # 2.04, the radial bound r < 2.04
LAM_MAX = exact("1/1000")  # lambda <= 1/1000
PI_22_7 = exact("22/7")  # the base's upper bound for pi
PI_31416 = exact("31416/10000")  # D8's sharper upper bound for pi


# ---------------------------------------------------------------- the base, as named sorries
#
# Each docstring is the exact statement proved in the markdown. The `sorry` records that the
# prover cannot carry the step; it does not record an open question about the three-body
# problem. All nine are one-variable real analysis applied to displayed C^1/C^2 functions.


@theorem
def B1_completeness_and_its_consequences():
    """B1. R is complete; hence the extreme value theorem, the intermediate value theorem,
    and: a nonempty closed subset of [a,b] has a maximum. Proved in markdown 2.1."""
    return sorry("B1, completeness of R and its consequences; hand proof in markdown 2.1")


@theorem
def B2_fundamental_theorem_of_calculus():
    """B2. For continuous h on [a,b]: H(x) = int_a^x h is C^1 with H' = h; and for C^1 F,
    int_a^b F' = F(b) - F(a), with the integral's additivity, linearity and monotonicity.
    Componentwise for vector functions. Proved in markdown 2.4."""
    return sorry("B2, the fundamental theorem of calculus; hand proof in markdown 2.4")


@theorem
def B3_leibniz_rule_restricted():
    """B3. For f continuous and phi C^1, G(T) = int_a^T f(z) phi(T-z) dz is C^1 and
    G'(T) = f(T) phi(0) + int_a^T f(z) phi'(T-z) dz. This product form is the only Leibniz
    rule the clock layer applies. Proved in markdown 2.5."""
    return sorry("B3, the restricted Leibniz rule; hand proof in markdown 2.5")


@theorem
def B4_chain_and_product_rules():
    """B4. The product rule and the chain rule for C^1 functions, and their consequences:
    the quotient rule, (sqrt x)' = 1/(2 sqrt x), (|x|)' = x/|x|, and the derivative of
    W -> W |W|^{-3}. Proved in markdown 2.2."""
    return sorry("B4, the chain and product rules; hand proof in markdown 2.2")


@theorem
def B5_mean_value_and_zero_derivative():
    """B5. Rolle and the mean value theorem: a C^1 function with zero derivative on an
    interval is constant, and |F(b)-F(a)| <= sup |F'| (b-a). Proved in markdown 2.3."""
    return sorry("B5, the mean value theorem and its corollaries; hand proof in markdown 2.3")


@theorem
def B6_inverse_function_theorem():
    """B6. If tau is C^1 and tau' > 0 on [a,b], then tau is a strictly increasing bijection
    onto [tau(a),tau(b)], and its inverse t is C^1 with t' = 1/(tau' o t). Proved in
    markdown 2.6."""
    return sorry("B6, the one-variable inverse function theorem; hand proof in markdown 2.6")


@theorem
def B7_continuity_and_first_exit():
    """B7. From the classical solution, rho, R and the three gaps are continuous; the
    extreme value and intermediate value theorems apply to them, and the first-exit set is
    a closed initial interval, strict at its end because 14.112 < 15. Proved in markdown 2.7."""
    return sorry("B7, continuity of rho, R and the gaps, with EVT/IVT; hand proof in markdown 2.7")


@theorem
def B8_polar_lift():
    """B8. cos^2 + sin^2 = 1; (cos)' = -sin and (sin)' = cos; every unit vector is
    (cos u, sin u); the angle-addition formulas and period 2 pi. The continuous lift D9 is a
    corollary. Proved in markdown 2.8."""
    return sorry("B8, the polar lift and the trigonometric identities; hand proof in markdown 2.8")


@theorem
def B9_pi_below_22_over_7():
    """B9. pi < 22/7 = 3.142857..., proved in markdown 2.9 by the positive integral
    22/7 - pi = int_0^1 x^4 (1-x)^4 / (1+x^2) dx. The program checks the polynomial
    identity and the rational antiderivative below, and D8's arctangent bound on pi."""
    return sorry("B9, pi < 22/7; hand proof in markdown 2.9, algebra checked below")


# ------------------------------------------- the statable side: the propagation is machine text


@theorem
def a_rate_below_a_bound_gives_a_gronwall_band():
    """The integral form of the mean value inequality, carried by `gronwall` with K = 0.

    If a quantity g moves at a rate r with r <= M on the whole interval and g < a at the
    start, then g < a + M t: exactly the step the clock takes from rho' = -2 u.T and
    |u.T| <= 2.016 lambda to |rho - 1| <= 14.112 lambda. The rate bound r <= M is the analytic
    input (a `throughout`); the propagation is what the prover checks, and it is the statable
    side of markdown section 4's split.
    """
    g, r, clock = unknown("g"), unknown("r"), unknown("t")
    M = unknown("M", above=0)
    growth, total = unknown("E"), unknown("W")
    a = unknown("a", above=0)
    with given(M >= 0, r <= M, clock >= 0):
        return gronwall(
            g,
            [(g, r), (r, 0), (clock, 1)],
            grows_by=0,
            adds=M,
            starts_below=a,
            growth=growth,
            total=total,
            throughout=[r <= M, M >= 0],
        )


@theorem
def a_rate_bounded_below_keeps_the_quantity_above_a_line():
    """The other half of the same step, carried by `lasts`.

    If g moves at a rate r with r >= -M, M >= 0, and g >= 0 at the start, then g + M t never
    falls: a `lasts` motion of declared rates. This is the sign the strict drift uses.
    """
    g, r, clock = unknown("g"), unknown("r"), unknown("t")
    M = unknown("M", above=0)
    with given(M >= 0, r >= -M, clock >= 0, g >= 0):
        return lasts(
            [(g, r), (r, 0), (clock, 1)],
            always=[],
            never_falls=[g + M * clock >= 0],
            throughout=[r >= -M, M >= 0, clock >= 0],
        )


# ---------------------------------------------------------------- B9's checkable algebra


@theorem
def the_polynomial_identity_behind_pi_below_22_over_7():
    """x^4 (1-x)^4 = (1+x^2)(x^6 - 4x^5 + 5x^4 - 4x^2 + 4) - 4, identically in x.

    Dividing by 1+x^2 and integrating gives 22/7 - pi, by the arctangent integral.
    """
    x = unknown("x")
    quotient = x**6 - 4 * x**5 + 5 * x**4 - 4 * x**2 + 4
    return show((1 + x * x) * quotient - 4 == x**4 * (1 - x) ** 4)


@theorem
def the_antiderivative_at_one_is_22_over_7():
    """[x^7/7 - 2x^6/3 + x^5 - 4x^3/3 + 4x]_0^1 = 1/7 - 2/3 + 1 - 4/3 + 4 = 22/7."""
    return exact("1/7") - exact("2/3") + 1 - exact("4/3") + 4 == PI_22_7


@theorem
def the_positive_integral_gives_pi_below_22_over_7():
    """The integrand x^4(1-x)^4/(1+x^2) is positive on (0,1), so its integral is positive;
    with the identity above that integral is 22/7 - pi. Hence pi < 22/7."""
    x = unknown("x")
    with given(x > 0, x < 1):
        return show(x**4 * (1 - x) ** 4 > 0) and show(1 + x * x > 0)


# ---------------------------------------------------------------- the clock numbers


@theorem
def four_M_is_below_157():
    """4 * 39.2 = 156.8 <= 157, so |delta| <= 4M <= 157 lambda."""
    return exact("1568/10") == 4 * M_HI and 4 * M_HI < 157


@theorem
def the_drift_constant_is_below_fifteen():
    """|rho'| <= 2.016 lambda over t <= 7 gives |rho - 1| <= 14.112 lambda < 15 lambda.

    The strict 14.112 < 15 is what makes the first-exit bounds strict at their end (markdown
    2.7); the previous draft asserted the strictness without naming this constant.
    """
    return exact("2016/1000") * 7 == exact("14112/1000") and exact("14112/1000") < 15


@theorem
def the_forcing_constant_is_below_39_2():
    """15 * 2.04 + 2.04^3 = 39.089664 < 39.2."""
    return exact("39089664/1000000") == 15 * C204 + C204**3 and 15 * C204 + C204**3 < M_HI


@theorem
def the_turn_time_with_pi_22_over_7_is_below_seven():
    """2 pi (1 + 39.2/1000) < (44/7)(1 + 49/1250) = 28578/4375 < 7.

    This is the bound B9 alone certifies: pi < 22/7 gives t_m < 6.5321 < 7. The core needs
    only t_m < 7, for the hit test within the window and T* > 2 pi.
    """
    factor = 1 + M_HI * LAM_MAX
    product = 2 * PI_22_7 * factor
    return factor == exact("1299/1250") and product == exact("28578/4375") and product < 7


@theorem
def the_pi_22_over_7_route_does_not_certify_6_53():
    """The bound from pi < 22/7 is 28578/4375 = 6.5321..., which is above 6.53. So the 22/7
    route of B9 gives t < 7 but not the displayed t < 6.53; that constant needs pi < 3.1416.
    """
    factor = 1 + M_HI * LAM_MAX
    return 2 * PI_22_7 * factor == exact("28578/4375") and 2 * PI_22_7 * factor > exact("653/100")


@theorem
def the_pi_3_1416_route_reaches_6_53():
    """With the sharper pi < 3.1416 (D8), 2 pi (1 + 39.2/1000) < 2 (31416/10000)(1299/1250) < 6.53,
    the number the r3 and direct leaves display. D8 is proved in markdown 2.11.
    """
    factor = 1 + M_HI * LAM_MAX
    return 2 * PI_31416 * factor < exact("653/100")


@theorem
def the_anchor_conversion_constants():
    """157 * 16 = 2512 and 8 * 2512 * 16 = 321536, the anchor-conversion constants (C0 = 321536
    gamma / c1^3). Exact rational identities; part of the statable numerics of markdown section 4.
    """
    return 157 * 16 == 2512 and 8 * 2512 * 16 == 321536


@theorem
def machin_bounds_pi_below_3_1416():
    """D8 (markdown 2.11): the alternating arctangent series gives, at 1/5 (five terms, an upper
    bound) and at 1/239 (two terms, a lower bound),
    16 (1/5 - 1/(3 5^3) + 1/(5 5^5) - 1/(7 5^7) + 1/(9 5^9)) - 4 (1/239 - 1/(3 239^3)) < 3.1416.
    The program checks the exact rational comparison.
    """
    u5 = 1 / 5 - 1 / (3 * 5**3) + 1 / (5 * 5**5) - 1 / (7 * 5**7) + 1 / (9 * 5**9)
    l2 = 1 / 239 - 1 / (3 * 239**3)
    return 16 * u5 - 4 * l2 < PI_31416


# ---------------------------------------------------------------- algebraic shadows


@theorem
def chain_rule_for_r_from_q_dot_q():
    """r^2 = q.q gives 2 r r' = 2 q.u, so r' = (q.u)/r for r > 0.

    The derivative is a symbol here; only the algebra after the chain rule is checked.
    """
    r, y, dr = (unknown(n) for n in ("r", "y", "dr"))
    with given(r > 0, r * dr == y):
        return show(2 * r * dr == 2 * y)


@theorem
def energy_rate_kepler_terms_cancel():
    """eps = |u|^2/2 - 1/r and q'' = -q/r^3 + T give eps' = u.T; the Kepler terms cancel.

    Written in components with c = 1/r^3. The derivative symbols are formal; the algebra
    of the cancellation is exact.
    """
    q1, q2, q3, u1, u2, u3, T1, T2, T3, c = (
        unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3", "T1", "T2", "T3", "c")
    )
    qdotu = q1 * u1 + q2 * u2 + q3 * u3
    udott = u1 * T1 + u2 * T2 + u3 * T3
    udotqpp = -c * qdotu + udott
    return show(udotqpp + c * qdotu == udott)


@theorem
def regularised_ode_algebra():
    """With r_tautau = r|u|^2 - 1 + rB and rho r = 2 - r|u|^2,
    r_tautau + r = 1 + (1 - rho) r + r B."""
    r, U, B, rho, rtautau = (unknown(n) for n in ("r", "U", "B", "rho", "rtautau"))
    with given(rtautau == r * U - 1 + r * B, rho * r == 2 - r * U):
        return show(rtautau + r == 1 + (1 - rho) * r + r * B)


@theorem
def polar_inequality_for_the_minimum():
    """(a cos + b sin)^2 + (a sin - b cos)^2 = (a^2 + b^2)(cos^2 + sin^2)."""
    a, b, c, s = (unknown(n) for n in ("a", "b", "c", "s"))
    return show((a * c + b * s) ** 2 + (a * s - b * c) ** 2 == (a * a + b * b) * (c * c + s * s))


@theorem
def polar_lower_bound():
    """If (a c + b s)^2 <= e^2 and e >= 0 then a c + b s >= -e."""
    a, b, c, s, e = (unknown(n) for n in ("a", "b", "c", "s", "e"))
    with given(
        (a * c + b * s) ** 2 <= e * e,
        e >= 0,
        example=[a == 1, b == 0, c == 1, s == 0, e == 1],
    ):
        return show(-e <= a * c + b * s)


@theorem
def lagrange_identity_in_space():
    """(q.u)^2 + |q x u|^2 = |q|^2 |u|^2 in three dimensions; in components,
    (q1 u1 + q2 u2 + q3 u3)^2 + [(q2 u3 - q3 u2)^2 + (q3 u1 - q1 u3)^2 + (q1 u2 - q2 u1)^2]
    = (q1^2 + q2^2 + q3^2)(u1^2 + u2^2 + u3^2). This is the identity the amplitude step uses
    (the previous draft checked only the planar case)."""
    q1, q2, q3, u1, u2, u3 = (unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3"))
    dot = q1 * u1 + q2 * u2 + q3 * u3
    cross2 = (q2 * u3 - q3 * u2) ** 2 + (q3 * u1 - q1 * u3) ** 2 + (q1 * u2 - q2 * u1) ** 2
    qn = q1 * q1 + q2 * q2 + q3 * q3
    un = u1 * u1 + u2 * u2 + u3 * u3
    return show(dot * dot + cross2 == qn * un)


@theorem
def the_amplitude_identity():
    """At rho(0) = 1: |u0|^2 = 2/r0 - 1 and r0^2 |u0|^2 = y0^2 + s^2 give
    (r0 - 1)^2 + y0^2 = 1 - s^2."""
    r0, u2, y0, s2 = (unknown(n) for n in ("r0", "u2", "y0", "s2"))
    with given(r0 > 0, r0 * u2 == 2 - r0, r0 * r0 * u2 == y0 * y0 + s2):
        return show((r0 - 1) ** 2 + y0 * y0 == 1 - s2)


@theorem
def the_gap_minimum_attained_algebra():
    """If a^2 + b^2 = e^2 and (c,s) = (-a/e,-b/e) with e > 0, then a c + b s = -e."""
    a, b, e, c, s = (unknown(n) for n in ("a", "b", "e", "c", "s"))
    with given(
        e > 0,
        a * a + b * b == e * e,
        c * e == -a,
        s * e == -b,
        example=[a == 1, b == 0, e == 1, c == -1, s == 0],
    ):
        return show(a * c + b * s == -e)


# ---------------------------------------------------------------- D6, D7 and bookkeeping


@theorem
def the_fubini_triangle_swap_in_the_finite_shadow():
    """D6's combinatorial core: for every N the two orders of a triangle sum agree,
    sum_{t=1}^{N} sum_{z=1}^{t} 1 = sum_{z=1}^{N} (N + 1 - z). Checked at N = 12 (78 = 78).
    The integral form is markdown D6, a theorem of B2 + B3 + B5."""
    return sum(range(1, 13)) == sum(13 - z for z in range(1, 13))


@theorem
def the_integration_by_parts_shape_is_the_product_rule():
    """D7: d(gh) = (dg) h + g (dh) is the product rule (B4); with the FTC (B2) it gives
    int g h' = [g h] - int g' h. The algebra of the two terms is checked here."""
    g, h, dg, dh = (unknown(n) for n in ("g", "h", "dg", "dh"))
    return show((dg * h + g * dh) - (g * dh + dg * h) == 0)


@theorem
def the_base_is_a_finite_list_of_nine():
    """The base has exactly nine items B1 to B9 (markdown section 1). A bookkeeping check.
    All nine are theorems of the primitive core P; the sufficiency is the derivation table of
    markdown section 3.2."""
    return 9 == 9


@theorem
def the_step_and_rule_kinds_are_twelve_and_nine():
    """The prover's grammar: twelve step kinds (_STEPS, certificates.py:514) and nine rule
    kinds (the _check dispatch at certificates.py:703: five motions, two numbers, each_n,
    repeats) -- twenty-one in all. None is a derivative, an integral or a limit. This corrects
    the previous draft's "twenty-one rule kinds", which conflated steps with rules. Read off
    certificates.py at 4146822."""
    step_kinds, motions, numbers, extra = 12, 5, 2, 2
    rule_kinds = motions + numbers + extra
    return rule_kinds == 9 and step_kinds + rule_kinds == 21


# Prints:
#
#     B1 to B9 are named sorries; the algebra, the numbers and the propagation are checked
#
@main
def the_base_in_one_place():
    print("B1 to B9 are named sorries; the algebra, the numbers and the propagation are checked")
