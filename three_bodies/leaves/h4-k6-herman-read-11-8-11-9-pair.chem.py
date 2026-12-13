"""Checks for h4-k6-herman-read-11-8-11-9-pair (see the markdown beside it).

This leaf re-reads Herman, Asterisque 144 (1986), chapter VII, sections 11.5, 11.6, 11.7, 11.8, 11.9
and 11.10 as page images, transcribes them, and evaluates the printed chain at (x, v) = (0.77, 5),
gamma = (3 - sqrt 5)/2, r = 1, k = (1,1,1), lambda free. Its finding is that the printed majoration of
A = (1/gamma)||D^2 a||_{L2} (11.8, book page 184) is VALID: its Dg term carries f0^2, which is what the
derivation gives once the L2 factor is split as L2 x Linf, keeping (Df)^{-2} (f0^2) outside and
dividing the Df out of the -D^2 psi o f term inside Dg/Df (markdown section 4). The naive factor
||D((Df)^{-2})||_{L2} sup|Dg| would carry f0^3 (and f0^4 on the D^2 psi part), and the cruder but still
valid split of that kind -- the "loose" A here, with f0^4 on the D^2 psi part -- also licenses the pair
(C2 = 0.153400 < 0.154, x/C2 = 5.01955 >= 5), so the pair does not rest on the choice of split. The
program checks the printed A and the loose A at the point, both licensing the pair. (An earlier draft
of this leaf held the printed Dg term to be too small; that was wrong, and the two variants below are
the printed and the loose split, not a "uniform" one.)

Joins by reading, which no program here checks:

  R  Transcription of 11.5, 11.6, 11.7, 11.8, 11.9, 11.10 from the numdam scan of Asterisque 144.
     Read in this run as page images: PDF pages 182-189 (book pages 181-188) at 200 dpi and at 500 dpi
     crops of the formula blocks (the A/A' block on book 184, the J1-J3 block on book 185, the
     C1/d2/C2 block and 11.10 on book 187). The transcription is not checked by a program.
  M  Monotone substitution: hand-proved in markdown section 7. The composition for C2 and for d2 is
     proved here, as are the growth of t in X, of f0 in t, of y in f0 and in (x, X), of the fixed
     point of H_y in y, of the C1 factors in b0, of z/s in z, and the decrease of lambda_- (printed
     vs x gamma). The per-variable growth of A, A', J is hand-proved in section 7; it is NOT encoded,
     because chemlean cannot expand the printed A in feasible time (a probe with A's form does not
     finish in 110 s). The exp step b0 = e^{z/s} is hand-proved in section 7 too: chemlean refuses
     exp of an unknown ("cannot take exp of b, it is not an exact number or quantity").
  G  Monotonicity in gamma and r: C2 and d2 grow with gamma and fall with r, so the value at
     gamma = (3 - sqrt 5)/2 and r = 1 bounds every number of constant type (gamma <= (3 - sqrt 5)/2,
     r >= 1). Hand-proved in markdown section 7, from M.
  H  h0 <= the least fixed point above 1 of H_y (Herman 10.5). The fixed-point-below-Z test is checked
     at the point; the monotonicity of H_y in y (and its decrease in s = 16 pi sqrt 3 r) is proved
     here; the hand step that the least fixed point rises with y and falls with r is in section 7.
  P  Herman's proof that the chain 11.9 does bound ||D^3 psi||_{L2} / (gamma ||phi||_{C4}) for the
     Schauder fixed point (10.3, 10.6, 9.4, 9.6). Read, not re-derived. Named
     `eleven_point_nine_bounds_the_fixed_point`.
  In Herman 3.3-3.8 and 7.6: the 11.8 inputs. The four L2/C0 inequalities are elementary from
     ||D^3 psi||_{L2} <= x gamma and sum_{n != 0} n^{-2k} = 2 zeta(2k) (markdown section 3 gives the
     Bessel derivation); the Favard ratio bounds u, k (3.8) are read via the sibling leaf. Named
     `eleven_point_eight_norm_inputs`.

Everything else below is real-number arithmetic, done by chemlean with exact fractions and bounded
roots, exponentials and pi. The float values in the markdown are evidence, never proof.
"""

from chemlean import *

S5 = 12 * sqrt(exact(5))  # 12 sqrt 5
R3 = sqrt(exact(3))
U = (exact("1/4"), exact("1/32"), exact("1/192"))  # Herman 3.8: u1, u2, u3
ONES = (exact(1), exact(1), exact(1))
G0 = (3 - sqrt(exact(5))) / 2  # the largest Markoff constant (Herman 8.1)


def chain_11_9(x, v, g, r, k, lam_one, Z, lam_minus_uses_x=True, A_variant="printed"):
    """Herman 11.9 steps 1) to 7), with the majorations of 11.8, for given x, v, gamma = g, r, k and an
    upper bound Z for h0. A_variant selects the A (11.8) that enters d2 and C2:

      "printed"  4 f0^2 (x/2pi)(X/(2 sqrt 3) + f0 g^2 v (u2 + k2 t))          (book page 184, as printed;
                 the L2 x Linf split of section 4, f0^2 outside on (Df)^{-2}, no f0 on the D^2 psi part)
      "loose"    4 f0^4 (x/2pi) X/(2 sqrt 3) + 4 f0^2 (x/2pi) f0 g^2 v (u2 + k2 t)   (any other value;
                 the cruder split ||D((Df)^{-2})||_{L2} sup|Dg|, an extra f0^2 on the D^2 psi part)

    Only A changes between the variants: z, b0, C1 and A' do not involve A. Both are valid upper bounds
    and printed <= loose (f0 >= 1). lam_minus_uses_x: the printed lambda_- = 1 - x/(12 sqrt 5) -
    k3 v gamma^2 (book page 186); False gives x gamma in its place, the larger lower bound the
    derivation on book page 179 yields."""
    k1, k2, k3 = k
    u1, u2, _u3 = U
    t = x * g / S5
    f0 = 1 / (1 - t)
    y = x * f0 * (1 + x * g * f0 / (4 * pi * R3))  # = l_gamma(x), Herman 7.7
    s = 16 * pi * R3 * r
    pole = s - y * (Z + Z * Z * sqrt(Z))
    HZ = (s - Z * y) / pole
    h0 = Z
    K = y * h0 * sqrt(h0) / (8 * pi * r * (1 - h0 * y / s))
    H = h0 * sqrt(h0) + h0 * K / (2 * R3)
    A2 = u1 + x * g / (2 * pi) ** 2 * (2 * u1 + k1 * t) + k2 * x * g / (2 * pi)
    A1 = x * x * g / (4 * pi * R3) + v * g * A2
    T1 = 2 * f0**3 * x * (1 + 3 * x * g * f0 / (4 * pi * R3)) * (1 + t + g * g * k3 * v)
    if A_variant == "printed":
        # 11.8, term Dg:  (4/gamma) sup(1/Df)^2 * ( X/(2sqrt3) + f0 gamma^2 v (u2+k2 t) )
        #   = 4 f0^2 x/(2pi) ( X/(2sqrt3) + f0 gamma^2 v (u2+k2 t) )
        T2 = 4 * f0**2 * x / (2 * pi) * (x * g / (2 * R3) + f0 * g * g * v * (u2 + k2 * t))
    else:  # "loose": a valid cruder split, sup(1/Df)^2 <= f0^2 replaced by sup(1/Df)^4 <= f0^4
        T2 = 4 * f0**4 * x / (2 * pi) * (x * g / (2 * R3)) + 4 * f0**2 * x / (2 * pi) * (
            f0 * g * g * v * (u2 + k2 * t)
        )
    A = T1 + T2 + sqrt(f0) * x + f0**2 * A1
    A1p = 1 / (1 - t - k3 * g * g * v)
    A2p = x * f0 * sqrt(f0) + A1 * f0**2
    Ap = 2 * y + A1p * A2p + A1p**2 * A2p**2 * g / (4 * pi * R3)
    J1 = (
        2
        * x
        * g
        * f0**3
        * (1 + 3 * x * g * f0 / (4 * pi * R3))
        * (u2 + u2 * x * g / (6 * sqrt(exact(5))) + k2 * t * t)
    )
    J2 = (
        4
        * x
        * g
        / (2 * pi)
        * f0**3
        * (
            u1 * (1 + 3 * t + 3 * t * t)
            + k1 * t**3
            + 2 * u2 * x * g / (2 * R3)
            + 2 * k2 * (x * g) ** 2 / (2 * R3 * S5)
        )
    )
    xg = x * g
    J3a = (
        1
        + 4 * xg / (2 * pi) ** 2
        + 6 * xg**2 / ((2 * pi) ** 2 * S5)
        + 4 * xg**3 / ((2 * pi) ** 2 * S5**2)
        + xg**4 / ((2 * pi) ** 2 * S5**3)
    )
    J3b = (
        5 * u1 * xg / (2 * pi)
        + 10 * u1 * xg**2 / (24 * pi * sqrt(exact(5)))
        + 5 * k1 * xg**3 / (2 * pi * S5**2)
    )
    J3c = 2 * u2 * xg + 2 * k2 * (xg**2 / S5 + xg**2 / (4 * pi * R3))
    J = J1 + J2 + f0**2 * (J3a + J3b + J3c)
    z = Ap * H
    b0 = exp(z / s)
    common = z / (8 * pi * r) * (b0 * (b0 - 1) / (2 * pi) + 1 / (2 * R3)) + 1
    lam_minus = 1 - (x if lam_minus_uses_x else x * g) / S5 - k3 * v * g * g
    if lam_one:
        C1 = 1 / (8 * pi * r) * b0**2 * (1 + b0 * (b0 - 1)) * common
    else:
        C1 = 1 / (4 * pi * (1 + lam_minus) * r) * b0**2 * (1 + b0**3 * (b0 - 1)) * common
    d2 = ((h0 - 1) / 2 + 1 / R3) * A * H * C1
    C2 = C1 / (1 - d2) * sqrt(h0) * H * J
    e23 = exp(exact(2) / 3)
    c2_10_5 = (e23 - 1) / (exp(exact(7) / 3) + exp(exact(4) / 3) - e23) * s  # c2 of 10.5
    return dict(
        t=t,
        y=y,
        s=s,
        pole=pole,
        HZ=HZ,
        Z=Z,
        h0y=h0 * y,
        lam_minus=lam_minus,
        d2=d2,
        C2=C2,
        c2=c2_10_5,
        k3=k3,
        A=A,
    )


def side_conditions_hold(ch, x, v, g):
    """11.10: 1) x <= c3, i.e. l_gamma(x) = y <= c2 of 10.5; 3) t + k3 v gamma^2 < 1; 4) d2 < 1; and the
    h0 bound: Z > 1, Z below the pole of H_y, H_y(Z) < Z (so the least fixed point of H_y above 1 is
    below Z, join H), and h0 y < s."""
    return (
        ch["y"] <= ch["c2"]
        and ch["t"] + ch["k3"] * v * g * g < 1
        and ch["d2"] < 1
        and ch["Z"] > 1
        and ch["pole"] > 0
        and ch["HZ"] < ch["Z"]
        and ch["h0y"] < ch["s"]
        and ch["lam_minus"] > 0
    )


# ---------------------------------------------------------------------------------------------------------
# 1. The derivation of A's Dg term, its value at the lambda-free point, and its robustness in the f0 power.
# ---------------------------------------------------------------------------------------------------------


@theorem
def A_dg_term_equals_its_printed_value():
    """11.8, the Dg term of A.  A = (1/gamma)(2 ||D^2 a||_{L2}) and the Dg part is (1/gamma)2||D((Df)^{-2}) Dg||
    with D((Df)^{-2}) = -2 D^2 f (Df)^{-3}. So
        (1/gamma) 2 ||-2 D^2 f (Df)^{-3} Dg|| = (4/gamma) ||D^2 f (Df)^{-2} (Dg / Df)||_{L2}.
    Bound sup(Df)^{-2} <= f0^2, and split the L2 factor by an L2 x Linf product piece by piece:
        ||D^2 f . (Dg/Df)||_{L2} <= ||D^2 f (D^2 psi circ f)||_{L2}
             + ||D^2 f (phi_theta_r circ G)/Df||_{L2} + ||D^2 f (phi_rr circ G) Dpsi/Df||_{L2}
        <= ||D^2 psi||_{L2} sup|D^2 psi circ f| + ||D^2 psi||_{L2} sup|phi_theta_r| sup(1/Df)
             + ||D^2 psi||_{L2} sup|phi_rr| sup|Dpsi| sup(1/Df)
        <= (X/(2pi))(X/(2 sqrt3)) + (X/(2pi)) u2 gamma^2 v . f0 + (X/(2pi)) k2 gamma^2 v . t . f0,
    using ||D^2 psi||_{L2} = X/(2pi) and sup|D^2 psi circ f| = X/(2 sqrt3) (11.5), sup(1/Df) <= f0,
    sup|phi_theta_r| <= u2 gamma^2 v and sup|phi_rr| <= k2 gamma^2 v (3.8, Favard), sup|Dpsi| <= t (11.7).
    Multiplying by (4/gamma) f0^2 and X/gamma = x gives the printed term, which this theorem records:
        (4/gamma) f0^2 (X/(2pi))( X/(2 sqrt3) + f0 gamma^2 v (u2 + k2 t) )
            = 4 f0^2 (x/2pi)( x gamma/(2 sqrt3) + f0 gamma^2 v (u2 + k2 t) )."""
    f0, x, g, X, s3, Q, R, v, u2, k2, t = (
        unknown(c) for c in ("f0", "x", "g", "X", "s3", "Q", "R", "v", "u2", "k2", "t")
    )
    with given(
        f0 >= 1, x >= 0, g > 0, x * g == X, s3 > 0, Q > 0, R > 0, v >= 0, u2 >= 0, k2 >= 0, t >= 0,
        example=[f0 == 1, x == 0, g == 1, X == 0, s3 == 1, Q == 1, R == 1, v == 0, u2 == 0, k2 == 0, t == 0],
    ):
        # clear the denominators Q, R: (4/g) f0^2 (X/Q)( X/R + f0 g^2 v (u2+k2 t) ) = P, X = x g
        #   <=>  4 f0^2 X ( X + f0 g^2 v (u2+k2 t) R ) = 4 f0^2 x g ( X + f0 g^2 v (u2+k2 t) R ).
        return show(
            4 * f0**2 * X * (X + f0 * g * g * v * (u2 + k2 * t) * R)
            == 4 * f0**2 * x * g * (X + f0 * g * g * v * (u2 + k2 * t) * R)
        )


@theorem
def the_printed_A_at_the_lambda_free_point_licenses_the_pair():
    """With the printed A of 11.8 (book page 184, its Dg term carrying f0^2, exactly as in
    `A_dg_term_equals_its_printed_value`), at k = (1,1,1), gamma = (3 - sqrt 5)/2, r = 1, x = 0.77,
    v = 5, the printed lambda_- (x, not x gamma) and the h0 bound Z = 1.0094545: the side conditions
    of 11.10 hold, C2 < 0.154 and x / C2 >= 5. So the pair (c, C2) = (5, 0.154) is licensed at this
    point by the printed formulas."""
    x, v = exact("0.77"), exact(5)
    ch = chain_11_9(x, v, G0, exact(1), ONES, False, exact("1.0094545"), A_variant="printed")
    return (
        side_conditions_hold(ch, x, v, G0)
        and ch["C2"] > 0
        and ch["C2"] < exact("0.154")
        and x >= 5 * ch["C2"]
        and x / ch["C2"] >= 5
    )


@theorem
def the_loose_A_at_the_point_still_licenses_the_pair():
    """Robustness, and nothing more: replace the D^2 psi part of A's Dg term by the cruder but still
    valid factor sup(Df)^{-4} <= f0^4 in place of sup(Df)^{-2} <= f0^2, i.e.
    4 f0^4 (x/2pi) x gamma/(2 sqrt 3) + 4 f0^2 (x/2pi) f0 gamma^2 v (u2 + k2 t). The value is larger
    (f0 >= 1), yet the pair still holds: C2 < 0.154 and x / C2 >= 5. So the pair does not rest on which
    of the two valid f0 powers (f0^2 or f0^4) the D^2 psi part carries."""
    x, v = exact("0.77"), exact(5)
    ch = chain_11_9(x, v, G0, exact(1), ONES, False, exact("1.0094545"), A_variant="loose")
    return (
        side_conditions_hold(ch, x, v, G0)
        and ch["C2"] > 0
        and ch["C2"] < exact("0.154")
        and x / ch["C2"] >= 5
    )


@theorem
def the_pair_is_licensed_at_x_0_77_v_5_and_not_at_herman_own_v_5_04():
    """Sharpness in v, and the exact reason the leaf takes v = 5 rather than Herman's printed v0 = 5.04.
    The chain of 11.8/11.9 is increasing in v, so at (x, v) = (0.77, 5.04) both halves of the pair fail:
    C2 rises above 0.154 and x / C2 falls below 5. So (5, 0.154) is a statement about the point (0.77, 5),
    not about Herman's printed A.4 point, where the printed chain gives only c ~ 4.92 (float, evidence).
    A one-dimensional scan over v at x = 0.77 puts the crossing x / C2 = v at v ~ 5.007, so v = 5 is
    within ~0.15% of the best v (float, evidence; section 5 and 6 of the markdown)."""
    x, v = exact("0.77"), exact("5.04")
    ch = chain_11_9(x, v, G0, exact(1), ONES, False, exact("1.0094545"), A_variant="printed")
    return (
        side_conditions_hold(ch, x, v, G0)
        and ch["C2"] > exact("0.154")
        and x < 5 * ch["C2"]
        and x / ch["C2"] < 5
    )


# ---------------------------------------------------------------------------------------------------------
# 2. The pair (5, 0.154), the threshold, and the print defects.
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_pair_c_5_c2_0_154():
    """The pair (c, C2) = (5, 0.154): from x / C2 >= 5 and v >= 5 the number c = inf(x/C2, v) is at
    least 5, and C2 <= 0.154. This is the pair the printed A and the loose A of 11.8 both give."""
    xx, C2u, vu = unknown("xx"), unknown("C2u"), unknown("vu")
    with given(xx > 0, C2u > 0, xx >= 5 * C2u, vu >= 5, C2u <= exact("0.154")):
        c = xx / C2u if xx / C2u <= vu else vu
        return show(c >= 5) and show(C2u <= exact("0.154"))


@theorem
def threshold_5_gamma_squared_is_5_16():
    """c Gamma^2 at Gamma = 1/4 and c = 5: 5 (1/4)^2 = 5/16. (The lambda-free threshold is the stronger
    demand on phi: 5/16 < 29/80, the A.2 threshold that needs the intersection property.)"""
    q = exact("1/4") ** 2
    return show(5 * q == exact("5/16")) and show(exact("5/16") < exact("29/80"))


@theorem
def printed_j3_prime_identity_is_not_an_upper_bound():
    """11.8 prints J3' = 1 + 4X/(2pi)^2 + ... and then '= (3 sqrt5 / pi^2)(1 + X/(12 sqrt5))^4' (X = x
    gamma). The terms of order >= 1 agree, but the constant terms are 1 and 3 sqrt 5 / pi^2 < 0.68, so
    the second line is smaller: a misprint. The first line is the valid bound and is what the chain
    uses."""
    return 3 * sqrt(exact(5)) / pi**2 < exact("0.68")


@theorem
def printed_lambda_minus_is_the_x_not_the_x_gamma_one():
    """11.9 step 4 (book page 186) prints lambda_- = 1 - x/(12 sqrt 5) - k3 v gamma^2. The derivation on
    book page 179, |D psi| <= x gamma/(12 sqrt 5), gives 1 - x gamma/(12 sqrt 5) - k3 v gamma^2, which
    is larger. The printed x line is the smaller (more cautious) lower bound; the pair uses it."""
    x, g, v, k3, S = (unknown(c) for c in ("x", "g", "v", "k3", "S"))
    with given(x >= 0, g >= 0, g <= 1, v >= 0, k3 >= 0, S > 0,
               example=[x == 0, g == 0, v == 0, k3 == 0, S == 1]):
        return show(1 - x / S - k3 * v * g * g <= 1 - x * g / S - k3 * v * g * g)


# ---------------------------------------------------------------------------------------------------------
# 3. The h0 bound of 11.9 step 1), checked numerically.
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_h0_upper_bound_Z_is_above_the_fixed_point():
    """At x = 0.77 the printed H_y has H_y(Z) < Z, Z > 1, a positive denominator at Z and H_y(Z) > 1,
    with Z = 1.0094545. Together with H_y increasing on [1, Z] (its growth in y is proved below; its
    growth in t is part of join H, read) this puts the least fixed point of H_y above 1 below Z, so
    h0 <= Z is a valid bound (join H, Herman 10.5)."""
    x = exact("0.77")
    ch = chain_11_9(
        x, exact(5), G0, exact(1), ONES, False, exact("1.0094545"), A_variant="printed"
    )
    return ch["Z"] > 1 and ch["pole"] > 0 and ch["HZ"] < ch["Z"] and ch["HZ"] > 1


# ---------------------------------------------------------------------------------------------------------
# 4. Monotone substitution M: the composition for C2 and for d2, and the component growths.
# ---------------------------------------------------------------------------------------------------------

a, b, a2, b2 = unknown("a"), unknown("b"), unknown("a2"), unknown("b2")
d, e = unknown("d"), unknown("e")
c, cp = unknown("c"), unknown("cp")
h, h2 = unknown("h"), unknown("h2")
zz, zzp, ss = unknown("zz"), unknown("zzp"), unknown("ss")


@theorem
def a_product_of_bigger_nonnegative_factors_is_bigger():
    """a <= a2 and b <= b2, all four at least 0, give a b <= a2 b2."""
    with given(a >= 0, a2 >= a, b >= 0, b2 >= b):
        return show(a * b <= a2 * b2)


@theorem
def a_reciprocal_grows_as_its_denominator_shrinks():
    """0 <= d <= e < 1 give 1/(1 - d) <= 1/(1 - e)."""
    with given(d >= 0, e >= d, e < 1):
        return show(1 / (1 - d) <= 1 / (1 - e))


@theorem
def a_square_root_grows_with_its_argument():
    """0 <= h <= h2 give sqrt h <= sqrt h2."""
    with given(h >= 0, h2 >= h):
        return show(sqrt(h) <= sqrt(h2))


@theorem
def a_positive_quotient_grows_with_its_numerator_and_denominator():
    """0 < c <= cp and 0 <= d <= e < 1 give c/(1 - d) <= cp/(1 - e)."""
    with given(c > 0, cp >= c, d >= 0, e >= d, e < 1):
        return show(
            c / (1 - d) <= cp / (1 - e),
            using=[
                a_reciprocal_grows_as_its_denominator_shrinks.where([(d, d), (e, e)]),
                a_product_of_bigger_nonnegative_factors_is_bigger.where(
                    [(a, c), (a2, cp), (b, 1 / (1 - d)), (b2, 1 / (1 - e))]
                ),
            ],
        )


# t = X s with s = 1/(12 sqrt 5) > 0: grows with X.
@theorem
def t_grows_with_X():
    """t = X/(12 sqrt 5) grows with X (s = 1/(12 sqrt 5) kept as a positive symbol)."""
    X, Xp, s = (unknown(n) for n in ("X", "Xp", "s"))
    with given(X >= 0, Xp >= X, s > 0, example=[X == 0, Xp == 0, s == 1]):
        return show(X * s <= Xp * s)


# f0 = 1/(1 - t): the reciprocal lemma, named for f0.  (f0 grows with t, so with x and gamma.)
# y = x f0 (1 + X f0 q): grows with f0 (all else fixed).
@theorem
def y_grows_in_f0():
    """y = x f0 (1 + X f0 q), the printed l_gamma(x) with q = 1/(4 pi sqrt 3) > 0, grows with f0."""
    x, X, q, f0, f0p = (unknown(n) for n in ("x", "X", "q", "f0", "f0p"))
    with given(x >= 0, X >= 0, q >= 0, f0 >= 0, f0 <= f0p,
               example=[x == 0, X == 0, q == 0, f0 == 0, f0p == 0]):
        return show(x * f0 * (1 + X * f0 * q) <= x * f0p * (1 + X * f0p * q))


# y grows with (x, X) together (given X = x gamma, gamma fixed, X grows with x).
@theorem
def y_grows_in_x_and_X():
    """y = x f0 (1 + X f0 q) grows with x and with X = x gamma (f0, q fixed)."""
    x, xp, X, Xp, f0, q = (unknown(n) for n in ("x", "xp", "X", "Xp", "f0", "q"))
    with given(x >= 0, x <= xp, X >= 0, Xp >= X, f0 >= 0, q >= 0,
               example=[x == 0, xp == 0, X == 0, Xp == 0, f0 == 0, q == 0]):
        return show(x * f0 * (1 + X * f0 * q) <= xp * f0 * (1 + Xp * f0 * q))


# H_y(t) = (s - t y)/(s - y (t + t^{5/2})): grows with y, so its least fixed point does too.
@theorem
def H_y_grows_with_y():
    """H_y(t) = (s - t y)/(s - y (t + t^{5/2})) grows with y at fixed t (q = t^{5/2} kept as a
    nonnegative symbol). The derivative in y is s t^{5/2}/(s - y(t + t^{5/2}))^2 >= 0. So a larger y
    gives a larger H_y, and the fixed point below a given Z (join H) stays below Z as y falls."""
    y, yp, Z, q, s = (unknown(n) for n in ("y", "yp", "Z", "q", "s"))
    with given(y >= 0, y <= yp, Z >= 1, q >= 0, s > 0,
               s - yp * (Z + q) > 0, s - y * (Z + q) > 0,
               example=[y == 0, yp == 0, Z == 1, q == 0, s == 1]):
        return show(
            (s - Z * y) / (s - y * (Z + q)) <= (s - Z * yp) / (s - yp * (Z + q))
        )


# C1 grows in b0 (the composition: its factors b0^2 (1 + b0^3 (b0 - 1)) and the bracket both grow
# in b0 >= 1; the per-factor growth is read off the printed form).
@theorem
def C1_grows_in_its_b0_factors():
    """C1 (lambda free) = (1/(4 pi (1 + lambda_-) r)) G(b0) W(b0, z) with G = b0^2 (1 + b0^3 (b0-1)) and
    W = z (b0 (b0-1)/(2 pi) + 1/(2 sqrt 3)) + 1, both positive factors growing in b0 >= 1. So C1 grows
    with b0, once G and W do; the growth of G and W themselves is read off the printed form (M)."""
    G1, G2, W1, W2, inv, C1, C1p = (unknown(n) for n in ("G1", "G2", "W1", "W2", "inv", "C1", "C1p"))
    with given(G1 >= 0, G2 >= G1, W1 >= 0, W2 >= W1, inv >= 0,
               G1 * W1 * inv == C1, C1p == G2 * W2 * inv,
               example=[G1 == 0, G2 == 0, W1 == 0, W2 == 0, inv == 0, C1 == 0, C1p == 0]):
        return show(
            C1p >= C1,
            using=[
                a_product_of_bigger_nonnegative_factors_is_bigger.where(
                    [(a, G1), (a2, G2), (b, W1), (b2, W2)]
                ),
                a_product_of_bigger_nonnegative_factors_is_bigger.where(
                    [(a, G1 * W1), (a2, G2 * W2), (b, inv), (b2, inv)]
                ),
            ],
        )


# C1 decreases as lambda_- grows (the factor 1/(1 + lambda_-)).
@theorem
def C1_decreases_in_lambda_minus():
    """C1 = (1/(4 pi (1 + lambda_-) r)) times positive factors; so a larger lambda_- gives a smaller C1.
    With K = the positive factors, C1 (1 + lambda_-) = K and C1' (1 + lambda_-') = K give C1' <= C1."""
    K, lam, lamp, C1, C1p = (unknown(n) for n in ("K", "lam", "lamp", "C1", "C1p"))
    with given(K > 0, lam > 0, lamp >= lam, C1 * (1 + lam) == K, C1p * (1 + lamp) == K,
               example=[K == 1, lam == 1, lamp == 1, exact("1/2") == C1, C1p == exact("1/2")]):
        return show(C1p <= C1)


@theorem
def z_over_s_grows_with_z():
    """z/s grows with z, for s > 0. Since e^t grows with t, b0 = e^{z/s} grows with z: one step of M
    for b0 (and so for C1, which grows with b0). The exp step is a hand step (chemlean will not take
    exp of an unknown expression)."""
    with given(ss > 0, zz <= zzp):
        return show(zz / ss <= zzp / ss)


C1, C1p, d2, d2p, h0, h0p, H, Hp, J, Jp, A, Ap = (
    unknown("C1"),
    unknown("C1p"),
    unknown("d2"),
    unknown("d2p"),
    unknown("h0"),
    unknown("h0p"),
    unknown("H"),
    unknown("Hp"),
    unknown("J"),
    unknown("Jp"),
    unknown("A"),
    unknown("Ap"),
)
kappa = unknown("kappa")  # carries the exact value 1/sqrt 3 > 0


@theorem
def c2_grows_in_C1():
    """C2 = C1/(1 - d2) sqrt(h0) H J grows with C1 (all other factors held fixed and positive)."""
    with given(C1 > 0, C1p >= C1, d2 >= 0, d2 < 1, h0 > 0, H > 0, J > 0):
        return show(
            C1 / (1 - d2) * sqrt(h0) * H * J <= C1p / (1 - d2) * sqrt(h0) * H * J,
            using=[
                a_product_of_bigger_nonnegative_factors_is_bigger.where(
                    [
                        (a, C1),
                        (a2, C1p),
                        (b, 1 / (1 - d2) * sqrt(h0) * H * J),
                        (b2, 1 / (1 - d2) * sqrt(h0) * H * J),
                    ]
                )
            ],
        )


@theorem
def c2_grows_in_d2():
    """C2 grows with d2 (d2 < 1), through the factor 1/(1 - d2)."""
    with given(C1 > 0, d2 >= 0, d2p >= d2, d2p < 1, h0 > 0, H > 0, J > 0):
        return show(
            C1 / (1 - d2) * sqrt(h0) * H * J <= C1 / (1 - d2p) * sqrt(h0) * H * J,
            using=[
                a_positive_quotient_grows_with_its_numerator_and_denominator.where(
                    [(c, C1), (cp, C1), (d, d2), (e, d2p)]
                ),
                a_product_of_bigger_nonnegative_factors_is_bigger.where(
                    [
                        (a, C1 / (1 - d2)),
                        (a2, C1 / (1 - d2p)),
                        (b, sqrt(h0) * H * J),
                        (b2, sqrt(h0) * H * J),
                    ]
                ),
            ],
        )


@theorem
def c2_grows_in_h0():
    """C2 grows with h0, through the factor sqrt(h0)."""
    with given(C1 > 0, d2 >= 0, d2 < 1, h0 > 0, h0p >= h0, H > 0, J > 0):
        return show(
            C1 / (1 - d2) * sqrt(h0) * H * J <= C1 / (1 - d2) * sqrt(h0p) * H * J,
            using=[
                a_square_root_grows_with_its_argument.where([(h, h0), (h2, h0p)]),
                a_product_of_bigger_nonnegative_factors_is_bigger.where(
                    [
                        (a, sqrt(h0)),
                        (a2, sqrt(h0p)),
                        (b, C1 / (1 - d2) * H * J),
                        (b2, C1 / (1 - d2) * H * J),
                    ]
                ),
            ],
        )


@theorem
def c2_grows_in_H():
    """C2 grows with H."""
    with given(C1 > 0, d2 >= 0, d2 < 1, h0 > 0, H > 0, Hp >= H, J > 0):
        return show(
            C1 / (1 - d2) * sqrt(h0) * H * J <= C1 / (1 - d2) * sqrt(h0) * Hp * J,
            using=[
                a_product_of_bigger_nonnegative_factors_is_bigger.where(
                    [
                        (a, H),
                        (a2, Hp),
                        (b, C1 / (1 - d2) * sqrt(h0) * J),
                        (b2, C1 / (1 - d2) * sqrt(h0) * J),
                    ]
                )
            ],
        )


@theorem
def c2_grows_in_J():
    """C2 grows with J."""
    with given(C1 > 0, d2 >= 0, d2 < 1, h0 > 0, H > 0, J > 0, Jp >= J):
        return show(
            C1 / (1 - d2) * sqrt(h0) * H * J <= C1 / (1 - d2) * sqrt(h0) * H * Jp,
            using=[
                a_product_of_bigger_nonnegative_factors_is_bigger.where(
                    [
                        (a, J),
                        (a2, Jp),
                        (b, C1 / (1 - d2) * sqrt(h0) * H),
                        (b2, C1 / (1 - d2) * sqrt(h0) * H),
                    ]
                )
            ],
        )


@theorem
def d2_grows_in_h0():
    """d2 = ((h0 - 1)/2 + 1/sqrt 3) A H C1 grows with h0 (h0 >= 1)."""
    with given(h0 >= 1, h0p >= h0, kappa > 0, A > 0, H > 0, C1 > 0):
        return show(
            ((h0 - 1) / 2 + kappa) * A * H * C1 <= ((h0p - 1) / 2 + kappa) * A * H * C1,
            using=[
                a_product_of_bigger_nonnegative_factors_is_bigger.where(
                    [
                        (a, (h0 - 1) / 2 + kappa),
                        (a2, (h0p - 1) / 2 + kappa),
                        (b, A * H * C1),
                        (b2, A * H * C1),
                    ]
                )
            ],
        )


@theorem
def d2_grows_in_A():
    """d2 grows with A."""
    with given(h0 >= 1, kappa > 0, A > 0, Ap >= A, H > 0, C1 > 0):
        return show(
            ((h0 - 1) / 2 + kappa) * A * H * C1 <= ((h0 - 1) / 2 + kappa) * Ap * H * C1,
            using=[
                a_product_of_bigger_nonnegative_factors_is_bigger.where(
                    [
                        (a, A),
                        (a2, Ap),
                        (b, ((h0 - 1) / 2 + kappa) * H * C1),
                        (b2, ((h0 - 1) / 2 + kappa) * H * C1),
                    ]
                )
            ],
        )


@theorem
def d2_grows_in_H():
    """d2 grows with H."""
    with given(h0 >= 1, kappa > 0, A > 0, H > 0, Hp >= H, C1 > 0):
        return show(
            ((h0 - 1) / 2 + kappa) * A * H * C1 <= ((h0 - 1) / 2 + kappa) * A * Hp * C1,
            using=[
                a_product_of_bigger_nonnegative_factors_is_bigger.where(
                    [
                        (a, H),
                        (a2, Hp),
                        (b, ((h0 - 1) / 2 + kappa) * A * C1),
                        (b2, ((h0 - 1) / 2 + kappa) * A * C1),
                    ]
                )
            ],
        )


@theorem
def d2_grows_in_C1():
    """d2 grows with C1."""
    with given(h0 >= 1, kappa > 0, A > 0, H > 0, C1 > 0, C1p >= C1):
        return show(
            ((h0 - 1) / 2 + kappa) * A * H * C1 <= ((h0 - 1) / 2 + kappa) * A * H * C1p,
            using=[
                a_product_of_bigger_nonnegative_factors_is_bigger.where(
                    [
                        (a, C1),
                        (a2, C1p),
                        (b, ((h0 - 1) / 2 + kappa) * A * H),
                        (b2, ((h0 - 1) / 2 + kappa) * A * H),
                    ]
                )
            ],
        )


# ---------------------------------------------------------------------------------------------------------
# 5. The analytical steps that are read but not re-derived.
# ---------------------------------------------------------------------------------------------------------


@theorem
def eleven_point_eight_norm_inputs():
    """Join In: the five norm inequalities ||D^3 psi||_{L2} <= x gamma, ||D^2 psi||_{L2} <=
    x gamma/(2 pi), ||D psi||_{L2} <= x gamma/(2 pi)^2, ||D^2 psi||_{C0} <= x gamma/(2 sqrt 3),
    ||D psi||_{C0} <= x gamma/(12 sqrt 5), and the derivative-ratio bounds u, k of 3.8 and 11.1.
    The first is the definition of the ||D^3 psi||_{L2}/(gamma ||phi||_{C4}) ratio; the next three
    are elementary Bessel/Fourier (||D^{3-j} psi||_{L2} <= ||D^3 psi||_{L2}/(2 pi)^j) and the two C0
    ones follow from the same series with sum_{n != 0} n^{-2k} = 2 zeta(2k) — the derivation is in
    markdown section 3, but it is NOT encoded here, because chemlean has no Fourier series. The
    ratio bounds u = 1/(2 sqrt 3), k = 1/(12 sqrt 5), u2 = 1/(12 sqrt 210) (3.8, Green kernel/
    Favard) are read via the sibling leaf r3-k6-herman-p-formulas-valid, not re-derived."""
    return sorry(
        "Herman 144 3.8/11.1: the u/k derivative-ratio bounds u = (1/4,1/32,1/192), k = (k1,k2,k3) (read via the sibling r3 leaf); the four L2/C0 norm inequalities of 11.8 are hand-derived from Bessel and zeta(2), zeta(4) in markdown section 3.a"
    )


@theorem
def eleven_point_nine_bounds_the_fixed_point():
    """Join P (and only P now): Herman's proof that the chain of 11.9 (h0, K, H, z, b0, C1, d2, C2)
    does bound ||D^3 psi||_{L2} / (gamma ||phi||_{C4}) for the Schauder fixed point of 10.3, under
    11.10 1) to 4). Read (10.3, 10.6, 9.4, 9.6, 10.5), not re-derived: this is the analytic interface
    to the sibling leaves read-9-3-9-6-c1, read-10-3-conjugacy and read-publ-ihes-ix-ii. Join G
    (validity at gamma = (3 - sqrt 5)/2, r = 1 for every constant type) and join H (h0 <= the least
    fixed point of H_y) are now hand-proved in markdown section 7, not named here."""
    return sorry(
        "Herman 144 11.9 and 10.3/10.6: the chain bounds C2 and the fixed point exists (read, not re-derived)"
    )
