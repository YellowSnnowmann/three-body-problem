"""b4-x-integration-effective-node-computations: the scalar exact content of the seven
computation/textbook pieces of the non-H nodes, in one program.

Scope (x-integration residuals r33, r38, r40, r42, r43, r73, r74): the tidal Taylor
remainder (constants 2, 6, 24); the Cartesian validated segment floor, its width recurrence
unrolled for every number of steps, its step ceiling and its exit-time enclosure; the
exit-margin Lipschitz shell; the parabolic-asymptotics scalar chain (r1 joins J1-J4); the
later-crossing hypotheses (notes 132/178/182); the Sitnikov shift (o3); the note-39 Lam
constant (o4).

What this program now checks that the first version did not. The two r38 steps that were
`sorry`s are resolved. (i) The discrete Gronwall step is no longer a gap: the recurrence
`width(Z_{k+1}) <= r width(Z_k) + c` with `r = 1 + 2 L h` and `c = 2 C h^(p+1)` is unrolled
by the induction rule `repeats`, so the unroll is machine-checked for every number of
steps, not assumed; and the final arithmetic that turns the endpoint value into the bound
`e^(2 L T0) (delta + 2 C T0 h^p)` is machine-checked given the endpoint growth factor. (ii)
The interval Newton step is no longer a gap either: the root is given to exist by the node's
hypothesis (the first crossing T*), so nothing needs an intermediate-value theorem; the
enclosure (every root lies in the Newton image) and the contraction are the mean value
inequality and scalar algebra, both machine-checked here. The only non-polynomial inputs
that remain for r38 are the elementary calculus joins `1 + x <= e^x` and `(e^u - 1)/u <=
e^u` (proved by hand in the .md), and the source leaf's continuum joins (Picard, Lagrange,
analyticity).

This program checks ONLY the scalar algebra: the field-derivative norm polynomials and the
first-derivative constant 2 (via the Lagrange identity in space), the Taylor-remainder
constant reductions 3 = (1/2)*6 and 4 = (1/6)*24, the segment floor, the mass-fraction
facts, the tidal constant table at theta = 1/2, the width recurrence and its unroll, the
growth-factor arithmetic, the cost-bound arithmetic, the interval-Newton enclosure and
contraction, the exit-margin scalar shell, the parabolic-asymptotics scalar chain, and the
o3/o4 bookkeeping.

Two named sorries remain, both genuinely external: the Sitnikov shift theorem (o3) and the
explicit note-39 constant (o4). No float run is used; every number is exact.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# 1. Field derivatives of F(z) = z/|z|^3 and the constants 2, 6, 24.
# ---------------------------------------------------------------------------

n1, n2, n3, h1, h2, h3 = [unknown(s) for s in ("n1", "n2", "n3", "h1", "h2", "h3")]
c = unknown("c")
l1, l2 = unknown("l1"), unknown("l2")


@theorem
def lagrange_identity_in_space():
    """|n|^2 |h|^2 - (n.h)^2 = |n x h|^2, the three Pluecker squares. Used to bound (n.h)^2."""
    return show(
        (n1 * h2 - n2 * h1) ** 2 + (n1 * h3 - n3 * h1) ** 2 + (n2 * h3 - n3 * h2) ** 2
        == (n1 * n1 + n2 * n2 + n3 * n3) * (h1 * h1 + h2 * h2 + h3 * h3)
        - (n1 * h1 + n2 * h2 + n3 * h3) ** 2
    )


@theorem
def reflected_laplace_norm_identity():
    """DF h = (Id - 3 n n^T) h = h - 3 (n.h) n; its norm^2 is |h|^2 + 3 (n.h)^2 when |n| = 1."""
    with given(n1 * n1 + n2 * n2 + n3 * n3 == 1):
        cc = n1 * h1 + n2 * h2 + n3 * h3
        a1, a2, a3 = h1 - 3 * cc * n1, h2 - 3 * cc * n2, h3 - 3 * cc * n3
        return show(a1 * a1 + a2 * a2 + a3 * a3 == (h1 * h1 + h2 * h2 + h3 * h3) + 3 * cc**2)


@theorem
def first_derivative_norm_squared_is_at_most_four():
    """With |n| = 1: |DF(z) h|^2 = |h|^2 + 3 (n.h)^2 <= 4 |h|^2. So ||DF(z)|| = 2 / rho^3."""
    with given(n1 * n1 + n2 * n2 + n3 * n3 == 1):
        cc = n1 * h1 + n2 * h2 + n3 * h3
        return show((h1 * h1 + h2 * h2 + h3 * h3) + 3 * cc**2 <= 4 * (h1 * h1 + h2 * h2 + h3 * h3))


@theorem
def second_derivative_norm_squared_is_at_most_36():
    """|D^2F[h,h]|^2/|h|^4 = 45 c^4 - 18 c^2 + 9 <= 36 on |c| <= 1, c = z.h/(rho|h|): <= 6/rho^4."""
    with given(c * c <= 1, c * c >= 0):
        return show(45 * c**4 - 18 * c**2 + 9 <= 36)


@theorem
def second_derivative_norm_identity():
    """36 - (45c^4 - 18c^2 + 9) = 9 (1 - c^2)(5 c^2 + 3) >= 0 on |c| <= 1, equality iff h || z."""
    with given(c * c <= 1):
        return show(36 - (45 * c**4 - 18 * c**2 + 9) == 9 * (1 - c**2) * (5 * c**2 + 3))


@theorem
def third_derivative_norm_squared_is_at_most_16():
    """With C2 = (15c^2-3)/2, C3 = (15c-35c^3)/2 the t^2, t^3 coefficients of (1+2ct+t^2)^(-3/2):
    |D^3F(z)[h,h,h]|^2 / |h|^6 = 36 (C3^2 + 2c C3 C2 + C2^2) <= 36 * 16, so |D^3F| <= 24 / rho^5."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1, c * c >= 0):
        return show(c3**2 + 2 * c * c3 * c2 + c2**2 <= 16)


@theorem
def third_derivative_norm_identity():
    """16 - (C3^2 + 2c C3 C2 + C2^2) = (5/4)(1 - c^2)(35 c^4 + 2 c^2 + 11) >= 0 on |c| <= 1."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1):
        return show(
            16 - (c3**2 + 2 * c * c3 * c2 + c2**2)
            == exact("5/4") * (1 - c**2) * (35 * c**4 + 2 * c**2 + 11)
        )


@theorem
def the_third_derivative_factor_is_six():
    """|D^3F[h,h,h]| = 6 sqrt(C3^2 + 2c C3 C2 + C2^2): the factor 6 times the <= 4 gives 24."""
    return show(6 * 6 == 36) and show(6 * 4 == 24) and show(36 == 6**2)


@theorem
def taylor_remainder_constants_are_three_and_four():
    """int_0^1 (1-t) dt = 1/2, int_0^1 (1-t)^2/2 dt = 1/6: the remainders (1/2)*6 = 3 and
    (1/6)*24 = 4, per unit |h|^2/(sR)^4 and |h|^3/(sR)^5."""
    return show(exact("1/2") * 6 == 3) and show(exact("1/6") * 24 == 4)


r, R, theta = unknown("r"), unknown("R"), unknown("theta")


@theorem
def the_segment_stays_outside_the_floor():
    """On Y + s q with |s| <= 1, r = |q| <= theta R: |Y + s q| >= R - r >= (1 - theta) R."""
    with given(r >= 0, theta >= 0, R > 0, r <= theta * R):
        return show(R - r >= (1 - theta) * R)


@theorem
def mass_fraction_facts():
    """l1, l2 > 0, l1 + l2 = 1: l1 l2 <= 1/4, l1^2+l2^2 <= 1, l1^3+l2^3 <= 1, l2^2-l1^2 = delta."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        a = show(l1 * l2 <= exact("1/4"))
        b = show(l1**2 + l2**2 <= 1)
        d = show(l1**3 + l2**3 <= 1)
        e = show(l2**2 - l1**2 == l2 - l1)
        f = show(l2 * l1**2 + l1 * l2**2 == l1 * l2)
    return a and b and d and e and f


@theorem
def tidal_constants_at_theta_one_half():
    """1/(1-theta)^k = 2^k at theta = 1/2: C1 = 2*8 = 16, C2 = 3*16 = 48, C2oct = 4*32 = 128,
    C3 = (3/4)*16 = 12, C4 = 8, C5 = 3*16 = 48 (times m3 or m_tot)."""
    th = exact("1/2")
    return (
        2 / (1 - th) ** 3 == 16
        and 3 / (1 - th) ** 4 == 48
        and 4 / (1 - th) ** 5 == 128
        and exact("3/4") / (1 - th) ** 4 == 12
        and 1 / (1 - th) ** 3 == 8
        and 3 / (1 - th) ** 4 == 48
    )


# ---------------------------------------------------------------------------
# 2. The Cartesian validated segment: the width recurrence unrolled by induction, the
#    endpoint comparison, the step ceiling, and the interval-Newton enclosure.
# ---------------------------------------------------------------------------

T0, M, Lc, Cc, G, eps, delta, h, hmin, hp = [
    unknown(s) for s in ("T0", "M", "L", "C", "G", "eps", "delta", "h", "hmin", "hp")
]


@theorem
def the_picard_inclusion_needs_a_small_step():
    """A step h with 4 M h <= r keeps the box inside the tube (radius r, field bound M)."""
    with given(M > 0, r > 0, h > 0, 4 * M * h <= r):
        return show(2 * M * h <= r / 2)


@theorem
def the_width_budget_is_met():
    """With G = exp(2 L T0): 4 G delta <= eps and 4 G C T0 h^p <= eps make the width bound < eps."""
    with given(G > 0, Cc >= 0, T0 >= 0, eps > 0, 4 * G * delta <= eps, 4 * G * Cc * T0 * hp <= eps):
        return show(G * (delta + 2 * Cc * T0 * hp) <= eps)


@theorem
def the_number_of_steps_is_bounded():
    """h >= hmin > 0 gives N = T0/h <= T0/hmin, so the finite list has length <= T0/hmin + 1."""
    with given(T0 > 0, hmin > 0, h >= hmin):
        return show(T0 / h <= T0 / hmin)


@theorem
def the_cost_bound_is_finite():
    """The largest admissible step min(radius/(4M), (obstacle)^{1/p}) is positive, so T0/hmin is a
    positive number: the certificate needs finitely many steps."""
    with given(r > 0, M > 0):
        return show(r / (4 * M) > 0)


rfac, A0, D0, cc0 = [unknown(s) for s in ("rfac", "Aw", "Dw", "cstep")]
wl, gl = unknown("wl"), unknown("gl")


@theorem
def the_width_recursion_unrolls_for_every_number_of_steps():
    """The discrete Gronwall unroll. With `r = rfac >= 1` the per-step multiplier, `c = cc0 >= 0`
    the per-step additive width, `D = Dw` with `Dw (rfac - 1) = cc0`, and `Aw` an upper bound for
    the input width `delta`, the recurrence `w_{k+1} = r w_k + c`, carried together with
    `g_{k+1} = r g_k` from `g_0 = 1`, keeps `w_k <= Aw g_k + Dw (g_k - 1)` and `g_k >= 1` after
    every number of steps.

    This is the induction the first version held as the sorry
    `validated_enclosure_width_tends_to_zero`: the unroll is now shown, by the rule `repeats`,
    for every number of steps at once. `g_k` is the geometric factor `r^k`; the closing
    comparison `r^N <= e^(2 L T0)` is the hand join J-exp.
    """
    with given(rfac >= 1, D0 >= 0, cc0 == D0 * (rfac - 1), delta <= A0, delta >= 0):
        return repeats(
            [(wl, rfac * wl + cc0), (gl, rfac * gl)],
            start=[(wl, delta), (gl, 1)],
            keeps=[wl <= A0 * gl + D0 * (gl - 1), gl >= 1],
        )


bl = unknown("bl")
Ncount = unknown("Ncount")


@theorem
def the_unit_factor_recursion_grows_only_by_the_additive_part():
    """The `L = 0` case, where `r = 1` and `D = c/(r-1)` is undefined. The recurrence
    `w_{k+1} = w_k + c` keeps `w_k <= delta + b_k` with `b_{k+1} = b_k + c`, `b_0 = 0`, i.e.
    `w_N <= delta + N c`. Nothing here divides by `L`."""
    with given(delta >= 0, cc0 >= 0):
        return repeats(
            [(wl, wl + cc0), (bl, bl + cc0)],
            start=[(wl, delta), (bl, 0)],
            keeps=[wl <= delta + bl, bl >= 0],
        )


@theorem
def the_additive_part_is_at_most_two_c_t_zero_h_p():
    """With `cc0 = 2 C h^(p+1)` and `N h <= T0`: `N cc0 <= 2 C T0 h^p`, so the `L = 0` width
    bound `w_N <= delta + 2 C T0 h^p = G (delta + 2 C T0 h^p)` holds with `G = 1`."""
    with given(
        Ncount >= 0,
        h > 0,
        Cc >= 0,
        T0 >= 0,
        hp >= 0,
        Ncount * h <= T0,
        cc0 == 2 * Cc * hp * h,
    ):
        return show(Ncount * cc0 <= 2 * Cc * T0 * hp)


wG = unknown("wG")


@theorem
def the_endpoint_growth_factor_gives_the_width_bound():
    """The closing arithmetic of the unroll. If at the last step `w <= delta G + Dw (G - 1)`, the
    growth factor `G` at that step satisfies `G >= 1` and `G - 1 <= 2 L T0 G` (so `G` is an
    exponential factor for the elapsed time, join J-exp), and `Dw L = C h^p` (`Dw` the per-step
    additive width over `Dw(r-1) = c = 2 C h^(p+1)`), then `w <= G (delta + 2 C T0 h^p)`. With
    `G = e^(2 L T0)` this is the bound `e^(2 L T0) (delta + 2 C T0 h^p)` of the S2 leaf Part E.
    """
    with given(
        wG <= delta * G + D0 * (G - 1),
        G >= 1,
        2 * Lc * T0 * G >= G - 1,
        D0 >= 0,
        delta >= 0,
        T0 > 0,
        D0 * Lc == Cc * hp,
    ):
        return show(wG <= G * (delta + 2 * Cc * T0 * hp))


# ---------------------------------------------------------------------------
# 2b. The interval-Newton enclosure of the exit time. The crossing time exists by the node
#     hypothesis (the first transversal crossing T*); the step only encloses it. So no
#     intermediate-value theorem is used: enclosure is the mean value theorem, contraction
#     is scalar algebra. Both are machine-checked below.
# ---------------------------------------------------------------------------

fm, lo, hi, sl, mm, rr, ee = [unknown(s) for s in ("fm", "lo", "hi", "sl", "mm", "rn", "ee")]


@theorem
def the_root_lies_in_the_newton_image():
    """Enclosure (mean value theorem, join J-mv). X = [m - e, m + e] with f'(X) in [lo, hi] and
    0 < lo. For a root r with f(m) = fm >= 0 and mean slope sl = f'(xi) in [lo, hi], MVT gives
    r = m - fm/sl, hence m - fm/lo <= r <= m - fm/hi. Every root of f in X lies in the Newton
    image [m - fm/lo, m - fm/hi]."""
    with given(sl > 0), given(sl >= lo, lo > 0, sl <= hi, fm >= 0, rr == mm - fm / sl):
        return show(mm - fm / lo <= rr) and show(rr <= mm - fm / hi)


@theorem
def the_newton_image_contracts():
    """Contraction. X has half-width `e`, so width `2 e`; with `0 < lo <= hi <= 2 lo` (the
    derivative varies by at most a factor two on X) and `|f(m)| <= hi e` (so `m` is within `e` of
    the root, `fm = f(m) >= 0`), the Newton image has width `fm (1/lo - 1/hi) <= e`, half the
    width of X. Each Newton step at least halves the bracket, so iterating gives an enclosure of
    the root of any chosen width, as Part D needs."""
    with given(lo > 0, lo <= hi, hi <= 2 * lo, ee > 0, fm >= 0, fm <= hi * ee):
        return show(fm * (1 / lo - 1 / hi) <= ee)


# ---------------------------------------------------------------------------
# 3. The exit-margin Lipschitz shell (with A defined in b4-m2-transfers-...).
# ---------------------------------------------------------------------------

ma, mb, mi, mj, mk = [unknown(s) for s in ("ma", "mb", "mi", "mj", "mk")]
x, y, s, t = [unknown(z) for z in ("x", "y", "s", "t")]
jjc, jx, Lw, w = [unknown(z) for z in ("jc", "jx", "L", "w")]


@theorem
def the_pair_floor_has_the_inverse_total_mass():
    """n_ab / k_ab = 1/(m_a + m_b), n = ma mb/(ma+mb), k = ma mb (G = 1)."""
    with given(ma > 0, mb > 0):
        return show((ma * mb / (ma + mb)) / (ma * mb) == 1 / (ma + mb))


@theorem
def the_row_norm_squared_is_at_most_two():
    """Every row of the Jacobi change has norm^2 <= 2: (1,0), (a,1), (-a2,1), (b,-c), a,a2 < 1."""
    with given(mi > 0, mj > 0):
        return show(1 + (mj / (mi + mj)) ** 2 <= 2)


@theorem
def the_two_term_cauchy_schwarz_for_the_spin_slot():
    """(x s + y t)^2 + (x t - y s)^2 = (x^2 + y^2)(s^2 + t^2): the step |dr| |v| + |r| |dv|."""
    return show((x * s + y * t) ** 2 + (x * t - y * s) ** 2 == (x**2 + y**2) * (s**2 + t**2))


@theorem
def a_margin_at_the_centre_beyond_the_loss_is_a_margin_at_every_point():
    """j(c) > L w and |j(x) - j(c)| <= L w with L, w >= 0 give j(x) > 0."""
    with given(jjc > Lw * w, jx >= jjc - Lw * w, Lw >= 0, w >= 0):
        return show(jx > 0)


# ---------------------------------------------------------------------------
# 4. The parabolic-asymptotics scalar chain (r1 joins J1-J4).
# ---------------------------------------------------------------------------

K, wv, xx, H2, cc, rr2 = [unknown(s) for s in ("K", "w", "x", "H2", "c", "R")]


@theorem
def the_time_law_constant_is_nine_halves_k():
    """A0 = (3/2) sqrt(2K) has A0^2 = 9K/2, so R = (A0 t)^(2/3) = (9K/2)^(1/3) t^(2/3)."""
    with given(K > 0, wv > 0, wv * wv == 2 * K):
        a = exact("3") / 2 * wv
        return show(a * a == 9 * K / 2)


@theorem
def the_ratio_c_over_r_is_at_most_half_k():
    """R >= 2 c / K gives c / R <= K / 2."""
    with given(K > 0, cc > 0, rr2 > 0, rr2 * K >= 2 * cc):
        return show(cc / rr2 <= K / 2)


@theorem
def the_speed_factor_loses_exactly_a_quarter():
    """With c/R <= K/2 and w^2 = 2K: (3/2)(c/R)/w <= A0/4 = (3/8) w."""
    with given(K > 0, xx > 0, wv > 0, wv * wv == 2 * K, xx <= K / 2):
        a = exact("3") / 2 * wv
        return show((exact("3") / 2) * xx / wv <= a / 4)


@theorem
def the_radial_error_terms_are_below_half_the_kepler_term():
    """R >= 1 and R >= 2 (H^2 + C)/K give H^2/R^3 + C/R^4 <= K/(2 R^2)."""
    with given(K > 0, H2 >= 0, cc >= 0, rr2 >= 1, rr2 * K >= 2 * (H2 + cc)):
        return show(H2 / rr2**3 + cc / rr2**4 <= K / (2 * rr2**2))


@theorem
def the_limiting_spin_floor_gives_an_ellipse():
    """s_inf^2 > 0 and n kappa^2 = m1 m2 m give e_inf^2 = 1 - 2|E| s_inf^2/(m1 m2 m) < 1."""
    m1, m2, ae, s2 = [unknown(z) for z in ("m1", "m2", "absE", "s2")]
    with given(m1 > 0, m2 > 0, ae > 0, s2 > 0):
        m = m1 + m2
        n = m1 * m2 / m
        return show(1 - 2 * ae * s2 / (n * m**2) < 1) and show(n * m**2 == m1 * m2 * m)


@theorem
def the_circular_inner_orbit_has_spin_squared_kappa_a():
    """e = 0 iff s^2 = kappa a, a = m1 m2/(2|E|), kappa = m1 + m2."""
    m1, m2, ae = [unknown(z) for z in ("m1", "m2", "absE")]
    with given(m1 > 0, m2 > 0, ae > 0):
        m = m1 + m2
        s2 = m1 * m2 * m / (2 * ae)
        e2 = 1 - 2 * ae * s2 / (m1 * m2 * m)
        return show(e2 == 0) and show(s2 == m * (m1 * m2 / (2 * ae)))


# ---------------------------------------------------------------------------
# 5. The later-crossing arithmetic (notes 132/178/182) and the o3/o4 bookkeeping.
# ---------------------------------------------------------------------------

n, a4 = unknown("n"), unknown("a4")


@theorem
def the_excursion_law_is_a_cube_against_a_square():
    """A radial parabola runs 0 -> 2a -> 0 in 2 pi a^(3/2); duration n periods gives a^3 = n^2,
    so the peak pe = 2a obeys pe^3 = 8 n^2. Checked at a = 4, n = 8."""
    with given(a4 > 0, n > 0, a4**3 == n**2):
        return show((2 * a4) ** 3 == 8 * n**2) and show(4**3 == 8**2)


# ---------------------------------------------------------------------------
# 6. Named sorries: the two genuinely external inputs that no program here shows.
# ---------------------------------------------------------------------------


@theorem
def sitnikov_shift():
    """Alekseev (1968-69) Theorems 8, 9 (and Moser 1973 Ch. 3): for 0 < e < e0 the Sitnikov
    return map is a full shift on unbounded symbols; also the Melnikov simple zero and the
    McGehee parabolic-infinity manifolds it rests on. Quoted from unread literature (see
    o3-sitnikov-prototype-model and b4-o-oscillatory-c5-alekseev). Irreducible here: it is not a
    polynomial identity, and even if quoted it does not reach O1, which needs a *prescribed
    rational start*, while the shift set is uncountable and contains no chosen rational point."""
    return sorry("sitnikov_shift")


@theorem
def note_39_estimate_one_has_an_explicit_constant():
    """Note 39 estimate 1: the C^1 map (E,x,w,theta) -> (E,beta,Z,theta) differs from
    (E,1-x^2/2,w,theta) by O(S^(-1/2)), with an explicit rational constant, so that the covector
    d(beta) at a section state lies in a rational box around d(1 - x^2/2). Note 39 gives only the
    big-O; its own constants are inherited from note 38 (its sections 2 and 4, unread here). This
    explicit constant is the single non-finite input Lam of o4-derivative-or-sign-test-checkable;
    it is not in note 39 and not derived here."""
    return sorry("note_39_estimate_one_has_an_explicit_constant")
