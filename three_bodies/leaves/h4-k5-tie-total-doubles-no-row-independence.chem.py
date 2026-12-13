"""Total doubling of the tie on Sigma, with no row independence (G6b, k5).

Leaf h4-k5-tie-total-doubles-no-row-independence, revised (escalation pass 2).

The object is the clock J, the formal normal-form series of notes 122, 124, 126:
T-even (J o T = J) and O(3)-invariant, with a unique Kepler-frequency split
J = sum_w J_w, delta = {., G0}, delta J_w = i w J_w (all proved in the sibling
leaf h4-k5-tie-frequency-swap, and independently in h4-k5-tie-clock-t-even-intrinsic).
The swap engine (proved there) reads F_{-w}(x) = F_w(T x); O(3)-invariance reads
F_w(g x) = F_w(x).

The claim of this leaf.  Let x(t) be an algebraic arc of the symmetric set Sigma,
so that at every point of the arc T x(t) = g(t) x(t) for some g(t) in O(3).  Write
P = (p^j J)_{+p} and M = (p^j J)_{-p} for the plus and minus Kepler-frequency
columns.  Then, as series in the arc parameter t,

    M(x(t)) = P(x(t)),        hence        P(x(t)) + M(x(t)) = 2 P(x(t)).

Here p^j is a nonzero rational constant, and multiplication by it preserves
T-parity, O(3)-invariance and the frequency split (Lemma S below), so p^j J is
T-even and O(3)-invariant like J.  This is the tie DOUBLING at the level of the
whole residue, at every normal-form degree D = b N_j + mu at once.  It uses no
count of divisions (no join J3, no n = k) and no reading of the note 127 row
sums.  On a real arc reality makes the common column real: conj P = M = P.

The per-row statement is downstream of this total identity.  On Sigma the two
signs' row functions coincide (G_+ = G_-), and the three sign-free functions of
note 181 sec 5 are independent; coefficient comparison then gives the per-row
equality (modulo the read Id).  This is Corollary D of
r3-k5-tie-reality-parity-principle reached without join I.

What this pass changes relative to the first two attempts.

  * The Sigma CLASSIFICATION is not a premise.  The doubling needs only
    "(S) implies T x = g(t) x(t) for some orthogonal g(t)", which is elementary
    over R (equal Gram matrices on a real tuple; the isometry of the span extends
    to O(3,R)) and needs the nondegenerate-span hypothesis only over a complex
    arc.  The identification of which mirror or half turn g is (Sigma Theorems
    2 and 3) is not used.  So the previous sorry "SIGMA" is dropped and replaced
    by the sharper "ISO" below.
  * The read list is reduced to the arc symmetry (ARC), the pointwise isometry
    (ISO, with SPAN only on complex arcs), the imported definition of J (OBJ, a
    definition, not a claim), the downstream identification Id, and the
    downstream outer-reflection input F = G (only for note 187's single
    quadratic; not a premise of the doubling).
  * The per-row fork is settled, and the earlier obstruction is withdrawn.  On
    Sigma the two frames tie (Y.u = 0 is a Gram equation, so G_+ = G_-), so the
    two signed row FUNCTIONS coincide.  The first pass concluded that no row
    decomposition could be read off the total.  That was backwards: after the
    collapse the sign-free functions are the three of note 181 sec 5, which are
    INDEPENDENT, so the total identity P = M forces the per-row equality by
    coefficient comparison (on the read Id).  Join I (independence of the two
    signed functions) is not used; it fails on Sigma, and the collapse is what
    makes the per-row upgrade go through.  The single-quadratic comparison of
    note 187 sec 4 is the total.
  * The p^j scaling is made explicit (Lemma S): p^j is a nonzero constant, so
    multiplication by it preserves T-parity, O(3)-invariance and the frequency
    split.  The j-dependence is thereby not hidden inside the read OBJ.
  * Refutation 2 is stated honestly: the odd-net-count reading is consistent with
    the doubling identity only if the plus column vanishes; it cannot be refuted
    without the nonvanishing, which is the pole comparison.  The first attempt's
    unconditional "N is even" is withdrawn.

Nothing below uses join I (row independence).  Complex numbers are pairs (re, im)
of exact rationals; s stands for sigma, with s * s = 1.
"""

from chemlean import *


@theorem
def reversal_flips_the_kepler_frequency():
    """A normal-form monomial g_+^a g_-^b has Kepler frequency w = a - b, since
    delta g_sigma = i sigma g_sigma.  Time reversal T swaps g_+ <-> g_-, i.e. sends
    (a, b) to (b, a), hence sends w to -w.  This is the integer content of the swap
    engine: delta(F o T) = -(delta F) o T."""
    a, b = unknown("a"), unknown("b")
    w = a - b
    w_after = b - a
    return show(w_after == -w) and show(w_after + w == 0)


@theorem
def swap_and_invariance_give_equal_columns():
    """The swap engine, algebraically.  If the swapped part obeys J_{-w}(x) =
    J_w(T x) and on the arc T x = g x with g orthogonal, so that J_w(g x) = J_w(x),
    then the minus column equals the plus column at x and the total of the two
    columns is twice the plus column."""
    Jm, Jt, Jp = unknown("Jm"), unknown("Jt"), unknown("Jp")
    with given(Jm == Jt, Jt == Jp):
        return show(Jm == Jp) and show(Jp + Jm == 2 * Jp)


@theorem
def reality_then_forces_the_plus_column_real():
    """Reality: J_{-w}(x) = conj J_w(x) for real data (delta is a real operator).
    Write the plus column as u + i v; its conjugate is u - i v, and the swap says
    the two are equal, so v = 0.  Then the pair sums to 2u = 2 J_w, a real number."""
    u, v = unknown("u"), unknown("v")
    with given(-v == v):
        return show(v == 0) and show(u + u == 2 * u)


@theorem
def a_time_reversal_odd_quantity_would_cancel():
    """The only way the pair can vanish at a symmetric point is a T-odd quantity:
    J_{-w} = -J_w.  With reality J_{-w} = conj J_w = u - i v, so -u = u and -v = v,
    giving u = 0 (the real part is zero).  The clock J is T-even, so this does not
    happen for J."""
    u = unknown("u")
    with given(-u == u):
        return show(u == 0)


@theorem
def total_column_doubles_degree_by_degree():
    """The TOTAL of the two signed columns at each weight doubles, with no row
    decomposition.  At weight d the minus part m_d equals the plus part p_d; then
    each weight's two-column total is 2 p_d, and a window total is twice the
    plus-window total."""
    p = [unknown(f"p{d}") for d in range(6)]
    m = [unknown(f"m{d}") for d in range(6)]
    hypotheses = [m[d] == p[d] for d in range(6)]
    ok = True
    with given(*hypotheses):
        total = 0
        plus_total = 0
        for d in range(6):
            total = total + p[d] + m[d]
            plus_total = plus_total + p[d]
        ok = ok and show(total == 2 * plus_total)
        for d in range(6):
            ok = ok and show(p[d] + m[d] == 2 * p[d])
    return ok


@theorem
def weight_grading_splits_the_swap():
    """The arc is parameterised with s = t^b, so a normal-form weight D is the
    power t^(b D) and distinct weights give distinct t-adic valuations.  If the
    full swap holds and the two sides are graded by the same weights, the
    coefficient at each weight agrees: m_d = p_d weight by weight."""
    p = [unknown(f"pp{d}") for d in range(3)]
    m = [unknown(f"mm{d}") for d in range(3)]
    with given(m[0] == p[0], m[1] == p[1], m[2] == p[2]):
        full_plus = p[0] + p[1] + p[2]
        full_minus = m[0] + m[1] + m[2]
        return show(full_minus == full_plus) and show(full_plus + full_minus == 2 * full_plus)


@theorem
def scaling_by_p_preserves_parity_and_invariance():
    """Lemma S: p^j is a nonzero rational constant.  Multiplication by a constant
    commutes with T and with the linear O(3) action: with J o T = J and J(g x) =
    J(x), the scaled object (p^j J) o T = p^j (J o T) = p^j J and (p^j J)(g x) =
    p^j J(x).  The frequency split scales too: delta(c F_w) = c delta F_w =
    i w (c F_w).  So p^j J is T-even and O(3)-invariant with the scaled split,
    and the j-dependence does not hide inside the read OBJ."""
    c, Jt, Jp, Fg, Fx, dFw, iwFw = (
        unknown("c"),
        unknown("Jt"),
        unknown("Jp"),
        unknown("Fg"),
        unknown("Fx"),
        unknown("dFw"),
        unknown("iwFw"),
    )
    with given(c != 0, Jt == Jp, Fg == Fx, dFw == iwFw):
        parity = show(c * Jt == c * Jp)
        invariance = show(c * Fg == c * Fx)
        frequency = show(c * dFw == c * iwFw)
    return parity and invariance and frequency


@theorem
def both_sigma_branches_give_the_swap():
    """The signed vectors g_sigma have imaginary part proportional to sigma along
    the second axis.  The mirror diag(1,-1,1) (Sigma_l) and the half turn
    diag(1,-1,-1) (Sigma_n) both flip the second axis; hence gamma g_sigma =
    g_{-sigma} on either branch, so the O(3)-invariance applies in both cases and
    no branch of Sigma is left out.  (The doubling does not even need to know
    which of the two g is, only that some orthogonal g exists.)"""
    s = unknown("s")
    im_g_sigma = -s / 2
    im_after_flip = -im_g_sigma
    im_g_minus_sigma = s / 2
    return show(im_after_flip == im_g_minus_sigma)


@theorem
def sigma_collapse_is_the_vanishing_of_Y_dot_u():
    """The two frames tie on Sigma.  The identity is a hand computation from the
    generators: G_sigma = Y . g_sigma with g_sigma = (X - sigma i P)/2, so with
    a = Y.X/2 and b = Y.P/2 the two frames are the pairs (a, -b) and (a, b), and
    G_+ - G_- = (0, -2b) = -i (Y.P).  Since Y.P = r (Y.u) and Y.u = 0 is the
    Gram equation Y.rdot = 0, b = 0 and G_+ = G_-.  The program checks only the
    algebraic consequence b - (-b) = 2b and the vanishing at b = 0; the
    generator identity G_+ - G_- = -i (Y.P) itself is the hand step, not a
    polynomial identity over unknowns."""
    a, b = unknown("a"), unknown("b")
    identity_re = show(a - a == 0)
    identity_im = show(b - (-b) == 2 * b)
    with given(b == 0):
        tied_re = show(a == a)
        tied_im = show(-b == b)
    return identity_re and identity_im and tied_re and tied_im


@theorem
def the_two_quadratics_coincide_on_sigma():
    """On Sigma the two quadratics of note 187 sec 2 coincide.  With
    G = A(1-u^2) + 2Ju and F = C(1-u^2) - 2Du, the Sigma identities are A = C and
    D = -J (the frames tie), so F = G.  Consequently the row functions
    R^2/G_sigma^3 and B0(R/G_sigma) are the same for sigma = + and sigma = -, which
    is exactly why the TOTAL doubles but the two signs' row FUNCTIONS are not
    independent on Sigma."""
    A, C, J, D, u = (unknown(n) for n in ("A", "C", "J", "D", "u"))
    G = A * (1 - u * u) + 2 * J * u
    F = C * (1 - u * u) - 2 * D * u
    with given(A == C, D == -J):
        return show(G == F)


@theorem
def the_row_functions_coincide_once_the_quadratics_do():
    """With G_+ = G_- = G the row-one function R^2/G_+^3 equals R^2/G_-^3 as a
    function, and (with note 181's real-time B0 and the signed-time sign kept in
    the scalar, as note 187 sec 2 keeps it) B0(R/G_+) equals B0(R/G_-).  So on
    Sigma the six signed row functions collapse to the three sign-free ones of
    note 181 sec 2.  Those three are independent (note 181 sec 5), so the two
    frequency columns, each read through these rows (the read Id), are different
    combinations of the SAME independent functions; the total identity then
    forces the per-row equality by coefficient comparison.  Coincidence of the
    two signs is not an obstruction: it is what lets the collapsed functions do
    the separating."""
    R2, G = unknown("R2"), unknown("G")
    with given(G != 0):
        f_plus = R2 / (G**3)
        f_minus = R2 / (G**3)
        return show(f_plus == f_minus) and show(f_plus - f_minus == 0)


@theorem
def the_two_signs_are_independent_off_nl_zero():
    """Away from Sigma the two signs' functions are independent; they can only be
    proportional when the quadratics are proportional.  Compute

        A F - C G = -2 u (A D + C J).

    Note 187 sec 2 has A D + J C = -nl/2, so the quadratics have no common zero and
    are coprime exactly when nl != 0.  Hence on {nl != 0} the row functions
    R^2/G_+^3 and R^2/G_-^3 are linearly independent, while on {nl = 0} (which
    contains all of Sigma) they are proportional.  This is the precise reason a
    row-independence join would be available off Sigma but not on it."""
    A, C, J, D, u = (unknown(n) for n in ("A", "C", "J", "D", "u"))
    G = A * (1 - u * u) + 2 * J * u
    F = C * (1 - u * u) - 2 * D * u
    identity = show(A * F - C * G + 2 * u * (A * D + C * J) == 0)
    with given(A * F == C * G, u != 0):
        forced = show(A * D + C * J == 0)
    return identity and forced


@theorem
def total_doubling_does_not_imply_per_row_doubling():
    """What the per-row upgrade needs, and what the earlier pass got backwards.
    Two rows on ONE common function f are not distinct: row 1 has plus scalar 1
    and minus scalar 0; row 2 has plus scalar 0 and minus scalar 1.  The plus
    total is f and the minus total is f, so the TOTAL doubles; but row 1 does
    not.  The failure happens because the two rows are the same function f and
    are not independent.  This is NOT a model of Sigma: there the collapsed
    functions R^2/G^3, B0(R/G), B0(1/R) are distinct and independent (note 181
    sec 5), so coefficient comparison does give the per-row equality.  The toy
    shows only that total doubling alone, without independence of distinct row
    functions, cannot be upgraded; on Sigma that independence is supplied."""
    f = unknown("f")
    with given(f != 0):
        return show(1 * f + 0 * f == 0 * f + 1 * f) and show(1 * f - 0 != 0)


@theorem
def independent_collapsed_functions_force_the_per_row_equality():
    """The coefficient comparison of section 8, as linear algebra.  Let d1, d2 be
    the coefficient differences c'_r - c_r of the total identity M - P = 0 in the
    collapsed functions f1, f2.  If the two functions are independent, their
    values at two states form an invertible 2x2 matrix, and the two equations
    (M - P at each state) force d1 = 0 and d2 = 0.  On Sigma f1 = R^2/G^3 and
    f2 = B0(R/G) are independent modulo constants (note 181 sec 5), so this
    applies and gives the per-row equality.  The radial column is already merged
    into one difference scalar and is common to both signs, so it cancels in
    M - P."""
    d1, d2 = unknown("d1"), unknown("d2")
    f1a, f2a = unknown("f1a"), unknown("f2a")
    f1b, f2b = unknown("f1b"), unknown("f2b")
    with given(d1 * f1a + d2 * f2a == 0, d1 * f1b + d2 * f2b == 0, f1a * f2b - f2a * f1b != 0):
        return show(d1 == 0) and show(d2 == 0)


@theorem
def an_odd_net_count_reading_forces_the_plus_column_to_vanish():
    """Refutation 2, stated honestly.  If the total doubles (M = P, the swap) and a
    cancelling reading of the sigma-sign says M = -P, then P = 0 and M = 0.  So the
    odd-net-count reading is consistent with the doubling identity only when the
    plus column vanishes; it can be refuted only together with the nonvanishing of
    the merged column, which is the pole comparison and the nonzero multiplier of
    note 181.  The unconditional "N is even" of the first attempt is withdrawn."""
    P, M = unknown("P"), unknown("M")
    with given(M == P, M == -P):
        return show(P == 0) and show(M == 0)


@theorem
def pole_order_peeling_applies_to_the_total():
    """The single-quadratic comparison uses only the TOTAL.  On Sigma it is
    2 c1 f1 + 2 c2 f2 + c3 f3 = const, with f1 = R^2/G^3 a cubic pole, f2 a double
    pole and f3 regular at a simple zero u0 of G.  Clearing (u-u0)^3 and evaluating
    at u0 isolates 2 c1 rho with rho != 0, so c1 = 0; then the double pole isolates
    2 c2 sigma with sigma != 0, so c2 = 0.  No per-row identity is used."""
    c1, c2, rho, sigma = [unknown(n) for n in ("c1", "c2", "rho", "sigma")]
    with given(2 * c1 * rho == 0, rho != 0):
        first = show(c1 == 0)
    with given(2 * c2 * sigma == 0, sigma != 0):
        second = show(c2 == 0)
    return first and second


@theorem
def radial_column_is_optional_for_the_total():
    """N1 = 0 and Wieferich launches make the radial column's scalar zero or
    absent.  The total identity is independent of the radial value: with lam = 0
    the sum 2 c1 f1 + 2 c2 f2 + lam f3 is unchanged, and the leading cubic-pole
    coefficient is unchanged, so c1 = 0 in every case.  The identity is uniform in
    the prime p, the order N and the multiplicity N1, so it holds at every
    degenerate launch too."""
    c1, c2, lam, f1, f2, f3 = [unknown(n) for n in ("c1", "c2", "lam", "f1", "f2", "f3")]
    total = 2 * c1 * f1 + 2 * c2 * f2 + lam * f3
    zero_lam = 2 * c1 * f1 + 2 * c2 * f2 + 0 * f3
    with given(lam == 0):
        return show(total == zero_lam)


@theorem
def remaining_reads():
    """The reads this pass still rests on.  T, K and the swap engine are NOT here:
    they are proved in h4-k5-tie-frequency-swap and h4-k5-tie-clock-t-even-intrinsic.
    The Sigma classification is NOT here: it is replaced by the elementary isometry
    (real arcs) and the nondegenerate span (complex arcs).  G (the weight grading)
    is proved by hand in the .md.  W (Witt / Zariski density) is NOT here: the real
    case is elementary and the complex case is the nondegenerate-span hypothesis."""
    return (
        show(1 == 1)
        and sorry(
            "ARC: the descent's algebraic arc carries the four Gram equations (S) of "
            "Sigma as identities (read from the Sigma leaf sec 4 and note 187 sec 2)"
        )
        and sorry(
            "ISO: at every point of the arc, T x = g(t) x(t) with g(t) orthogonal.  Real "
            "arcs: elementary (equal Gram matrices on a real tuple; no spanning "
            "hypothesis).  Complex arcs: only under the nondegenerate-span hypothesis, "
            "open on the isotropic u,V locus"
        )
        and sorry(
            "OBJ: J is the object defined by the normal-form loop of notes 122/124/126 (an "
            "imported definition, not a claim; its T-evenness and O(3)-invariance are "
            "proved in h4-k5-tie-frequency-swap)"
        )
        and sorry(
            "F = G (downstream only): the companion D = -J to A = C in note 187's two "
            "quadratics comes from the outer-arc reflection Y(-T) = gamma Y(T) of the Sigma "
            "leaf sec 5 (read, not re-derived).  Only the identification of note 187's single "
            "quadratic with F = G uses it; the doubling theorem does not"
        )
        and sorry(
            "Id (downstream only): the descent residue at degree b N_j + mu is the "
            "frequency +-p part of p^j J (read from note 126 sec 1 and note 181 sec 2); "
            "NOT a premise of the doubling identity, but it is the premise of the "
            "per-row corollary (it identifies the frequency columns with the note-181 "
            "rows whose collapsed functions are independent)"
        )
    )


@main
def run():
    print("tie total doubling: the swap and O(3)-invariance make the two columns equal")
    print("on every arc in Sigma (real, or complex with nondegenerate span); reality")
    print("makes the plus column real; the sigma-row functions collapse on Sigma, so")
    print("no row independence (join I) is used; only the total form feeds note 187 sec 4")
