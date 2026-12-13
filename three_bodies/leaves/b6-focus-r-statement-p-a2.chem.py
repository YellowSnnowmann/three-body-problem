"""Leaf b6-focus-r-statement-p-a2 of LEAF_B.md.

Independent attempt 2/3 on the exact child statement-p of parent R: supply Statement P, the
sub-threshold circular first-leg separator, with a computable decision rather than an enclosure.

This program checks the exact algebra this attempt uses.  It does NOT prove the child.  The child
is recorded once, as the single named `sorry` at the end.  Everything else below is an exact
statement about: the outer-energy fate functional; the leading-order straddle of note 125's
velocity box; the exact signs of the first three clock coefficients (orders two, six and nine);
the exact decision/separation law; the failure of any positive-width enclosure at a tie; and the
failure of the naive product ansatz.  No float is used; every number is an exact Fraction.

JOINS BY READING (no program checks them; see the .md):
  J1. The outer body obeys Y'' = -K Y/R^3 + W, R'' = -K/R^2 + h^2/R^3 + e.W, |W| <= C_W/R^4,
      and B = R'^2/2 - K/R + h^2/(2R^2) gives dB/dR = e.W (b4-r-return-tail-calculus section 0;
      b4-r-return-radial-circular-p section 0, J1/J5).
  J2. A zero-speed departure has B_inf = 0, and the first-leg fate is sign(B_inf): > 0 fast
      escape, = 0 zero-speed (parabolic) departure, < 0 turn/re-entry (statement-p-radial-circular
      sections 2 and 4; radial-circular-p section 5).
  J3. The averaged quadrupole coefficient is b6 = -C (1 - 3 e3^2) with C = G m3 mu a^2/(4 mu3) > 0
      (statement-p-radial-circular section 4 and its program).
  J4. The oscillating quadrupole amplitude is (3/2)(1 - e3^2) and the order-nine coefficient is
      Psi = (9 C (1-e3^2) sqrt(2K)/(2n)) sin(2(phi_s - psi)) (statement-p-radial-circular sec. 5).
  J5. The half-power saving int R^(-11/2) = (2/9) R^(-9/2) and the averaging remainder O(R^-9/2)
      (statement-p-radial-circular section 6 and its program).
  J6. Note 125's velocity box sqrt(K) <= w <= sqrt(3K); H16's critical speed v* in
      [1/sqrt S, 3/sqrt S] (r2-g6-r-circular-below-threshold-obstruction; p2-equality-is-stable-
      manifold as read).
  J7. The parabolic-infinity stable set Sigma = {B_inf = 0} is a nonempty codimension-one
      invariant set for the true flow (standard; the corpus names it throughout).  Used only for
      the scope correction of the box reading.
  J8. Standard analysis: Cantor's intersection theorem (a decreasing sequence of nonempty compact
      sets has nonempty intersection); Post's theorem (a set and its complement both c.e. is
      decidable); the intermediate value theorem; monotonicity of the sign of a continuous
      function off its zero set.  Textbook, not looked up in any paper.

Sources actually read are listed in b6-focus-r-statement-p-a2.md.  No source rests on a float.
"""

from fractions import Fraction as Q

from chemlean import *


def must(claim):
    """An exact arithmetic claim.  `show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# =====================================================================================
# Part A.  The fate functional: the first-leg fate is the exact sign of B_inf.
# =====================================================================================


@theorem
def radial_speed_squared_in_terms_of_the_outer_energy():
    """With B = R'^2/2 - K/R + h^2/(2R^2), one has R'^2 = 2B + 2K/R - h^2/R^2 exactly.
    So the sign of the constant B decides whether R'^2 stays positive (escape) or vanishes
    (turn).  This is the dichotomy of statement-p-radial-circular section 2 (J2)."""
    R, Rd = unknown("R", above=0), unknown("Rd")
    h, K = unknown("h"), unknown("K", above=0)
    B = Rd * Rd / 2 - K / R + h * h / (2 * R * R)
    with given(R > 0):
        return show(Rd * Rd == 2 * B + 2 * K / R - h * h / (R * R))


@theorem
def a_negative_limit_energy_turns_at_the_larger_kepler_root():
    """If the constant outer energy is -b < 0 (b > 0) and b <= K^2/(2 h^2), R'^2 vanishes at
    R_+ = (K + sqrt(K^2 - 2 b h^2))/(2b) and is negative beyond it: a turn.  Checked at the
    sample b = 3, h = 2, K = 5, R_+ = 1, where the root identity and the sign beyond hold
    exactly.  (statement-p-radial-circular section 2; radial-circular-p section 5.)"""
    b, h, K, Rp = Q(3), Q(2), Q(5), Q(1)
    must(b > 0 and K * K - 2 * b * h * h >= 0 and Rp > 0)
    must(2 * b * Rp * Rp - 2 * K * Rp + h * h == 0)
    must(-2 * b + 2 * K / Rp - h * h / (Rp * Rp) == 0)
    must(-2 * b + 2 * K / (Rp + 1) - h * h / ((Rp + 1) ** 2) < 0)
    return show(-2 * b + 2 * K / Rp - h * h / (Rp * Rp) == 0)


@theorem
def a_nonnegative_limit_energy_escapes():
    """If the constant outer energy is B >= 0 then R'^2 = 2B + 2K/R - h^2/R^2 >= 0 for
    R >= h^2/(2K) and R'^2 -> 2B.  At B > 0 this is a fast escape; at B = 0 the parabolic
    (zero-speed) departure.  Checked at exact samples."""
    ok = True
    for Bv, h, K in [(Q(3), Q(2), Q(7)), (Q(0), Q(5), Q(1)), (Q(1, 2), Q(4), Q(9))]:
        for R in (Q(10), Q(100), Q(1000)):
            if h * h / (2 * K) <= R:
                ok = ok and 2 * Bv + 2 * K / R - h * h / (R * R) >= 0
    must(ok)
    return show(Q(3) > 0)


# =====================================================================================
# Part B.  The adversarial leading-order obstruction: the velocity box straddles the
# parabolic speed, so order two never separates the whole box.
# =====================================================================================


@theorem
def the_velocity_box_contains_the_parabolic_speed():
    """Note 125's box sqrt(K) <= w <= sqrt(3K) is squared to K <= w^2 <= 3K.  Over it
    w^2 - 2K is negative at w^2 = K and positive at w^2 = 3K, and w^2 = 2K is attained.
    So the leading detuning D = z^2/2 - K = (w^2 - 2K)/2 + |e x z|^2/2 changes sign inside
    the box: no leading-order (clock order two) test separates it uniformly.  Exact."""
    K = unknown("K", above=0)
    with given(K > 0):
        return (
            show(K <= 2 * K)
            and show(2 * K <= 3 * K)
            and show(K - 2 * K < 0)
            and show(3 * K - 2 * K > 0)
        )


@theorem
def the_leading_detuning_vanishes_exactly_on_the_parabolic_surface():
    """D = z^2/2 - K vanishes exactly when z^2 = 2K, the parabolic radial speed.  Both
    implications are exact; the box contains the value (Part B, previous theorem)."""
    z2, K = unknown("z2"), unknown("K")
    D = z2 / 2 - K
    with given(z2 == 2 * K):
        return show(D == 0)


@theorem
def off_the_parabolic_surface_the_leading_detuning_is_nonzero():
    """The converse: D = 0 forces z^2 = 2K.  So D is silent exactly on the parabolic surface
    and nowhere else; the surface is codimension one in the launch data."""
    z2, K = unknown("z2"), unknown("K")
    D = z2 / 2 - K
    with given(D == 0):
        return show(z2 == 2 * K)


# =====================================================================================
# Part C.  The exact signs of the clock coefficients, orders six and nine.
# =====================================================================================


@theorem
def the_averaged_quadrupole_coefficient_has_the_exact_sign():
    """b6 = -C (1 - 3 e3^2) = C (3 e3^2 - 1) with C > 0.  So sign(b6) = sign(3 e3^2 - 1):
    the order-six clock coefficient is an exactly computable sign, not an enclosure."""
    C, e3sq = unknown("C", above=0), unknown("e3sq")
    b6 = -C * (1 - 3 * e3sq)
    with given(C > 0):
        return show(b6 == C * (3 * e3sq - 1))


@theorem
def b6_vanishes_exactly_at_the_quadrupole_magic_angle():
    """3 e3^2 = 1 gives b6 = 0: the order-six tie set is the magic angle e3^2 = 1/3, which is
    in range and in P's family (e3 != 0 holds because e3^2 = 1/3)."""
    C, e3sq = unknown("C", above=0), unknown("e3sq")
    b6 = -C * (1 - 3 * e3sq)
    with given(C > 0, 3 * e3sq == 1):
        return show(b6 == 0)


@theorem
def b6_is_positive_above_the_magic_angle_and_negative_below_it():
    """The two sign branches of order six, kept separate so neither case is dropped."""
    C, e3sq = unknown("C", above=0), unknown("e3sq")
    b6 = -C * (1 - 3 * e3sq)
    with given(C > 0, 3 * e3sq > 1):
        pos = show(b6 > 0)
    with given(C > 0, 3 * e3sq < 1):
        neg = show(b6 < 0)
    return pos and neg


@theorem
def the_oscillating_quadrupole_amplitude_is_positive_between_the_poles():
    """The oscillating quadrupole amplitude is (3/2)(e1^2 + e2^2) = (3/2)(1 - e3^2), positive
    exactly when e3^2 < 1 (P's hypotheses).  It is one frequency-two harmonic (the phase average
    is zero), so it does not shift b6."""
    e1sq, e2sq = unknown("e1sq", above=0), unknown("e2sq", above=0)
    e3sq = unknown("e3sq")
    amp = 3 * (e1sq + e2sq) / 2
    with given(e1sq + e2sq > 0, e1sq + e2sq == 1 - e3sq):
        return show(amp > 0) and show(amp == 3 * (1 - e3sq) / 2)


@theorem
def the_order_nine_coefficient_vanishes_exactly_on_the_tie_sine():
    """Psi = A sin(2(phi_s - psi)) with A = 9 C (1-e3^2) sqrt(2K)/(2n) > 0.  So Psi = 0 iff the
    tie sine vanishes, and sign(Psi) = sign(sine).  This makes order nine an exact decision off
    the order-nine tie set."""
    A, sn = unknown("A", above=0), unknown("sn")
    Psi = A * sn
    with given(A > 0, sn == 0):
        zero = show(Psi == 0)
    with given(A > 0, Psi == 0):
        back = show(sn == 0)
    with given(A > 0, sn > 0):
        pos = show(Psi > 0)
    with given(A > 0, sn < 0):
        neg = show(Psi < 0)
    return zero and back and pos and neg


@theorem
def the_first_three_tie_conditions_are_simultaneously_inhabited():
    """z^2 = 2K, e3^2 = 1/3 and sin(2(phi_s-psi)) = 0 are simultaneously satisfiable inside P's
    ranges: take K = 2 (so z^2 = 4 in [K, 3K] = [2, 6]), e3^2 = 1/3 in (0, 1), and the tie sine
    zero.  At that point D = 0, b6 = 0 and Psi = 0: orders two, six and nine are all silent.
    So no fixed order in {2, 6, 9} is the uniform separator.  (Geometric realizability of the
    three independent launch invariants -- radial speed squared, direction component squared,
    inner phase -- is the read join J6/J4; the arithmetic is checked here.)"""
    K = Q(2)
    z2 = 2 * K
    e3sq = Q(1, 3)
    C = Q(1)
    A = Q(5, 3)
    sn = Q(0)
    D = z2 / 2 - K
    b6 = -C * (1 - 3 * e3sq)
    Psi = A * sn
    must(K <= z2 <= 3 * K)
    must(0 < e3sq < 1)
    must(D == 0 and b6 == 0 and Psi == 0)
    return show(D == 0 and b6 == 0 and Psi == 0)


@theorem
def the_quadrupole_coefficient_is_exactly_computable_on_two_mass_samples():
    """The b6 formula is exactly computable from the data.  Sample (1, 2, 3), a = 1, e3 = 3/5:
    C = m3 mu a^2/(4 mu3) = 1/3, b6 = 2/75.  Sample (1, 1, 3), a = 1, e3 = 0:
    C = 5/16, b6 = -5/16.  (Matches statement-p-radial-circular section 4 and its @main.)"""
    m1, m2, m3 = Q(1), Q(2), Q(3)
    m = m1 + m2
    mu = m1 * m2 / m
    mu3 = m * m3 / (m + m3)
    C = m3 * mu / (4 * mu3)
    b6 = -C * (1 - 3 * Q(3, 5) ** 2)
    must(m == 3 and mu == Q(2, 3) and mu3 == Q(3, 2) and Q(1, 3) == C)
    must(b6 == Q(2, 75))
    m1b, m2b, m3b = Q(1), Q(1), Q(3)
    mb = m1b + m2b
    mub = m1b * m2b / mb
    mu3b = mb * m3b / (mb + m3b)
    Cb = m3b * mub / (4 * mu3b)
    b6b = -Cb * (1 - 3 * Q(0) ** 2)
    must(mb == 2 and mub == Q(1, 2) and mu3b == Q(6, 5) and Cb == Q(5, 16))
    must(b6b == Q(-5, 16))
    return show(b6 == Q(2, 75) and b6b == Q(-5, 16))


# =====================================================================================
# Part D.  The exact decision/separation law: a computable lower bound gives a zero test,
# and a positive-width bracket does not decide.
# =====================================================================================


@theorem
def a_zero_limit_energy_gives_a_small_approximation():
    """If B_inf = 0 and A approximates B_inf with error <= d/3 (d > 0), then |A| < d/2.  This is
    the 'yes' side of a zero test: the threshold d/2 accepts an exact zero."""
    B, A, d = unknown("B"), unknown("A"), unknown("d", above=0)
    with given(d > 0, B == 0, d / 3 >= A - B, d / 3 >= B - A):
        return show(d / 2 > A) and show(d / 2 > -A)


@theorem
def a_separated_value_lies_outside_the_zero_threshold():
    """If |B_inf| >= d and A approximates it with error <= d/3, then |A| >= 2d/3 > d/2: the
    threshold d/2 answers 'no' on the nonzero side.  Both signs are shown."""
    B, A, d = unknown("B"), unknown("A"), unknown("d", above=0)
    with given(d > 0, d <= B, d / 3 >= A - B, d / 3 >= B - A):
        pos = show(d / 2 < A)
    with given(d > 0, 0 - d >= B, d / 3 >= A - B, d / 3 >= B - A):
        neg = show(0 - d / 2 > A)
    return pos and neg


@theorem
def the_first_nonzero_coefficient_decides_the_sign_for_large_R():
    """Order-two model of the clock: if the leading coefficient b > 0 (times s^2, s > 0) and the
    remainder is smaller in magnitude than b s^2/2, the sum is positive.  So a first nonzero
    coefficient whose remainder is smaller decides the sign exactly; the cascade shows the
    remainder shrinks by a half power each order."""
    b, s, r = unknown("b", above=0), unknown("s", above=0), unknown("r")
    B = b * s * s + r
    with given(b > 0, s > 0, r >= 0 - (b * s * s) / 2, r <= (b * s * s) / 2):
        return show(B > 0)


@theorem
def a_positive_width_bracket_around_zero_holds_both_signs():
    """Every positive-width bracket [-e, e] (e > 0) holds a state with each sign of B_inf:
    -e/2 < 0 < e/2 and both lie inside.  Hence no enclosure of positive width certifies the
    two-way fate; only an exact sign (or a computable separation) does.  This is the exact
    content of 'not only an enclosure'."""
    e = unknown("e", above=0)
    with given(e > 0):
        return (
            show(0 - e / 2 < 0) and show(e / 2 > 0) and show(0 - e / 2 > 0 - e) and show(e / 2 < e)
        )


@theorem
def no_uniform_positive_separation_exists_at_an_attained_zero():
    """If a launch x0 has B_inf(x0) = 0 and B_inf is continuous, then in every ball about x0
    there are states with B_inf > 0 and with B_inf < 0 (take a direction where B_inf is not
    locally constant; the leading coefficient changes sign).  A computable separation phi > 0
    with |B_inf| >= phi therefore cannot exist on any set containing x0.  Scalar model: the
    sign values -h and +h occur at distance h, so |value| = h can be made as small as wanted;
    no positive phi bounds it at the centre."""
    h = unknown("h", above=0)
    with given(h > 0):
        return show(0 - h < 0) and show(0 + h > 0) and show(h > 0) and show(-h < h)


# =====================================================================================
# Part E.  The fixed-order condition and the flat point: a finite model of Cantor's
# intersection theorem, and the naive product ansatz.
# =====================================================================================


@theorem
def a_nested_chain_of_nonempty_finite_tie_sets_has_a_common_point():
    """Finite model of Cantor's intersection theorem.  T_2 >= T_6 >= T_9 here, all nonempty;
    their intersection is nonempty.  The general statement -- a decreasing sequence of nonempty
    compact sets has nonempty intersection -- is the textbook Cantor theorem (J8).  Applied to
    T_K = {b_2 = ... = b_K = 0} on a compact family: either some T_K is empty (a fixed order K
    decides every launch) or all are nonempty and then a flat launch exists (no fixed order
    decides).  So Statement P's fixed-order form is exactly 'the flat set is empty'."""
    T2 = {0, 1, 2, 3}
    T6 = {0, 1, 2}
    T9 = {0, 1}
    must(T2 >= T6 and T6 >= T9)
    must(len(T2) > 0 and len(T6) > 0 and len(T9) > 0)
    must(len(T2 & T6 & T9) > 0)
    return show(len(T2 & T6 & T9) == 2)


@theorem
def the_exactly_parabolic_and_circular_product_ansatz_has_a_nonzero_tidal_term():
    """The naive flat candidate -- inner pair exactly circular, outer body exactly on a Kepler
    parabola -- is not a solution: for equal inner masses m/2 at +-a e/2 and body 3 at R n with
    n.e = 0, the pair acceleration from body 3 is -m3 a e/(R^2 + a^2/4)^(3/2), of size
    m3 a/(R^2 + a^2/4)^(3/2) > 0.  So a flat launch is not realised by this exact product
    configuration; producing one needs a non-product (and non-algebraic) orbit.  Exact instance
    m3 = 2, a = 1, R = 10: 4/(401/4)^3 > 0."""
    m3, a, R = Q(2), Q(1), Q(10)
    rho2 = R**2 + a**2 / 4
    val2 = m3**2 * a**2 / rho2**3
    must(rho2 == Q(401, 4))
    must(val2 > 0)
    return show(val2 > 0)


# =====================================================================================
# Part F.  The child, named and open.
#
# Statement P is the existence of a fixed clock order (equivalently, a computable decision)
# that separates fast escape from turn for all launches of the sub-threshold circular first
# leg, for all large R, with no lower bound on the inner angular momentum H.  It is recorded
# as a sorry so the ledger names it.  It is not proved and not refuted here.
# =====================================================================================


@theorem
def statement_P_exact_circular_first_leg_separator():
    """THE CHILD, NOT SHOWN.  A computable decision (or a fixed clock order) for the
    sub-threshold circular first-leg separator on the node-R launch family, exact rather than
    an enclosure.  The first three coefficients D, b6, Psi are explicit and exact, so orders
    two, six and nine are exact decisions off their tie sets; the deciding order is unbounded
    unless the flat set (all coefficients zero) is empty.  No proof and no counterexample is
    supplied; see b6-focus-r-statement-p-a2.md for the precise blocker."""
    return sorry(
        "STATEMENT P (sub-threshold circular first-leg separator), exact-decision form. "
        "Launches of the node-R first leg: unequal inner masses, compact family with spin slack, "
        "note 125's velocity box, polynomial input height, radial outer data (|e x z|^2 = O(1/R), "
        "e3 != 0), and no lower bound on H.  Need one fixed clock order, or a computable two-way "
        "decision, separating fast escape from turn/re-entry for all large R.  Equivalently, the "
        "flat set {b_2 = b_6 = b_9 = ... = 0} is empty, or |B_inf| is bounded away from 0 on the "
        "family.  The corpus gives D, b6 = -C(1-3e3^2) and Psi = A sin(2(phi_s-psi)) exactly but "
        "does not bound the deciding order; the only route is the notes' no-algebraic-arc descent, "
        "which is itself reduced with named sorries and is not applied to the radial small-H case. "
        "Open.  See b6-focus-r-statement-p-a2.md."
    )


# Print the result just above @main so a reader sees it without running the file:
#
#     b6-focus-r-statement-p-a2: Statement P is NOT proved. Checked exactly: the fate is
#     sign(B_inf); the box straddles z^2 = 2K; b6, Psi have exact computable signs; orders 2, 6, 9
#     are all silent at an inhabited tie point; a computable lower bound gives a zero test and a
#     positive-width bracket cannot; the naive parabolic+circular product ansatz has a nonzero
#     tidal term. The child remains one sorry.
#
@main
def run():
    print(
        "b6-focus-r-statement-p-a2: Statement P is NOT proved. Checked exactly: the fate is "
        "sign(B_inf); the box straddles z^2 = 2K; b6, Psi have exact computable signs; orders "
        "2, 6, 9 are all silent at an inhabited tie point; a computable lower bound gives a zero "
        "test and a positive-width bracket cannot; the naive parabolic+circular product ansatz has "
        "a nonzero tidal term. The child remains one sorry."
    )
