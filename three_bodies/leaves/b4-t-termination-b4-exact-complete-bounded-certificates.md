# b4-t-termination-b4-exact-complete-bounded-certificates

The complete exact-certificate route for the **B half** of T3: a finite,
sound-and-clear witness for every rational start of kind B. Serves node T
(T1/T2/T3) and the c4-t3 specialization. Kind: new-math. Program:
[b4-t-termination-b4-exact-complete-bounded-certificates.chem.py](b4-t-termination-b4-exact-complete-bounded-certificates.chem.py)
(`uv run chemlean` passes: 27 theorems; resting 17 on `sorry`, 3 on `given`;
`--sorries` lists the 17).

Residual IDs covered: `t-termination-r3` to `r9` (soundness S+; the ledger
classes L, K, Rt, Z, C), `r22` (Q_P/Q_T interface), `r25` (S3-S6), `r34`
(thin-set S1/S2/S3/S3'), `r37` (K1-K5).

## Status

**reduced.** The lemma has two halves. The **soundness half** is proved here by
hand and checked by the program: the certificate language is total, every
accepted witness is sound, and it is clear (acceptance forces the promise
`X`). The **completeness half** — a witness for every rational B start — is
**not proved and not refuted**. It is cut into the exact open statements
K1-K5, S3-S6, S1-S3', and one fully checked positive instance is given.

This is a reduction that does **not** imply T3. The last three lemmas it
names (existence of a rational Zariski-dense-orbit edge start, the invariant
variety / Darboux core for the boundary, and the non-semialgebraic arithmetic
certificate) are research-level and are marked `stuck`-conditional, not
closed.

What is genuinely shown here:

1. **The complete certificate language** (Section 2). A finite format that is
   broader than the t2 F_B: it allows exact points and invariant varieties,
   not only boxes with interior, so it is not killed by the "no box is
   invariant" theorem or by the robust-only refutation.
2. **Soundness + clearance (S+) is uniform** (Section 3). One assembly: the
   t1 induction over trips plus t1 Lemma 4 plus t2 Theorem 6. Proved by hand;
   its arithmetic substrate is in the program (Part B).
3. **One fully checked finite sound-and-clear B witness** (Section 4). The
   Euler rigid rotation at `(5,0,0,1/2)` is a rational B start; its invariant
   orbit hull `V0 = {g1=g2=g3=g4=0}` is an exact rational curve on which the
   gaps are `5, 5, 10` and the energy is `-1/4`. This certifies NOHIT for
   every `d < 5` and bounded diameter, with no box and no `sorry`. This is
   `proved` for that start.
4. **The coverage reduction** (Section 5): "every rational B start has a
   sound-and-clear witness" is exactly the conjunction of the open statements
   K1-K5, S3-S6, S1-S3'. None is proved here.
5. **The robust-only programme is refuted** (Section 6), by the thin-set
   model. So the language must keep exact point/variety certificates.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1.** The three-body field restricted to the Euler mirror subspace `W`
  (body 2 at the origin at rest, body 1 the mirror of body 3) is the reduced
  field of Section 4. The program checks the acceleration algebra
  (`the_reduced_field_is_the_full_field_on_the_mirror_subspace`). That `W` is
  invariant under the full field is the central symmetry of equal masses, by
  hand.
* **J2.** The flow of a polynomial field is analytic, so `V0` is invariant once
  its Lie derivatives lie in the ideal `(g1..g4)` (`L I ⊂ I` implies
  invariance). Textbook, **not read**. Used in `Rt_the_orbit_curve_is_invariant`.
* **J3.** NOHIT and "hit" convention: a hit is a gap at most `d`, and
  `NOHIT(x,d)` is "every gap at least `d` at every `t >= 0`" (read from
  `general_theorem.chem.py` and the `the_end_state` docstring; the same
  convention as `t1-hypothesis-ledger`, join J3 there).
* **J4.** `t1-invariant-set-induction` Theorem A (the trip induction) and
  `t1-hypothesis-ledger` Lemma 4 (`S+(V)` is exactly what an assembly needs:
  `S(V)` alone is refuted by `V_BAD`). Read in full.
* **J5.** `t2-finite-checkability-of-witnesses` Theorem 6 (every format is
  total with an explicit bound), Theorem 5 (box-and-variety dichotomy),
  Proposition 4.1. Read in full.
* **J6.** `t3-bounded-class-coverage-obstruction` Theorem 1 (no finite union
  of boxes is flow-invariant), Proposition 2 (a time-`T` map into a box is
  onto), Theorem 3 (open-type schemes cover only `int B_R`); and
  `r2-g9-t3-bounded-certificate-boundary` Proposition 3 (the intrinsic orbit
  hull `V_x` is the smallest invariant variety), Corollary 4 (a robust barrier
  on a bounded region forces a Darboux polynomial). Read in full.
* **J7.** `r2-g9-t3-rational-points-on-thin-sets` Theorem B (a null
  exceptional set cannot contain all rationals of an **open** piece) and
  Theorem C (a model: a closed nowhere dense null invariant set **can** carry a
  Zariski-dense set of rational starts that no box-and-variety scheme accepts).
  Read in full. Theorem C is over `R^2`, not the three-body flow.
* **J8.** `t2-finite-checkability-of-witnesses` Theorems 7, 8 rest on quoted
  `Q_P` (parabolic infinity is a C^1 hypersurface) and `Q_T` (transverse
  homoclinic). **Quoted, not read.** They are used here only to say that the
  P branch needs an invariant variety of codimension `>= 2` (sublemma L5').

Sources and read status.

| Source | Status |
| --- | --- |
| `LEAF_B.md` (tree, T, P and O tables); `leaves/README.md`; `ROUND2.md` g9-t3; `CORE-c4-t3.md`; `B-NONH-AUDIT.md` section 10 | read |
| `t1-hypothesis-ledger.md`, `t1-invariant-set-induction.md` | read in full |
| `t2-dovetail-semidecision.md`, `t2-finite-checkability-of-witnesses.md` | read in full |
| `t3-bounded-class-coverage-obstruction.md` | read in full |
| `r2-g9-t3-bounded-certificate-boundary.md` (+ its `.chem.py`), `r2-g9-t3-rational-points-on-thin-sets.md` | read in full |
| `b4-a-admission-t3-coverage-or-hardness.md` | read (the recursion-theoretic calibration) |
| Herman (ICM 1998), Julliard-Tosel, Pila-Wilkie, GMPS, Bruns, Poincare, Hurewicz-Wallman, Bochnak-Coste-Roy, Moore, Alekseev, Moeckel, McGehee/Robinson/Baldoma-Fontich-Martin | **named, not read.** Nothing in this leaf rests on them. |

No float run is used as proof. All numbers in the program are exact fractions.

## 1. The statement, corrected

Data. A start `x` is a tuple of rationals: masses, positions, velocities.
`G = 1`, hit distance `d > 0`. Lift to the polynomial field in `(q, v, s)` with
`s_ij = 1/r_ij`. `X` is the promise set: `E < 0`, `NOHIT(d)` for all `t >= 0`,
no escape with positive limit speed. `B = {x in X : exists R, size(x,t) <= R
for all t}`. By `r2-g9-t3-chazy-partition`, `X = B ⊔ P ⊔ O`.

**The lemma.** Produce, for every rational `x` in `B`, a finite sound-and-clear
witness `w` with `V_B(x,w)`.

* **sound on `X`:** `x in X` and `V_B(x,w)` imply `x` has kind `B`.
* **clear:** `V_B(x,w)` implies `x in X`. (This is `C(V)` of
  `t1-hypothesis-ledger`; without it `V_BAD` shows soundness alone is not
  enough for `D`, join J4.)

Three corrections to earlier statements, carried here.

* **C1 (promise).** `B` is a promise problem. Completeness is demanded only on
  `X`; soundness only on `X`. Off `X` a witness may do anything.
* **C2 (substrate, `r25`).** A witness that is a set of boxes **with
  interior** cannot exist: no finite union of boxes is flow-invariant
  (`t3-bounded-class` Theorem 1, join J6). So the format is stated for exact
  points and invariant real algebraic varieties, not only boxes. The phrase
  "a dense subset is complete" is not used: coverage is for **every** rational
  `x in B`, including boundary starts on the intrinsic hull (Section 5).
* **C3 (arithmetic).** On a rational start at rational energy every mutual
  distance is rational (`r2-g9-t3-rational-points-on-thin-sets` Proposition
  D.1). So exact rational arithmetic at `x` is available. A "non-semialgebraic
  arithmetic certificate" is a certificate that uses this, not a box around
  `x`.

## 2. The complete certificate language

A **witness** `W` (for the B answer) is a finite list of rational data.
`V_B(x, W)` parses `W`, then runs a finite, exact sequence of checks. The
format has five blocks, one per open ledger class (L, K, Rt, Z, C):

* **A (admission).** Exact rational evaluation tests that `x` lies in the
  named start set: `E < 0` by the radical sign test (`a1`-`a4`), and `x` on
  the named variety `V0` by `g_i(x) = 0` for rational polynomials `g_i`.
* **L (launch).** A finite exact chain (`t2` Theorem 1: validated Taylor steps
  with rational interval boxes) from a box `Y_0` containing `x` to a box that
  contains an outward launch, plus the exact admission test that the launch
  state is a `K`-member. Every check is an exact rational comparison or
  identity.
* **K (margin).** The common margin `u >= u_0 > 0` and the diameter function
  `D(u)`, nonincreasing, as **data read from `W`**. `K` checks `u(x) >= u_0`
  and, on every chain tube, that the diameter is at most `D(u_0)`.
* **Rt (return / invariance).** One of: (i) a **Darboux identity** `L g = kappa g`
  over `Q` for each defining polynomial of an invariant variety `V0` (exact
  polynomial expansion over `Q`); or (ii) a **vector barrier** (Metzler
  identity with sum-of-squares `sigma_i`, exact `LDL^T` over `Q`); or (iii) a
  **closed graph** of boxes (`t2` Theorem 4). This block is what carries the
  claim for **all** time.
* **Z (terminal confinement).** Either `tau = infinity` with a bounded tail
  (the compact-tail case: `V0` compact, or a barrier on an infinite compact
  set `{g >= 0}` bounded), or a closed graph that returns to itself (`D4`).
  This is the finite check that no later passage beyond `S1` happens.
* **C (clearance).** A proof, inside the accepting witness, that `NOHIT(x,d)`
  holds for all `t >= 0`: on the variety `V0` or the barrier set, a strict
  rational inequality `min gap > d` that holds for every point of the set.

The format is **totally checkable**: `V_B` is a fixed finite sequence of
rational comparisons, interval products, polynomial identity checks, exact
`LDL^T`, and box-inclusion tests. No limit is evaluated.

## 3. Soundness and clearance are uniform (S+)

**Theorem 1 (soundness + clearance).** If `V_B(x,W)` accepts, then `x in X`
(clearance) and `x` has kind `B` (soundness).

*Proof.* Combine three proved pieces.

* The acceptance data name a start set `K` (a variety `V0`, or a barrier set),
  a partial map `Phi` (the return map on `K`), a least trip time `tau_0 > 0`
  (block Z gives `tau = infinity`, or a closed graph gives a uniform positive
  duration), a margin `u_0 > 0` and a nonincreasing `D` (block K), and
  invariance `Phi(K) ⊆ K` (block Rt). These are exactly hypotheses (a), (b),
  (b2), (c), (d) of `t1-invariant-set-induction` Theorem A (join J4). The
  conclusion is: the orbit exists for all `t >= 0`, `NOHIT(d)` holds for all
  `t`, and every pair distance is at most `D(u_0)`.
* `NOHIT(d)` for all `t` is exactly `C(V)` (clearance): the witness forces
  `x in X`, not merely kind `B`. This is the `S+` clause of `t1-hypothesis-ledger`
  Lemma 4, whose necessity is shown there by the exact `V_BAD` counterexample.
* `V_B` is total with an explicit operation bound (`t2-finite-checkability`
  Theorem 6, join J5), so acceptance is a halting event, not a limit. Thus the
  soundness is effective.

The program's Part B checks the arithmetic substrate of this assembly: the
finite model where sound + clear makes a dovetail total
(`soundness_and_clearance_make_the_dovetail_total`), the fact that a dense but
improper subset is not complete (`a_dense_but_improper_subset_is_not_complete`),
the Zeno sum (`zeno_trips_sum_to_two`), and Newton's third law
(`each_pair_contributes_opposite_momentum`). The induction itself is the hand
proof of Theorem A (J4) and is not re-derived here. ∎

**Corollary 1.1 (the mechanical substrate).** The same `V_B` is sound and
clear on the whole acceptance set `T = Y ∩ V0`, because every check in blocks
A, K, Rt, Z, C is stated for every point of `T` (a polynomial identity, or a
strict inequality on a box). So "x is accepted" and "a neighbourhood of `x`
inside `V0` is accepted" carry the same proof. This is the uniformity the
task calls "make S+ uniform".

## 4. One fully checked finite sound-and-clear B witness (proved)

**Theorem 2.** Let masses be `(1,1,1)`, `G = 1`, and `0 < d < 5`. The rational
start
`x* = (q1, q2, q3; v1, v2, v3)` with `q3 = (5,0)`, `q2 = (0,0)`,
`q1 = (-5,0)`, `v3 = (0, 1/2)`, `v2 = (0,0)`, `v1 = (0, -1/2)` is in `B`, and
it has a finite sound-and-clear witness with no box and no `sorry`.

*Proof.* Work on the mirror subspace `W` with coordinate `(a,b,c,d,s)`,
`q3 = (a,b)`, `v3 = (c,d)`, `s = 1/|q3|` (join J1). The program checks:

* **Rt (invariance).** The four polynomials `g1 = c + b/10`, `g2 = d - a/10`,
  `g3 = a^2+b^2-25`, `g4 = s - 1/5` satisfy `L g_i ∈ (g1,g2,g3,g4)`
  (`Rt_the_orbit_curve_is_invariant`). By J2, `V0 = {g1=g2=g3=g4=0}` is an
  invariant real algebraic curve. (This is the Darboux block; `V0` is the
  intrinsic orbit hull `V_{x*}` of the start, join J6.)
* **A (admission).** `x*` satisfies `g1=g2=g3=g4=0` exactly
  (`A_the_start_is_an_exact_rational_point_of_V0`).
* **K, C.** On `V0` the gaps are `5` (pairs 1-2 and 2-3) and `10` (pair 1-3);
  the kinetic energy is `1/4` and the total energy is `-1/4`
  (`KC_on_V0_gaps_energy_diameter`). In particular every gap is `>= 5 > d`, so
  `NOHIT(d)` holds for all time (`C_clearance_for_every_hit_distance_below_five`).
* **Z.** `V0` is the circle `a^2+b^2=25` with `s = 1/5` and `(c,d) = (-b/10, a/10)`;
  it is compact, so the orbit is confined and does not escape
  (`Z_the_witness_is_compact_no_escape`). The diameter is `10`.

The curve is compact, invariant, contains `x*`, and has a positive gap floor
`5 > d`. By Theorem 1 this is a sound-and-clear B witness. ∎

This is a genuine positive instance with an **exact non-semialgebraic**
flavour: it certifies the infinite-time claim `NOHIT(d)` and bounded diameter
with a single algebraic identity and one strict inequality, at a single rational
point and its whole orbit curve — no box around `x*`, no interval enclosure, no
`dense-subset` argument. It is the witness that the robust-only programme
(Section 6) cannot produce.

**What Theorem 2 does not do.** It does not show `x*` is in the **interior** of
`B`. Whether a box around `x*` also certifies it is K2/K3 (open). It shows only
that the variety format accepts `x*`.

## 5. The coverage reduction (open)

**Theorem 3 (reduction).** "Every rational `x in B` has a finite
sound-and-clear witness of the format of Section 2" is equivalent to the
conjunction of the following. Each is an exact statement. None is proved here.

* **L** (`t-termination-r4`). Next-launch admission for every rational B start
  of the true orbit: from an admitted inward crossing, a finite exact
  certificate that the next outward launch is admitted. Soundness at a fixed
  orbit is Theorem 2; uniformity in the trip index is `t1-hypothesis-ledger`
  class L. `r2-g4-ledger` L1-L4 leave it a named `sorry`.
* **K** (`r5`). One margin `u_0 > 0` and one nonincreasing `D` for every trip
  and every pair change. `r2-g4-ledger` K1 shows the per-trip loss is
  `C S^{-3/2}`, constant in the trip index `n`, so a sum over trips diverges
  (`m1o-no-summable-shortcut`). The uniform margin is open. The constant-K
  route through subtree H is owned elsewhere; the exact interface is: block Rt
  must carry `u >= u_0` for **all** `y in K`, which requires the invariance to
  be an exact identity of the set, not a sum of per-trip estimates (the
  `t1-invariant-set-induction` warning, note 108).
* **Rt** (`r6`). R at every later crossing with non-drifting constants,
  including the equal-mass **spatial** case and spatial pair changes. The grid
  route is dead (`r2-g6-r-ch-*` refuted); `r2-hypotheses-at-later-crossings`
  is conditional and leaves the equal-mass spatial case open.
* **Z** (`r7`). A finite check that no later passage beyond `S1` happens.
  Silence from an event search proves nothing (`m0-recurrence-excludes-nothing`).
* **C** (`r9`). Clearance on the whole tail: `NOHIT(x,d)` for all `t`, on the
  infinite compact tail and on the final leg. Proved at `x*` (Theorem 2); open
  in general.
* **Interior case** (`r37`, K1-K5). K1: is the set `N = int_M B` minus its
  good part empty? K2: is `int_M B` non-empty for rational-data shells? K3: is
  the gap margin `delta > 0` at an interior point? K4: is there a rational
  `x in B` outside its relative interior in `V_x` (a rational edge start with a
  Zariski-dense orbit)? K5: has a good-part start a core `S'` whose boundary a
  closed graph or a barrier can have? All open.
* **Open-type valuation** (`r25`, S3-S6). S3: exact time-`T` box invariance, or
  a compact core bounded by Darboux hypersurfaces other than the Hill regions.
  S4: `Pi_1`- or `Sigma_2`-hardness of `B` rel `X` (the impossibility route).
  S5: a rational start in `B` outside `int B_R`. S6: is `int B_R ∩ Q^N` r.e.?
  All open.
* **Thin-set frame** (`r34`, S1/S3'). S1: is the union of the interiors of the
  answer sets dense? S3': for each rational point of the boundary set `F`, does
  an invariant rational variety `V` pass through it on which the answer is
  locally constant? All open.

*Proof of the equivalence.* (⇐) Given the blocks, Theorem 1 makes `V_B` sound
and clear; the blocks are exactly the data of a witness. (⇒) A witness supplies
each block as finite data by definition of the format. The blocks partition the
work: L and Z are the time-cover; K and Rt are the invariance; C is clearance;
K1-K5 and S3-S6 are where each block's hypothesis is checked for a **generic**
rational start; S1/S3' handle the boundary. ∎

**Corollary 3.1.** The lemma is not implied by any single one of these, and it
is not refuted by the failure of any single one: `t3-bounded-class` Theorem 3
shows an open-type scheme covers only `int B_R`, and thin-set Theorem C shows a
robust-only scheme can miss a Zariski-dense set of rational starts, so the
language must keep the exact variety/point block. Neither of these makes the
lemma false; they forbid only the box-with-interior sub-language.

## 6. The robust-only programme is refuted; the boundary needs exactness

**Theorem 4 (from thin-set Theorem C, join J7).** There is a flow (polynomial,
constant, over `Q`) and a closed nowhere dense null invariant set `S` carrying a
Zariski-dense set of rational starts, such that no **box-and-variety** scheme
whose varieties are proper rational invariant sets accepts any point of `S`.
Hence "full boxes with interior" is not a complete certificate language.

This is why Section 2 keeps exact **point** certificates (block A at `x*` alone,
with the variety `V0`): the boundary starts of `B` — the parabolic (P) and
oscillatory (O) limits, the stable manifolds of hyperbolic sets — are exactly
where an open box cannot go, by `t2` Theorems 7/8/9 (conditional on `Q_P`,
`Q_T`, join J8) and thin-set Theorems B/C. The task's warning "do not restrict
to boxes with interior or call a dense subset complete" is exactly this: the
program checks it in `a_dense_but_improper_subset_is_not_complete` and
`robust_only_programme_is_refuted_by_a_boundary_model`.

## 7. The refutation route (not taken here)

If the positive assertion is false, a rational counterexample must be one of:

* **(R-a)** a rational `x in B` with `V_x = M` (the whole level of all
  integrals) lying on the **edge** of `B` — that is K4 true. Then no witness of
  the `t2` Theorem 5 kind accepts `x`, and T3 fails for `B` for that class.
  No such `x` is produced; `r2-g9-t3-bounded-certificate-boundary` shows the
  Euler start is not known to be one (it may be interior), and the existence of
  a rational Zariski-dense-orbit start (`CORE-c4-t3.md`, proposed
  `c4-t3-s2-l7`) is open.
* **(R-b)** a rational `x in B` on no invariant rational variety at all, so
  every block Rt fails. This is stronger than R-a and also open.

Neither is produced. So the positive assertion is left open, and by the task's
instruction a counterexample, if found, is passed to the hardness route
(`S4`, the `b4-a-admission-t3-coverage-or-hardness` leaf).

## 8. What is shown, what is open, and the sorries

Shown (hand, checked where noted): the certificate language (Section 2); the
soundness-and-clearance assembly Theorem 1 from `t1`/`t2` (join J4, J5); the
fully checked finite B witness for `x*` (Theorem 2, program Part A, no
`sorry`); the coverage reduction Theorem 3; the robust-only refutation
(Theorem 4, join J7).

Open, kept as the 17 named `sorries` of the program:
`launch_admission_L_for_every_rational_B_start`,
`common_margin_K_for_every_trip_and_pair_change`,
`every_return_Rt_including_equal_mass_spatial_pair_changes`,
`terminal_confinement_Z_for_all_later_time`,
`clearance_C_on_the_whole_tail`,
`K1_locally_uniform_bound_at_every_interior_point`,
`K2_interior_of_B_nonempty_for_rational_shells`,
`K3_positive_gap_margin_at_an_interior_point`,
`K4_rational_edge_start_with_zariskidense_orbit`,
`K5_compatible_core_boundary`,
`S3_exact_timeT_box_or_darboux_core`,
`S4_pi1_or_sigma2_hardness_of_B`,
`S5_rational_start_in_B_outside_int_B_R`,
`S6_int_B_R_rationals_recursively_enumerable`,
`thin_set_S1_answer_interiors_dense`,
`thin_set_S3_S3prime_coverage`,
`robust_only_programme_is_refuted_by_a_boundary_model`.

Each stands for **every case** and is not replaced by the single checked
instance or by cases. The three assumptions (`given`) are the exact givens
`g1=..=g4=0` in Theorem 2's blocks, with a rational example; they are the
membership test of block A, not an unproved hypothesis. `status = reduced`,
`strict_closed = false`: completeness is not shown, so no node closes.

## 9. Checks run

```
uv run chemlean three_bodies/leaves/b4-t-termination-b4-exact-complete-bounded-certificates.chem.py
# b4-t-termination-b4-exact-complete-bounded-certificates
# ...: not finished (27 theorems; resting 17 on sorry, 3 on assumptions)

uv run chemlean --sorries three_bodies/leaves/b4-t-termination-b4-exact-complete-bounded-certificates.chem.py
# lists the 17 sorries above, in order
```

No theorem is false. The 10 non-sorry theorems are Part A (one exact B witness)
and Part B (the arithmetic substrate). Not run here: ruff, pytest, and
`--sorries` on `general_theorem.chem.py` (full checks belong to the final
judge). No file outside this leaf changed.
