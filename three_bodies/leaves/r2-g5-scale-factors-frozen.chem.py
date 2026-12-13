"""Lemma r2-g5-scale-factors-frozen: the scale factors of (3) cost nothing at order p^4.

What this file checks, exactly:
  1. mean(x y) = mean(x^2 y) = mean(x y^2) = 0, so the frozen mean of W x y is zero for all X, Y1;
  2. P = y^2/2 - X x^3/3 + Y1 y^3/3 is a periodic primitive of W x y, and mean(P' P) = 0;
  3. the means of F and G vanish, so the primitives of F, G are periodic and the
     integration by parts of ((4)) has no boundary term (x = 1, y = 0 at both ends);
  4. the value -2 mean(x y W O0 + x^3 F/3 - y^3 G/3) = 5 X Y1 / 16;
  5. the exact identity  C = (|s|^2 - 1)/(2 rho H) + |s| c  from L = s + rho h;
  6. the order table: every first order Taylor term of S~ is p^4, every second order
     term is p^6 or smaller, given the sizes of the displacements.

Joins made by reading, checked by no program here (also listed in the .md):
  H1  the estimates (A1) to (A6) of the .md on the flow of the slow vector (inputs R1, R2
      of h23-torque-integration-by-parts, from leaves H21, H22);
  H2  the Taylor remainder and the integral estimates of section 4 of the .md (hand proof);
  H3  that the integrand of (3) is S(zeta) exactly, as a function of zeta, up to the H24 terms.
No outside source is used. Run --sorries to see the unshown steps.
"""

from fractions import Fraction as Rat
from math import comb

from chemlean import *

# A polynomial is a dict {monomial: coefficient}; a monomial is a sorted tuple of (name, exponent).


def _clean(d):
    return {m: c for m, c in d.items() if c}


def const(c):
    return _clean({(): Rat(c)})


def var(name, e=1):
    return {((name, e),): Rat(1)}


def _mono_mul(a, b):
    out = dict(a)
    for n, e in b:
        out[n] = out.get(n, 0) + e
    return tuple(sorted((n, e) for n, e in out.items() if e))


def add(*ps):
    out = {}
    for p in ps:
        for m, c in p.items():
            out[m] = out.get(m, Rat(0)) + c
    return _clean(out)


def sub(p, q):
    return add(p, {m: -c for m, c in q.items()})


def sc(p, s):
    return _clean({m: Rat(s) * c for m, c in p.items()})


def mul(*ps):
    out = const(1)
    for q in ps:
        res = {}
        for a, c in out.items():
            for b, d in q.items():
                m = _mono_mul(a, b)
                res[m] = res.get(m, Rat(0)) + c * d
        out = _clean(res)
    return out


def pw(p, n):
    return mul(*([p] * n)) if n else const(1)


def on_circle(p):
    """Normal form modulo y^2 = 1 - x^2."""
    out = {}
    stack = list(p.items())
    while stack:
        m, c = stack.pop()
        d = dict(m)
        e = d.get("y", 0)
        if e >= 2:
            d["y"] = e - 2
            base = tuple(sorted((v, k) for v, k in d.items() if k))
            stack.append((base, c))
            stack.append((_mono_mul(base, (("x", 2),)), -c))
        else:
            out[m] = out.get(m, Rat(0)) + c
    return _clean(out)


def same(p, q):
    return on_circle(sub(p, q)) == {}


def mean(p):
    """Exact circle mean over theta, x = cos, y = sin; X, Y are parameters."""
    out = {}
    for m, c in p.items():
        d = dict(m)
        i, j = d.pop("x", 0), d.pop("y", 0)
        if i % 2 or j % 2:
            continue
        s, r = i // 2, j // 2
        mom = Rat(comb(2 * s, s) * comb(2 * r, r), 4 ** (s + r) * comb(s + r, s))
        key = tuple(sorted(d.items()))
        out[key] = out.get(key, Rat(0)) + c * mom
    return _clean(out)


def dth(p):
    """d/dtheta with x = cos theta, y = sin theta (X, Y frozen)."""
    out = {}
    for m, c in p.items():
        d = dict(m)
        for v, w, s in (("x", "y", -1), ("y", "x", 1)):
            e = d.get(v, 0)
            if e:
                out = add(out, {_mono_mul(m, ((v, -1), (w, 1))): s * e * c})
    return out


x, y, X, Y = var("x"), var("y"), var("X"), var("Y")
ONE = const(1)
W = add(ONE, mul(X, x), mul(Y, y))
T1 = mul(sub(sc(pw(x, 2), 15), const(9)), x)
T2 = mul(sub(sc(pw(x, 2), 15), const(3)), y)
O0 = sc(mul(W, pw(x, 2)), Rat(-3, 4))
F = add(sc(add(mul(pw(W, 2), T2), sc(mul(W, x, y, add(X, x)), 6)), Rat(1, 4)), mul(O0, Y))
G = add(sc(add(sc(mul(pw(W, 2), T1), -1), sc(mul(W, x, y, add(Y, y)), 6)), Rat(1, 4)), sc(mul(O0, X), -1))
XY = mul(X, Y)
P = add(sc(pw(y, 2), Rat(1, 2)), sc(mul(X, pw(x, 3)), Rat(-1, 3)), sc(mul(Y, pw(y, 3)), Rat(1, 3)))


def at_theta(p, xv, yv):
    """Evaluate a polynomial at (x, y) = (xv, yv), numbers."""
    out = {}
    for m, c in p.items():
        d = dict(m)
        i, j = d.pop("x", 0), d.pop("y", 0)
        key = tuple(sorted(d.items()))
        out[key] = out.get(key, Rat(0)) + c * Rat(xv) ** i * Rat(yv) ** j
    return _clean(out)


@theorem
def the_frozen_torque_and_its_moments_have_zero_circle_mean():
    """mean(x y) = mean(x^2 y) = mean(x y^2) = 0, hence mean(W x y) = 0 for every X, Y1."""
    return (
        mean(mul(x, y)) == {}
        and mean(mul(pw(x, 2), y)) == {}
        and mean(mul(x, pw(y, 2))) == {}
        and mean(mul(W, x, y)) == {}
    )


@theorem
def P_is_a_periodic_primitive_and_its_product_with_its_slope_has_zero_mean():
    """P' = W x y; P is a trigonometric polynomial, so P(2 pi) = P(0); mean(P' P) = 0.

    mean(P' P) = [P^2/2] / (2 pi) = 0. The program checks P' = W x y and the mean directly,
    and that P is a polynomial in (x, y), hence 2 pi periodic: its value at (1, 0) is one value.
    """
    return same(dth(P), mul(W, x, y)) and mean(mul(W, x, y, P)) == {} and same(dth(pw(P, 2)), sc(mul(P, W, x, y), 2))


@theorem
def the_means_of_F_and_G_vanish_so_the_by_parts_has_no_boundary_term():
    """mean F = mean G = 0. Boundary: [-x^3 Fhat/3 + y^3 Ghat/3] from 0 to 2 pi = -Fhat(2 pi)/3 = 0."""
    return mean(F) == {} and mean(G) == {}


@theorem
def equation_four_by_parts_gives_five_X_Y_over_sixteen():
    """-2 mean(x y W O0 + x^3 F/3 - y^3 G/3) = 5 X Y / 16, the whole p^4 term (note 183 (4))."""
    inside = add(mul(x, y, W, O0), sc(mul(pw(x, 3), F), Rat(1, 3)), sc(mul(pw(y, 3), G), Rat(-1, 3)))
    return mean(sc(inside, -2)) == sc(XY, Rat(5, 16))


@theorem
def the_P_part_of_the_scale_factors_adds_nothing_to_the_value():
    """Adding kappa * W x y * P (the scale factor variation, any kappa) leaves 5 X Y / 16."""
    base = add(mul(x, y, W, O0), sc(mul(pw(x, 3), F), Rat(1, 3)), sc(mul(pw(y, 3), G), Rat(-1, 3)))
    return all(
        mean(sc(add(base, sc(mul(W, x, y, P), kk)), -2)) == sc(XY, Rat(5, 16)) for kk in (1, Rat(-9, 2), Rat(7, 5), 100)
    )


@theorem
def the_spin_constants_identity_C_equals_s_term_plus_s_c():
    """From L = s + rho h: |L|^2 = s^2 + 2 rho s H c + rho^2 H^2 and 2 rho H C = |L|^2 - 1 - rho^2 H^2.

    So C = (s^2 - 1)/(2 rho H) + s c. Hence with s' = O(p^7) per circuit, dc = dC/s + O(p^7).
    Here s stands for |s|.
    """
    s, H, c, rho = (unknown(t) for t in ("s", "H", "c", "rho"))
    with given(H > 0), given(rho > 0):
        L2 = s**2 + 2 * rho * s * H * c + rho**2 * H**2
        C = (L2 - 1 - rho**2 * H**2) / (2 * rho * H)
        return show(C == (s**2 - 1) / (2 * rho * H) + s * c)


# ------------------------------------------------------------ order table of the Taylor step
# Sizes are exponents of p. S~ = a^2 K^(3/2) p^-3 e^(-3h) (1 + C e^(-h)/rho)(1 - c^2), with
# e^(-h) = 1/H = O(p), c = O(p), C = O(p). Displacements over one circuit (hand join H1):
# Delta C = O(p^3), Delta h = O(p^4), Delta c = O(p^3).
DISP = {"C": 3, "h": 4, "c": 3}
# valuation (power of p) of the partial derivatives of S~:
D1 = {"C": 1, "h": 0, "c": 1}  # dS/dC ~ e^-h, dS/dh ~ S, dS/dc ~ -2c
D2 = {("C", "C"): 99, ("h", "h"): 0, ("c", "c"): 0, ("C", "h"): 1, ("C", "c"): 2, ("h", "c"): 1}
# 99 stands for identically zero: S~ is linear in C.


@theorem
def every_first_order_taylor_term_is_p4_and_every_second_order_term_is_p6_or_smaller():
    """val(dS/da) + val(Delta a) = 4 for each slow variable; second order terms are >= 6."""
    first = all(D1[k] + DISP[k] == 4 for k in DISP)
    second = all(v + DISP[a] + DISP[b] >= 6 for (a, b), v in D2.items())
    return show(first) and show(second)


@theorem
def the_omega_factor_is_one_plus_omega_up_to_p8():
    """1/(1 - w) = 1 + w + w^2/(1 - w), and w = O(p^4) gives w^2/(1-w) = O(p^8)."""
    w = unknown("w")
    with given(w < 1):
        return show(1 / (1 - w) == 1 + w + w**2 / (1 - w))


@theorem
def scale_factors_frozen():
    """int W x y S dtheta = 2 pi nu p^4 S0 M0 + O(p^5), M0 = mean(...) = -5 X Y1/32.

    Checked: the algebra (all theorems above). Not checked: the hand proof of the estimates.
    """
    return (
        the_frozen_torque_and_its_moments_have_zero_circle_mean()
        and P_is_a_periodic_primitive_and_its_product_with_its_slope_has_zero_mean()
        and the_means_of_F_and_G_vanish_so_the_by_parts_has_no_boundary_term()
        and equation_four_by_parts_gives_five_X_Y_over_sixteen()
        and the_P_part_of_the_scale_factors_adds_nothing_to_the_value()
        and the_spin_constants_identity_C_equals_s_term_plus_s_c()
        and every_first_order_taylor_term_is_p4_and_every_second_order_term_is_p6_or_smaller()
        and the_omega_factor_is_one_plus_omega_up_to_p8()
        and sorry(
            "H1: the flow estimates (A1) to (A6) of the .md on the compact band: X' = nu p^4 F + O(p^5), "
            "Y1' likewise, h' = (3 nu/2) p^4 W x y + O(p^6), C' = -2 a0 p^3 W x y (1 + O(p^2)), "
            "|s|' = O(p^7), Omega = nu p^4 O0 + O(p^5), S~0 = 1 + O(p^2); inputs R1, R2 from leaves H21, H22"
        )
        and sorry(
            "H2: the Taylor expansion with integral remainder and the integral estimates of section 4 "
            "of the .md (displacements, remainders, the decomposition of the integral); a hand proof"
        )
    )
