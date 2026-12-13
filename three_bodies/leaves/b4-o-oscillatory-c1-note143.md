# b4-o-oscillatory-c1-note143: note 143 sections 1,3,4,6,7 re-proved, its hypotheses pinned, and the lemma's own hypothesis clause refuted

Lemma **b4-o-oscillatory-c1-note143**. Serves group **o-oscillatory** (nodes O1, O2, O3 of
[LEAF_B.md](../../LEAF_B.md)); covers the inventory residual **o-oscillatory-r11**. Kind: source
discharge (strategy C) — re-prove note 143 and settle the hypothesis mismatch the task names.
Program: [b4-o-oscillatory-c1-note143.chem.py](b4-o-oscillatory-c1-note143.chem.py) (17 theorems; 7
rest on named `sorry`, 10 on stated assumptions; the rest fully checked).

Status: **refuted**, with the corrected version proved-conditional. The lemma asks to re-prove note
143 sections 1,3,4,6,7 **"including that its hypotheses are the theorem's hypotheses."** The
construction is genuine and is re-derived below; the two new exact ties between the winding and the
target are checked in the program. The clause in bold is **false**: note 143's hypotheses are H-loop,
H-N and strict clearance, which are *not* the hypotheses of the O1/O2/O3 obligation (a rational start
with a prescribed itinerary). A `refuted` verdict here means the lemma's own claim about its
hypotheses is false, not that note 143 is false or that any node is closed. The corrected theorem
(the "real-start theorem" of section 1) is proved-conditional on four read joins (J1-J4) and two
open hypotheses (H-loop, H-N), and it does not reach a rational start.

This supersedes the predecessor draft of this leaf, which reported `proved-conditional` and left the
hypothesis clause as a "reading". The change is: (a) the clause is refuted directly (section 4); (b)
the previous draft's characterisation of H-loop as a fixed point of `S o Theta` is **corrected** — the
isometry in note 143 section 6 may be a nontrivial flow symmetry (section 4, item 4); (c) two exact
ties between the winding and the target are added and checked (section 3). The proof of the
construction (section 2) is the predecessor's, reproduced so this file stands alone.

## Sources, and whether they were read

- [Note 143](../../notes/143-b-infinite-matches.md) sections 1 to 7. **Read in full.** Sections 1, 3,
  4, 6, 7 are re-proved below. Sections 2 and 5 are used as stated (symplectic kernel; grazing
  variant).
- [Note 142](../../notes/142-b-safe-matches.md) sections 1 to 5. **Read in full.** Used: inequalities
  (1); the infinite edge as a matched pair; the phase equation `A(β,z,θ,ψ) = m` and `B_m` (section 2);
  the clearance cone (sections 3, 4); the rational chart and "does not place a fraction on the
  infinite orbit" (section 5). Proofs read, not rechecked.
- [Note 41](../../notes/41-b-matched-limits.md) sections 1 to 4. **Read in full.** Used: the visit and
  its bounds; `Z = (e,h,s,A)` and "there is no binary phase in Z"; the two matched complete motions
  with **weak** clearance; the finite search.
- [Note 39](../../notes/39-b-reentry.md) sections 1, 2, 4. **Read.** Used: the binding at the
  maximum (note 39 writes it in its scaled units as `1/M − |b_M|²/(2SM²)`; section 2.3 below uses
  the unscaled form `β = 1/M − h²/(2M²)` of note 38, `β = −F`; both give `3/4 ≤ βM ≤ 1`), the
  coordinates `(E,β,Z,α)` at the maximum, the C¹ extension, and the phase winding `β^(−5/2)`.
- [Note 38](../../notes/38-b-critical-time.md) sections 1, 6. **Read.** Used: `βM → 1`, the time law
  `β^(3/2) T → π/(2√2)`, and the phase count.
- [Note 92](../../notes/92-b-return-graph.md) section 1. **Read in part.** Used: the infinite
  excursion edge.
- Sibling leaves **read**: [o6-peaks-diverge-along-cycle](o6-peaks-diverge-along-cycle.md) (peak law),
  [o3-sitnikov-prototype-model](o3-sitnikov-prototype-model.md) (the mismatch, section 6),
  [r2-g8-o-autonomous-shift](r2-g8-o-autonomous-shift.md) (the base-return condition, section 2(d)),
  [o5-symmetric-self-return-edge](o5-symmetric-self-return-edge.md) (the isometry route, reduction to
  `(E*)`), [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md) (O2 = "not bounded").
- External literature: **none read.** Alekseev, Sitnikov, Moser, McGehee, GMPS, BFM are **not
  opened** and nothing here rests on them.

Joins made by reading, checked by no program (each a named `sorry` in the program):

- **J1 `note41_matched_edge`.** Note 41 section 3: a matched edge at parabolic infinity on the same
  `E, L`, with weak clearance.
- **J2 `note38_39_C1_extension`.** Notes 38/39: the section maps extend C¹ across `β = 0`, and the
  re-entry phase winds with speed comparable to `β^(−5/2)`.
- **J3 `note142_strict_clearance`.** Note 142 sections 3, 4: the clearance cone and the strict
  direction. An **extra hypothesis** (section 4, item 3).
- **J4 `note142_integer_winding`.** Note 142 section 2: a genuine finite trip is exactly
  `A(β,z,θ,ψ)` an integer.
- **J5 `h_loop`**, **J6 `h_N`**, **J7 `rational_specialization`** (section 4).

No float run is used anywhere. Every number below is exact.

## 1. The claim, made precise, and the verdict

The sharp form note 143 actually proves is:

> **(Real-start theorem.)** Fix masses, `G`, `E < 0`, `L`, `d > 0` and `S` large as in note 41. Assume
> (H-legs) each leg has all gaps strictly above `d` including the limiting pericentre; (H-passage)
> there is an actual finite positive-time passage `P_i` from `q_i` to `p_{i+1}` with all gaps above
> `d`; and either H-N or the section 7 sign test. Then for every sequence of positive tolerances and
> finite target heights there is a **single real orbit** on the same `E, L` making the trips in
> order, with the maxima exceeding the targets and tending to infinity. The motion is unbounded and
> does not escape. **The initial state is one of the unknowns.**

That parenthetical is note 143's own sentence (section 1). The lemma's demand is not met: the start
is solved for, so it is neither the prescribed rational start nor shown rational (**J7**), and the
hypotheses include strict clearance and H-loop, which are not H1-H4. These are why the lemma's
clause is false.

**Verdict.** The construction (the antecedent of the real-start theorem) is re-proved below and is
conditional only on J1-J4 and H-loop/H-N. The **consequent clause of the lemma** — that note 143's
hypotheses are the theorem's hypotheses — is refuted in section 4. No node O1, O2 or O3 is closed.

## 2. The construction re-derived (note 143 sections 3, 4, 6, 7)

**Setup.** Fix `E < 0`, `L`, positive masses and `S` large enough for inequalities (1) of note 142.
Take a one-sided infinite edge (note 92) with outgoing sections `p_i` and incoming `q_i`, `i ≥ 1`,
satisfying (H-legs), (H-passage) and (H-N):

- **(H-N)** at `q_i`, varying only the incoming phase `ψ_i` with the slow data fixed, the outgoing
  binding `β_{i+1}` of `P_i` has a nonzero derivative in that direction.

**Step 2.1 (relation (1)).** The passage `P_i` maps a neighbourhood of `q_i` in the incoming section
to one of `p_{i+1}` in the outgoing section. By J2 the section maps are C¹ up to `β = 0`; by J4 a
genuine finite trip is exactly the integer-winding equation. Vary `θ_{i+1}` to make the incoming
binding under `P_i^{−1}` equal the trial `β_i`; read `z_i` and `ψ_i` on the incoming section. H-N
makes the derivative of that equation in `θ_{i+1}` nonzero, so by the implicit function theorem there
are C¹ functions near the reference data

    (z_i, ψ_i, θ_{i+1}) = D_i(β_i, β_{i+1}, z_{i+1}).                                  (1)

*This is the only place H-N is used.* A standard IFT step once J2 and J4 hold; not itself a `sorry`.

**Step 2.2 (recursive boxes).** Choose positive radii `r_i` inside the `z` boxes and positive upper
bounds `b_i` on the bindings so that (1) is defined for `0 ≤ β_j ≤ b_j` (`j = i, i+1`) and
`|z_{i+1} − z_{i+1}⁰| ≤ r_{i+1}`, returning `z_i` within `r_i` and the two phases inside their boxes.
Possible by continuity; each `b_i` is restricted by only its two adjacent passages and its own edge.
Require also that every positive binding below `b_i` gives a maximum above the target `T_i`; by
section 2.3 this reduces to `b_i ≤ 3/(4 T_i)`. Since the targets may grow, `b_i → 0`; no uniformity
in `i` is used. Choose an integer `m_i` so large that `B_{m_i}` of note 142 (4) maps the whole `i`-th
box into a closed interval `I_i ⊂ (0, b_i)`; possible because `B_m ∼ (4c/(3m))^(2/3) → 0` uniformly on
the box. Section 3 below makes the size of `m_i` exact. The remaining equations are

    β_i = B_{m_i}(z_i, θ_i, ψ_i).                                                      (2)

Every solution of (1) and (2) follows the physical equations through every join by J4.

**Step 2.3 (peak law and the choice of `b_i`).** At a turn (`R' = 0`, `R = M`) the binding is
`β = 1/M − h²/(2M²)` (note 39 section 1, J2), with `h = |Y × V|` at the peak. Write `h² = h2`.

- Upper: `h2 ≥ 0` gives `2βM² ≤ 2M`, so `βM ≤ 1` (`peak_upper_bound`).
- Lower: the visit bound `h2 ≤ M/2` (note 41 section 1) gives `2βM² ≥ 3M/2`, so `βM ≥ 3/4`
  (`peak_lower_bound`).

Rearranged, `β ≤ 3/(4T)` implies `M ≥ T` (`small_binding_forces_high_peak`), which is note 143
section 3's target rule met with no appeal to note 38's asymptotics.

**Step 2.4 (finite fixed point and the diagonal limit).** For a finite list of length `k`, set
`z_k = z_k⁰`, `ψ_k = ψ_k⁰`, `θ_1 = θ_1⁰`. For trial bindings in `I_1 × ... × I_k`, solve (1) in
descending order from `k−1` through one; each call has valid inputs by the choice of radii, so the
right side of (2) is a continuous self-map `Φ` of the cube `I_1 × ... × I_k`. By Brouwer (note 143
gives the elementary barycentric-subdivision/Sperner proof) `Φ` has a fixed point. The mesh of
repeated subdivision shrinks by at most `k/(k+1) < 1` each time (`repeated_subdivision_mesh_is_zero`).
Plugging the fixed point into (1) and (2) gives a genuine finite orbit making all `k` trips.

Let `k → ∞`. For each **fixed** index `i` the binding lies in the fixed compact interval
`I_i ⊂ (0, b_i)`, so it is bounded away from zero **for that index** (`binding_floor_from_interval`);
the other variables lie in compact boxes. Take a diagonal subsequence; every equation (1), (2) holds
in the limit by continuity, since only finitely many variables enter it. All safety and tolerance
conditions hold with room by construction. The elapsed times sum to infinity because each trip's
duration obeys `D_i ≥ 2c_1 M_i^(3/2) − 2c_0` (note 38 time law) and `M_i → ∞`. The section states
have bounded diameter, so no final departure occurs. Hence `limsup R = ∞` and `liminf R ≤ S`.

**Peaks diverge.** The targets `T_i → ∞` force `b_i ≤ 3/(4T_i) → 0`, so for each `count = r^(−n)`
some binding is at most `3/(4 count)`; hence the infimum `eps` of the bindings is `0`
(`bindings_have_no_positive_floor`). A flight `βM ≥ 3/4` then makes `M ≥ 3/(4β)` diverge, so no bound
holds on every peak (`peaks_exceed_every_bound`).

*Reading note.* Note 143 section 4's phrase "the bindings lie in the same compact interval bounded
away from zero" is **per index**, not uniform in `i`. Reading it as a uniform positive floor would
contradict "maxima tend to infinity".

**Step 2.5 (section 7 sign test).** Replace H-N by: the function `g_i(θ) =` incoming binding
component of `P_i^{−1}(0, z_{i+1}⁰, θ)` takes **positive** values arbitrarily close to the reference
phase. Choose a closed `θ`-interval `J_{i+1}` with one endpoint at `g_i = 0` and the other at
`g_i = h_i > 0`, short enough that the other two outputs stay in their boxes. Choose `m_i` and
`I_i ⊂ (0, h_i/2)`. The residual "computed binding minus trial `β_i`" has opposite strict signs on
the two `θ`-faces; subtract the residual and clamp. A fixed point cannot lie on a face (its own
residual moves that coordinate inward), so it is a simultaneous zero, and Step 2.4 applies. No
derivative bound is used.

**Step 2.6 (section 6, the loop form).** If a single passage `P` is known from the incoming end of
one match to its outgoing end **up to an isometry preserving `L`**, the strict and transverse
conditions can be checked once and the isometry iterated. This is the hypothesis **H-loop** pinned in
section 4.

## 3. The winding–target link (new; exact, checked)

Note 142 section 2, equation (4): for every large integer `m` there is a unique small solution
`β = B_m(u)` of `A = m`, with `B_m ∼ (4c(E)/(3m))^(2/3)`. Write `bm := B_m(u)` at the reference, so
`bm³ = 16 c²/(9 m²)`, i.e. `bm³ · 9 m² = 16 c²`.

The construction requires `B_{m_i}` on the box to lie under the binding bound `b_i` (so that
`I_i ⊂ (0, b_i)`), and the target rule gives `b_i ≤ 3/(4 T_i)`. Chaining them:

> **Proposition (checked: `winding_exceeds_target`).** If `bm ≤ b`, `b ≤ 3/(4T)` and
> `bm³ · 9 m² = 16 c²`, all positive, then `243 m² ≥ 1024 c² T³`, i.e. `m ≥ (4/3)^(5/2) c T^(3/2)`.

The predecessor draft chose `m_i` freely ("so large that ..."); this proposition shows the choice is
**forced**. The contrapositive is what O1 needs:

> **Corollary (checked: `bounded_winding_bounds_the_peak`).** If `m ≤ Mb` then
> `1024 c² T³ ≤ 243 Mb²`, i.e. `T ≤ (243 Mb² / (1024 c²))^(1/3)`.

So a **bounded** winding gives bounded peaks; "unbounded peaks" forces the winding to grow at least
like the target to the power `3/2`. Note 143 section 3's growing targets are not optional for
unbounded peaks. Consequence for O1: on any edge sequence note 143 realizes with unbounded peaks,
the chosen winding numbers grow at least this fast. This bounds the construction; it does not make
the proposed itinerary itself grow.

## 4. The refutation: note 143's hypotheses are not the theorem's hypotheses

The lemma's clause is false. The two objects being compared:

- **Note 143's hypotheses**: (H-legs) a one-sided infinite edge with strict clearance including the
  limiting pericentre; (H-passage) an actual finite strictly safe passage at each gap; and H-N (or
  the section 7 sign test) — with, in the loop case, H-loop.
- **The O1/O2/O3 obligation's hypotheses** (`LEAF_B.md` O rows, `o3` section 3): a **prescribed exact
  rational start** whose orbit is to be certified to have infinitely many returns, divergent peaks
  and safe transitions.

These are different. Item 1 settles it at the level of statements; items 3, 4 and 5 are the
dynamical and hypothesis extras. Item 2 records a constraint on the construction, not a mismatch of
the two hypothesis lists: note 143 does take its edge sequence as given.

1. **Note 143 solves for its start; it does not take one.** Its own section 1 says "the initial state
   is one of the unknowns", and section 6 says "the new infinite orbit need not be that orbit". O1
   takes a rational start as given. So note 143's hypotheses do not even contain the datum O1's
   hypotheses do, and note 143's conclusion is not O1's.
2. **Note 143 takes the edge sequence and the target heights as hypotheses; it chooses the winding
   numbers, not the itinerary.** Section 1 assumes the one-sided sequence of parabolic matches (the
   proposed itinerary) and proves the conclusion for every sequence of target heights; section 3
   then chooses the winding numbers `m_i`, and the radii and bounds, recursively. Section 3 above
   forces `m_i ≳ T_i^(3/2)` (new here). This is a constraint on the construction, not a mismatch
   with O1's hypotheses: O1's proposed itinerary is the edge sequence, which note 143 also takes as
   given.
3. **Strict clearance is an input, not a consequence.** H2/H3 give no clearance; note 41 section 3
   gives only **weak** clearance (minimum binary distance at least `d`). Note 143 needs strict
   clearance including the limiting pericentre, from note 142 sections 3, 4 (J3). This hypothesis is
   not among the theorem's H1-H4.
4. **H-loop is an extra invariant, and it is not merely a base fixed point.** H-library sense: the
   base datum must return each trip. The predecessor draft identified this with "`c_in` is a fixed
   point of `S o Theta`" (`r2-g8-o-autonomous-shift` section 2(d)). **This is too narrow.** Note 143
   section 6 allows the return **up to an isometry preserving `L`**; that isometry may be a nontrivial
   symmetry of the flow (a reflection, a time reversal, a body swap), not the base shift `Theta`.
   `o5-symmetric-self-return-edge` treats exactly this route and reduces it to `(E*)`: an `S`-symmetric
   orbit, safe and parabolic at `+∞`, whose `Z` is fixed by `S_*`. Both routes (fixed point of
   `S o Theta`, or a symmetry `φ` of the flow) are open for every choice of masses, and they are not
   the same condition.
5. **H-N is roughly `H3`, not `H4`.** By note 143 section 2, a transverse passage passes the nonzero-
   derivative test; so H-N is the full-flow analogue of the Melnikov transversality H3, and it is
   *not* the shift H4. Note 143 uses no horseshoe and no shift: sections 3, 4, 6, 7 use a single loop
   and its isometric iterates. So `o3` section 6 item (c) ("shift dynamics H4") is not what note 143
   needs; the one-sided conjugacy even fails in the full problem (`r2-g8` section 2(a)). Here the
   predecessor and this file agree.

So the honest reading is: **note 143's hypotheses are H-legs + H-passage + (H-N or the sign test),
with strict clearance, and in the loop case H-loop (up to a flow symmetry). They are not the
theorem's hypotheses.** `o3` section 6's mapping is a reading, and it is wrong in items (1) and (c);
item (2) is roughly right (H-N ≈ H3) and (a) is right (the infinite edge presupposes the parabolic
manifolds of note 92). Since the lemma asserts the mapping, the lemma as stated is refuted.

## 5. What is proved, what is open

**Proved by hand, the arithmetic checked exactly (program).**

1. The peak law `3/4 ≤ βM ≤ 1` and the target rule `β ≤ 3/(4T) ⇒ M ≥ T` (section 2.3).
2. The per-index binding floor (`binding_floor_from_interval`).
3. The subdivision mesh tends to zero, and the bindings have no positive floor and the peaks are
   unbounded (section 2.4).
4. **New:** the winding–target inequality `m² ≥ (1024/243) c² T³` and its corollary that a bounded
   winding bounds the peaks (section 3).

**Proved by hand only (no program).** The passage relation (1) from H-N; the recursive box
construction; the finite fixed point and the diagonal limit; the section 7 sign test; the section 6
loop form; the refutation of section 4.

**Open (named sorries J1-J7).**

- J1-J4: the notes 41, 142, 38/39 hand proofs (read, not rechecked).
- J5 H-loop, J6 H-N: open for every choice of masses. H-loop is an extra invariant (o5 `(E*)`); H-N
  is a middle-passage transversality (c6 `E-sym`, `N`).
- J7 `rational_specialization`: no rational point on the infinite orbit. The genuine gap for O1; the
  constructed orbit is not the given start, and membership is a Pi-2 question with no finite
  certificate (o7, `b4-o-oscillatory-arithmetic-*`).

**Status: refuted**, corrected form proved-conditional. No node O1, O2 or O3 is closed. No step is a
new rule of proof, so no chemlean change is needed.

## 6. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-c1-note143.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-c1-note143.chem.py
```

First command: `b4-o-oscillatory-c1-note143: ok`, 17 theorems, "resting 7 on sorry, 10 on
assumptions". Second command lists the 7 sorries J1-J7 above. `uv run ruff check` and
`ruff format --check` on the program: pass. Full checks (pytest, `--sorries` on
`general_theorem.chem.py`) belong to the final judge. No float run is used.

## 7. Relation to sibling leaves

- [b4-o-oscillatory-real-notes143](b4-o-oscillatory-real-notes143.md) reconstructs the matched-data
  and phase parts (J1, J2, J4 above) and the rational chart; this leaf re-proves the *construction*
  and refutes the hypothesis clause.
- [b4-o-oscillatory-c2-matched-limits](b4-o-oscillatory-c2-matched-limits.md) discharges note 41;
  [b4-o-oscillatory-c6-bfm-transversality](b4-o-oscillatory-c6-bfm-transversality.md) owns H-N;
  [o5-symmetric-self-return-edge](o5-symmetric-self-return-edge.md) owns H-loop.
- [b4-o-oscillatory-a1-rational-start](b4-o-oscillatory-a1-rational-start.md) and
  [o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md) own J7.
- [o3-sitnikov-prototype-model](o3-sitnikov-prototype-model.md) is the leaf whose section 6 mapping
  section 4 corrects.
