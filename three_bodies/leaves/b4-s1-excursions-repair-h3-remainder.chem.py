"""Leaf b4-s1-excursions-repair-h3-remainder: the H3 averaging remainder for one excursion.

See the .md beside this file.  ONLY SCALAR ARITHMETIC is checked: the bookkeeping of every term of
the one-excursion drift bound, with the explicit small constant C, the outer clock, and the leading
term.  The primitive is the ALGEBRAIC Kepler primitive W1 (a polynomial in the inner state), so no
Gronwall constant and no `exp` enters; this is what removes the unevaluated C_W' of the first pass.

Notation (normalised units a0 = 1, G M_total = 1).  y = S^(-1/2), 1/S = y^2, S^(-5/2) = y^5,
S >= 10^12 is y <= 10^-6.  mu = 1 - kappa <= 1, |s0| <= 1.  Height rho = max(1,(H+1)/5), so
|h| <= 5 rho and rho y <= 10^-6.

Outer clock (s1-spin Lemma I, corrected here): the speed drop W = v0 - v is bounded by (16/5) y for
EVERY launch speed v0 and every outer energy; hence I2 = int dt/R^2 <= (33/10) y, I3 <= (33/10) y^3,
I4 <= (33/10) y^5, int |v| dt/R^4 <= (2/3) y^6, int |h| dt/R^5 <= 5 rho (33/10) y^7, all
independent of the apogee B, v0, v_inf and the duration.  (The first pass wrote W <= (3/2) y; that
is only the no-turn case, wrong on a turn-and-return leg.  The constant (16/5) y is the true bound
and still gives I2 <= (33/10) y.)

Joins made by hand or by reading, NOT checked here:

  J1. Newtonian equations in Jacobi variables; eps = |u|^2/2 - kappa/r = -kappa/(2a); the element
      identities b = u x s/kappa - q/r, e = |b|, |s|^2 = kappa a (1 - e^2). Textbook.
  J2. Vector identities q x T0 = B[q q^T] with B[Q] = (3 mu/R^3)(Q N) x N, V = v N + (h x N)/R
      (hence |N'| = |h|/R^2 exactly), and d(v^2/2) = Lambda d(1/R). Hand.
  J3. Integration by parts along the true flow, with the total time derivative of the primitive:
      for g = q q^T - M and the algebraic primitive W1, g = (W1)' - D1 with D1 = W1' - g, so
      int B[g] dt = [B[W1]]_0^t - int B'[W1] dt - int B[D1] dt. Hand (product rule).
  J4. The algebraic Kepler primitive W1 = a^(3/2) P/sqrt(M1) (P the fourth-degree polynomial of
      note 18), a POLYNOMIAL in the inner state, with W1' = q q^T - M along the Kepler flow and
      |W1| <= 10 a^(7/2)/sqrt(kappa) <= 227 on K.  b4-s1-excursions-repair-source-inputs s.7. Read.
  J5. Under the tide, |W1' - (q q^T - M)| <= 420 a^(7/2) delta/sqrt(kappa) with
      delta = 5 mu a^(3/2)/(sqrt(kappa) R^3), i.e. |D1| <= d1/R^3, d1 = 2100 mu a_hi^5/kappa
      <= 268800.  source-inputs s.7. Read.
  J6. M is Lipschitz on K, |d_a M| <= 8.48, |d_b M| <= 21.6, |d_s M| <= 80 (crude L_M <= 111 is
      checked below); the elements drift at |a'| <= 7680/R^3, |b'| <= 7680/R^3, |s'| <= 48/R^3, so
      |d/dt M(x(t))| <= (8.48*7680 + 21.6*7680 + 80*48)/R^3 <= 234855/R^3. Read + hand.
  J7. The force bounds H1 of note 87 s.2 re-derived in source-inputs s.4-s.6: |T| <= 12/R^3,
      |T1| = |T - T0| <= 300/R^4, |s'| <= 48/R^3, |h'| <= 60/R^3, |eps'| <= 240/R^3,
      |Lambda - 1| <= 26 rho^2 y^2, r <= 4.  Machine-checked there. Read.
  J8. The outer clock of s1-spin s.2 / b4-s1-excursions-b4-drift-h3-one-excursion s.5, and the
      first-failure bootstrap. Re-derived by hand in the .md (sections 4-5). Read.
"""

from chemlean import *

y = unknown("y", above=0)
mu = unknown("mu", above=0)
rho = unknown("rho", above=0)
d1 = unknown("d1", above=0)


# ---------------------------------------------------------------------------
# 1. The leading term is 15 mu |s0| e0^2 Gamma(t), in the launch axes i, j.
# ---------------------------------------------------------------------------


@theorem
def diagonal_moment_gap():
    """(1/2 + 2 e^2) - (1 - e^2)/2 = (5/2) e^2: the diagonal moments of M0 differ by (5/2) e0^2."""
    e = unknown("e")
    return (exact("1/2") + 2 * e**2) - (1 - e**2) / 2 == exact("5/2") * e**2


@theorem
def torque_component_along_spin():
    """k . ((M0 N) x N) = (alpha X) Y1 - (beta Y1) X = (alpha - beta) X Y1; alpha, beta the
    diagonal moments."""
    X = unknown("X")
    Y1 = unknown("Y1")
    e = unknown("e")
    al = exact("1/2") + 2 * e**2
    be = (1 - e**2) / 2
    return (al * X) * Y1 - (be * Y1) * X == (al - be) * X * Y1


@theorem
def coefficient_fifteen():
    """2 (from |s|^2 = |s0|^2 + 2 s0.Ds) times 3 mu (from B) times (5/2) e0^2 |s0|
    = 15 mu |s0| e0^2."""
    s0 = unknown("s0", above=0)
    e0 = unknown("e0")
    return 2 * (3 * mu) * (exact("5/2") * e0**2) * s0 == 15 * mu * s0 * e0**2


# ---------------------------------------------------------------------------
# 2. The outer clock (corrected), uniform in B, v0, v_inf and the duration.
# ---------------------------------------------------------------------------

v0 = unknown("v0", above=0)
W = unknown("W", above=0)
I2 = unknown("I2", above=0)
I3 = unknown("I3", above=0)
I4 = unknown("I4", above=0)


@theorem
def lambda_positive():
    """Lambda >= 1 - 26 rho^2 y^2 >= 1/2 once rho y <= 1e-6: 26 rho^2 y^2 = 26 (rho y)^2."""
    with given(
        rho * y <= exact("1e-6"),
        rho >= 0,
        y > 0,
        example=[y == exact("1e-7"), rho == 1],
    ):
        return show(26 * rho**2 * y**2 <= exact("1/2"))


@theorem
def no_turn_speed_drop():
    """No turn: W v0 = v0^2 - v_inf^2 <= 2 y^2 + 52 rho^2 y^4, so W^2 <= W v0 <= (8/5 y)^2 and
    W <= (8/5) y.  (a fast launch has small W.)"""
    with given(
        W <= v0,
        W * v0 <= 2 * y**2 + 52 * rho**2 * y**4,
        rho * y <= exact("1e-6"),
        y <= exact("1e-6"),
        y > 0,
        rho >= 0,
        example=[y == exact("1e-7"), W == exact("1e-7"), v0 == exact("1e-7"), rho == 1],
    ):
        small = show(52 * rho**2 * y**4 <= exact("14/25") * y**2)
        sq = show(W**2 <= W * v0, using=[small])
        return show(W**2 <= (exact("8/5") * y) ** 2, using=[sq, small])


@theorem
def turn_speed_drop():
    """Turn and return, or read early: at the turn v0^2 <= 2 y^2 + 52 rho^2 y^4, and on the leg
    |v|^2 <= 2 y^2 + 156 rho^2 y^4, so W = v0 + |v| <= (16/5) y."""
    v = unknown("v", above=0)
    with given(
        v0**2 <= 2 * y**2 + 52 * rho**2 * y**4,
        v**2 <= 2 * y**2 + 156 * rho**2 * y**4,
        rho * y <= exact("1e-6"),
        y <= exact("1e-6"),
        y > 0,
        rho >= 0,
        v >= 0,
        example=[y == exact("1e-7"), v0 == exact("1e-7"), v == exact("1e-7"), rho == 1],
    ):
        small = show(156 * rho**2 * y**4 <= exact("14/25") * y**2)
        return show((v0 + v) ** 2 <= (exact("16/5") * y) ** 2, using=[small])


@theorem
def outer_clock_int_h3():
    """dt/R^2 = dw/Lambda with Lambda >= 1 - 26 rho^2 y^2, and W <= (16/5) y, give
    I2 <= (33/10) y.  (The correct W bound is (16/5) y, not (3/2) y.)"""
    with given(
        I2 * (1 - 26 * rho**2 * y**2) <= W,
        W <= exact("16/5") * y,
        rho * y <= exact("1e-6"),
        y > 0,
        example=[y == exact("1e-7"), I2 == exact("1e-8"), W == exact("1e-7"), rho == 1],
    ):
        slack = show(I2 * (1 - 26 * rho**2 * y**2) >= I2 * exact("99/100"))
        return show(I2 <= exact("33/10") * y, using=[slack])


@theorem
def moment_bounds_h3():
    """R >= S: I3 <= y^2 I2 <= (33/10) y^3, I4 <= y^2 I3 <= (33/10) y^5."""
    with given(
        I3 <= y**2 * I2,
        I4 <= y**2 * I3,
        I2 <= exact("33/10") * y,
        y > 0,
        example=[
            y == exact("1e-7"),
            I2 == exact("1e-8"),
            I3 == exact("1e-23"),
            I4 == exact("1e-38"),
        ],
    ):
        a = show(I3 <= exact("33/10") * y**3)
        b = show(I4 <= exact("33/10") * y**5)
        return a and b


@theorem
def radial_variation_h3():
    """|v| dt = |dR| on a monotone leg: int |v| dt/R^4 <= (2/3) y^6, which is <= y^5 for y <= 1.
    Separately 1/R^5 <= S^-3/R^2 gives int dt/R^5 <= S^-3 I2 <= (33/10) y^7."""
    with given(y <= 1, y > 0, example=[y == exact("1/2")]):
        return show(exact("2/3") * y**6 <= y**5)


@theorem
def fifth_moment_h3():
    """R >= S: int dt/R^5 <= S^-3 I2 <= (33/10) y^7, so against |h| <= 5 rho it is
    int |h| dt/R^5 <= 5 rho (33/10) y^7."""
    with given(
        I2 <= exact("33/10") * y,
        y > 0,
        example=[y == exact("1e-7"), I2 == exact("1e-8")],
    ):
        return show(y**6 * I2 <= exact("33/10") * y**7)


# ---------------------------------------------------------------------------
# 3. The five error terms of Delta s, each bounded by (coefficient) * y^5.
# ---------------------------------------------------------------------------


@theorem
def octupole_term_h3():
    """|int q x T1 dt| <= r |T1| I4 <= 4 * 300 I4 = 1200 I4 <= 1200 * (33/10) y^5 = 3960 y^5."""
    with given(
        I4 <= exact("33/10") * y**5, y > 0, example=[y == exact("1e-7"), I4 == exact("1e-38")]
    ):
        return show(1200 * I4 <= 3960 * y**5)


@theorem
def boundary_term_W1():
    """Two ends of [B[W1]]: 2 * 3 mu |W1| R^-3 <= 6 mu C1 y^6 <= 6 * 227 y^6 <= 2724 * 1e-6 y^5."""
    C1 = unknown("C1", above=0)
    with given(
        C1 <= 227,
        mu <= 1,
        mu >= 0,
        C1 >= 0,
        y <= exact("1e-6"),
        y > 0,
        example=[y == exact("1e-7"), C1 == 1, mu == 1],
    ):
        return show(6 * mu * C1 * y**6 <= 2724 * exact("1e-6") * y**5)


@theorem
def weight_term_W1():
    """|B'[W1]| <= 3 mu |W1| (3 |v| R^-4 + 10 R^-5), so with |N'| = |h|/R^2 (J2) and |h| <= 5 rho,
    int <= 3 mu C1 (2 y^6 + 33 rho y^7) <= 681 (2 * 1e-6 + 33 * 1e-12) y^5.  No bound on |V|."""
    C1 = unknown("C1", above=0)
    with given(
        C1 <= 227,
        mu <= 1,
        mu >= 0,
        C1 >= 0,
        rho >= 0,
        rho * y <= exact("1e-6"),
        y <= exact("1e-6"),
        y > 0,
        example=[y == exact("1e-7"), C1 == 1, mu == 1, rho == 1],
    ):
        return show(
            3 * mu * C1 * (2 * y**6 + 33 * rho * y**7)
            <= 681 * (2 * exact("1e-6") + 33 * exact("1e-12")) * y**5
        )


@theorem
def correction_factored():
    """The correction term 3 mu d1 (33/10) y^9 has coefficient <= 3 (33/10) 268800 * 1e-24 once
    d1 <= 268800, mu <= 1, y <= 1e-6.  Equivalent to mu d1 y^4 <= 268800 * 1e-24 after dividing by
    the positive factor 3 (33/10) y^5."""
    with given(
        d1 <= 268800,
        d1 >= 0,
        mu <= 1,
        mu >= 0,
        y <= exact("1e-6"),
        y > 0,
        example=[y == exact("1e-7"), d1 == 1, mu == 1],
    ):
        return show(mu * d1 * y**4 <= 268800 * exact("1e-24"))


@theorem
def correction_term_W1():
    """|D1| = |W1' - (q q^T - M)| <= d1/R^3 with d1 <= 268800, so |B[D1]| <= 3 mu d1 R^-6 and
    int <= 3 mu d1 S^-4 I2 <= 9.9 d1 y^9 <= 3 * 268800 * (33/10) * 1e-24 y^5."""
    with given(
        d1 <= 268800,
        d1 >= 0,
        mu <= 1,
        mu >= 0,
        y <= exact("1e-6"),
        y > 0,
        example=[y == exact("1e-7"), d1 == 1, mu == 1],
    ):
        return show(
            3 * mu * d1 * exact("33/10") * y**9
            <= 3 * 268800 * exact("33/10") * exact("1e-24") * y**5,
            using=[correction_factored],
        )


@theorem
def freezing_term_W1():
    """Element drift weighted by |D_x M|: (8.48*7680 + 21.6*7680 + 80*48)/R^3 <= 234855/R^3, so
    |M(x(t)) - M0| <= 234855 I3 and int |B[M-M0]| <= 3 * 234855 I3^2 <= 3 * 234855 * (33/10)^2
    1e-6 y^5."""
    Mrate = unknown("Mrate", above=0)
    with given(
        Mrate <= 234855,
        Mrate >= 0,
        I3 <= exact("33/10") * y**3,
        I3 >= 0,
        mu <= 1,
        mu >= 0,
        y <= exact("1e-6"),
        y > 0,
        example=[y == exact("1e-7"), Mrate == 1, I3 == exact("1e-21"), mu == 1],
    ):
        return show(
            3 * mu * Mrate * I3**2 <= 3 * 234855 * exact("33/10") ** 2 * exact("1e-6") * y**5
        )


@theorem
def squared_increment_h3():
    """|Delta s| = |int q x T dt| <= r |T| I3 <= 4 * 12 I3 = 48 I3, so |Delta s|^2 <= (48 * 33/10)^2
    y^6 <= 25091 * 1e-6 y^5."""
    with given(
        I3 <= exact("33/10") * y**3,
        y <= exact("1e-6"),
        y > 0,
        example=[y == exact("1e-7"), I3 == exact("1e-21")],
    ):
        return show((48 * I3) ** 2 <= 25091 * exact("1e-6") * y**5)


# ---------------------------------------------------------------------------
# 4. The explicit constants of the algebraic primitive and the tidal bounds.
# ---------------------------------------------------------------------------


@theorem
def c_w1_bound():
    """C1 = 10 a_hi^(7/2)/sqrt(kappa) <= 10 * (283/25) * 2 = 226.4 <= 227, since a_hi <= 2 gives
    a_hi^(7/2) <= 2^(7/2) <= 283/25 (as (283/25)^2 = 80089/625 >= 128 = 2^7) and kappa >= 1/4 gives
    1/sqrt(kappa) <= 2."""
    square = show(128 <= (exact("283/25")) ** 2)
    bound = show(10 * exact("283/25") * 2 <= 227)
    return square and bound


@theorem
def d_one_bound():
    """d1 = 2100 mu a_hi^5/kappa <= 2100 * 1 * 32 * 4 = 268800: mu <= 1, a_hi <= 2, kappa >= 1/4."""
    return show(2100 * 1 * 32 * 4 <= 268800)


@theorem
def lipschitz_M_explicit():
    """On K: a <= 2, e <= 9/10, |s| >= 1/10 (|s|^2 = kappa a (1-e^2) >= 19/800).
    Then |d_a M| <= a(1 + 4 e^2) <= 2(1 + 4(9/10)^2) = 8.48; |d_b M| <= (a^2/2) 12 e <= 24(9/10) =
    21.6; |d_s M| <= (a^2/2) 4/|s| <= 8/(1/10) = 80.  So L_M <= 110.08 <= 111."""
    a = unknown("a", above=0)
    e = unknown("e", above=0)
    ks = unknown("ks", above=0)
    floor = show(exact("1/4") * exact("1/2") * (1 - exact("81/100")) == exact("19/800"))
    with given(
        a <= 2,
        a >= 0,
        e >= 0,
        e <= exact("9/10"),
        ks >= exact("1/10"),
        example=[a == 1, e == exact("1/10"), ks == 1],
    ):
        da = show(a * (1 + 4 * e**2) <= 2 * (1 + 4 * exact("81/100")))
        db = show((a**2 / 2) * 12 * e <= 24 * exact("9/10"))
        ds = show((a**2 / 2) * 4 / ks <= 8 / exact("1/10"))
        return floor and da and db and ds


@theorem
def element_rate_weighted():
    """The weighted element rate 8.48*7680 + 21.6*7680 + 80*48 = 234854.4 <= 234855."""
    return show(exact("848/100") * 7680 + exact("216/10") * 7680 + 80 * 48 <= 234855)


# ---------------------------------------------------------------------------
# 5. Assemble: C = 2 (octupole + boundary + weight + correction + freezing) + squared <= 7950.
# ---------------------------------------------------------------------------


@theorem
def h3_total_constant():
    """C = 2 (3960 + 2724e-6 + 681(2e-6 + 33e-12) + 3*268800*(33/10)e-24 + 3*234855*(33/10)^2 e-6)
    + 25091 e-6 <= 7950.  Every summand is one of the term bounds above, in y^5 units."""
    octupole = exact("3960")
    boundary = 2724 * exact("1e-6")
    weight = 681 * (2 * exact("1e-6") + 33 * exact("1e-12"))
    correction = 3 * 268800 * exact("33/10") * exact("1e-24")
    freezing = 3 * 234855 * exact("33/10") ** 2 * exact("1e-6")
    squared = 25100 * exact("1e-6")
    total = 2 * (octupole + boundary + weight + correction + freezing) + squared
    return show(total <= 7950)


# Prints:
#
#     scalar arithmetic of b4-s1-excursions-repair-h3-remainder checked
#
@main
def show_it():
    print("scalar arithmetic of b4-s1-excursions-repair-h3-remainder checked")
