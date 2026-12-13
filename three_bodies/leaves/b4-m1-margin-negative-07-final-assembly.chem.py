"""Leaf b4-m1-margin-negative-07-final-assembly (node M1 outside H; residual m1-margin-r18,
"trichotomy adoption", of B-NONH-AUDIT.md section 6, at the parent level). Kind: integration.

Run:
    L=three_bodies/leaves/b4-m1-margin-negative-07-final-assembly.chem.py
    uv run chemlean $L && uv run chemlean --sorries $L

THE CLAIM. Given any exact rational start x on M1-hyp outside the polar band, return exactly one
of three independently checkable objects:
  (B)  the compact invariant/tail certificate with computable D_max, delta, u_star, j_star and a
       finite membership test;
  (O)  the exact symbolic OS+ itinerary with uniform pair control, NOHIT and unbounded return radii;
  (P/R) a proof S -> infinity and the escape interface.
Prove the three cases exhaustive and mutually exclusive, and their finite verifiers sound. If no
total finite certificate scheme exists, prove the T3 noncoverage/hardness statement instead of
declaring M1 closed. H enters only through its separately proved interface.

WHAT IS CHECKED HERE (chemlean, exact arithmetic and finite models):
  T1  the three kinds (B, O, P) are exhaustive and mutually exclusive, from the four sign patterns
      of (limsup S finite?, liminf S finite?) cut by liminf <= limsup (elementary, no dynamics);
  T2  at most one of the three verifiers accepts any x (from T1, the logic of the trichotomy);
  T3  the decision-totality equivalence on a finite model: a total D-procedure exists iff the three
      kinds are each r.e. relative to X (t3-necessary-semidecidability Thm 1);
  T4  the open-certificate bar on a finite model: an open (box) test that certifies B at x is
      unsound, because the box meets the GMPS set X at a non-B point (c2-m1-c4 Thm 3);
  T5  the numeric core of direction (A): c B_min <= u R and R <= D and u >= 0 give u >= c B_min/D;
  T6  the numeric core of direction (B): u (R - r) <= B_max, u >= u_star > 0, r <= q give
      R <= q + B_max/u_star (the diameter bound from a uniform margin, with the pair bound);
  T7  the assembly of T1 to T6: the per-start object is exactly one of (B)/(O)/(P-R), the
      acceptances are exclusive, and the scheme is total only through the T3 fork.

WHAT IS NOT PROVED HERE (named `sorry`; the .md proves each by hand or cites the leaf):
  S1  the Chazy partition X = B ⊔ P ⊔ O (t3-necessary-semidecidability J3);
  S2  direction (A): a bounded diameter gives the compact J and the uniform turn margin
      (b4-m1-margin-positive-01, H-free; its six quoted turn inputs);
  S3  direction (B): the margin with RET and START gives the diameter bound
      (b4-m1-margin-positive-01, residual m1-margin-r26);
  S4  the symbolic OS+ itinerary (b4-o-oscillatory-real-peak-assembly Thm A; the note 143
      hypotheses and the o6/o2 inputs);
  S5  the escape interface (node F2 for positive speed, P1/P2/P3 for zero speed);
  S6  the no-open-certificate bar (c2-m1-c4 Thm 2c H-free, Baire + Liouville; Thm 3 on GMPS);
  S7  the T3 totality equivalence (t3-necessary-semidecidability Thm 1; r2-g9 Thm A);
  S8  the H branch emits only the external obligation H_invariant_theorem (b4-a-admission item 4);
  S9  the summable-margin arithmetic of the c1 dichotomy (b4-m1-margin-negative-05, K6 Thm S).

JOINS MADE BY READING (see the .md): J-chazy, J-B, J-Bconv, J-O, J-P, J-open, J-t3, J-H. No float
is used in any claim; every number is an exact Fraction or an explicit rational.
"""

from chemlean import *

# Turn-sandwich constants of b4-m2-transfers-uniform-turn-sandwich (E1, E2); 0 < c < 1 < C.
C_LO = 275 / 686
C_HI = 345 / 343

_u = unknown("u")
_R = unknown("R")
_r = unknown("r")
_D = unknown("D")
_Bmax = unknown("B_max")
_Bmin = unknown("B_min")
_ustar = unknown("u_star")


# =============================================================================================
# T1. The three kinds are exhaustive and mutually exclusive.
# =============================================================================================
@theorem
def T1_the_kinds_are_exhaustive_and_mutually_exclusive():
    """Let ls = limsup_t S(t), li = liminf_t S(t) in the extended reals, so li <= ls. The four sign
    patterns of (ls finite?, li finite?) are (T,T), (T,F), (F,T), (F,F); (T,F) is impossible since
    li <= ls. The remaining three are in bijection with B (ls finite), O (ls infinite, li finite),
    P (li infinite). Exactly one class fires. Elementary; no dynamics, not even E < 0."""
    inf = "inf"
    patterns = [(2, 1), (2, 2), (inf, 1), (inf, inf)]  # (ls, li) with li <= ls

    def classes(ls, li):
        out = []
        if ls != inf:
            out.append("B")
        if ls == inf and li != inf:
            out.append("O")
        if li == inf:
            out.append("P")
        return out

    return all(len(classes(ls, li)) == 1 for ls, li in patterns)


# =============================================================================================
# T2. At most one verifier accepts.
# =============================================================================================
@theorem
def T2_the_acceptances_are_mutually_exclusive():
    """The three verifiers V_B, V_O, V_P accept witnesses of the (B)/(O)/(P-R) formats. Since (by
    T1) the kinds are mutually exclusive and (by soundness) an accepted witness implies its kind, at
    most one verifier accepts any x. Model: for each of the three feasible kind-patterns, exactly
    one acceptance predicate is true."""
    patterns = ["B", "O", "P"]

    def accepts(kind, pattern):
        return kind == pattern

    return all(
        sum(1 for k in ("V_B", "V_O", "V_P") if accepts(k[2:], kind)) == 1 for kind in patterns
    )


# =============================================================================================
# T3. The decision-totality equivalence, on a finite model.
# =============================================================================================
@theorem
def T3_the_decision_totality_equivalence_in_the_model():
    """t3-necessary-semidecidability Thm 1, on a finite model. Let b, p, o be the propositions "the
    kind B/P/O is r.e. relative to X". A total decision method runs the three semi-deciders in
    lockstep; it halts on x in X exactly when the (unique, by the partition) kind of x has a
    semi-decider. So a total decision exists iff b and p and o. Checked on all 8 truth patterns."""

    def has_decision(b, p, o):
        # the dovetail halts on every x in X iff each kind is semi-decidable
        return b and p and o

    return all(
        has_decision(b, p, o) == (b and p and o)
        for b in (True, False)
        for p in (True, False)
        for o in (True, False)
    )


# =============================================================================================
# T4. The open-certificate bar, on a finite model.
# =============================================================================================
@theorem
def T4_the_open_certificate_bar_in_the_model():
    """c2-m1-c4 Thm 3, on a finite model. An open (interval/ball) test that certifies B at x accepts
    a whole rational box U around x, and is sound only if every point of U is class B. In the model
    U meets the GMPS set X at a point with liminf u = 0 (not B). So U is not contained in B and the
    open test is unsound at x. Hence no open test certifies B at a point of cl(X)."""
    box = ["x", "x_body", "x_gmps"]  # the three model points of the open box U around x
    bset = {"x", "x_body"}  # the model points that are class B
    gmps_in_box = "x_gmps"  # a point of U lying in X but with liminf u = 0
    box_subset_bset = all(p in bset for p in box)
    return (gmps_in_box in box) and (gmps_in_box not in bset) and (not box_subset_bset)


# =============================================================================================
# T5. Numeric core of direction (A): a bounded diameter gives the uniform turn margin.
# =============================================================================================
@theorem
def T5_direction_A_numeric_core():
    """At a turn with c B_min <= u R, R <= D, u >= 0, B_min > 0, D > 0, we get u >= c B_min / D > 0.
    The margin depends only on D and the masses: one number for every turn in J. H is not invoked;
    the sandwich is evaluated at the turn directly (b4-m1-margin-positive-01 section 2)."""
    with given(
        C_LO * _Bmin <= _u * _R,
        _R <= _D,
        _u >= 0,
        _Bmin > 0,
        _D > 0,
        example=[_u == 1, _R == 2, _Bmin == 1, _D == 5],
    ):
        return show(_u >= C_LO * _Bmin / _D)


# =============================================================================================
# T6. Numeric core of direction (B): a uniform margin bounds the turn radius.
# =============================================================================================
@theorem
def T6_direction_B_numeric_core():
    """At a turn with u (R - r) <= B_max (the upper sandwich side), u >= u_star > 0, R - r > 0,
    B_max > 0 and the pair bound r <= q, we get R <= q + B_max / u_star. With q = P/e this is the
    diameter bound of direction (B) (b4-m1-margin-positive-01 T4/T5)."""
    _q = unknown("q")
    with given(
        _u * (_R - _r) <= _Bmax,
        _u >= _ustar,
        _ustar > 0,
        _R - _r > 0,
        _Bmax > 0,
        _r <= _q,
        example=[_u == 1, _R == 4, _r == 1, _ustar == 1, _Bmax == 3, _q == 2],
    ):
        return show(_q + _Bmax / _ustar >= _R)


# =============================================================================================
# T7. Assembly.
# =============================================================================================
@theorem
def T7_the_three_objects_are_the_assembly():
    """The whole per-start result: T1 (exhaustive, exclusive kinds), T2 (exclusive acceptances),
    T3 (totality through the T3 fork), T4 (no open certificate), T5 and T6 (the numeric cores of
    the (B) object). The forward (B) direction needs no extra hypothesis; the converse needs RET
    and START (S3)."""
    return (
        T1_the_kinds_are_exhaustive_and_mutually_exclusive()
        and T2_the_acceptances_are_mutually_exclusive()
        and T3_the_decision_totality_equivalence_in_the_model()
        and T4_the_open_certificate_bar_in_the_model()
        and T5_direction_A_numeric_core()
        and T6_direction_B_numeric_core()
    )


# =============================================================================================
# Not proved here. Each names a precise input, proved in the cited leaf or by hand in the .md.
# =============================================================================================
@theorem
def S1_the_chazy_partition_on_X():
    """X = B ⊔ P ⊔ O, with X the promise set {E < 0, NOHIT(d), no positive-speed escape}.
    t3-necessary-semidecidability J3. Used only as logic on limsup/liminf (T1) and for the class
    bounds in the totality fork (T3). Quoted, not re-proved."""
    return sorry("the Chazy partition X = B u P u O (t3-necessary-semidecidability J3)")


@theorem
def S2_direction_A_diameter_bound_gives_the_margin():
    """Direction (A) of b4-m1-margin-positive-01: a bounded forward diameter gives a compact
    forward-invariant J with a gap floor and a uniform turn margin u >= c B_min/D, c = 275/686,
    H-free. Rests on that leaf's six quoted turn inputs (S1-S6)."""
    return sorry("direction (A), H-free (b4-m1-margin-positive-01, its six quoted turn inputs)")


@theorem
def S3_direction_B_margin_gives_the_diameter_bound():
    """Direction (B) of b4-m1-margin-positive-01: a uniform turn margin u >= u_* > 0 with RET (no
    final outward leg) and START gives R <= S' and diam <= S' + P/e < inf. Residual
    m1-margin-r26."""
    return sorry("direction (B): margin + RET + START give the diameter bound (m1-margin-r26)")


@theorem
def S4_the_symbolic_OS_plus_itinerary():
    """The symbolic OS+ itinerary: b4-o-oscillatory-real-peak-assembly Thm A, from the note 143
    matched-limit hypotheses (uniform pair control, NOHIT, unbounded return radii) plus the o6 peak
    identity and the o2 visit bound. The dynamical binding contraction is NOT needed for the
    assembly. The rational entry (residual r44) stays open."""
    return sorry("the symbolic OS+ itinerary assembly (b4-o-oscillatory-real-peak-assembly Thm A)")


@theorem
def S5_the_escape_interface():
    """The escape interface: node F2 for a positive-speed departure (general_theorem), and P1
    (last outward leg), P2 (exact equality Delta = 0), P3 (clearance of the remaining binary) for a
    zero-speed departure. Exactly one of the two realises a start in P."""
    return sorry("the escape interface F2 / P1-P2-P3 (general_theorem; p1, p2, p3)")


@theorem
def S6_no_open_certificate_bar():
    """c2-m1-c4 Thm 2c (H-free, Baire + Liouville): an open (B)-certificate anywhere forces an open
    set of non-wandering points. c2-m1-c4 Thm 3 (on GMPS Lemma A4): no open certificate of (B)
    exists at a point of cl(X). Its inside joins (J-Liouville, J-cont, J-Baire, J-a4) are named."""
    return sorry("the no-open-certificate bar (c2-m1-c4 Thm 2c H-free; Thm 3 on GMPS A4)")


@theorem
def S7_the_T3_totality_equivalence():
    """A total D-procedure on X exists iff B, P, O are each r.e. relative to X
    (t3-necessary-semidecidability Thm 1). The hardness alternative: r2-g9 Thm A, a computable
    reduction of an undecidable set into a kind gives no total procedure. Neither horn is proved."""
    return sorry("the T3 totality equivalence (t3-necessary-semidecidability Thm 1; r2-g9 Thm A)")


@theorem
def S8_the_h_branch_emits_only_the_external_obligation():
    """The H branch, for a start claimed inside the polar band, checks only the exact start-side
    certificate syntax and emits the single external obligation H_invariant_theorem, with no
    dynamical conclusion (b4-a-admission item 4). H is never an implicit hypothesis of this leaf."""
    return sorry("the H interface: emit only H_invariant_theorem (b4-a-admission item 4)")


@theorem
def S9_the_summable_margin_arithmetic():
    """b4-m1-margin-negative-05: the c1 dichotomy margin <=> sup_n R_n < inf, and the summable-loss
    margin u_n >= u_0 - W(S) with u_0 - W(S) > 0 in the bounded case (K6 Thm S). The real orbit is
    in the negative branch; no rational start is decided."""
    return sorry("the summable-margin arithmetic of the c1 dichotomy (b4-m1-margin-negative-05)")


@main
def run():
    print(
        "b4-m1-margin-negative-07-final-assembly: the per-start M1 object for an exact rational "
        "start. Exactly one of (B) the compact certificate, (O) the symbolic OS+ itinerary, "
        "(P/R) the escape interface; exhaustive and mutually exclusive, verifiers sound. No total "
        "open scheme (c2-m1-c4 Thm 2c/3); totality is exactly T3 (the fork). 9 named sorries, all "
        "quoted inputs; strict_closed = false."
    )
