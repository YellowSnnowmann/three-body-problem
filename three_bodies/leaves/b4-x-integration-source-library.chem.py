"""Leaf b4-x-integration-source-library: the source-and-hand-proof replay.

Group x-integration of the non-H fleet. The audit and the theorem-by-theorem
dependency replay are in b4-x-integration-source-library.md, written beside this
file. Inventory residuals covered: x-integration-r89 (H16 / note 16),
x-integration-r91 (BFM / Herman / Pila-Wilkie), x-integration-r92 (notes 23-26
and 39).

What this program checks: exact rational and integer arithmetic and the finite
boolean / limsup logic that stands behind four of the audit's verdicts. chemlean
has no vectors, no measure and no integration, so every analytic input (the
Pila-Wilkie count, Herman's non-wandering question, the note-23/26 Gronwall
bounds, the note-39 constant) enters as a named `sorry` or a `given` hypothesis.
Each `show` under a `given` is a proven implication over those hypotheses, never
a proof of the dynamics.

Joins that no program checks (the .md lists them with sources): note 16 sections
1-9 (H16); BFM Corollary 2.11; Herman ICM 1998 section 7.3; Pila-Wilkie 2006;
Julliard-Tosel / Bruns; Moeckel partially rigid; McGehee 1973/1974; Chazy
1922/1929; Meyer (book). All are as I read them (abstract or text, proofs not
read); nothing here rests on their wording beyond the named `sorry`.
"""

from fractions import Fraction as Q

from chemlean import *


def _isqrt(n):
    """Largest nonnegative integer m with m*m <= n (n a nonnegative integer)."""
    m = 0
    while (m + 1) * (m + 1) <= n:
        m += 1
    return m


# ---------------------------------------------------------------------------
# 1. Pila-Wilkie is a COUNT, never an emptiness test (r91)
# ---------------------------------------------------------------------------


@theorem
def a_counting_upper_bound_never_forces_zero():
    """#X(Q,H) <= C H^e with C >= 1, H >= 1 is consistent with #X > 0.

    Pila-Wilkie (2006) bounds the number of rational points of height <= H on
    the transcendental part X^trans by c(X,eps) H^eps. Such a bound is >= 1 for
    every H >= 1 once c >= 1, so it is satisfied by a set with one rational
    point of every height and it excludes no rational point. The general eps > 0
    case is monotone in eps (H >= 1 => H^eps >= 1), named in the .md; here the
    integer exponents e = 1..4 are checked exactly. The core c3-p2 strategy S3
    (c3-p2-s3-l4) uses PW exactly this way.
    """
    C = 1
    for e in range(1, 5):
        for H in range(1, 300):
            if not C * H**e >= 1:
                return False
    return True


@theorem
def the_transcendental_count_is_not_emptiness():
    """OPEN (named): no PW count decides whether Z = W meet Q^n is empty.

    The count bounds #Z_sec(Q,H) by C H^eps; it says nothing when the true count
    is 0 or 1. Hence c3-p2 existence (Q1) is not reached by S3. Kept open: a
    counting input cannot prove a non-existence statement.
    """
    return sorry(
        "Pila-Wilkie is a count only: c3-p2-s3-l4 reduces to sparsity c(eps) H^eps "
        "and cannot show Z empty (CORE-c3-p2 sections 2 S3 and 4.2). No program turns "
        "an upper bound c H^eps >= 1 into 'no rational point'"
    )


# ---------------------------------------------------------------------------
# 2. Reduced Herman is not Herman's question (r91)
# ---------------------------------------------------------------------------


@theorem
def an_open_set_in_a_proper_submanifold_is_null_in_the_energy_level():
    """codim(M_full, energy level) = 1 > 0, so an open subset of M_full is null there.

    CORE-c4 (s1-l3, s3-l4) needs Herman on the level of all integrals M_full: a
    non-wandering OPEN piece of M_full refutes reduced Herman. Herman's quoted
    question (ICM 1998, sec 7.3) is about the non-wandering set on the ENERGY
    surface H^{-1}(e). Planar: dim = 8, dim H^{-1}(e) = 7, and M_full (energy
    plus angular momentum fixed) has dim <= 6, so M_full has codimension >= 1 in
    H^{-1}(e) and every open subset of M_full is a null set of H^{-1}(e). An
    open set of non-wandering points of M_full need not be one of H^{-1}(e).
    This is the codimension count behind c4-t3 section 4.3 item 2.
    """
    dim_phase = 8  # planar, centre of mass removed
    dim_energy_level = dim_phase - 1  # H^{-1}(e)
    dim_M_full = 6  # E and the planar angular momentum fixed
    return dim_energy_level - dim_M_full == 1 and dim_M_full < dim_energy_level


@theorem
def reduced_herman_does_not_give_hermans_question():
    """OPEN (named): reduced Herman on M_full is not Herman's energy-level question.

    c4-t3 s1-l3 states the two are not equivalent; s3-l4 and s3-l1 Prop 6 show
    the obstruction is tied to the variant on M_full, not to the named question.
    """
    return sorry(
        "distinguishing reduced Herman (non-wandering OPEN piece of the level of all "
        "integrals M_full) from Herman's question (nowhere-dense non-wandering set on "
        "H^{-1}(e), ICM 1998 sec 7.3): c4-t3 section 4.3 item 2 says neither implies "
        "the other; the c4 obstruction is tied to the variant"
    )


# ---------------------------------------------------------------------------
# 3. Notes 23-26 give a halting reduction for PROGRAM inputs, not rationals (r92)
# ---------------------------------------------------------------------------


@theorem
def two_codes_agreeing_on_a_finite_prefix_can_differ_later():
    """For every N there are two codes equal on the first N symbols with different fate.

    Note 25 section 3 (on the estimates of notes 23-26) builds a computable map
    from a machine code M to a parameter t_M whose orbit is bounded iff M never
    halts, using approximation programs as input. A rational (a finite object)
    fixes only finitely many leading symbols, so it cannot commit the running
    bit. Model: codes over {0,1} (0 = halts, 1 = runs on); the codes 1^N 0 and
    1^{N+1} agree on the first N symbols and have opposite fate.
    """
    for N in range(1, 200):
        a = [1] * N + [0]
        b = [1] * (N + 1)
        if a[:N] != b[:N]:
            return False
        if a == b:
            return False
    return True


@theorem
def notes_23_26_give_no_rational_halting_reduction():
    """OPEN (named): notes 23-26 give a program-input reduction, not a rational one.

    Note 25 section 3 reduces nonhalting to an approximation program for a real
    start; note 27 then proposes the return-code tower (unverified). Neither
    yields UM: a fixed three-body system driven by finite rational data whose
    orbit runs a universal machine. The residual gap is the "machine, not a
    tape" obstruction of t3-rational-halting-reduction Remark 3 and
    r2-g9-t3-hardness-or-collapse section 2.
    """
    return sorry(
        "notes 23-26 (via note 27) give a halting reduction only for PROGRAM inputs; "
        "no reduction for exact rational starts (UM is missing). Settled here as: yes "
        "for computable reals, no for fractions. t3-rational-halting Remark 3; "
        "r2-g9-t3-hardness-or-collapse section 2"
    )


# ---------------------------------------------------------------------------
# 4. The note-39 constant: 2^171 replaced by checkable rationals (r92)
# ---------------------------------------------------------------------------


@theorem
def the_variable_coefficient_exponent_bound():
    """The variable-coefficient exponent is < 13797/3125 = 4.41504, so e^... < 83.

    Replaces the crude freeze of r2-g8-o-n39-explicit-const (exponent 110.4,
    constant 2^161 then 2^171). In scaled time s = tau/M^{3/2},
    int_0^s sqrt(a) dtau <= sqrt(41/20) * 5/(4 sqrt 3) * 2 ln(4+sqrt 15), and
    5/(4 sqrt 3) * 2 ln(4+sqrt 15) < (73/100)(21/5). Exact rational part:
    (36/25)(73/100)(21/5) = 13797/3125. The step e^{13797/3125} < 83 is named in
    the .md (J-E, J-F of b4-o-oscillatory-cycle-n39).
    """
    lhs = 36 * 73 * 21
    rhs = 25 * 100 * 5
    return lhs == 55188 and rhs == 12500 and Q(lhs, rhs) == Q(13797, 3125)


@theorem
def the_note_39_constants_drop_below_2_26():
    """K_xi < 2^25 (< 2^26) and K_zeta < 2^20 (< 2^21), exactly.

    ufac = 1 + (7/2)(6/5) + 512(6/5)^2 = 18562/25; wfac = 7/2 + 1024(6/5) = 12323/10.
    ubar = (18562/25) 83 < 2^16; wbar = (12323/10) 83 < 2^17.
    K_xi = 512 ubar < 2^25; K_zeta = 8 wbar < 2^20. Down from 2^171 (~10^51) to
    ~10^7. Exact rationals; the e^{...} < 83 step is J-E.
    """
    ufac = 1 + Q(7, 2) * Q(6, 5) + 512 * Q(6, 5) ** 2
    wfac = Q(7, 2) + 1024 * Q(6, 5)
    ubar = ufac * 83
    wbar = wfac * 83
    K_xi = 512 * ubar
    K_zeta = 8 * wbar
    return (
        ufac == Q(18562, 25)
        and wfac == Q(12323, 10)
        and ubar < Q(2) ** 16
        and wbar < Q(2) ** 17
        and K_xi < Q(2) ** 25
        and K_xi < Q(2) ** 26
        and K_zeta < Q(2) ** 20
        and K_zeta < Q(2) ** 21
    )


@theorem
def the_o_validator_needs_one_numerical_input():
    """LAMBOX's eps = C r has r >= S^{-1/2}; C is one number, from the Kepler constants.

    r2-g8-o-lam-boxes step 1: m = isqrt(floor(S k^2)), r = k/m. Then m^2 <= S k^2
    gives r^2 S >= 1, i.e. r >= S^{-1/2}. So the O validator's half-width is
    eps = C r, with C the single note-39 constant. b4-o-oscillatory-cycle-n39
    reduces C's chart form C_chart = C * kappa (kappa <= 3 + kappa_0+...+omega_1)
    to the Kepler derivative constants kappa_0..kappa_3, omega_1 (item S2). So the
    whole O3 constant chain has ONE named numerical input, not a free 2^171.
    Exact: m^2 <= S k^2 with S,k,m positive integers; r^2 S = (k/m)^2 S >= 1.
    """
    for k in range(1, 40):
        for S in range(1, 300):
            m = _isqrt(S * k * k)
            if m > 0 and not Q(k, m) ** 2 * S >= 1:
                return False
    return True


@theorem
def kepler_flow_derivative_constants_S2():
    """OPEN (named, one numerical input): explicit rationals kappa_0..kappa_3, omega_1.

    The unforced Kepler flow's first and second derivative bounds on the compact
    set K = {I in [I_lo,I_hi], I_hi < 0, pericentre >= d/2}. A finite sup of a
    smooth map on a compact set: a validated computation, not an analytic gap.
    Until it is evaluated no "actually checkable" constant exists for the O
    validator, so this stays the named open step (b4-o-oscillatory-cycle-n39 S2).
    """
    return sorry(
        "explicit rationals for the Kepler derivative constants kappa_0..kappa_3, "
        "omega_1 on K; the single numerical input of the O3 constant chain "
        "(b4-o-oscillatory-cycle-n39 item S2). Finite validated computation, not run here"
    )


# ---------------------------------------------------------------------------
# 5. The two remaining source consequences kept as named open steps (r89, r91)
# ---------------------------------------------------------------------------


@theorem
def h16_review_is_a_second_agent_task():
    """H16 (note 16) is a hand proof under review; its joins are listed in the .md.

    The audit reads note 16 in full and lists every load-bearing join (the
    note-15 imports of sections 2 and 6, the compactness and continuity steps,
    the growth clock of section 4, the Lipschitz bound of section 9). Its scalar
    identities have chemlean companions; the dynamical joins do not. This stays a
    named open step: an independent second-agent soundness check of note 16.
    """
    return sorry(
        "independent soundness review of note 16 (H16): radial graph, domain, v*, "
        "Lipschitz bound and every P2 use. Scalar steps are program-checked; the "
        "compactness/continuity/growth joins are hand. p2 and c3-p2-s3-l1 rest on it"
    )


@theorem
def moeckel_partially_rigid_for_unequal_masses_is_open():
    """OPEN (named): Moeckel's no-partially-rigid-motion conjecture, unequal masses.

    Read (abstract/text): the general n-body conjecture is open; only the planar
    equal-mass three-body case is proved (arXiv:2506.13570, 2025), and the
    unhinged theorem is n=3,4 (arXiv:2407.17812, 2024). CORE-c5 C3* needs it for
    unequal masses, where even the reduction to two unknowns was not feasible. So
    C3* keeps this as a named open step, not a proved input.
    """
    return sorry(
        "Moeckel no-partially-rigid-motion: open for unequal masses and d > 2; proved "
        "only for planar equal-mass 3-body (2025). CORE-c5 C3* needs the unequal case"
    )


# Prints:
#
#     b4-x-integration-source-library: source-and-hand-proof replay; reduced.
@main
def run():
    print("b4-x-integration-source-library: source-and-hand-proof replay; reduced.")
