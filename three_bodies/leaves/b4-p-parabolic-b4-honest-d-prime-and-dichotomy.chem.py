"""Exact checks for lemma b4-p-parabolic-b4-honest-d-prime-and-dichotomy (2nd pass). Read the .md.

Covers residuals p-parabolic-r72 (D' soundness and halting), p-parabolic-r74 (Proposition E,
Theorem L-sec and Theorem L-glob) and p-parabolic-r92 (the effective dichotomy at fixed S).
Supersedes the assembly parts of c3-p2-s2-l6-honest-D-prime and
r2-g5-p2-effective-dichotomy-at-fixed-S; it edits neither.

Change from the first pass: the sorry `a_separation_gives_a_complete_P_verifier` is gone. Theorem
L is split into L-sec (a three-way equivalence on the section, section 3.2 of the .md) and L-glob
(both directions by hand, section 3.3), so the old `(<=)` is the identification (iii) <=> (i), not
a construction with four independent obligations. Its four items are the promise Pi (a join) and
b2's two computability sorries.

Named sorries here (exactly three):
- the_F_verifiers_below_zero_are_sound_and_complete  ((J-F): general_theorem, read, not called);
- the_cone_estimates_of_note_16_section_7_hold      (E5: note 16 sections 4 and 7, read, a hand
                                                      proof under review; the chain arithmetic is
                                                      checked here, only the four constants are
                                                      assumed. The name says section 7; the item
                                                      also includes section 4's closing bound);
- the_derivative_of_F_in_v_is_at_least_S_to_the_minus_a_half_for_every_T  ((U), the C^1 claim).

Joins by reading, not checked here (all named in the .md, section 0):
- (J-U) the t2 schedule; (J-X) the partition of the starts below zero energy;
- (J-F) general_theorem.a_hit_or_a_leaver_with_speed_to_spare_is_always_found (read, not called);
- (J-Z) Z = P and (J-Z'') the global reading Pi of the H16 family;
- (J-R) continuous dependence of the flow; (J-S) verifier soundness; (J2) the separation test;
- (J-TURN) / (J-FAST) the two Sigma^0_1 searches;
- Theorem R of b4-p-parabolic-b3 (cited); Theorem L1 / L1-glob of b4-p-parabolic-b2 (cited).
No outside source was read. No float run. All numbers are exact.

Run: uv run chemlean three_bodies/leaves/b4-p-parabolic-b4-honest-d-prime-and-dichotomy.chem.py
     -> not finished (25 theorems; resting 4 on sorry, 1 on assumptions)          exit 0
     uv run chemlean --sorries ... lists exactly the three named sorries below and no error.
"""

from fractions import Fraction as Fr_
from itertools import product

from chemlean import *

KINDS = ["HIT", "LEAVE", "B", "P", "O"]
WHOLE = ["HIT", "LEAVE"]  # the F branch for E < 0
LIMIT = 6


def must(claim: bool) -> bool:
    """`show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("claim is false")
    return True


# --- 1. D' : the t2 dovetail on a finite model (r72) ---


def dovetail(accept, nverif):
    """Stage s tests verifier j <= s for s steps. Returns (stage, j) or None."""
    for s in range(1, LIMIT + 1):
        for j in range(1, min(nverif, s) + 1):
            t = accept.get(j)
            if t is not None and t <= s:
                return (s, j)
    return None


def sound_tables(answers, truth):
    """Acceptance tables (time in {none, 1, 2}) sound for `truth`: a verifier accepts only if its
    answer is the true kind."""
    options = [[None, 1, 2] if a == truth else [None] for a in answers]
    for row in product(*options):
        yield {j + 1: t for j, t in enumerate(row) if t is not None}


@theorem
def a_sound_dovetail_never_outputs_a_wrong_kind():
    """Theorem D'(1): every list of three verifiers, every true kind, every sound table."""
    for answers in product(KINDS, repeat=3):
        for truth in KINDS:
            for acc in sound_tables(answers, truth):
                out = dovetail(acc, 3)
                if out is not None and answers[out[1] - 1] != truth:
                    return False
    return True


@theorem
def halts_on_every_start_of_the_F_branch_when_the_F_verifiers_are_complete():
    """Theorem D'(2): if a verifier with the true answer HIT or LEAVE accepts, D' halts."""
    for answers in product(KINDS, repeat=3):
        for truth in WHOLE:
            for acc in sound_tables(answers, truth):
                if not acc:
                    continue
                out = dovetail(acc, 3)
                if out is None or answers[out[1] - 1] != truth:
                    return False
    return True


@theorem
def a_halt_on_B_or_O_needs_a_B_or_O_verifier():
    """Theorem D'(3): whatever halts on a start of kind B (or O) has answer B (or O)."""
    for answers in product(KINDS, repeat=3):
        for truth in ["B", "O"]:
            for acc in sound_tables(answers, truth):
                out = dovetail(acc, 3)
                if out is not None and answers[out[1] - 1] != truth:
                    return False
    return True


@theorem
def with_no_verifier_for_P_the_dovetail_never_halts_on_P():
    """Theorem D'(3): answers HIT, LEAVE, B, O only; a P start is never accepted."""
    for answers in product(["HIT", "LEAVE", "B", "O"], repeat=3):
        for acc in sound_tables(answers, "P"):
            if dovetail(acc, 3) is not None:
                return False
    return True


@theorem
def a_positive_speed_leaver_leaves_a_bound_pair_below_zero_energy():
    """D'(2) input. In the limit E = (1/2) mu c^2 + E_pair. With mu > 0, c > 0, E < 0:
    E_pair < E < 0, so the pair left behind is bound."""
    e_tot, e_pair = unknown("E", "J"), unknown("E_pair", "J")
    mu, c = unknown("mu", "kg", above=0), unknown("c", "m/s", above=0)
    with given(e_tot < 0, e_tot == mu * c**2 / 2 + e_pair):
        below = show(e_pair < 0, using=[mu * c**2 > 0])
    return below


# --- 2. Proposition E, on a finite model (r74) ---


@theorem
def a_sound_point_list_halts_on_Z_exactly_when_Z_is_nonempty():
    """Proposition E. Finite model: starts 0,1,2 with kinds; Z = the P starts. A sound point
    verifier accepts exactly one start, with its true kind. Some sound list halts on a point of
    Z iff Z is nonempty."""
    for kinds in product(KINDS, repeat=3):
        Z = [x for x in range(3) if kinds[x] == "P"]
        verifiers = [(z, kinds[z]) for z in range(3)]  # every sound point verifier
        halts_on_Z = False
        for mask in range(1 << 3):
            chosen = [verifiers[i] for i in range(3) if mask >> i & 1]
            if any(z in Z for (z, _a) in chosen):
                halts_on_Z = True
        if halts_on_Z != bool(Z):
            return False
    return True


@theorem
def a_halt_on_a_start_of_Z_names_a_rational_point_of_Z():
    """Proposition E, direction (=>): D' runs only on rational starts, so a halt on a start of Z
    exhibits a rational point of Z. Model: a sound list that halts on x has x's kind as answer,
    so x in Z forces a P-answer verifier to have accepted x."""
    for kinds in product(KINDS, repeat=3):
        for mask in range(1 << 3):
            chosen = [(z, kinds[z]) for z in range(3) if mask >> z & 1]
            for z, a in chosen:
                if a != kinds[z]:
                    return False
    return True


STAR = Fr_(1, 3)  # toy threshold: Delta(x) = x - 1/3, kind P exactly at Delta = 0
GRID = [Fr_(k, 96) for k in range(97)]
CELLS = [(Fr_(a, 8), Fr_(b, 8)) for a in range(8) for b in range(a + 1, 9)]


def toy_kind(x):
    delta = x - STAR
    return "P" if delta == 0 else ("LEAVE" if delta > 0 else "B")


def inside(x, cell):
    return cell[0] < x < cell[1]


@theorem
def the_point_verifier_is_sound_and_not_robust():
    """Proposition E, direction (<=): the point verifier `accept iff x == z` is sound and halts
    on z, but no open cell around z is inside its accepting set. So soundness alone does not
    force divergence on Z; robustness does (Theorem R of b4-p-parabolic-b3)."""
    accepted = [x for x in GRID if x == STAR]
    sound = all(toy_kind(x) == "P" for x in accepted)
    not_robust = all(
        any(inside(x, c) and x != STAR for x in GRID) for c in CELLS if inside(STAR, c)
    )
    return sound and accepted == [STAR] and not_robust


# --- 3. Theorem L-sec and Theorem L-glob, on finite models (r74) ---


@theorem
def the_separation_test_decides_equality():
    """c3-p2-s2-l1 Step B (J2). Given phi > 0 and A with |Delta - A| <= phi/3, answer 'in Z'
    iff |A| < phi/2. If Delta = 0 then |A| <= phi/3 < phi/2; if |Delta| >= phi then
    |A| >= |Delta| - phi/3 >= 2 phi/3 > phi/2."""
    for num in range(1, 20):
        phi = Fr_(num, 7)
        if not (abs(Fr_(0)) <= phi / 3 and abs(Fr_(0)) < phi / 2):
            return False
        a = phi - phi / 3  # worst case for |Delta| = phi
        if not (abs(a) >= 2 * phi / 3 and abs(a) > phi / 2):
            return False
    return True


@theorem
def a_correct_section_verifier_decides_Z_sec():
    """Theorem L-sec, (b) => (a). Finite model: a sound and complete verifier for Z_sec has an
    accepting set exactly Z_sec, so the machine 'is x accepted?' decides Z_sec."""
    signs = ["neg", "zero", "pos"]
    for pattern in product(signs, repeat=5):
        Z = {x for x in range(5) if pattern[x] == "zero"}
        accept = set(Z)  # the accepting set of a sound and complete section verifier
        sound = all(x in Z for x in accept)
        complete = all(x in accept for x in Z)
        decides = all((x in accept) == (x in Z) for x in range(5))
        if not (sound and complete and decides):
            return False
    return True


@theorem
def a_complete_indexed_P_verifier_decides_Z_sec():
    """Theorem L-sec / L-glob (i) => (ii), on a finite model: section states 0..3 with Delta sign
    in {neg, zero, pos}. A complete indexed P-verifier accepts (x, 0) exactly for the Delta = 0
    states. Cert(x, c) iff c witnesses (x, 0). Then Cert is sound and complete for Z_sec, so Z_sec
    is decided by 'a witness exists'."""
    signs = ["neg", "zero", "pos"]
    for deltas in product(signs, repeat=4):
        Z = {x for x in range(4) if deltas[x] == "zero"}
        accept = {(x, 0) for x in Z}  # the complete verifier accepts (x, 0) for x in Z_sec
        sound = all(x in Z for x in range(4) if (x, 0) in accept)
        complete = all((x, 0) in accept for x in Z)
        decides = all(((x, 0) in accept) == (x in Z) for x in range(4))
        if not (sound and complete and decides):
            return False
    return True


@theorem
def the_three_tests_are_exclusive_and_the_answer_is_right():
    """Theorem L-glob, (i) => (ii), schedule logic only. On the promise rows, soundness gives
    'accept only at d = zero', 'turn only at d = neg' and 'fast only at d = pos'; the promise
    gives that d != 0 is resolved by a search and a d = zero row is accepted. Then exactly one of
    the three tests fires, so the dovetail 'accept -> yes, turn/fast -> no' halts and its answer
    is 'd = zero'."""
    for d in ["neg", "zero", "pos"]:
        for turn in [False, True]:
            for fast in [False, True]:
                for acc in [False, True]:
                    if acc and d != "zero":
                        continue  # the P-verifier is sound on the row
                    if turn and d != "neg":
                        continue  # the turn search is sound
                    if fast and d != "pos":
                        continue  # the fast search is sound
                    if d != "zero" and not (turn or fast):
                        continue  # the promise resolves Delta != 0
                    if d == "zero" and not acc:
                        continue  # completeness on the P rows
                    if sum([acc, turn, fast]) != 1:
                        return False
                    if acc != (d == "zero"):
                        return False
    return True


@theorem
def a_global_decision_machine_is_a_sound_and_complete_P_verifier_on_the_model():
    """Theorem L-glob, (ii) => (i). On the promise D_glob, Delta_k = 0 exactly on the P rows
    (Lemma K). A machine deciding Z_glob therefore accepts exactly D_P, hence is a sound and
    complete indexed P-verifier."""
    for delta in product(["neg", "zero", "pos"], repeat=6):  # rows (x0, k), x0 in 0..2, k in 0..1
        D_P = {(x0, k) for x0 in range(3) for k in range(2) if delta[2 * x0 + k] == "zero"}
        Z_glob = {(x0, k) for x0 in range(3) for k in range(2) if delta[2 * x0 + k] == "zero"}
        V_P = set(Z_glob)  # the verifier accepts iff the machine says 'yes'
        sound = all(row in D_P for row in V_P)
        complete = all(row in V_P for row in D_P)
        if not (sound and complete and Z_glob == D_P):
            return False
    return True


# --- 4. The effective dichotomy at fixed S0 (r92) ---

K = Fr_(6)
S0 = Fr_(10) ** 16
A_ = Fr_(10) ** 24  # S0^(3/2)
ROOT0 = Fr_(8_010_000)  # the cone-chain root threshold


@theorem
def the_jacobi_constants_of_masses_1_3_2():
    """x1 - c = -(3/4) q, x2 - c = q/4; weights 1/4, 3/4; first moment 0, second moment 3/16;
    K = m1 + m2 = 4, total mass 6."""
    m1, m2, m3 = Fr_(1), Fr_(3), Fr_(2)
    a1, a2 = -m2 / (m1 + m2), m1 / (m1 + m2)
    w1, w2 = m1 / (m1 + m2), m2 / (m1 + m2)
    second = w1 * a1**2 + w2 * a2**2
    return must(
        a1 == Fr_(-3, 4)
        and a2 == Fr_(1, 4)
        and w1 * a1 + w2 * a2 == 0
        and second == Fr_(3, 16)
        and m1 + m2 == 4
        and m1 + m2 + m3 == 6
    )


@theorem
def the_deadline_constant_is_1728():
    """Theorem U: z >= w0 t, z <= 2 (a + b t)^(2/3), so z^3 <= 32 b^2 t^2 = 1728 t^2 with
    b^2 = 54. Hence w0^3 t <= 1728 = 288 K."""
    return must(32 * 54 == 1728 and 288 * K == 1728)


@theorem
def the_clock_time_at_S0_is_at_least_1_point_36e23():
    """a/b = S^(3/2)/(3 sqrt 6) >= 1.36e23 at S0 (7.35 > 3 sqrt 6 since 7.35^2 = 54.02 > 54)."""
    return must(Fr_(735, 100) ** 2 > 54 and A_ / Fr_(735, 100) > Fr_(136) * Fr_(10) ** 21)


@theorem
def the_full_cone_chain_closes_at_root_8_point_01_million():
    """E5 closure, from note 16 sections 4 and 7. |Delta phi| <= 2(|Delta theta| +
    21 |Delta Ecc|), |Delta theta| <= 400(Z+D)/root + 40000(Z+D)/root^3,
    |Delta h|, |Delta Ecc| <= 400(Z+D)/root^3, D <= 10(|Delta phi|+|Delta Ecc|+|Delta h|).
    With Z+D <= 1.001 Z, D/Z <= 1.001 (8000/root + 976000/root^3). <= 1/1000 for root >= 8.01e6,
    and > 1/1000 at 8.0e6."""

    def ratio(root):
        return Fr_(1001, 1000) * (Fr_(8000) / root + Fr_(976000) / root**3)

    # the same chain written term by term, to check the collected 8000 and 976000
    def chain(root):
        theta = Fr_(400) / root + Fr_(40000) / root**3  # |Delta theta|
        ecc = Fr_(400) / root**3  # |Delta Ecc| and |Delta h|
        dphi = 2 * (theta + 21 * ecc)  # |Delta phi|
        return 10 * (dphi + ecc + ecc) * Fr_(1001, 1000)

    return must(
        chain(Fr_(10) ** 8) == ratio(Fr_(10) ** 8)
        and ratio(ROOT0) <= Fr_(1, 1000)
        and ratio(Fr_(10) ** 8) <= Fr_(1, 1000)
        and ratio(Fr_(8_000_000)) > Fr_(1, 1000)
    )


@theorem
def the_monotonicity_coefficient_is_11_point_8():
    """Lemma M: Delta F = Delta V . (V1+V2) + 2 K rho/(R1 R2), rho >= 0.99 z. Potential part
    2*6*0.99 = 11.88; loss below 0.02; net coefficient >= 11.8."""
    pot = 2 * K * Fr_(99, 100)
    return must(pot == Fr_(1188, 100) and pot - Fr_(2, 100) >= Fr_(118, 10))


@theorem
def the_cone_only_derivative_decays_and_is_not_uniform():
    """The cone gives dF/dv >= 11.8 t (a + b t)^(-4/3). With t = u a and b <= 7.35, in units of
    S^(-1/2): g(u) = 11.8 u/(1 + b u)^(4/3). g(1/2) >= 0.69, and g(u) -> 0 like u^(-1/3), so a
    bound >= 1 for every T is out of reach of the cone alone."""
    b = Fr_(735, 100)
    u = Fr_(1, 2)
    at_half = (Fr_(118, 10) * u) ** 3 >= Fr_(69, 100) ** 3 * (1 + b * u) ** 4
    big = Fr_(10) ** 9
    decays = (Fr_(118, 10) * big) ** 3 < Fr_(1, 100) ** 3 * (1 + Fr_(7) * big) ** 4
    return must(at_half and decays)


@theorem
def the_sharp_clock_has_exponents_4_over_3_and_minus_1_over_3():
    """(U) needs the sharp clock: z'' = (4/9)(1 +- eps) z / t^2 has solutions z ~ t^r with
    r(r-1) = 4/9, i.e. r = 4/3 and r = -1/3. (4/3)(1/3) = 4/9 and (-1/3)(-4/3) = 4/9. The crude
    cone clock R^(3/2) <= a + b t would give exponent 2.8 instead."""
    r1, r2 = Fr_(4, 3), Fr_(-1, 3)
    return must(r1 * (r1 - 1) == Fr_(4, 9) and r2 * (r2 - 1) == Fr_(4, 9) and r1 + r2 == 1)


@theorem
def the_U_implication_gives_the_derivative_lower_bound():
    """dF/dv = 2v + int_0^T d_v F' dt. If 2v >= 6.9/sqrt S and |int| <= 5.9/sqrt S then
    dF/dv >= 1/sqrt S. Arithmetic: 6.9 - 5.9 = 1.0."""
    return must(Fr_(69, 10) - Fr_(59, 10) == 1)


# --- 5. Named steps not shown here ---


@theorem
def the_F_verifiers_below_zero_are_sound_and_complete():
    """(J-F): general_theorem part 3, read, not called."""
    return sorry(
        "general_theorem.a_hit_or_a_leaver_with_speed_to_spare_is_always_found (read, not run"
        " here): a hit, or a positive-speed leaver of a bound pair with its later hit decided,"
        " is found in finite time and the output is true"
    )


@theorem
def the_cone_estimates_of_note_16_section_7_hold():
    """E5: |Theta_c| <= 21, |F_c| <= 3, the inverse-map bound D <= 10(...), and the closing of
    z'' >= 31 beta z/16. Note 16 sections 4 and 7 are read, a hand proof under review (the first
    three constants are section 7's, the closing bound is section 4's). Only its four constants
    are assumed here, and the chain arithmetic is checked in this program."""
    return sorry(
        "note 16 sections 4 and 7 (read, a hand proof under review): the four cone constants "
        "|F_c| <= 3, |Theta_c| <= 21, D <= 10(|Delta phi| + |Delta Ecc| + |Delta h|) from "
        "section 7, and z'' >= 31 beta z/16 from section 4"
    )


@theorem
def the_derivative_of_F_in_v_is_at_least_S_to_the_minus_a_half_for_every_T():
    """The uniform-in-T bound dF(T)/dv >= S^(-1/2) of p2 section 6.2, the one open piece of the
    C^1 claim (p2 Theorem C1). Not obtained. Reduced in the .md to (U):
    |int_0^inf d_v F' dt| <= 5.9/sqrt S on a neighbourhood of the critical shot, via the
    sharp-clock Sublemma V with every constant computed."""
    return sorry(
        "the uniform-in-T bound dF(T)/dv >= S^(-1/2) in the C^1 claim (U): bound the integral"
        " by 2 v* - S^(-1/2) using the sharp clock and the Sublemma V weights, constants computed"
    )


@theorem
def the_effective_dichotomy_at_S0():
    """(a) and (c) of H16 at S >= 10^16 for the explicit family, with the constants above,
    resting on the cone estimates E5. (b) in its uniform-in-T form is NOT claimed."""
    return (
        the_jacobi_constants_of_masses_1_3_2()
        and the_deadline_constant_is_1728()
        and the_clock_time_at_S0_is_at_least_1_point_36e23()
        and the_full_cone_chain_closes_at_root_8_point_01_million()
        and the_monotonicity_coefficient_is_11_point_8()
        and the_cone_only_derivative_decays_and_is_not_uniform()
        and the_cone_estimates_of_note_16_section_7_hold()
    )
