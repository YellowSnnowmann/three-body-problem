"""Leaf b4-m2-transfers-a2-pairchange-sandwich (re-attack): the indexed pair-change sandwich,
derived here, and K3's two directions with the switch end-state.

Group `m2-transfers`, residual ids
  m2-transfers-r38  the pair-change sandwich with turn indices and B_min / B_max;
  m2-transfers-r37  K3 margin-iff-diameter, including the switch (kink) end-state.
Run:

    uv run chemlean three_bodies/leaves/b4-m2-transfers-a2-pairchange-sandwich.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-a2-pairchange-sandwich.chem.py

THE CLAIM, Part 1 (r38). At a far turn n the far body is k_n and B_n = G m_k (M - m_k), one of
three values. With B_min, B_max their least and greatest, the pointwise far-turn sandwich on B_k
gives the index-free form

    c B_min  <=  u_n R_n  <=  C B_max          at every far turn,

so a common margin exists iff sup_n R_n < infinity, and liminf u_n = 0 iff limsup R_n = infinity,
uniformly over the change of nearest pair. Two pointwise sandwiches are proved here:

    ELEMENTARY  (104/441) B_k <= u R <= (8/7) B_k      no Taylor, no mean value (P1 to P6);
    SHARP       (275/686) B_k <= u R <= (345/343) B_k  the stated constants (S1 to S5).

The elementary route uses no Taylor expansion and no mean-value inequality, but it is not
calculus-free: it still rests on the hand joins J-split (the Jacobi energy split, not
machine-checked here) and J-rad (differentiating R^2 = Y.Y twice). Only "no Taylor, no mean value"
is claimed.
The sharp route is CONDITIONAL on the two real-analysis facts C1 (Taylor's integral remainder) and
C2 (the vector mean-value inequality); they are hand-proved in the .md section 3 and enter as the
explicit `given`s of A4 and A5, never as a `sorry` (chemlean, an exact real-algebraic prover, has no
rule for either). So `--sorries` is empty, but this leaf is proved-conditional, not unconditional.

THE CLAIM, Part 2 (r37, K3). With G = 1, E = -W < 0, Sigma = m1 m2 + m1 m3 + m2 m3, b0 = Sigma/W
and the section S1 = 8 b0 (= 8 P/e of K3):
  (A) a diameter bound D <= D_max at the far turns gives the common margin
      u >= 104 B_min / (441 D_max) > 0;
  (B) a common margin u >= u* at the far turns, together with RETURN (every excursion of the far
      radius R above S1 is bounded, so it turns), gives R <= b0 + B_max/u* at every time, hence
      diameter <= max(S1, R(0), b0 + B_max/u*) + b0;
  (K) BEYOND S1 NO MAXIMUM OF R SITS ON A CHANGE OF THE NEAREST PAIR. Above S1 the smallest gap
      is attained by a unique pair: were it attained twice, the largest gap D would obey
      D <= 2g <= 2 b0 < S1 < R <= D, impossible (triangle). So the nearest pair is locally
      constant above S1, R is analytic there, and every local maximum of R above S1 is a smooth
      turn R'=0, R''<=0. This discharges join 3 of r2-g4-ledger-K3 (and join 4, used by B).

WHAT IS CHECKED HERE (chemlean, for every value of the unknowns):
  P1  B_k = G m_k (M - m_k), one closed form per far body;
  P2  the pull Phi >= (8/9) w, from d_i, d_j <= R + r <= 9R/8;
  P3  the motion <= (32/49) w, from |Y'|^2 <= 64 B_k/(49 R f) at a turn;
  P4, P5  the elementary sandwich c B_k <= u R <= C B_k, c = 104/441, C = 8/7;
  S1 to S4  the sharp sandwich (275/686, 345/343), from the tide and push bounds;
  I1  any pointwise c B_k <= u R <= C B_k gives the indexed c B_min <= u R <= C B_max;
  I2, I3  the indexed sharp and elementary sandwiches;
  I4  the four pointwise thresholds behind the (i)/(ii) sequence equivalences;
  K1 to K3  S1 = 8 b0; the smallest gap g <= b0; the triangle tie D <= 2g and R > S1 force D > 2b0;
  K4, K5  the sharp turn constant 104/441 and direction A (diameter gives a margin);
  K6, K7  direction B (a margin gives a radius, then a diameter).

WHAT IS NOT SHOWN BY THE PROGRAM (hand proofs in the .md, no `sorry` anywhere):
  * the Jacobi energy split (formula F), the radial identity R R'' = |Y'|^2 + Y.Y'';
  * the direct force bound -Y.F_k <= B_k/(R-r)^2 (Cauchy-Schwarz on the exact two-body force);
  * the tide bound T1 <= (2/343) w and the push bound P <= (32/343) w. These are the only two
    analytic inputs, and they are hand-proved in the .md section 3: the integral remainder of
    Taylor's formula, and the mean-value inequality for a vector field. They enter the program as
    the explicit `given`s of S1 and S2, never as a `sorry` (chemlean, an exact real-algebraic
    prover, has no rule for either);
  * the triangle and Jacobi inequalities, the energy bound g <= b0, the triangle fact "two equal
    smallest gaps force the largest gap <= twice the smallest", and the smoothness of an interior
    maximum of an analytic function;
  * the step from pointwise inequalities to sup / liminf / limsup of the turn sequence;
  * RETURN, and any diameter bound (H), are hypotheses only. Nothing here proves H.
No float is used in any claim.
"""

from fractions import Fraction as Q

from chemlean import *

# =====================================================================================================
# Part 1. The indexed pair-change sandwich. B_k = G m_k (M - m_k), one value per far body.
# =====================================================================================================
_m1 = unknown("m1", above=0)
_m2 = unknown("m2", above=0)
_m3 = unknown("m3", above=0)
_g = unknown("G", above=0)

# shared far-turn quantities (one value at a time; they change with the far body and the turn)
_Bk = unknown("B_k equals G m_k M_p", above=0)
_R = unknown("R", above=0)
_r = unknown("r", above=0)
_w = unknown("w equals B_k over R", above=0)
_Phi = unknown("Phi equals G m_k m_i over d_i plus m_j over d_j", above=0)
_motion = unknown("motion equals f over 2 |Y'|^2")
_u = unknown("u equals E_pair minus E")


@theorem
def P1_B_has_one_value_per_far_body():
    """B_k = G m_k (M - m_k), one closed form per far body, three in all, each positive. So along a
    turn sequence B_n takes at most three values, whatever the pair and whichever body is far."""
    M = _m1 + _m2 + _m3
    return (
        _g * _m1 * (_m2 + _m3) == _g * _m1 * (M - _m1)
        and _g * _m2 * (_m1 + _m3) == _g * _m2 * (M - _m2)
        and _g * _m3 * (_m1 + _m2) == _g * _m3 * (M - _m3)
        and _g * _m1 * (_m2 + _m3) > 0
        and _g * _m2 * (_m1 + _m3) > 0
        and _g * _m3 * (_m1 + _m2) > 0
    )


@theorem
def P2_the_pull_is_at_least_eight_ninths_of_w():
    """d_i, d_j <= R + r and R + r <= 9R/8 give Phi = G m_k(m_i/d_i + m_j/d_j) >= 8B_k/(9R) = 8w/9.
    The only input is the distance bound on each far distance (triangle inequality)."""
    with given(
        _Phi * (_R + _r) >= _Bk,
        _R + _r <= 9 * _R / 8,
        _R > 0,
        _Bk > 0,
        _R + _r > 0,
        _w * _R == _Bk,
        example=[_Phi == 1, _R == 8, _r == 1, _Bk == 8, _w == 1],
    ):
        return show(_Phi * 9 >= 8 * _w)


@theorem
def P3_the_motion_is_at_most_32_over_49_of_w():
    """At a turn |Y'|^2 <= 64 B_k/(49 R f) (radial equation plus the direct force bound), so
    motion = (f/2)|Y'|^2 <= 32 B_k/(49 R) = 32w/49."""
    _Y2 = unknown("|Y'|^2")
    _f = unknown("f equals m_k M_p over M", above=0)
    with given(
        _motion == _f * _Y2 / 2,
        _Y2 * 49 * _R * _f <= 64 * _Bk,
        _f > 0,
        _R > 0,
        _Bk > 0,
        _w * _R == _Bk,
        example=[_motion == 1 / 2, _Y2 == 1, _R == 1, _f == 1, _Bk == 1, _w == 1],
    ):
        return show(_motion * 49 <= 32 * _w)


@theorem
def P4_elementary_lower_bound_104_over_441():
    """u = Phi - motion, 9Phi >= 8w and 49 motion <= 32w give u >= (8/9 - 32/49) w = 104w/441."""
    with given(
        _u == _Phi - _motion,
        _Phi * 9 >= 8 * _w,
        _motion * 49 <= 32 * _w,
        _w > 0,
        example=[_Phi == 1, _motion == 0, _u == 1, _w == 1],
    ):
        return show(_u >= 104 * _w / 441)


@theorem
def P5_elementary_upper_bound_8_over_7():
    """u = Phi - motion, motion >= 0, Phi(R - r) <= B_k and R - r >= 7R/8 give u <= 8w/7."""
    with given(
        _u == _Phi - _motion,
        _motion >= 0,
        _Phi * (_R - _r) <= _Bk,
        _R - _r >= 7 * _R / 8,
        _R > 0,
        _Bk > 0,
        _R - _r > 0,
        _w * _R == _Bk,
        example=[_Phi == 1, _motion == 0, _u == 1, _R == 8, _r == 1, _Bk == 8, _w == 1],
    ):
        return show(_u * 7 <= 8 * _w)


@theorem
def P6_the_elementary_constants():
    """8/9 - 32/49 = 104/441 > 0 and 8/7 > 0; the elementary constants are below the sharp ones."""
    return (
        Q(8, 9) - Q(32, 49) == Q(104, 441)
        and Q(104, 441) > 0
        and Q(8, 7) > 0
        and Q(104, 441) < Q(275, 686)
        and Q(8, 7) > Q(345, 343)
    )


# =====================================================================================================
# Part 1 (sharp). The stated (275/686, 345/343), from the two hand-proved calculus inputs.
# =====================================================================================================
# =====================================================================================================
# Part 1 (sharp, algebra). The Hessian of 1/|z|, the tide combination, the outer acceleration. Every
# step here is checked; the only analytic inputs left are the two hand-proved calculus facts (A4
# takes the Taylor remainders, A5 the mean-value outputs, as explicit givens).
# =====================================================================================================
_z1 = unknown("z1")
_z2 = unknown("z2")
_z3 = unknown("z3")
_v1 = unknown("v1")
_v2 = unknown("v2")
_v3 = unknown("v3")


@theorem
def A1_cauchy_schwarz_from_lagrange_identity():
    """|z|^2|v|^2 - (z.v)^2 = (z1v2-z2v1)^2 + (z1v3-z3v1)^2 + (z2v3-z3v2)^2 >= 0. No spectral theorem."""
    Z = _z1**2 + _z2**2 + _z3**2
    V = _v1**2 + _v2**2 + _v3**2
    s = _z1 * _v1 + _z2 * _v2 + _z3 * _v3
    return (
        Z * V - s**2
        == (_z1 * _v2 - _z2 * _v1) ** 2
        + (_z1 * _v3 - _z3 * _v1) ** 2
        + (_z2 * _v3 - _z3 * _v2) ** 2
    )


@theorem
def A2_the_hessian_vector_norm_squared_expands():
    """sum_i (3 s z_i - Z v_i)^2 = Z (3 s^2 + Z V): a polynomial identity over the six coordinates."""
    Z = _z1**2 + _z2**2 + _z3**2
    V = _v1**2 + _v2**2 + _v3**2
    s = _z1 * _v1 + _z2 * _v2 + _z3 * _v3
    return (3 * s * _z1 - Z * _v1) ** 2 + (3 * s * _z2 - Z * _v2) ** 2 + (
        3 * s * _z3 - Z * _v3
    ) ** 2 == Z * (3 * s**2 + Z * V)


@theorem
def A3_the_hessian_norm_is_at_most_twice_the_scale():
    """|H v|^2 Z^4 = 3 s^2 + Z V with H = Hess(1/|z|), and s^2 <= Z V, give |H v| <= 2 |v| / |z|^3.
    This replaces the spectral theorem (K6's third sorry) by one expansion."""
    hv2 = unknown("|H v|^2", above=0)
    Z = unknown("Z equals |z|^2", above=0)
    V = unknown("V equals |v|^2", above=0)
    s2 = unknown("s^2 equals z dot v ^2", above=0)
    inputs = A1_cauchy_schwarz_from_lagrange_identity()
    with given(
        hv2 * Z**4 == 3 * s2 + Z * V,
        s2 <= Z * V,
        Z > 0,
        V >= 0,
        example=[hv2 == 4, Z == 1, V == 1, s2 == 1],
    ):
        return inputs and show(hv2 <= 4 * V / Z**3)


_tide = unknown("tide equals G m_k m_i over d_i plus m_j over d_j minus M_p over R")


@theorem
def A4_the_tide_bound_T1():
    """|e1| <= alpha^2 r^2 K, |e2| <= beta^2 r^2 K (the Taylor remainders), alpha + beta = 1 and
    tide = B_k (beta e1 + alpha e2) give |tide| <= B_k alpha beta r^2 K = T1. The first-order terms
    cancel. T1's far-constant value is D3."""
    a = unknown("alpha", above=0)
    b = unknown("beta", above=0)
    e1 = unknown("e1")
    e2 = unknown("e2")
    r = unknown("r", above=0)
    K = unknown("K equals 1 over R minus rho r ^3", above=0)
    T1 = unknown("T1 equals B_k alpha beta r^2 K", above=0)
    with given(
        a + b == 1,
        e1 <= a**2 * r**2 * K,
        e1 >= -(a**2) * r**2 * K,
        e2 <= b**2 * r**2 * K,
        e2 >= -(b**2) * r**2 * K,
        _tide == _Bk * (b * e1 + a * e2),
        T1 == _Bk * a * b * r**2 * K,
        example=[a == 1 / 2, b == 1 / 2, e1 == 0, e2 == 0, r == 1, K == 1, T1 == 1 / 4, _tide == 0, _Bk == 1],
    ):
        return show(_tide <= T1) and show(_tide >= -T1)


@theorem
def A5_the_outer_acceleration_bound():
    """|F(D1)-F(Y)| <= 2 alpha r K, |F(D2)-F(Y)| <= 2 beta r K (the mean-value outputs), alpha+beta=1
    and |a_tide| <= G M (beta d1 + alpha d2) give |a_tide| <= 4 G M alpha beta r K. No third
    derivative: the price is the constant, not the sign."""
    a = unknown("alpha", above=0)
    b = unknown("beta", above=0)
    r = unknown("r", above=0)
    K = unknown("K", above=0)
    d1 = unknown("|F D1 minus F Y |", above=0)
    d2 = unknown("|F D2 minus F Y |", above=0)
    at = unknown("|a_tide|", above=0)
    gm = unknown("G M", above=0)
    inputs = A3_the_hessian_norm_is_at_most_twice_the_scale()
    with given(
        a + b == 1,
        d1 <= 2 * a * r * K,
        d2 <= 2 * b * r * K,
        at <= gm * (b * d1 + a * d2),
        example=[
            a == 1 / 2,
            b == 1 / 2,
            r == 1,
            K == 1,
            d1 == 1,
            d2 == 1,
            at == 1,
            gm == 1,
        ],
    ):
        return inputs and show(at <= 4 * gm * a * b * r * K)


@theorem
def A6_the_push_is_at_most_two_B_alpha_beta_r_R_K():
    """P = (f/2) R |a_tide|, |a_tide| <= 4 G M alpha beta r K and f G M = B_k give
    P <= 2 B_k alpha beta r R K. (The one-line substitution to the D4 form
    P y^3 <= 2 w alpha beta x is hand algebra, .md section 3.2.)"""
    P = unknown("P equals f R |a_tide| over 2", above=0)
    f = unknown("f", above=0)
    at = unknown("|a_tide|", above=0)
    gm = unknown("G M", above=0)
    ab = unknown("alpha beta", above=0)
    K = unknown("K", above=0)
    with given(
        P == f * _R * at / 2,
        at <= 4 * gm * ab * _r * K,
        f * gm == _Bk,
        example=[
            P == 1 / 2,
            f == 1,
            at == 1,
            gm == 1,
            ab == 1,
            K == 1,
            _R == 1,
            _r == 1,
            _Bk == 1,
        ],
    ):
        return show(P <= 2 * _Bk * ab * _r * _R * K)


@theorem
def D3_the_far_tide_constant():
    """T1 y^3 <= w alpha beta x^2 with y >= 7/8, x <= 1/8, alpha beta <= 1/4 gives T1 <= 2w/343.
    The far-constant arithmetic of the tide bound (x = r/R, y = 1 - rho x, T1 = B_k alpha beta r^2 K)."""
    T1 = unknown("T1", above=0)
    y = unknown("y equals 1 minus rho r over R")
    x = unknown("x equals r over R")
    ab = unknown("alpha beta")
    with given(
        y >= 7 / 8,
        x >= 0,
        x <= 1 / 8,
        ab >= 0,
        ab <= 1 / 4,
        T1 >= 0,
        T1 * y**3 <= _w * ab * x**2,
        example=[T1 == 1 / 1000, y == 1, x == 1 / 8, ab == 1 / 4, _w == 1],
    ):
        return show(T1 <= 2 * _w / 343)


@theorem
def D4_the_far_push_constant():
    """P y^3 <= 2 w alpha beta x with y >= 7/8, x <= 1/8, alpha beta <= 1/4 gives P <= 32w/343.
    The far-constant arithmetic of the outer-acceleration push bound."""
    P = unknown("P equals f R |a_tide| over 2")
    y = unknown("y equals 1 minus rho r over R")
    x = unknown("x equals r over R")
    ab = unknown("alpha beta")
    with given(
        y >= 7 / 8,
        x >= 0,
        x <= 1 / 8,
        ab >= 0,
        ab <= 1 / 4,
        P >= 0,
        P * y**3 <= 2 * _w * ab * x,
        example=[P == 1 / 100, y == 1, x == 1 / 8, ab == 1 / 4, _w == 1],
    ):
        return show(P <= 32 * _w / 343)


@theorem
def S1_the_tide_is_at_most_2_over_343_of_w():
    """|tide| <= T1 and T1 <= 2w/343 (the arithmetic of D3) give |tide| <= 2w/343. T1 = B_k alpha
    beta r^2 K is the Taylor-remainder tide bound (hand proof, .md section 3.1): it enters as the
    `given` on T1."""
    _T1 = unknown("T1 equals B_k alpha beta r^2 over R minus rho r ^3")
    inputs = D3_the_far_tide_constant()
    with given(
        _tide <= _T1,
        _tide >= -_T1,
        _T1 <= 2 * _w / 343,
        example=[_tide == 0, _T1 == 0, _w == 1],
    ):
        return inputs and show(_tide <= 2 * _w / 343) and show(_tide >= -2 * _w / 343)


@theorem
def S2_the_push_is_at_most_32_over_343_of_w():
    """motion <= w/2 + P and P <= 32w/343 (the arithmetic of D4) give motion <= w/2 + 32w/343.
    P = f R |a_tide|/2 is the outer-acceleration push; P <= 32w/343 is the mean-value-inequality
    bound on it (hand, .md 3.2)."""
    _P = unknown("P equals f R |a_tide| over 2")
    inputs = D4_the_far_push_constant()
    with given(
        _motion <= _w / 2 + _P,
        _P <= 32 * _w / 343,
        example=[_motion == 0, _w == 1, _P == 0],
    ):
        return inputs and show(_motion <= _w / 2 + 32 * _w / 343)


@theorem
def S3_the_sharp_lower_bound_275_over_686():
    """u = w - motion + tide, motion <= w/2 + 32w/343 and tide >= -2w/343 give u >= 275w/686."""
    inputs = S1_the_tide_is_at_most_2_over_343_of_w() and S2_the_push_is_at_most_32_over_343_of_w()
    with given(
        _u == _w - _motion + _tide,
        _motion <= _w / 2 + 32 * _w / 343,
        _tide >= -2 * _w / 343,
        _w > 0,
        example=[_motion == 0, _tide == 0, _u == 1, _w == 1],
    ):
        return inputs and show(_u >= 275 * _w / 686)


@theorem
def S4_the_sharp_upper_bound_345_over_343():
    """u = w - motion + tide, motion >= 0 and tide <= 2w/343 give u <= (1 + 2/343) w = 345w/343."""
    with given(
        _u == _w - _motion + _tide,
        _motion >= 0,
        _tide <= 2 * _w / 343,
        _w > 0,
        example=[_motion == 0, _tide == 0, _u == 1, _w == 1],
    ):
        return show(_u <= 345 * _w / 343)


@theorem
def S5_the_sharp_constants():
    """1/2 - 32/343 - 2/343 = 275/686 and 1 + 2/343 = 345/343 (the far-turn far constants)."""
    return (
        Q(1, 2) - Q(32, 343) - Q(2, 343) == Q(275, 686)
        and 1 + Q(2, 343) == Q(345, 343)
        and Q(275, 686) > 0
        and Q(345, 343) > 1
    )


# =====================================================================================================
# Part 1 (indexing). From the pointwise sandwich on B_k to the index-free B_min / B_max form.
# =====================================================================================================
@theorem
def I1_any_pointwise_sandwich_gives_the_indexed_form():
    """c B_k <= uR <= C B_k with c, C > 0 and B_min <= B_k <= B_max give c B_min <= uR <= C B_max.
    This is the whole indexing step: it holds for any positive pair (c, C), so it covers the
    elementary (104/441, 8/7) and the sharp (275/686, 345/343) alike, uniformly over pair changes."""
    c = unknown("c", above=0)
    C = unknown("C", above=0)
    uR = unknown("uR", above=0)
    Bmin = unknown("B_min", above=0)
    Bmax = unknown("B_max", above=0)
    with given(
        c > 0,
        C > 0,
        Bmin > 0,
        Bmax > 0,
        Bmin <= _Bk,
        _Bk <= Bmax,
        uR >= c * _Bk,
        uR <= C * _Bk,
        example=[uR == 1, c == 1, C == 1, Bmin == 1, _Bk == 1, Bmax == 1],
    ):
        return show(uR >= c * Bmin) and show(uR <= C * Bmax)


@theorem
def I2_the_indexed_sharp_sandwich():
    """275/686 B_min <= u R <= 345/343 B_max at every far turn, from the sharp pointwise sandwich
    and B_min <= B_k <= B_max. This is r38's stated form."""
    uR = unknown("uR equals u R", above=0)
    Bmin = unknown("B_min", above=0)
    Bmax = unknown("B_max", above=0)
    with given(
        Bmin > 0,
        Bmax > 0,
        Bmin <= _Bk,
        _Bk <= Bmax,
        uR >= 275 * _Bk / 686,
        uR <= 345 * _Bk / 343,
        example=[uR == 1, Bmin == 1, _Bk == 1, Bmax == 1],
    ):
        return show(uR >= 275 * Bmin / 686) and show(uR <= 345 * Bmax / 343)


@theorem
def I3_the_indexed_elementary_sandwich():
    """104/441 B_min <= u R <= 8/7 B_max at every far turn, from the elementary pointwise sandwich
    (no calculus) and B_min <= B_k <= B_max. A self-contained instance of r38."""
    uR = unknown("uR equals u R", above=0)
    Bmin = unknown("B_min", above=0)
    Bmax = unknown("B_max", above=0)
    with given(
        Bmin > 0,
        Bmax > 0,
        Bmin <= _Bk,
        _Bk <= Bmax,
        uR >= 104 * _Bk / 441,
        uR <= 8 * _Bk / 7,
        example=[uR == 1, Bmin == 1, _Bk == 1, Bmax == 1],
    ):
        return show(uR >= 104 * Bmin / 441) and show(uR <= 8 * Bmax / 7)


@theorem
def I4a_a_common_margin_bounds_every_far_radius():
    """u >= e > 0 and u R <= (345/343) B_max give R <= (345/343) B_max / e. Direction (i), first half."""
    e, R, Bmax = (unknown(n) for n in ("e", "R", "B_max"))
    with given(
        e > 0,
        Bmax > 0,
        R >= 0,
        _u >= e,
        _u * R <= 345 * Bmax / 343,
        example=[_u == 1, e == 1, R == 1, Bmax == 1],
    ):
        return show(R * e <= 345 * Bmax / 343, using=[R * _u >= R * e])


@theorem
def I4b_a_radius_bound_gives_a_common_margin():
    """R <= Sig and u R >= (275/686) B_min give u >= (275/686) B_min / Sig. Direction (i), second half."""
    R, Sig, Bmin = (unknown(n) for n in ("R", "Sig", "B_min"))
    with given(
        Sig > 0,
        Bmin > 0,
        R > 0,
        R <= Sig,
        _u >= 0,
        _u * R >= 275 * Bmin / 686,
        example=[_u == 1, R == 1, Sig == 1, Bmin == 1],
    ):
        return show(_u * Sig >= 275 * Bmin / 686, using=[_u * Sig >= _u * R])


@theorem
def I4c_a_small_common_margin_forces_a_large_radius():
    """0 <= u <= e and u R >= (275/686) B_min give R >= (275/686) B_min / e. Direction (ii)."""
    e, R, Bmin = (unknown(n) for n in ("e", "R", "B_min"))
    with given(
        e > 0,
        Bmin > 0,
        R > 0,
        _u >= 0,
        _u <= e,
        _u * R >= 275 * Bmin / 686,
        example=[_u == 1, e == 1, R == 1, Bmin == 1],
    ):
        return show(R * e >= 275 * Bmin / 686, using=[R * _u <= R * e])


@theorem
def I4d_a_large_radius_forces_a_small_common_margin():
    """R >= Sig and u R <= (345/343) B_max give u <= (345/343) B_max / Sig. Direction (ii), converse."""
    R, Sig, Bmax = (unknown(n) for n in ("R", "Sig", "B_max"))
    with given(
        Sig > 0,
        Bmax > 0,
        R > 0,
        _u >= 0,
        R >= Sig,
        _u * R <= 345 * Bmax / 343,
        example=[_u == 1, R == 1, Sig == 1, Bmax == 1],
    ):
        return show(_u * Sig <= 345 * Bmax / 343, using=[_u * Sig <= _u * R])


@theorem
def I5a_the_empty_turn_sequence_satisfies_the_sandwich():
    """The empty tuple of turns: every value lies in [c B_min, C B_max] vacuously; sup R = 0."""
    Bmin = unknown("B_min", above=0)
    Bmax = unknown("B_max", above=0)
    turns = ()
    vacuum = all(275 * Bmin / 686 <= x <= 345 * Bmax / 343 for x in turns)
    return vacuum and 0 <= Bmax


@theorem
def I5b_a_finite_turn_sequence_has_a_finite_sup():
    """A finite set of turns has sup R = max R, a finite number. Two turns suffice; induction adds
    the rest."""
    r1 = unknown("R_1", above=0)
    r2 = unknown("R_2", above=0)
    M = unknown("M equals max R_1 comma R_2", above=0)
    with given(r1 <= M, r2 <= M, example=[r1 == 1, r2 == 1, M == 1]):
        return show(max(r1, r2) <= M)


# =====================================================================================================
# Part 2. K3's two directions and the switch end-state. G = 1, E = -W < 0.
# =====================================================================================================
@theorem
def K1_S1_is_eight_b0():
    """K3's section S1 = 8 P/e with P = Sigma and e = W is S1 = 8 b0, b0 = Sigma/W."""
    W, Sig, b0 = (unknown(n) for n in ("W", "Sigma", "b0"))
    with given(W > 0, Sig > 0, b0 * W == Sig, example=[W == 1, Sig == 1, b0 == 1]):
        return show(8 * Sig / W == 8 * b0)


@theorem
def K2_the_smallest_gap_is_at_most_b0():
    """K >= 0 and E = -W give U >= W; U <= Sigma/g for the smallest gap g; so g <= Sigma/W = b0."""
    g, U, Sig, W, b0 = (unknown(n) for n in ("g", "U", "Sigma", "W", "b0"))
    with given(
        g > 0,
        W > 0,
        Sig > 0,
        U >= W,
        U * g <= Sig,
        b0 * W == Sig,
        example=[g == 1, U == 1, Sig == 1, W == 1, b0 == 1],
    ):
        return show(g <= b0)


@theorem
def K3a_a_tie_of_the_two_smallest_gaps_bounds_the_largest_gap():
    """If two gaps both equal the smallest g, the largest gap D obeys D <= 2 g (the other two sides
    are both g, and the largest side is at most their sum). With g <= b0 this gives D <= 2 b0.
    First half of the no-switch contradiction."""
    D, g, b0 = (unknown(n) for n in ("D", "g", "b0"))
    with given(g > 0, b0 > 0, D <= 2 * g, g <= b0, example=[D == 1, g == 1, b0 == 1]):
        return show(D <= 2 * b0)


@theorem
def K3b_beyond_S1_the_largest_gap_exceeds_twice_b0():
    """R > 8 b0 and R <= D (the far radius is at most the largest gap) give D > 2 b0. Second half of
    the no-switch contradiction: it cannot coexist with D <= 2 b0."""
    D, R, b0 = (unknown(n) for n in ("D", "R", "b0"))
    with given(b0 > 0, R > 8 * b0, R <= D, example=[D == 10, R == 9, b0 == 1]):
        return show(D > 2 * b0)


@theorem
def K4_the_sharp_turn_constant_is_104_over_441():
    """8/9 - 32/49 = 104/441 > 0, the far-turn lower constant of the elementary route (and K3 A)."""
    return Q(8, 9) - Q(32, 49) == Q(104, 441) and Q(104, 441) > 0


@theorem
def K5_direction_A_a_diameter_bound_gives_a_common_margin():
    """At a far turn u >= 104 B_k/(441 R) (the elementary sandwich), R <= D and B_k >= B_min give
    u >= 104 B_min/(441 D). With D <= D_max this is the common margin u* > 0."""
    D, Bmin = (unknown(n) for n in ("D", "B_min"))
    with given(
        _R > 0,
        D > 0,
        _R <= D,
        _Bk > 0,
        Bmin > 0,
        Bmin <= _Bk,
        _u >= 0,
        _u * 441 * _R >= 104 * _Bk,
        example=[_u == 1, _R == 1, D == 2, _Bk == 1, Bmin == 1],
    ):
        return show(_u >= 104 * Bmin / (441 * D))


@theorem
def K6_direction_B_a_common_margin_bounds_every_far_radius():
    """At a far turn u <= B_k/(R - r) (K3 F5), u >= u*, B_k <= B_max and r <= b0 give
    R <= b0 + B_max/u*. The per-turn radius bound of K3 direction B."""
    us, Bmax, b0 = (unknown(n) for n in ("u times", "B_max", "b0"))
    with given(
        us > 0,
        _R > _r,
        _r >= 0,
        b0 > 0,
        _r <= b0,
        _u >= us,
        _u * (_R - _r) <= _Bk,
        _Bk <= Bmax,
        example=[_u == 1, us == 1, _R == 2, _r == 1, _Bk == 1, Bmax == 1, b0 == 2],
    ):
        return show(_R <= b0 + Bmax / us)


@theorem
def K7_a_radius_bound_gives_a_diameter_bound():
    """The largest gap D <= R + g (Jacobi bound), g <= b0 and R <= S give D <= S + b0. This turns
    direction B's bound on R into K3's diameter bound."""
    D, g, S, b0 = (unknown(n) for n in ("D", "g", "S", "b0"))
    with given(
        g > 0,
        b0 > 0,
        D <= _R + g,
        g <= b0,
        _R <= S,
        example=[D == 2, _R == 1, g == 1, S == 1, b0 == 1],
    ):
        return show(D <= S + b0)
