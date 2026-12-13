"""h4-k9-uc-all-return-alternatives: the exact interface for a U_c launch, and the
obstruction to certifying its bounded branch.

Companion to h4-k9-uc-all-return-alternatives.md. The markdown carries the proof and the
exact status; this program checks the scalar algebra and the finite models it uses.

Part 1  the five-way fate partition of a U_c launch: hit / bounded / positive-speed
        escape / parabolic / oscillatory. Exhaustive, pairwise disjoint. The sub-alternative
        S1 or S2 (bounded or positive-speed escape) omits the parabolic and oscillatory
        classes.
Part 2  the exact interface. "No hit in the window implies S1 or S2" is a conjunction of
        THREE open exclusions: (LateHit) no launch clears the window and then hits,
        (PB) no parabolic NOHIT U_c launch, (KM-iv) no oscillatory NOHIT U_c launch.
        This part checks the set algebra and the mutual independence of the three. The
        three are the residual: the prior pass reduced the interface to them and stopped.
Part 3  the state bounds that turn the recurrent branch into recurrence to a fixed compact
        set: a bounded outer radius bounds the inner pair, and the energy floor bounds every
        speed. These are what a bounded orbit needs to lie in a compact set.
Part 4  the exact parabolic Kepler orbit: B = 0, R -> infinity, R' -> 0. So positive-speed
        escape is strictly narrower than escape.
Part 5  the use principle: a rule that halts after finitely many rational queries gives one
        verdict on an open cell. A finite model shows a cell-constant rule can decide esc+
        (the escape leaf's trapping cell) but no cell-constant rule is both sound and complete
        for boundedness when a cell holds two fates.
Part 6  NEW, and the point of this pass: the bounded branch (S1) is not certifiable by any
        finite-horizon rule, unconditionally, unless a widely open conjecture (Herman's
        question, quoted in c2-m1-c1) is answered negatively. A sound-and-accepting S1 rule
        gives an open cell of bounded NOHIT launches (Part 5); the flow sweep of that cell,
        since the launch section is transverse, is an open set of the energy level all of
        whose points have bounded NOHIT orbits; Baire plus Liouville plus Poincare recurrence
        then give the non-wandering set a nonempty interior in the level, i.e. a negative
        answer to Herman's question. So the only branch a finite test can certify is the
        escape branch (S2, on the escape leaf's trapping set, given its hypothesis H). This
        is the impossibility the lemma asserts, made unconditional for S1 and located exactly
        in a known open problem -- a route methodologically independent of the three exclusions
        of Part 2.
Part 7  named steps that are not shown.

Joins made by reading (no program checks them):
 1. Units and symbols, read through r2-g6b-low-spin-plunge-Uc.md and
    r3-k9-uc-uc-near-exact-test-and-statement.md: G(m1+m2) = 1, K = 1 + gamma,
    E = eps + rho B - Psi, P = S T / K, and U_c = {Y.V = 0, phi'(0) < 0,
    P <= C0 (ln S)^(2/3)/K, E <= -1/4, all gaps > 1}. Not re-derived.
 2. NOHIT means no pair distance reaches one at any time; the hit size is one. U_c is
    the data class; U_c^N is its NOHIT part. A hit removes a launch from the fate
    analysis, so the first branch of the partition is HIT.
 3. S1 and S2 are the near-exact leaf's names: S1 = compact (bounded) motion, S2 =
    positive-speed escape. Both are NOHIT fates.
 4. The escape leaf's Lemma A (trapping) and Lemma B (openness): the trapping set is open,
    lies inside positive-speed escape, and is checkable in finite time. Read, not re-proved.
 5. c2-m1-c1-certifying-set-with-interior-is-nonwandering.md (read): its Lemma (a compact
    forward-invariant set with interior in an energy level makes every point of the
    interior non-wandering, by Liouville + Poincare recurrence) and Corollaries 3.2 and 5.1
    (a sound open verifier that accepts a start forces the non-wandering set to have
    interior in the level, a negative answer to Herman's question 7.3). Used in Part 6.
 6. GMPS, arXiv:2207.14351 (Guardia, Martin, Paradela, Seara). Theorems 1.1 (Chazy's list),
    1.3 (OS) and 1.4 (the horseshoe) were read from the ar5iv full text in the prior pass.
    The regime is masses m0 != m1, negative energy of order one, large total angular
    momentum Theta >> 1. That is outside the low spin of U_c, so nothing here constructs
    an oscillatory motion in U_c. The GMPS horseshoe mixes fates in every cell meeting X
    (read through c2-m1-a4); outside U_c.
 7. Textbook, not read: global existence of the three-body flow off collision (Painleve);
    the omega-limit set is closed and invariant; the intermediate value theorem; the
    Archimedean property; continuous dependence of a collision-free orbit on its start;
    Liouville's theorem for the three-body flow; Baire's theorem; the flow box theorem.
A float run is evidence, not proof. No float is used here.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. The fates, and the exact content of "S1 or S2".
# A launch under NOHIT has three scalar predicates: bounded (sup R < infinity),
# escapes (R -> infinity), and positive speed (liminf R' > 0). Excluded middle on
# "R -> infinity" and then on "liminf R' > 0" splits every case.
# ---------------------------------------------------------------------------


@theorem
def the_four_nohit_fates_are_exhaustive_and_pairwise_disjoint():
    """Classify a NOHIT launch by (bounded?, R -> infinity?, liminf R' > 0?):
    bounded = sup R < infinity; esc+ = escapes and liminf R' > 0; parabolic = escapes
    and not positive speed; oscillatory = does not escape, so liminf R < infinity, and
    is unbounded. Bounded and escaping exclude each other. Every consistent triple lands
    in exactly one class, and all four classes occur."""

    def classify(bounded, to_inf, positive_speed):
        if bounded:
            return "bounded"  # requires not to_inf
        if to_inf:
            return "esc+" if positive_speed else "parabolic"
        return "oscillatory"  # liminf R < infinity and sup R = infinity

    triples = [(b, e, p) for b in (True, False) for e in (True, False) for p in (True, False)]
    cases = [t for t in triples if not (t[0] and t[1])]
    images = {classify(*c) for c in cases}
    fibers = {name: [c for c in cases if classify(*c) == name] for name in images}
    return (
        images == {"bounded", "esc+", "parabolic", "oscillatory"}
        and all(len(f) > 0 for f in fibers.values())
        and sum(len(f) for f in fibers.values()) == len(cases)
    )


@theorem
def the_five_fates_are_exhaustive_and_pairwise_disjoint():
    """Add the hit branch. A launch either hits (some pair distance <= 1) or is NOHIT,
    and a NOHIT launch is bounded, esc+, parabolic or oscillatory. So the corrected
    alternative is hit / bounded / positive-speed escape / parabolic / oscillatory,
    exhaustive and disjoint."""
    worlds = {"hit", "bounded", "esc+", "parabolic", "oscillatory"}
    hit = {"hit"}
    nohit = {"bounded", "esc+", "parabolic", "oscillatory"}
    return (
        hit | nohit == worlds
        and hit & nohit == set()
        and the_four_nohit_fates_are_exhaustive_and_pairwise_disjoint()
    )


@theorem
def s1_or_s2_is_a_proper_sub_alternative():
    """S1 = bounded, S2 = positive-speed escape. The parabolic and the oscillatory
    classes are in neither, so S1 or S2 does not cover the four NOHIT fates."""
    s1, s2 = {"bounded"}, {"esc+"}
    fates = {"bounded", "esc+", "parabolic", "oscillatory"}
    return (
        (s1 | s2) != fates
        and (s1 | s2) == fates - {"parabolic", "oscillatory"}
        and (fates - (s1 | s2)) == {"parabolic", "oscillatory"}
    )


@theorem
def the_lemmas_proposed_alternative_is_not_exhaustive_as_a_scheme():
    """The lemma proposes hit / certified positive-speed escape / membership in a compact
    non-wandering set. Over the space of scalar fates, a parabolic escape is neither hit,
    nor positive speed, nor bounded; an oscillatory orbit lies in no compact set. So as a
    CLASSIFICATION SCHEME the three branches miss the parabolic and the oscillatory
    classes. This refutes the scheme, not its non-emptiness on U_c: whether the parabolic
    and oscillatory classes are nonempty among U_c launches is exactly (PB) and (KM-iv),
    which are open (Part 2). The prior pass read this model as a refutation of the lemma's
    first sentence; it is only a refutation of the scheme."""
    fates = {"hit", "bounded", "esc+", "parabolic", "oscillatory"}
    hit = {"hit"}
    certified = {"esc+"}  # the trapping set, inside esc+
    compact_membership = {"bounded"}  # the orbit lies in a compact set
    covered = hit | certified | compact_membership
    return covered != fates and fates - covered == {"parabolic", "oscillatory"}


# ---------------------------------------------------------------------------
# Part 2. The exact interface.
# A U_c launch is one of six kinds: NOHIT-bounded, NOHIT-esc+, NOHIT-parabolic,
# NOHIT-oscillatory, hit-in-window, hit-after-window. "Clears the window" is
# "not hit-in-window". "Fate is S1 or S2" is "NOHIT-bounded or NOHIT-esc+".
# The interface P = (every launch that clears the window has fate S1 or S2).
# (LateHit) = no launch clears the window and then hits = no hit-after-window.
# (PB) = no NOHIT-parabolic. (KM-iv) = no NOHIT-oscillatory.
# ---------------------------------------------------------------------------

_KINDS = (
    "nohit_bounded",
    "nohit_escplus",
    "nohit_parabolic",
    "nohit_oscillatory",
    "hit_in_window",
    "hit_after_window",
)


def _clears(kind):
    return kind != "hit_in_window"


def _fate_is_s1_or_s2(kind):
    return kind in ("nohit_bounded", "nohit_escplus")


@theorem
def the_interface_is_the_three_open_exclusions():
    """Model. Over every sub-family of the six kinds, the interface
    P = (for all x: clears(x) -> fate(x) in S1 or S2)
    equals the conjunction (LateHit) and (PB) and (KM-iv). The equivalence is exact set
    logic over the six kinds; nothing dynamical enters. All three conjuncts are open
    statements about U_c."""
    import itertools

    families = [set(c) for r in range(len(_KINDS) + 1) for c in itertools.combinations(_KINDS, r)]

    def interface(fam):
        return all(_fate_is_s1_or_s2(k) for k in fam if _clears(k))

    def late_hit(fam):
        return "hit_after_window" not in fam

    def no_parabolic(fam):
        return "nohit_parabolic" not in fam

    def no_oscillatory(fam):
        return "nohit_oscillatory" not in fam

    return all(
        interface(f) == (late_hit(f) and no_parabolic(f) and no_oscillatory(f)) for f in families
    )


@theorem
def each_of_the_three_exclusions_is_necessary():
    """Independence. Each conjunct fails while the other two hold, so none is implied by
    the others. (LateHit) fails alone on {hit_after_window}; (PB) fails alone on
    {nohit_parabolic}; (KM-iv) fails alone on {nohit_oscillatory}. In each of the three
    families the interface P is false, so each conjunct is genuinely needed."""

    def interface(fam):
        return all(_fate_is_s1_or_s2(k) for k in fam if _clears(k))

    only_late = {"hit_after_window"}
    only_parabolic = {"nohit_parabolic"}
    only_oscillatory = {"nohit_oscillatory"}
    return (
        not interface(only_late)
        and "nohit_parabolic" not in only_late
        and "nohit_oscillatory" not in only_late
        and not interface(only_parabolic)
        and "hit_after_window" not in only_parabolic
        and "nohit_oscillatory" not in only_parabolic
        and not interface(only_oscillatory)
        and "hit_after_window" not in only_oscillatory
        and "nohit_parabolic" not in only_oscillatory
    )


@theorem
def a_late_hitter_refutes_the_interface_directly():
    """A launch that clears the window and hits later is, by the partition, of fate hit,
    not S1 or S2. So it is a counterexample to "every launch that clears the window is
    S1 or S2" with no dynamics needed beyond the partition convention."""
    kind = "hit_after_window"
    return _clears(kind) and not _fate_is_s1_or_s2(kind)


@theorem
def the_certified_escape_branch_is_strictly_narrower_than_escape():
    """Model of the escape side. The escape class contains hyperbolic escapes with an
    inner periapsis margin, hyperbolic escapes whose inner periapsis grazes the hit
    threshold from above (just above one, so NOHIT, but with no margin), and the
    parabolic escapes. Positive-speed escape is the first two; the escape leaf's trapping
    set catches only the first. So 'certified positive-speed escape' is strictly narrower
    than 'escape', and even than positive-speed escape (the second and third rows need an
    existence proof not given here)."""
    escape = {"hyperbolic with margin", "hyperbolic grazing", "parabolic"}
    positive_speed = {"hyperbolic with margin", "hyperbolic grazing"}
    certified = {"hyperbolic with margin"}
    return (
        certified != positive_speed
        and certified == positive_speed - {"hyperbolic grazing"}
        and positive_speed != escape
        and positive_speed == escape - {"parabolic"}
    )


@theorem
def the_window_output_decides_hit_and_is_silent_on_clear():
    """The window reads out HIT (a hit certified inside [0, N]) or CLEAR. HIT decides the
    branch: a hit is an existence-in-finite-time event, so once certified it is an all-time
    fact and the launch is of fate hit, not S1 or S2. CLEAR is silent: {nohit_bounded} and
    {nohit_oscillatory} both read CLEAR but have opposite fates, so no rule that decides the
    fate from the window output alone can be sound and complete. This is what is right in
    the lemma's 'a finite horizon decides nothing' (CLEAR decides nothing about the fate)
    and what is wrong in it (HIT is decided)."""

    def window_output(ctx):
        return "HIT" if "hit_in_window" in ctx else "CLEAR"

    def fate_is_s1_or_s2(ctx):
        return all(_fate_is_s1_or_s2(k) for k in ctx)

    hit_fam = {"hit_in_window"}
    b_fam = {"nohit_bounded"}
    o_fam = {"nohit_oscillatory"}
    return (
        window_output(hit_fam) == "HIT"
        and not fate_is_s1_or_s2(hit_fam)
        and window_output(b_fam) == "CLEAR"
        and window_output(o_fam) == "CLEAR"
        and fate_is_s1_or_s2(b_fam) != fate_is_s1_or_s2(o_fam)
    )


# ---------------------------------------------------------------------------
# Part 3. The state bounds behind the compact recurrence.
# NOHIT gives every pair distance > 1, so the potential U is above -U0, with
# U0 = m1 m2 + m1 m3 + m2 m3.
# ---------------------------------------------------------------------------


@theorem
def the_bounded_radius_floor_forces_a_negative_kinetic_energy():
    """Write q for the tidal lower bound, U >= -q. With E <= -1/4, T = E - U >= 0 and
    q < 1/4 one gets T <= E + q < 0, a contradiction. So q >= 1/4 whenever the state
    exists and R is bounded."""
    E, U, T, q = (unknown(n) for n in ("E", "U", "T", "q"))
    with given(
        exact("-1/4") >= E,
        -q <= U,
        T == E - U,
        T >= 0,
        example=[exact("-1/4") == E, exact("-1/4") == U, T == 0, q == exact("1/4")],
    ):
        return show(q >= exact("1/4"))


@theorem
def the_inner_pair_stays_under_four_times_the_tidal_constant():
    """q = C/r with q >= 1/4, C > 0, r > 0 gives r <= 4 C. Here C is the constant in
    U >= -C/r (C = m1 m2 + 2 M12 (m1 m3/m2 + m2 m3/m1) for r >= r0), so a bounded outer
    radius bounds the inner distance away from infinity."""
    C, r, q = (unknown(n) for n in ("C", "r", "q"))
    with given(C > 0, r > 0, q * r == C, q >= exact("1/4"), example=[C == 4, r == 2, q == 2]):
        return show(r <= 4 * C)


@theorem
def the_energy_floor_bounds_every_speed():
    """T = sum_i m_i |v_i|^2 / 2 and m |v|^2 / 2 <= T. With NOHIT, U >= -U0 and
    E <= -1/4, so T = E - U <= U0 - 1/4. Hence |v|^2 <= 2 (U0 - 1/4) / m."""
    E, U, U0, m, v2, T = (unknown(n) for n in ("E", "U", "U0", "m", "v2", "T"))
    with given(
        exact("-1/4") >= E,
        U0 > 0,
        U >= -U0,
        T == E - U,
        m > 0,
        m * v2 / 2 <= T,
        example=[exact("-1/2") == E, U == -1, U0 == 4, m == 1, v2 == 1, exact("1/2") == T],
    ):
        return show(v2 <= 2 * (U0 - exact("1/4")) / m)


@theorem
def a_full_disintegration_needs_nonnegative_energy():
    """T = E - U with T >= 0 gives U <= E. If every pair distance grows without bound
    then U -> 0 from below, so E >= 0. Hence at E <= -1/4 the inner pair cannot be
    unbound together with the third body."""
    E, U, T = (unknown(n) for n in ("E", "U", "T"))
    with given(
        T == E - U, T >= 0, example=[exact("-1/4") == E, exact("-1/2") == U, exact("1/4") == T]
    ):
        return show(U <= E)


# ---------------------------------------------------------------------------
# Part 4. The exact parabolic Kepler orbit. Parameter v = tan(nu/2)^2 >= 0:
#     R = r_p (1 + v),   h^2 = 2 K r_p,   R'^2 = 2 K v / (r_p (1 + v)^2).
# Then the radial identity holds with B = 0, and R' -> 0 while R -> infinity.
# ---------------------------------------------------------------------------


@theorem
def the_parabolic_kepler_orbit_has_zero_binding_and_obeys_the_radial_identity():
    """With R = r_p (1 + v), h^2 = 2 K r_p and R'^2 = 2 K v / (r_p (1 + v)^2), the two
    exact statements are R'^2 = 2K/R - h^2/R^2 and B = R'^2/2 + h^2/(2R^2) - K/R = 0.
    So this Kepler orbit escapes with outer binding identically zero."""
    K, rp, v, R, Rp2, h2 = (unknown(n) for n in ("K", "rp", "v", "R", "R'^2", "h^2"))
    with given(
        K > 0,
        rp > 0,
        v >= 0,
        1 + v > 0,
        R > 0,
        rp * (1 + v) == R,
        h2 == 2 * K * rp,
        Rp2 * rp * (1 + v) ** 2 == 2 * K * v,
        example=[K == 1, rp == 1, v == 1, R == 2, Rp2 == exact("1/2"), h2 == 2],
    ):
        return all([show(Rp2 == 2 * K / R - h2 / R**2), show(Rp2 * R**2 + h2 - 2 * K * R == 0)])


@theorem
def the_parabolic_kepler_orbit_has_radial_speed_below_every_bound():
    """R'^2 = 2 K v / (r_p (1 + v)^2) <= 2 K / (r_p (1 + v)) <= 2 K / (r_p v). For every
    v_speed > 0, taking v >= 2 K / (r_p v_speed^2) gives R' < v_speed. Yet R tends to
    infinity. So R -> infinity does not imply liminf R' > 0."""
    K, rp, v, speed, Rp2 = (unknown(n) for n in ("K", "rp", "v", "speed", "R'^2"))
    with given(
        K > 0,
        rp > 0,
        v > 0,
        1 + v > 0,
        speed > 0,
        Rp2 * rp * (1 + v) ** 2 == 2 * K * v,
        v * rp * speed**2 >= 2 * K,
        example=[K == 1, rp == 1, v == 100, speed == exact("1/4"), Rp2 == exact("200/10201")],
    ):
        return all(
            [
                show(Rp2 <= 2 * K / (rp * (1 + v))),
                show(2 * K / (rp * (1 + v)) <= 2 * K / (rp * v)),
                show(Rp2 < speed**2),
            ]
        )


# ---------------------------------------------------------------------------
# Part 5. The use principle, and the finite model of a defeated rule.
# A name of a real x is rationals q_1, q_2, ... with |q_i - x| < 2^-i. A rule halts
# after reading q_1..q_n. Every y within the least query slack of x begins the same
# name, so the rule gives one verdict on a neighbourhood.
# ---------------------------------------------------------------------------


@theorem
def one_query_leaves_room_around_the_input():
    """Query i says lo < x < hi, with lo = q_i - 2^-i and hi = q_i + 2^-i. Any d > 0
    with d <= x - lo and d <= hi - x works: every y with |y - x| < d passes the query.
    Take d as the least slack over the finitely many queries read."""
    x, y, lo, hi, d = (unknown(n) for n in ("x", "y", "lo", "hi", "d"))
    with given(
        lo < x,
        x < hi,
        d > 0,
        d <= x - lo,
        d <= hi - x,
        y > x - d,
        y < x + d,
        example=[x == 1, lo == exact("3/4"), hi == exact("5/4"), d == exact("1/4"), y == 1],
    ):
        return all([show(lo < y), show(y < hi)])


@theorem
def a_concrete_run_is_constant_on_a_neighbourhood():
    """Concrete check. x = 1/3 is read through the queries q_i = round(x 2^(i+1)) /
    2^(i+1) with error 2^-i for i = 1..6. Every rational y within the least slack of x
    passes all six queries, so the same verdict is forced on a neighbourhood."""
    x = Q(1, 3)
    qs = [(Q(round(x * 2 ** (i + 1)), 2 ** (i + 1)), Q(1, 2**i)) for i in range(1, 7)]
    if not all(abs(q - x) < e for q, e in qs):
        return False
    delta = min(e - abs(q - x) for q, e in qs)
    grid = [x + delta * Q(t, 100) for t in range(-99, 100)]
    return delta > 0 and all(abs(q - y) < e for y in grid for q, e in qs)


@theorem
def a_cell_constant_rule_decides_esc_plus_but_not_boundedness():
    """Finite model. Cells: 0 = {bounded}, 1 = {bounded, oscillatory}, 2 = {oscillatory},
    3 = {esc+} (the escape leaf's trapping set, an open cell of one fate). A cell-constant
    rule is one verdict per cell. For boundedness no rule is sound and complete: accepting
    cell 1 is unsound, rejecting it leaves the bounded launch of cell 1 undecided. For
    esc+ the rule that accepts cell 3 alone is sound and complete. So a finite open
    certificate can settle an all-time fate, and cannot settle boundedness when a cell is
    mixed."""
    cells = [{"b"}, {"b", "o"}, {"o"}, {"e"}]
    rules = [
        (a, b, c, d)
        for a in (False, True)
        for b in (False, True)
        for c in (False, True)
        for d in (False, True)
    ]

    def sound(rule, fate):
        return all(
            (not accepted) or (cell <= {fate}) for accepted, cell in zip(rule, cells, strict=False)
        )

    def complete(rule, fate):
        return all(accepted for accepted, cell in zip(rule, cells, strict=False) if fate in cell)

    bounded_good = [r for r in rules if sound(r, "b") and complete(r, "b")]
    esc_good = [r for r in rules if sound(r, "e") and complete(r, "e")]
    return bounded_good == [] and esc_good == [(False, False, False, True)]


# ---------------------------------------------------------------------------
# Part 6. The obstruction: a sound-and-accepting S1 rule forces the non-wandering
# set to have interior in the energy level (Herman's question answered negatively).
# Step 1 (Part 5, Theorem E of the markdown): sound-and-accepting S1 <=> a nonempty
# open cell of bounded NOHIT launches. Step 2 (c2-m1-c1): such a cell gives Omega an
# interior. Step 3: a nonempty interior is not nowhere dense. The first is checked by a
# finite model, the implication of step 2 is the named sorry, the third is folded in.
# ---------------------------------------------------------------------------


@theorem
def a_sound_accepting_S1_rule_is_exactly_a_nonempty_open_bounded_cell():
    """Finite model. A rule reads finitely many rationals, so (Part 5) its verdict is
    constant on the open cell about any accepted point. Sound for S1 means accepted
    implies the point's orbit is NOHIT and bounded. So a sound-and-accepting rule for S1
    EXISTS iff some nonempty cell of bounded NOHIT launches EXISTS: forward, the accepted
    cell is such a set; backward, the rule that accepts exactly one such cell is sound and
    accepting. Cells are modelled as subsets of {bounded, oscillatory, esc+, parabolic},
    the verdict constant on each; acceptance of an empty cell is no acceptance."""
    cells = [{"b"}, {"b", "o"}, {"o"}, {"e"}, {"p"}]
    rules = [
        (a, b, c, d, e)
        for a in (False, True)
        for b in (False, True)
        for c in (False, True)
        for d in (False, True)
        for e in (False, True)
    ]
    open_bounded = [c for c in cells if c and c <= {"b"}]
    sound_accepting = [
        r
        for r in rules
        if any(r) and all((not acc) or (cell <= {"b"}) for acc, cell in zip(r, cells, strict=False))
    ]
    return (open_bounded != []) == (sound_accepting != [])


@theorem
def an_open_bounded_cell_gives_the_nonwandering_set_an_interior():
    """NOT shown by this program; the analysis of c2-m1-c1, read. Let U be a nonempty open
    set of launches in the section Sigma = {Y.V = 0, d/dt(Y.V) < 0} at a fixed energy
    E0 <= -1/4, every launch of U NOHIT and bounded. The section is transverse to the flow
    (d/dt(Y.V) < 0), so the map (x, t) -> phi_t(x) sweeps U to a nonempty open set V of the
    energy level H^-1(E0), and every point of V has a bounded NOHIT forward orbit (the tail
    of a launch orbit). V is the union over n of the closed sets F_n = {z in V : for all
    t >= 0, diam(phi_t(z)) <= n and gap(phi_t(z)) >= 1/n}; V is a complete metric space (V
    open in a manifold), so by Baire some F_n has nonempty interior W. W lies in the set
    R_{n,1/n} of points whose whole forward orbit stays in the compact set {diam <= n,
    gap >= 1/n}; R_{n,1/n} is closed, compact and forward invariant, so c2-m1-c1 (Liouville
    + Poincare recurrence) makes every point of int R_{n,1/n} non-wandering. Hence the
    non-wandering set has nonempty interior in the level: a negative answer to Herman's
    question (c2-m1-c1, section 6)."""
    return sorry(
        "an open set of bounded NOHIT launches gives Omega an interior in the level "
        "(c2-m1-c1: flow box + Baire + Liouville + Poincare)"
    )


@theorem
def a_nonempty_interior_is_not_nowhere_dense():
    """Logic. For a closed set, nowhere dense is the same as empty interior. The
    non-wandering set of a flow is closed. So if it has a nonempty interior it is not
    nowhere dense. The model carries the two states (has interior, does not) and the
    closed-set identity nowhere_dense == not has_interior."""
    ok = True
    for has_interior in (True, False):
        closed = True
        nowhere_dense = (not has_interior) if closed else False
        if nowhere_dense != (not has_interior):
            ok = False
        if has_interior and nowhere_dense:
            ok = False
    return ok


@theorem
def a_finite_horizon_S1_certificate_resolves_herman():
    """The chain. Suppose a finite-horizon rule certifies S1 on some U_c launch: it halts
    with verdict S1 and accepts only launches whose orbit is NOHIT and bounded. Then (Part 5)
    a nonempty open cell of bounded NOHIT launches exists; then (previous theorem) the
    non-wandering set has nonempty interior in the energy level; then (last theorem) it is
    not nowhere dense, a negative answer to Herman's question 7.3. So no finite-horizon rule
    can certify S1 on a U_c launch unless Herman's question is answered negatively. The
    window test is such a rule, so the window can never soundly output S1 either. The only
    branch a finite test can certify is the escape branch S2, on the escape leaf's trapping
    set (given its hypothesis H)."""
    return (
        a_sound_accepting_S1_rule_is_exactly_a_nonempty_open_bounded_cell()
        and an_open_bounded_cell_gives_the_nonwandering_set_an_interior()
        and a_nonempty_interior_is_not_nowhere_dense()
        and a_cell_constant_rule_decides_esc_plus_but_not_boundedness()
    )


@theorem
def the_bounded_branch_of_U_c_is_either_open_or_empty():
    """The dichotomy the obstruction leaves. On U_c either (alpha) a nonempty open set of
    launches at some energy E0 <= -1/4 is NOHIT and bounded, in which case the non-wandering
    set has an interior in that level and Herman's question is answered negatively; or
    (beta) no nonempty open set of U_c launches is NOHIT and bounded, in which case no
    finite-horizon rule certifies S1 anywhere on U_c, and the S1 branch of the interface is
    reachable only by an infinite-horizon (invariant-set) argument. Under (beta) the
    interface P, if it holds, does so without any certified bounded launch, and its content
    is the escape branch S2 plus the three exclusions of Part 2."""

    def alpha(open_bounded):  # a nonempty open bounded cell exists
        return open_bounded

    def no_certified_S1(open_bounded):
        return not open_bounded

    return all(
        (alpha(ob) or no_certified_S1(ob)) and (alpha(ob) != no_certified_S1(ob))
        for ob in (True, False)
    )


# ---------------------------------------------------------------------------
# Part 7. Named steps that are not shown.
# ---------------------------------------------------------------------------


@theorem
def no_late_hit_clearing_launch_in_U_c():
    """NOT shown. No launch of U_c clears the window [0, N] and then hits at some later
    time. Equivalently, CLEAR(N) implies NOHIT-forever on U_c. This is (LateHit). It is an
    all-time statement, of the same species as KM: a launch CLEAR on [0, N] can hit at the
    next pericentre. The window N covers the first outer period, so a hit in the first
    period is inside the window; a hit in a later period is not excluded."""
    return sorry("(LateHit) on U_c: no launch clears the window and hits later; open")


@theorem
def no_oscillatory_unbounded_return_launch_in_U_c():
    """NOT shown. No NOHIT launch of U_c with E <= -1/4 has liminf R < infinity together
    with sup R = infinity. This is branch (iv) of KM in
    r3-k9-uc-uc-near-exact-test-and-statement.md, named there and not solved. It is the
    U_c-specific non-emptiness of the oscillatory class."""
    return sorry("KM(iv) on U_c: no NOHIT U_c launch is unbounded and recurrent")


@theorem
def no_parabolic_escape_launch_in_U_c():
    """NOT shown. No NOHIT launch of U_c with E <= -1/4 escapes with liminf R' <= 0.
    A parabolic escape is codimension one: it needs the outer binding to vanish at the
    first return. The kick lemma would give one by the intermediate value theorem in the
    inner phase if its remainder were proved, but it is not."""
    return sorry("PB on U_c: no parabolic escape launch, open")


@theorem
def chazy_parabolic_escape_motion_exists_in_the_planar_problem():
    """Read, not shown. Chazy's list (GMPS Theorem 1.1) contains the parabolic class P (all
    distances to infinity, all speeds to zero) and the parabolic-elliptic class PE_k (one
    pair bounded). This is a classification, not an existence statement, so it does not by
    itself give a parabolic escape; a parabolic escape is classical but is not in U_c: GMPS
    is the large-angular-momentum regime and U_c is low spin."""
    return sorry("Chazy PE read from GMPS Thm 1.1; outside U_c")


@theorem
def sitnikov_alekseev_oscillatory_motion_exists():
    """Read, not shown. GMPS Theorem 1.3: for masses m0 != m1 the planar three-body problem
    has X^- cap Y^+ nonempty with X, Y in {OS, B, PE_3, HE_3}; the OS class has limsup of
    the maximum distance infinite and liminf finite. The regime is negative energy of order
    one and total angular momentum Theta >> 1. That is outside the low spin of U_c, and
    nothing here constructs one in U_c."""
    return sorry("Sitnikov-Alekseev OS read from GMPS Thm 1.3; regime Theta >> 1, outside U_c")


@theorem
def the_omega_limit_set_is_nonempty_closed_and_invariant():
    """NOT shown by this program, textbook. On a complete flow off collision the
    omega-limit set of a forward orbit is closed in the collision-free domain, invariant,
    and nonempty when the forward orbit meets a fixed compact set infinitely often."""
    return sorry("omega-limit set: nonempty, closed, invariant for a complete collision-free flow")


@theorem
def nohit_implies_global_existence_without_collision():
    """NOT shown, textbook (Painleve). A solution of the three-body problem fails to
    exist for all time only if two bodies collide. NOHIT keeps every pair distance above
    one, so the forward solution exists for all time."""
    return sorry("Painleve: a three-body solution exists for all time unless a collision occurs")


@theorem
def the_gmps_horseshoe_mixes_the_fates_in_every_cell_meeting_X():
    """Read, not re-proved. In the GMPS high-spin horseshoe X (GMPS Theorem 1.4), every
    neighbourhood of a point of X holds starts of bounded fate and starts of oscillatory
    fate. The set X is outside U_c (large total angular momentum Theta >> 1 against the
    low spin of U_c). This is what makes mixed cells nonempty in the planar problem; on
    U_c the same statement is the open (LateHit) / (PB) / KM(iv) question."""
    return sorry(
        "GMPS horseshoe mixes bounded and oscillatory fates in every cell meeting X; outside U_c"
    )


@theorem
def the_interface_on_U_c_is_the_three_open_exclusions():
    """The corrected interface. "No hit in the window implies S1 or S2" is
    (LateHit) and (PB) and (KM-iv): no launch clears the window and then hits, no
    parabolic NOHIT U_c launch, and no oscillatory NOHIT U_c launch. All three are open.
    Nothing in this program proves any of them, so the interface is not available on
    U_c; and by the obstruction of Part 6 its bounded branch is not certifiable by a
    finite test either, so the interface is not a decision procedure."""
    return (
        the_five_fates_are_exhaustive_and_pairwise_disjoint()
        and s1_or_s2_is_a_proper_sub_alternative()
        and the_lemmas_proposed_alternative_is_not_exhaustive_as_a_scheme()
        and the_interface_is_the_three_open_exclusions()
        and each_of_the_three_exclusions_is_necessary()
        and the_window_output_decides_hit_and_is_silent_on_clear()
        and a_finite_horizon_S1_certificate_resolves_herman()
        and the_bounded_branch_of_U_c_is_either_open_or_empty()
        and no_late_hit_clearing_launch_in_U_c()
        and no_oscillatory_unbounded_return_launch_in_U_c()
        and no_parabolic_escape_launch_in_U_c()
    )


@theorem
def the_recurrent_branch_is_recurrence_to_a_compact_set():
    """The compact content of the third branch, from Part 3. If liminf R < infinity then
    along t_n -> infinity the outer radius is at most Rm, so the inner pair is at most
    max(r0, 4C) with r0 = 2 M12 Rm / min(m1, m2) and C = m1 m2 + 2 M12 (m1 m3/m2 + m2 m3/m1),
    the positions are bounded, and every speed is at most sqrt(2 (U0 - 1/4) / m). Hence the
    state lies in a fixed compact set infinitely often. This is what replaces 'membership in
    a compact set': the orbit itself need not be bounded, and the omega-limit set need not be
    compact."""
    return (
        the_bounded_radius_floor_forces_a_negative_kinetic_energy()
        and the_inner_pair_stays_under_four_times_the_tidal_constant()
        and the_energy_floor_bounds_every_speed()
        and a_full_disintegration_needs_nonnegative_energy()
        and the_omega_limit_set_is_nonempty_closed_and_invariant()
    )
