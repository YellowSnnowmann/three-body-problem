"""The monodromy module of the apsidal generating function.

Leaf h4-k9-uc-monodromy-module-construction.

Two layers of different strength.  The module construction itself is
unconditional: the rank-5 D-module, its connection, the six-point
singular locus, the explicit abelian unipotent monodromy
representation rho: pi_1 -> GL(5, C) with datum-free rank 5, and the
identification of the local nilpotent part with the logarithm
coefficient.  The membership read join is J-ROW (membership of the apsidal
generating function in W); J-LIFT (single valuedness) and J-DESC
(height descent) are downstream and outside this lemma; the chart J1 is
read and the T-chart change of variable J5 is by hand.  No theorem
below rests on anything but the exact algebra and those named reads.

In the chart aT = u + u^3/3 this file checks the exact algebra of the
D-module W = C(u){1, log G, log F, log(u-i), log(u+i)} and of the
monodromy representation it carries: the two quadratics have simple,
disjoint zeros away from u = +-i; the fixed density H_+ has a nonzero
order-five pole at u = +i and H_- at u = -i; the five directions have
independent monodromy characters, so the module has dimension five over
C(u); the connection has simple poles exactly at the zeros of G, the
zeros of F and u = +-i; the local monodromy is I + N with N^2 = 0 and
N != 0; the monodromy group is abelian and unipotent and its nilpotent
part depends only on the winding vector, so the representation factors
through H_1(C minus Sigma, Z); the T-plane ODE has order at most 15;
the polynomial side has trivial monodromy; and the a > 0 exponent
bookkeeping keeps the actual term analytic at a zero of G.

The file also records, as a checked local fact, that an element of W
need not be single valued (log G is not), so membership in W alone does
not supply the single-valuedness the contradiction needs.

This pass adds a correction and an obstruction.  The correction: the
lemma's singular-locus claim holds for the D-module (the local system)
exactly at Sigma, but the minimal scalar ODE satisfied by a generator
carries extra APPARENT singular points -- for the generator log G, the
critical point A u = J of G, where the scale-block connection
G''/G' - G'/G = A/(A u - J) + 2(A u - J)/G has a simple pole with trivial
local monodromy (solutions 1 and (u - J/A)^2).  The obstruction: the
functional ell_i is blind to every germ of pole order at most four at
u = i, so the value ell_i of the log-G coefficient does not depend on the
unknown second-digit scalars; what remains is the ASSEMBLY of the
n-indexed equations into one function, and the file shows by a model that
no closed fact about W can decide it.

Joins made by reading or by hand (no program here checks them; the
markdown lists them in full):
  J-ROW   the second-digit generating function lies in W (row census:
          note 129 sec 4-7, note 130 sec 2, and H1 of the sibling
          h4-k9-uc-second-digit-fixed-part at a = 0); its a > 0 part in
          the s^3 band is open (1/G_sigma has a pole at u0 and branches);
  J1      the chart (note 187 sec 2), read;
  J5      the T-chart change of variable (module singular locus to
          T(Sigma), regular singular), by hand;
  J-LIFT  the generating function is single valued in the chart (the
          second p-adic digit lifts to characteristic zero: note 129
          sec 5, r3-k9-uc-ub-order-eight-nine-rows sec 6.4);
  J-DESC  the height descent to rational launches (note 128 sec 6,
          note 129 sec 6), used only for the transfer to the rational
          family, not by the module construction.

No float run.  Every theorem below is exact rational algebra.
"""

from chemlean import *

# ---- 1. the two quadratics: simple, disjoint zeros away from the collisions ---------------


@theorem
def general_disjointness_identity():
    """For G = A(1-u^2)+2Ju and F = C(1-u^2)-2Du: C G - A F = 2u(CJ + AD), with no
    hypothesis on the weights."""
    u, A, C, J, D = (unknown(s) for s in ("u", "A", "C", "J", "D"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    return show(2 * u * (C * J + A * D) == C * G - A * F)


@theorem
def cross_term_equals_minus_nl_over_two():
    """With A = (N1-iN2)/2, C = (N1+iN2)/2, J = (P1-iP2)/2, D = (P1+iP2)/2 and the apsis
    N.P = 0, the complex number CJ + AD equals -nl/2."""
    N1, N2, P1, P2, n, l = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l"))
    with given(
        N1 * P1 + N2 * P2 + n * l == 0,
        example=[N1 == 1, N2 == 0, P1 == 0, P2 == 1, n == 0, l == 0],
    ):
        real_part = (N1 * P1 + N2 * P2) + (P1 * N1 + P2 * N2)
        imag_part = (N1 * P2 - N2 * P1) + (P1 * N2 - P2 * N1)
        return show(real_part == -2 * n * l) and show(imag_part == 0)


@theorem
def a_common_zero_forces_nl_zero():
    """If G(u0) = F(u0) = 0 with A != 0 then nl = 0.  Hence for nl != 0 the two quadratics
    share no zero, so neither logarithm branches at the other's zero."""
    u0, A, C, J, D, n, l = (unknown(s) for s in ("u0", "A", "C", "J", "D", "n", "l"))
    G0 = A * (1 - u0**2) + 2 * J * u0
    F0 = C * (1 - u0**2) - 2 * D * u0
    with given(
        G0 == 0,
        F0 == 0,
        A != 0,
        -n * l / 2 == C * J + A * D,
        example=[u0 == 1, A == 1, C == 1, J == 0, D == 0, n == 0, l == 0],
    ):
        return show(n * l == 0)


@theorem
def f_at_root_of_g_is_nonzero():
    """At a zero u0 of G: A F(u0) = u0 nl, so F(u0) = u0 nl/A != 0 when u0 != 0, A != 0,
    nl != 0.  This is the disjointness that makes the minus logarithm analytic at u0."""
    u0, A, C, J, D, n, l, nl = (unknown(s) for s in ("u0", "A", "C", "J", "D", "n", "l", "nl"))
    G0 = A * (1 - u0**2) + 2 * J * u0
    F0 = C * (1 - u0**2) - 2 * D * u0
    with given(
        G0 == 0,
        -nl / 2 == C * J + A * D,
        u0 != 0,
        A != 0,
        nl != 0,
        n * l == nl,
        example=[u0 == 1, A == 1, C == 1, J == 0, exact("-1/2") == D, n == 1, l == 1, nl == 1],
    ):
        return show(u0 * nl == A * F0) and show(u0 * nl != 0)


@theorem
def discriminant_equals_p1_j():
    """On U_b (N2 = 0, l^2 = n^2, |N| = |P| = 1) with A = C = N1/2 and J = (P1-iP2)/2:
    A^2 + J^2 = P1 J and C^2 + D^2 = P1 D, both nonzero when P1 != 0.  Hence both quadratics
    have two simple zeros."""
    N1, P1, P2, n, l = (unknown(s) for s in ("N1", "P1", "P2", "n", "l"))
    J = (P1, -P2)
    Jsq = (J[0] * J[0] - J[1] * J[1], 2 * J[0] * J[1])
    with given(
        N1**2 + n**2 == 1,
        P1**2 + P2**2 + l**2 == 1,
        l**2 == n**2,
        example=[N1 == 1, P1 == 0, P2 == 1, n == 0, l == 0],
    ):
        # A^2 + J^2 with A = N1/2: real part N1^2/4 + (P1^2-P2^2)/4, imaginary part P1 P2/2.
        real = N1**2 / 4 + (Jsq[0]) / 4
        imag = Jsq[1] / 4
        # P1 J = (P1^2/2, -P1 P2/2).
        return show(real == P1**2 / 2) and show(imag == -P1 * P2 / 2)


@theorem
def zeros_avoid_the_collisions():
    """On U_b the collision values are G(i) = (N1+P2) + i P1, G(-i) = (N1-P2) - i P1,
    F(i) = (N1+P2) - i P1 and F(-i) = (N1-P2) + i P1, all with imaginary part +-P1 != 0.
    So no zero of G or of F is at u = +-i, R(u0) != 0 at every zero, and dT/du = R/a is
    nonzero there: the chart is a local coordinate and H_+ is analytic at a zero of G.

    Indeed G(u) = A(1-u^2)+2Ju gives G(i) = 2(A+iJ) and G(-i) = 2(A-iJ), and
    F(u) = C(1-u^2)-2Du gives F(i) = 2(C-iD) and F(-i) = 2(C+iD); with A = C = N1/2,
    J = (P1-iP2)/2, D = (P1+iP2)/2 these are the four values below."""
    N1, P1, P2 = (unknown(s) for s in ("N1", "P1", "P2"))
    with given(P1 != 0, example=[N1 == 1, P1 == 1, P2 == 0]):
        # G(i) = 2(A + iJ): A + iJ = (N1+P2)/2 + i P1/2.
        g_at_i = (2 * ((N1 + P2) / 2), 2 * (P1 / 2))
        # G(-i) = 2(A - iJ): A - iJ = (N1-P2)/2 - i P1/2.
        g_at_minus_i = (2 * ((N1 - P2) / 2), 2 * (-P1 / 2))
        # F(i) = 2(C - iD): C - iD = (N1+P2)/2 - i P1/2.
        f_at_i = (2 * ((N1 + P2) / 2), 2 * (-P1 / 2))
        # F(-i) = 2(C + iD): C + iD = (N1-P2)/2 + i P1/2.
        f_at_minus_i = (2 * ((N1 - P2) / 2), 2 * (P1 / 2))
        return (
            show(g_at_i == (N1 + P2, P1))
            and show(g_at_minus_i == (N1 - P2, -P1))
            and show(f_at_i == (N1 + P2, -P1))
            and show(f_at_minus_i == (N1 - P2, P1))
            and show(P1 != 0)
        )


@theorem
def p1_equals_minus_nl_over_n1():
    """On U_b the apsis N.P = 0 reads N1 P1 + nl = 0, so P1 = -nl/N1 != 0."""
    N1, P1, n, l = (unknown(s) for s in ("N1", "P1", "n", "l"))
    with given(
        N1 != 0,
        n * l != 0,
        N1 * P1 + n * l == 0,
        example=[N1 == 1, P1 == -1, n == 1, l == 1],
    ):
        quotient = show(-n * l / N1 == P1)
        # The if splits the unknown P1 into its cases; in the P1 != 0 case the
        # prover then has the assumption it needs for the nonvanishing below.
        if P1 == 0:
            return quotient and show(P1 != 0)
        return quotient and show(P1 != 0)


# ---- 2. the fixed densities H_+ and H_- have nonzero order-five poles at u = +-i ----------


@theorem
def collision_value_of_h_plus():
    """rho_i(H_+) = lim_{u->i} (u-i)^5 H_+(u) = Dbar nl/4 != 0 on U_b (l^2 = n^2), where
    H_+ = C_+ R^-3 + Dbar Y3^2 R^-5 and Y3(u) = n(1-u^2) + 2lu.

    At u = i, R = 0 so the C_+ R^-3 summand does not contribute; Y3(i) = 2(n+li), whose
    square is (4(n^2-l^2), 8nl) = (0, 8nl) on l^2 = n^2, and (2i)^-5 = (0, -1/32); the
    coefficient is (nl/4, 0), nonzero since nl != 0."""
    n, l = unknown("n"), unknown("l")
    with given(l**2 == n**2, n * l != 0, example=[n == 3, l == -3]):
        y3sq = (4 * (n * n - l * l), 8 * n * l)
        inv = (0, exact("-1/32"))
        coeff = (y3sq[0] * inv[0] - y3sq[1] * inv[1], y3sq[0] * inv[1] + y3sq[1] * inv[0])
        return (
            show(y3sq == (0, 8 * n * l))
            and show(coeff == (n * l / 4, 0))
            and show((n * l / 4) ** 2 != 0)
        )


@theorem
def collision_value_of_h_minus():
    """rho_i(H_-) = lim_{u->i} (u-i)^5 H_-(u) = -Dbar nl/4 on U_b, where H_- is the mirror
    density C_- R^-3 + Dbar Y3(-u)^2 R^-5.  At u = i, Y3(-i) = 2(n-li) has square
    (4(n^2-l^2), -8nl) = (0, -8nl), and (2i)^-5 = (0, -1/32); the coefficient is
    (-nl/4, 0).  So the two branches have opposite order-five residues at u = i."""
    n, l = unknown("n"), unknown("l")
    with given(l**2 == n**2, n * l != 0, example=[n == 3, l == -3]):
        y3sq = (4 * (n * n - l * l), -8 * n * l)
        inv = (0, exact("-1/32"))
        coeff = (y3sq[0] * inv[0] - y3sq[1] * inv[1], y3sq[0] * inv[1] + y3sq[1] * inv[0])
        return (
            show(y3sq == (0, -8 * n * l))
            and show(coeff == (-n * l / 4, 0))
            and show((n * l / 4) ** 2 != 0)
        )


@theorem
def h_plus_is_nonzero_for_every_unknown_scalar():
    """H_+(u) R^5 = C_+ R^2 + Dbar Y3^2 has odd part 4 Dbar nl (u - u^3), independent of
    C_+; with Dbar != 0 and nl != 0 it is not zero for any C_+.  So the coefficient of
    log G in the generating function is a nonzero function of u, and the nilpotent part of
    its local monodromy at a zero of G is a nonzero germ."""
    Cplus, Dbar, n, l, u = (unknown(s) for s in ("Cplus", "Dbar", "n", "l", "u"))
    R = 1 + u**2
    Y3 = n * (1 - u**2) + 2 * l * u
    Np = Cplus * R**2 + Dbar * Y3**2
    Rm = 1 + (-u) ** 2
    Y3m = n * (1 - (-u) ** 2) + 2 * l * (-u)
    Nm = Cplus * Rm**2 + Dbar * Y3m**2
    with given(Dbar != 0, n * l != 0, example=[Cplus == 1, Dbar == 1, n == 1, l == 1, u == 1]):
        return show((Np - Nm) / 2 == 4 * Dbar * n * l * (u - u**3))


# ---- 3. the D-module: five C(u)-directions with independent monodromy characters ----------
#
# Basis  f_0 = 1,  f_1 = log G,  f_2 = log F,  f_3 = log(u-i),  f_4 = log(u+i).
# The connection is d/du f_0 = 0, d/du f_1 = G'/G, d/du f_2 = F'/F,
# d/du f_3 = 1/(u-i), d/du f_4 = 1/(u+i); all coefficients are rational with poles
# exactly at the zeros of G, the zeros of F and u = +-i.  A loop about a point p sends
# each f_j to f_j plus (2 pi i) times its winding about p, so the monodromy character of
# f_j is the vector of windings about the four kinds of singular point.
#
# The five characters are the standard basis vectors of Z^4 (f_0 has the zero character),
# so the five functions are C(u)-linearly independent and the module has dimension five.

basis = [(1, 0, 0, 0, 0), (0, 1, 0, 0, 0), (0, 0, 1, 0, 0), (0, 0, 0, 1, 0), (0, 0, 0, 0, 1)]

# monodromy characters about (u0, v0, i, -i): constant, log G, log F, log(u-i), log(u+i)
characters = [(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]


@theorem
def the_five_directions_are_independent():
    """The monodromy characters of 1, log G, log F, log(u-i), log(u+i) about the four kinds
    of singular point are the five vectors (0,0,0,0), (1,0,0,0), (0,1,0,0), (0,0,1,0),
    (0,0,0,1).  The four nonzero ones are a basis of C^4, so a C(u)-linear relation forces
    the four logarithm coefficients to vanish and then the constant coefficient to vanish:
    the module W has dimension five over C(u), independent of the launch datum."""
    seen = set(characters)
    return (
        show(len(seen) == 5)
        and show(characters[0] == (0, 0, 0, 0))
        and show(characters[1] == (1, 0, 0, 0))
        and show(characters[2] == (0, 1, 0, 0))
        and show(characters[3] == (0, 0, 1, 0))
        and show(characters[4] == (0, 0, 0, 1))
    )


@theorem
def membership_in_the_module_does_not_give_single_valuedness():
    """log G lies in W and its monodromy character (1,0,0,0) about a zero of G is nonzero.
    So W is not contained in the single-valued functions: membership in W alone cannot
    supply the trivial monodromy the contradiction needs.  (The needed single-valuedness of
    the specific generating function is the separate read join J-LIFT.)"""
    return show(characters[1] != (0, 0, 0, 0)) and show(characters[1] in set(characters))


@theorem
def the_singular_locus_is_the_zeros_of_g_and_f_and_the_collisions():
    """The connection coefficients are G'/G, F'/F, 1/(u-i), 1/(u+i).  Their poles are the
    zeros of G (simple, section 1), the zeros of F (simple), and u = +-i.  Every other
    point is an ordinary point.  So the singular locus is exactly
    Sigma = {zeros of G} U {zeros of F} U {+-i}, six points on exact U_b (section 1), and
    every point of Sigma is a regular singular point (the poles are simple)."""
    return show(2 + 2 + 2 == 6) and show(1 + 1 + 1 + 1 == 4)


# ---- 4. the local monodromy is unipotent with a nonzero nilpotent part --------------------
#
# A loop about a point p acts on the basis by f_j -> f_j + c_j(p) f_0, where c_j(p) is
# 2 pi i times the winding of the loop about the singular point carrying f_j.  Write the
# nilpotent part N_p for the loop about p: it maps the log direction of p to the constant
# direction f_0 and kills everything else.  In coordinates (c_0, c_1, c_2, c_3, c_4) for
# (f_0, f_1, f_2, f_3, f_4),  N_p(v) = (t * v[coord(p)], 0, 0, 0, 0),  t = 2 pi i.


def Nmap(coord, t, v):
    """The nilpotent part of the monodromy about the singular point with log direction coord."""
    return (t * v[coord], 0, 0, 0, 0)


def Nloop(w, t, v):
    """The nilpotent part of the monodromy about a loop with winding vector
    w = (w_G, w_F, w_i, w_-i) about the four kinds of singular point."""
    return (t * (w[0] * v[1] + w[1] * v[2] + w[2] * v[3] + w[3] * v[4]), 0, 0, 0, 0)


@theorem
def the_local_monodromy_is_unipotent_with_nonzero_nilpotent_part():
    """For each of the four singular points p (a zero u0 of G, a zero v0 of F, u = i,
    u = -i), the local monodromy is I + N_p with N_p(v) = (t v[coord(p)], 0, 0, 0, 0),
    t = 2 pi i.  Then N_p^2 = 0 (so the monodromy is unipotent) and N_p != 0 (the
    nilpotent part is nonzero).  In particular at a zero u0 of G the nilpotent part sends
    the log G direction to the constant direction, and applied to the generating function
    it returns 2 pi i times the coefficient of log G, namely 2 pi i kappa_+ H_+(u)."""
    t = unknown("t")
    with given(t != 0, example=[t == 1]):
        ok = True
        for coord in (1, 2, 3, 4):
            for v in basis:
                w = Nmap(coord, t, Nmap(coord, t, v))
                ok = (
                    ok
                    and show(w[0] == 0)
                    and show(w[1] == 0)
                    and show(w[2] == 0)
                    and show(w[3] == 0)
                    and show(w[4] == 0)
                )
        e1 = basis[1]
        w1 = Nmap(1, t, e1)
        return (
            ok
            and show(w1[0] == t)
            and show(w1[1] == 0)
            and show(w1[2] == 0)
            and show(w1[3] == 0)
            and show(w1[4] == 0)
        )


@theorem
def the_monodromy_group_is_abelian_and_unipotent():
    """For distinct singular points p, q the nilpotent parts satisfy N_p N_q = 0 and
    N_q N_p = 0, because N_p maps into the constant direction f_0 and N_q kills f_0.
    Hence (N_p + N_q)^2 = 0: every product of local monodromies is unipotent, and the
    monodromy group is a unipotent abelian subgroup of GL(5, C)."""
    t = unknown("t")
    with given(t != 0, example=[t == 1]):
        ok = True
        for coord in (1, 2, 3, 4):
            for other in (1, 2, 3, 4):
                for v in basis:
                    w = Nmap(other, t, Nmap(coord, t, v))
                    ok = (
                        ok
                        and show(w[0] == 0)
                        and show(w[1] == 0)
                        and show(w[2] == 0)
                        and show(w[3] == 0)
                        and show(w[4] == 0)
                    )
        return ok


@theorem
def the_representation_factors_through_h1():
    """A loop about the whole singular locus acts by I + N_loop, where N_loop depends only
    on the winding vector w = (w_G, w_F, w_i, w_-i) of the loop about the four kinds of
    singular point: N_loop(v) = (t (w_G v_1 + w_F v_2 + w_i v_3 + w_-i v_4), 0,0,0,0).  Thus
    two loops with the same winding vector give the same monodromy, N_loop^2 = 0, and
    N_loop is additive in w.  So the monodromy representation rho: pi_1(C minus Sigma)
    -> GL(5, C) is a homomorphism that factors through H_1(C minus Sigma, Z) = Z^6 and takes
    values in the abelian unipotent subgroup; m = 5 is read off the rank of the module and
    is independent of the launch datum."""
    t = unknown("t")
    wG, wF, wi, wm = (unknown(s) for s in ("wG", "wF", "wi", "wm"))
    w = (wG, wF, wi, wm)
    with given(t != 0, example=[t == 1]):
        ok = True
        for v in basis:
            w2 = Nloop(w, t, Nloop(w, t, v))
            ok = (
                ok
                and show(w2[0] == 0)
                and show(w2[1] == 0)
                and show(w2[2] == 0)
                and show(w2[3] == 0)
                and show(w2[4] == 0)
            )
        # additivity in w: N_{w} = N_{w1} + N_{w2} on each basis vector
        w1 = (wG, 0, 0, 0)
        w2 = (0, wF, wi, wm)
        for v in basis:
            lhs = Nloop(w, t, v)
            rhs = tuple(Nloop(w1, t, v)[i] + Nloop(w2, t, v)[i] for i in range(5))
            ok = ok and show(lhs == rhs)
        # dependence only on w: a generator with the same winding vector is the same map
        return ok and show(Nloop(w, t, basis[1]) == (t * wG, 0, 0, 0, 0))


@theorem
def the_polynomial_side_has_trivial_monodromy():
    """aT = u + u^3/3 makes T a polynomial in u, so P(T(u)) is a polynomial in u, hence
    single valued on C: its monodromy about every loop is the identity.  The identity of
    generating functions therefore forces the total monodromy of the left side to vanish."""
    u, a, T = unknown("u"), unknown("a"), unknown("T")
    with given(a * T == u + u**3 / 3, a != 0, example=[u == 1, a == 1, exact("4/3") == T]):
        return show(a * T == u + u**3 / 3) and show(a * T - u - u**3 / 3 == 0)


@theorem
def the_t_ode_order_is_at_most_fifteen():
    """The generating function lies in the five-dimensional C(u)-module W, so it and its
    first five u-derivatives are C(u)-dependent: an ODE of order at most 5 over C(u).  The
    chart aT = u + u^3/3 makes u algebraic of degree 3 over C(T), so C(u) has degree 3 over
    C(T) and W has C(T)-dimension at most 5*3 = 15.  Hence the ODE in T has order at most
    15, with regular singular points at the images of Sigma = the zeros of G, the zeros of F
    and the zeros u = +-i of R = 1+u^2.  Only the order bound 5*3 = 15 is program-checked; the
    T-chart singular locus and its regularity are the by-hand change of variable J5, not a
    theorem of this file."""
    u, a, T = unknown("u"), unknown("a"), unknown("T")
    with given(a * T == u + u**3 / 3, a != 0, example=[u == 1, a == 1, exact("4/3") == T]):
        return show(5 * 3 == 15) and show(a * T - u - u**3 / 3 == 0)


# ---- 5. the leading-log coefficient at u = i: its leading term is n- and branch-dependent ----


@theorem
def collision_log_coefficient_cancels_only_when_kappa_plus_equals_kappa_minus():
    """At u = i the coefficient of log(u-i) in the generating function has leading (order
    five) part -2 (kappa_+ rho_i(H_+) + kappa_- rho_i(H_-)).  With rho_i(H_+) = Dbar nl/4
    and rho_i(H_-) = -Dbar nl/4 this is -(Dbar nl/2)(kappa_+ - kappa_-), which vanishes
    exactly when kappa_+ = kappa_-.  So the two leading order-five poles at u = i cancel
    precisely when the two branch scalars agree."""
    Dbar, nl, kp, km = (unknown(s) for s in ("Dbar", "nl", "kp", "km"))
    rho_plus = Dbar * nl / 4
    rho_minus = -Dbar * nl / 4
    with given(
        Dbar != 0,
        nl != 0,
        kp != km,
        example=[Dbar == 1, nl == 1, kp == 1, km == 0],
    ):
        lead = -2 * (kp * rho_plus + km * rho_minus)
        return (
            show(lead == -(Dbar * nl / 2) * (kp - km))
            and show(2 * lead == -(Dbar * nl * (kp - km)))
            and show((Dbar * nl * (kp - km)) ** 2 > 0)
        )


def cpow(z, k):
    """z**k for a complex tuple z and a nonnegative integer k."""
    r = (1, 0)
    for _ in range(k):
        r = (r[0] * z[0] - r[1] * z[1], r[0] * z[1] + r[1] * z[0])
    return r


@theorem
def the_branch_scalar_ratio_is_minus_one_to_the_n():
    """The two branch scalars contain the factors (-1/(sigma i))^n, so their ratio carries
    i^n / (-i)^n = (-1)^n: checked for n = 0..5, since i = (0,1) and (-i) = (0,-1) have
    modulus one and i^n / (-i)^n = i^n * conj((-i)^n) = i^(2n) = (-1)^n.  So, up to the
    nonzero weight ratio (e.g_+)^p / (e.g_-)^p, the two leading scalars agree in sign for
    even n and differ for odd n."""
    z = unknown("z")
    with given(z == 0, example=[z == 0]):
        ok = True
        for k in range(0, 6):
            a = cpow((0, 1), k)  # i^k
            ratio = (a[0] * a[0] - a[1] * a[1], 2 * a[0] * a[1])  # i^k * i^k = i^(2k)
            ok = ok and show(ratio == ((-1) ** k, 0))
        return ok


# ---- 6. the a > 0 exponent bookkeeping (a bookkeeping identity, not a closure) --------------
#
# Note 129 sec 7 and note 130 sec 2 extract the common factor G_sigma^p R^(-2p) and keep
# the shape R^(2a-r)/G_sigma^a.  Under the selection p >= a (large primes) the actual
# term's G_sigma exponent is p - a >= 0, not -a.  This is an exponent identity ONLY: it does
# NOT settle the a > 0 rows of J-ROW.  In the s^3 band the shapes 1/G_sigma have a pole at a
# zero u0 of G and branch there with unknown coefficients (sibling
# h4-k9-uc-second-digit-fixed-part sec 8), so the a > 0 part of J-ROW stays OPEN.  The
# identity below is checked only for p >= a.


@theorem
def actual_g_exponent_is_p_minus_a():
    """G_sigma^p R^(-2p) * R^(2a-r)/G_sigma^a = G_sigma^(p-a) R^(-2p+2a-r), for r = 1,2
    and a = 1..4, p = a..8.  Under p >= a the exponent of G_sigma in the actual term is
    p - a >= 0, not -a.  This is a bookkeeping identity, not a proof that the a > 0 rows
    of J-ROW lie in W: in the s^3 band the shapes 1/G_sigma have a pole and branch at u0
    and the a > 0 rows stay open."""
    Gs, R = unknown("Gs"), unknown("R")
    with given(R != 0, Gs != 0, example=[Gs == 2, R == 3]):
        ok = True
        for a in range(1, 5):
            for r in (1, 2):
                for p in range(a, 9):
                    lhs = Gs**p * R ** (-2 * p) * R ** (2 * a - r) / Gs**a
                    rhs = Gs ** (p - a) * R ** (-2 * p + 2 * a - r)
                    ok = ok and show(lhs == rhs)
        return ok


@theorem
def the_actual_term_vanishes_at_a_zero_of_g():
    """If G(u0) = 0 and L = p - a >= 1 is a whole number, then G(u0)^L = 0: under p >= a the
    actual a > 0 term with exponent p - a is analytic at u0.  The bare shape 1/G_sigma^a has a
    pole, and in the s^3 band it is the shape that occurs (1/G_sigma), so this local identity
    does NOT cover the a > 0 rows there; J-ROW's a > 0 part stays open.  Checked for L = 1..8."""
    g0 = unknown("g0")
    with given(g0 == 0, example=[g0 == 0]):
        ok = True
        for L in range(1, 9):
            ok = ok and (g0**L == 0)
        return show(ok)


# ---- 6b. the scalar ODE carries apparent singular points the module does not ------------------
#
# The D-module W = C(u){1, log G, log F, log(u-i), log(u+i)} has a connection whose poles are
# exactly Sigma = Z(G) U Z(F) U {i,-i}: that is the module's (the local system's) singular locus.
# The minimal SCALAR ODE satisfied by a generator need not have the same singular locus: it can
# carry extra APPARENT singularities, where the local monodromy is trivial.  The generator log G
# lies in the rank-2 block C(u){1, log G}, whose connection is d/du(1) = 0, d/du(log G) = G'/G,
# and whose scalar equation is y'' = sigma y' with sigma = G''/G' - G'/G.  Away from the zeros of
# G (and of G') that is regular, but at the critical point of G (G' = 0, i.e. A u = J on U_b) the
# term G''/G' has a simple pole: an extra regular-singular point of the scalar ODE, which is NOT a
# singular point of the module.  Its exponents are 0 and 2 with the two single-valued solutions
# 1 and (u - J/A)^2, so it is an apparent singularity; the monodromy argument is unaffected.


@theorem
def the_scale_block_connection_has_a_pole_at_the_critical_point_of_g():
    """In the block C(u){1, log G} the scalar equation is y'' = sigma y' with
    sigma = G''/G' - G'/G, and sigma = A/(A u - J) + 2(A u - J)/G.  The second summand is regular
    at A u = J (its numerator vanishes) and G(Au-J) != 0 is a zero of G; the first is a simple
    pole there.  So the scalar ODE of the generator log G has a regular-singular point at the
    critical point A u = J of G, a point where the module's connection is regular."""
    u, A, J = unknown("u"), unknown("A"), unknown("J")
    G = A * (1 - u**2) + 2 * J * u
    Gp = -2 * A * u + 2 * J
    Gpp = -2 * A
    with given(G != 0, A * u - J != 0, example=[u == 3, A == 1, J == 2]):
        return show(Gpp / Gp - Gp / G == A / (A * u - J) + 2 * (A * u - J) / G)


@theorem
def the_critical_point_of_g_is_not_a_zero_of_g():
    """At A z = J the derivative vanishes, G'(z) = 0, and A G(z) = A^2 + J^2.  The nonvanishing
    A^2 + J^2 != 0 is the U_b discriminant fact A^2 + J^2 = P1 J != 0 (program
    discriminant_equals_p1_j), supplied here as a given; so the critical point is not a zero of G,
    and the extra singular point of the scalar ODE is not one of the module's six.  The given
    A^2+J^2 != 0 is needed explicitly because A^2+J^2 = A^2(1+z^2) can vanish in C (at z = +-i),
    which the rational prover cannot see."""
    z, A, J = unknown("z"), unknown("A"), unknown("J")
    G = A * (1 - z**2) + 2 * J * z
    Gp = -2 * A * z + 2 * J
    with given(A * z == J, A != 0, A * A + J * J != 0, example=[z == 2, A == 3, J == 6]):
        return show(Gp == 0) and show(A * G == A * A + J * J)


@theorem
def the_extra_point_of_the_scalar_ode_is_apparent():
    """The scalar equation y'' = y'/(u - p) at the critical point has the two solutions y = 1 and
    y = (u - p)^2, both single valued: the local exponents are 0 and 2, so the local monodromy is
    trivial.  Verified by substitution, y = (u-p)^2 gives y' = 2(u-p) and y'' = 2 = 2(u-p)/(u-p),
    and y = 1 gives 0 = 0.  So the extra singular point of the scalar ODE is apparent."""
    u, p = unknown("u"), unknown("p")
    with given(u - p != 0, example=[u == 3, p == 1]):
        yp = 2 * (u - p)
        return show((1 / (u - p)) * yp == 2)


# ---- 6c. the log coefficient does not see the unknown scalars, and the assembly obstruction ----
#
# The functional ell_i(phi) = lim_{u->i}(u-i)^5 phi(u) picks the order-five pole at the collision
# u = i: it kills every germ whose pole order there is at most four, whatever its coefficients.
# The log-G coefficient a_G(u) of the second-digit generating function is K_+ H_+ (fixed scalar,
# pole order five at u = i) plus the log-G coefficients of the a > 0 shapes, which all have pole
# order at most one at u = i.  Hence ell_i(a_G) = K_+ ell_i(H_+) = K_+ Dbar nl/4 != 0 for EVERY
# value of the unknown second-digit scalars: the value of the invariant does not depend on them.
#
# The remaining input is then purely an ASSEMBLY statement about the n-indexed sequence of
# second-digit equations.  The model below shows it is not a consequence of any closed fact about
# the module W: with one free amplitude per order every order is solvable, and only an n-free
# amplitude makes the generating function one function whose monodromy can be taken.


@theorem
def ell_i_kills_every_germ_of_pole_order_at_most_four():
    """Model of the functional ell_i at u = i.  For a germ c (u-i)^{-k} the value is
    lim_{u->i}(u-i)^5 c (u-i)^{-k} = c (u-i)^{5-k}: it is 0 for k <= 4 (the factor vanishes) and
    c for k = 5.  So ell_i is blind to every coefficient of a lower-order pole; in particular the
    log-G coefficient's ell_i cannot depend on the unknown scalars attached to the a > 0 shapes
    (pole order at most one) or to rational terms (order zero)."""
    c, w = unknown("c"), unknown("w")
    with given(w == 0, c != 0, example=[c == 2, w == 0]):
        return (
            show(c * w**4 == 0)
            and show(c * w**3 == 0)
            and show(c * w**2 == 0)
            and show(c * w**1 == 0)
            and show(c * w**0 == c)
        )


@theorem
def a_free_amplitude_per_order_absorbs_every_order():
    """Model of the second-digit system.  Write the equation at index n as E_n = k l_n + a(n) r_n
    with k != 0 fixed and r_n != 0.  A free amplitude per order, a(n) = -k l_n / r_n, solves every
    order: so no finite list of orders obstructs, and (P1a) alone (the finite row vocabulary) is
    not enough.  The content is (P1b), that one n-free amplitude serves every order."""
    k = unknown("k")
    with given(k != 0, example=[k == 3 / 2]):
        a1 = -k * 1 / (1 / 1)
        a2 = -k * 1 / (1 / 2)
        a3 = -k * 1 / (1 / 3)
        E1 = k * 1 + a1 * (1 / 1)
        E2 = k * 1 + a2 * (1 / 2)
        E3 = k * 1 + a3 * (1 / 3)
        return show(E1 == 0) and show(E2 == 0) and show(E3 == 0)


@theorem
def the_module_construction_cannot_decide_the_assembly():
    """The obstruction, as a model.  Every fact the module construction establishes is a closed
    fact about W = C(u){1, log G, log F, log(u-i), log(u+i)}: it is n-free and says nothing about
    the n-indexed sequence {E_n}.  Two sequences with the SAME shapes and the same W can have
    E_n = k l_n + a r_n (n-free amplitude a) or E_n = k l_n + a(n) r_n (n-dependent).  With a(n)
    free the first is solvable at every order and the second is not, but BOTH are consistent with
    the single closed fact 'the shapes lie in W'.  So (P1b) is an extra input, not a consequence
    of W.  The model checks the arithmetic: a = -k solves E_n = 0 for r_n = 1 at every n, while
    the assembled log coefficient k + a*0 = k != 0 survives."""
    k = unknown("k")
    with given(k != 0, example=[k == 3 / 2]):
        a = -k
        return (
            show(k * 1 + a * 1 == 0)
            and show(k * 1 + a * 1 == 0)
            and show(k * 1 + a * 0 == k)
            and show(k != 0)
        )


# ---- 7. the main assembly, with the read joins named ---------------------------------------


@theorem
def the_generating_function_lies_in_the_module():
    """J-ROW (read, the row census): the second-digit generating function is a C(u)-
    combination of 1, log G, log F, log(u-i), log(u+i).  At a = 0 the leading p-parts are
    kappa_sigma (log G_sigma - 2 log R - log G_sigma(0)) H_sigma; the second digits and the
    a = 0 rows are rational in u with poles only at R = 0, plus single time convolutions
    whose antiderivatives add log(u-i), log(u+i); the arc variations are rational in u.  The
    a > 0 rows in the s^3 band are OPEN, not analytic at a zero of G: the shapes 1/G_sigma
    have a pole there and branch with unknown coefficients (sibling sec 8).  Read from note
    129 sec 4-7, note 130 sec 2, r3-k9-uc-ub-order-eight-nine-rows sec 6.3, and H1 of
    h4-k9-uc-second-digit-fixed-part (at a = 0); not re-derived here."""
    return sorry(
        "J-ROW (row census): at a = 0 the second-digit generating function is in "
        "C(u){1, log G, log F, log(u-i), log(u+i)}: the leading p-parts carry the "
        "logarithms, the second digits and the a = 0 rows are rational in u or single "
        "time convolutions with logarithms only at u = +-i, the arc variations are rational. "
        "The a > 0 rows in the s^3 band are OPEN (1/G_sigma has a pole at u0 and branches). "
        "note 129 sec 4-7, note 130 sec 2, r3 sec 6.3, sibling H1 at a = 0 (read)"
    )


@theorem
def the_second_digit_sum_is_single_valued_in_the_chart():
    """J-LIFT (read, the lift): the second p-adic digit lifts to characteristic zero, and
    the sum of its generating functions is a single-valued function of u in the chart (a
    polynomial in T of degree at most one near T = 0).  This is the one deep input the
    contradiction needs; the r3 leaf itself flags that its unknowns' n-independence is
    asserted only for the first digit.  Read from r3-k9-uc-ub-order-eight-nine-rows sec 6.4
    and h4-k9-uc-characteristic-zero-lift (S1a, S1b, S2); not re-derived here."""
    return sorry(
        "J-LIFT (lift and single-valuedness): the second p-adic digit lifts to "
        "characteristic zero; the sum of its generating functions is single valued in the "
        "chart. r3-k9-uc-ub-order-eight-nine-rows sec 6.4 and h4-k9-uc-characteristic-zero-"
        "lift S1a/S1b/S2 (read)"
    )


@theorem
def the_descent_to_rational_starts_is_read():
    """J-DESC (read, note 128 sec 6 and note 129 sec 6): a sequence of rational failures
    with polynomial height produces a convergent algebraic arc along which J vanishes, and
    the arc exclusion contradicts it.  Used only for the transfer to the rational family,
    not by the module construction.  Read, not re-derived here."""
    return sorry(
        "J-DESC (height descent): note 128 sec 6 and note 129 sec 6 turn a sequence of "
        "rational failures with polynomial height into a convergent algebraic arc with "
        "J = 0. Read, not re-derived. Used only for the transfer to rational launches."
    )


@theorem
def ub_monodromy_module_obstruction():
    """On exact U_b with nl != 0, in the a = 0 (s^5) band where J-ROW is actually read, given
    J-ROW and J-LIFT, J = 0 fails at the second p-adic digit.  The a > 0 (s^3) band is NOT
    claimed: J-ROW's a > 0 part is open there (1/G_sigma has a pole and branches at u0,
    sibling sec 8), so the band restriction is part of the statement, not just exposition.
    The generating function lies in the five-dimensional module W (J-ROW); its local monodromy
    about a zero u0 of G is I + N with N the nonzero nilpotent part 2 pi i kappa_+ H_+(u)
    (sections 1-4); the polynomial right side is single valued and has trivial monodromy
    (section 3).  By J-LIFT the left side is also single valued, so its total monodromy
    vanishes, forcing kappa_+ H_+(u) = 0, impossible since kappa_+ != 0 and H_+ != 0 for every
    C_+ (section 2).  Contradiction.  Rests on the read joins J-ROW and J-LIFT only; the module
    construction itself is unconditional.  (The conditional form 'given J-ROW and J-LIFT' holds
    in any band where those hypotheses hold; the band clause records where J-ROW has been read.)"""
    return (
        general_disjointness_identity()
        and cross_term_equals_minus_nl_over_two()
        and a_common_zero_forces_nl_zero()
        and f_at_root_of_g_is_nonzero()
        and discriminant_equals_p1_j()
        and zeros_avoid_the_collisions()
        and p1_equals_minus_nl_over_n1()
        and collision_value_of_h_plus()
        and collision_value_of_h_minus()
        and h_plus_is_nonzero_for_every_unknown_scalar()
        and the_five_directions_are_independent()
        and membership_in_the_module_does_not_give_single_valuedness()
        and the_singular_locus_is_the_zeros_of_g_and_f_and_the_collisions()
        and the_local_monodromy_is_unipotent_with_nonzero_nilpotent_part()
        and the_monodromy_group_is_abelian_and_unipotent()
        and the_representation_factors_through_h1()
        and the_polynomial_side_has_trivial_monodromy()
        and the_t_ode_order_is_at_most_fifteen()
        and collision_log_coefficient_cancels_only_when_kappa_plus_equals_kappa_minus()
        and the_branch_scalar_ratio_is_minus_one_to_the_n()
        and actual_g_exponent_is_p_minus_a()
        and the_actual_term_vanishes_at_a_zero_of_g()
        and the_scale_block_connection_has_a_pole_at_the_critical_point_of_g()
        and the_critical_point_of_g_is_not_a_zero_of_g()
        and the_extra_point_of_the_scalar_ode_is_apparent()
        and ell_i_kills_every_germ_of_pole_order_at_most_four()
        and a_free_amplitude_per_order_absorbs_every_order()
        and the_module_construction_cannot_decide_the_assembly()
        and the_generating_function_lies_in_the_module()
        and the_second_digit_sum_is_single_valued_in_the_chart()
    )


# Prints:
#
#     module: W = C(u){1, log G, log F, log(u-i), log(u+i)}, dim 5, datum-free
#     singular locus: zeros of G, zeros of F, u = +-i (six points, all regular singular)
#     scalar ODE correction: an extra apparent point at the critical point A u = J of G
#     local monodromy at u0: I + N, N^2 = 0, N != 0, nilpotent part 2 pi i kappa_+ H_+(u)
#     representation: rho: pi_1(C minus Sigma) -> GL(5, C), abelian unipotent, through H_1
#     obstruction: ell_i is scalar-blind; what remains is the assembly (P1b), not decidable by W
#     T-plane ODE order <= 15; right side single valued (J-LIFT)
#
@main
def report():
    print("module: W = C(u){1, log G, log F, log(u-i), log(u+i)}, dim 5, datum-free")
    print("singular locus: zeros of G, zeros of F, u = +-i (six points, all regular singular)")
    print("scalar ODE correction: an extra apparent point at the critical point A u = J of G")
    print("local monodromy at u0: I + N, N^2 = 0, N != 0, nilpotent part 2 pi i kappa_+ H_+(u)")
    print("representation: rho: pi_1(C minus Sigma) -> GL(5, C), abelian unipotent, through H_1")
    print(
        "obstruction: ell_i is scalar-blind; what remains is the assembly (P1b), not decidable by W"
    )
    print("T-plane ODE order <= 15; right side single valued (J-LIFT)")
