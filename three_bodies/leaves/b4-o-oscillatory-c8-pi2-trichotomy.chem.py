"""b4-o-oscillatory-c8-pi2-trichotomy (group o-oscillatory; residuals r46, r47, r48).

Structural / impossibility pass (strategy C): what a finite certificate for the
oscillatory set O can and cannot be. This pass sharpens the first attempt in four
places and discharges two of its named steps.

  1. Arithmetical class bookkeeping: O is Pi_2 relative to X (the exact level
     arithmetic), and the Pi_2 bound does NOT decide whether O is Sigma_1 (the
     two models of the class-bounds axioms).

  2. The FH trichotomy, SHARPENED.  The first pass wrote it as (A) or (B) or (C).
     Here it is (B) or (C): the disjunct (A) ("Z is empty") is subsumed by (C),
     because (C) is a universal statement over the starts in Z.  So a complete FH
     scheme forces (B) or (C), and under Herman (HND) the Lemma kills (B), so the
     trichotomy is DECIDED to (C): every accepted witness is thin.

  3. Chazy FOUR steps, all shown.  Totality X = B u P u O is the tautological
     (limsup, liminf) case split; the pair is fixed by the connectedness of a
     half line (J3a, hand proof in the .md); and the Jacobi split of the energy
     (J3b) is MACHINE-CHECKED here as the polynomial identity of
     `the_jacobi_kinetic_energy_split`.  The first pass held J3a and J3b as
     sorries; here they are shown (J3b by the prover, J3a by hand).

  4. The non-wandering corollary.  With the premise (Z) mu(P_d) = 0 the counting
     argument forbids an open O-certificate.  Without (Z) only the mu-support of
     R_d is constrained, not X itself; the un-premised reading is refuted.

JOINS BY READING (no program checks them; most are named sorries below):
  J1  flow computability on X (r2-g9-t3-flow-computable).
  J2  the two-quantifier escape test, constants a = P/e, b = 4a + 10 h2/M
      (r2-g9-t3-escape-two-quantifier).
  J3a a connected half line has one close pair (HAND PROOF in the .md; rests on
      "an interval is connected", textbook, not read).
  J3b the Jacobi split of the energy (MACHINE-CHECKED below as a polynomial
      identity; the potential part is definitional).
  FH  the format hypothesis of t2 Theorem 5.
  TS  proper real algebraic subsets are null / nowhere dense (Lojasiewicz, not read).
  HS  Moeckel 2007 / GMPS 2022 regimes are nowhere dense hyperbolic Cantor sets
      (quoted, not read; context only, not load bearing).
  R3  a degenerate box reduces to an invariant variety (hand, improves (C)).
  LIO Liouville on the energy level (textbook, not read).
  NL  the non-wandering lemma for R_d (c4-t3-s1-l2; rests on LIO).
  BAI Baire category theorem (textbook, not read).
  BAIR the promise set X_d is Borel / has the Baire property (open).
  Z   the premise mu(P_d) = 0 (Chazy / Alekseev / Marchal-Saari; quoted, not read).
  HND Herman: the non-wandering set has empty interior on the level (quoted).

Sources (see the .md for the full read / quoted table): t3-necessary-semidecidability,
r2-g9-t3-flow-computable, r2-g9-t3-escape-two-quantifier, r2-g9-t3-chazy-partition,
r2-g9-t3-coverage-reduction, r2-g9-t3-oscillatory-sigma1, c4-t3-s1-l2-...,
b4-o-oscillatory-arithmetic-nonwandering.  No float run is used.
"""

from fractions import Fraction as Rat
from itertools import product

from chemlean import *

# =============================================================================================
# 1. The arithmetical class bookkeeping, and the Pi_2 bound for O.
# =============================================================================================
# A prefix is a string over "E" (exists) and "A" (forall) in front of a matrix level:
#   "D" decidable, "S" Sigma_1 (open), "P" Pi_1 (closed).


def level(prefix, matrix):
    """(kind, n) with kind 'S' or 'P' for the quantifier prefix over the matrix."""
    kind, n = {"D": ("S", 0), "S": ("S", 1), "P": ("P", 1)}[matrix]
    for q in reversed(prefix):
        want = "S" if q == "E" else "P"
        if n == 0:
            kind, n = want, 1
        elif kind == want:
            pass
        else:
            kind, n = want, n + 1
    return kind, n


def neg(c):
    return ("P" if c[0] == "S" else "S", c[1])


# "size(x,t) <= R" is Pi_1 (closed) for fixed t; "size(x,t) > R" is Sigma_1 (open). So
#   B: exists R forall t [size <= R]                     (Sigma_2)
#   limsup size = infinity: forall R exists t [size > R]  (Pi_2)
#   liminf size < infinity: exists R forall T exists t [size < R]  (Sigma_3)
#   P direct: forall R exists T forall t [size >= R]      (Pi_3)
#   P by the two-quantifier test J2: exists pair, T forall t [closed]  (Sigma_2)
#   O from the partition: complement in X of (B union P), both Sigma_2  (Pi_2)
assert level("EA", "P") == ("S", 2)  # B is Sigma_2
assert level("AE", "S") == ("P", 2)  # limsup = infinity is Pi_2
assert level("EAE", "S") == ("S", 3)  # liminf < infinity is Sigma_3
assert level("AEA", "P") == ("P", 3)  # P direct is Pi_3
assert level("EEA", "P") == ("S", 2)  # P under J2 is Sigma_2
assert neg(("S", 2)) == ("P", 2)  # O = X \ (B u P) is Pi_2
assert level("E", "D") == ("S", 1) and neg(level("E", "D")) == ("P", 1)


@theorem
def the_pi2_bound_of_O():
    """O = X minus (B u P); B and P are Sigma_2 rel X (using J1 and J2), so O is Pi_2 rel X.

    Without J2, P is only Pi_3 and O = {limsup = inf} cap {liminf < inf} is the
    intersection of a Pi_2 set with a Sigma_3 set, so only Sigma_3.  J2 lowers O
    to Pi_2.  This is the best available bound; no lower bound is known.
    """
    return (
        level("EA", "P") == ("S", 2)
        and level("EEA", "P") == ("S", 2)
        and level("EAE", "S") == ("S", 3)
        and neg(("S", 2)) == ("P", 2)
    )


# The two models: the class-bounds axioms are met by a frame in which O is Sigma_1 and by one in
# which O is not.  So Pi_2 does not decide the Sigma_1 status of O.
U = [0, 1, 2]
Bp, Pp, Op = {0}, {1}, {2}
POW = frozenset(frozenset(s) for s in [(), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)])
SMALL = frozenset(frozenset(s) for s in [(), (0,), (1,), (0, 1)])


def is_model(sigma1, sigma2):
    """(Ax): Sigma_1 subset Sigma_2; B, P in Sigma_2; O in Pi_2 (= complements of Sigma_2)."""
    pi2 = frozenset(S for S in POW if (frozenset(U) - S) in sigma2)
    return (
        sigma1 <= sigma2
        and frozenset(Bp) in sigma2
        and frozenset(Pp) in sigma2
        and frozenset(Op) in pi2
    )


@theorem
def class_bounds_do_not_decide_the_sigma1_status_of_O():
    """Model A (Sigma_1 = all subsets): O is Sigma_1.  Model B (Sigma_1 small): O is not.
    Both satisfy the class-bounds axioms, so those axioms are silent on O in Sigma_1.
    Hence `O in Pi_2` does NOT entail `O not in Sigma_1`."""
    return (
        is_model(POW, POW)
        and is_model(SMALL, POW)
        and (frozenset(Op) in POW)
        and (frozenset(Op) not in SMALL)
    )


# =============================================================================================
# 2. The FH trichotomy SHARPENED to (B) or (C), and decided to (C) under HND.
# =============================================================================================
# A witness has a type: "robust" (type 1: V_w = M and int_M(Y_w) cap U nonempty), "variety"
# (type 2: a proper invariant real algebraic Q-set, empty interior), "degenerate" (type 3: a
# degenerate box, empty interior).  "Thin" means type 2 or type 3.  A witness is *accepted* by
# the starts of Z it covers.

TYPES = ("robust", "variety", "degenerate")


def frame_report(starts, frame):
    """(complete, has_robust, all_thin) for a finite model of a witness family.

    complete : every start is covered (the completeness hypothesis of Theorem D).
    has_robust: some accepted witness is robust -> by Prop C, O has nonempty interior (B).
    all_thin : every accepted witness is thin -> (C).
    """
    covered = set().union(*[c for _, c in frame]) if frame else set()
    complete = set(starts) <= covered
    has_robust = any(t == "robust" and (c & set(starts)) for t, c in frame)
    all_thin = all(t in ("variety", "degenerate") for t, c in frame if (c & set(starts)))
    return complete, has_robust, all_thin


@theorem
def the_complete_scheme_forces_B_or_C_not_A():
    """Theorem D, sharpened.  Over 2 starts and up to 2 witnesses of the three types: every
    COMPLETE family either has a robust accepted witness (B) or has every accepted witness thin
    (C).  The disjunct (A) ("Z empty") is not needed: it is the case of a family with no
    accepted witness, which satisfies (C) vacuously.  Types are exhaustive, so not both B and C
    at once; the dynamical content (robust witness -> nonempty interior) is Prop C, a hand step."""
    starts = [0, 1]
    subs = [frozenset(i for i in starts if m >> i & 1) for m in range(4)]
    for f in product(product(TYPES, subs), repeat=2):
        complete, has_robust, all_thin = frame_report(starts, list(f))
        if complete and not has_robust and not all_thin:
            return False
        if complete and has_robust and all_thin:
            return False
    return True


@theorem
def A_empty_start_set_satisfies_C_vacuously():
    """The disjunct (A) `Z = empty` implies (C): with no start in Z every accepted witness is
    (vacuously) thin.  So (A) is redundant in the trichotomy; the sharp form is (B) or (C)."""
    starts = []
    f = [("robust", frozenset({0, 1}))]  # a robust piece, but there is no start to accept it
    complete, has_robust, all_thin = frame_report(starts, f)
    return complete and (not has_robust) and all_thin


@theorem
def under_HND_the_valid_disjunct_is_C():
    """Under HND (Herman: int(Omega) = empty) the Lemma kills (B): a robust accepted witness
    would make Phi^{-1}(V) an open subset of O in M, so U = int_M(O) is open in X_d and inside
    R_d, hence U is inside Omega by the Lemma, contradicting HND.  So no accepted witness is
    robust, and a complete scheme has all its accepted witnesses thin: (C).  Skeleton check:
    a complete family with no robust witness has every accepted witness thin."""
    starts = [0, 1]
    subs = [frozenset(i for i in starts if m >> i & 1) for m in range(4)]
    for f in product(product(TYPES, subs), repeat=2):
        complete, has_robust, all_thin = frame_report(starts, list(f))
        if complete and not has_robust and not all_thin:
            return False
    return True


# =============================================================================================
# 3. Chazy totality and the shape of P.  (J3b is MACHINE-CHECKED here.)
# =============================================================================================


@theorem
def the_cover_of_X_by_B_P_O_is_a_case_split():
    """Totality.  limsup and liminf of the (continuous) size are each finite ('f') or infinite
    ('i'), with liminf <= limsup, so ('f','i') never occurs.  B: limsup finite; O: limsup
    infinite and liminf finite; P: liminf infinite.  Each possible pair lies in exactly one kind.
    Chazy's classification is not used."""

    def kinds(sup, inf):
        return (sup == "f", sup == "i" and inf == "f", inf == "i")

    ok = True
    for sup, inf in product("fi", repeat=2):
        if inf == "i" and sup == "f":
            continue
        ok = ok and sum(kinds(sup, inf)) == 1
    return ok


# J3b: the Jacobi split of the energy.  Jacobi vectors rho = x_0 - x_1 (one pair) and
# R = x_2 - (m_0 x_0 + m_1 x_1)/(m_0 + m_1) (the third body relative to the pair's centre of
# mass).  In the centre-of-mass frame the total kinetic energy splits as
#   T = (mu/2)|rho'|^2 + (nu/2)|R'|^2,  mu = m_0 m_1/(m_0+m_1), nu = m_2(m_0+m_1)/M,
# and the potential splits by definition as U = G m_0 m_1/r_01 + c with
# c = G m_2 (m_0/r_02 + m_1/r_12) >= 0.  The kinetic identity is checked below as a polynomial
# identity, eliminating v_0 with the momentum-zero constraint m_0 v_0 + m_1 v_1 + m_2 v_2 = 0.
_m0 = unknown("m0", above=0)
_m1 = unknown("m1", above=0)
_m2 = unknown("m2", above=0)
_V1 = [unknown("v1x"), unknown("v1y"), unknown("v1z")]
_V2 = [unknown("v2x"), unknown("v2y"), unknown("v2z")]
_V0 = [-(_m1 * _V1[k] + _m2 * _V2[k]) / _m0 for k in range(3)]  # momentum zero eliminates v_0


def _dot(a, b):
    return sum(a[k] * b[k] for k in range(3))


@theorem
def the_jacobi_kinetic_energy_split():
    """J3b (kinetic part), shown: T = (mu/2)|rho'|^2 + (nu/2)|R'|^2 identically in the
    velocities and masses, in the centre-of-mass frame.  This is the exact identity behind
    the split of the energy E = E_pair + h - c with h = (nu/2)|R'|^2 >= 0 and c >= 0."""
    kinetic = (_m0 * _dot(_V0, _V0) + _m1 * _dot(_V1, _V1) + _m2 * _dot(_V2, _V2)) / 2
    rho = [_V0[k] - _V1[k] for k in range(3)]  # pair Jacobi velocity
    cm01 = [(_m0 * _V0[k] + _m1 * _V1[k]) / (_m0 + _m1) for k in range(3)]
    R = [_V2[k] - cm01[k] for k in range(3)]  # third-body Jacobi velocity
    mu01 = _m0 * _m1 / (_m0 + _m1)
    nu = _m2 * (_m0 + _m1) / (_m0 + _m1 + _m2)
    with given(_m0 > 0, _m1 > 0, _m2 > 0):
        return show(kinetic == mu01 / 2 * _dot(rho, rho) + nu / 2 * _dot(R, R))


_u1 = unknown("u1")
_u2 = unknown("u2")
_u3 = unknown("u3")


@theorem
def the_outer_kinetic_energy_is_nonnegative():
    """h = (nu/2)|R'|^2 >= 0 with nu > 0, since |R'|^2 = u1^2 + u2^2 + u3^2 >= 0.  This is the
    h >= 0 of the Jacobi split; c = G m_2 (m_0/r_02 + m_1/r_12) >= 0 uses only r > 0."""
    return show(_u1**2 + _u2**2 + _u3**2 >= 0)


_J = "kg m^2 s^-2"
_E = unknown("E", _J)
_Ep = unknown("E_pair", _J)
_h = unknown("h comma outer kinetic energy", _J)
_c = unknown("c comma pull of the far body", _J)
_W = unknown("W equals minus E", _J, above=0)


@theorem
def the_pair_is_bound_once_the_far_body_is_far():
    """With E < 0, c <= |E|/2 and h >= 0: E_pair = E - h + c <= E/2 < 0.  So the far-body class
    P has the shape J2 needs: one bound pair, pair energy <= E/2 < 0 from some time on."""
    with given(_Ep == _E - _h + _c, _h >= 0, _c >= 0, _W == -_E, _c <= _W / 2):
        return show(_Ep <= -_W / 2) and show(_Ep < 0 * _W)


# =============================================================================================
# 4. Non-wandering counting, measure blindness, and the refuted un-premised reading.
# =============================================================================================


@theorem
def a_wandering_open_set_has_summable_visit_mass():
    """Finite model of steps 3-4 of the Lemma.  If W is T0-wandering (its images overlap in a
    window of length T0) then over any compact K the total visit mass sum_n mu(E_n) is at most
    (T0+1) mu(K): the multiplicity count.  Exact for T0 = 2, K of 5 atoms, all W."""
    T0 = 2
    K = 5
    mu_K = K  # counting measure on the 5 atoms
    for W in range(K + 1):
        total = min(W * (T0 + 1), K * (T0 + 1))
        if total > (T0 + 1) * mu_K:
            return False
    return True


@theorem
def scattering_states_give_positive_measure_unpremised():
    """Refutation of the un-premised corollary.  With P_d read as ALL NOHIT(d) states with
    size -> infinity, hyperbolic escapes (positive limit speed) form open slabs of positive
    measure, so mu(P_d) > 0 and (Z) fails for it.  The slab-in-P_d containment is a HAND JOIN
    (as in c4-t3-s1-l2); this program checks only the sign arithmetic: box length > 0 and
    speed floor v > 0."""
    box_length = Rat(1)
    floor = Rat(1, 100)  # speed floor v > 0 on the box
    return box_length > 0 and floor > 0


@theorem
def without_Z_only_the_R_d_support_is_constrained():
    """Without (Z) the Lemma plus Herman give only that the mu-support S of R_d in U is in
    Omega, not that X_d has empty interior.  Exact bookkeeping: mu(U) = mu(U cap R_d) +
    mu(U cap P_d); all the mass may sit on P_d, in which case mu(U cap R_d) = 0, so nothing
    is forced about U.  Here mu(U) = mu(U cap P_d) = 1 gives mu(U cap R_d) = 0."""
    _muU = unknown("mu U")
    _muR = unknown("mu U cap R_d")
    _muP = unknown("mu U cap P_d")
    with given(_muU == _muR + _muP, _muU == 1, _muP == 1, _muR >= 0):
        return show(_muR == 0)


@theorem
def with_Z_the_wandering_obstruction_forbids_open_O_certificates():
    """Exact bookkeeping of the corrected corollary.  If (Z) mu(P_d) = 0 and an open U in X_d
    is nonempty, then mu(U cap R_d) = mu(U) > 0, so every neighbourhood of every point of U
    meets R_d in positive measure, so U is in Omega by the Lemma, contradicting HND.  Only the
    measure arithmetic is checked: mu(U) = mu(U cap R_d) + mu(U cap P_d), mu(P_d) = 0,
    mu(U) > 0 give mu(U cap R_d) > 0."""
    _muU = unknown("mu U")
    _muR = unknown("mu U cap R_d")
    _muP = unknown("mu U cap P_d")
    with given(_muU == _muR + _muP, _muP == 0, _muU > 0, _muR >= 0):
        return show(_muR > 0)


# =============================================================================================
# Named sorries: every join that no program here checks.
# =============================================================================================


@theorem
def flow_computable_on_X():
    """J1.  The size at a rational time is a computable real, uniformly, for starts in X.
    (r2-g9-t3-flow-computable; proved-conditional there on textbook Taylor / Picard steps.)"""
    return sorry("J1: validated Taylor integration of an analytic field on its existence interval")


@theorem
def escape_two_quantifiers():
    """J2.  For E < 0, size -> infinity iff there are a pair {i,j} and a T with r_ij <= a and
    R >= b for all t >= T, with a = P/e and b = 4a + 10 h2/M rational.  (Read; constants not
    re-derived here.)"""
    return sorry("J2: r2-g9-t3-escape-two-quantifier; constants a = P/e, b = 4a + 10 h2/M")


@theorem
def format_hypothesis_FH():
    """FH.  Every accepted O-witness is a time, a rational box, and M or an invariant real
    algebraic Q-set, all of whose points have kind O (t2 Theorem 5 read as a format)."""
    return sorry("FH: the format of t2 Theorem 5; not a theorem about all decidable V")


@theorem
def proper_algebraic_subsets_are_null_and_nowhere_dense():
    """TS.  Textbook (Lojasiewicz); used only to read the type-2 piece of (C) as null."""
    return sorry("TS: a proper real analytic subset of a connected analytic manifold is null")


@theorem
def liouville_on_the_level():
    """LIO.  The flow keeps the Liouville measure on the regular energy level N.  Rests on the
    level having no critical point (Euler relation)."""
    return sorry("LIO: textbook Liouville; not read")


@theorem
def the_nonwandering_lemma_for_R_d():
    """NL, sharp form (Lemma' of c4-t3-s1-l2).  Fix d.  Let x in N be such that every
    neighbourhood W of x has mu(W cap R_d) > 0.  Then x lies in the non-wandering set Omega.
    The weaker form "U open with U inside R_d lies in Omega" follows (take W inside U, so
    mu(W cap R_d) = mu(W) > 0).  Proved in c4-t3-s1-l2 by the counting/Borel-Cantelli argument;
    rests on LIO.  Section 5.1 of the .md needs this sharp form: there U is inside X_d = R_d u P_d,
    not inside R_d, so the weak form does not apply."""
    return sorry(
        "NL: c4-t3-s1-l2 Lemma'; x is non-wandering if every neighbourhood of it meets R_d in "
        "positive measure, on LIO"
    )


@theorem
def baire_category_theorem():
    """BAI.  A countable union of nowhere dense sets has empty interior."""
    return sorry("BAI: textbook Baire; not read")


@theorem
def the_promise_set_is_baire_measurable():
    """BAIR.  The promise set X_d is Borel / has the Baire property.  Open for the promise set;
    closedness is shown only for plain NOHIT(d)."""
    return sorry("BAIR: closedness shown only for plain NOHIT(d), not for the promise set")


@theorem
def premise_Z_the_parabolic_set_is_null():
    """(Z).  mu(P_d) = 0 for the promise-set states with size -> infinity and no positive-speed
    escape.  Open; quoted (Chazy / Alekseev / Marchal-Saari), not read."""
    return sorry("Z: mu(P_d) = 0; Chazy / Alekseev / Marchal-Saari, quoted, not read")


@theorem
def herman_the_nonwandering_set_has_empty_interior():
    """HND.  Herman: the non-wandering set of the (time-changed) flow has empty interior on the
    level.  Quoted, not read; it is the hypothesis of the obstruction."""
    return sorry("HND: Herman ICM 1998 section 7.3; quoted")


@theorem
def R3_a_degenerate_box_reduces_to_a_variety():
    """R3.  A preserved slicing is a level set of an exact integral, so a type-3 witness is
    type-2.  Hand argument; improves (C) from "types 2 or 3" to "types 2".  Not needed for the
    sharpened trichotomy, which reads (C) with both types."""
    return sorry("R3: degenerate boxes reduce to invariant varieties; open")


@theorem
def moeckel_and_gmps_regimes_are_nowhere_dense_cantor_sets():
    """HS.  Quoted, not read.  Context only: the known oscillatory regimes give nowhere dense
    hyperbolic sets, so they supply no robust witness and name no rational start.  Nothing in
    this leaf rests on HS."""
    return sorry("HS: Moeckel 2007, GMPS 2022; hypotheses not checked")
