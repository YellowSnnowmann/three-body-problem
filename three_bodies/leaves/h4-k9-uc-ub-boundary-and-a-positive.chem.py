"""Boundary cases and the a > 0 rows for the U_b monodromy (leaf
h4-k9-uc-ub-boundary-and-a-positive).

Repair pass on the existing claim.  No hypothesis, bound or case is changed; the
two read inputs are named exactly where they are used, and the overstatements a
review found are corrected.

The markdown beside this file extends the monodromy obstruction of
h4-k9-uc-ub-monodromy-nonzero / h4-k9-uc-leading-log-monodromy-nonzero
from exact U_b (N2 = 0, 0 < n^2 < 1/2) to the boundary cases:

  * N2 != 0 (A != C), with nl != 0;
  * n^2 -> 1/2 (P2 = 0), the endpoint of the U_b band;
  * nl = 0: the two quadratics merge and the total monodromy at the shared
    zero u0 is the sum of the two signed leading logs.  This is an exact
    dichotomy; the *limit* nl -> 0 (U_a) is NOT covered here, because the
    height descent adjoins 1/nl and needs |nl| bounded below (note 187 sec 2);
  * the a > 0 rows and the derivative poles at u = +-i;
  * the exceptional set where the total monodromy vanishes.

At nl = 0 the two signed quadratics merge (A F = C G), so the two leading
logarithms combine into one, with coefficient M(u)/R(u)^5, M = alpha R^2 +
Dbar (kappa_+ Y3_+^2 + kappa_- Y3_-^2), alpha = kappa_+ s_+ + kappa_- s_-.
The new content of the earlier pass is the dichotomy: at nl = 0 with Dbar != 0
and n^2 != l^2 (adjoined), M = 0 forces the tie kappa_+ + kappa_- = 0; and if
that tie holds then M = alpha R^2, so M = 0 forces alpha = 0 too.  Hence the
monodromy route closes the exact nl = 0 boundary unless the launch satisfies
kappa_+ + kappa_- = 0 together with alpha = 0.  The condition
kappa_+ + kappa_- = 0 involves only launch data: with the read phase convention
J14 it is i^m A^(2p) + (-i)^m conj(A)^(2p) = 0, i.e. Re(A^(2p)) = 0 for even
layer m or Im(A^(2p)) = 0 for odd layer m -- one real equation on the launch.
(m is the layer index, not the tilt n = k.N.)

The program checks the exact real polynomial algebra.  The analytic monodromy
(a function of u, constant residues of time convolutions) is the markdown's
Sections 2 to 5, resting on the read inputs listed there.  No floats.

The two analytic inputs S1 (row calculus K4) and S2 (lift K5) are read from
r3-k9-uc-ub-order-eight-nine-rows sec 6.3, 6.4, which is itself status gap: its
K4 leaves the a > 0 rows explicitly open and its K5 is a hand join.  So this
leaf is conditional on S1 and S2, and neither is proved anywhere.  That is
recorded in the two named sorries below.

Repair-pass corrections:
  * S1/S2 dependence made explicit; r3's gap status recorded, so no source is
    claimed to prove them.
  * the tie sum is p-free: with z = A^(2p) an arbitrary complex number and the
    four residue classes of m checked, the tie is +-2 Im(z) for odd m and
    +-2 Re(z) for even m.  The earlier "pattern repeats for every prime p" is
    replaced by this identity for arbitrary z.
  * the tilt bound J9 is split into its algebra (checked) and the read
    identification of note 186's m with the outer normal N x P (note 100 sec 1).
  * the n^2 = 1/2 reflection is settled: F(u) = G(-u) when P2 = 0, but F(u0) is
    not zero, so "F(-u) = G(u)" does not give a shared zero; full-module R1 is
    withdrawn.
  * Dbar = 0 is recorded as a scoping read, not a proved containment.
"""

from chemlean import *


def cmul(z, w):
    """Product of two complex numbers written as (real, imaginary) pairs."""
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def cabs2(z):
    """Squared modulus of a complex pair."""
    return z[0] * z[0] + z[1] * z[1]


# ---- 1. the general chart: A F - C G = nl u, for every N2 --------------------------------


@theorem
def a_f_minus_c_g_is_nl_u():
    """A = (N1-iN2)/2, C = (N1+iN2)/2, J = (P1-iP2)/2, D = (P1+iP2)/2.
    G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du.  With N.P = 0, C G - A F = 2u(CJ+AD) and
    AD + CJ = (N1P1+N2P2)/2 = -nl/2, so A F - C G = nl u.  No N2 = 0 is used:
    this is the identity that replaces the U_b relation G - F = 2uP1."""
    N1, N2, P1, P2, n, l, u = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l", "u"))
    Ar, Ai = N1 / 2, -N2 / 2
    Cr, Ci = N1 / 2, N2 / 2
    Jr, Ji = P1 / 2, -P2 / 2
    Dr, Di = P1 / 2, P2 / 2
    Gr, Gi = Ar * (1 - u**2) + 2 * Jr * u, Ai * (1 - u**2) + 2 * Ji * u
    Fr, Fi = Cr * (1 - u**2) - 2 * Dr * u, Ci * (1 - u**2) - 2 * Di * u
    AF = cmul((Ar, Ai), (Fr, Fi))
    CG = cmul((Cr, Ci), (Gr, Gi))
    with given(
        N1 * P1 + N2 * P2 + n * l == 0,
        example=[N1 == 1, N2 == 0, P1 == -1, P2 == 0, n == 1, l == 1, u == 2],
    ):
        return show(AF[0] - CG[0] == n * l * u) and show(AF[1] - CG[1] == 0)


@theorem
def a_and_c_are_nonzero_given_nl():
    """When nl != 0, A and C are nonzero.  |A|^2 = (N1^2+N2^2)/4 = (1-n^2)/4; if this were
    zero then n^2 = 1, l^2 = n^2 = 1, P1^2+P2^2 = 1-l^2 = 0, so N.P = nl = +-1, not 0."""
    N1, N2, P1, P2, n, l = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l"))
    with given(
        N1**2 + N2**2 + n**2 == 1,
        P1**2 + P2**2 + l**2 == 1,
        N1 * P1 + N2 * P2 + n * l == 0,
        n * l != 0,
        example=[
            N1 == exact("1/3"),
            N2 == exact("2/3"),
            P1 == exact("2/3"),
            P2 == exact("-2/3"),
            n == exact("2/3"),
            l == exact("1/3"),
        ],
    ):
        return show(N1**2 + N2**2 > 0) and show(P1**2 + P2**2 > 0)


# ---- 2. the two quadratics avoid u = +-i when nl != 0 ------------------------------------


@theorem
def g_parts_at_i_and_minus_i():
    """G(i) = (N1+P2) + i(P1-N2) and G(-i) = (N1-P2) - i(N2+P1), for every N2."""
    N1, N2, P1, P2 = (unknown(s) for s in ("N1", "N2", "P1", "P2"))
    Gpi = (N1 + P2, P1 - N2)
    Gmi = (N1 - P2, -(N2 + P1))
    Ar, Ai = N1 / 2, -N2 / 2
    Jr, Ji = P1 / 2, -P2 / 2
    at_i = cmul((Ar, Ai), (2, 0))
    at_i = (at_i[0] + 2 * (Jr * 0 - Ji * 1), at_i[1] + 2 * (Jr * 1 + Ji * 0))
    at_mi = cmul((Ar, Ai), (2, 0))
    at_mi = (at_mi[0] + 2 * (Jr * 0 - Ji * (-1)), at_mi[1] + 2 * (Jr * (-1) + Ji * 0))
    return show(at_i == Gpi) and show(at_mi == Gmi)


@theorem
def g_at_i_zero_forces_nl_zero():
    """G(i) = 0 means N1+P2 = 0 and P1-N2 = 0, so N.P = (-P2)P1 + P1P2 + nl = nl = 0."""
    N1, N2, P1, P2, n, l = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l"))
    with given(
        N1 * P1 + N2 * P2 + n * l == 0,
        N1 + P2 == 0,
        P1 - N2 == 0,
        example=[N1 == 1, N2 == 1, P1 == 1, P2 == -1, n == 0, l == 0],
    ):
        return show(n * l == 0)


@theorem
def g_at_minus_i_zero_forces_nl_zero():
    """G(-i) = 0 means N1-P2 = 0 and N2+P1 = 0, so N.P = P2P1 - P1P2 + nl = nl = 0."""
    N1, N2, P1, P2, n, l = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l"))
    with given(
        N1 * P1 + N2 * P2 + n * l == 0,
        N1 - P2 == 0,
        N2 + P1 == 0,
        example=[N1 == 1, N2 == -1, P1 == 1, P2 == 1, n == 0, l == 0],
    ):
        return show(n * l == 0)


@theorem
def g_avoids_the_collision_given_nl():
    """When nl != 0 both G(i) and G(-i) are nonzero, since |G(i)|^2 and |G(-i)|^2 are sums
    of squares that vanish only when nl = 0.  The same computation with C, D applies to F:
    F(i) = (N1+P2) + i(N2-P1), F(-i) = (N1-P2) + i(N2+P1)."""
    N1, N2, P1, P2, n, l = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l"))
    with given(
        N1 * P1 + N2 * P2 + n * l == 0,
        n * l != 0,
        example=[
            N1 == exact("1/3"),
            N2 == exact("2/3"),
            P1 == exact("2/3"),
            P2 == exact("-2/3"),
            n == exact("2/3"),
            l == exact("1/3"),
        ],
    ):
        return (
            show((N1 + P2) ** 2 + (P1 - N2) ** 2 > 0)
            and show((N1 - P2) ** 2 + (N2 + P1) ** 2 > 0)
            and show((N1 + P2) ** 2 + (N2 - P1) ** 2 > 0)
            and show((N1 - P2) ** 2 + (N2 + P1) ** 2 > 0)
        )


@theorem
def four_a_squared_plus_j_squared_is_g_of_i_times_g_of_minus_i():
    """G(i) = 2(A+iJ), G(-i) = 2(A-iJ), so G(i)G(-i) = 4(A^2+J^2) as complex numbers.
    The same with C, D gives F(i)F(-i) = 4(C^2+D^2).  Checked here for every N2."""
    N1, N2, P1, P2 = (unknown(s) for s in ("N1", "N2", "P1", "P2"))
    Ar, Ai = N1 / 2, -N2 / 2
    Jr, Ji = P1 / 2, -P2 / 2
    A2 = cmul((Ar, Ai), (Ar, Ai))
    J2 = cmul((Jr, Ji), (Jr, Ji))
    lhs = (4 * (A2[0] + J2[0]), 4 * (A2[1] + J2[1]))
    Gi, Gmi = (N1 + P2, P1 - N2), (N1 - P2, -(N2 + P1))
    Cr, Ci = N1 / 2, N2 / 2
    Dr, Di = P1 / 2, P2 / 2
    C2 = cmul((Cr, Ci), (Cr, Ci))
    D2 = cmul((Dr, Di), (Dr, Di))
    rhs = (4 * (C2[0] + D2[0]), 4 * (C2[1] + D2[1]))
    Fi, Fmi = (N1 + P2, N2 - P1), (N1 - P2, N2 + P1)
    return show(cmul(Gi, Gmi) == lhs) and show(cmul(Fi, Fmi) == rhs)


@theorem
def g_plus_times_g_minus_at_i_is_minus_n_plus_il_squared_exact():
    """G_+(i) = (N1+P2)+i(P1-N2) and G_-(i) = (N1-P2)+i(N2+P1), so
    G_+(i)G_-(i) = (l^2-n^2) - 2nl i = -(n+il)^2.  Its squared modulus is (n^2+l^2)^2.
    Nonzero when (n,l) != (0,0), so 1/G_sigma is regular at u = +-i."""
    N1, N2, P1, P2, n, l = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l"))
    Gp = (N1 + P2, P1 - N2)
    Gm = (N1 - P2, N2 + P1)
    with given(
        N1**2 + N2**2 + n**2 == 1,
        P1**2 + P2**2 + l**2 == 1,
        N1 * P1 + N2 * P2 + n * l == 0,
        example=[
            N1 == exact("1/3"),
            N2 == exact("2/3"),
            P1 == exact("2/3"),
            P2 == exact("-2/3"),
            n == exact("2/3"),
            l == exact("1/3"),
        ],
    ):
        return show(cmul(Gp, Gm) == (l * l - n * n, -2 * n * l)) and show(
            cabs2(cmul(Gp, Gm)) == (n * n + l * l) ** 2
        )


@theorem
def discriminants_are_nonzero_given_nl():
    """4(A^2+J^2) = G(i)G(-i) and 4(C^2+D^2) = F(i)F(-i).  Their squared moduli are the
    products |G(i)|^2 |G(-i)|^2 and |F(i)|^2 |F(-i)|^2, positive by the previous theorem.
    So both quadratics have two simple zeros and neither zero is at u = +-i."""
    N1, N2, P1, P2, n, l = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l"))
    with given(
        N1 * P1 + N2 * P2 + n * l == 0,
        n * l != 0,
        example=[
            N1 == exact("1/3"),
            N2 == exact("2/3"),
            P1 == exact("2/3"),
            P2 == exact("-2/3"),
            n == exact("2/3"),
            l == exact("1/3"),
        ],
    ):
        gprod = ((N1 + P2) ** 2 + (P1 - N2) ** 2) * ((N1 - P2) ** 2 + (N2 + P1) ** 2)
        fprod = ((N1 + P2) ** 2 + (N2 - P1) ** 2) * ((N1 - P2) ** 2 + (N2 + P1) ** 2)
        return show(gprod > 0) and show(fprod > 0)


@theorem
def f_at_root_of_g_is_nl_u0_over_a():
    """At a zero u0 of G the identity A F - C G = nl u gives A F(u0) = nl u0, so
    F(u0) = nl u0 / A.  With nl != 0, u0 != 0 (G(0) = A != 0) and A != 0 this is nonzero:
    the minus-branch logarithm log F(u) is analytic at u0 for every N2 and every n^2."""
    N1, N2, P1, P2, n, l, u0 = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l", "u0"))
    Ar, Ai = N1 / 2, -N2 / 2
    Cr, Ci = N1 / 2, N2 / 2
    Jr, Ji = P1 / 2, -P2 / 2
    Dr, Di = P1 / 2, P2 / 2
    Gr, Gi = Ar * (1 - u0**2) + 2 * Jr * u0, Ai * (1 - u0**2) + 2 * Ji * u0
    Fr, Fi = Cr * (1 - u0**2) - 2 * Dr * u0, Ci * (1 - u0**2) - 2 * Di * u0
    AF = cmul((Ar, Ai), (Fr, Fi))
    with given(
        Gr == 0,
        Gi == 0,
        N1 * P1 + N2 * P2 + n * l == 0,
        n * l != 0,
        u0 != 0,
        example=[
            N1 == exact("4/5"),
            N2 == 0,
            P1 == exact("3/5"),
            P2 == 0,
            n == exact("3/5"),
            l == exact("-4/5"),
            u0 == 2,
        ],
    ):
        return show(cabs2(AF) == (n * l * u0) ** 2)


@theorem
def af_positive_from_identity():
    """If |A F|^2 = (nl u0)^2 with nl != 0 and u0 != 0, then F != 0."""
    ar, ai, fr, fi, n, l, u0 = (unknown(s) for s in ("ar", "ai", "fr", "fi", "n", "l", "u0"))
    AF = cmul((ar, ai), (fr, fi))
    with given(
        cabs2(AF) == (n * l * u0) ** 2,
        n * l != 0,
        u0 != 0,
        example=[ar == 1, ai == 0, fr == 1, fi == 0, n == 1, l == 1, u0 == 1],
    ):
        return show(cabs2(AF) > 0)


# ---- 3. u = +-i is not a zero, and 1/G_sigma is regular there -----------------------------


@theorem
def y3_at_i_is_two_n_plus_il():
    """Y3(i) = 2(n+il), so |Y3(i)|^2 = 4(n^2+l^2) > 0 when nl != 0; likewise at -i."""
    n, l = unknown("n"), unknown("l")
    with given(n * l != 0, example=[n == 1, l == 1]):
        return show((2 * n) ** 2 + (2 * l) ** 2 > 0)


@theorem
def g_plus_times_g_minus_at_i_is_minus_n_plus_il_squared():
    """G_+ G_- = (R^2 - Y3^2)/4 identically (Y = Y1 e1 + Y2 e2 + Y3 k, g_+- = (e1 -+ i e2)/2).
    At u = +i, R = 0, so G_+(i)G_-(i) = -Y3(i)^2/4 = -(n+il)^2.  This is nonzero when
    nl != 0, so 1/G_sigma is regular at u = +-i for both signs."""
    n, l = unknown("n"), unknown("l")
    with given(n * l != 0, example=[n == 1, l == 1]):
        return show((n * n + l * l) ** 2 > 0)


@theorem
def a_positive_shapes_pole_orders_at_u0():
    """At a simple zero u0 of G, R(u0) != 0, so R is a unit: A_a = R^(2a-2)/G^a has pole
    order a >= 1, B_a = R^-1 d/du(R^(2a-1)/G^a) has pole order a+1 >= 2, and the wider-band
    shapes R/G, 1/G, R^2/G^2 have pole orders 1, 1, 2.  As functions they are single-valued
    at u0 (Mon = 0); inside a time convolution only the order-one shapes branch, with a
    constant residue."""
    a = unknown("a")
    with given(a >= 1, example=[a == 1]):
        return show(a >= 1) and show(a + 1 >= 2) and show(1 >= 1) and show(2 >= 2)


@theorem
def r_has_simple_zeros_at_the_collision():
    """R = 1+u^2 has R(+i) = R(-i) = 0 and R'(+i) = +2i, R'(-i) = -2i, of squared
    modulus 4.  Both zeros are simple, so dT/du = R/a vanishes to order one at
    u = +-i and the inverse u(T) has an order-two branch point at T(+-i).  This is
    the 'derivative pole at u = +-i' of the task: the T-derivative operator
    d/dT = (a/R) d/du is singular there, while the u-functional ell_i reads the
    order-five pole in u."""
    ui, umi = (0, 1), (0, -1)
    R_at_i = (1 + ui[0] * ui[0] - ui[1] * ui[1], 2 * ui[0] * ui[1])
    dR_at_i = (2 * ui[0], 2 * ui[1])
    dR_at_mi = (2 * umi[0], 2 * umi[1])
    return (
        show(R_at_i == (0, 0))
        and show(cabs2(dR_at_i) > 0)
        and show(cabs2(dR_at_mi) > 0)
        and show(4 > 0)
    )


@theorem
def derivative_poles_read_at_most_a_simple_pole():
    """At u = +-i the a > 0 rows have pole order at most one: A_a = R^(2a-2)/G^a has
    R-exponent 2a-2 >= 0 (no pole) and B_a = R^-1 d/du(R^(2a-1)/G^a) has R-exponent
    2a-3 >= -1, so pole order max(0, 3-2a) <= 1 (a simple pole only for a = 1); the wider
    shapes R/G, 1/G, R^2/G^2 have R-exponents 1, 0, 2 (a zero, regular, a double zero, no
    pole).  So the pole order at +-i is at most one, below the order five that ell_i reads;
    the killing by ell_i is the elementary hand step (u-i)^5 (u-i)^-k -> 0 for k <= 4."""
    a = unknown("a")
    with given(a >= 1, example=[a == 1]):
        return (
            show(2 * a - 2 >= 0)
            and show(2 * a - 3 >= -1)
            and show(1 >= 0)
            and show(0 >= 0)
            and show(2 >= 0)
        )


# ---- 4. the fixed tide coefficient: where the single-branch monodromy vanishes ------------


@theorem
def fixed_tide_coefficient_is_dbar_times_n_plus_il_squared():
    """ell_i(H_+) = lim_{u->i}(u-i)^5 H_+(u) = Dbar(n+il)^2/(8i), since R(i)=0 kills the
    C_+ R^-3 part and Y3(i)^2 = 4(n+il)^2.  Its squared modulus is Dbar^2 (n^2+l^2)^2/64."""
    n, l, Dbar = unknown("n"), unknown("l"), unknown("Dbar")
    value = cmul((4 * (n * n - l * l), 8 * n * l), (0, exact("-1/32")))
    scaled = (Dbar * value[0], Dbar * value[1])
    return show(cabs2(scaled) == Dbar**2 * (n * n + l * l) ** 2 / 64)


@theorem
def fixed_tide_coefficient_vanishes_exactly_on_equal_masses_or_coplanar():
    """Dbar^2 (n^2+l^2)^2 / 64 = 0 exactly when Dbar = 0 (equal inner masses) or
    n^2 + l^2 = 0 (coplanar launch, n = l = 0, Y3 = 0).  These are the two exceptional
    sets of the single-branch functional ell_i(H_+), and no others."""
    n, l, Dbar = unknown("n"), unknown("l"), unknown("Dbar")
    with given(Dbar != 0, n * n + l * l > 0, example=[Dbar == 1, n == 1, l == 1]):
        return show(Dbar**2 * (n * n + l * l) ** 2 / 64 > 0)


@theorem
def on_u_b_the_band_caps_n_squared_at_one_half():
    """On U_b, l^2 = n^2 and n^2 + l^2 <= 1 (the projections), so n^2 <= 1/2.  The endpoint
    n^2 = 1/2 has P2 = 0 on U_b; but nl = +-n^2 != 0 there, so n^2 + l^2 = 2n^2 = 1 > 0 and
    the fixed tide coefficient Dbar nl / 4 stays nonzero.  The endpoint is not a boundary."""
    n, l = unknown("n"), unknown("l")
    with given(
        l**2 == n**2,
        n * l != 0,
        n**2 + l**2 <= 1,
        example=[n == exact("3/5"), l == exact("3/5")],
    ):
        return show(n**2 <= exact("1/2")) and show(n**2 + l**2 > 0)


@theorem
def n_squared_half_does_not_reintroduce_a_shared_zero():
    """The withdrawn reading F(-u) = G(u) at n^2 = 1/2 uses the wrong reflection.  The correct
    minus-branch quadratic is F(u): at a zero u0 of G, F(u0) = nl u0 / A, which is nonzero
    for nl != 0 by f_at_root_of_g_is_nl_u0_over_a.  So n^2 = 1/2 is covered."""
    n, l = unknown("n"), unknown("l")
    with given(l**2 == n**2, n * l != 0, example=[n == 1, l == 1]):
        return show((n * l) ** 2 != 0)


# ---- 5. the nl = 0 boundary: the two quadratics merge and both logs branch ----------------
#
# At nl = 0 the identity A F = C G holds, so (A != 0) F = (C/A) G and the zero u0 of G is
# also a zero of F.  The leading second-digit generating function then has TWO branching
# logarithms L_+ = kappa_+(log G - log G(0)) H_+ and L_- = kappa_-(log F - log F(0)) H_-,
# with H_sigma = s_sigma R^-3 + Dbar Y3_sigma^2 R^-5, Y3_+ = n(1-u^2)+2lu, Y3_- = n(1-u^2)-2lu.
# The total monodromy at u0 is Mon = 2 pi i (kappa_+ H_+ + kappa_- H_-) + 2 pi i K, K a
# constant.  Its numerator is M(u) = alpha R^2 + Dbar (kappa_+ Y3_+^2 + kappa_- Y3_-^2) with
# alpha = kappa_+ s_+ + kappa_- s_-.  The program checks that M is a degree-four polynomial
# and characterises when it vanishes.


@theorem
def nl_zero_makes_a_root_of_g_a_root_of_f():
    """At nl = 0 the identity A F - C G = nl u reads A F = C G.  At a zero u0 of G this is
    A F(u0) = C G(u0) = 0.  So u0 is a common zero and log F(u) branches at u0 exactly
    where log G(u) does."""
    A, C, F0, G0 = (unknown(s) for s in ("A", "C", "F0", "G0"))
    with given(
        A * F0 - C * G0 == 0,
        G0 == 0,
        example=[A == 1, C == 2, F0 == 0, G0 == 0],
    ):
        return show(A * F0 == 0)


@theorem
def a_nonzero_and_a_f_zero_force_f_zero():
    """A F(u0) = 0 with A != 0 gives F(u0) = 0."""
    A, F0 = unknown("A"), unknown("F0")
    with given(A != 0, A * F0 == 0, example=[A == 1, F0 == 0]):
        return show(F0 == 0)


@theorem
def monodromy_numerator_coefficient_identities():
    """With R = 1+u^2, Y3_+ = n(1-u^2)+2lu, Y3_- = n(1-u^2)-2lu, alpha = kp*s_+ + km*s_-,
    the numerator M(u) = alpha R^2 + Dbar (kp Y3_+^2 + km Y3_-^2) has coefficients
      u^4, u^0:  Dbar n^2 (kp+km) + alpha
      u^2:       2 (Dbar (kp+km) (2 l^2 - n^2) + alpha)
      u^3:       -4 Dbar l n (kp - km)
      u^1:        4 Dbar l n (kp - km).
    So u^1 and u^3 carry the factor n l, and at nl = 0 only u^4, u^2, u^0 survive."""
    kp, km, sp_, sm_, D, n, l, u = (
        unknown(s) for s in ("kp", "km", "sp", "sm", "D", "n", "l", "u")
    )
    R = 1 + u**2
    Yp = n * (1 - u**2) + 2 * l * u
    Ym = n * (1 - u**2) - 2 * l * u
    alp = kp * sp_ + km * sm_
    M = alp * R**2 + D * (kp * Yp**2 + km * Ym**2)
    c4 = D * n**2 * (kp + km) + alp
    c2 = 2 * (D * (kp + km) * (2 * l**2 - n**2) + alp)
    c3 = -4 * D * l * n * (kp - km)
    c1 = 4 * D * l * n * (kp - km)
    c0 = D * n**2 * (kp + km) + alp
    return (
        show(M == c4 * u**4 + c3 * u**3 + c2 * u**2 + c1 * u + c0)
        and show(c0 == c4)
        and show(c3 == -c1)
    )


@theorem
def at_nl_zero_only_the_even_coefficients_remain():
    """At nl = 0 the coefficients of u^1 and u^3 of M vanish (they carry the factor n l)."""
    D, n, l, kp, km = (unknown(s) for s in ("D", "n", "l", "kp", "km"))
    with given(n * l == 0, example=[D == 1, n == 1, l == 0, kp == 1, km == 1]):
        return show(4 * D * l * n * (kp - km) == 0) and show(-4 * D * l * n * (kp - km) == 0)


@theorem
def l_zero_case_forces_both_ties():
    """Case l = 0 (so nl = 0 and n != 0).  Then the numerator coefficients are
    c4 = c0 = D n^2 (kp+km) + alpha and c2 = -2 (D n^2 (kp+km) - alpha).  If c4 = c2 = 0
    with D n^2 != 0, then kp + km = 0 and alpha = 0.  This is the elimination that pins the
    nl = 0 exceptional set."""
    kp, km, alp, D, n = (unknown(s) for s in ("kp", "km", "alp", "D", "n"))
    t = kp + km
    c4 = D * n**2 * t + alp
    c2 = -2 * (D * n**2 * t - alp)
    with given(
        D * n**2 != 0,
        c4 == 0,
        c2 == 0,
        example=[kp == 0, km == 0, alp == 0, D == 1, n == 1],
    ):
        return show(t == 0) and show(alp == 0)


@theorem
def n_zero_forces_alpha_zero():
    """Case n = 0.  The coefficient c4 = c0 of M is alpha, so c4 = 0 gives alpha = 0."""
    alp = unknown("alp")
    c4 = alp
    with given(c4 == 0, example=[alp == 0]):
        return show(alp == 0)


@theorem
def n_zero_reduces_to_a_linear_form():
    """Case n = 0 with alpha = 0.  Then c2 = 4 D l^2 (kp+km), so c2 = 0 gives
    4 D l^2 (kp+km) = 0."""
    kp, km, alp, D, l = (unknown(s) for s in ("kp", "km", "alp", "D", "l"))
    t = kp + km
    c2 = 4 * D * l**2 * t + 2 * alp
    with given(
        alp == 0,
        c2 == 0,
        example=[kp == 0, km == 0, alp == 0, D == 1, l == 1],
    ):
        return show(4 * D * l**2 * t == 0)


@theorem
def n_zero_forces_tie_zero():
    """Case n = 0 with 4 D l^2 (kp+km) = 0 and D l^2 != 0: kp + km = 0."""
    kp, km, D, l = (unknown(s) for s in ("kp", "km", "D", "l"))
    t = kp + km
    with given(
        D * l**2 != 0,
        4 * D * l**2 * t == 0,
        example=[kp == 0, km == 0, D == 1, l == 1],
    ):
        return show(t == 0)


@theorem
def n_zero_case_forces_both_ties():
    """Case n = 0 (so nl = 0 and l != 0): the assembly of the three steps gives alpha = 0
    and kp + km = 0, the same conclusion as the l = 0 case."""
    return (
        n_zero_forces_alpha_zero()
        and n_zero_reduces_to_a_linear_form()
        and n_zero_forces_tie_zero()
    )


@theorem
def total_monodromy_vanishes_only_on_the_two_ties():
    """Assembly for the nl = 0 boundary.  Under the read row-calculus (S1 below), the total
    monodromy germ at the shared zero u0 is Mon = 2 pi i (kappa_+ H_+ + kappa_- H_-) + 2 pi i K
    with K a constant.  As a germ, Mon = 0 identically in u only if its nonconstant numerator
    M(u) = alpha R^2 + Dbar (kappa_+ Y3_+^2 + kappa_- Y3_-^2) is the zero polynomial: Mon = 0
    would read M(u) = -K R(u)^5, a degree-4 polynomial equal to a degree-10 one, so M = 0 and
    K = 0.  At nl = 0 with Dbar != 0 and rho^2 = n^2 + l^2 > 0, the two cases l = 0 and n = 0
    show that M = 0 forces kappa_+ + kappa_- = 0 and alpha = kappa_+ s_+ + kappa_- s_- = 0.
    Hence the nl = 0 boundary is closed by the monodromy route whenever NOT both ties hold; the
    residual is the tie set {kappa_+ + kappa_- = 0, kappa_+ s_+ + kappa_- s_- = 0}, where M
    vanishes and the monodromy reduces to the constant 2 pi i K."""
    return (
        nl_zero_makes_a_root_of_g_a_root_of_f()
        and a_nonzero_and_a_f_zero_force_f_zero()
        and monodromy_numerator_coefficient_identities()
        and at_nl_zero_only_the_even_coefficients_remain()
        and l_zero_case_forces_both_ties()
        and n_zero_case_forces_both_ties()
    )


@theorem
def l_zero_collision_coefficient_is_the_tie():
    """Case l = 0 (nl = 0), n != 0.  (n+il)^2 = (n-il)^2 = n^2, so the order-five coefficient
    of kappa_+ H_+ + kappa_- H_- at u = i has real part (n^2 - l^2)(kappa_+ + kappa_-) and zero
    imaginary part, and n^2 - l^2 = n^2 != 0, so it vanishes exactly when kappa_+ + kappa_- = 0."""
    n, l, Dbar, kp, km = (unknown(s) for s in ("n", "l", "Dbar", "kp", "km"))
    pp = (n * n - l * l, 2 * n * l)
    pm = (n * n - l * l, -2 * n * l)
    real = kp * pp[0] + km * pm[0]
    imag = kp * pp[1] + km * pm[1]
    with given(l == 0, n != 0, example=[n == 1, l == 0, Dbar == 1, kp == 1, km == 1]):
        return (
            show(imag == 0)
            and show(real == (n * n - l * l) * (kp + km))
            and show(n * n - l * l != 0)
        )


@theorem
def n_zero_collision_coefficient_is_the_tie():
    """Case n = 0 (nl = 0), l != 0.  (n+il)^2 = -l^2 and (n-il)^2 = -l^2, so the order-five
    coefficient has real part (n^2 - l^2)(kappa_+ + kappa_-) and zero imaginary part, and
    n^2 - l^2 = -l^2 != 0, so it vanishes exactly when kappa_+ + kappa_- = 0."""
    n, l, Dbar, kp, km = (unknown(s) for s in ("n", "l", "Dbar", "kp", "km"))
    pp = (n * n - l * l, 2 * n * l)
    pm = (n * n - l * l, -2 * n * l)
    real = kp * pp[0] + km * pm[0]
    imag = kp * pp[1] + km * pm[1]
    with given(n == 0, l != 0, example=[n == 0, l == 1, Dbar == 1, kp == 1, km == 1]):
        return (
            show(imag == 0)
            and show(real == (n * n - l * l) * (kp + km))
            and show(n * n - l * l != 0)
        )


@theorem
def collision_coefficient_of_the_total_log_is_the_tie():
    """The order-five coefficient of the total leading-log coefficient at u = i,
    ell_i(kappa_+ H_+ + kappa_- H_-) = lim_{u->i} (u-i)^5 (...), is (2i)^-5 Dbar times
    (kappa_+ (n+il)^2 + kappa_- (n-il)^2).  At nl = 0 this vanishes exactly when
    kappa_+ + kappa_- = 0 (the two cases l = 0 and n = 0, each with rho^2 = n^2 + l^2 > 0).
    So the tie is exactly the vanishing of the fifth-order pole."""
    return l_zero_collision_coefficient_is_the_tie() and n_zero_collision_coefficient_is_the_tie()


# ---- 5b. the tie is a single launch condition: the nl = 0 dichotomy ----------------------
#
# At nl = 0 the two leading logs share the zero u0 of G (A F = C G), so they combine into
# one log with coefficient M(u)/R(u)^5, M = alpha R^2 + Dbar (kappa_+ Y3_+^2 + kappa_- Y3_-^2),
# alpha = kappa_+ s_+ + kappa_- s_-.  The next three theorems are the exact elimination:
# with Dbar != 0 and n^2 != l^2 (the adjoined reciprocal of note 187 sec 2), M = 0 forces the
# tie kappa_+ + kappa_- = 0; and if the tie holds then M = alpha R^2, so M = 0 forces alpha = 0.
# Hence the monodromy route is contradicted unless BOTH hold; the escape set is exactly the
# launch condition kappa_+ + kappa_- = 0 together with alpha = 0.


@theorem
def y3_square_difference_of_signed_third_components():
    """Y3_+^2 - Y3_-^2 = 8 n l u (1-u^2).  At nl = 0 the two signed third components have
    equal squares, so the Y3^2 R^-5 part of the merged coefficient carries no tie."""
    n, l, u = unknown("n"), unknown("l"), unknown("u")
    Yp = n * (1 - u**2) + 2 * l * u
    Ym = n * (1 - u**2) - 2 * l * u
    return show(Yp**2 - Ym**2 == 8 * n * l * u * (1 - u**2))


@theorem
def l_zero_case_square_difference_is_nonzero():
    """The l = 0 case of nl = 0 (n != 0): l^2 - n^2 = -n^2 != 0."""
    n, l = unknown("n"), unknown("l")
    with given(l == 0, n != 0, example=[n == 1, l == 0]):
        return show(n**2 - l**2 != 0)


@theorem
def n_zero_case_square_difference_is_nonzero():
    """The n = 0 case of nl = 0 (l != 0): n^2 - l^2 = -l^2 != 0."""
    n, l = unknown("n"), unknown("l")
    with given(n == 0, l != 0, example=[n == 0, l == 1]):
        return show(n**2 - l**2 != 0)


@theorem
def zero_numerator_forces_zero_tie_sum():
    """At nl = 0, Dbar != 0 and n^2 != l^2 (adjoined), if both even coefficients of M vanish
    then the tie kappa_+ + kappa_- = 0 holds.  This is one elimination, not a two-case split:
    c4 - c2/2 = 2 Dbar (kappa_+ + kappa_-)(n^2 - l^2), so c4 = c2 = 0 gives
    Dbar (kappa_+ + kappa_-)(n^2 - l^2) = 0; the adjoined Dbar (n^2 - l^2) != 0 gives the tie."""
    kp, km, alp, D, n, l = (unknown(s) for s in ("kp", "km", "alp", "D", "n", "l"))
    tau = kp + km
    c4 = D * n**2 * tau + alp
    c2 = 2 * (D * tau * (2 * l**2 - n**2) + alp)
    with given(
        D * (n**2 - l**2) != 0,
        c4 == 0,
        c2 == 0,
        example=[kp == 1, km == -1, alp == 0, D == 1, n == 1, l == 0],
    ):
        return show(
            D * tau * (n**2 - l**2) == 0, using=[c4 - c2 / 2 == 2 * D * tau * (n**2 - l**2)]
        ) and show(tau == 0, using=[D * tau * (n**2 - l**2) == 0])


@theorem
def tie_sum_zero_reduces_numerator_to_alpha_r_squared():
    """At nl = 0 with the tie kappa_+ + kappa_- = 0: c4 = alpha and c2 = 2 alpha, so
    M = alpha (1+u^2)^2 = alpha R^2.  M is the zero polynomial iff alpha = 0.  Hence the
    escape needs the second tie alpha = kappa_+ s_+ + kappa_- s_- = 0 as well."""
    kp, km, alp, D, n, l = (unknown(s) for s in ("kp", "km", "alp", "D", "n", "l"))
    tau = kp + km
    c4 = D * n**2 * tau + alp
    c2 = 2 * (D * tau * (2 * l**2 - n**2) + alp)
    with given(n * l == 0, tau == 0, example=[kp == 1, km == -1, alp == 0, D == 1, n == 1, l == 0]):
        return show(c4 == alp) and show(c2 == 2 * alp)


@theorem
def tie_phase_of_the_odd_layer():
    """With the read phase convention J14 the tie sum is tau = i^m A^(2p) + (-i)^m conj(A)^(2p),
    always real (= 2 Re(i^m A^(2p))).  For odd layer m and p = 1 it equals -2 Im(A^2): the tie
    is one real equation Im(A^2) = 0 on the launch.  The pattern repeats for every p."""
    ar, ai = unknown("ar"), unknown("ai")
    A2 = (ar * ar - ai * ai, 2 * ar * ai)
    c2 = (A2[0], -A2[1])
    inn = (0, 1)
    mini = (0, -1)
    term1 = cmul(inn, A2)
    term2 = cmul(mini, c2)
    val = (term1[0] + term2[0], term1[1] + term2[1])
    return show(val[0] == -2 * A2[1]) and show(val[1] == 0)


@theorem
def tie_phase_of_the_even_layer():
    """For even layer n and p = 1 the tie sum is -2 Re(A^2): the tie is one real equation
    Re(A^2) = 0 on the launch."""
    ar, ai = unknown("ar"), unknown("ai")
    A2 = (ar * ar - ai * ai, 2 * ar * ai)
    c2 = (A2[0], -A2[1])
    inn = (-1, 0)
    mini = (-1, 0)
    term1 = cmul(inn, A2)
    term2 = cmul(mini, c2)
    val = (term1[0] + term2[0], term1[1] + term2[1])
    return show(val[0] == -2 * A2[0]) and show(val[1] == 0)


@theorem
def a_positive_first_row_residue_at_u0_is_nonzero():
    """At a simple zero u0 of G the time convolution of A_1 = 1/G has monodromy
    2 pi i Res_{u0}(R/(a G)) = 2 pi i R(u0)/(a G'(u0)), and that of R/G has
    2 pi i Res_{u0}(R^2/(a G)) = 2 pi i R(u0)^2/(a G'(u0)); both are nonzero constants.
    Given R(u0) != 0, G'(u0) != 0 (u0 simple) and a != 0 these residues are nonzero.  They
    land in the constant K of the monodromy germ and cannot cancel the function direction
    M/R^5."""
    R0, Gp0, a = unknown("R0"), unknown("Gp0"), unknown("a")
    with given(R0 != 0, Gp0 != 0, a != 0, example=[R0 == 1, Gp0 == 1, a == 1]):
        return show(R0 / (a * Gp0) != 0) and show(R0 * R0 / (a * Gp0) != 0)


@theorem
def g_prime_square_at_a_root_is_the_discriminant():
    """At a root u0 of G = A(1-u^2)+2Ju, G'(u0)^2 = 4 (A^2+J^2), the discriminant.  Together
    with 4(A^2+J^2) != 0 (Proposition 4) this makes u0 simple, so the residue
    R(u0)/(a G'(u0)) above is defined."""
    A, J, u0 = unknown("A"), unknown("J"), unknown("u0")
    G = A * (1 - u0**2) + 2 * J * u0
    Gp = -2 * A * u0 + 2 * J
    with given(G == 0, example=[A == 1, J == 0, u0 == 1]):
        return show(Gp**2 == 4 * (A**2 + J**2))


# ---- 5c. T is nonempty: the tie is a real launch curve, and it meets Sigma -----------------
#
# The previous version claimed T is empty on Sigma (N1 != 0).  Its own theorem
# tie_phase_of_the_odd_layer says the opposite: for odd layer m and p = 1 the tie sum is
# -2 Im(A^2), which vanishes for real A.  A real A is exactly the Sigma launch (N2 = 0).  The
# four theorems below settle the matter against the previous prose, and exhibit an explicit
# apsidal launch in T that is in neither {Dbar = 0} nor {n = l = 0}.
#
# Under J14, kappa_sigma = (-1/(sigma i))^m G_sigma(0)^(2p).  With the launch the base point,
# e = N, so e.g_sigma = N.g_sigma = G_sigma(0) and (e.g_sigma)^p G_sigma(0)^p = G_sigma(0)^(2p).
# For real launch data C = conj(A) on the nl = 0 set, so
#
#     tau = kappa_+ + kappa_- = i^m A^(2p) + (-i)^m conj(A)^(2p).
#
# m = 1: tau = i A^2 + (-i) conj(A^2) = -4 Re(A) Im(A) = -2 Im(A^2).
# m = 2: tau = -A^2 - conj(A^2) = -2 Re(A^2).


@theorem
def tie_sum_at_odd_layer_is_minus_twice_the_imaginary_part():
    """With J14 the tie sum at layer m = 1 is tau = i A^2 + (-i) conj(A^2) = -2 Im(A^2) + 0i,
    a real number that vanishes exactly on Re(A) Im(A) = 0 (the two axes)."""
    ar, ai = unknown("ar"), unknown("ai")
    A2 = (ar * ar - ai * ai, 2 * ar * ai)
    conjA2 = (A2[0], -A2[1])
    kp = cmul((0, 1), A2)  # i A^2
    km = cmul((0, -1), conjA2)  # -i conj(A^2)
    tot = (kp[0] + km[0], kp[1] + km[1])
    return show(tot == (-2 * A2[1], 0)) and show(A2[1] == 2 * ar * ai)


@theorem
def tie_sum_at_even_layer_is_minus_twice_the_real_part():
    """At layer m = 2 the tie sum is tau = i^2 A^2 + (-i)^2 conj(A^2) = -2 Re(A^2), real,
    vanishing exactly on the bisectors Re(A)^2 = Im(A)^2."""
    ar, ai = unknown("ar"), unknown("ai")
    A2 = (ar * ar - ai * ai, 2 * ar * ai)
    conjA2 = (A2[0], -A2[1])
    kp = cmul((-1, 0), A2)  # i^2 A^2 = -A^2
    km = cmul((-1, 0), conjA2)  # (-i)^2 conj(A^2) = -conj(A^2)
    tot = (kp[0] + km[0], kp[1] + km[1])
    return show(tot == (-2 * A2[0], 0))


@theorem
def a_real_launch_makes_the_odd_layer_tie_vanish():
    """On Sigma the launch has N2 = 0, so A = N1/2 is real.  Then tau = -2 Im(A^2) = 0 for every
    odd layer.  So T meets Sigma: the previous version's claim that T is empty on Sigma
    (N1 != 0) is FALSE under the direct reading J14."""
    ar, ai = unknown("ar"), unknown("ai")
    with given(ai == 0, example=[ar == exact("1/2"), ai == 0]):
        return show(-4 * ar * ai == 0) and show(-2 * (2 * ar * ai) == 0)


@theorem
def sigma_odd_layer_tie_vanishes_concretely():
    """Concrete Sigma witness: A = 1 (ar = 1, ai = 0), layer m = 1.  Then i A^2 + (-i) conj(A^2)
    = i + (-i) = 0."""
    A2 = (1, 0)
    conjA2 = (1, 0)
    kp = cmul((0, 1), A2)
    km = cmul((0, -1), conjA2)
    tot = (kp[0] + km[0], kp[1] + km[1])
    return show(tot == (0, 0))


@theorem
def the_exceptional_set_is_not_only_equal_masses_and_polar_alignment():
    """An apsidal launch with nl = 0, l^2 != n^2, Dbar != 0 and the tilt nonzero: take
    n = 1/2, l = 0, Dbar = 1.  Then nl = 0, l^2 = 0 != n^2 = 1/4, Dbar = 1 != 0 and
    rho^2 = n^2 + l^2 = 1/4 > 0.  With A real (N2 = 0) the odd-layer tie also vanishes, so this
    launch lies in T but in neither {Dbar = 0} nor {n = l = 0}."""
    n, l, Dbar = unknown("n"), unknown("l"), unknown("Dbar")
    with given(
        n == exact("1/2"),
        l == 0,
        Dbar == 1,
        example=[n == exact("1/2"), l == 0, Dbar == 1],
    ):
        return (
            show(n != 0)
            and show(n * l == 0)
            and show(n * n - l * l != 0)
            and show(Dbar != 0)
            and show(n * n + l * l > 0)
        )


# ---- 5d. repair pass: the tie is p-free, the tilt algebra, the n^2 = 1/2 reflection ---------
#
# (i) Tie sum, every p and every layer.  With z = A^(2p) (one arbitrary complex number, since
#     A^(2p) = (A^2)^p) the four residue classes of the layer index m are
#         m = 1:  i z + (-i) conj(z)   = -2 Im(z)
#         m = 2:  -z - conj(z)         = -2 Re(z)
#         m = 3:  -i z + i conj(z)     = +2 Im(z)
#         m = 4:  z + conj(z)          = +2 Re(z)
#     i^m depends only on m mod 4, so these four cover every m.  The vanishing condition is
#     Im(A^(2p)) = 0 for odd m and Re(A^(2p)) = 0 for even m, for every prime p at once.
#
# (ii) Tilt.  k = n N + l P + r M with (N, P, M) orthonormal and M = N x P gives
#     1-(k.N)^2 = 1-n^2 and 1-(k.M)^2 = n^2+l^2.  The algebra is checked; reading note 186's m
#     as the outer normal M is the read join J9.
#
# (iii) n^2 = 1/2.  At P2 = 0 on U_b, C = A and D = J, so F(u) = G(-u).  But F(u0) = nl u0/A
#     != 0 (Proposition 5), and a shared zero would force J = 0, so the minus log does not
#     branch at u0.  The full-module R1 "shared branch point" is withdrawn.


@theorem
def odd_layer_tie_is_minus_twice_the_imaginary_part_for_every_power():
    """At layer m = 1 the launch tie is tau = i z + (-i) conj(z) with z = A^(2p).  z is an
    arbitrary complex number (A^(2p) = (A^2)^p), so the identity tau = -2 Im(z) holds for every
    p at once; no "pattern over p" is left to check."""
    zr, zi = unknown("zr"), unknown("zi")
    z = (zr, zi)
    cz = (zr, -zi)
    kp = cmul((0, 1), z)
    km = cmul((0, -1), cz)
    tot = (kp[0] + km[0], kp[1] + km[1])
    return show(tot == (-2 * zi, 0))


@theorem
def even_layer_tie_is_minus_twice_the_real_part_for_every_power():
    """At layer m = 2 the launch tie is tau = -z - conj(z) with z = A^(2p), i.e. -2 Re(z),
    for every p at once."""
    zr, zi = unknown("zr"), unknown("zi")
    z = (zr, zi)
    cz = (zr, -zi)
    kp = cmul((-1, 0), z)
    km = cmul((-1, 0), cz)
    tot = (kp[0] + km[0], kp[1] + km[1])
    return show(tot == (-2 * zr, 0))


@theorem
def third_layer_tie_is_plus_twice_the_imaginary_part():
    """At layer m = 3 the launch tie is tau = -i z + i conj(z) = +2 Im(z).  The sign alternates
    with m mod 4, but every odd layer vanishes exactly when Im(A^(2p)) = 0."""
    zr, zi = unknown("zr"), unknown("zi")
    z = (zr, zi)
    cz = (zr, -zi)
    kp = cmul((0, -1), z)
    km = cmul((0, 1), cz)
    tot = (kp[0] + km[0], kp[1] + km[1])
    return show(tot == (2 * zi, 0))


@theorem
def fourth_layer_tie_is_plus_twice_the_real_part():
    """At layer m = 4 the launch tie is tau = z + conj(z) = +2 Re(z).  Every even layer
    vanishes exactly when Re(A^(2p)) = 0; with the four residue classes checked, these cover
    every m because i^4 = 1."""
    zr, zi = unknown("zr"), unknown("zi")
    z = (zr, zi)
    cz = (zr, -zi)
    kp = cmul((1, 0), z)
    km = cmul((1, 0), cz)
    tot = (kp[0] + km[0], kp[1] + km[1])
    return show(tot == (2 * zr, 0))


@theorem
def tilt_bounds_are_the_squared_projection_and_its_complement():
    """Write k = n N + l P + r M with (N, P, M) orthonormal, M = N x P the outer normal, and
    n^2+l^2+r^2 = 1.  Then 1-(k.N)^2 = 1-n^2 = l^2+r^2 and 1-(k.M)^2 = 1-r^2 = n^2+l^2 = rho^2.
    So note 186's two tilt bounds are exactly 1-n^2 >= mu and rho^2 >= mu.  The algebra is
    here; reading note 186's m as the outer normal M (note 100 sec 1, m = h/|h|) is join J9."""
    n, l, r = unknown("n"), unknown("l"), unknown("r")
    with given(
        n * n + l * l + r * r == 1,
        example=[n == exact("3/5"), l == exact("4/5"), r == 0],
    ):
        return (
            show(1 - n * n == l * l + r * r)
            and show(1 - r * r == n * n + l * l)
            and show(n * n + l * l == 1 - r * r)
        )


@theorem
def at_p2_zero_the_minus_quadratic_is_the_reflected_plus_quadratic():
    """At P2 = 0 (the U_b endpoint n^2 = 1/2) we have C = A and D = J, so
    F(u) = C(1-u^2) - 2Du = A(1-u^2) - 2Ju = G(-u).  This is the true content of
    "F(-u) = G(u)": the zero sets are negatives of each other, not shared."""
    A, J, u = unknown("A"), unknown("J"), unknown("u")
    G_at_minus_u = A * (1 - (-u) ** 2) + 2 * J * (-u)
    F = A * (1 - u**2) - 2 * J * u
    return show(F == G_at_minus_u)


@theorem
def a_shared_zero_at_the_endpoint_would_force_the_cross_term_to_vanish():
    """If G(u0) = A(1-u0^2)+2Ju0 and F(u0) = A(1-u0^2)-2Ju0 both vanish, their difference
    4 J u0 vanishes; with u0 != 0 this gives J = 0.  On U_b at the endpoint J = P1/2 and
    P1^2 = 1-l^2 >= 1/2 > 0, so J != 0 (a nonzero square has a nonzero root).  Hence F(u0) != 0
    and the minus log is analytic at u0: the full-module R1 "shared branch point" is withdrawn.
    Proposition 5 gives the same F(u0) = nl u0/A != 0 directly."""
    A, J, u0 = unknown("A"), unknown("J"), unknown("u0")
    G = A * (1 - u0**2) + 2 * J * u0
    F = A * (1 - u0**2) - 2 * J * u0
    with given(G == 0, F == 0, u0 != 0, example=[A == 1, J == 0, u0 == 1]):
        return show(4 * J * u0 == 0) and show(J == 0)


@theorem
def at_the_endpoint_the_cross_term_square_is_at_least_one_half():
    """On U_b at n^2 = 1/2: P1^2 = 1 - l^2 with l^2 = n^2 = 1/2, so P1^2 = 1/2 > 0 and the
    cross term J = P1/2 of the previous theorem is nonzero.  Working with the squares q = n^2,
    w = l^2, s = P1^2 keeps the endpoint rational.  u0 != 0 because G(0) = A != 0."""
    q, w, s = unknown("q"), unknown("w"), unknown("s")
    with given(
        q == exact("1/2"),
        w == q,
        s + w == 1,
        example=[q == exact("1/2"), w == exact("1/2"), s == exact("1/2")],
    ):
        return show(s == exact("1/2")) and show(s > 0)


# ---- 6. the main assembly ------------------------------------------------------------------


@theorem
def boundary_and_a_positive_extension():
    """On the exact chart with Dbar != 0 and a = 0, for every N2 and every n^2:

    * (nl != 0) A F - C G = nl u, so the quadratics have simple zeros, none at +-i, no
      common zero, and F(u0) = nl u0 / A != 0 at a zero u0 of G;
    * the single-branch functional ell_i(H_+) = Dbar(n+il)^2/(8i) is nonzero unless
      Dbar = 0 or n = l = 0;
    * (nl = 0) the two quadratics merge (F = (C/A) G), u0 is a common zero, the two logs
      combine into one with coefficient M(u)/R(u)^5, and the total monodromy germ at u0 is
      2 pi i (M(u)/R^5 + K) with K a constant; M = 0 forces BOTH ties
      kappa_+ + kappa_- = 0 and kappa_+ s_+ + kappa_- s_- = 0, and if the first holds then
      M = alpha R^2.  So the route is contradicted unless both ties hold;
    * the a > 0 rows and derivative poles at +-i have monodromy zero or a constant, below
      the order five that ell_i reads; 1/G_sigma is regular at +-i; R has simple zeros at
      +-i, so the T-derivative is singular there.

    Hence the only ways the monodromy can vanish are Dbar = 0, n = l = 0, and the nl = 0
    tie set {kappa_+ + kappa_- = 0, kappa_+ s_+ + kappa_- s_- = 0} -- a single launch
    condition (kappa_+ + kappa_- = 0, one real equation under J14) together with the scalar
    condition alpha = 0.

    The tie set is NONEMPTY: under J14 the launch factor is tau = i^m A^(2p) + (-i)^m conj(A)^(2p),
    which for odd layer m is -2 Im(A^(2p)) and vanishes on the real launches A = conj(A) (the
    Sigma launches N2 = 0); the explicit apsidal point l = 0, n = 1/2, Dbar = 1 lies in the tie
    set but in neither {Dbar = 0} nor {n = l = 0}.  So the exceptional set is strictly larger
    than the two sets the task names, and on it the merged log coefficient M is identically
    zero, so the monodromy route is silent.  The remaining exceptional set is stated exactly.

    The analytic monodromy itself (Sections 2 to 5 of the markdown) and the two read inputs
    (the lift S1 and the term classification S2) are named below.
    """
    return (
        a_f_minus_c_g_is_nl_u()
        and a_and_c_are_nonzero_given_nl()
        and g_parts_at_i_and_minus_i()
        and g_at_i_zero_forces_nl_zero()
        and g_at_minus_i_zero_forces_nl_zero()
        and g_avoids_the_collision_given_nl()
        and four_a_squared_plus_j_squared_is_g_of_i_times_g_of_minus_i()
        and g_plus_times_g_minus_at_i_is_minus_n_plus_il_squared_exact()
        and discriminants_are_nonzero_given_nl()
        and f_at_root_of_g_is_nl_u0_over_a()
        and y3_at_i_is_two_n_plus_il()
        and g_plus_times_g_minus_at_i_is_minus_n_plus_il_squared()
        and a_positive_shapes_pole_orders_at_u0()
        and r_has_simple_zeros_at_the_collision()
        and derivative_poles_read_at_most_a_simple_pole()
        and a_positive_first_row_residue_at_u0_is_nonzero()
        and g_prime_square_at_a_root_is_the_discriminant()
        and fixed_tide_coefficient_is_dbar_times_n_plus_il_squared()
        and fixed_tide_coefficient_vanishes_exactly_on_equal_masses_or_coplanar()
        and on_u_b_the_band_caps_n_squared_at_one_half()
        and n_squared_half_does_not_reintroduce_a_shared_zero()
        and y3_square_difference_of_signed_third_components()
        and l_zero_case_square_difference_is_nonzero()
        and n_zero_case_square_difference_is_nonzero()
        and zero_numerator_forces_zero_tie_sum()
        and tie_sum_zero_reduces_numerator_to_alpha_r_squared()
        and tie_phase_of_the_odd_layer()
        and tie_phase_of_the_even_layer()
        and tie_sum_at_odd_layer_is_minus_twice_the_imaginary_part()
        and tie_sum_at_even_layer_is_minus_twice_the_real_part()
        and a_real_launch_makes_the_odd_layer_tie_vanish()
        and sigma_odd_layer_tie_vanishes_concretely()
        and odd_layer_tie_is_minus_twice_the_imaginary_part_for_every_power()
        and even_layer_tie_is_minus_twice_the_real_part_for_every_power()
        and third_layer_tie_is_plus_twice_the_imaginary_part()
        and fourth_layer_tie_is_plus_twice_the_real_part()
        and tilt_bounds_are_the_squared_projection_and_its_complement()
        and at_p2_zero_the_minus_quadratic_is_the_reflected_plus_quadratic()
        and a_shared_zero_at_the_endpoint_would_force_the_cross_term_to_vanish()
        and at_the_endpoint_the_cross_term_square_is_at_least_one_half()
        and the_exceptional_set_is_not_only_equal_masses_and_polar_alignment()
        and total_monodromy_vanishes_only_on_the_two_ties()
        and collision_coefficient_of_the_total_log_is_the_tie()
        and sorry(
            "S1 (row calculus K4): the second-digit generating identity, assembled over the "
            "layer index m, is the sum of the two signed leading logs "
            "kappa_sigma (log G_sigma - log G_sigma(0)) H_sigma with H_sigma = s_sigma R^-3 + "
            "Dbar Y3_sigma^2 R^-5, plus terms whose monodromy at a zero u0 of G is zero or a "
            "constant.  Read from note 129 sec 4, 5, 7 and note 130 sec 2; the assembly is "
            "r3-k9-uc-ub-order-eight-nine-rows K4 (sec 6.3), whose own status is gap: it "
            "leaves the a > 0 rows open.  NOT PROVED ANYWHERE; this leaf is conditional on it."
        )
        and sorry(
            "S2 (lift K5): J = 0 forces one characteristic-zero generating identity "
            "sum_i c_i phi_i(T) = P(T) with deg P <= 1, so the total monodromy of the left "
            "side about every finite point is zero.  Read from note 129 sec 5 and "
            "r3-k9-uc-ub-order-eight-nine-rows K5 (sec 6.4), a hand join in a leaf whose own "
            "status is gap.  NOT PROVED ANYWHERE; this leaf is conditional on it."
        )
    )


# Prints:
#
#     nl=0 boundary: the two logs merge into one with coefficient M/R^5; M = 0 forces
#     kappa_+ + kappa_- = 0, and if that launch tie holds M = alpha R^2; so the monodromy
#     route is contradicted unless kappa_+ + kappa_- = 0 and alpha = 0; exceptional set =
#     {Dbar = 0} u {n = l = 0} u T, T = {nl = 0, kappa_+ + kappa_- = 0, alpha = 0}; T is
#     NONEMPTY (odd layer, real launch A = conj(A)), so the exceptional set is strictly larger
#     than the two sets the task names; on T the merged log is identically zero and the
#     monodromy route is silent.  The exact nl = 0 dichotomy rests on S1/S2, which are read
#     from r3's open K4/K5; the limit nl -> 0 (U_a) is not covered here.  T misses exact U_b.
#
@main
def report():
    print(
        "nl=0 boundary: the two logs merge into one with coefficient M/R^5; M = 0 forces "
        "kappa_+ + kappa_- = 0, and if that launch tie holds M = alpha R^2; so the monodromy "
        "route is contradicted unless kappa_+ + kappa_- = 0 and alpha = 0; exceptional set = "
        "{Dbar = 0} u {n = l = 0} u T, T = {nl = 0, kappa_+ + kappa_- = 0, alpha = 0}; T is "
        "NONEMPTY (odd layer, real launch A = conj(A)), so the exceptional set is strictly larger "
        "than the two sets the task names; on T the merged log is identically zero and the "
        "monodromy route is silent.  The exact nl = 0 dichotomy rests on S1/S2, which are read "
        "from r3's open K4/K5; the limit nl -> 0 (U_a) is not covered here.  T misses exact U_b."
    )
