"""Scalar and algebraic checks for h4-k7-clock-sundman-oscillator (see the markdown beside it).

The proof is the markdown.  Chemlean has no derivative rule and no integral rule, so the analytic
part (the clock inversion, Duhamel, the two integrations, the integrals over a turn, the polar
angle, and the first-exit topology) is a hand proof there, resting on ONE named base (the markdown's
base B, section 12), which the escalation pass reduces to a primitive set.  This program checks
every exact scalar and polynomial step that does not need that base.  It states NO sorry:
`--sorries` is empty.

What the escalation pass adds to the program:
  * the hit test (3*) in AXIS time, as the consumer states it: `t_m := t(tau_m) <= t(2 pi) <=
    2 pi (1 + 39.2 lambda) < 6.53` (the_axis_time_hit_test, the_two_surrogate_time_bounds); the
    earlier program gave only the clock form in tau;
  * the two rational surrogates TBOUND_HI < 6.53 and TBOUND_227 < 7 that carry the certified
    pi < 3.1416 and pi < 22/7 into the scalar steps.

What the earlier pass already had:  the continuation bound t(tau1) < 6.53 < 7 with chemlean's OWN
pi (no pi quote); the Duhamel kernel algebra (g', g''), the uniqueness-energy algebra and
"w^2 + (w')^2 = 0 => w = 0" as polynomial identities; the amplitude and Lagrange identities; the
polar minimum; and the downstream tiling constants 2512/321536/128.

Joins by reading, which no program here checks (all named in the markdown, sections 13-14): the
base B of elementary one-variable analysis (irreducible in chemlean); the first-exit topology; and,
downstream only, the note-95/h12 setting and note-89 condition (1) at the anchor.

No float is used anywhere.  Every number is an exact rational, and pi enters only through a
surrogate certified against chemlean's own bound.
"""

from chemlean import *

C204 = exact("204/100")  # the bootstrap radius bound r < 2.04
F392 = exact("392/10")  # the forcing bound |f| < 39.2 lambda
LAM_MAX = exact("1/1000")  # lambda <= 1/1000
PI_HI = exact("31416/10000")  # pi < 3.1416 (now machine-checked, not quoted)
PI_227 = exact("22/7")  # pi < 22/7 (Archimedes)
T653 = exact("653/100")  # 6.53
T652 = exact("652/100")  # 6.52
T199 = exact("199/10")  # 19.9
# The irrational time bound 2 pi (1 + 39.2/1000), carried as the rational upper bound
# 2 * (22/7) * (1 + 39.2/1000) via PI_227, and as 2 * 3.1416 * (1 + 39.2/1000) via PI_HI.
TBOUND_227 = 2 * PI_227 * (1 + F392 * LAM_MAX)  # < 7 (Archimedes alone)
TBOUND_HI = 2 * PI_HI * (1 + F392 * LAM_MAX)  # < 6.53 (with pi < 3.1416)


# ---------------------------------------------------------------- 0. exact constants and pi


@theorem
def the_constants():
    """15*2.04 + 2.04^3 = 39.089664 < 39.2; 4*39.2 = 156.8 <= 157; 157*16 = 2512;
    8*2512*16 = 321536; 49*8 = 392 < 396.01 = 19.9^2."""
    return (
        exact("39089664/1000000") == 15 * C204 + C204**3
        and 15 * C204 + C204**3 < F392
        and exact("1568/10") == 4 * F392
        and 4 * F392 <= 157
        and 157 * 16 == 2512
        and 8 * 2512 * 16 == 321536
        and 49 * 8 == 392
        and exact("39601/100") > 392
    )


@theorem
def pi_is_below_3_1416():
    """chemlean's pi carries a certified bound that settles pi < 3.1416 and pi < 22/7.  The
    former named sorry `sorry_pi_below_3_1416` is therefore discharged by the checker."""
    return show(pi < PI_HI) and show(pi < PI_227)


# ---------------------------------------------------------------- 1. the forcing bound


@theorem
def forcing_bound_upper():
    """|1 - rho| <= 15 lam, 0 < r <= 2.04, |B| <= lam r^2 give f = (1-rho) r + r B <= 39.2 lam."""
    flam, rho, fr, Bf = (unknown(n) for n in ("flam", "rho", "fr", "Bf"))
    with given(
        flam >= 0,
        1 - rho <= 15 * flam,
        rho - 1 <= 15 * flam,
        fr > 0,
        fr <= C204,
        Bf <= flam * fr**2,
        -Bf <= flam * fr**2,
    ):
        f = (1 - rho) * fr + fr * Bf
        return show(
            f <= F392 * flam,
            using=[
                (15 * flam - (1 - rho)) * fr,
                (C204 - fr) * 15 * flam,
                fr * (flam * fr**2 - Bf),
                flam * (C204 - fr) * (C204**2 + C204 * fr + fr**2),
            ],
        )


@theorem
def forcing_bound_lower():
    """The same hypotheses give f >= -39.2 lam (the sign of B both ways is needed)."""
    flam, rho, fr, Bf = (unknown(n) for n in ("flam", "rho", "fr", "Bf"))
    with given(
        flam >= 0,
        1 - rho <= 15 * flam,
        rho - 1 <= 15 * flam,
        fr > 0,
        fr <= C204,
        Bf <= flam * fr**2,
        -Bf <= flam * fr**2,
    ):
        f = (1 - rho) * fr + fr * Bf
        return show(
            -f <= F392 * flam,
            using=[
                (15 * flam - (rho - 1)) * fr,
                (C204 - fr) * 15 * flam,
                fr * (flam * fr**2 + Bf),
                flam * (C204 - fr) * (C204**2 + C204 * fr + fr**2),
            ],
        )


# ---------------------------------------------------------------- 2. the clock error bound


@theorem
def clock_error_is_at_most_157_lambda():
    """|delta| <= 39.2 lam * int_0^tau |sin| <= 39.2 lam * 4 = 156.8 lam <= 157 lam."""
    elam, Eerr = (unknown(n) for n in ("elam", "Eerr"))
    with given(elam >= 0, Eerr >= 0, Eerr <= 4 * F392 * elam):
        return show(Eerr <= 157 * elam, using=[157 * elam - Eerr, 4 * F392 * elam - Eerr])


# ---------------------------------------------------------------- 3. the time bound


@theorem
def total_time_of_one_turn_is_below_6_53():
    """The worst case lambda = 1/1000 (the bound 1 + 39.2 lambda is increasing in lambda, an exact
    polynomial step), evaluated with chemlean's own pi: 2 pi (1 + 39.2/1000) < 6.53 < 7.  No pi
    quote is assumed."""
    return show(2 * pi * (1 + F392 * LAM_MAX) < T653)


@theorem
def the_time_is_monotone_in_lambda():
    """0 <= lambda <= 1/1000 gives 1 + 39.2 lambda <= 1 + 39.2/1000, so the worst case is at the
    endpoint (this is the step that lets the closed comparison above cover every lambda)."""
    tlam = unknown("tlam")
    with given(tlam >= 0, tlam <= LAM_MAX, example=[tlam == 0]):
        return show(1 + F392 * tlam <= 1 + F392 * LAM_MAX, using=[F392 * (LAM_MAX - tlam)])


@theorem
def the_time_bound_is_within_two_hundredths_of_the_constant():
    """6.52 < 2 pi (1 + 39.2/1000) < 6.53: the printed 6.53 is essentially tight (6.52 is not
    enough), and 6.53 < 7 with room to spare."""
    return (
        show(2 * pi * (1 + F392 * LAM_MAX) > T652)
        and show(2 * pi * (1 + F392 * LAM_MAX) < T653)
        and show(2 * pi * (1 + F392 * LAM_MAX) < 7)
    )


@theorem
def continuation_survives_the_weaker_pi_bound():
    """With only pi < 22/7 (Archimedes), 2 pi (1 + 39.2/1000) < 7 still holds, so T* > 2 pi does
    not depend on the sharper pi < 3.1416 used for the printed 6.53."""
    return show(2 * PI_227 * (1 + F392 * LAM_MAX) < 7)


@theorem
def the_two_surrogate_time_bounds():
    """The two rational surrogates: TBOUND_HI = 2*(31416/10000)*(1+39.2/1000) < 6.53 and
    TBOUND_227 = 2*(22/7)*(1+39.2/1000) < 7.  They carry the real inequality pi < surrogate
    into the scalar steps (pi_is_below_3_1416)."""
    return show(TBOUND_HI < T653) and show(TBOUND_227 < 7)


@theorem
def clock_must_reach_a_full_turn():
    """7 = t(T*) and t(tau1) <= 2 pi (1 + 39.2 lam) < 6.53 < 7 with t increasing give T* > 2 pi."""
    tstar, tbound = (unknown(n) for n in ("tstar", "tbound"))
    with given(tstar <= tbound, tbound < T653, example=[tstar == 6, tbound == 6]):
        return show(tstar < 7)


@theorem
def the_axis_time_hit_test():
    """The hit test (3*) in axis time.  With t the inverse clock (strictly increasing), tau_m in
    [0, 2 pi] and t(2 pi) <= 2 pi (1 + 39.2 lam), the hit time t_m := t(tau_m) obeys the scalar
    chain t_m <= t(2 pi) <= TBOUND_HI < 6.53.  This is the clause the consumer
    (r3-k7-clock-anchor-hit-test J1) states as `tm <= 653/100`; the earlier attempt stated the
    clock form (g) in tau only.  TBOUND_HI = 2*(31416/10000)*(1+39.2/1000), and
    pi < 31416/10000 is certified (pi_is_below_3_1416), so the surrogate is sound and 6.53 is
    tight to 0.01 (6.52 is too small, the_time_bound_is_within_two_hundredths_of_the_constant)."""
    tm, t2pi = (unknown(n) for n in ("tm", "t2pi"))
    with given(
        tm <= t2pi,
        t2pi <= TBOUND_HI,
        example=[tm == 0, t2pi == 0],
    ):
        return show(tm < T653, using=[T653 - t2pi])


# ---------------------------------------------------------------- 4. the amplitude identity


@theorem
def amplitude_identity_from_rho_zero():
    """rho(0) = 1, i.e. 2 - usq r0 = r0, and the Lagrange identity y0^2 + s0^2 = r0^2 usq give
    (r0 - 1)^2 + y0^2 = 1 - s0^2."""
    r0, usq, y0, s0 = (unknown(n) for n in ("r0", "usq", "y0", "s0"))
    with given(r0 > 0, 2 - usq * r0 == r0, y0**2 + s0**2 == r0**2 * usq):
        return show((r0 - 1) ** 2 + y0**2 == 1 - s0**2)


@theorem
def lagrange_identity_in_the_plane():
    """(q.u)^2 + (q x u)^2 = |q|^2 |u|^2, an exact polynomial identity in the plane."""
    q1, q2, u1, u2 = (unknown(n) for n in ("q1", "q2", "u1", "u2"))
    with given(example=[q1 == 1, q2 == 2, u1 == 0, u2 == 3]):
        return show(
            (q1 * u1 + q2 * u2) ** 2 + (q1 * u2 - q2 * u1) ** 2 == (q1**2 + q2**2) * (u1**2 + u2**2)
        )


@theorem
def amplitude_is_at_most_one():
    """(r0 - 1)^2 + y0^2 = 1 - s0^2 gives s0^2 <= 1 and e0^2 = 1 - s0^2 <= 1."""
    e0sq, s0sq = (unknown(n) for n in ("e0sq", "s0sq"))
    with given(e0sq == 1 - s0sq, e0sq >= 0, s0sq >= 0, example=[e0sq == 1, s0sq == 0]):
        return show(s0sq <= 1) and show(e0sq <= 1)


# ---------------------------------------------------------------- 5. the polar minimum and (3*)


@theorem
def amplitude_lower_bound_is_minus_e0():
    """k = 1 + a cos + b sin with a^2 + b^2 = e0^2 satisfies a cos + b sin >= -e0 for every angle:
    (a^2 + b^2)(c^2 + s^2) - (a c + b s)^2 = (a s - b c)^2 >= 0 gives (a c + b s)^2 <= e0^2."""
    ka, kb, ke0, kc, ks = (unknown(n) for n in ("ka", "kb", "ke0", "kc", "ks"))
    with given(
        ke0 > 0,
        ka**2 + kb**2 == ke0**2,
        kc**2 + ks**2 == 1,
        example=[ka == 1, kb == 0, ke0 == 1, kc == 1, ks == 0],
    ):
        return show((ka * kc + kb * ks) ** 2 <= ke0**2)


@theorem
def minimum_of_the_gap_is_attained():
    """At the opposite phase the value is 1 - e0: (1 + a c + b s) e0 = e0 - e0^2."""
    kA, kB, kc, ks, ke0 = (unknown(n) for n in ("kA", "kB", "kc", "ks", "ke0"))
    with given(
        ke0 > 0,
        kA**2 + kB**2 == ke0**2,
        kc * ke0 == -kA,
        ks * ke0 == -kB,
        example=[kA == 1, kB == 0, ke0 == 1, kc == -1, ks == 0],
    ):
        return show((1 + kA * kc + kB * ks) * ke0 == ke0 - ke0**2)


@theorem
def minimum_of_the_gap_within_one_turn():
    """r* = k* + delta* with k* = 1 - e0 and delta* <= 157 lam give r* <= 1 - e0 + 157 lam."""
    rstar, kstar, dstar, me0, mlam = (
        unknown(n) for n in ("rstar", "kstar", "dstar", "me0", "mlam")
    )
    with given(rstar == kstar + dstar, kstar == 1 - me0, dstar <= 157 * mlam):
        return show(rstar <= 1 - me0 + 157 * mlam)


@theorem
def hit_test_contrapositive_axis_units():
    """If every gap stays >= d > 0 then the pair gap at t_m is >= d, and it is <= 1 - e0 + 157 lam.
    So d <= 1 - sqrt(1 - |s0|^2) + 157 lam; this is (3*)."""
    dhit, crstar, ce0, clam = (unknown(n) for n in ("dhit", "crstar", "ce0", "clam"))
    with given(dhit > 0, crstar >= dhit, crstar <= 1 - ce0 + 157 * clam):
        return show(dhit <= 1 - ce0 + 157 * clam)


# ---------------------------------------------------------------- 6. the turn-integral arithmetic
# The integrals themselves (int_0^{2 pi} k = 2 pi, int_0^{2 pi} |sin| = 4, and
# int_0^tau (1 - cos) = tau - sin tau <= 2 pi) are instances of the base B in the markdown.  The
# only number they leave is 4, checked as 4 * 39.2 = 156.8 in section 0.  chemlean certifies the
# boundary values sin(0) = 0 and cos(0) = 1 used in the antiderivative evaluation.


@theorem
def trig_values_at_zero():
    """sin(0) = 0 and cos(0) = 1, certified by the checker (the other evaluation points of the
    turn integrals, sin(2 pi) and cos(2 pi), are instances of base B)."""
    return show(sin(0) == 0) and show(cos(0) == 1)


@theorem
def turn_integral_of_the_linear_combination():
    """int_0^{2 pi} (1 + a cos u + b sin u) du = 2 pi: with sin(2 pi) = sin 0 = 0 and
    cos(2 pi) = cos 0 = 1, F(2 pi) - F(0) = 2 pi for F(u) = u + a sin u - b cos u."""
    k_a, k_b, s2, s0, c2, c0, piv = (
        unknown(n) for n in ("k_a", "k_b", "s2", "s0", "c2", "c0", "piv")
    )
    with given(
        s2 == 0,
        s0 == 0,
        c2 == 1,
        c0 == 1,
        example=[k_a == 1, k_b == 1, piv == 6, s2 == 0, s0 == 0, c2 == 1, c0 == 1],
    ):
        return show((piv + k_a * s2 - k_b * c2) - (k_a * s0 - k_b * c0) == piv)


# ------------------------------------------------ 7. the Duhamel and uniqueness algebra
# These check the polynomial part of the Duhamel construction.  The differentiation rule itself
# (the product rule, and putting A' = f cos, Bv' = f sin, s' = c, c' = -s) is base B.


@theorem
def duhamel_g_prime_algebra():
    """g = s A - c Bv with s' = c, c' = -s, A' = f c, Bv' = f s gives g' = c A + s Bv; the two
    cross terms s f c and c f s cancel."""
    s, c, A, Bv, f = (unknown(n) for n in ("s", "c", "A", "Bv", "f"))
    with given(example=[s == 0, c == 1, A == 0, Bv == 0, f == 0]):
        return show(c * A + s * f * c + s * Bv - c * f * s == c * A + s * Bv)


@theorem
def duhamel_g_double_prime_algebra():
    """g'' = -s A + c f c + c Bv + s f s and c^2 + s^2 = 1 give g'' = f - g, g = s A - c Bv."""
    s, c, A, Bv, f = (unknown(n) for n in ("s", "c", "A", "Bv", "f"))
    with given(c**2 + s**2 == 1, example=[s == 0, c == 1, A == 0, Bv == 0, f == 0]):
        return show(-s * A + c * f * c + c * Bv + s * f * s == f - (s * A - c * Bv))


@theorem
def uniqueness_energy_is_constant():
    """w'' = -w and E = w'^2 + w^2 give E' = 2 w' w'' + 2 w w' = 0."""
    wp, w = (unknown(n) for n in ("wp", "w"))
    with given(example=[wp == 1, w == 1]):
        return show(2 * wp * (-w) + 2 * w * wp == 0)


@theorem
def uniqueness_gives_zero():
    """w'^2 + w^2 = 0 with both squares >= 0 over the reals gives w = 0 (and w' = 0)."""
    wp, w = (unknown(n) for n in ("wp", "w"))
    with given(wp**2 + w**2 == 0, wp**2 >= 0, w**2 >= 0, example=[wp == 0, w == 0]):
        return show(w == 0)


# ---------------------------------------------------------------- 8. the assembly glue A1, A2


@theorem
def assembly_A1_time_is_the_integral_of_r():
    """t = Ik + Id, Ik <= 2 pi, Id <= 2 pi M, M = 39.2 lam give t <= 2 pi (1 + 39.2 lam)."""
    t, Ik, Id, lam = (unknown(n) for n in ("t", "Ik", "Id", "lam"))
    with given(
        t == Ik + Id,
        Ik <= 2 * PI_HI,
        Id <= 2 * PI_HI * F392 * lam,
        example=[t == 0, Ik == 0, Id == 0, lam == 0],
    ):
        return show(
            t <= 2 * PI_HI * (1 + F392 * lam),
            using=[2 * PI_HI - Ik, 2 * PI_HI * F392 * lam - Id],
        )


@theorem
def assembly_A2_duhamel_kernel_bound():
    """|f| <= M, S = int_0^tau |sin| <= 4, |Id| <= M S give |Id| <= 4 M = 156.8 lam <= 157 lam."""
    Id, M, S, lam = (unknown(n) for n in ("Id", "M", "S", "lam"))
    with given(
        Id >= 0,
        M >= 0,
        S >= 0,
        S <= 4,
        Id <= M * S,
        F392 * lam >= M,
        example=[Id == 0, M == 0, S == 0, lam == 0],
    ):
        return show(
            Id <= 157 * lam,
            using=[M * (4 - S), (F392 * lam - M) * 4, (157 - 4 * F392) * lam],
        )


# ---------------------------------------------------------------- 9. the anchor conversion glue
# The downstream global floor (sibling leaf h4-k7-clock-direct-global-floor) applies the lemma at a
# forward anchor.  These are its exact scalar steps: they are kept here for the tiling, and are not
# part of the lemma proper.


@theorem
def theta_is_157_a_lam():
    """theta R^3 = 2512 g a^4, lam D^3 = 2 g, 2 D a = R, a > 0 give theta = 157 a lam."""
    a, R, D, lam, g, th = (unknown(n) for n in ("a", "R", "D", "lam", "g", "th"))
    with given(
        a > 0,
        R > 0,
        D > 0,
        lam * D**3 == 2 * g,
        2 * D * a == R,
        th * R**3 == 2512 * g * a**4,
        example=[
            a == 1,
            R == 100,
            D == 50,
            lam == exact("1/62500"),
            g == 1,
            th == exact("157/62500"),
        ],
    ):
        return show(th == 157 * a * lam, using=[a**3 * D**3 * (th - 157 * a * lam), a**3 * D**3])


@theorem
def periapsis_from_the_hit_test():
    """r_m = a r_max >= 1, r_max <= 1 - e0 + 157 lam, theta = 157 a lam give a(1-e0) >= 1-theta."""
    a, e0, rmax, rm, lam, th = (unknown(n) for n in ("a", "e0", "rmax", "rm", "lam", "th"))
    with given(
        a > 0,
        rm == a * rmax,
        rm >= 1,
        rmax <= 1 - e0 + 157 * lam,
        th == 157 * a * lam,
        example=[a == 1, e0 == 0, rmax == 1, rm == 1, lam == 0, th == 0],
    ):
        return show(a * (1 - e0) >= 1 - th, using=[a * (1 - e0 + 157 * lam - rmax)])


@theorem
def the_axis_is_at_least_one_minus_theta():
    """a > 0, e0 >= 0 and a (1 - e0) >= 1 - th give a >= 1 - th."""
    a, e0, th = (unknown(n) for n in ("a", "e0", "th"))
    with given(a > 0, e0 >= 0, a * (1 - e0) >= 1 - th, example=[a == 1, e0 == 0, th == 0]):
        return show(a >= 1 - th, using=[a * e0])


@theorem
def the_energy_floor_from_the_axis_all_theta():
    """2 a w = 1, a >= 1 - th, a >= 1/2, th >= 0 give w <= 1/2 + th, for every th >= 0."""
    a, w, th = (unknown(n) for n in ("a", "w", "th"))
    with given(
        a > 0,
        w > 0,
        2 * a * w == 1,
        a >= exact("1/2"),
        a >= 1 - th,
        th >= 0,
        example=[a == 1, w == exact("1/2"), th == 0],
    ):
        return show(w <= exact("1/2") + th, using=[w * (a - 1 + th), th * w * (2 * a - 1)])


@theorem
def the_axis_is_at_least_one_half():
    """eps = |u|^2/2 - 1/r with r >= 1 gives w = -eps <= 1, so a = 1/(2w) >= 1/2."""
    a, w, r0, usq = (unknown(n) for n in ("a", "w", "r0", "usq"))
    with given(
        a > 0,
        w > 0,
        2 * a * w == 1,
        r0 >= 1,
        usq >= 0,
        w * r0 + usq * r0 / 2 == 1,
        example=[a == 1, w == exact("1/2"), r0 == 1, usq == 1],
    ):
        return show(a >= exact("1/2"), using=[w * (r0 - 1), a * (1 - w)])


@theorem
def the_axis_to_the_fourth_is_at_most_sixteen():
    """0 < a <= 2 gives a^4 <= 16."""
    a = unknown("a")
    with given(a > 0, a <= 2, example=[a == 1]):
        return show(
            a**4 <= 16, using=[(2 - a) * a**3, (2 - a) * a**2 * 2, (2 - a) * a * 4, (2 - a) * 8]
        )


@theorem
def the_periapsis_defect_is_cubic_in_p():
    """th R^3 = 2512 g a^4, a^4 <= 16, c1 <= 2 p R, g, p, c1 > 0 give th c1^3 <= 321536 g p^3."""
    a, R, g, th, p, c1 = (unknown(n) for n in ("a", "R", "g", "th", "p", "c1"))
    with given(
        a > 0,
        a <= 2,
        R > 0,
        g > 0,
        p > 0,
        c1 > 0,
        th >= 0,
        c1 <= 2 * p * R,
        th * R**3 == 2512 * g * a**4,
        example=[a == 1, R == 100, g == 1, th == exact("157/62500"), p == 1, c1 == 1],
    ):
        return show(
            th * c1**3 <= 321536 * g * p**3,
            using=[20096 * g * p**3 * (16 - a**4), th * ((2 * p * R) ** 3 - c1**3)],
        )


@theorem
def the_floor_in_terms_of_c0():
    """th c1^3 <= 321536 g p^3 and w <= 1/2 + th give c1^3 (w - 1/2) <= 321536 g p^3."""
    w, th, g, p, c1 = (unknown(n) for n in ("w", "th", "g", "p", "c1"))
    with given(
        c1 > 0,
        th * c1**3 <= 321536 * g * p**3,
        w <= exact("1/2") + th,
        example=[w == exact("1/2"), th == 0, g == 1, p == 1, c1 == 1],
    ):
        return show(
            c1**3 * (w - exact("1/2")) <= 321536 * g * p**3, using=[c1**3 * (exact("1/2") + th - w)]
        )


@theorem
def the_window_is_below_nineteen_nine():
    """a <= 2 gives W^2 = 49 a^3 <= 392 < 396.01 = (19.9)^2, so W = 7 a^(3/2) < 19.9."""
    a = unknown("a")
    with given(a > 0, a <= 2, example=[a == 1]):
        return show(49 * a**3 < exact("39601/100"), using=[(2 - a) * (49 * a * a + 98 * a + 196)])


@theorem
def the_three_cases_cover_every_time():
    """0 <= t <= T: t + 19.9 <= T, or (T >= 19.9 and t > T - 19.9), or T < 19.9. Exhaustive."""
    t, T = (unknown(n) for n in ("t", "T"))
    with given(t >= 0, t <= T):
        if t + T199 <= T:
            return show(t + T199 <= T)
        elif T >= T199:
            return show(t > T - T199)
        else:
            return show(T < T199)


@theorem
def the_anchor_window_in_case_two_ends_before_T():
    """Case 2: t0 = T - 19.9 >= 0 and W < 19.9 give t0 + W < T, so the anchor has its own window."""
    T, t0, W = (unknown(n) for n in ("T", "t0", "W"))
    with given(T >= T199, t0 == T - T199, W >= 0, W < T199):
        return show(t0 >= 0 and t0 + W < T)


@theorem
def the_floor_at_an_anchor():
    """A1: a > 0, e >= 0, a(1-e) >= 1-th, 0 <= th <= C0 p^3, 2 a w = 1, eps = -w give the floor."""
    a, e, th, w, eps, C0, P3 = (unknown(n) for n in ("a", "e", "th", "w", "eps", "C0", "P3"))
    with given(
        a > 0,
        e >= 0,
        a * (1 - e) >= 1 - th,
        th >= 0,
        th <= C0 * P3,
        exact("1/3") >= C0 * P3,
        w > 0,
        2 * a * w == 1,
        eps == -w,
        example=[
            a == 1,
            e == 0,
            th == 0,
            w == exact("1/2"),
            eps == -exact("1/2"),
            C0 == 0,
            P3 == 0,
        ],
    ):
        return show(eps >= -exact("1/2") - C0 * P3, using=[a * e, w * (a - 1 + th), w * e * a])


@theorem
def case_one_t_is_its_own_anchor():
    """Case 1 (t + 19.9 <= T): anchor t; eps(t) >= -1/2 - C0 p^3 >= -1/2 - C' p^2."""
    et, C0, eta, C, K3, p, Cp = (unknown(n) for n in ("et", "C0", "eta", "C", "K3", "p", "Cp"))
    with given(
        p > 0,
        p <= 1,
        C0 >= 0,
        eta >= 0,
        C >= 0,
        K3 >= 0,
        Cp == C0 + eta + C + T199 * K3,
        et >= -exact("1/2") - C0 * p**3,
        example=[et == 0, C0 == 0, eta == 0, C == 0, K3 == 0, p == 1, Cp == 0],
    ):
        return show(
            et >= -exact("1/2") - Cp * p**2,
            using=[C0 * p**2 * (1 - p), eta * p**2, C * p**2, K3 * p**2],
        )


@theorem
def case_two_anchor_t_minus_19_9():
    """Case 2 (T >= 19.9, t > T-19.9): anchor t0 = T-19.9, eps(t0) >= -1/2 - C0 p^3, drift <= 19.9
    give eps(t) >= -1/2 - (C0 + 19.9 K3) p^3 >= -1/2 - C' p^2."""
    et, e0, C0, eta, C, K3, p, Cp = (
        unknown(n) for n in ("et", "e0", "C0", "eta", "C", "K3", "p", "Cp")
    )
    with given(
        p > 0,
        p <= 1,
        C0 >= 0,
        eta >= 0,
        C >= 0,
        K3 >= 0,
        Cp == C0 + eta + C + T199 * K3,
        e0 >= -exact("1/2") - C0 * p**3,
        et >= e0 - T199 * K3 * p**3,
        example=[et == 0, e0 == 0, C0 == 0, eta == 0, C == 0, K3 == 0, p == 1, Cp == 0],
    ):
        return show(
            et >= -exact("1/2") - Cp * p**2,
            using=[(C0 + T199 * K3) * p**2 * (1 - p), eta * p**2, C * p**2],
        )


@theorem
def case_three_short_prefix_anchor_zero():
    """Case 3 (T < 19.9): anchor 0. eps(0) = E - rho B + Psi >= -1/2 - (eta + C) p^2, drift <= 19.9
    give eps(t) >= -1/2 - (eta + C) p^2 - 19.9 K3 p^3 >= -1/2 - C' p^2."""
    et, e0, E, nrB, Psi, b0, C0, eta, C, K3, p, Cp = (
        unknown(n) for n in ("et", "e0", "E", "nrB", "Psi", "b0", "C0", "eta", "C", "K3", "p", "Cp")
    )
    with given(
        p > 0,
        p <= 1,
        b0 >= 0,
        C0 >= 0,
        eta >= 0,
        C >= 0,
        K3 >= 0,
        Cp == C0 + eta + C + T199 * K3,
        -exact("1/2") - eta * p**2 <= E,
        nrB >= b0 * p**2,
        Psi >= -C * p**2,
        e0 == E + nrB + Psi,
        et >= e0 - T199 * K3 * p**3,
        example=[
            et == 0,
            e0 == 0,
            E == 0,
            nrB == 0,
            Psi == 0,
            b0 == 0,
            C0 == 0,
            eta == 0,
            C == 0,
            K3 == 0,
            p == 1,
            Cp == 0,
        ],
    ):
        return show(
            et >= -exact("1/2") - Cp * p**2,
            using=[b0 * p**2, T199 * K3 * p**2 * (1 - p), C0 * p**2],
        )


# ---------------------------------------------------------------- 10. a consistent instance
# Guards against a vacuous lemma: a circular inner Kepler pair (r0 = 1, |u0| = 1, y0 = 0, s0 = 1)
# has rho(0) = 1, e0 = 0, and satisfies the amplitude identity, the polar minimum, and the
# forcing-bound hypotheses at once.


@theorem
def the_hypotheses_are_consistent():
    """r0 = 1, |u0|^2 = 1, y0 = 0, s0 = 1 give rho(0) = 1, e0^2 = 0, and 1 - e0 + 157 lam >= 1."""
    r0, usq, y0, s0 = exact(1), exact(1), exact(0), exact(1)
    return (
        2 - usq * r0 == r0
        and (r0 - 1) ** 2 + y0**2 == 1 - s0**2
        and 1 - exact(0) + 157 * LAM_MAX >= 1
    )


# ---------------------------------------------------------------- the single assembled theorem


@theorem
def the_sundman_clock_and_its_floor():
    """Every machine-checkable step of the lemma and its downstream global floor, with no sorry."""
    return (
        the_constants()
        and pi_is_below_3_1416()
        and forcing_bound_upper()
        and forcing_bound_lower()
        and clock_error_is_at_most_157_lambda()
        and total_time_of_one_turn_is_below_6_53()
        and the_time_is_monotone_in_lambda()
        and the_time_bound_is_within_two_hundredths_of_the_constant()
        and continuation_survives_the_weaker_pi_bound()
        and the_two_surrogate_time_bounds()
        and clock_must_reach_a_full_turn()
        and the_axis_time_hit_test()
        and amplitude_identity_from_rho_zero()
        and lagrange_identity_in_the_plane()
        and amplitude_is_at_most_one()
        and amplitude_lower_bound_is_minus_e0()
        and minimum_of_the_gap_is_attained()
        and minimum_of_the_gap_within_one_turn()
        and hit_test_contrapositive_axis_units()
        and trig_values_at_zero()
        and turn_integral_of_the_linear_combination()
        and duhamel_g_prime_algebra()
        and duhamel_g_double_prime_algebra()
        and uniqueness_energy_is_constant()
        and uniqueness_gives_zero()
        and assembly_A1_time_is_the_integral_of_r()
        and assembly_A2_duhamel_kernel_bound()
        and theta_is_157_a_lam()
        and periapsis_from_the_hit_test()
        and the_axis_is_at_least_one_minus_theta()
        and the_energy_floor_from_the_axis_all_theta()
        and the_axis_is_at_least_one_half()
        and the_axis_to_the_fourth_is_at_most_sixteen()
        and the_periapsis_defect_is_cubic_in_p()
        and the_floor_in_terms_of_c0()
        and the_window_is_below_nineteen_nine()
        and the_three_cases_cover_every_time()
        and the_anchor_window_in_case_two_ends_before_T()
        and the_floor_at_an_anchor()
        and case_one_t_is_its_own_anchor()
        and case_two_anchor_t_minus_19_9()
        and case_three_short_prefix_anchor_zero()
        and the_hypotheses_are_consistent()
    )


# ---------------------------------------------------------------- negative controls (exact)
# The extremal configuration: D = 4, p = 1/4, r = C1 = c1 = g = 1 has p D = 1 = c1, so the tide
# is 2 and the bound 128 g C1 p^3 / c1^3 is also 2: the constant is sharp there.  2511 is too small
# for the periapsis defect, and 156 is too small for the clock error bound.
_Tm, _g, _r, _D, _C1, _c1, _p = (
    exact(2),
    exact(1),
    exact(1),
    exact(4),
    exact(1),
    exact(1),
    exact("1/4"),
)
assert _Tm * _c1**3 == 128 * _g * _C1 * _p**3 == 2, "the tide constant is 128 = 2 * 4^3"
assert _Tm * _c1**3 > 127 * _g * _C1 * _p**3, "127 is too small: the extremal tide is 2 > 127/64"
assert exact("1568/10") == 4 * F392, "4 * 39.2 = 156.8"
assert 156 * LAM_MAX < 4 * F392 * LAM_MAX, "156 is too small for the clock error bound"
assert T652 < TBOUND_HI < T653 < 7, "axis-time bound 6.53 is tight: 6.52 too small, 7 loose"
_R, _gg, _a = exact(100), exact(1), exact(1)
_th = 2512 * _gg * _a**4 / _R**3
assert _th == exact("2512/1000000"), "theta = 2512 g a^4 / R^3"
assert 157 * _a * (16 * _gg * _a**3 / _R**3) == _th, "theta = 157 a lambda"
assert _th > 2511 * _gg * _a**4 / _R**3, "2511 is too small for the periapsis defect"


# Prints:
#
#     h4-k7-clock-sundman-oscillator: scalar clock and floor checks pass
#
@main
def main():
    print("h4-k7-clock-sundman-oscillator: scalar clock and floor checks pass")
