# b4-o-oscillatory-real-peak-assembly: O1/O2/O3 assembly from the matched-limit construction

Lemma **b4-o-oscillatory-real-peak-assembly** (group **o-oscillatory**, nodes O1, O2, O3 of
[LEAF_B.md](../../LEAF_B.md)). Inventory residuals covered: **o-oscillatory-r9** (peak identity
assembly), **r10** (the explicit sequence `M_k`), **r13** (rational lower bounds going to
infinity), **r16** (durations at least `(pi/2) M_k^(3/2) - 2 C0`), **r17** (infinitely many
returns to `R = S`), **r18** (the return times going to infinity), **r22** (the selected
binding/contraction step). Kind: new-math assembly on the matched-limit route.
Program: [b4-o-oscillatory-real-peak-assembly.chem.py](b4-o-oscillatory-real-peak-assembly.chem.py)
(16 theorems; resting 5 on `sorry`, 10 on stated assumptions).

Status: **proved-conditional.** The O1/O2/O3 assembly is shown from the note 143
matched-limit hypotheses together with the o6 peak identity and the o2 visit bound, with the
binding bounds *chosen geometrically* so that the peaks, their rational lower bounds, the
durations and the return times are explicit. It rests on the read joins J-orbit, J-clear, J-o2,
J-flow (below) and on the o6/o2 inputs, none of them a chemlean theorem here. Two things are
**not** closed and are stated exactly: (a) the note 143 hypotheses themselves (existence of the
matched edge sequence, strict clearance, the sign test) are open; (b) the *dynamical*
contraction `beta(Fy) <= beta(y)/mu`, `mu > 4/3` on an invariant real rule set is **not** a
consequence of the matched-limit construction — this leaf shows the assembly needs only the
chosen binding *sequence*, and that the genuinely contracting cycle the task warns about is not
supplied by the notes. `strict_closed = false`.

## Sources, and whether they were read

- [Note 41](../../notes/41-b-matched-limits.md) (matched limits), **read in full.** Used: the
  uniform sections and the `R''` window (`-2/R^2 <= v' <= -1/(2R^2)`, its section 1); the data
  `Z = (e,h,s,A)`, "there is no binary phase in Z" (section 2); the two complete motions and the
  `v^2 <= 4/R` bound on every visit (section 3). Proofs read, not rechecked.
- [Note 143](../../notes/143-b-infinite-matches.md) (following a sequence of matches), **read in
  full.** Used: section 1 (hypotheses and conclusion, changes of binary allowed); section 3 (the
  recursion, the boxes, "each `b_i` is restricted by just two adjacent passages and its own
  edge", "no uniformity in `i` is needed"); section 4 (the finite fixed point, the diagonal
  subsequence, "the bindings lie in the same compact interval bounded away from zero"); section 6
  (the periodic-up-to-isometry cycle); section 7 ("there is no lower bound on the ratio of
  successive small binding scales"). Proofs read, not rechecked.
- [Note 38](../../notes/38-b-critical-time.md) (critical time), **read in full.** Used: `F` at
  the turn and `beta M -> 1` as `beta -> 0` (its (2)), quoted through o6.
- [Note 39](../../notes/39-b-reentry.md) (re-entry phase), **read in part** (sections 1, 2 and 4
  and lines 200 to 269). Used: the binding coordinate `beta = 1/M - |b_M|^2/(2 S M^2)` and the
  phase winding `beta^(5/2) D psi = -2 c(E) D beta + o(1)` (its (2)). Sections 3, 5, 6 not read.
- [Note 142](../../notes/142-b-safe-matches.md) (safe matches), **read in part** through the
  sibling leaves (its sections 1, 3 and 4 as used by o6, o8 and b4-o-oscillatory-real-diagonal).
  Used only through J-clear.
- Sibling leaves, **read in full**: [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md)
  (the peak/limsup equivalence and Theorem A), [o2-visit-peak-time-lower-bound](o2-visit-peak-time-lower-bound.md)
  (the visit duration bound), [o6-peaks-diverge-along-cycle](o6-peaks-diverge-along-cycle.md) (the
  binding/peak sandwich), [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) (the rule and
  its section 6 contraction), [b4-o-oscillatory-real-diagonal](b4-o-oscillatory-real-diagonal.md)
  (the single-orbit diagonal limit), [b4-o-oscillatory-real-notes143](b4-o-oscillatory-real-notes143.md)
  (the reconstruction and the hypothesis ledger).
- [Note 15](../../notes/15-b-excursion.md), [16](../../notes/16-b-radial-graph.md),
  [37](../../notes/37-b-transit.md), [92](../../notes/92-b-return-graph.md),
  [140](../../notes/140-b-grazing-tilt.md), [t1-invariant-set-induction](t1-invariant-set-induction.md):
  **quoted, not opened here.** Nothing here rests on them except through the leaves above.
- External literature (Alekseev, GMPS, BFM, McGehee, Sitnikov, the parabolic invariant
  manifolds): **not read.** Nothing here rests on them. The oscillatory mechanism is taken
  entirely from the repository notes 41, 142 and 143, as in b4-o-oscillatory-real-notes143.

Joins made by reading, checked by no program (each is a named `sorry` where the program uses it):

- **J-bind.** The binding is the flipped outer Kepler energy at the turn `R' = 0`:
  `2 beta M^2 = 2 M - j` with `j = |h|^2`. (o6 J1; o6 `the_binding_at_the_peak`.)
- **J-visit.** On a visit `M >= S`, `j <= H^2`, `S > 2 H^2` (note 41 section 1). (o6 J2.)
- **J-orbit.** Note 143 sections 3, 4 and 7: one real orbit makes the trips with bindings in the
  prescribed closed intervals `I_i` inside `(0, b_i)` and returns to `R = S` (the diagonal
  fixed-point construction). Not a chemlean step.
- **J-o2.** The o2 leaf item 2: a visit of peak `M` lasts `2 c1 M^(3/2) - 2 C0 <= D <= pi M^(3/2)`,
  with `c1 = pi/4`, `C0 = (pi sqrt2 / 2) S^(3/2)`. (o2 `a_trip_lasts_at_least_the_o2_lower_bound`.)
- **J-clear.** The clearance input: note 143 section 1 (per-leg strict clearance including the
  limiting pericentre) and note 142 section 3 (first variation of the minimum). (As in
  b4-o-oscillatory-real-diagonal J-clr.)
- **J-flow.** The flow exists and composes on the safe level (t1 join 3,
  `only_a_collision_can_end_the_motion`).

No float run is used anywhere. Every number cited is exact or an explicit rational bound.

## 1. The claim, made precise

The task asks to select a renormalized cycle or binding sequence with `beta(Fy) <= beta(y)/mu`,
`mu > 4/3` on the whole selected real rule set, and to combine it with the peak identity and the
visit bounds to produce explicit `M_k`, rational lower bounds tending to infinity, durations at
least `(pi/2) M_k^(3/2) - 2 C0`, and infinitely many actual returns to `R = S` with times
tending to infinity — constructing the cycle rather than inferring `mu` from a static peak bound.

The sharp statement proved here, and the one the notes support, separates two things the task
runs together.

> **(Assembly theorem, conditional).** Fix masses, G, energy `E < 0`, angular momentum `L`,
> floor `d > 0` and a section `S` as in note 41 section 1. Let `P` be a matched-limit
> prescription on the level `(E, L)` satisfying the note 143 section 1 hypotheses (a one-sided
> sequence of infinite edges with actual finite passages, strict clearance including the limiting
> pericentres, and the section 7 sign test or the section 2 nonzero derivative). Choose the
> binding bounds geometrically: `b_i = b_0 mu^(-i)` with rational `b_0 > 0` and rational
> `mu > 1`. Then there is a **single real orbit** `x(t)`, `t >= 0`, whose `i`-th trip has
> binding `beta_i in I_i`, `I_i` inside `(0, b_i)`, hence peak
> `M_i > 3 / (4 b_i) = (3 / (4 b_0)) mu^i`; its `i`-th trip lasts
> `D_i >= (pi/2) M_i^(3/2) - 2 C0`; the orbit returns to `R = S` at the end of every trip; and
> the return times tend to infinity. So the orbit has infinitely many returns (O1), peaks going
> to infinity with explicit rational lower bounds (O2), and passages — including changes of
> binary — with durations going to infinity (O3's time part).

Two parts of the task's wording are **not** met and are marked open in section 7: the orbit's
start is not shown rational (that is o7 / `b4-a-admission`, residual r11); and the *dynamical*
contraction `beta(Fy) <= beta(y)/mu` on an invariant rule set is not supplied by the notes
(section 6). The assembly needs only the chosen binding sequence, not that contraction.

## 2. Setting: visits, peaks, bindings, and the selected rule set

Use relative Jacobi variables of note 41: `q, u` for a pair, `Y, V` for the third relative to
the pair centre, `R = |Y|`, `e = Y/R`, `v = R'`, `h = Y x V`, `s = q x u`, `L = n s + f h`,
with `n, f` the reduced masses. Write `S1` for the section radius (the task's `S`; kept as `S`
below). A **visit** is a connected interval with a fixed strictly nearest pair and `R > S`; it
has one maximum, the **peak** `M`; its **binding** at the maximum is `beta = 1/M - h^2/(2M^2)`
(J-bind). Every visit satisfies the `R''` window of note 41 section 1,

    -2/R^2 <= v' <= -1/(2 R^2),                                       (H)

which is the hypothesis H of the o2 leaf.

The **prescription** `P` is that of note 143: a one-sided sequence of infinite edges `e_i` of
note 92 with outgoing and incoming states `p_i, q_i`; closed binding intervals `I_i = [l_i,u_i]`
inside `(0, b_i)`; the finite passages `P_i` from `q_i` to `p_{i+1}` in the prescribed
transverse branch, with all gaps strictly above `d` (J-clear); and the section 7 sign test (or
the section 2 nonzero derivative). Note 143 section 3 chooses the `b_i` as *upper bounds*,
"each restricted by just two adjacent passages and its own edge", and stresses "no uniformity in
`i` is needed"; section 7 adds that there is no lower bound on the ratio of successive binding
scales. We use this freedom: the **selected rule set** is `P` with the bounds refined to
`b_i := min(b_i^old, b_0 mu^(-i))`.

## 3. The peak identity and the visit bounds

**Peak identity (o6, on J-bind and J-visit).** For every visit, `2 beta M^2 = 2M - h^2` and
`h^2 <= H^2 < S/2 <= M/2`, so

    3/4 <= beta M <= 1,   equivalently   3 / (4 beta) <= M <= 1 / beta.             (P)

*Proof.* o6 Proposition 1: `2 beta M^2 = 2M - h^2`; `h^2 >= 0` gives `beta M <= 1`; `h^2 <= H^2`
with `M >= S > 2 H^2` gives `2 beta M^2 >= 3M/2`, i.e. `beta M >= 3/4`. The program checks the
lower half in `the_peak_is_at_least_three_quarters_over_the_binding`; the upper half `beta M <= 1`
is the one-line `h^2 >= 0` step (o6 `the_binding_is_at_most_one_over_the_peak`), not rechecked
here. []

Consequently, if `beta < b_i` then `M > 3 / (4 b_i)`
(program `the_peak_is_at_least_three_quarters_over_the_binding_bound`: `4 b_i M > 3`).

**Visit bounds (o2, on (H)).** A visit of peak `M` lasts at least `2 c1 M^(3/2) - 2 C0`, with
`c1 = pi/4` and `C0 = (pi sqrt2 / 2) S^(3/2)` (J-o2, the o2 leaf items 1 and 2; its hypothesis H
is (H) above). Writing `c2 = pi/2` for the upper constant, `2 c1 = pi/2 = c2`. In rational
surrogates (`pi >= 3`, `pi sqrt2 / 2 <= 5/2`, program `the_o2_bound_with_rational_surrogates`),

    D >= (3/2) M^(3/2) - 5 S^(3/2).                                                   (D)

## 4. The renormalized binding selection

The task's "renormalized cycle or binding sequence" is realised as follows.

**Choice of sequence.** Put `b_i = b_0 mu^(-i)`, `b_0 > 0` rational, `mu > 1` rational. This is
admissible: note 143 section 3 only requires each `b_i` to be *small enough* for its edge and
its two adjacent passages, and such a requirement is an upper bound, so replacing `b_i^old` by
`min(b_i^old, b_0 mu^(-i))` keeps every constraint (the same "take the minimum" step as o6
Corollary 2). The recusion of note 143 section 3 then closes with these bounds, and its section
4 fixed point gives one orbit whose bindings lie in `I_i` inside `(0, b_i)` (J-orbit).

**Why this is a "renormalization" and not a static peak bound.** Each trip index is scaled once:
the binding bound is divided by `mu` at every step. The peaks grow by the *same* geometric ratio
because of (P): `M_i > 3/(4 b_i) = (3/(4 b_0)) mu^i`. The explicit lower bound
`(3/(4 b_0)) mu^i` is rational whenever `b_0, mu` are rational, and it is read off the chosen
sequence and the orbit's own binding — it is **not** inferred from a static bound `M(Fy) >=
lambda M(y)` assumed on a rule set. This is exactly the task's instruction to construct the
sequence rather than infer `mu` from static peak bounds.

**What a genuine cycle would need.** For the semialgebraic rule route of
[r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) section 6 one needs a map `F` and an
invariant set `N` on which the *realized* bindings contract: `beta(F y) <= beta(y)/mu`,
`mu > 4/3`. Then `M(Fy) >= (3 mu / 4) M(y)` with `lambda = 3 mu / 4 > 1` (program
`binding_contraction_gives_peak_growth` and `a_contraction_rate_above_four_thirds_...`). The
matched-limit notes give such a map only in the **periodic-up-to-isometry** case (note 143
section 6): the edge sequence is `g^i(e_0)` for an isometry `g` preserving `L` and the level,
and an isometry preserves the binding, so `beta_{i+1} = beta_i` and `mu = 1 < 4/3`. A ratio
`mu > 4/3` would need a *scaling* renormalization, not an isometry; note 143 section 7 states
plainly that no such ratio bound is available. Section 6 states the exact residual.

## 5. Assembly: peaks, durations, returns, times

Take the orbit of section 4 (J-orbit). Let `beta_i in I_i`, `M_i` its peak, `D_i` its duration,
and `t_i = D_1 + G_1 + ... + D_i + G_i` the return-to-`S` times (with `G_i >= 1` the passage
times of note 92).

1. **Peaks (O2, residual r10, r13).** `beta_i < b_i = b_0 mu^(-i)`, so by (P)
   `M_i > 3/(4 b_i) = (3/(4 b_0)) mu^i`. These are explicit rational lower bounds. They tend to
   infinity: the row `(3/(4 b_0)) mu^i` has no finite upper bound for `mu > 1` (Archimedes;
   program `the_peaks_grow_at_least_geometrically` and `no_finite_bound_holds_on_the_peaks`).
   The weaker linear form `M_i >= M_0 (1 + i (mu-1))` is the Bernoulli step
   (`one_step_of_the_bernoulli_bound`, `the_peaks_grow_at_least_linearly`).
2. **Durations (O3, residual r16).** Each trip is a visit under (H) (note 41 section 1, J-visit
   and J-clear), so by J-o2 `D_i >= (pi/2) M_i^(3/2) - 2 C0`, and by (D) `D_i >= (3/2)
   M_i^(3/2) - 5 S^(3/2)`.
3. **Infinitely many returns (O1, residual r17).** Each trip ends at `R = S` by J-orbit, and the
   trips are the successive crossings of one orbit, ordered in time (b4-o-oscillatory-real-diagonal
   Theorem B, from J-flow). So there are times `s_i -> infinity` with `R(s_i) = S`: infinitely
   many returns of this orbit. In o1's language, `Ret(S + a)` holds (the diameter is `<= S + a`
   at a return by o1 Claim 1).
4. **Times to infinity (residual r18).** `t_i >= sum_{j<=i} D_j`. Since `D_j >= (pi/2)
   M_j^(3/2) - 2 C0` and `M_j > M_0 mu^j -> infinity`, the durations are unbounded and their sum
   diverges; the program's `the_time_reached_is_a_quadratic_in_the_number_of_trips` (the
   `repeats` induction of r2-g8-o section 4) and `the_time_exceeds_any_bound_after_enough_trips`
   check the sum's divergence from the least trip time. So `t_i -> infinity` and the visit
   intervals fill the future: no Zeno accumulation.
5. **Transitions and pair changes (O3).** The passages `P_i` are the note 143 section 3
   transverse-branch passages, which may use another near pair (note 143 section 1, "allowing
   changes of binary"); they are actual finite passages with all gaps above `d` (J-clear). This is
   O3's "compact transitions including changes of pair", conditional on J-clear and the note 143
   hypotheses.

Together these give the Assembly theorem. Items 3 and 5 with o1's trichotomy give
`limsup R = infinity` and `liminf R <= S`: the orbit is unbounded and does not escape.

## 6. The contraction residual, stated exactly

The task names a "specific contraction residual". Here is its exact status.

**What is proved.** A binding contraction `beta(Fy) <= beta(y)/mu` with `mu > 4/3` on an
invariant rule set `N` implies peak growth `M(Fy) >= lambda M(y)`, `lambda = 3 mu / 4 > 1`
(program `binding_contraction_gives_peak_growth`; r2-g8-o section 6), hence the whole rule
induction of r2-g8-o Theorem 1 (returns, no escape, peaks, times). So the contraction would be a
*sufficient* input.

**What is not proved, and why.** The matched-limit construction does **not** supply it.

- The realized bindings satisfy only `beta_i < b_i` (each in its own interval), not
  `beta_{i+1} <= beta_i/mu`. Note 143 section 4 gives the bindings in fixed compact intervals
  `I_i` inside `(0, b_i)`; there is no relation between consecutive realized bindings, and note
  143 section 7 states there is no lower bound on their ratio.
- The only cycle the notes exhibit, note 143 section 6, is periodic up to an **isometry**
  preserving `L`, which preserves the binding: `beta_{i+1} = beta_i`, `mu = 1`.
- A ratio `mu > 4/3` therefore requires a scaling renormalization the notes do not provide.
  Constructing it would be a new dynamical theorem (a hyperbolic renormalization of the parabolic
  passage), not a consequence of notes 41/142/143.

**Consequence for the residual.** The residual `o-oscillatory-r22` is: *does the oscillatory
orbit admit an invariant real rule set `N` with `beta(Fy) <= beta(y)/mu`, `mu > 4/3`?* This is
equivalent, via o6, to the peak-growth hypothesis (N3) of r2-g8-o. It is **not implied** by the
matched-limit hypotheses (note 143 section 7), and it is **not needed** for the O1/O2/O3
assembly, which needs only the chosen binding sequence of section 4. So this leaf closes the
assembly and sharpens the residual; it does not close the residual. It is not treated as closure
of any refuted parent.

## 7. Residual ID coverage

| Residual | Content | Where |
| --- | --- | --- |
| o-oscillatory-r9 | peak identity assembly `3/(4 beta) <= M <= 1/beta`, and `beta < b_i => M > 3/(4 b_i)` | section 3; program `the_peak_is_at_least_three_quarters_over_the_binding`, `..._binding_bound` |
| o-oscillatory-r10 | the explicit sequence `M_i > (3/(4 b_0)) mu^i` | section 5 item 1; `the_peaks_grow_at_least_geometrically` |
| o-oscillatory-r13 | rational lower bounds tending to infinity | section 4 and 5 item 1; `no_finite_bound_holds_on_the_peaks` |
| o-oscillatory-r16 | durations `>= (pi/2) M_i^(3/2) - 2 C0` | section 3 and 5 item 2; `a_trip_lasts_at_least_the_o2_lower_bound`, `the_o2_bound_with_rational_surrogates` |
| o-oscillatory-r17 | infinitely many returns to `R = S` | section 5 item 3 |
| o-oscillatory-r18 | return times `t_i -> infinity` | section 5 item 4; `the_time_reached_is_a_quadratic...`, `the_time_exceeds_any_bound_after_enough_trips` |
| o-oscillatory-r22 | the selected binding/contraction step | sections 4 and 6; `binding_contraction_gives_peak_growth` (assembly needs only the sequence) |

## 8. What is shown, and what remains

**Shown (conditional on J-orbit, J-clear, J-o2, J-flow, and the o6/o2 inputs).**

- The assembly theorem of section 1: one real orbit with bindings `beta_i < b_0 mu^(-i)`, peaks
  `M_i > (3/(4 b_0)) mu^i -> infinity`, durations `>= (pi/2) M_i^(3/2) - 2 C0`, infinitely many
  returns to `R = S`, and return times `t_i -> infinity` (sections 3 to 5).
- The contraction implication `mu > 4/3 => lambda = 3 mu / 4 > 1` (section 6).
- That the matched-limit construction supplies the chosen binding *sequence*, but not a
  *dynamical* contraction (section 6), so the task's warning is confirmed rather than side-stepped.

**Not shown (open, each with the exact place it blocks).**

- **The note 143 hypotheses themselves** (J-orbit, J-clear, and the section 7 sign test / section
  2 derivative): the existence of the matched edge sequence with actual finite passages and
  strict clearance is the open content of the matched-limit route, not discharged here. It is the
  same gap left open by b4-o-oscillatory-real-notes143 (its J10, J11) and
  r2-g8-o-finite-cycle-rule (its CS).
- **The rational start (residual r11).** The orbit's start is not shown rational; note 143
  section 7 says the fraction approximation "does not place a fraction on the infinite orbit" and
  "the new infinite orbit need not be that orbit". That is o7 and `b4-a-admission`, not this leaf.
- **The dynamical contraction (residual r22).** As in section 6: not implied by the notes, not
  needed for the assembly, open.
- **The wrong-side tangency and the infinite-gap case.** Inherited from o8 (its W2 and case (b));
  not addressed here, and they do not affect the assembly, which is stated per index.

Interface to H: none. The O group is outside subtree H; no polar band, invariant circle or H-side
input is used. Where O meets the `(UG)`/P-type alternative it is left to the P group (o8
Corollary B1); where it needs transversality it is left to O3.

**Status: proved-conditional.** The assembly is shown from the named read joins and the o6/o2
inputs; the note 143 hypotheses and the dynamical contraction stay open. `strict_closed = false`.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-real-peak-assembly.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-real-peak-assembly.chem.py
```

First command: runs, prints the four `@main` lines above, and ends
`not finished (16 theorems; resting 5 on sorry, 10 on assumptions)`.
Second command lists exactly five named sorries: `the_binding_at_the_peak` (J-bind),
`the_visit_hypotheses` (J-visit), `a_trip_lasts_at_least_the_o2_lower_bound` (J-o2),
`the_matched_limit_orbit` (J-orbit), `the_flow_and_group_law` (J-flow). `ruff check` passes on
the file. No float run is used. `general_theorem.chem.py` was not touched, so its `--sorries` is
unchanged and was not run; full checks belong to the final judge.
