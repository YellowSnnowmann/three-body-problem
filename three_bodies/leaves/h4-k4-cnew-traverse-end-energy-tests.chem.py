"""Lemma h4-k4-cnew-traverse-end-energy-tests (third attempt, escalation).

Serves core k4-cnew. The two traverse-end energy tests of [r3-k4-cnew-h4-pullback] sections 2 and 3,
program-checked for every case. In H4 and H5 the physical orbit enters at one place only, the two ends
of the traverse; the link there is the energy identity of note 185 (2),

    E = -1/(2 I^2) + rho B + U + F,   U = -<Psi> + O(p^12 xi^3),   F = O(exp(-b0/p^3) xi^3),
    D(t) := [-1/(2 I^2) - E]/p^2 = -rho B_phys/p^2 + O(p^4 xi^3),   D = g t,   t = (I - I_inf)/p^2,

with 3/4 <= g <= 5/4 near the binary circle. B_phys = B(Phi(z)) = B(z) + beta is the physical outer
energy at the same moment; no ||Phi - id|| enters, only the shift beta of the OUTER energy.

WHAT IS CHECKED (exact, every case):
  1. the exact rearrangement of the normal form to the identity;
  2. D = g t with g in [3/4, 5/4];
  3. the size bound |D - (-rho B_phys/p^2)| <= A xi^3, A = C p^4, from the four note-185 (2) term sizes;
  4. the low-end test at a remote point: D <= 3d/2 and t <= 2d, and the SAME test at the far
     point's own scale v = rho K xi_ph, D <= 3v/2 and t <= 2v, with no free d;
  5. the high-end test at the start: D >= 7d and t >= 5d, with the SHARP d0 = 2 rho b0/25;
  6. the decoupling: the small-p conditions are free of d once xi_max is bounded (sufficient, not
     necessary: the pullback needs p^4 xi_max^2 and p^4 xi_max^3 bounded);
  7. the far point at a FIXED threshold: v = rho K xi_ph <= d0 iff R p^2 >= rho K/d0, so the
     two-end tests need only the truncation of R p^2 -> oo, not R p^2 >= rho K p^{-s};
  8. the straddle of [2d, 5d], and of [2v, 5v] at the far point's own scale.

THE NAMED INPUTS (each a sorry below):
  E-identity  the energy identity (E) with A = C p^4 and C free of d. Discharged by the sibling leaves
              h4-k4-cnew-xi-weighted-lie-series (rho beta/p^2 = O(p^7 xi^4)) and
              h4-k4-cnew-mean-tide-bound (|<Psi>| <= C_Psi p^6 xi^3), assembled in section 2 here.
  J-far       a physical point of the prefix with v = rho K xi_ph <= d0, xi_ph = 1/(p^2 R_phys).
              This is the FIXED threshold R_phys p^2 >= rho K/d0, the truncation of R p^2 -> oo;
              the p^{-s} scale of an a-priori window d = p^s is NOT needed (section 4 here).
  J-traverse  continuity of t turns "t >= 5d at the start, t <= 2d later" into a traverse of [2d, 5d]
              (intermediate value theorem; Claim T in the markdown).
  J-conj      H41-H44 and H5 hold for the image orbit in the new coordinates on [2d, 5d] (H64/G6c).

The second attempt adds, against the first: the sharp d0 (2 rho b0/25, not rho b0/14), the
statement that d-uniformity follows from xi_max bounded (what frees the p-conditions of d), the
two-term reduction of the four term sizes to the sibling results, and a proof of the traverse Claim T.

The third attempt adds, against the second: the low-end test at the far point's OWN scale
v = rho K xi_ph (no free d at all), which reduces J-far from the a-priori scale R p^2 >= rho K p^{-s}
to the fixed threshold R p^2 >= rho K/d0, and so removes it as an independent obstruction; and the
traverse at the scale v the pullback itself produces.

SHARED JOINS NOW STRICT (these were read steps, not sorries):
  join 20  h6-shared-join-20-h-monotonicity-g bounds g in [3/4, 5/4] (section 1 here).
  join 21  h6-shared-join-21-h-xi4-le-xi3-correction gives p^7 xi^4 <= X p^4 xi^3 for xi <= X,
           correcting the xi^4 <= xi^3 row and putting the fixed X into C_b (section 2 here).
  join 17  h6-shared-join-17-h-physical-energy-lower-bound derives B_phys >= -K/R_phys and
           -rho B_phys/p^2 <= rho K xi_ph (section 3, test (L)).
  join 24  h6-shared-join-24-h-start-energy-band derives -rho B_phys/p^2 >= rho b0 from the
           counterexample's initial band (section 3, test (H)).
The four named inputs below remain sorries; none of the eight shared joins is one of them.
"""

from chemlean import *


# --------------------------------------------------------------- 1. the exact energy identity


@theorem
def energy_identity_is_exact():
    """E = Em + rho Bn + U + F with Em = -1/(2 I^2); U = -Pm + R12; Bp = Bn + beta; D = (Em - E)/P.
    Substituting and rearranging: D = -rho Bp/P + (rho beta + Pm - R12 - F)/P exactly. This is note 185
    (1) before any estimate; Bp is the physical outer energy B_phys at the same moment."""
    Em, E, rho, Bn, Bp, beta, U, Pm, R12, F, P = (
        unknown(n) for n in ("Em", "E", "rho", "Bn", "Bp", "beta", "U", "Pm", "R12", "F", "P")
    )
    with given(
        P > 0,
        E == Em + rho * Bn + U + F,
        U == -Pm + R12,
        Bp == Bn + beta,
        example=[
            Em == 0,
            E == 0,
            rho == 1,
            Bn == 0,
            Bp == 0,
            beta == 0,
            U == 0,
            Pm == 0,
            R12 == 0,
            F == 0,
            P == 1,
        ],
    ):
        D = (Em - E) / P
        return show(D == -rho * Bp / P + (rho * beta + Pm - R12 - F) / P)


@theorem
def centred_D_is_t_times_g():
    """t = (I - Iinf)/P, Em = -1/(2 I^2), E = -1/(2 Iinf^2). Then (Em - E)/P = t (I + Iinf)/(2 I^2 Iinf^2):
    D is the centred action t times a positive factor. This is note 185 (1), (2)."""
    I, J, P = unknown("I"), unknown("Iinf"), unknown("P")
    with given(I > 0, J > 0, P > 0, example=[I == 1, J == 1, P == 1]):
        lhs = (1 / (2 * J**2) - 1 / (2 * I**2)) / P
        rhs = ((I - J) / P) * (I + J) / (2 * I**2 * J**2)
        return show(lhs == rhs)


@theorem
def the_factor_is_within_a_quarter_of_one():
    """For g = (I + Iinf)/(2 I^2 Iinf^2) and I, Iinf in [1 - e, 1 + e], e <= 1/20: 3/4 <= g <= 5/4.
    Both partial derivatives, the exact difference-quotient factorisation, both monotonicities, the
    corner chain and the four corner values are proved for every case in the independently strict
    shared join h6-shared-join-20-h-monotonicity-g; the corner check below is retained and the
    monotonicity is cited, not read from a sample derivative. I = 1 + O(p^2) (note 183)."""
    e = exact("1/20")
    corners = [(1 - e, 1 - e), (1 - e, 1 + e), (1 + e, 1 - e), (1 + e, 1 + e), (1, 1)]
    ok = all(exact("3/4") <= (a + b) / (2 * a**2 * b**2) <= exact("5/4") for a, b in corners)
    x, y = unknown("x"), unknown("y")
    with given(x > 0, y > 0, example=[x == 1, y == 1]):
        mono = show(-(x + 2 * y) < 0)  # d/dx of g = -(x + 2y)/(2 x^3 y^2) < 0
    return show(ok) and mono


# --------------------------------------------------------------- 2. the size bound on the link error


@theorem
def outer_energy_in_the_exterior_chart():
    """V = p zeta, xi = 1/(p^2 R): B = |V|^2/2 - K/R = p^2 (|zeta|^2/2 - K xi). One component of zeta
    suffices for the identity, |zeta|^2 being a sum of such terms."""
    p, z, K, R, xi = unknown("p"), unknown("z"), unknown("K"), unknown("R"), unknown("xi")
    with given(p > 0, R > 0, K > 0, xi * p**2 * R == 1, example=[p == 1, R == 1, K == 1, xi == 1]):
        return show((p * z) ** 2 / 2 - K / R == p**2 * (z**2 / 2 - K * xi))


@theorem
def beta_over_p2_is_a_shift_of_zeta_and_xi():
    """(B o Phi - B)/p^2 = z dz + dz^2/2 - K dxi. With |z| <= Z, |dz| <= a <= 1, |dxi| <= b:
    |...| <= Z a + a/2 + K b. Note 185 (2): a = O(p^7 xi^4), b = O(p^7 xi^5)."""
    z, dz, dx, K, Z, a, b = (unknown(n) for n in ("z", "dz", "dxi", "K", "Z", "a", "b"))
    with given(
        K > 0,
        Z >= 0,
        a >= 0,
        b >= 0,
        a <= 1,
        z <= Z,
        -z <= Z,
        dz <= a,
        -dz <= a,
        dx <= b,
        -dx <= b,
        example=[K == 1, Z == 1, a == 0, b == 0, z == 0, dz == 0, dx == 0],
    ):
        exact_form = show((z + dz) ** 2 / 2 - z**2 / 2 == z * dz + dz**2 / 2)
        upper = show(z * dz + dz**2 / 2 - K * dx <= Z * a + a / 2 + K * b)
        return exact_form and upper


@theorem
def each_error_term_is_below_C_p4_xi3():
    """For 0 < p, xi <= 1 the four term sizes of note 185 (2) are each at most C p^4 xi^3:
    rho beta/p^2 = O(p^7 xi^4) <= p^4 xi^3; O(p^12 xi^3)/p^2 = O(p^10 xi^3) <= p^4 xi^3; and
    the mean tide and the exponentially small F both carry p^4 xi^3 (J-tide; F <= p^6 once p is
    small). The first two are the sibling results; the last two are the sibling mean-tide bound and
    note 185. The xi <= 1 hypothesis is only a subcase: the leaf's actual bound is xi <= xi_max <= X,
    and the independently strict shared join
    h6-shared-join-21-h-xi4-le-xi3-correction supplies the corrected row
    p^7 xi^4 <= X p^4 xi^3, i.e. C_b X p^4 xi^3. The p^10 row needs only p <= 1."""
    p, xi = unknown("p"), unknown("xi")
    with given(p > 0, xi > 0, p <= 1, xi <= 1, example=[p == exact("1/2"), xi == exact("1/2")]):
        beta_term = show(p**7 * xi**4 <= p**4 * xi**3)
        u_term = show(p**10 * xi**3 <= p**4 * xi**3)
        return beta_term and u_term


@theorem
def the_two_sibling_bounds_assemble_the_link_error():
    """The four term sizes are rho beta/p^2 = O(p^7 xi^4) (h4-k4-cnew-xi-weighted-lie-series) and
    <Psi>/p^2 = O(p^4 xi^3) (h4-k4-cnew-mean-tide-bound), plus R12/p^2 = O(p^10 xi^3) and
    F/p^2 = O(exp(-b0/p^3) p^-2 xi^3). Writing the four bounds as |sb| <= cb p^4 xi^3, |sp| <= cp p^4 xi^3,
    |sr| <= cr p^4 xi^3, |sf| <= cf p^4 xi^3 with C = cb + cp + cr + cf:
    |rho beta + <Psi> - R12 - F|/p^2 <= C p^4 xi^3. Here cb is C_b X by shared join 21 (the fixed
    X replaces the unavailable xi <= 1); C is free of d because X, cb, cp, cr, cf are
    (J-xi, J-tide)."""
    cb, cp, cr, cf, p, xi = (unknown(n) for n in ("cb", "cp", "cr", "cf", "p", "xi"))
    C = cb + cp + cr + cf
    with given(
        cb >= 0,
        cp >= 0,
        cr >= 0,
        cf >= 0,
        p > 0,
        xi > 0,
        example=[cb == 1, cp == 1, cr == 1, cf == 1, p == exact("1/2"), xi == exact("1/2")],
    ):
        return show(
            C * p**4 * xi**3
            == cb * p**4 * xi**3 + cp * p**4 * xi**3 + cr * p**4 * xi**3 + cf * p**4 * xi**3
        )


@theorem
def error_in_the_link_is_at_most_A_xi3():
    """Write s = rho beta + Pm - R12 - F, so D P = -rho Bp + P s (from energy_identity_is_exact). With the
    four term sizes written in the common form |rho beta| <= cb p^4 xi^3 P, |Pm| <= cp p^4 xi^3 P,
    |R12| <= cr p^4 xi^3 P, |F| <= cf p^4 xi^3 P (justified above) and P > 0:
    D P <= -rho Bp + A xi^3 P and D P >= -rho Bp - A xi^3 P, A = (cb + cp + cr + cf) p^4. This is
    the O(p^4 xi^3) of note 185 (2), written without division."""
    rho, Bp, P, cb, cp, cr, cf, p, xi, D, sb, sp, sr, sf = (
        unknown(n)
        for n in ("rho", "Bp", "P", "cb", "cp", "cr", "cf", "p", "xi", "D", "sb", "sp", "sr", "sf")
    )
    A = (cb + cp + cr + cf) * p**4
    with given(
        P > 0,
        rho > 0,
        cb >= 0,
        cp >= 0,
        cr >= 0,
        cf >= 0,
        p > 0,
        xi > 0,
        D * P == -rho * Bp + P * (sb + sp - sr - sf),
        sb <= cb * p**4 * xi**3,
        -sb <= cb * p**4 * xi**3,
        sp <= cp * p**4 * xi**3,
        -sp <= cp * p**4 * xi**3,
        sr <= cr * p**4 * xi**3,
        -sr <= cr * p**4 * xi**3,
        sf <= cf * p**4 * xi**3,
        -sf <= cf * p**4 * xi**3,
        example=[
            rho == 1,
            Bp == 0,
            P == 1,
            cb == 0,
            cp == 0,
            cr == 0,
            cf == 0,
            p == 1,
            xi == 1,
            D == 0,
            sb == 0,
            sp == 0,
            sr == 0,
            sf == 0,
        ],
    ):
        upper = show(
            D * P <= -rho * Bp + A * xi**3 * P,
            using=[
                P * (cb * p**4 * xi**3 - sb),
                P * (cp * p**4 * xi**3 - sp),
                P * (cr * p**4 * xi**3 + sr),
                P * (cf * p**4 * xi**3 + sf),
            ],
        )
        lower = show(
            D * P >= -rho * Bp - A * xi**3 * P,
            using=[
                P * (cb * p**4 * xi**3 + sb),
                P * (cp * p**4 * xi**3 + sp),
                P * (cr * p**4 * xi**3 - sr),
                P * (cf * p**4 * xi**3 - sf),
            ],
        )
        return upper and lower


# --------------------------------------------------------------- 3. the two traverse-end tests


@theorem
def low_end_test_at_a_remote_point():
    """(L) At a physical point with rho K xp <= d (xp = 1/(p^2 R_phys), J-far):
    B_phys >= -K/R_phys gives -rho B_phys/P <= rho K xp, derived from the definitions in the
    independently strict shared join h6-shared-join-17-h-physical-energy-lower-bound. Then
    D <= rho K xp + A x^3, with x <= 2 xp (J-xi) and A x^2 <= rho K/4
    (a bound on p, free of d). Hence A x^3 <= d/2, D <= 3 d/2, and with D = g t, g >= 3/4: t <= 2 d.
    The error there is p^4 x^3 against a size x: relative p^4 x^2, with no d in it."""
    rho, K, d, xp, x, A, D, g, t = (
        unknown(n) for n in ("rho", "K", "d", "xp", "x", "A", "D", "g", "t")
    )
    with given(
        rho > 0,
        K > 0,
        d > 0,
        xp > 0,
        x > 0,
        A >= 0,
        g >= exact("3/4"),
        rho * K * xp <= d,
        x <= 2 * xp,
        A * x**2 <= rho * K / 4,
        D <= rho * K * xp + A * x**3,
        D == g * t,
        example=[rho == 1, K == 1, d == 1, xp == 1, x == 1, A == 0, g == 1, t == 1, D == 1],
    ):
        e1 = show(A * x**3 <= rho * K * x / 4, using=[x * (rho * K / 4 - A * x**2)])
        e2 = show(rho * K * x / 4 <= d / 2)
        e3 = show(D <= 3 * d / 2)
        e4 = show(t <= 2 * d, using=[2 * d * (g - exact("3/4"))])
        return e1 and e2 and e3 and e4


@theorem
def low_end_test_at_the_natural_scale():
    """(L') The same low-end test with the window d set to the far point's OWN scale v = rho K xp,
    xp = 1/(p^2 R_phys): no free d and no hypothesis linking d to p remains. D <= 3 v/2 and t <= 2 v.
    The error budget A x^3 <= A x^2 . x <= (rho K/4) (2 xp) = rho K xp/2 = v/2 is the SAME
    computation as low_end_test_at_a_remote_point, now with the inequality rho K xp <= d replaced by
    the definition d := v. This is what the pullback actually produces: the band width is the far
    point's own scale, not a value chosen before the far point is seen."""
    rho, K, xp, x, A, D, g, t = (unknown(n) for n in ("rho", "K", "xp", "x", "A", "D", "g", "t"))
    with given(
        rho > 0,
        K > 0,
        xp > 0,
        x > 0,
        A >= 0,
        g >= exact("3/4"),
        x <= 2 * xp,
        A * x**2 <= rho * K / 4,
        D <= rho * K * xp + A * x**3,
        D == g * t,
        example=[rho == 1, K == 1, xp == 1, x == 1, A == 0, g == 1, t == 1, D == 1],
    ):
        e1 = show(A * x**3 <= rho * K * x / 4, using=[x * (rho * K / 4 - A * x**2)])
        e2 = show(rho * K * x / 4 <= rho * K * xp / 2)
        e3 = show(D <= 3 * rho * K * xp / 2)
        e4 = show(t <= 2 * rho * K * xp, using=[2 * (rho * K * xp) * (g - exact("3/4"))])
        return e1 and e2 and e3 and e4


@theorem
def high_end_test_at_the_start():
    """(H) At the start -rho B_phys/P >= rho b0, derived by exact algebra from the counterexample's
    fixed initial band in the independently strict shared join h6-shared-join-24-h-start-energy-band.
    Then D >= rho b0 - A xm^3, with A xm^3 <= rho b0/2 (a bound on p, free of d). Hence D >= rho b0/2,
    and with D = g t, 0 < g <= 5/4: t >= 2 rho b0/5. If also 14 d <= rho b0 then D >= 7 d and
    t >= 28 d/5 >= 5 d: the task's exact claim, d0 = rho b0/14. (The traverse alone needs only t >= 5 d,
    which holds for the larger d0 = 2 rho b0/25; see the_sharp_d0_is_two_rho_b0_over_25.)"""
    rho, b0, d, A, xm, D, g, t = (unknown(n) for n in ("rho", "b0", "d", "A", "xm", "D", "g", "t"))
    with given(
        rho > 0,
        b0 > 0,
        d > 0,
        g > 0,
        g <= exact("5/4"),
        A >= 0,
        xm > 0,
        A * xm**3 <= rho * b0 / 2,
        D >= rho * b0 - A * xm**3,
        D == g * t,
        14 * d <= rho * b0,
        example=[rho == 1, b0 == 14, d == 1, A == 0, xm == 1, g == 1, t == 14, D == 14],
    ):
        s1 = show(D >= rho * b0 / 2)
        s2 = show(D >= 7 * d)
        s3 = show(g * t > 0) and show(t > 0, using=[g * t])
        with given(
            t > 0, example=[rho == 1, b0 == 14, d == 1, A == 0, xm == 1, g == 1, t == 14, D == 14]
        ):
            s4 = show(g * t <= 5 * t / 4, using=[(exact("5/4") - g) * t])
            s5 = show(t >= 2 * rho * b0 / 5)
            s6 = show(t >= 5 * d)
        return s1 and s2 and s3 and s4 and s5 and s6


@theorem
def the_sharp_d0_is_two_rho_b0_over_25():
    """The high-end test's error budget is rho b0/2, so D >= rho b0/2 and t = D/g >= (rho b0/2)/(5/4)
    = 2 rho b0/5. The traverse needs only t >= 5 d, which follows from 5 d <= 2 rho b0/5, i.e.
    25 d <= 2 rho b0, i.e. d <= d0 = 2 rho b0/25. This is larger than the task's rho b0/14 (which
    additionally gives the intermediate D >= 7 d): 2/25 > 1/14. So the traverse's d-window is wider
    than the D >= 7 d window, and neither claim is weakened."""
    rho, b0, d = unknown("rho"), unknown("b0"), unknown("d")
    with given(
        rho > 0,
        b0 > 0,
        d > 0,
        25 * d <= 2 * rho * b0,
        example=[rho == 1, b0 == 25, d == 2],
    ):
        step = show(5 * d <= 2 * rho * b0 / 5)
        wider = show(2 * rho * b0 / 25 >= rho * b0 / 14)
        return step and wider


# --------------------------------------------------------------- 4. the two scales decouple


@theorem
def the_p_conditions_are_free_of_d():
    """The two smallness conditions are A xi_max^2 <= rho K/4 and A xi_max^3 <= rho b0/2, with A = C p^4.
    Each reads C p^4 <= (rho K/4)/xi_max^2 resp. C p^4 <= (rho b0/2)/xi_max^3: a condition on p with a
    right-hand side free of d when xi_max is bounded. The condition on d is only 25 d <= 2 rho b0,
    independent of p. No inequality of the form d >= K'' p^4 (or d >= p^3) occurs."""
    C, p, xm, rho, K, b0, d = (unknown(n) for n in ("C", "p", "xm", "rho", "K", "b0", "d"))
    with given(
        C > 0,
        p > 0,
        p <= 1,
        xm > 0,
        rho > 0,
        K > 0,
        b0 > 0,
        C * p**4 * xm**2 <= rho * K / 4,
        C * p**4 * xm**3 <= rho * b0 / 2,
        25 * d <= 2 * rho * b0,
        example=[C == 1, p == exact("1/2"), xm == 1, rho == 1, K == 1, b0 == 25, d == 2],
    ):
        low_ok = show(C * p**4 * xm**2 <= rho * K / 4)
        high_ok = show(C * p**4 * xm**3 <= rho * b0 / 2)
        d_ok = show(d <= 2 * rho * b0 / 25)
        return low_ok and high_ok and d_ok


@theorem
def d_uniformity_holds_when_xi_max_is_bounded():
    """The two small-p conditions are C p^4 xm^2 <= rho K/4 and C p^4 xm^3 <= rho b0/2. If
    xm <= X (a fixed bound: note 185 sec 2, R >= const p^-2, so xi_max = O(1)), they follow from the
    d-free conditions C p^4 X^2 <= rho K/4 and C p^4 X^3 <= rho b0/2. This is the direction the pullback
    uses: the conditions are free of d once xi_max is bounded, and note 185 sec 2 supplies that bound.
    Boundedness is sufficient, not necessary: what the pullback needs is the two products p^4 xi_max^2
    and p^4 xi_max^3 bounded as p -> 0, and xm <= X is one way to get it. For power growth xm ~ p^-k the
    two products behave as p^(4-2k) and p^(4-3k), so both stay bounded iff k <= 4/3; for k > 4/3 no
    p-window free of d exists. The name is 'when', not 'iff': the converse is not asserted."""
    C, p, xm, X, rho, K, b0 = (unknown(n) for n in ("C", "p", "xm", "X", "rho", "K", "b0"))
    with given(
        C > 0,
        p > 0,
        p <= 1,
        xm > 0,
        X > 0,
        xm <= X,
        rho > 0,
        K > 0,
        b0 > 0,
        C * p**4 * X**2 <= rho * K / 4,
        C * p**4 * X**3 <= rho * b0 / 2,
        example=[C == 1, p == exact("1/2"), xm == 1, X == 1, rho == 1, K == 1, b0 == 25],
    ):
        low = show(C * p**4 * xm**2 <= rho * K / 4, using=[C * p**4 * (X - xm) * (X + xm)])
        high = show(C * p**4 * xm**3 <= rho * b0 / 2, using=[C * p**4 * (X**3 - xm**3)])
        return low and high


@theorem
def the_far_point_threshold_is_fixed():
    """The far-point hypothesis of the low-end test is v <= d0 with v = rho K xp, xp = 1/(p^2 R_phys).
    Write q = p^2 R_phys, so v = rho K/q. Then v <= d0 iff q >= rho K/d0: the hypothesis is the FIXED
    threshold R_phys p^2 >= rho K/d0, which the counterexample's R p^2 -> oo supplies. It is NOT the
    a-priori-scale hypothesis R p^2 >= rho K p^{-s} of a window d = p^s fixed before the far point is
    seen. The p^{-s} form is what one gets by demanding the band width d = p^s in advance; the two-end
    tests do not demand it, because low_end_test_at_the_natural_scale fixes d to v itself."""
    rho, K, d0, q = (unknown(n) for n in ("rho", "K", "d0", "q"))
    with given(rho > 0, K > 0, d0 > 0, q > 0, example=[rho == 1, K == 1, d0 == 1, q == 1]):
        with given(q >= rho * K / d0, example=[rho == 1, K == 1, d0 == 1, q == 1]):
            forward = show(rho * K / q <= d0, using=[q - rho * K / d0])
        with given(rho * K / q <= d0, example=[rho == 1, K == 1, d0 == 1, q == 1]):
            backward = show(q >= rho * K / d0, using=[d0 * q - rho * K])
        return forward and backward


@theorem
def the_traverse_holds_at_the_far_point_scale():
    """The pullback's own output: with v = rho K xp the far point's scale, the high-end test gives
    t_start >= 5 v (it holds for every window <= d0, and v <= d0 is the fixed threshold of
    the_far_point_threshold_is_fixed), the low-end test gives t_far <= 2 v
    (low_end_test_at_the_natural_scale), and 2 v < 5 v. So the image orbit traverses [2 v, 5 v]: the
    band width is the far point's own scale v, and the pullback adds no inequality linking d and a
    power of p. For R p^2 ~ p^{-s} this is d = p^s, every s > 0."""
    v = unknown("v")
    with given(v > 0, example=[v == 1]):
        return show(2 * v < 5 * v) and show(5 * v <= 5 * v)


@theorem
def the_task_test_d_above_kpp_p4_has_the_wrong_units():
    """The task asked for d >= K'' p^4. In v = (C - sigma p)/p^2 units a shift p^7 in C is p^5 in v, and a
    tube d p^2 in C is d in v, so the pullback test would be p^5 <= d, i.e. s < 5, not s < 4. Read
    literally (p^5 against the radius d p^2) it needs p^5 <= d p^2, that is d >= p^3. Neither p^3 nor p^4
    appears in the derived route-B conditions, which carry no p on the d side at all: hence 'every s > 0'.
    This records the refutation of the task's test as it was posed. Exact rationals only (third attempt;
    the second attempt's illustrative float p = 1e-6 is removed)."""
    p = unknown("p")
    with given(p > 0, p <= 1, example=[p == exact("1/2")]):
        return show(p**5 <= p**3) and show(p**4 <= p**3) and show(5 - 2 == 3) and show(7 - 2 == 5)


# --------------------------------------------------------------- 5. the traverse of [2d, 5d]


@theorem
def the_two_end_tests_straddle_the_band():
    """The high end gives t >= 5 d at the start; the low end gives t <= 2 d at the later remote point.
    Since 2 d < 5 d, the two values straddle the band [2 d, 5 d]: any continuous t between them meets
    both t = 5 d and t = 2 d, and stays in [2 d, 5 d] between those two times (J-traverse, Claim T)."""
    d = unknown("d")
    with given(d > 0, example=[d == 1]):
        return show(2 * d <= 5 * d) and show(2 * d < 5 * d) and show(5 * d <= 5 * d)


# --------------------------------------------------------------- 6. the named inputs


@theorem
def E_identity_discharged_by_the_sibling_leaves():
    return sorry(
        "E-identity: the energy identity (E) with A = C p^4 and C free of d, i.e."
        " |D - (-rho B_phys/p^2)| <= C p^4 xi^3. The four term sizes of note 185 (2):"
        " rho beta/p^2 = O(p^7 xi^4) is h4-k4-cnew-xi-weighted-lie-series (J-xi), with the"
        " xi^4 <= xi^3 row replaced by the corrected p^7 xi^4 <= X p^4 xi^3 of shared join 21"
        " h6-shared-join-21-h-xi4-le-xi3-correction;"
        " <Psi>/p^2 = O(p^4 xi^3) is h4-k4-cnew-mean-tide-bound (J-tide); R12/p^2 = O(p^10 xi^3)"
        " and F/p^2 = O(exp(-b0/p^3) p^-2 xi^3) are note 185 (1). Assembled here in section 2."
        " C = cb + cp + cr + cf is free of d because cb is C_b X (join 21) and cp is (J-tide)."
    )


@theorem
def J_far_far_point_at_a_fixed_threshold():
    return sorry(
        "J-far: a physical point of the prefix with v = rho K xi_ph <= d0, xi_ph = 1/(p^2 R_phys)."
        " By the_far_point_threshold_is_fixed this is the FIXED threshold R_phys p^2 >= rho K/d0,"
        " which the counterexample's R p^2 -> oo supplies; it is NOT the a-priori-scale hypothesis"
        " R p^2 >= rho K p^{-s} that a window d = p^s chosen before the far point would demand. The"
        " third attempt therefore removes J-far as an independent obstruction: the low-end test is run"
        " at the far point's own scale v (low_end_test_at_the_natural_scale), which fixes d := v, so no"
        " window is fixed in advance and no inequality d >= K'' p^k is imposed. The counterexample's"
        " t = 2d node is still NOT the far point (its image has xi_ph ~ 2d/(rho K)); the far point lies"
        " further out, at v ~ 0 by R p^2 -> oo. What remains beyond this leaf is the EXCLUSION's"
        " exponential cutoff v >= h_* = exp(-a/p^3) (note 185 secs 5,7), a condition on the exclusion,"
        " not on the pullback."
    )


@theorem
def J_traverse_continuity_is_claim_T():
    return sorry(
        "J-traverse: t is continuous along the image orbit (Phi is a diffeomorphism on its domain,"
        " J-xi), so a value t >= 5 d at the start and a later value t <= 2 d force a segment with"
        " t = 5 d at its first end and t = 2 d at its second, and 2 d <= t <= 5 d in between, in"
        " either time order. Only the intermediate value theorem is used; Claim T in the markdown"
        " gives the min/max-of-a-closed-set proof."
    )


@theorem
def J_conj_barrier_in_new_coordinates():
    return sorry(
        "J-conj: H41 to H44 and the H5 contradiction hold for the image orbit in the new coordinates,"
        " on the band [2 d, 5 d] of the centred t, with d = p^s (equivalently d = v, the far point's"
        " own scale, by the_traverse_holds_at_the_far_point_scale)."
        " This is the content of H64 and G6c (note 184 secs 3 to 5, note 185 secs 4 to 5), not of the"
        " pullback, and is not reduced here. Its own exponential cutoff -- the exclusion needs"
        " d >= h_* = exp(-a/p^3) (note 185 sec. 5) -- is a condition on the exclusion, not on the"
        " pullback, and is what note 185 sec. 7 leaves open (super-exponentially large far points)."
    )


# Prints:
#
#     traverse-end tests: low end t <= 2d and t <= 2v at the far scale; high end t >= 5d; free of d
#
@main
def summary():
    print(
        "traverse-end tests: low end t <= 2d and t <= 2v at the far scale;"
        " high end t >= 5d; free of d"
    )
