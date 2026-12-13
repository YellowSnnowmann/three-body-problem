"""The seventh pole on U_b, round 2, second attempt (G6b-apsidal).

Joins by reading (no program here checks them; the markdown beside this file says more):
  J1  The budget and rules V1 to V4 of the order-seven leaf (r2-g6b-order-seven-row), which
      reproduce the tables of note 129 sec 4 and sec 7. V4 is that leaf's open gap G3.
  J2  Note 129 sec 3: the mean quadrupole, the f B brackets and the primitives keep the ideal I
      of functions that vanish at zero inner eccentricity; a row whose initial component lies
      in I (or in I plus p times an integral term) gives zero at a = 0. Quoted, not re-derived.
  J3  The angular rule (V5, new here, by hand): at zero eccentricity in ANY plane the inner
      position is a circle, so a degree-L form in q has only frequencies of the parity of L;
      and for (p-1)/2 < l < p, P_l = +-P_(p-1-l) mod p (note 127, quoted in 129 sec 3), so a
      pair of tides with L = p has angular degree < p mod p (L = p+1 dies by parity; L = p+2
      is NOT covered, since the pair (p, 2) has no multipole in the drop range). The congruences are
      checked below for p <= 23 only: that is evidence, not a proof for every p.
  J4  The chart of note 187: Y(u) = (1-u^2) N + 2u P, R = 1+u^2, Y3 = n(1-u^2) + 2lu, weights
      A = (N1 - i N2)/2, C = (N1 + i N2)/2 on the two signs of time (h77 join 3).
  J5  The single tide with L = p+4: P_(p+4) = X^p P_4(X) mod p (Lucas, checked below for small
      p, proved by hand in the markdown), the mean of P_4 over the inner circle is
      P_4(0) P_4(Y3/R) (addition theorem, by hand), so its row is a fixed nonzero scalar times
      [9 R^4 - 90 Y3^2 R^2 + 105 Y3^4] / (64 R^9), in the way (4) of note 129 gives the
      order-six row. That this row enters the order N+4 equations in the way (4) enters order
      N is a hand reading of note 129 sec 4 and 5, not a computation.
This file checks polynomial identities, real inequalities and finite enumerations.
"""

from math import comb

from chemlean import *

# ---- 1. the order-seven row is empty at a = 0 ---------------------------------------------


def rows(delta, cost_a=5, amax=0):
    """All (r,b,a,L-p,k,loss,x,d,e) with budget exactly delta (same as the order-seven leaf)."""
    out = []
    for r in range(1, delta // 2 + 1):
        for b in range(0, delta + 1):
            for a in range(0, amax + 1):
                for m in range(0, delta + 1):
                    for loss in (0, 1):
                        for x in range(0, 4):
                            for d in range(0, r + b):
                                for e in range(0, delta + 1, 2):
                                    if b == 0 and e > 0:
                                        continue
                                    cost = (
                                        2 * m + 2 * r + b + 3 * loss + 3 * x + d + e
                                        + (cost_a - 2) * a
                                    )
                                    if cost != delta:
                                        continue
                                    lp = m - b - a
                                    for k in range(max(0, b + a - m), b + a + 1):
                                        if k == 0 and lp % 2:
                                            continue
                                        out.append((r, b, a, lp, k, loss, x, d, e))
    return out


def alive(row):
    """V1 to V4 of the order-seven leaf (J1)."""
    r, b, a, lp, k, loss, x, d, e = row
    if a == 0 and lp < 0:
        return False
    if r == 2 and lp == 0 and k == 0:
        return False
    if r == 1 and lp <= 0 and loss == 0:
        return False
    if d > 0 and b == 0 and x == 0:
        return False
    return True


def alive5(row):
    """V1 to V4 and the new V5 (J3): parity, and the Legendre drop for two tides."""
    r, b, a, lp, k, loss, x, d, e = row
    if not alive(row):
        return False
    if a == 0 and lp % 2 == 1:
        return False  # V5a: odd L - p, frequency p absent on the whole zero-eccentricity set
    if a == 0 and loss == 0 and r == 2 and lp <= 1:
        return False  # V5b: two tides, L - p in {0, 1}, angular degree < p modulo p (lp = 2 is NOT covered: tides (p, 2) keep degree p+2)
    return True


def survivors(delta, rule, cost_a=5, amax=0):
    return sorted(set(r for r in rows(delta, cost_a, amax) if rule(r)))


# Same tables as the order-seven leaf with V1 to V4 (consistency with J1).
assert survivors(5, alive) == [(1, 0, 0, 0, 0, 1, 0, 0, 0)]
assert survivors(6, alive) == [(1, 0, 0, 2, 0, 0, 0, 0, 0), (3, 0, 0, 0, 0, 0, 0, 0, 0)]
assert survivors(7, alive) == [(1, 1, 0, 1, 1, 0, 0, 0, 0), (2, 1, 0, 0, 1, 0, 0, 0, 0)]
# V5 removes nothing at orders five and six, so the tables of note 129 are unchanged.
assert survivors(5, alive5) == survivors(5, alive)
assert survivors(6, alive5) == survivors(6, alive)


@theorem
def outer_bracket_rule_v4():
    """V4 of the order-seven leaf. Needed to remove the row r=3, L=p, d=1 at order seven."""
    return sorry(
        "rule V4 (gap G3 of r2-g6b-order-seven-row): an outer bracket between two tide terms "
        "needs a mean tide or an extra bracket; with b = 0 and x = 0 the static tides have no "
        "outer bracket. Reading of note 129 sec 2, not checked."
    )


@theorem
def order_seven_row_is_empty_at_a_zero():
    """With V1 to V5, no row survives at Delta = 7, a = 0. R7a dies by parity (L = p+1),
    R7b by the Legendre drop (two tides, L = p). So every pole coefficient of the a = 0
    order-seven row, Q7(+i) and Q7(-i) included, is zero at every point, U_b or not."""
    return outer_bracket_rule_v4() and show(survivors(7, alive5) == [])


@theorem
def r7a_dies_by_parity_and_r7b_by_the_drop():
    """The two rows of the order-seven leaf are exactly the two V5 removes."""
    r7a, r7b = (1, 1, 0, 1, 1, 0, 0, 0, 0), (2, 1, 0, 0, 1, 0, 0, 0, 0)
    return (
        show(alive(r7a) and not alive5(r7a))
        and show(r7a[3] % 2 == 1)
        and show(alive(r7b) and not alive5(r7b))
        and show(r7b[0] == 2 and r7b[3] == 0)
    )


# The only a > 0 row at Delta = 7 with Taylor cost 5 is note 129 sec 7's row two (E/G_sigma).
assert [r for r in survivors(7, alive5, 5, 2) if r[2] > 0] == [(2, 0, 1, -1, 1, 0, 0, 0, 0)]

# ---- 2. the congruences behind V5 and behind the order-ten row (finite checks) -------------


def legendre_mod(n, p):
    """P_n modulo p, as {degree: coefficient}, from 2^n P_n = sum (-1)^k C(n,k) C(2n-2k,n) x^(n-2k)."""
    inv = pow(2, -n, p)
    out = {}
    for k in range(n // 2 + 1):
        v = ((-1) ** k * comb(n, k) * comb(2 * n - 2 * k, n) * inv) % p
        if v:
            out[n - 2 * k] = v
    return out


SMALL_PRIMES = (7, 11, 13, 17, 19, 23)


@theorem
def lucas_congruence_for_legendre_small_primes():
    """P_(p+m) = X^p P_m modulo p for 0 <= m < p, every p <= 23 (finite check, evidence)."""
    return show(
        all(
            legendre_mod(p + m, p) == {d + p: v for d, v in legendre_mod(m, p).items()}
            for p in SMALL_PRIMES
            for m in range(p)
        )
    )


@theorem
def legendre_drop_small_primes():
    """P_l = +-P_(p-1-l) modulo p for (p-1)/2 < l < p, every p <= 23 (finite check, evidence)."""

    def same_up_to_sign(f, g, p):
        return f == g or f == {d: (-v) % p for d, v in g.items()}

    return show(
        all(
            same_up_to_sign(legendre_mod(l, p), legendre_mod(p - 1 - l, p), p)
            for p in SMALL_PRIMES
            for l in range((p + 1) // 2, p)
        )
    )


@theorem
def mass_moment_reductions_are_fixed():
    """With Fermat (x^p = x mod p): M_(p+1) -> alpha gamma^2 + gamma alpha^2 = alpha gamma,
    M_(p+4) -> -alpha gamma^5 + gamma alpha^5 = alpha gamma (alpha^2-gamma^2)(alpha^2+gamma^2)."""
    al, ga = unknown("alpha"), unknown("gamma")
    with given(al + ga == 1, example=[al == exact("1/3"), ga == exact("2/3")]):
        return show(al * ga**2 + ga * al**2 == al * ga) and show(
            -al * ga**5 + ga * al**5 == al * ga * (al**2 - ga**2) * (al**2 + ga**2)
        )


@theorem
def mean_of_p4_over_the_circle():
    """P_4(0) P_4(c) = (105 c^4 - 90 c^2 + 9)/64, the numerator used for the order-ten row."""
    c = unknown("c")
    p4 = (35 * c**4 - 30 * c**2 + 3) / 8
    return show(exact("3/8") * p4 == (105 * c**4 - 90 * c**2 + 9) / 64)


# ---- 3. the quantitative version as asked is false ----------------------------------------


@theorem
def a_point_of_u_b_with_nl_equal_nine_over_twenty_five():
    """n = l = 3/5, N = (4/5, 0, 3/5), P = (-9/20, P2, 3/5) with P2^2 = 175/400: N, P are
    orthonormal, |nl| = 9/25, and P+ = P- = 0. So with Q7 = 0 (sec 1) the maximum of
    |P+|,|P-|,|Q7+|,|Q7-| is 0 there: no mu' > 0 exists for any mu <= 9/25."""
    n = l = exact("3/5")
    N1, N2, P1, P2sq = exact("4/5"), 0, exact("-9/20"), exact("175/400")
    x, y = n**2 - l**2, 2 * n * l
    return (
        show(N1**2 + N2**2 + n**2 == 1)
        and show(P1**2 + P2sq + l**2 == 1)
        and show(N1 * P1 + n * l == 0)
        and show(x * N1 + y * N2 == 0)
        and show(x * N1 - y * N2 == 0)
        and show(n * l == exact("9/25"))
    )


# ---- 4. the order-ten single tide: its pole pair, and nonvanishing on U_b -----------------


@theorem
def top_pole_pair_real_form():
    """With w = n + i l: A w^4 + C conj(w)^4 = N1 Re w^4 + N2 Im w^4, and the other sign
    A conj(w)^4 + C w^4 = N1 Re w^4 - N2 Im w^4. Complex numbers are written as real pairs
    (re, im) with (a,b)(c,d) = (ac - bd, ad + bc)."""
    N1, N2, n, l = (unknown(s) for s in ("N1", "N2", "n", "l"))

    def mul(z1, z2):
        return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])

    def add(z1, z2):
        return (z1[0] + z2[0], z1[1] + z2[1])

    def fourth(z):
        z2 = mul(z, z)
        return mul(z2, z2)

    A, C = (N1 / 2, -N2 / 2), (N1 / 2, N2 / 2)
    w, wb = (n, l), (n, -l)
    re4 = n**4 - 6 * n**2 * l**2 + l**4
    im4 = 4 * n**3 * l - 4 * n * l**3
    plus = add(mul(A, fourth(w)), mul(C, fourth(wb)))
    minus = add(mul(A, fourth(wb)), mul(C, fourth(w)))
    return (
        show(fourth(w)[0] == re4)
        and show(fourth(w)[1] == im4)
        and show(plus[0] == N1 * re4 + N2 * im4)
        and show(plus[1] == 0)
        and show(minus[0] == N1 * re4 - N2 * im4)
        and show(minus[1] == 0)
    )


@theorem
def order_ten_function_on_u_b_is_a_ninth_pole():
    """On U_b (n^2 = l^2, A = C = N1/2) the numerator of A F(u) + C F(-u),
    F = [9 R^4 - 90 Y3^2 R^2 + 105 Y3^4]/(64 R^9), is N1 [(9 - 90 n^2 + 105 n^4) R^4
    + 1680 n^4 (R-1)(R-2)^2], a polynomial in R whose value at R = 0 is -6720 N1 n^4."""
    n, l, u, N1, R = (unknown(s) for s in ("n", "l", "u", "N1", "R"))

    def num(v):
        y3 = n * (1 - v**2) + 2 * l * v
        rr = 1 + v**2
        return 9 * rr**4 - 90 * y3**2 * rr**2 + 105 * y3**4

    rr = 1 + u**2
    target = N1 * ((9 - 90 * n**2 + 105 * n**4) * rr**4 + 1680 * n**4 * (rr - 1) * (rr - 2) ** 2)
    with given(n**2 == l**2, example=[n == 1, l == -1, u == 2, N1 == 3, R == 0]):
        first = show(N1 / 2 * (num(u) + num(-u)) == target)
    at_zero = N1 * ((9 - 90 * n**2 + 105 * n**4) * R**4 + 1680 * n**4 * (R - 1) * (R - 2) ** 2)
    with given(R == 0, example=[R == 0, n == 1, N1 == 1]):
        second = show(at_zero == -6720 * N1 * n**4)
    return first and second


@theorem
def order_ten_pole_pair_on_u_b():
    """At n^2 = l^2, N2 = 0: Q10+ = Q10- = N1 Re w^4 = -4 n^4 N1, nonzero when n N1 != 0."""
    n, l, N1 = unknown("n"), unknown("l"), unknown("N1")
    re4 = n**4 - 6 * n**2 * l**2 + l**4
    with given(n**2 == l**2, example=[n == 1, l == 1, N1 == 1]):
        return show(N1 * re4 == -4 * n**4 * N1)


# The quantitative bound, in four steps.  x = n^2 - l^2, y = 2nl, t = mu, eps = t^2/2.
# Hypotheses on {|nl| >= mu}: y^2 >= 4 t^2, N1^2 + N2^2 = 1 - n^2 >= t^2 (as n^2 <= 1 - t^2).


@theorem
def n_squared_is_at_most_one_minus_mu_squared():
    """n^2 + l^2 <= 1, n^2 l^2 >= t^2, n^2 <= 1  give  n^2 <= 1 - t^2."""
    a, b, t = unknown("n2"), unknown("l2"), unknown("t", above=0)
    with given(a + b <= 1, a * b >= t**2, a >= 0, b >= 0, a <= 1):
        return show(a <= 1 - t**2)


@theorem
def step_one_n2_is_small():
    """(y N2)^2 < t^4/4 and y^2 >= 4 t^2 give N2^2 < t^2/16."""
    y2, s2, t = unknown("y2"), unknown("N2sq"), unknown("t", above=0)
    with given(y2 * s2 < t**4 / 4, y2 >= 4 * t**2, s2 >= 0):
        return show(s2 < t**2 / 16)


@theorem
def step_two_x_is_small():
    """(x N1)^2 < t^4/4 and N1^2 > 15 t^2/16 give x^2 < 4 t^2/15 < t^2."""
    x2, c2, t = unknown("x2"), unknown("N1sq"), unknown("t", above=0)
    with given(x2 * c2 < t**4 / 4, c2 > 15 * t**2 / 16, x2 >= 0):
        return show(x2 < t**2)


@theorem
def step_three_order_ten_pole_is_large():
    """x^2 < t^2, y^2 >= 4 t^2, N1^2 >= t^2/4 give ((y^2 - x^2) N1)^2 >= 9 t^6/4, so
    |Q10+-| >= |(x^2 - y^2) N1| - |2 x y N2| ... and in fact max(|Q10+|,|Q10-|) =
    |(x^2-y^2) N1| + |2xy N2| >= 3 t^3/2."""
    x2, y2, c2, t = unknown("x2"), unknown("y2"), unknown("N1sq"), unknown("t", above=0)
    with given(x2 < t**2, y2 >= 4 * t**2, c2 >= t**2 / 4, x2 >= 0):
        gap = y2 - x2
        return show(gap > 3 * t**2) and show(gap**2 * c2 >= 9 * t**6 / 4, using=[gap - 3 * t**2])


@theorem
def max_of_the_two_signs():
    """max(|a+b|,|a-b|) >= |a|: (a+b)^2 + (a-b)^2 = 2a^2 + 2b^2 >= 2 a^2."""
    a, b = unknown("a"), unknown("b")
    return show((a + b) ** 2 + (a - b) ** 2 >= 2 * a**2)


# ---- 5. what is not shown ------------------------------------------------------------------


@theorem
def order_ten_row_is_not_cancelled_on_u_b():
    """The step that would make the order-ten pole an obstruction on exact U_b."""
    return sorry(
        "on an arc inside n^2 = l^2, N2 = 0: (i) the fixed rows at Delta = 9 (r=1, L=p+2, b=1, "
        "k=0 or 1: the order-six tide with one mean-quadrupole bracket) and at Delta = 10 "
        "(the same with d = 1) are computed, and either give an obstruction themselves or have "
        "pole order at most 8 at u = +-i; (ii) every row with an unknown scalar at Delta <= 10 "
        "(r=4 at 8; r=3 rows at 9 and 10; r=5 at 10; a > 0 rows) has pole order at most 8 "
        "there; (iii) the arc variations of the lower rows (gap G2 of the order-seven leaf) "
        "add no pole of order 9; (iv) the L = p+4 tide enters the order N+4 equations as (4) "
        "of note 129 enters order N (J5)."
    )


# Prints:
#
#     order seven, a = 0, after V5: []
#     order eight, a = 0, after V5: 5 rows
#     order nine, a = 0, after V5: 10 rows
#     order ten, a = 0, after V5: 11 rows
#
@main
def report():
    print("order seven, a = 0, after V5:", survivors(7, alive5))
    print("order eight, a = 0, after V5:", len(survivors(8, alive5)), "rows")
    print("order nine, a = 0, after V5:", len(survivors(9, alive5)), "rows")
    print("order ten, a = 0, after V5:", len(survivors(10, alive5)), "rows")
