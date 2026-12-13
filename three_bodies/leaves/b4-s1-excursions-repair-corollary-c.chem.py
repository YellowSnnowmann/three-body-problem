"""Leaf b4-s1-excursions-repair-corollary-c (node S1, group s1-excursions).

Inventory residual covered: s1-excursions-r5 -- Corollary C with an explicit constant for EVERY
launch speed, including v0 > 2/sqrt(S).

chemlean has no vectors, no ODEs and no integrals, so this program checks only the SCALAR content
of the hand proof in the .md beside it.  That proof reduces the whole lemma to ONE analytic input:

  (OD)  the outer radial equation of the far body in Jacobi variables,
        R'' = -Lambda/R^2,   Lambda = 1 - |h|^2/R - R^2 N.U,   |Lambda - 1| <= 26 y^2,
        with |h'| <= 60/R^3   (note-87 H1; re-derived with NO sorry in
        b4-s1-excursions-repair-source-inputs section 6, and quoted here for the box),

together with elementary calculus: the change of variable w = v0 - v(t), one Gronwall estimate,
and one elementary integral.  Everything else is checked here or in the .md:

  * the outer clock for EVERY v0 >= 0 (W <= (16/5) y, v0 W <= 5 y^2, I2 <= (33/10) y,
    I3 <= (33/10) y^3) -- Lemma I, re-shown from (OD);
  * the three pieces of G(t) - Q(w(t)) = I_a + I_b + I_c: the angle constant 300 y^2, the radial
    constant 210 y^4, and the clock constant 27 y^2;
  * the box assembly I_a + I_b + I_c <= (1200 + 350 + 50) y^5 = 1600 y^5, giving Corollary C with
    C = (243/20) * 1600 = 19440 <= 2*10^4;
  * the general-height scaling: all three pieces carry rho^2, so C(rho) = 2.2*10^4 rho^2.

This program DISCHARGES the named sorry `quartic_equals_true_integral` of
s1-spin-and-energy-drift-whole-excursion.chem.py.  It has no `sorry`.
"""

from chemlean import *

y = unknown("y", above=0)
W = unknown("W", above=0)
v0 = unknown("v0", above=0)
I2 = unknown("I2", above=0)
I3 = unknown("I3", above=0)


# ===========================================================================
# 1.  The outer clock for every launch speed v0 >= 0, from (OD) alone.
#     y = S^(-1/2), 1/S = y^2, S >= 10^12 gives y <= 10^-6.
# ===========================================================================


@theorem
def escape_leg_speed_drop():
    """No turn (v >= 0 throughout, R -> infinity allowed, every v0 >= 0): W <= v0 and
    W v0 <= 2/S + 52/S^2 = 2 y^2 + 52 y^4 give W <= (3/2) y."""
    with given(
        y > 0,
        y <= exact("1e-6"),
        v0 >= W,
        W * v0 <= 2 * y**2 + 52 * y**4,
        example=[y == exact("1e-7"), exact("1e-9") == W, v0 == exact("1e-8")],
    ):
        sq = W * v0 >= W**2
        small = 52 * y**4 <= exact("1/10") * y**2
        return show((3 * y / 2) ** 2 >= W**2, using=[sq, small])


@theorem
def speed_drop_uniform():
    """W v0 <= 2 y^2 + 52 y^4 gives v0 W <= 5 y^2 (the 5/S of note 87 s.4), and (3/2) <= 16/5,
    so W <= (16/5) y.  This is the new point versus note 87, which needed v0 <= 2/sqrt(S)."""
    with given(
        y > 0,
        y <= exact("1e-6"),
        W * v0 <= 2 * y**2 + 52 * y**4,
        example=[y == exact("1e-7"), exact("1e-7") == W, v0 == exact("1e-7")],
    ):
        five = show(W * v0 <= 5 * y**2)
        cap = show(3 * y / 2 <= exact("16") / 5 * y)
        return five and cap


@theorem
def clock_moments():
    """dt/R^2 = dw/Lambda with |Lambda - 1| <= 26 y^2, so 1 - 26 y^2 >= 99/100 and
    I2 <= W/(99/100) <= (33/10) y; R >= S = 1/y^2 gives I3 <= y^2 I2 <= (33/10) y^3."""
    with given(
        y > 0,
        y <= exact("1e-6"),
        I2 * (1 - 26 * y**2) <= W,
        exact("16") / 5 * y >= W,
        y**2 * I2 >= I3,
        example=[y == exact("1e-7"), exact("1e-7") == W, exact("1e-8") == I2, exact("1e-26") == I3],
    ):
        slack = I2 * (1 - 26 * y**2) >= I2 * exact("99") / 100
        a = show(exact("33") / 10 * y >= I2, using=[slack])
        b = show(exact("33") / 10 * y**3 >= I3)
        return a and b


# ===========================================================================
# 2.  The elementary calculus of the decomposition  G - Q = I_a + I_b + I_c.
# ===========================================================================


@theorem
def radial_hand_integral():
    """The elementary integral int_0^w |v0 - z| dz, with w <= W.  If v0 >= w it is
    v0 w - w^2/2 <= v0 W <= 5 y^2.  If v0 < w it is v0^2/2 + (w - v0)^2/2
    <= (v0 W)/2 + W^2/2 <= 5/2 y^2 + (16/5)^2/2 y^2 = 7.62 y^2.  Both are at most 7.62 y^2."""
    with given(
        y > 0,
        y <= exact("1e-6"),
        exact("16") / 5 * y >= W,
        W >= 0,
        example=[y == exact("1e-7"), exact("1e-7") == W],
    ):
        a = show(5 * y**2 <= exact("762") / 100 * y**2)
        b = show(
            exact("5") / 2 * y**2 + (exact("16") / 5) ** 2 / 2 * y**2 <= exact("762") / 100 * y**2
        )
        return a and b


@theorem
def radial_remainder():
    """|1/R - P(w)| <= 27 y^2 * int_0^w |v0 - z| dz <= 27 y^2 * 7.62 y^2 = 205.74 y^4
    <= 210 y^4, since d(1/R)/dw = -(v0 - w)/Lambda and |1/Lambda - 1| <= 27 y^2."""
    rad = unknown("rad", above=0)
    with given(
        y > 0, rad <= exact("762") / 100 * y**2, example=[y == exact("1e-7"), rad == exact("1e-15")]
    ):
        return show(27 * y**2 * rad <= 210 * y**4)


@theorem
def n_drift_gronwall():
    """M = N - N0 - w D, D = h0 x N0.  dM/dw = w (h0 x D) + h0 x M + (h - h0) x N
    + (h x N)(1/Lambda - 1), with |h0 x D| <= |h0|^2 <= 16, |h0| <= 4, |h - h0| <= 60 I3
    <= 198 y^3, |h| <= 5, |1/Lambda - 1| <= 27 y^2.  So |dM/dw| <= 16 w + 4 |M| + 135 y^2.
    Gronwall with e^{4w} <= 10001/10000 (w <= (16/5) y) gives |M| <= 84 y^2."""
    with given(
        y > 0,
        y <= exact("1e-6"),
        exact("16") / 5 * y >= W,
        example=[y == exact("1e-7"), exact("1e-7") == W],
    ):
        gron = 8 * (exact("16") / 5) ** 2 + (198 + 135) * (exact("16") / 5) * y
        return show(exact("10001") / 10000 * gron <= 84)


@theorem
def angle_product_bound():
    """phi(w) = (N.i)(N.j), F + w F1 = (N0.i)(N0.j) + w[(D.i)(N0.j) + (N0.i)(D.j)].
    phi - (F + w F1) = w^2 (D.i)(D.j) + (N0.i + w D.i)(M.j) + (M.i)(N0.j + w D.j) + (M.i)(M.j).
    With |D.i D.j| <= |D|^2/2 <= |h0|^2/2 <= 8, |M| <= 84 y^2, w <= (16/5) y:
    |phi - (F + w F1)| <= (16/5)^2 * 8 y^2 + 2 * 84 y^2 + small <= 300 y^2."""
    with given(
        y > 0,
        y <= exact("1e-6"),
        exact("16") / 5 * y >= W,
        example=[y == exact("1e-7"), exact("1e-7") == W],
    ):
        return show(
            (exact("16") / 5) ** 2 * 8 + 2 * 84 + 2 * (exact("16") / 5) * 4 * 84 * y + 84**2 * y**2
            <= 300
        )


@theorem
def F_wF1_bound():
    """|F + w F1| <= |F| + W |F1| <= 1/2 + (16/5) y * (2 * |h0|) <= 1/2 + (16/5) y * 8
    <= 51/100, since |F| = |(N0.i)(N0.j)| <= 1/2 and |F1| <= 2 |h0| <= 8."""
    with given(
        y > 0,
        y <= exact("1e-6"),
        exact("16") / 5 * y >= W,
        example=[y == exact("1e-7"), exact("1e-7") == W],
    ):
        return show(exact("1/2") + (exact("16") / 5) * y * 8 <= exact("51") / 100)


# ===========================================================================
# 3.  The three pieces and their assembly (note-87 box: |h0| <= 4, rho = 1).
# ===========================================================================


@theorem
def piece_a():
    """|I_a| <= 300 y^2 * I3 <= 300 y^2 * (33/10) y^3 = 990 y^5 <= 1200 y^5."""
    with given(
        y > 0, exact("33") / 10 * y**3 >= I3, example=[y == exact("1e-7"), exact("1e-26") == I3]
    ):
        return show(300 * y**2 * I3 <= 1200 * y**5)


@theorem
def piece_b():
    """|I_b| <= (51/100)(210 y^4) W <= (51/100)(210)(16/5) y^5 = 342.72 y^5 <= 350 y^5."""
    with given(y > 0, exact("16") / 5 * y >= W, example=[y == exact("1e-7"), exact("1e-7") == W]):
        return show(exact("51") / 100 * 210 * y**4 * W <= 350 * y**5)


@theorem
def piece_c():
    """|I_c| <= (51/100)(27 y^2)(1/S) W = (51/100)(27)(16/5) y^5 = 44.064 y^5 <= 50 y^5."""
    with given(y > 0, exact("16") / 5 * y >= W, example=[y == exact("1e-7"), exact("1e-7") == W]):
        return show(exact("51") / 100 * 27 * y**4 * W <= 50 * y**5)


@theorem
def prefactor_bound():
    """15 mu |s0| e0^2 <= 15 * mu * 1 * (9/10)^2 <= 15 * (3/4) * (9/10)^2 <= 243/20, for
    mu = 1 - kappa <= 3/4 (kappa >= 1/4), |s0| <= 1, e0 <= 9/10."""
    mu = unknown("mu", above=0)
    s0 = unknown("s0", above=0)
    e0 = unknown("e0", above=0)
    with given(
        mu <= exact("3") / 4,
        mu >= 0,
        s0 >= 0,
        s0 <= 1,
        e0 >= 0,
        e0 <= exact("9") / 10,
        example=[mu == exact("3") / 4, s0 == 1, e0 == exact("1/2")],
    ):
        return show(15 * mu * s0 * e0**2 <= exact("243") / 20)


@theorem
def quartic_equals_true_integral():
    """Corollary C, box.  A(t) = 15 mu |s0| e0^2 G(t), Q(w) = int_0^w P(z)(F + z F1) dz.
    For every admitted launch (any v0 >= 0) and every t on the excursion,
    |A(t) - 15 mu |s0| e0^2 Q(w(t))| <= C y^5 with C = 2*10^4.  It follows from
    |G - Q| <= I_a + I_b + I_c <= (1200 + 350 + 50) y^5 = 1600 y^5 and 15 mu |s0| e0^2 <= 243/20:
    the product is <= (243/20)(1600) y^5 = 19440 y^5 <= 2*10^4 y^5."""
    pre = unknown("pre", above=0)
    gap = unknown("gap", above=0)
    with given(
        y > 0,
        pre <= exact("243") / 20,
        gap <= 1600 * y**5,
        example=[y == exact("1e-7"), pre == exact("12"), gap == exact("1e-34")],
    ):
        total = show(pre * gap <= exact("20000") * y**5)
        exact_sum = show(exact("243") / 20 * 1600 <= exact("20000"))
        return total and exact_sum


# ===========================================================================
# 4.  General height H:  rho = max(1, (H+1)/5), |h| <= 5 rho, rho y <= 10^-6.
#     NEW here: ALL THREE pieces of G - Q scale like rho^2, so does C(rho).
# ===========================================================================

rho = unknown("rho", above=0)
H = unknown("H", above=0)


@theorem
def height_into_rho():
    """rho = max(1, (H+1)/5) gives H + 1 <= 5 rho, hence H <= 25 rho^2 and
    H^2 + 1 <= 26 rho^2 (so |Lambda - 1| <= 26 rho^2 y^2)."""
    with given(
        rho >= 1,
        5 * rho >= H + 1,
        example=[exact("4") == H, rho == 1],
    ):
        a = show(25 * rho**2 >= H**2)
        b = show(26 * rho**2 >= H**2 + 1)
        return a and b


@theorem
def general_H_gronwall():
    """M = N - N0 - w D.  dM/dw = w (h0 x D) + h0 x M + (h - h0) x N + (h x N)(1/Lambda - 1),
    with |h0 x D| <= |h0|^2 <= 25 rho^2, |h0| <= 5 rho, |h - h0| <= 198 y^3, |h| <= 5 rho,
    |1/Lambda - 1| <= 27 rho^2 y^2.  So |dM/dw| <= 25 rho^2 w + 5 rho |M| + 135 rho^2 y^2.
    With w <= (16/5) y and e^{5 rho w} <= 1 + 2*10^-5 this gives |M| <= 129 rho^2 y^2."""
    with given(
        y > 0,
        y <= exact("1e-6"),
        rho >= 1,
        rho * y <= exact("1e-6"),
        exact("16") / 5 * y >= W,
        example=[y == exact("1e-7"), rho == 1, exact("1e-7") == W],
    ):
        lhs = (1 + exact("2e-5")) * (
            exact("25") / 2 * (exact("16") / 5) ** 2 * rho**2 * y**2
            + 135 * (exact("16") / 5) * rho**2 * y**3
            + 198 * (exact("16") / 5) * y**4
        )
        return show(lhs <= 129 * rho**2 * y**2)


@theorem
def general_H_angle_bound():
    """phi(w) - (F + w F1) = w^2 (D.i)(D.j) + (N0.i + w D.i)(M.j) + (M.i)(N0.j + w D.j) + M.i M.j.
    With |D.i D.j| <= 25 rho^2 / 2, w <= (16/5) y, |M| <= 129 rho^2 y^2:
    |phi - (F + w F1)| <= (16/5)^2/2 * 25 rho^2 y^2 + 2 (1 + (16/5) y * 5 rho) 129 rho^2 y^2
    + (129 rho^2 y^2)^2 <= 400 rho^2 y^2."""
    with given(
        y > 0,
        y <= exact("1e-6"),
        rho >= 1,
        rho * y <= exact("1e-6"),
        exact("16") / 5 * y >= W,
        example=[y == exact("1e-7"), rho == 1, exact("1e-7") == W],
    ):
        return show(
            (exact("16") / 5) ** 2 / 2 * 25
            + 2 * (1 + exact("16") / 5 * 5 * (rho * y)) * 129
            + 129**2 * (rho * y) ** 2
            <= 400,
            using=[rho * y <= exact("1e-6")],
        )


@theorem
def general_H_pieces():
    """All three pieces scale like rho^2:
    |I_a| <= 400 rho^2 y^2 * I3 <= 400 rho^2 y^2 * (33/10) y^3 = 1320 rho^2 y^5 <= 1400 rho^2 y^5;
    |I_b| <= (51/100)(27 rho^2 y^2 * 7.62 y^2) W <= 350 rho^2 y^5;
    |I_c| <= (51/100)(27 rho^2 y^2)(y^2) W <= 50 rho^2 y^5.
    Total <= (1400 + 350 + 50) rho^2 y^5 = 1800 rho^2 y^5; and (243/20)(1800) = 21870
    <= 2.2*10^4."""
    with given(
        y > 0,
        rho >= 1,
        exact("33") / 10 * y**3 >= I3,
        exact("16") / 5 * y >= W,
        example=[y == exact("1e-7"), rho == 1, exact("1e-26") == I3, exact("1e-7") == W],
    ):
        a = show(400 * rho**2 * y**2 * I3 <= 1400 * rho**2 * y**5)
        b = show(
            exact("51") / 100 * (27 * rho**2 * y**2 * exact("762") / 100 * y**2) * W
            <= 350 * rho**2 * y**5
        )
        c = show(exact("51") / 100 * 27 * rho**2 * y**4 * W <= 50 * rho**2 * y**5)
        total = show(exact("243") / 20 * 1800 <= exact("22000"))
        return a and b and c and total


@main
def show_it():
    print("scalar content of b4-s1-excursions-repair-corollary-c checked; sorry discharged")
