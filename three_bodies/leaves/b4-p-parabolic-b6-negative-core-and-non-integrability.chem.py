"""Exact checks beside b4-p-parabolic-b6-negative-core-and-non-integrability.md.

Residuals p-parabolic-r19 (3-adic descent), r23 (N1, N3, N4, N5), r39 (negative core)
and r89 (structural non-integrability).  This pass withdraws the previous pass's claimed
proof of NDL (its direction is not tangent to the level set) and restores NDL as a named
sorry; it keeps the finite formalisation of the N3 halting reduction, so N3 is not a sorry.

Checked here, in exact arithmetic and with the prover, no float:

  1. N1.  A box around a zero of Delta = v - v* holds both signs on the v-line; a rule
     sound for Delta = 0 needs a speed-degenerate box, not an enclosure of an orbit.
  2. N4.  Finite model of the quantifier shape: "some start, some crossing, Delta = 0"
     is a disjunction (Sigma^0_2); its negation B is Pi^0_2.
  3. N3.  Finite model of the halting reduction: Delta = 0 exactly on the non-halting
     machines, so a decider for Delta = 0 decides halting.
  4. N5.  The note-16 grid exclusion, its sharpness, and the full exact-zero set: the
     Kepler zeros S v^2 = 12 are exactly S = 12/r^2 with v = r.
  5. r19.  The finite modular steps of the descent (squares mod 4 and mod 3, the two
     substitutions), plus finite sanity searches.  The closing lowest-terms step is a
     hand proof in the .md (J-gcd), not a sorry.
  6. FR1/D4.  On D = 0, |Phi - d_4 S^-2| <= C_5 S^-3 puts the point off Sigma.
  7. NDL (open).  The estimate: within a level set, a move of the inner state would change
     the outer speed by O(S^1/2) while it would change v* by O(1) (H16 (f)).  But the move
     exhibited by the withdrawn proof is NOT tangent to the level set of the classical
     integrals: it changes L_in while L_out = f(e x b) is independent of v, so it leaves
     Lambda_w (markdown section 5.4).  NDL is a named sorry, not a theorem.
  8. The decoupled refutation: the parabolic set is a branch of a polynomial
     hypersurface, so the tide is needed for the planar non-integrability statement.
  9. No uniform separation: a separation function is pointwise, never uniform.

Named sorries (interfaces, not new mathematics): H16; Bruns-Painleve; NDL; NI-axial.  Joins
by reading (no program checks them): H16 (note 16, a hand proof under review); s2-l1
and s2-l6 for the negative core; r2-g5 Theorems 1 and 2 and Proposition 3 for the
planar integral statement; b9 for the channel route; J-recursion (halting is
Pi^0_1-complete, Post).  Sources and read status are in the markdown.
"""

import math
from fractions import Fraction as Frac

from chemlean import *


def must(claim: bool) -> bool:
    """An exact claim. `show` swallows a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ================================================================ 1. N1: no enclosure rule


@theorem
def a_box_around_a_zero_has_both_signs():
    """Delta(v) = v - c on the v-line, c = v*.  If an enclosure [lo, hi] holds c strictly
    inside, Delta(lo) < 0 and Delta(hi) > 0.  So a rule that reads only the box cannot be
    sound for Delta = 0: the box has states of both kinds."""
    lo, c, hi = unknown("lo"), unknown("c"), unknown("hi")
    with given(lo < c, c < hi):
        return show(lo - c < 0) and show(hi - c > 0)


@theorem
def a_box_sound_for_equality_is_degenerate_in_speed():
    """A sound enclosure for Delta = 0 must have Delta = 0 on every state of its final
    box.  If the box is nondegenerate in v it holds v1 < v* < v2, so by N1 it holds both
    signs.  Hence the speed range is a single point, which is not an enclosure of a
    computed orbit (a validated run has positive speed width)."""
    v1, c, v2, w = unknown("v1"), unknown("c"), unknown("v2"), unknown("w", above=0)
    with given(v1 < c, c < v2, w > 0):
        return show(v2 - v1 > 0) and show(v1 - c < 0) and show(v2 - c > 0)


# ================================================================ 2. N4: the quantifier shape


@theorem
def the_bad_set_is_a_conjunction_of_disjunctions():
    """Finite model of the quantifier nesting.  3 starts, 3 crossings, a truth table for
    "Delta != 0".  Then not-B = some start, some crossing with Delta = 0 (Sigma^0_2), and
    B = every start has every crossing with Delta != 0 (Pi^0_2).  The program checks the
    two finite Boolean expressions are negations.  This is the shape of p2 section 5, not
    the dynamics."""
    delta = [[True, False, True], [True, True, True], [False, True, True]]
    not_b = any(not delta[i][k] for i in range(3) for k in range(3))
    b = all(delta[i][k] for i in range(3) for k in range(3))
    return must(not_b == (not b)) and must(not_b is True) and must(b is False)


@theorem
def a_nonzero_gap_has_a_finite_witness_in_the_model():
    """Delta != 0 is Sigma^0_1 per instance (H16: each sign has a finite time witness).
    Model: each off-Z state carries a witness index, each in-Z state none.  The table
    checks "there is a witness" is the complement of the zero set."""
    witness = {0: 3, 1: None, 2: 5}
    off_zero = [s for s in witness if witness[s] is not None]
    return must(off_zero == [0, 2]) and must(1 not in off_zero)


# ================================================================ 3. N3: the halting reduction


@theorem
def the_halting_encoding_of_equality_is_the_nonhalting_set():
    """N3, as a finite model of the reduction.  For a machine m let x_m = 0 if m never
    halts and x_m = 2^-n if it halts at step n; x_m is a computable real, uniformly in m.
    With v = v* + x_m, Delta = v - v* = x_m, so {Delta = 0} = {m : m does not halt}.  The
    model checks the two finite sets agree, so a decider for Delta = 0 decides halting.
    The recursion theory (halting is Pi^0_1-complete, Post) is the hand join J-recursion."""
    halts = {0: True, 1: False, 2: True, 3: False, 4: True}
    x = {0: Frac(1, 2), 1: 0, 2: Frac(1, 4), 3: 0, 4: Frac(1, 8)}
    zero = sorted(m for m in halts if x[m] == 0)
    nonhalting = sorted(m for m in halts if not halts[m])
    return must(zero == nonhalting) and must(zero == [1, 3])


# ================================================================ 4. N5 and the grid band


@theorem
def the_grid_exclusion_arithmetic():
    """Note 16 section 8: if S >= 27 q then 1/(12 q^2) > (17/6)(60/(13 S))^2.  Cleared of
    fractions this is 1014 S^2 > 734400 q^2, and 1014 * 729 = 739206 > 734400."""
    S, q = unknown("S", above=0), unknown("q", above=0)
    with given(27 * q <= S):
        return show(729 * q * q <= S * S) and show(734400 * q * q < 1014 * S * S)


@theorem
def the_band_is_sharp():
    """The grid exclusion cannot be widened: with p = 1 and S = 12 q^2 the integer
    S p^2 - 12 q^2 is exactly 0, and S = 12 q^2 + k gives every integer k."""
    q, k = unknown("q"), unknown("k")
    return show((12 * q * q + k) * 1 - 12 * q * q == k)


@theorem
def the_exact_zero_set_is_the_kepler_ratios():
    """N5, full form.  S v^2 = 12 has a nonzero rational solution v exactly when
    12/S is a rational square, and then S = 12/r^2 works with v = r.  So the exact
    Kepler zeros are the rational curve S v^2 = 12, not merely the note-16 grid."""
    r = unknown("r", above=0)
    return show((12 / r**2) * r**2 == 12)


@theorem
def the_note_16_example_constant_27():
    """The threshold 12 C < 27^2 with C = (17/6)(60/13)^2: 12 * (17/6) * (60/13)^2 =
    34 * 3600 / 169 = 122400/169, and 27^2 = 729 = 123201/169 > 122400/169."""
    return must(12 * Frac(17, 6) * Frac(60, 13) ** 2 < 27**2)


# ================================================================ 5. r19: the 3-adic descent


@theorem
def squares_mod_four_are_zero_or_one():
    """A square is 0 or 1 mod 4, so 4 | X^2 forces 2 | X.  Finite residue table."""
    squares = {(r * r) % 4 for r in range(4)}
    return must(squares == {0, 1})


@theorem
def squares_mod_three_are_zero_or_one():
    """A square is 0 or 1 mod 3, so 3 | X^2 forces 3 | X (3 is prime).  Finite table."""
    squares = {(r * r) % 3 for r in range(3)}
    return must(squares == {0, 1})


@theorem
def the_halving_substitution():
    """X = 2 X1 and X^2 = 12 Y^2 give 4 X1^2 = 12 Y^2, hence X1^2 = 3 Y^2."""
    X1, Y = unknown("X1"), unknown("Y")
    with given((2 * X1) ** 2 == 12 * Y**2):
        return show(X1**2 == 3 * Y**2)


@theorem
def the_thirds_substitution():
    """X1 = 3 X2 and X1^2 = 3 Y^2 give 9 X2^2 = 3 Y^2, hence 3 X2^2 = Y^2."""
    X2, Y = unknown("X2"), unknown("Y")
    with given((3 * X2) ** 2 == 3 * Y**2):
        return show(3 * X2**2 == Y**2)


@theorem
def no_small_coprime_solution():
    """Finite sanity search: no coprime pair (X, Y), 1 <= Y <= 4000, has X^2 = 12 Y^2.
    The full statement is Theorem 3.2, a hand proof by lowest terms; this is evidence."""
    for Y in range(1, 4001):
        if (12 * Y * Y) in {X * X for X in range(0, 4 * Y + 1)}:
            x = next(X for X in range(0, 4 * Y + 1) if X * X == 12 * Y * Y)
            if math.gcd(x, Y) == 1:
                return False
    return True


@theorem
def every_small_solution_has_three_dividing_both():
    """Range check of the descent's conclusion: for 1 <= Y <= 2000, 0 <= X <= 4Y, if
    X^2 = 12 Y^2 then 2 | X, 3 | X and 3 | Y.  With gcd(X, Y) = 1 (J-gcd) this is the
    contradiction of Theorem 3.2.  The range is evidence; the proof is the hand argument."""
    for Y in range(1, 2001):
        for X in range(0, 4 * Y + 1):
            if X * X == 12 * Y * Y and not (X % 2 == 0 and X % 3 == 0 and Y % 3 == 0):
                return False
    return True


# ================================================================ 6. FR1 / D4 on D = 0


@theorem
def the_first_rung_makes_Phi_nonzero_on_D_zero():
    """On D = 0, Delta = -Phi and |Phi - d_4 S^-2| <= C_5 S^-3.  If C_5 < |d_4| S then
    |Phi| >= |d_4|/S^2 - C_5/S^3 > 0, so the point is off Sigma."""
    d4, C5, S = unknown("d4", above=0), unknown("C5", above=0), unknown("S", above=0)
    with given(d4 * S > C5):
        return show(d4 / S**2 - C5 / S**3 > 0)


@theorem
def the_first_rung_threshold_is_linear_in_inverse_d4():
    """d_4/S^2 > C_5/S^3 iff S > C_5/d_4: the D4 threshold is linear, not quadratic."""
    d4, C5, S = unknown("d4", above=0), unknown("C5", above=0), unknown("S", above=0)
    with given(d4 > 0, S > 0):
        return show(d4 / S**2 - C5 / S**3 == (d4 * S - C5) / S**3)


@theorem
def a_nonzero_d4_fixes_the_sign_of_Delta_on_D_zero():
    """For S > C_5/|d_4|, |rho| <= C_5 S^-3 < |d_4| S^-2, so Phi has the sign of d_4 and
    Delta = -Phi the opposite sign (model scalar with d_4 > 0)."""
    d4, C5, S = unknown("d4", above=0), unknown("C5", above=0), unknown("S", above=0)
    rho = unknown("rho")
    with given(C5 / d4 < S, rho <= C5 / S**3, rho >= -C5 / S**3):
        return show(d4 / S**2 + rho > 0) and show(-(d4 / S**2 + rho) < 0)


# ================================================================ 7. NDL (open)


@theorem
def the_inner_energy_gradient_is_at_least_one_over_a_squared():
    """The inner energy is E_in = |u|^2/2 - 1/|q|, so grad_q E_in = q/|q|^3 and
    |grad E_in| >= 1/|q|^2 >= 1/a^2 on the H16 family, where r = |q| <= a (H16 (a)).
    Scalar form: 0 < r <= a gives 1/r^2 >= 1/a^2."""
    r, a = unknown("r", above=0), unknown("a", above=0)
    with given(r <= a):
        return show(1 / r**2 >= 1 / a**2)


@theorem
def the_margin_is_positive_for_large_section_radius():
    """The scalar estimate used by the withdrawn NDL proof.  Write sigma = S^(-1/2).  Along a
    path that moves the inner state by delta along grad E_in (so dE_in >= delta/a^2) and moves
    v to keep E fixed (|dv| >= dE_in/v >= delta/(3 a^2 sigma), from v <= 3 sigma, H16 (b)),
    H16 (f) gives |dv*| <= K delta.  Hence |dDelta| >= delta/(3 a^2 sigma) - K delta, positive
    once 3 a^2 K sigma < 1.  This is true, but it is only an estimate along a path: the path is
    NOT tangent to the level set of the classical integrals (it changes L_in), so it does not
    prove NDL.  See the markdown, section 5.4."""
    delta, sigma, a, K = (
        unknown("delta", above=0),
        unknown("sigma", above=0),
        unknown("a", above=0),
        unknown("K", above=0),
    )
    with given(3 * a**2 * K * sigma < 1):
        return show(delta / (3 * a**2 * sigma) - K * delta > 0)


@theorem
def the_classical_level_is_the_relative_energy_and_momentum():
    """E_tot = E_rel + |P|^2/(2 M) and L_tot = L_rel + G x P.  So fixing (E, L, P, G)
    fixes (E_rel, L_rel): the centre-of-mass data do not constrain the relative motion.
    This is the scalar part of J-rel only.  The further split L_rel = L_in + L_out, with
    L_out = f(e x b) independent of the outer speed v (Y = S e, V = v e + b/S give
    Y x V = e x b), is a hand observation, and it is what the withdrawn NDL proof
    failed to respect (markdown section 5.1)."""
    Ere, P, M, G, Lrel = (
        unknown("Ere"),
        unknown("P"),
        unknown("M", above=0),
        unknown("G"),
        unknown("Lrel"),
    )
    Etot = Ere + P**2 / (2 * M)
    Ltot = Lrel + G * P
    return show(Etot - P**2 / (2 * M) == Ere) and show(Ltot - G * P == Lrel)


@theorem
def a_nonvanishing_directional_derivative_gives_empty_interior():
    """Logical model of the submersion step.  A C^1 function whose directional derivative
    along a tangent field is never zero has empty-interior zero set.  The finite model checks
    only that a strictly increasing sequence along a path has at most one zero.  The
    implication is a hand step, and its hypothesis -- a nonvanishing derivative along a
    TANGENT direction in Lambda_w -- is not established: that is the open part of NDL
    (markdown section 5.4)."""
    vals = [-3, -1, 0, 2, 5]
    increasing = all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))
    zeros = [i for i in range(len(vals)) if vals[i] == 0]
    return must(increasing) and must(len(zeros) <= 1)


@theorem
def the_derivative_of_delta_in_the_speed_is_one():
    """Delta = v - v*, so d(Delta)/dv = 1 != 0: the speed direction is transverse to Sigma.
    Together with the inner direction above, this is N1 in derivative form."""
    v, vstar = unknown("v"), unknown("vstar")
    return show((v + 1) - vstar - (v - vstar) == 1)


@theorem
def sigma_has_empty_interior_in_each_classical_level():
    """NDL (open).  Sigma = {Delta = 0} has empty interior in every level set Lambda_w of
    the classical integrals (E, L, P, G), for S >= S0 and H16-type starts.  This is the
    step BP needs (markdown Claim 5.1).  It is OPEN: the withdrawn proof's direction (move
    the inner state along grad E_in, adjust v for E) is not tangent to Lambda_w, because it
    changes L_in while L_out = f(e x b) is independent of v and the e-component of L_in
    cannot be repaired by a b-move (markdown section 5.4).  Kept as a named sorry so the
    gap is visible; nothing here may claim it proved."""
    return sorry(
        "NDL: Sigma has empty interior in each classical level; open, "
        "the inner-move direction is not tangent to Lambda_w"
    )


# ================================================================ 8. the decoupled refutation


@theorem
def decoupled_parabolic_energy_is_the_two_body_energy():
    """In the decoupled model the outer body moves in the fixed two-body potential -mu/|Q|,
    so h = P^2/2 - mu/|Q| is its energy (a hand join).  Here the exact identity of h."""
    P, Q, mu = unknown("P"), unknown("Q"), unknown("mu", above=0)
    with given(Q > 0):
        h = P**2 / 2 - mu / Q
        return show(h - (P**2 / 2) + mu / Q == 0)


@theorem
def decoupled_parabolic_set_is_a_branch_of_a_polynomial_hypersurface():
    """g = |P|^4 |Q|^2 / 4 - mu^2 factors as |Q|^2 h (h + 2 mu/|Q|) with h = P^2/2 - mu/|Q|.
    On h = 0, g = 0: the parabolic set is a branch of {g = 0}, an invariant real algebraic
    hypersurface.  So the planar integral statement is FALSE in the decoupled model and
    any proof must use the tide."""
    P, Q, mu = unknown("P"), unknown("Q"), unknown("mu", above=0)
    with given(Q > 0):
        h = P**2 / 2 - mu / Q
        g = P**4 * Q**2 / 4 - mu**2
        return show(g == Q**2 * h * (h + 2 * mu / Q))


@theorem
def on_the_decoupled_parabola_the_hypersurface_branch_vanishes():
    """If h = 0 then g = 0, for every P and Q.  The branch is invariant because h is."""
    P, Q, mu = unknown("P"), unknown("Q"), unknown("mu", above=0)
    with given(Q > 0):
        h = P**2 / 2 - mu / Q
        g = P**4 * Q**2 / 4 - mu**2
        with given(h == 0):
            return show(g == 0)


# ================================================================ 9. no uniform separation


@theorem
def no_uniform_positive_lower_bound_near_sigma():
    """For every positive lower bound eps there is a state with 0 < |Delta| < eps (take
    Delta = eps/2).  So a separation function is pointwise, never a uniform constant.
    Scalar form of s2-l1 section 6.5."""
    eps = unknown("eps", above=0)
    c = unknown("c")
    d = c + eps / 2
    return show(d - c > 0) and show(d - c < eps)


# ================================================================ 10. named interfaces (sorries)


@theorem
def hypothesis_h16_graph_and_sign():
    """H16 (note 16): unique v*, Delta < 0 a turn and Delta > 0 a fast escape, both with
    finite witnesses, v* continuous and (f) Lipschitz in the data, 1/sqrt(S) <= v* and
    vmax = 3/sqrt(S).  A hand proof whose header asks for review."""
    return sorry("H16, note 16: a hand proof whose header asks for review")


@theorem
def bruns_painleve_planar():
    """BP (r89).  Every algebraic (in particular polynomial) first integral of the planar
    three-body flow is an algebraic function of E, L, P, G.  Source Bruns 1887, Painleve
    1897: quoted, NOT read.  Nothing rests on it beyond the conditional Proposition 6.3."""
    return sorry("BP, Bruns 1887 / Painleve 1897: quoted, not read")


@theorem
def the_axial_spatial_slice_is_not_covered():
    """NI-axial (r89).  The spatial slice (rotation by pi about an axis with the swap of
    two equal masses) can carry Sigma and is not covered by the planar Theorem 2.  Whether
    it has an extra polynomial integral is open."""
    return sorry("NI-axial: the spatial axial slice, open (r2-g5 section 7, b9 section 5)")


@main
def show_the_state():
    print(
        "N1 no enclosure rule concludes Delta=0; N3 the halting reduction gives Pi01 "
        "equality and is formalised; N4 B is Pi02; N5 exact zeros are S v^2 = 12; 3-adic "
        "descent proved; NDL OPEN (the inner-move direction is not tangent to the classical "
        "level set); negative core conditional on s2-l1/s2-l6; non-integrability reduced to "
        "BP (quoted) + NDL (open) + NI-axial"
    )
