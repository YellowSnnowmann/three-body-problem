# r2-g4-ledger-L4: pair identity at re-entry and the handoff

Serves g4-ledger. Kind: reduction. Program:
[r2-g4-ledger-L4-reentry-pair-identity-handoff.chem.py](r2-g4-ledger-L4-reentry-pair-identity-handoff.chem.py)
(`uv run chemlean`: 5 assertions, 14 theorems, 2 named `sorry`s).

**Status: reduced.** The lemma as stated is ill-posed in one place (section 1).
The corrected pieces are proved, with the hand joins listed below. The one
piece that is not shown is the pair at the next launch (section 6).

## Joins by reading, and sources

Joins that no program checks:

1. **Interval arithmetic.** That the box test of section 2 returns an interval that
   contains the true squared gap is the textbook soundness of rational interval
   arithmetic. The program runs it on examples and holds it as the `sorry`
   `box_test_is_sound_for_every_box`. The scalar step after it is proved.
2. **Vectors from components.** The scalar theorems are about components. That they
   are the gaps and Jacobi vectors of the lemma is read.
3. **Analytic pull-back (section 4).** That the Poincare map to the section is a local
   analytic diffeomorphism, and so the preimage of a nowhere dense analytic set is
   nowhere dense, is by hand. It needs `R' != 0` and all gaps positive.
4. **Reflection symmetry (section 5).** Uniqueness of solutions, so a reflection
   symmetric start stays symmetric. By hand.
5. **Relabelling (section 5).** That the s2 change map covers all three cases of a new
   pair by renaming bodies. By hand.

Sources:

| Source | Status |
| --- | --- |
| `s1-far-gaps-and-pair-identity.md` | read (statements and part (a)) |
| `m1o-reentry-same-pair-gap-floor.md` | read in full (Theorem A, item 2, and section 8) |
| `m2-gate-exact-decision.md` | read in full |
| `s2-jacobi-change-map.md` | read in full |
| `LEAF_B.md`, `leaves/README.md` | read |
| Notes 105, 107, 108 | **not read.** Nothing here rests on them. |

No float run. No outside paper.

## 1. What is wrong with the statement

The task says: from an enclosure B of the state at the **inward re-entry crossing**,
decide the nearest pair **at the next launch**. These are two different instants.
The next launch is an **outward** crossing of the sphere `R = S`. Between them the
third body is inside `S` and the pair can change. That is node S2
(`m1o-reentry-same-pair-gap-floor`, section 8, says the same). No exact finite
step on B alone gives the pair at the next launch. That would be the whole compact
phase. So the lemma splits into two statements.

* **(I)** The nearest pair **at the re-entry crossing** is decidable from B, with a
  certificate, or the answer is "undecided".
* **(II)** The nearest pair **at the next outward crossing** is the conclusion of S2.
  It is not shown here (section 6).

What the handoff can honestly say is: "the pair at re-entry is `p_in` (certified,
with margin mu). The pair at the next launch is `p_out`, to be produced by S2."
The M1 same-pair rule is a rule about `p_in` and the launch pair. The M2 route
is taken when `p_in` differs from the launch pair, or when S2 later reports a
different `p_out`.

## 2. The decision (proved, with join 1)

Take B as a box of rational intervals for the three positions, one interval for
each coordinate. (Any enclosure in Jacobi variables is first mapped to positions by
the exact rational map of s2. A box is the shape the program uses.)

For a pair p = {a,b}, each coordinate difference lies in an interval
`[lo - hi', hi - lo']`. Its square lies in an interval: `[dl^2, dh^2]` if `dl >= 0`,
`[dh^2, dl^2]` if `dh <= 0`, and `[0, max(dl^2, dh^2)]` if it straddles 0. Add over
the coordinates. This gives exact rational numbers `L_p <= r_p^2 <= U_p` with no
square root (`_gap2` in the program).

**Test.** For each pair p, put `mu_p = min over the other two pairs o of (L_o) - U_p`.
If some `mu_p > 0`, output the pair p and the rational margin `mu_p`. At most one
pair can pass, since `U_p + mu_p <= L_o <= U_o` forbids the reverse.
Otherwise output "undecided". This is three interval sums and six comparisons.

**Certificate** = B, the intervals, p, `mu_p`. Checking it is the same arithmetic.

**Soundness** (`certificate_is_sound`, `squares_order_gives_gap_order`). If the true
state is in B, then `r_p^2 + mu_p <= r_o^2` for both other pairs o. So `r_p < r_o`
for both, with squared margin `mu_p`. Proved for all values. Join 1 is the step
that the intervals contain the true squares.

**Completeness for a strict minimum**
(`a_strict_minimum_is_certified_when_the_enclosure_is_thin`). Let the true state
have a unique nearest pair p with squared slack
`delta = min over o of (r_o^2 - r_p^2) > 0`. If every interval has width at most
`w` and `2 w < delta`, the test certifies p. Proved.

**Width goes to zero with the box** (`square_interval_width_is_linear_in_the_box`).
For a box with half-width `eps` in every coordinate, put `e = 2 eps`. One coordinate
of a gap has a square interval of width at most `4 e |d| + 2 e^2` where `d` is the
centre difference. Summed over three coordinates, `w <= 4 e (|d1|+|d2|+|d3|) + 6 e^2`,
linear in `eps`. Proved (the one-coordinate step; the sum is arithmetic).
So: **for a strict minimum, the answer is "undecided" only for boxes that are
too wide, and is a certified pair for all thin enough boxes.**

**A tie is never certified** (`a_tie_is_never_certified`). If the true state has
`r_a = r_b` for the two smallest gaps, then `L_b <= r_b^2 = r_a^2 <= U_a`, so the
test for a fails, and for b the same. So for every enclosure of that state, however
thin, the output is "undecided". This is not a flaw of the test. It is the only
answer a sound test can give, because the two sides of the tie are different
decisions. The program runs the example `(0,0,0), (1,0,0), (0,1,0)` with boxes
`2^-k`, k = 1..79: all undecided. A near tie (`r_01^2 = 1`, `r_02^2 = 1 + 10^-6`)
is undecided at half-width `10^-4` and decided (pair 01) at `10^-9`.

## 3. In the exterior regime the answer is the launch pair (proved)

This answers the first branch of the lemma, and shows the second is not the
generic case at re-entry.

Let the launch pair be (i,j) with Jacobi vectors q, Y, `r = |q|`, `R = |Y|`, and
let `c = max(m_i,m_j)/(m_i+m_j) < 1`. By s1-far-gaps (a), the other two gaps are at
least `R - c r` (proved there by the reverse triangle inequality). So:

* **(E1)** If `(1 + c) r < R`, the launch pair is the nearest pair. Since `c < 1`,
  `2 r < R` is enough (`exterior_condition_is_met_by_the_launch_box`, with
  `cr <= r` from `a_fraction_of_r_is_at_most_r`).
* **(E2)** In the regime of m1o-reentry Theorem A (data B there: `S >= 8 a0`,
  and item 2 gives `r < 4 a0` at every time of the trip), the re-entry crossing has
  `R >= S >= 8 a0 > 2 r`. So the nearest pair at re-entry **is** the launch pair, and
  the slack is explicit: `r < 4 a0 < g`, since `g >= R - c r > 8 a0 - 4 a0`
  (`exterior_re_entry_pair_is_the_launch_pair` proves `r < g`).

Consequences:

* In the Theorem A regime no decision is needed at re-entry. The "pair differs"
  branch cannot occur there. It needs the launch pair to have `r >= R/(1+c) >= R/2`,
  so the binary is no longer tight and Theorem A's hypotheses fail.
* The box test of section 2 is therefore the test for the **other** regimes: a leg
  that was not certified by Theorem A, or a crossing where the S2 phase has
  already changed the pair.
* The decision margin is not the margin L1 and L2 carry. They carry the **gap
  floor** `d'` of m1o Theorem A. The decision margin says which pair owns that
  floor. The ledger needs both and must not use one for the other. So the margin
  carried is the floor of the current launch pair. If the pair is different, the
  floor of the new pair is not given by this lemma.

## 4. The quantifiers for "undecided" (hand join 3, algebra proved)

Let Sigma be the set of states at the section `{R = S, R' < 0}` for the fixed
masses, with all gaps positive. Let `Tie = { r_a = r_b }` for each pair of gaps,
three closed sets. Let `Und` be the states with a tie **between the two smallest
gaps**.

1. **Each tie set is a nonzero polynomial hypersurface.**
   * far gaps: `|Y + al q|^2 - |Y - be q|^2 = 2 Y.q + (al - be)|q|^2`
     (`tie_of_the_two_far_gaps_is_one_quadric`, `al + be = 1`). Nonzero: at
     `q = Y = (1,0,0)` it is `2 + al - be > 0` (`that_quadric_is_not_identically_zero`).
   * inner against far: `|q|^2 - |Y + al q|^2` at `Y = 0` is `(1 - al^2)|q|^2 > 0`
     (`tie_of_inner_gap_and_a_far_gap_is_not_identically_zero`).
   A nonzero polynomial has a closed, nowhere dense zero set. Where no gap is
   zero its gradient in Y is nonzero (`2q`, `2(Y + al q)`, or the like), so it is a
   smooth hypersurface: **codimension 1, closed**.
2. **Open dense.** `Sigma minus Und` is open and dense in Sigma. Open: the strict
   minimum is stable under small change (this is the completeness statement of
   section 2). Dense: `Und` lies in a finite union of closed nowhere dense sets.
3. **Pull back to the start.** The flow is analytic off collisions. The re-entry
   time is analytic in the start by the implicit function theorem when `R' != 0`.
   So the map start -> re-entry state is analytic, and a local diffeomorphism on the
   transverse section family (join 3). A closed nowhere dense analytic set has a
   preimage that is closed and nowhere dense. So the set of starts whose re-entry
   state is not in `Und` is open and dense **in the open set of starts that have a
   transversal re-entry**. The statement is relative to that open set.
4. **Decidability with a margin, per state.** For a state outside `Und`, the box
   test certifies for all boxes of width below a constant that depends on the
   state (section 2). The constant is not uniform. It shrinks to 0 near `Und`.
   So the avoidable "undecided" is: **for each fixed such state, by refining the
   enclosure; not uniformly, and not for a fixed width.**
5. **Persistent undecidability.** If the true state is in `Und`, the output is
   "undecided" for every enclosure (section 2). Set `Und` is closed and
   codimension 1.
   * It is closed, nowhere dense, and not empty: the state
     `(0,0,0), (1,0,0), (0,1,0)` has its two smallest gaps equal.
   * **A rational start can realize it.** Take equal masses `m_a = m_b`,
     `a = (1,0,0)`, `b = (-1,0,0)`, `c = (0,1,0)`, with velocities symmetric under
     `x -> -x` (`v_b = reflection of v_a`, `v_c` on the axis). All data are
     rational and `r_ca^2 = r_cb^2 = 2 < 4 = r_ab^2`
     (`the_symmetric_rational_state_has_a_tie_below_the_third_gap`). The
     reflection maps solutions to solutions and the start is fixed by it, so by
     uniqueness `r_ca = r_cb` **at every time** (join 4). So a rational start can
     have a tie at all times, including at any crossing it makes of a sphere.
     It is a closed codimension-1 condition on starts (the symmetric subspace is
     closed and of positive codimension) that exact rational data satisfy.
   * **What is not claimed.** That such an orbit has a re-entry crossing with the
     tie between the two smallest gaps. In the exterior regime (section 3) that
     is impossible. Whether the symmetric orbit gets there in the compact phase
     is open, and is the S2 question. So this realizes the tie **at the instant
     of the start**, and persistently if the orbit later has the same minimal
     structure. It does not realize it at a re-entry of Theorem A type.
   * Nongeneric ties that are **not** persistent also occur on rational starts:
     the tie may be crossed once, at an isolated time, with the pair changing
     there. That is the switch of s2-hysteresis-dwell-time. At that instant
     "undecided" is correct and a hysteresis rule (new pair a global minimum with
     margin) is the way out. That is the proved s2 leaf, not this one.

**Summary of quantifiers.**

| Statement | Quantifiers |
| --- | --- |
| Sound | for every box that contains the true state, if a pair is output it is nearest, with squared margin mu |
| Complete | for every state with a strict unique minimum, there is a width `w_0 > 0` so that every box of width below `w_0` is decided |
| Not uniform | `w_0 -> 0` at the tie set |
| Undecided avoidable | on an open dense set of re-entry states (and of starts, in the transversal set), by refining |
| Undecided persistent | exactly on the closed codim-1 tie set; for every width; a rational start can lie in it |

## 5. The handoff (reduction)

Given the output of section 2 at re-entry, and the launch pair L = (i,j):

* **p_in = L.** Apply the M1 same-pair rule `m1o-reentry-same-pair-gap-floor`. The
  **corrected floor** is `d - C S^-3/2` (Theorem A), **not** `d - C S^-2`, which
  Theorem B refutes. This lemma only states the rule and adds nothing to it.
  It is "statements only" for me: I read the m1o file, not the notes behind it.
* **p_in = {i,k} or {j,k}.** Name the shared body `s`, the other old body `o`, the
  other new body `n`. Rename `(i,j;k) -> (s,o;n)`. The s2 map is then
  `q' = Y + (m_o/kappa) q`,
  `Y' = (m_s M/(kappa kappa')) q - (m_n/kappa') Y`,
  with `kappa = m_s + m_o`, `kappa' = m_s + m_n`. Its determinant is `-1` and
  it carries the metric exactly (all in s2, proved there, no `sorry`). The two
  cases differ only by the swap `i <-> j`, which sends `q` to `-q`. Hand join 5.
* **Width.** An enclosure of Euclidean radius `w` in `(q, Y)` maps to radius at
  most `phi w` with `phi = (1+sqrt 5)/2` (s2, any masses). In the weighted norm the
  radius is unchanged.
* **What the M2 gate reads.** From m2-gate-exact-decision, the gate is the exact
  test `K > max((A+B)^3, (A/2+B)^2 (4A+B))` with `A = m_j m_k`,
  `B = m_i(m_j+m_k)` and `K = 2 W M L^2`. Its inputs are the three masses, an
  interval for `W = -E`, and `L^2`. **The energy and the angular momentum are
  first integrals of the whole orbit.** So the gate does not read B or its width.
  The task text said "with the enclosure's width as input". That is not so for the
  gate of m2. The width enters only through (a) the pair decision, which needs
  `2 w < delta`, and (b) the `phi w` that the next propagation (S2) starts from.
  The gate is run for each of the three choices of `i`, as m2 does; it needs no
  prior choice of i.
* **Admission.** The next launch is admitted only through the gate for the new pair
  (m2: sufficient, not necessary; 12 of 195 levels are gated, 183 not). When
  the gate fails, the change is not excluded, and the case stays open (m2's
  statement). I did not read note 107, on which the gate rests (m2 says so).

## 6. What is not shown

1. `next_launch_pair_is_the_s2_conclusion` (`sorry`). The nearest pair at the
   next outward crossing. It needs the compact phase (S2), with the exit-section
   hypothesis of `s2-transversal-exit-section` (H-jump). This is the stated
   lemma's real content, and it is not reducible to B at re-entry.
2. `box_test_is_sound_for_every_box` (`sorry`). Textbook interval arithmetic.
3. Hand joins 3 to 5.
4. Whether a rational start has a re-entry at which the two smallest gaps tie. Not
   shown. Not refuted. In the Theorem A regime it cannot happen (section 3).
5. The uniform version of completeness. The constant `w_0` can go to zero near the
   tie set. A bound on `w_0` for the states the orbit visits is not given. This
   matters for T3 (a certificate must exist for every input).

## 7. Corrected statement

> Let B be a rational box that contains the true state at an inward crossing of
> `R = S`. (i) In finitely many exact rational steps one outputs either a pair p
> with a rational squared margin mu > 0 such that p is the unique nearest pair,
> or "undecided". The output is sound for every B. (ii) If the true state has a
> strict unique nearest pair, all small enough boxes are decided. If it has a tie
> between the two smallest gaps, every box is "undecided". The tie set is closed
> and of codimension 1, and the start can be rational. (iii) If the launch pair
> satisfies `2 r < S`, as in m1o Theorem A, the output is the launch pair with no
> test needed, and the M1 rule applies with floor `d - C S^-3/2`. (iv) If the pair
> is different, (pair, masses, s2 map) go to the M2 gate, whose inputs W and L^2
> do not depend on B. (v) The pair at the **next outward crossing** is a
> conclusion of S2, and is not decided by B.
>
> The Jacobi-map norm is at most the golden ratio, which is the only way the
> width of B enters later steps.

## 8. Sublemmas left

1. `next_launch_pair_is_the_s2_conclusion` (S2, the compact phase).
2. `box_test_is_sound_for_every_box` (textbook).
3. A lower bound on `delta`, the squared slack at re-entry, along an orbit, so
   that `w_0` is explicit. Needed by T3.
4. Whether the symmetric rational start of section 5 re-enters with a tie.
