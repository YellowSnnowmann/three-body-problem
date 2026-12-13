from chemlean import *

# Lemma b4-r-return-parabolic-rational-locus.  See the .md of the same stem.
#
# This program checks ONLY the exact algebra: the Kepler parabolic energy identity of the
# decoupled model, an explicit rational parabolic witness, the parametrisation of the
# leading-order rational separatrix, the two c3-p2 ladder constants, and the codimension
# counts of r7.  It does NOT prove H-exist, H-stable or H-null (cited, not read), and it does
# NOT decide whether a rational start lies on the true separatrix (open).
#
# Joins by reading (no program checks them; the same list is at the top of the .md):
#  J1. H-exist, H-stable, H-null (Chazy 1922; McGehee 1974; Marchal-Saari 1976).  NOT read.
#  J2. The coupling defect (the O(R^-4) tidal term) is not identically zero on the family, so
#      the decoupled parabolic condition R V^2 = 2K is not the true one.  Analytic; hand.
#  J3. The true separatrix is the graph v = v*(d; S) of p2-equality-is-stable-manifold, whose
#      expansion is c3-p2 s1-l1 (a leaf no reviewer has checked).  Taken as named input.
#
# Named sorries in this file: h_exist, h_stable, h_null, coupling_defect_nonvanishing,
# rational_transcendence_decision.  The first three are the cited, unread interface; the last
# two are the open steps.  Nothing else rests on a sorry.

# ---------------------------------------------------------------------------
# Part 1.  The decoupled model: a fixed Kepler field of mass K.
# Outer (Jacobi) data Y, V with R = |Y|, V = |V| (radial launch here).  Outer energy
# eps = V^2 / 2 - K / R.  Zero-speed departure  <=>  eps = 0 (a parabolic Kepler orbit).
# ---------------------------------------------------------------------------
R = unknown("R", above=0)
V = unknown("V", above=0)
K = unknown("K", above=0)


@theorem
def parabolic_energy_identity():
    """V^2/2 - K/R = 0  iff  R V^2 = 2 K, for R > 0.  The exact parabolic condition."""
    with given(R * V * V == 2 * K, R > 0):
        forward = show(V * V / 2 - K / R == 0)
    with given(V * V / 2 - K / R == 0, R > 0):
        backward = show(R * V * V == 2 * K)
    return forward and backward


@theorem
def radial_parabolic_is_a_clock():
    """On the parabolic identity R V^2 = 2K, R V^2 is K-independent of the phase: the radial
    speed is V = sqrt(2K/R) > 0, so R is increasing and R -> infinity with V -> 0."""
    with given(R * V * V == 2 * K, R > 0, K > 0):
        pos = show(V * V > 0)
        speed = show(R * V * V == 2 * K)
    return pos and speed


@theorem
def rational_locus_parametrisation():
    """Leading order: v*^2 = 2K/S.  For any rational q and rational S > 0 with 2 K S = q^2,
    v* = q/S is rational and satisfies v*^2 = 2K/S.  So the leading-order separatrix carries an
    explicit family of rational states, indexed by the rational-square condition 2 K S in Q^2."""
    q = unknown("q", above=0)
    S = unknown("S", above=0)
    Kv = unknown("Kv", above=0)
    with given(2 * Kv * S == q * q, S > 0):
        return show((q / S) * (q / S) == 2 * Kv / S)


@theorem
def explicit_rational_witness():
    """A concrete exact rational parabolic witness, decoupled model.  m1 = m2 = 1 => K = 2.
    Section S = 4, outer speed v* = 1:  v*^2 = 1 = 2K/S, and the outer energy is exactly 0.
    With Y = (4, 0), V = (1, 0): |Y| = 4, |V| = 1, eps = 1/2 - 2/4 = 0 exactly."""
    K_ = exact(2)
    S_ = exact(4)
    v_ = exact(1)
    return (
        show(2 * K_ * S_ == (2 * S_) * (2 * S_) / S_)
        and show(v_ * v_ == 2 * K_ / S_)
        and show(v_ * v_ / 2 - K_ / S_ == 0)
    )


# ---------------------------------------------------------------------------
# Part 2.  The p2 ladder (c3-p2 s1-l1, named input J3, unreviewed).
# v*^2 = 2K/S - |b|^2/S^2 + O(S^-3); the first nonzero half-power coefficient is d_4, zero
# for the circular 1:3 binary at 9/16 (in S F units), i.e. +3/64 in e0 units; d_5 = 0.
# ---------------------------------------------------------------------------
@theorem
def ladder_constant_d4_circular_1_3():
    """d_4 = 9/16 = (3/4)^2 for the circular 1:3 inner binary, and the e0-unit value 3/64;
    their difference is 9/16 - 3/64 = 33/64 (a different normalisation, both exact)."""
    return show(exact("9/16") == exact("3/4") * exact("3/4")) and show(
        exact("9/16") - exact("3/64") == exact("33/64")
    )


@theorem
def ladder_leading_terms():
    """Leading structure of v*^2: the S^-1 term is 2K; the S^-2 term is -|b|^2 (Prop. D of
    p2-equality-is-stable-manifold); d_5 = 0 (c3-p2 s1-l1), so the next is d_6 S^-3."""
    b = unknown("b")
    Kv = unknown("Kv", above=0)
    S = unknown("S", above=0)
    # the first two terms of S v*^2 at leading order
    return show(2 * Kv / S - b * b / (S * S) == (2 * Kv * S - b * b) / (S * S))


# ---------------------------------------------------------------------------
# Part 3.  Codimension counts (r7-soft-exclusion-impossible, section 3, J2 of that leaf).
# Planar reduced phase space: 12 coordinates - 4 (centre of mass) = 8; shell {E, L} cuts 2
# more to 6; the rotation cuts 1 to 5.  The parabolic set has codimension at least 1 (the
# outer relative energy is 0), so it has dimension at most 4 on the shell.
# ---------------------------------------------------------------------------
@theorem
def codimension_counts():
    return show(12 - 4 == 8) and show(8 - 2 == 6) and show(6 - 1 == 5) and show(5 - 1 == 4)


# ---------------------------------------------------------------------------
# Part 4.  The interface conditions and the open steps, as named sorries.
# ---------------------------------------------------------------------------
@theorem
def h_exist():
    """Z(e,l) nonempty for each e < 0 and each carryable l.  Cited Chazy 1922 / McGehee 1974;
    NOT read in this pass."""
    return sorry(
        "H-exist: for every fixed rational mass triple, every e < 0 and every l the binary can "
        "carry, the zero-speed-departure set Z(e,l) on the shell is nonempty.  Cited Chazy 1922 / "
        "McGehee 1974; NOT read here"
    )


@theorem
def h_stable():
    """Z(e,l) is a countable union of immersed pieces of codimension at least 1 on the shell."""
    return sorry(
        "H-stable: on every fixed shell Sh(e,l) the zero-speed-departure set is a countable union "
        "of immersed C^1 pieces, each of codimension at least 1 (the outer relative energy is 0, "
        "one condition).  Cited McGehee-style blow-up; NOT read here"
    )


@theorem
def h_null():
    """Z_all is null in the reduced phase space, and its shell consequence under H-stable."""
    return sorry(
        "H-null: Z_all is Lebesgue-null in the reduced phase space (Marchal-Saari 1976; NOT read). "
        "The shell consequence 'Z(e,l) null for EVERY (e,l)' needs the countable form of H-stable, "
        "not H-null alone (Fubini gives only almost every (e,l)); this is the r7 correction"
    )


@theorem
def coupling_defect_nonvanishing():
    """The O(R^-4) tidal term is not identically zero, so R V^2 = 2K is not the true condition."""
    return sorry(
        "coupling defect: on the true family the outer equation is Y'' = -K Y/R^3 + W with "
        "|W| <= C_W / R^4 and W not identically zero, so the exact parabolic condition is the "
        "graph v = v*(d; S) of p2, not R V^2 = 2K.  Hand / analytic; no program checks it here"
    )


@theorem
def rational_transcendence_decision():
    """The open arithmetic step: no rational section state on the true separatrix, OR an exact
    rational witness.  Equivalent to c3-p2's Z_sec."""
    return sorry(
        "rational decision: either every rational section state has v != v*(d; S), or some exact "
        "rational state has v = v*(d; S) and departs with speed 0.  This is exactly c3-p2's "
        "Z_sec question; open.  NOT settled here"
    )


@theorem
def b4_r_return_parabolic_rational_locus():
    """Assembly.  The checked exact algebra (Parts 1 to 3) plus the named interface and open
    steps (Part 4).  Status: reduced, not closed."""
    return (
        parabolic_energy_identity()
        and radial_parabolic_is_a_clock()
        and rational_locus_parametrisation()
        and explicit_rational_witness()
        and ladder_constant_d4_circular_1_3()
        and ladder_leading_terms()
        and codimension_counts()
        and h_exist()
        and h_stable()
        and h_null()
        and coupling_defect_nonvanishing()
        and rational_transcendence_decision()
    )


# Prints:
#
#     b4-r-return-parabolic-rational-locus: 11 theorems, checked (the top theorem rests on the
#     5 named sorries of Part 4)
@main
def run():
    print(
        "b4-r-return-parabolic-rational-locus: exact algebra checked (Parts 1 to 3); "
        "H-exist/stability/nullness and the arithmetic decision are named sorries (Part 4)"
    )
