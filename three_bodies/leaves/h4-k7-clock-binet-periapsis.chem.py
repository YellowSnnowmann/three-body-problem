"""Scalar and algebraic checks for h4-k7-clock-binet-periapsis (see the .md beside it).

The proof is in the markdown.  This program checks the real-number algebra: the element
tube, the Lagrange identity behind the angular clock, the forced Binet identity (with the
h' term and the radial tide T_r), the periapsis identity X = e, the periapsis constant, and
the timing arithmetic.  It states one ``sorry``: the timing step T.

Joins made only by reading / by hand (chemlean has no derivative and no integral):
  J-Newton  q'' = -q/r^3 + T, rho = 2/r - |u|^2, rho' = -2 u.T, and the segment tide bound
            |T| <= lambda r  (md sections 2, and h4-k7-clock-direct-first-exit).
  J-lag     |q x u|^2 + (q.u)^2 = r^2 |u|^2            (checked below).
  J-clock   theta_dot = h/r^2 from J-lag; the polar decomposition of q''  (md section 3-4).
  J-binet   the chain rule: r_dot = -h u', r_ddot = -h h' u' u^2 - h^2 u^2 u''
            (md section 4); the resulting identity is checked below.
  J-drift   |s - s0| <= 29 lambda and |e - e0| <= 29 lambda  (md section 2, note 89 section 2).
  J-turn    int_0^{2 pi} dphi/(1+e cos phi)^2 = 2 pi/(1-e^2)^{3/2}; the unperturbed period is
            2 pi  (md section 6).
  T         the timing: a periapsis occurs by time 6.53  (md section 6).  NAMED SORRY.
No float is used anywhere.  Every number is an exact rational.
"""

from chemlean import *

LAM = exact("1/1000")
C204 = exact("204/100")
PI_HI = exact("31416/10000")  # pi < 3.1416 (classical)
T653 = exact("653/100")
C45 = exact("45/1000")


# ------------------------------------------------------------------ the element tube


@theorem
def tube_lower_bound_is_positive():
    """1/2 - 29 lambda with lambda <= 1/1000 is 471/1000 > 0."""
    return (
        exact("29/1000") == 29 * LAM
        and exact("1/2") - exact("29/1000") == exact("471/1000")
        and exact("471/1000") > 0
    )


@theorem
def angular_clock_rate_is_positive():
    """h >= 471/1000 and r < 2.04 give phi_dot = h/r^2 >= (471/1000)/2.04^2 > 0."""
    h, r = unknown("h"), unknown("r")
    with given(
        h >= exact("471/1000"),
        r > 0,
        r < C204,
        example=[h == exact("471/1000"), r == 1],
    ):
        return show(h / r**2 > 0, using=[h / r**2])


@theorem
def element_tube():
    """|s0| >= 1/2, |s - s0| <= 29 lambda, lambda <= 1/1000 give |s| >= 471/1000 > 0.
    (|s| >= |s0| - |s - s0| >= 1/2 - 29 lambda; both |s|, |s0| >= 0.)"""
    s, s0, lam = unknown("s"), unknown("s0"), unknown("lam")
    with given(
        s0 >= exact("1/2"),
        s - s0 >= -29 * lam,
        lam > 0,
        lam <= LAM,
        s >= 0,
        example=[s == exact("1/2"), s0 == exact("1/2"), lam == LAM],
    ):
        return show(s >= exact("471/1000"), using=[lam * (LAM - lam) * 29, s0 - exact("1/2")])


# ------------------------------------------------------------------ the Lagrange identity


@theorem
def lagrange_identity_in_the_plane():
    """(q.u)^2 + (q x u)^2 = |q|^2 |u|^2, an exact polynomial identity in the plane.  With
    |q x u| = h this is h^2 + y^2 = r^2 |u|^2, the basis of theta_dot = h/r^2 and of X^2+Z^2=e^2."""
    q1, q2, u1, u2 = (unknown(n) for n in ("q1", "q2", "u1", "u2"))
    with given(example=[q1 == 1, q2 == 2, u1 == 0, u2 == 3]):
        return show(
            (q1 * u1 + q2 * u2) ** 2 + (q1 * u2 - q2 * u1) ** 2 == (q1**2 + q2**2) * (u1**2 + u2**2)
        )


# ------------------------------------------------------------------ the forced Binet system


@theorem
def binet_identity():
    """The forced Binet system, eliminated.  Chain rule: r_dot = -h u', r_ddot = -h h' u' u^2
    - h^2 u^2 u''.  Radial equation: r_ddot = h^2 u^3 - u^2 + T_r.  Eliminating r_ddot gives
    h^2 u^2 (u'' + u) = u^2 - h h' u' u^2 - T_r, i.e. u'' + u = 1/h^2 - h' u'/h - T_r/(h^2 u^2)."""
    u, up, up2, h, hp, Tr, rdd = (unknown(n) for n in ("u", "up", "up2", "h", "hp", "Tr", "rdd"))
    with given(
        h > 0,
        u > 0,
        rdd == -h * hp * up * u**2 - h**2 * u**2 * up2,
        rdd == h**2 * u**3 - u**2 + Tr,
        example=[u == 1, up == 0, up2 == 0, h == 1, hp == 0, Tr == 0, rdd == 0],
    ):
        return show(
            h**2 * u**2 * (up2 + u) == u**2 - h * hp * up * u**2 - Tr,
            using=[
                -h * hp * up * u**2 - h**2 * u**2 * up2 - (h**2 * u**3 - u**2 + Tr),
                h**2 * u**2 * (up2 + u) - (h**2 * u**2 * up2 + h**2 * u**3),
            ],
        )


@theorem
def unperturbed_binet_is_kepler():
    """With h' = 0 and T_r = 0 the Binet equation is u'' + u = 1/h^2.  Its solution
    u = (1 + e cos phi)/h^2 has u'' = -e cos phi/h^2, so u'' + u = 1/h^2: checked as the
    exact identity (1 + e c)/h^2 - e c/h^2 = 1/h^2 for every c = cos phi."""
    e, c, h = unknown("e"), unknown("c"), unknown("h")
    with given(h > 0, example=[e == 1, c == 0, h == 1]):
        return show((1 + e * c) / h**2 - e * c / h**2 == 1 / h**2)


@theorem
def osculating_axis_is_one():
    """h0^2 = 1 - e0^2 (rho0 = 1) and a (1 - e0^2) = h0^2 give a = 1, so the unperturbed
    period 2 pi a^{3/2} is 2 pi.  (Kepler: period = 2 pi a^{3/2}, GM = 1.)"""
    h0sq, e0sq, a = unknown("h0sq"), unknown("e0sq"), unknown("a")
    with given(
        h0sq >= exact("1/4"),
        e0sq >= 0,
        e0sq <= 1,
        h0sq == 1 - e0sq,
        a > 0,
        a * (1 - e0sq) == h0sq,
        example=[h0sq == exact("3/4"), e0sq == exact("1/4"), a == 1],
    ):
        return show(a == 1)


# ------------------------------------------------------------------ the periapsis and its constant


@theorem
def xz_identity():
    """X = 1 - rho r, Z = l y with l^2 = rho, and X^2 + Z^2 = e^2.  Written with l = sqrt(rho),
    so the identity is (1 - rho r)^2 + rho y^2 = e^2; a polynomial identity given rho = 2/r - w
    (w = |u|^2), h^2 + y^2 = r^2 w, and e^2 = 1 - rho h^2.  Checked with r > 0."""
    r, rr, y, w, h2, e2, rho = (unknown(n) for n in ("r", "rr", "y", "w", "h2", "e2", "rho"))
    with given(
        r > 0,
        rr == r * r,
        rho * r == 2 - w * r,
        h2 + y * y == rr * w,
        e2 == 1 - rho * h2,
        example=[r == 1, rr == 1, y == 0, w == 1, h2 == 1, e2 == 0, rho == 1],
    ):
        return show((1 - rho * r) ** 2 + rho * y * y == e2)


@theorem
def periapsis_X_equals_e():
    """At a periapsis y = 0, so Z = 0 and X = 1 - rho r = +- e; the periapsis (min r) is X = e.
    Then rho r = 1 - e, i.e. r = (1 - e)/rho."""
    rho, r, e = unknown("rho"), unknown("r"), unknown("e")
    with given(
        rho > 0,
        r > 0,
        e >= 0,
        1 - rho * r == e,
        example=[rho == 1, r == 1, e == 0],
    ):
        return show(rho * r == 1 - e)


@theorem
def periapsis_constant_multiplied():
    """r rho = 1 - e, rho >= 1 - 15 lambda, e >= e0 - 29 lambda, r >= 0 give
    r (1 - 15 lambda) <= 1 - e0 + 29 lambda.  (r(1-15 lam) <= r rho = 1 - e <= 1 - e0 + 29 lam.)"""
    r, rho, e, e0, lam = (unknown(n) for n in ("r", "rho", "e", "e0", "lam"))
    with given(
        r >= 0,
        rho >= 1 - 15 * lam,
        r * rho == 1 - e,
        e0 - e <= 29 * lam,
        example=[r == 1, rho == 1, e == 0, e0 == 0, lam == LAM],
    ):
        return show(
            r * (1 - 15 * lam) <= 1 - e0 + 29 * lam,
            using=[r * (rho - (1 - 15 * lam)), e + 29 * lam - e0],
        )


@theorem
def periapsis_constant_is_45_lambda():
    """r (1 - 15 lambda) <= 1 - e0 + 29 lambda with lambda <= 1/1000 and e0 >= 0 gives
    r <= 1 - e0 + 45 lambda.  ((1 - 15 lam)(r - (1 - e0 + 45 lam)) <= 1 - e0 + 29 lam
    - (1 - e0 + 45 lam)(1 - 15 lam) = -lam(1 + 15 e0 - 675 lam) <= 0, and 1 - 15 lam > 0.)"""
    r, e0, lam = (unknown(n) for n in ("r", "e0", "lam"))
    with given(
        r >= 0,
        e0 >= 0,
        lam > 0,
        lam <= LAM,
        r * (1 - 15 * lam) <= 1 - e0 + 29 * lam,
        example=[r == 1, e0 == 0, lam == LAM],
    ):
        return show(r <= 1 - e0 + 45 * lam)


@theorem
def the_task_44_is_not_reached():
    """r(1 - 15 lam) <= 1 - e0 + 29 lam gives r - (1 - e0) <= 44 lam/(1 - 15 lam) > 44 lam.
    So the clean additive constant is 45 lambda, not 44; 44 lambda needs e0 >= 44 lam.
    Check exact: 44/(1 - 15 lam) with lam = 1/1000 is 44000/985 > 44."""
    return (
        exact("44000/985") == 44 / (1 - 15 * LAM)
        and exact("44000/985") > 44
        and exact("44000/985") < 45
    )


# ------------------------------------------------------------------ the timing arithmetic


@theorem
def target_6_53_is_two_pi_times_39_25_lambda():
    """2 pi (1 + 39.25 lambda) with pi < 3.1416 and lambda = 1/1000 is below 6.53; the target
    6.53 allows a relative time error of 39.25 lambda.  (39.25/1000 = 157/4000.)"""
    return show(2 * PI_HI * (1 + exact("157/4000")) < T653) and show(
        exact("157/4000") == exact("3925/100000")
    )


@theorem
def comparison_constant_46_exceeds_the_target():
    """The h-drift over one turn permits |h - h0|/h0 = 46 lambda at h0 = 1/2, giving the period
    estimate 2 pi (1 + 46 lambda) = 6.572... > 6.53.  So the crude comparison exceeds the target;
    this is why the timing step T is open (md section 6)."""
    t = 2 * PI_HI * (1 + 46 * LAM)
    return show(t > T653) and show(exact("46/1000") == 46 * LAM)


@theorem
def comparison_constant_reaches_the_weaker_7():
    """The same comparison stays below the weaker 7 of note 89: 2 pi (1 + 110 lambda) < 7."""
    t = 2 * PI_HI * (1 + 110 * LAM)
    return show(t < 7) and show(t > T653)


@theorem
def sorry_timing_a_periapsis_occurs_by_time_6_53():
    """T: under (H1) to (H4), some t_m in [0, 6.53] has y(t_m) = 0 and X(t_m) = +e(t_m)
    (a periapsis), so that section 5 applies.  THIS IS THE OPEN STEP (md section 6).  The
    crude comparison gives a constant of order 46 to 110, above the 39.25 the target allows;
    a tighter h-drift over one turn, or a Sturm comparison, is needed."""
    return sorry("timing: the Binet comparison reaches C lambda with C of order 46-110 > 39.25")


# ------------------------------------------------------------------ the circular case e0 = 0


@theorem
def circular_case_constant():
    """e0 = 0 (|s0| = 1) gives r <= (1 + 29 lambda)/(1 - 15 lambda) <= 1 + 45 lambda,
    i.e. 1 - e0 + 45 lambda.  Check at lam = 1/1000: (1 + 29/1000)/(1 - 15/1000) =
    (1029/1000)/(985/1000) = 1029/985 = 1.04467... < 1.045."""
    v = (1 + 29 * LAM) / (1 - 15 * LAM)
    return show(v == exact("1029/985")) and show(v < 1 + 45 * LAM)


@theorem
def circular_case_every_time_is_a_periapsis():
    """e0 = 0 and rho0 = 1: X = 1 - rho r and e = 0, so a periapsis (X = e = 0) is y = 0, r = 1/rho.
    With |rho - 1| <= 15 lam, r = 1/rho <= 1 + 16 lam <= 1 + 44 lam = 1 - e0 + 44 lam."""
    rho, lam = unknown("rho"), unknown("lam")
    with given(
        rho >= 1 - 15 * lam,
        lam > 0,
        lam <= LAM,
        example=[rho == 1, lam == LAM],
    ):
        return show(1 / rho <= 1 + 44 * lam)


@theorem
def time_reversal_keeps_the_spin_square():
    """Under q(t) -> q(-t): u -> -u, s = q x u -> -s, so h^2 = |s|^2 and y = q.u -> -y are kept;
    h^2 + y^2 = r^2|u|^2 is invariant.  Checked as the identity (h^2 + y^2) - r^2|u|^2 = 0 with
    both signs of u: the replacement u -> -u leaves it unchanged (the exact polynomial identity)."""
    q1, q2, u1, u2 = (unknown(n) for n in ("q1", "q2", "u1", "u2"))
    r2 = q1**2 + q2**2
    with given(example=[q1 == 1, q2 == 2, u1 == 3, u2 == 4]):
        return show(
            ((q1 * u2 - q2 * u1) ** 2 + (q1 * u1 + q2 * u2) ** 2) - r2 * (u1**2 + u2**2) == 0
        ) and show(
            ((q1 * (-u2) - q2 * (-u1)) ** 2 + (q1 * (-u1) + q2 * (-u2)) ** 2) - r2 * (u1**2 + u2**2)
            == 0
        )


# Prints:
#
#     h4-k7-clock-binet-periapsis: scalar Binet checks pass (1 sorry: the timing step T)
#
@main
def main():
    print("h4-k7-clock-binet-periapsis: scalar Binet checks pass (1 sorry: the timing step T)")
