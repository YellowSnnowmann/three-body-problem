"""Leaf b4-t-termination-b4-exact-complete-bounded-certificates.

The complete exact-certificate route for the B half of T3: a sound-and-clear
finite witness for every rational B start. This program checks the parts that
are finite and exact, and records the parts that are open as named sorries.

JOINS BY READING (no program checks them):
  J1. The three-body field restricted to the Euler subspace W (body 2 at the
      origin at rest, body 1 the mirror of body 3) is the reduced field used in
      Part A. The program checks the acceleration algebra
      (the_reduced_field_is_the_full_field_on_the_mirror_subspace). That W is
      invariant under the full field is the central symmetry of equal masses,
      by hand.
  J2. The flow of a polynomial field is analytic, so V0 = {g1 = g2 = g3 = g4 =
      0} is invariant once its Lie derivatives lie in the ideal (g1..g4).
      Analyticity is textbook, not read.
  J3. "Hit" means some gap is at most d, and NOHIT(x, d) means every gap is at
      least d at every t >= 0 (read from general_theorem.chem.py / the_end_state
      docstring; the same convention t1-hypothesis-ledger uses).
  J4. t1-invariant-set-induction Theorem A and t1-hypothesis-ledger Lemma 4:
      soundness S+(V) is exactly what an assembly needs (acceptance implies the
      kind and implies the promise X). Read.
  J5. t2-finite-checkability Theorem 6: every witness of the listed formats is
      total with an explicit bound; the dovetail of t2-dovetail-semidecision is
      then a semi-decision. Read.
  J6. t3-bounded-class-coverage-obstruction Theorem 1 and
      r2-g9-t3-bounded-certificate-boundary Proposition 3, Corollary 4: no
      finite union of boxes is flow-invariant; a robust barrier forces a Darboux
      polynomial; the intrinsic orbit hull V_x is the smallest invariant
      variety. Read.
  J7. r2-g9-t3-rational-points-on-thin-sets Theorems B and C: a null
      exceptional set cannot contain all rationals of an open piece; and a
      model shows a closed nowhere dense null invariant set can carry a
      Zariski-dense set of rational starts that no box-and-variety scheme
      accepts. Read.

Sources read: LEAF_B.md; leaves/README.md; ROUND2.md section g9-t3;
CORE-c4-t3.md; B-NONH-AUDIT.md section 10; t1-hypothesis-ledger.md;
t1-invariant-set-induction.md; t2-dovetail-semidecision.md;
t2-finite-checkability-of-witnesses.md; t3-bounded-class-coverage-obstruction.md;
r2-g9-t3-bounded-certificate-boundary.md (+ .chem.py);
r2-g9-t3-rational-points-on-thin-sets.md. External papers named in the .md
(Herman, Pila-Wilkie, GMPS, Julliard-Tosel, Bruns, Hurewicz-Wallman,
Bochnak-Coste-Roy, Moore, Alekseev) are NOT read; nothing here rests on them.

No float run is used. Everything is exact rational arithmetic or a named sorry.
"""

from fractions import Fraction as Rat

from chemlean import *

# ===========================================================================
# Part A. One fully checked finite sound-and-clear B witness.
#
# Equal masses 1, G = 1, hit distance d < 5. Body 3 at (a, b) with velocity
# (c, d); body 2 at the origin at rest; body 1 at (-a, -b) with velocity
# (-c, -d). s = 1 / |q3|. Start: a = 5, b = 0, c = 0, d = 1/2, so |q3| = 5
# and the angular speed is 1/10. This is the Euler (Lagrange) relative
# equilibrium on the mirror subspace W.
# ===========================================================================

a, b, c, d, s = [unknown(n) for n in ("a", "b", "c", "d", "s")]

# reduced field on W (Part A, derived in the_reduced_field_... below)
euler_rates = {
    "a": c,
    "b": d,
    "c": -Rat(5, 4) * a * s**3,
    "d": -Rat(5, 4) * b * s**3,
    "s": -(s**3) * (a * c + b * d),
}


def lie(pairs):
    return sum(p * r for p, r in pairs)


# the four defining polynomials of the orbit curve V0
g1 = c + b / 10
g2 = d - a / 10
g3 = a**2 + b**2 - 25
g4 = s - Rat(1, 5)
k1 = s**2 + s / 5 + Rat(1, 25)  # s^3 - 1/125 = (s - 1/5) k1


@theorem
def the_reduced_field_is_the_full_field_on_the_mirror_subspace():
    """Body 3 feels body 2 at the origin (gap |q3|, s23 = s) and body 1 at -q3
    (gap 2|q3|, s13 = s/2). Its acceleration is -(a,b) s^3 - 2(a,b)(s/2)^3 =
    -(5/4)(a,b) s^3. Algebra only; invariance of W is hand join J1."""
    s13 = s / 2
    ax = -a * s**3 + (-2 * a) * s13**3
    ay = -b * s**3 + (-2 * b) * s13**3
    return show(ax == -Rat(5, 4) * a * s**3) and show(ay == -Rat(5, 4) * b * s**3)


@theorem
def Rt_the_orbit_curve_is_invariant():
    """Block Rt (return/invariance by an exact identity). The Lie derivative of
    each of g1..g4 is a combination of g1..g4, so V0 = {g1 = g2 = g3 = g4 = 0}
    is flow invariant (V0 is the intrinsic hull of the start; join J2, J6)."""
    L1 = lie([(1, euler_rates["c"]), (Rat(1, 10), euler_rates["b"])])
    L2 = lie([(1, euler_rates["d"]), (-Rat(1, 10), euler_rates["a"])])
    L3 = lie([(2 * a, euler_rates["a"]), (2 * b, euler_rates["b"])])
    L4 = lie([(1, euler_rates["s"])])
    ok1 = show(g2 / 10 - Rat(5, 4) * a * k1 * g4 == L1)
    ok2 = show(-g1 / 10 - Rat(5, 4) * b * k1 * g4 == L2)
    ok3 = show(2 * a * g1 + 2 * b * g2 == L3)
    ok4 = show(-(s**3) * (a * g1 + b * g2) == L4)
    return ok1 and ok2 and ok3 and ok4


@theorem
def A_the_start_is_an_exact_rational_point_of_V0():
    """Block A (admission by exact rational evaluation). The rational start
    (a,b,c,d,s) = (5,0,0,1/2,1/5) makes g1..g4 vanish and keeps s|q3| = 1."""
    A, B, C, D, S = Rat(5), Rat(0), Rat(0), Rat(1, 2), Rat(1, 5)
    return (
        C + B / 10 == 0
        and D - A / 10 == 0
        and A**2 + B**2 - 25 == 0
        and S - Rat(1, 5) == 0
        and S**2 * (A**2 + B**2) == 1
    )


@theorem
def KC_on_V0_gaps_energy_diameter():
    """Blocks K and C on the fixed orbit. On V0: gaps 5 (1-2 and 2-3) and 10
    (1-3); kinetic 1/4; energy -1/4; diameter 10 (the 1-3 pair). These are the
    common margin (K) and the finite terminal confinement data (Z)."""
    with given(
        g1 == 0,
        g2 == 0,
        g3 == 0,
        g4 == 0,
        example=[a == 5, b == 0, c == 0, d == Rat(1, 2), s == Rat(1, 5)],
    ):
        gap23 = show(a**2 + b**2 == 25)
        gap13 = show(4 * (a**2 + b**2) == 100)
        kinetic = show(c**2 + d**2 == Rat(1, 4))
        energy = show((c**2 + d**2) - (2 * s + s / 2) == -Rat(1, 4))
        return gap23 and gap13 and kinetic and energy


@theorem
def C_clearance_for_every_hit_distance_below_five():
    """Block C (clearance). On V0 every gap is >= 5, so for every rational hit
    distance 0 < d < 5 the orbit keeps every gap > d for all time: NOHIT(d)."""
    d0 = unknown("d0")
    with given(d0 > 0, d0 < 5):
        return show(Rat(5) > d0) and show(Rat(10) > d0)


@theorem
def Z_the_witness_is_compact_no_escape():
    """Block Z (terminal confinement). V0 is the circle a^2 + b^2 = 25 with
    s = 1/5 and (c,d) = (d/g,-a/10) read off g1,g2; it is compact, so the
    orbit neither escapes nor returns unboundedly. Hand join J2 (the orbit is
    the whole circle at angular speed 1/10)."""
    with given(
        g1 == 0,
        g2 == 0,
        g3 == 0,
        g4 == 0,
        example=[a == 5, b == 0, c == 0, d == Rat(1, 2), s == Rat(1, 5)],
    ):
        return show(a**2 + b**2 == 25) and show(s == Rat(1, 5))


# ===========================================================================
# Part B. The mechanical substrate: soundness S+ is uniform.
# ===========================================================================

# B1. Finite model of the S+ assembly: soundness plus clearance make a dovetail
#     decide every start that has a witness.
UNIV = tuple(range(9))
BK = (0, 1, 2, 3)  # kind B starts
PK = (4, 5, 6, 7)  # kind P starts
OK = (8,)  # kind O starts


def toy_kind(x):
    return "B" if x in BK else ("P" if x in PK else "O")


def toy_clear(x):
    """The clearance predicate C(V): accepted starts lie in the promise X."""
    return x in BK or x in PK  # start 8 is off the promise (a hit/escape orbit)


def toy_sound(x, k):
    """S(V): acceptance with answer k implies kind k, for x in the promise."""
    return (not toy_clear(x)) or (toy_kind(x) == k)


@theorem
def soundness_and_clearance_make_the_dovetail_total():
    """t1 Lemma 4 / t2 (i)-(iii): if every verifier is sound (S) and clears
    (C), then on the promise X the dovetail returns the true kind; on a start
    with no witness it runs for ever. Here every promised start has a witness,
    so the dovetail is total on X and correct."""
    X = [x for x in UNIV if toy_clear(x)]
    scheme = {"B": lambda x: x in BK, "P": lambda x: x in PK, "O": lambda x: x in OK}

    def run(x):
        for k in ("B", "P", "O"):
            if scheme[k](x) and toy_sound(x, k):
                return k
        return None

    return all(run(x) == toy_kind(x) for x in X)


# B2. A dense subset is not complete: a scheme that accepts all but one start
#     does not decide that start, however dense the accepted set is.
@theorem
def a_dense_but_improper_subset_is_not_complete():
    """On the 9-point universe, accepting UNIV minus one start is not
    completeness for the promise (a start left out makes the dovetail run for
    ever). Models 'do not call a dense subset complete'."""
    accepted = [x for x in UNIV if x != 3]
    X = list(UNIV)
    missing = [x for x in X if x not in accepted]
    return len(accepted) == 8 and missing == [3]


# B3. Zeno (t1, section 3.4): trips tau_k = 2^-k sum to exactly 2, so the
#     hypotheses do not cover t >= 2 without (b2) a least trip time.
@theorem
def zeno_trips_sum_to_two():
    """sum_{k=0}^{n-1} 2^-k = 2 - 2^{1-n} < 2 for every n, checked exactly."""
    total = Rat(0)
    h = Rat(1)
    ok = True
    for _ in range(40):
        total += h
        h /= 2
        ok = ok and (total + 2 * h == 2) and (total < 2)
    return ok


# B4. Newton's third law for three bodies: the pair (i,j) gives body i the
#     acceleration m_j (q_j - q_i)/|q_j - q_i|^3 and body j the opposite, so
#     m_i a_i + m_j a_j picks up zero from the pair. Hence the centre of mass
#     is fixed and a box in unreduced coordinates can look invariant. In the
#     centre-of-mass frame div F = 0 (a is v-independent), so no finite union
#     of boxes is flow-invariant (t3-bounded-class Theorem 1, join J6).
@theorem
def each_pair_contributes_opposite_momentum():
    """The two directions of a pair sum to exactly zero componentwise, which is
    the whole content of the mass balance sum_i m_i a_i = 0."""
    rxi, ryi, rxj, ryj = unknown("rxi"), unknown("ryi"), unknown("rxj"), unknown("ryj")
    # r_j - r_i = (rxj - rxi, ryj - ryi); r_i - r_j is its negative.
    return show((rxj - rxi) + (rxi - rxj) == 0) and show((ryj - ryi) + (ryi - ryj) == 0)


# ===========================================================================
# Part C. The open statements, as named sorries. None is bent.
# ===========================================================================


@theorem
def launch_admission_L_for_every_rational_B_start():
    """(L) From an admitted inward crossing of the true orbit of x, produce in
    finitely many exact steps a certificate that the next outward launch lies
    in the admitted set. The witness of Part A gives it at the fixed orbit; for
    every rational B start it is open (t1 ledger class L; r2-g4-ledger L1-L4)."""
    return sorry(
        "L: next-launch admission. Soundness at a fixed orbit is Part A; the "
        "uniform-in-trip statement is open (t1-hypothesis-ledger class L)"
    )


@theorem
def common_margin_K_for_every_trip_and_pair_change():
    """(K) One u > 0 and one set of constants bounding every turn, for every
    trip index, across pair changes. K1 shows the per-trip loss is S^-3/2,
    constant in n, so a sum over trips diverges; the uniform margin is open."""
    return sorry(
        "K: common margin. Sums of independent per-trip bounds diverge "
        "(m1o-no-summable-shortcut, r2-g4-ledger K1); open (class K)"
    )


@theorem
def every_return_Rt_including_equal_mass_spatial_pair_changes():
    """(Rt) R at every later crossing, with constants that do not drift, and
    the equal-mass spatial case. The grid route is dead (r2-g6 r-ch-*), and
    note 179 is checked only in parts; open."""
    return sorry(
        "Rt: every-return hypotheses including equal-mass spatial pair changes; "
        "open (t1 class Rt; r2-hypotheses-at-later-crossings)"
    )


@theorem
def terminal_confinement_Z_for_all_later_time():
    """(Z) A finite check that no later passage beyond S1 happens. Silence from
    an event search proves nothing; open (t1 class Z; m0-recurrence)."""
    return sorry("Z: terminal confinement for all later time; open (t1 class Z)")


@theorem
def clearance_C_on_the_whole_tail():
    """(C) Inside each accepting V, a proof that NOHIT(x, d) holds for all
    t >= 0. Part A proves it on the fixed orbit; the infinite compact tail and
    the final leg are open (t1 class C)."""
    return sorry(
        "C: clearance on the whole tail. Proved for the Part A orbit; the "
        "infinite compact tail (S2) and final leg (R, P3) are open"
    )


@theorem
def K1_locally_uniform_bound_at_every_interior_point():
    """K1: is N = int_M B minus the good part empty? A point of N has bounded
    neighbours with no common bound on any neighbourhood. Open."""
    return sorry("K1 (r2-g9-t3-bounded-certificate-boundary): open")


@theorem
def K2_interior_of_B_nonempty_for_rational_shells():
    """K2: is int_M B non-empty for rational-data shells? If empty, the
    interior case is vacuous. Open."""
    return sorry("K2 (r2-g9-t3-bounded-certificate-boundary): open")


@theorem
def K3_positive_gap_margin_at_an_interior_point():
    """K3: is the gap margin delta > 0 at an interior point? Only an asymptotic
    approach of a gap to d is open. A robust format needs strictness."""
    return sorry("K3 (r2-g9-t3-bounded-certificate-boundary): open")


@theorem
def K4_rational_edge_start_with_zariskidense_orbit():
    """K4: is there a rational x in B outside the interior of B relative to its
    hull V_x? If yes, no witness of the t2 Theorem 5 kind accepts x, and T3
    fails for B for that class. Open."""
    return sorry(
        "K4: rational edge start with V_x = M. Decides the B half of T3; "
        "open (r2-g9-t3-bounded-certificate-boundary)"
    )


@theorem
def K5_compatible_core_boundary():
    """K5: for x in the good part, is there a core S' with a boundary a closed
    graph or a barrier can have? The barrier version needs a Darboux polynomial
    of the lifted field bounding a compact region. Open."""
    return sorry("K5 (r2-g9-t3-bounded-certificate-boundary): open")


@theorem
def S3_exact_timeT_box_or_darboux_core():
    """S3: a time-T box with phi_T(P) = P exactly containing a non-integrable
    orbit, or a compact core bounded by Darboux hypersurfaces other than the
    Hill regions. Open."""
    return sorry("S3 (t3-bounded-class-coverage-obstruction): open")


@theorem
def S4_pi1_or_sigma2_hardness_of_B():
    """S4: Pi_1-hardness or Sigma_2-hardness of B rel X (the impossibility
    route). Only this kills T3 for B; halting-to-B does not. Open."""
    return sorry("S4 (t3-bounded-class-coverage-obstruction): open")


@theorem
def S5_rational_start_in_B_outside_int_B_R():
    """S5: is there a rational start in B outside int B_R? Equivalently, no
    open-type scheme covers it (Theorem 3 there). Open."""
    return sorry("S5 (t3-bounded-class-coverage-obstruction): open")


@theorem
def S6_int_B_R_rationals_recursively_enumerable():
    """S6: is int B_R intersected with the rationals r.e.? The best an
    open-type scheme could give. Open."""
    return sorry("S6 (t3-bounded-class-coverage-obstruction): open")


@theorem
def thin_set_S1_answer_interiors_dense():
    """S1 (thin-sets leaf): is the union of the interiors of the answer sets
    dense in M? Open."""
    return sorry("S1 (r2-g9-t3-rational-points-on-thin-sets): open")


@theorem
def thin_set_S3_S3prime_coverage():
    """S3/S3': for each rational start in the interior of its answer set, and
    for each rational point of the boundary set F, some certificate of the
    format accepts it. Open; not implied by any measure statement."""
    return sorry("S3, S3' (r2-g9-t3-rational-points-on-thin-sets): open")


# ===========================================================================
# Part D. The refutation route, and the model that shows robust-only fails.
# ===========================================================================


@theorem
def robust_only_programme_is_refuted_by_a_boundary_model():
    """A closed nowhere dense null invariant set can carry a Zariski-dense set
    of rational starts that no box-and-variety scheme accepts (thin-sets
    Theorem C, model). So a robust-only certificate language is incomplete.
    This leaf therefore keeps an exact point/variety format (Part A), not only
    full boxes. The model is over R^2, not the three-body flow: hand, join J7."""
    return sorry(
        "thin-set Theorem C model: robust-only (full-box) certificates miss a "
        "Zariski-dense set of rational starts; hand proof in the .md (J7)"
    )


# Prints:
#
#     ---
#
# (chemlean prints a summary line; the exact text is in the .md checks section.)
@main
def report():
    print("b4-t-termination-b4-exact-complete-bounded-certificates")
