"""The first-digit identity forces exact U_b; the carry then needs only the second digit.

Leaf h4-k9-uc-arithmetic-descent-carry, second pass.  This program checks the
exact algebra of the FIRST-DIGIT generating function of note 129 section 5 on the
apsidal family, and the exact U_b constant-point algebra the carry consumes.  It
models no power series, no monodromy, no integral and no ideal quotient.

What this pass adds.  The earlier pass reduced the carry to "note 125's descent
with the characteristic-zero no-arc theorem D4", and it reached the arc's two
U_b conditions by two separate read steps: q1 = n^2 - l^2 = 0 by the height lemma
(h77 Lemma 1) and N2 = 0 by invoking the boundary leaf's N2-free extension.  This
pass shows both conditions follow from the FIRST DIGIT ALONE.  The first-digit
identity (5) of note 129 section 5,

    Phi(u) = sum_sigma (e.g_sigma) [C_sigma/R^3 + D Y3^2/R^5](sigma T) = constant,

is a finite (two-unknown) assembly: note 129 section 5 says every finite list of
its equations "is a linear system in the same two unknowns C_+, C_-", so it does
not use the census.  Writing its numerator Phi(u) R(u)^5 as a polynomial in u:

  * its odd part is 4 nl D (alpha_+ - alpha_-) u (1 - u^2)  (the weight difference
    times the fixed germ 4 nl D (u - u^3) of the sibling leaves), and
  * its even part, at equal weights, is al[(C_+ + C_-) + 2 D n^2] R(u)^2
    + 8 al D u^2 (l^2 - n^2).

Phi(u) = constant forces Phi(u) R(u)^5 to be a degree-four polynomial equal to
c R(u)^5, hence identically zero (the coefficient of u^10 forces c = 0).  The odd
part then forces alpha_+ = alpha_-, and the even part forces l^2 = n^2.  So,
under the reading J9, the descent's arc lies in exact U_b, and it lies there by
the first digit alone.  The
census (S1b) is therefore needed only for the SECOND digit; the first-digit
localization of the arc is census-free.

Consequences carried into the markdown: the height lemma (h77 Lemma 1) and the
boundary leaf's N2-free extension are not needed by the carry; the no-arc theorem
D4 need only cover arcs already in exact U_b; and the carry's obstruction is
unchanged, the second-digit assembly (the census S1b).

Joins made by reading or by hand (the .md lists them in full, with sources):

  J1  Note 125 secs 1 to 6 (read).  The chart-free descent core: a sequence with
      F_<k = O_k(s^k) in a compact family of bounded coordinates either forces a
      convergent algebraic arc with F = 0 to all orders, or contradicts the
      minimality of the least algebraic set.  Its inputs are boundedness, the
      coefficient degree bound O(j+1), polynomial height and a no-arc theorem.
  J2  Note 126 sec 4 and note 129 sec 6 (read).  Adjoining a bounded reciprocal
      "in place of 1/g"; subpower size; the rescaling substitution s = sigma^m.
  J3  Notes 186 sec 1, 4 and 187 secs 1, 2, 4 (read).  The apsidal chart
      Y(u) = (1-u^2)N + 2uP, R = 1+u^2, aT = u+u^3/3, Y3 = n(1-u^2)+2lu; the
      signed-time derivative +a/R d/du for the plus branch and -a/R d/du for the
      minus branch; the order-six determinant 8 i nl (n^2-l^2).
  J4  Note 128 sec 2 and 3, note 129 secs 4, 5, 7 (read).  The chart
      Y = B(1-U^2, 2U), R = B(1+U^2); "evaluate the sigma term at time sigma T";
      the two branches differ by T -> -T, so the branch at time -T has parameter
      -u and third component Y3(-u) (r3-k9-uc-ub-order-eight-nine-rows J4 states
      the same: L_sigma(T) = g(ell_sigma(sigma T) - ell_sigma(0)) H_sigma(sigma T)).
  J5  Note 187 sec 2 (read).  The launch weights are A = N.g_+ and C = N.g_-,
      with g_+ = (1,-i,0)/2, g_- = (1,i,0)/2, so alpha_+ - alpha_- = i N2; and on
      exact U_b A = C = N1/2.  The launch phase convention is h77 join 3, "not
      checked" (h4-k9-uc-ub-monodromy-nonzero J8).  NAMED READING: alpha_+ =
      alpha_- if and only if N2 = 0.
  J6  Leaves h4-k9-uc-ub-boundary-and-a-positive, h4-k9-uc-ub-monodromy-nonzero,
      h4-k9-uc-characteristic-zero-lift, h4-k9-uc-logarithm-descent-assembly and
      h4-k9-uc-degree-one-obstruction (read).  The BOUNDARY leaf's hypothesis list
      (H1) to (H4) = {N.N = P.P = 1, N.P = 0; nl != 0; Dbar != 0; rho^2 >= mu and
      1 - n^2 >= mu}.  The MONODROMY leaf's own list is (Ub1) to (Ub4) =
      {N2 = 0, l^2 = n^2, nl != 0; N.N = P.P = 1, N.P = 0; N1 != 0; Dbar != 0},
      which does NOT contain the tilt bounds 1 - n^2 >= mu or rho^2 >= mu; the
      earlier text misattributed (H1) to (H4) to the monodromy leaf.  The
      no-arc theorem D4 and its named steps (the lift K5' with its census S1b,
      uniform in n; the row calculus K4); the U_b collapse of the first-digit
      numerator (degree-one leaf Propositions 1 to 3).
  J7  Leaf h77-degenerate-apsidal-cases sec 1 (read): Lemma 1, the height lemma.
      Kept in the markdown as an ALTERNATIVE route to q1 = 0; no longer needed.
  J8  The chart transport (by hand, the load-bearing interface): the descent is
      run with the apsidal identities and w = Y.V = 0.  The apsidal family is the
      degenerate locus of the notes 125/126/129 nonvanishing conditions.
  J9  READING.  The descent's arc satisfies the first-digit identity (5) at EACH
      of its points, not only at its constant point.  The arc is where the tie
      series vanishes to all orders, and (5) is the first-digit content of the
      order-N equations.  Note 129 sec 5 states (5) at the constant point only;
      the extension to the whole arc is this reading.
  J10 READING (the eps = 0 bookkeeping).  The order-nine assembly adjoins the
      reciprocals of nl (|nl| >= mu), N1 (N1^2 >= 1/2) and the fixed mass
      constant Dbar, and NOT 1/(n^2 - l^2); read from the assembly leaf Theorem 2
      Remark ("the proof nowhere uses n^2 - l^2 != 0") and Proposition 4.  This
      is a READING, not a proof.  The boundary and monodromy leaves' J2, and note
      187 sec 2 for its own reflected-quadratic route (which ASSUMES |n^2 - l^2|
      bounded below), read 1/(n^2 - l^2) as adjoined.  On U_b q1 = n^2 - l^2 = 0,
      so on the siblings' reading that reciprocal is unbounded, eps > 0, and the
      eps = 0 conclusion fails.  eps = 0 is therefore conditional on J10; the
      alternative is recorded by a_vanishing_reciprocal_is_unbounded.

Run with --sorries to list every step that is not shown.
"""

from chemlean import *


def R_of(x):
    """R(u) = 1 + u^2 = a T'(u)."""
    return 1 + x**2


def Y3_of(x, n, lpar):
    """Y3(u) = k.Y(u) = n(1-u^2) + 2 l u, the third component in the apsidal chart."""
    return n * (1 - x**2) + 2 * lpar * x


# ---- 1. the first-digit numerator and its odd part ------------------------------------------


@theorem
def the_first_digit_numerator_odd_part_is_the_weight_difference():
    """The first-digit numerator is

        Phi(u) R(u)^5 = alpha_+ [C_+ R^2 + D Y3(u)^2] + alpha_- [C_- R^2 + D Y3(-u)^2],

    the branch at time -T contributing Y3(-u) (J4).  Its odd part is the weight
    difference times the fixed germ 4 nl D (u - u^3); equivalently

        Phi(u) R(u)^5 - Phi(-u) R(-u)^5 = 8 nl D (alpha_+ - alpha_-)(u - u^3).

    So the first-digit identity Phi(u) = constant, which makes Phi even, forces
    alpha_+ = alpha_-.  No reciprocal and no census is used: this is the odd part of
    the degree-four numerator of the two-unknown first-digit assembly.
    """
    u, ap, am, Cp, Cm, D, n, lpar = (
        unknown(s) for s in ("u", "ap", "am", "Cp", "Cm", "D", "n", "l")
    )

    def phi_r5(x):
        return ap * (Cp * R_of(x) ** 2 + D * Y3_of(x, n, lpar) ** 2) + am * (
            Cm * R_of(x) ** 2 + D * Y3_of(-x, n, lpar) ** 2
        )

    return show(phi_r5(u) - phi_r5(-u) == 8 * n * lpar * D * (ap - am) * (u - u**3))


@theorem
def the_first_digit_identity_forces_equal_weights():
    """Phi(u) = constant makes Phi even, so Phi(u) R(u)^5 = Phi(-u) R(-u)^5.  By the
    odd-part identity at u = 2 (Phi(2) R(2)^5 - Phi(-2) R(-2)^5 = -48 nl D (alpha_+ - alpha_-)),
    with nl != 0 and D != 0, this forces alpha_+ = alpha_-.

    By J5 (the weight convention alpha_+ - alpha_- = i N2) this is exactly N2 = 0:
    the first-digit identity puts the arc on the N2 = 0 sheet of the apsidal family.
    """
    ap, am, Cp, Cm, D, n, lpar = (unknown(s) for s in ("ap", "am", "Cp", "Cm", "D", "n", "l"))

    def phi_r5(x):
        return ap * (Cp * R_of(x) ** 2 + D * Y3_of(x, n, lpar) ** 2) + am * (
            Cm * R_of(x) ** 2 + D * Y3_of(-x, n, lpar) ** 2
        )

    with given(
        phi_r5(2) == phi_r5(-2),
        n * lpar * D != 0,
        example=[ap == 1, am == 1, Cp == 1, Cm == 1, D == 1, n == 1, lpar == 1],
    ):
        return show(ap == am)


@theorem
def the_equal_weight_first_digit_numerator_collapses_off_u_b():
    """At equal weights alpha_+ = alpha_- = al the first-digit numerator is

        Phi(u) R(u)^5 = al[(C_+ + C_-) + 2 D n^2] R(u)^2 + 8 al D u^2 (l^2 - n^2).

    On l^2 = n^2 the second term drops and this is the collapse of the degree-one
    leaf (Proposition 2); off it, the correction is exactly 8 al D u^2 (l^2 - n^2).
    """
    u, al, Cp, Cm, D, n, lpar = (unknown(s) for s in ("u", "al", "Cp", "Cm", "D", "n", "l"))

    def phi_r5(x):
        return al * (Cp * R_of(x) ** 2 + D * Y3_of(x, n, lpar) ** 2) + al * (
            Cm * R_of(x) ** 2 + D * Y3_of(-x, n, lpar) ** 2
        )

    return show(
        phi_r5(u)
        == al * ((Cp + Cm) + 2 * D * n**2) * R_of(u) ** 2 + 8 * al * D * u**2 * (lpar**2 - n**2)
    )


# ---- 2. the const condition forces the tie, by the degree-four numerator alone --------------


@theorem
def the_const_condition_reduces_to_two_equations():
    """With the collapsed numerator N(u) = al S R(u)^2 + 8 al Y u^2, where
    S = (C_+ + C_-) + 2 D n^2 and Y = D (l^2 - n^2), the const condition
    N(u) = c R(u)^5 holds as polynomials.  Evaluating at u = 0, 1, 2 and using
    al != 0 gives the two equations 28 S = 8 Y and 3100 S = 32 Y.
    """
    al, S, Y, c = (unknown(s) for s in ("al", "S", "Y", "c"))

    def num(x):
        return al * S * R_of(x) ** 2 + 8 * al * Y * x**2

    with given(
        num(0) == c * R_of(0) ** 5,
        num(1) == c * R_of(1) ** 5,
        num(2) == c * R_of(2) ** 5,
        al != 0,
        example=[al == 1, S == 0, Y == 0, c == 0],
    ):
        return show(28 * S == 8 * Y) and show(3100 * S == 32 * Y)


@theorem
def the_two_equations_force_the_tie():
    """The two equations 28 S = 8 Y and 3100 S = 32 Y with Y = D (l^2 - n^2) and D != 0
    have the unique solution S = 0, l^2 = n^2.  So the const condition, hence the
    first-digit identity, forces the tie n^2 = l^2.

    This is the whole content of the height lemma's conclusion (J7) obtained from the
    first digit, with no rationality or height input.
    """
    S, Y, D, lpar, n = (unknown(s) for s in ("S", "Y", "D", "l", "n"))
    with given(
        28 * S == 8 * Y,
        3100 * S == 32 * Y,
        D * (lpar**2 - n**2) == Y,
        D != 0,
        example=[S == 0, Y == 0, D == 1, lpar == 1, n == 1],
    ):
        return show(lpar**2 == n**2)


@theorem
def the_first_digit_identity_forces_exact_u_b():
    """Composing section 1 and section 2: the first-digit identity (5) forces
    alpha_+ = alpha_- and n^2 = l^2.  By J5 alpha_+ = alpha_- is N2 = 0, so the
    descent's arc lies in exact U_b = {N2 = 0, n^2 = l^2}.

    Every input is the two-unknown first-digit assembly; the census is not used.
    """
    return the_first_digit_identity_forces_equal_weights() and the_two_equations_force_the_tie()


# ---- 3. the exact U_b constant-point algebra the carry consumes -----------------------------


@theorem
def ub_projection_square():
    """On exact U_b: N1^2 + n^2 = 1, P1^2 + Q + l^2 = 1, N1 P1 + nl = 0 and l^2 = n^2 give
    N1^2 Q = 1 - 2 n^2, with Q = P2^2.  No sign of nl enters."""
    N1, P1, Q, nl, lpar, n = (unknown(s) for s in ("N1", "P1", "Q", "nl", "l", "n"))
    with given(
        N1**2 + n**2 == 1,
        P1**2 + Q + lpar**2 == 1,
        N1 * P1 + nl == 0,
        lpar**2 == n**2,
        nl**2 == n**2 * lpar**2,
        example=[N1 == 4 / 5, P1 == -9 / 20, Q == 7 / 16, nl == 9 / 25, lpar == 3 / 5, n == 3 / 5],
    ):
        return show(1 - 2 * n**2 == N1**2 * Q)


@theorem
def ub_n_squared_is_at_most_one_half():
    """On exact U_b the projection square Q = P2^2 >= 0, and N1^2 Q = 1 - 2 n^2 with N1 != 0,
    give n^2 <= 1/2; the boundary is Q = 0, i.e. P2 = 0."""
    N1, P1, Q, nl, lpar, n = (unknown(s) for s in ("N1", "P1", "Q", "nl", "l", "n"))
    with given(
        N1**2 + n**2 == 1,
        P1**2 + Q + lpar**2 == 1,
        N1 * P1 + nl == 0,
        lpar**2 == n**2,
        nl**2 == n**2 * lpar**2,
        Q >= 0,
        N1 != 0,
        example=[N1 == 4 / 5, P1 == -9 / 20, Q == 7 / 16, nl == 9 / 25, lpar == 3 / 5, n == 3 / 5],
    ):
        return show(n**2 <= 1 / 2)


@theorem
def on_the_tie_locus_the_half_density_is_the_normal_product():
    """On l^2 = n^2 with rho^2 = n^2 + l^2, the normal product satisfies nl^2 = rho^4/4 and
    the common square is n^2 = l^2 = rho^2/2; so |nl| = rho^2/2, independent of the sign."""
    n, lpar, nl, rho2 = (unknown(s) for s in ("n", "l", "nl", "rho2"))
    with given(
        lpar**2 == n**2,
        nl**2 == n**2 * lpar**2,
        rho2 == n**2 + lpar**2,
        example=[n == 3 / 5, lpar == 3 / 5, nl == 9 / 25, rho2 == 18 / 25],
    ):
        return show(nl**2 == rho2**2 / 4) and show(2 * n**2 == rho2)


@theorem
def the_apsidal_launch_has_zero_radial_outer_velocity():
    """On the apsidal family the outer radial velocity vanishes, w = e.z = 0.

    With Y = S N and z = sqrt(S) V one has (Y.V)^2 = S w^2; the apsis Y.V = 0 and S > 0
    give w = 0.  Notes 125 (1), 126 (5) and 129 sec 5 all require w bounded away from zero,
    so the apsidal family is exactly their degenerate locus.
    """
    YV, S, w = (unknown(s) for s in ("YV", "S", "w"))
    with given(S * w**2 == YV**2, S > 0, YV == 0, example=[YV == 0, S == 4, w == 0]):
        return show(S * w**2 == 0) and show(w**2 == 0) and show(w == 0)


@theorem
def the_note_129_nonvanishing_product_vanishes_at_the_apsis():
    """The note-129 sec 5 nonvanishing product w(3w^2 - K)(2K - 3w^2)(3K - w^2) is zero at
    w = 0; K > 0 makes the three bracket factors nonzero there.  The reciprocal that note
    129 adjoins is therefore unbounded on the apsidal family."""
    w, K = (unknown(s) for s in ("w", "K"))
    with given(w == 0, K > 0, example=[w == 0, K == 2]):
        return (
            show(w * (3 * w**2 - K) * (2 * K - 3 * w**2) * (3 * K - w**2) == 0)
            and show(3 * K != 0)
            and show(2 * K != 0)
        )


# ---- 4. the reciprocal bookkeeping: eps = 0 --------------------------------------------------


@theorem
def the_family_floor_caps_the_reciprocals():
    """IF the order-nine assembly adjoins only the reciprocals of nl, 1 - n^2 and rho^2 (the
    reading J10), the family bounds nl^2 >= mu^2, 1 - n^2 >= 1/2 and rho^2 >= mu with mu > 0 make
    1/nl^2 <= 1/mu^2, 1/(1 - n^2) <= 2 and 1/rho^2 <= 1/mu: those three reciprocals are bounded.
    This proves the boundedness of the listed reciprocals; that they are the exact identity set is
    the reading J10, not this theorem."""
    nl, N1sq, rho2, mu = (unknown(s) for s in ("nl", "N1sq", "rho2", "mu"))
    with given(
        nl * nl >= mu * mu,
        N1sq >= 1 / 2,
        rho2 >= mu,
        mu > 0,
        nl != 0,
        N1sq > 0,
        rho2 > 0,
        example=[nl == 1, N1sq == 3 / 4, rho2 == 3 / 4, mu == 1 / 2],
    ):
        return (
            show(1 / (nl * nl) <= 1 / (mu * mu))
            and show(1 / N1sq <= 2)
            and show(1 / rho2 <= 1 / mu)
        )


@theorem
def a_vanishing_reciprocal_is_unbounded():
    """If the adjoined quantity q1 = n^2 - l^2 is nonzero but at most eps, then 1/q1 is at least
    1/eps.  So on a near-tie sequence (q1 -> 0) an adjoined 1/q1 grows like a negative power of s:
    its size exponent is positive, and the eps = 0 zero-loss argument does not apply to it.  On
    exact U_b, q1 = 0 identically.  This records the consequence of the boundary/monodromy
    leaves' reading that the order-nine descent adjoins 1/(n^2 - l^2) (J10), the alternative to
    the assembly leaf's reading."""
    q1, eps = (unknown(s) for s in ("q1", "eps"))
    with given(q1 > 0, q1 <= eps, eps > 0, example=[q1 == 1, eps == 2]):
        return show(1 / q1 >= 1 / eps)


@theorem
def eps_zero_gives_statement_r():
    """With no growing adjoined reciprocal the size exponent is eps = 0, so
    eps*(delta+gamma) = 0 < 1 for every delta, gamma: Statement R holds with room to spare."""
    delta, gamma = (unknown(s) for s in ("delta", "gamma"))
    return show(0 * (delta + gamma) == 0) and show(0 * (delta + gamma) < 1)


@theorem
def rescaling_is_vacuous_at_eps_zero():
    """At eps = 0 the substitution s = sigma^m sends eps to m*0 = 0 and kappa to kappa/m, so
    the product stays eps*kappa = 0: rescaling cannot create a loss that was not there."""
    kappa, m = (unknown(s) for s in ("kappa", "m"))
    with given(m > 0, example=[kappa == 1, m == 1]):
        return show((m * 0) * (kappa / m) == 0 * kappa)


@theorem
def a_growing_reciprocal_attains_the_borderline():
    """In the r2 toy the adjoined reciprocal w = s^(-a) has size exponent eps = a >= 1 and
    gamma = 1/a, so eps*(delta+gamma) >= eps*gamma = 1: Statement R fails exactly when a
    growing reciprocal is adjoined.  On U_b none is (the order-nine route adjoins 1/nl, not
    1/(n^2 - l^2))."""
    a = unknown("a")
    with given(a >= 1, example=[a == 2]):
        return show(a * (1 / a) == 1) and show(a * (1 / a) >= 1)


@theorem
def the_order_six_determinant_dies_on_u_b():
    """On l^2 = n^2 the factor n^2 - l^2 of the order-six pole determinant 8 i nl (n^2 - l^2)
    vanishes.  So the order-six route of note 187 keeps its two poles alive only by adjoining
    1/(n^2 - l^2), the quantity that tends to zero on U_b; note 187's family does not contain
    U_b."""
    nl, n, lpar = (unknown(s) for s in ("nl", "n", "l"))
    with given(
        lpar**2 == n**2, nl**2 == n**2 * lpar**2, example=[n == 3 / 5, lpar == 3 / 5, nl == 9 / 25]
    ):
        return show(nl * (n**2 - lpar**2) == 0)


@theorem
def the_order_nine_separating_constant_ignores_q1():
    """The u-coefficient 4 D nl of the tide numerator C_+ R^2 + D Y3^2 involves only nl, not
    q1 = n^2 - l^2; on l^2 = n^2 with D != 0 and nl != 0 it is nonzero.  The order-nine
    monodromy route needs no reciprocal of q1.

    This checks the separating coefficient only.  It does NOT show that the whole descent's
    identity set omits 1/(n^2 - l^2); that is the reading J10, and the sibling leaves read the
    opposite (J10 in the module docstring)."""
    D, nl, n, lpar = (unknown(s) for s in ("D", "nl", "n", "l"))
    with given(
        D != 0,
        nl != 0,
        lpar**2 == n**2,
        nl**2 == n**2 * lpar**2,
        example=[D == -1 / 18, nl == 9 / 25, n == 3 / 5, lpar == 3 / 5],
    ):
        return show(4 * D * nl != 0)


@theorem
def the_minus_branch_value_at_a_root_of_g_is_nonzero():
    """At a zero u0 of G the minus-branch quadratic satisfies F(u0) = nl u0 / A.  With nl != 0,
    A != 0 and u0 != 0 (G(0) = A != 0) this is nonzero, so log F is analytic at u0.  No
    restriction on N2 or n^2 is used."""
    nl, A, u0 = (unknown(s) for s in ("nl", "A", "u0"))
    with given(nl != 0, A != 0, u0 != 0, example=[nl == 9 / 25, A == 2 / 5, u0 == 1 / 3]):
        return show(nl * u0 / A != 0)


# ---- 5. the carry, with every unshown step named ---------------------------------------------


@theorem
def arithmetic_descent_carry():
    """The U_b carry, second pass, with every analytic, algebraic and external input named.

    Shown here: the first-digit odd-part identity and that the first-digit identity forces
    alpha_+ = alpha_- (hence N2 = 0, J5) and n^2 = l^2, so the arc lies in exact U_b by the
    first digit alone (no census); the U_b constant-point algebra (N1^2 Q = 1 - 2 n^2,
    n^2 <= 1/2, nl^2 = rho^4/4); the vanishing of the apsidal radial velocity and of the
    note-129 nonvanishing product at w = 0; the bounded reciprocals 1/nl, 1/(1-n^2), 1/rho^2
    (conditional on the reading J10 for the identity set) and that a reciprocal of a vanishing q1
    is unbounded; the vanishing of the order-six determinant on U_b and the q1-independence of
    the order-nine separating constant 4 D nl; the nonzero minus-branch value F(u0) = nl u0/A;
    and the exponent arithmetic (eps = 0, conditional on J10).

    Missing: the chart-free descent core of note 125, the degree growth of the apsidal tie
    series, and the characteristic-zero no-arc theorem D4 with its own named steps.  Named
    sorries S1 to S3 below.  S1 is read, S2 is by hand, S3 is read from a source whose own second
    reader records status gap; eps = 0 rests on the reading J10 and is contested, because the
    sibling leaves read 1/(n^2 - l^2) as adjoined.
    """
    return (
        the_first_digit_numerator_odd_part_is_the_weight_difference()
        and the_first_digit_identity_forces_equal_weights()
        and the_equal_weight_first_digit_numerator_collapses_off_u_b()
        and the_const_condition_reduces_to_two_equations()
        and the_two_equations_force_the_tie()
        and the_first_digit_identity_forces_exact_u_b()
        and ub_projection_square()
        and ub_n_squared_is_at_most_one_half()
        and on_the_tie_locus_the_half_density_is_the_normal_product()
        and the_apsidal_launch_has_zero_radial_outer_velocity()
        and the_note_129_nonvanishing_product_vanishes_at_the_apsis()
        and the_family_floor_caps_the_reciprocals()
        and a_vanishing_reciprocal_is_unbounded()
        and eps_zero_gives_statement_r()
        and rescaling_is_vacuous_at_eps_zero()
        and a_growing_reciprocal_attains_the_borderline()
        and the_order_six_determinant_dies_on_u_b()
        and the_order_nine_separating_constant_ignores_q1()
        and the_minus_branch_value_at_a_root_of_g_is_nonzero()
        and sorry(
            "S1 (descent core). If a near-tie sequence in a compact family of bounded "
            "coordinates has F_<k = O_k(s^k) for every fixed k, with F = sum s^j J_j and J_j "
            "of degree O(j+1) and polynomial height, then either some minimal prime over s "
            "carries a convergent algebraic arc with F = 0 to all orders, or the sequence "
            "contradicts the minimality of the least algebraic set. Read from note 125 secs 2 "
            "to 6 (and note 129 sec 6); not re-derived here."
        )
        and sorry(
            "S2 (degree growth). For the apsidal tie series J = sum s^j J_j of note 187 sec 2 "
            "the coefficient J_j has degree O(j+1) in the bounded coordinates, by the same "
            "induction note 129 sec 1 writes for its neighbour family. By hand for the apsidal "
            "chart; not written out."
        )
        and sorry(
            "S3 (no-arc theorem, D4). No convergent algebraic arc in {n^2 = l^2} through exact "
            "U_b with nl != 0 and D != 0 has J = 0 to all orders. By section 1 the carry needs "
            "only arcs ALREADY in exact U_b, so this is D4 restricted to U_b, read from "
            "h4-k9-uc-logarithm-descent-assembly Theorem 1; it is itself conditional on the "
            "second-digit lift K5' (census S1b, uniform in n) and the row calculus K4, and its "
            "r3 source (r3-k9-uc-ub-order-eight-nine-rows) carries the second reader's status "
            "gap: K4 and K5 are hand joins with no written proof."
        )
    )


# Prints:
#
#     First-digit identity forces exact U_b (equal weights and n^2 = l^2); U_b closed-range
#     algebra, apsidal degeneracy and the conditional zero-loss bookkeeping checked
#
@main
def report():
    print(
        "First-digit identity forces exact U_b (equal weights and n^2 = l^2); U_b closed-range "
        "algebra, apsidal degeneracy and the conditional zero-loss bookkeeping checked"
    )
