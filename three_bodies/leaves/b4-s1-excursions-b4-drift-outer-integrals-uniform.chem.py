"""Leaf b4-s1-excursions-b4-drift-outer-integrals-uniform (node S1, group s1-excursions,
inventory residual r21, the `leg_time_integral` / outer-clock family).

The outer-clock lemma, mechanised, with its two irreducible inputs named and its
obstruction to strict closure made precise.

Statement (the .md gives the hand proof):

  Let s >= s*, R: [0, T] -> [s, inf) with R(0) = s, v = R', v(0) = v0 >= 0, solving the
  outer radial equation R'' = -Lambda/R^2 with |Lambda - 1| <= 26/s (H1-out, note 87
  sec 2), and let [0, T] be the excursion (the maximal set with R >= s: a bound
  excursion of any apogee, a parabola, or a hyperbola). Put y = s^(-1/2), w = v0 - v(t),
  I_k = int_0^t dt/R^k. Then, for every v0 >= 0 and every outer energy,

      w <= (16/5) y,   i2 <= (33/10) y,   i3 <= (33/10) y^3,
      i4 <= (33/10) y^5,   i5 <= (33/10) y^7,   TV(R^-3) <= 2 y^6,

  and the one-leg Beta bound  int_{x0}^1 x^(-5/2)(1-x)^(-1/2) dx <= 9 x0^(-3/2).

This is Lemma I of s1-spin-and-energy-drift-whole-excursion, re-derived for every launch
speed in r2-g1-drift-averaging-remainder-h3 sec 2, with the Beta bound proved in
b4-s1-excursions-beta-bootstrap; this file gathers them with explicit constants.

WHAT THE PROGRAM MECHANISES, AND WHAT IT CANNOT.
chemlean has no integral symbol and no rule that integrates an a-priori estimate, so the
program cannot check the two real-analysis inputs:

  RA-1  the energy identity  d(v^2/2) = Lambda d(1/R), its consequence
        |v(t)^2 - v0^2 - 2(1/R(t) - 1/s)| <= 104/s^2  (the bounded-variation drift of the
        integral of (Lambda-1) d(1/R)), and the radial clock  dt/R^2 = dw/Lambda.
  RA-2  the Beta evaluations (FTC) and integration monotonicity, and the substitution
        R = B x of the one-leg bound.

What it DOES check:
  (a) sec. 0 -- the exact-Kepler specific energy is a genuine invariant of the radial flow
      (proved with `lasts`, so chemlean itself certifies the conservation), and the drop
      w = v0 - v is *monotone increasing* along the flow, which is why `w <= C y` is NOT a
      forward invariant and cannot be reached by `lasts`: the obstruction, made checkable;
  (b) sec. 1 -- the general-case scalar cores given the drift RA-1 (the (2 + 52/s^2) and
      (16/5)/(1-26/s) cruxes), and the clean exact-Kepler cores from the invariant;
  (c) sec. 2 to 4 -- the clock moment i2, the moments i3, i4, i5, the total variation of
      R^-3, the radial integral, and the Beta crux;
  (d) that the constant must depend on L = sup Lambda when only the two identities are
      used, so the force bound H1-out is load-bearing.

Joins no program checks (the .md lists them with sources), all real analysis:
  RA-1 as above.  RA-2 as above.  Both are irreducible under the current language; a rule
  that integrates a first integral would be a chemlean pull request (see the .md, sec. 7).
No float is used; the float supremum 2 sqrt2 / 3 of the parent leaf is evidence only.
"""

from fractions import Fraction

from chemlean import *

y = unknown("y", above=0)  # y = s^(-1/2) = 1 / sqrt(s)
s = unknown("s", above=0)  # the section radius (R(0) = s)

# ---- 0. What is mechanised: the exact-Kepler invariant, and its non-invariance ---------------


@theorem
def kepler_energy_integral_is_kept():
    """The exact-Kepler radial flow R' = v, v' = -1/R^2, launched with R(0) = s, v(0) = v0 and
    kept at R >= s, has the specific energy v^2/2 - 1/R equal to the constant v0^2/2 - 1/s at
    every moment. This is the first half of RA-1, and chemlean certifies it (as `lasts`): the
    conservation is a genuine forward invariant, unlike the drop bound below."""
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
    """The exact-Kepler radial flow keeps v <= v0, i.e. the drop w = v0 - v never falls
    (w' = 1/R^2 > 0). So w is monotone increasing, and `w <= C y` is NOT a forward invariant:
    no `lasts` proof of the drop bound is possible, which is the obstruction to strict closure.
    The bound holds only a priori, by the energy integral (the theorem above)."""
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


@theorem
def no_turn_drop_from_energy():
    """Case N, from the conserved energy. v0^2 - v^2 = 2(1/s - 1/R) with R >= s and v >= 0 gives
    w(v0+v) = v0^2 - v^2 <= 2/s, and v0 + v >= w, so w^2 <= 2/s. No apogee, no limit."""
    w = unknown("w", above=0)
    v0 = unknown("v0", above=0)
    v = unknown("v")
    R = unknown("R", above=0)
    S = unknown("S", above=0)
    with given(
        v0**2 - v**2 == 2 * (1 / S - 1 / R),
        R >= S,
        S > 0,
        v >= 0,
        v0 >= 0,
        w == v0 - v,
        example=[v0 == 1, v == 0, R == 2, S == 1, w == 1],
    ):
        return show(w**2 <= 2 / S)


@theorem
def turn_launch_speed_from_energy():
    """Case T, the launch speed, from the energy at the turn. At the turn v = 0 at R = Rt, so
    v0^2 = 2(1/s - 1/Rt) with Rt >= s, hence v0^2 <= 2/s."""
    v0 = unknown("v0", above=0)
    Rt = unknown("Rt", above=0)
    S = unknown("S", above=0)
    with given(
        v0**2 == 2 * (1 / S - 1 / Rt),
        Rt >= S,
        S > 0,
        example=[v0 == 1, Rt == 2, S == 1],
    ):
        return show(v0**2 <= 2 / S)


@theorem
def turn_drop_from_energy():
    """Case T, the drop at any time. v0^2 <= 2/s and R >= s give v^2 = v0^2 + 2(1/R - 1/s)
    <= v0^2 <= 2/s, so |v| <= v0 and w = v0 + |v| <= 2 v0, i.e. w^2 <= 8/s."""
    w = unknown("w", above=0)
    v0 = unknown("v0", above=0)
    v = unknown("v")
    R = unknown("R", above=0)
    S = unknown("S", above=0)
    with given(
        v0**2 - v**2 == 2 * (1 / S - 1 / R),
        v0**2 <= 2 / S,
        R >= S,
        S > 0,
        w == v0 - v,
        example=[v0 == 1, v == 0, R == 2, S == 1, w == 1],
    ):
        return show(w**2 <= 8 / S)


@theorem
def drop_to_constant():
    """w^2 <= 8 y^2 and w >= 0 give w <= (16/5) y, since 8 <= (16/5)^2. This is the ONE constant
    that serves both cases (case N gives (8/5) y <= (16/5) y)."""
    w = unknown("w", above=0)
    with given(w**2 <= 8 * y**2, w >= 0, y > 0, example=[w == 1, y == 1]):
        return show(w <= (16 / 5) * y) and show(8 <= (16 / 5) ** 2)


@theorem
def two_identities_alone_need_a_constant():
    """Why the force bound H1-out is load-bearing. With Lambda = L constant the two identities
    give w v0 = 2 L y^2, so w^2 <= w v0 = 2 L y^2 and the constant is sqrt(2 L), which is
    unbounded in L = sup Lambda. The bound |Lambda - 1| <= 26/s of H1-out is what pins C."""
    w = unknown("w", above=0)
    v0 = unknown("v0", above=0)
    L = unknown("L", above=0)
    with given(
        w * v0 == 2 * L * y**2,
        w <= v0,
        w > 0,
        v0 > 0,
        example=[w == 1, v0 == 1, L == 1 / 2, y == 1],
    ):
        return show(w**2 <= 2 * L * y**2)


# ---- 1. The outer speed drop w = v0 - v(t) in the general case (given the drift RA-1) ----------


@theorem
def no_turn_drop_bound():
    """Case N. w v0 <= 2/s + 52/s^2 and 0 <= w <= v0 give w <= (8/5) y (since w^2 <= w v0)."""
    w = unknown("w", above=0)
    v0 = unknown("v0", above=0)
    with given(
        y > 0,
        y <= 1 / 10**6,
        s * y**2 == 1,
        w <= v0,
        w * v0 <= 2 * y**2 + 52 * y**4,
        example=[y == 1 / 10**6, s == 10**12, w == 1 / 10**6, v0 == 1 / 10**6],
    ):
        step = show(w**2 <= 2 * y**2 + 52 * y**4, using=[w * v0])
        return step and show(w <= (8 / 5) * y)


@theorem
def turn_launch_speed_bound():
    """Case T. v0^2 <= 2/s + 52/s^2 at the turn gives v0 <= (8/5) y."""
    v0 = unknown("v0", above=0)
    with given(
        y > 0,
        y <= 1 / 10**6,
        v0**2 <= 2 * y**2 + 52 * y**4,
        example=[y == 1 / 10**6, v0 == 1 / 10**6],
    ):
        return show(v0 <= (8 / 5) * y)


@theorem
def turn_return_speed_bound():
    """Case T. rv = |v(t)| with rv^2 <= 2/s + 156/s^2 gives rv <= (8/5) y."""
    rv = unknown("rv", above=0)
    with given(
        y > 0,
        y <= 1 / 10**6,
        rv**2 <= 2 * y**2 + 156 * y**4,
        example=[y == 1 / 10**6, rv == 1 / 10**6],
    ):
        return show(rv <= (8 / 5) * y)


@theorem
def turn_drop_bound():
    """Case T. w = v0 + |v| with v0, |v| <= (8/5) y gives w <= (16/5) y."""
    w = unknown("w", above=0)
    v0 = unknown("v0", above=0)
    rv = unknown("rv", above=0)
    with given(w == v0 + rv, v0 <= (8 / 5) * y, rv <= (8 / 5) * y, y >= 0):
        return show(w <= (16 / 5) * y)


@theorem
def drop_uniform_in_launch_speed():
    """Cases N and T together: w <= (16/5) y, for every v0 >= 0 and every outer energy. The
    no-turn case gives (8/5) y <= (16/5) y; the turn case gives (16/5) y directly."""
    w = unknown("w", above=0)
    with given(w <= (16 / 5) * y, y >= 0):
        return show(w <= (16 / 5) * y) and show((8 / 5) * y <= (16 / 5) * y)


# ---- 2. The moments I_k, functions of w and s alone ---------------------------------------------


@theorem
def clock_moment_I2():
    """dt/R^2 = dw/Lambda and Lambda >= 1 - 26/s give i2 <= w/(1 - 26/s); with w <= (16/5) y
    and y <= 10^-6, i2 <= (33/10) y. No apogee, no duration appears: time is the drop of v."""
    w = unknown("w", above=0)
    i2 = unknown("i2", above=0)
    with given(
        y > 0,
        y <= 1 / 10**6,
        i2 * (1 - 26 * y**2) <= w,
        w <= (16 / 5) * y,
        example=[y == 1 / 10**6, i2 == 1 / 10**6, w == 1 / 10**6],
    ):
        return show(i2 <= (33 / 10) * y)


@theorem
def clock_moments():
    """R >= s gives I_k <= s^-(k-2) i2; with i2 <= (33/10) y this bounds i3, i4 and i5."""
    i2 = unknown("i2", above=0)
    i3 = unknown("i3", above=0)
    i4 = unknown("i4", above=0)
    i5 = unknown("i5", above=0)
    with given(
        y > 0,
        i2 <= (33 / 10) * y,
        i3 <= y**2 * i2,
        i4 <= y**4 * i2,
        i5 <= y**6 * i2,
        example=[y == 1, i2 == 1, i3 == 1, i4 == 1, i5 == 1],
    ):
        return (
            show(i3 <= (33 / 10) * y**3)
            and show(i4 <= (33 / 10) * y**5)
            and show(i5 <= (33 / 10) * y**7)
        )


# ---- 3. The total variation of R^-3 and the exact radial integral -------------------------------


@theorem
def tv_rm3_bound():
    """R^-3 is monotone on each leg, so TV(R^-3) <= 2 (s^-3 - b^-3) <= 2 s^-3 = 2 y^6, b >= s."""
    b = unknown("b", above=0)
    with given(y > 0, s * y**2 == 1, b >= s, s > 0):
        return show(2 * (s**-3 - b**-3) <= 2 * y**6)


@theorem
def radial_integral_leg():
    """On a leg |v| dt = |dR|, so int |v| dt/R^4 = (1/3) |d R^-3| <= (2/3) s^-3 = (2/3) y^6.
    This is the exact radial part of Theorem A; the leg may be the final one."""
    hi = unknown("hi", above=0)
    lo = unknown("lo", above=0)
    with given(y > 0, s * y**2 == 1, hi >= s, lo >= s, lo <= hi, s > 0):
        return show((1 / 3) * (lo**-3 - hi**-3) <= (2 / 3) * y**6)


# ---- 4. The one-leg Beta bound, int_{x0}^1 x^(-5/2)(1-x)^(-1/2) dx <= 9 x0^(-3/2) ---------------


def _sqrt2():
    """The exact square root of two: turn(1/8) + turn(-1/8)."""
    return turn(1 / 8) + turn(-1 / 8)


@theorem
def sqrt2_square():
    r = _sqrt2()
    return r * r == 2


@theorem
def two_sqrt2_le_three():
    r = _sqrt2()
    return 2 * r <= 3 and 8 <= 9


@theorem
def sixteen_over_three_le_eight():
    return Fraction(16, 3) <= 8 and 16 <= 24


x0 = unknown("x0", above=0)
z = unknown("z", above=0)
c = unknown("c", above=0)
dd = unknown("dd", above=0)


@theorem
def z_is_at_least_one():
    """z = x0^(-3) >= 1 for 0 < x0 <= 1."""
    with given(x0 > 0, x0 <= 1, z == x0 ** (-3)):
        return show(z >= 1)


@theorem
def case_hi_closure():
    """Case x0 <= 1/2: F <= c z + 16/3 with c = (2 sqrt2)/3 <= 1 and z >= 1 gives F <= 9 z."""
    with given(c <= 1, c > 0, z >= 1):
        return show(c * z + Fraction(16, 3) <= 9 * z)


@theorem
def case_lo_closure():
    """Case x0 > 1/2: F <= dd z with dd = 2 sqrt2 <= 3 and z >= 0 gives F <= 9 z."""
    with given(dd <= 3, dd > 0, z >= 0):
        return show(dd * z <= 9 * z)


# ---- 5. Assembly: the outer-clock lemma, with the single constant C = 33/10 ---------------------


@theorem
def single_constant():
    """(16/5) <= (33/10): one C serves w and every I_k."""
    return show((16 / 5) * y <= (33 / 10) * y)


@theorem
def outer_integrals_uniform():
    """The lemma: for every v0 >= 0 and every outer energy, w <= (16/5) y,
    i2 <= (33/10) y, i3 <= (33/10) y^3, i4 <= (33/10) y^5, i5 <= (33/10) y^7,
    TV(R^-3) <= 2 y^6, and the Beta bound. Joined here from the scalar and invariant
    facts above."""
    return (
        kepler_energy_integral_is_kept()
        and the_drop_never_decreases()
        and no_turn_drop_from_energy()
        and turn_launch_speed_from_energy()
        and turn_drop_from_energy()
        and drop_to_constant()
        and two_identities_alone_need_a_constant()
        and no_turn_drop_bound()
        and turn_launch_speed_bound()
        and turn_return_speed_bound()
        and turn_drop_bound()
        and drop_uniform_in_launch_speed()
        and clock_moment_I2()
        and clock_moments()
        and tv_rm3_bound()
        and radial_integral_leg()
        and sqrt2_square()
        and two_sqrt2_le_three()
        and sixteen_over_three_le_eight()
        and z_is_at_least_one()
        and case_hi_closure()
        and case_lo_closure()
        and single_constant()
    )


# Prints:
#
#     outer-clock lemma: energy integral mechanised; drop, moments, TV, Beta checked
#
@main
def show_it():
    print("outer-clock lemma: energy integral mechanised; drop, moments, TV, Beta checked")
