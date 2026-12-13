# b4-a-admission-invariant-set-k

Serves node A (residual `a-admission-r9`, invariant-set admission K5/t1) of `LEAF_B.md`.
Kind: impossibility, with the corrected statement. Program:
`b4-a-admission-invariant-set-k.chem.py` (10 theorems: 8 shown, 2 on `sorry`; `--sorries`
lists the pair).

**Status: reduced** (the robust no-go is *proved conditional* on the single named textbook theorem
`J-LIOUVILLE`; the claim **as posed** is reduced to the H/H-bd boundary question). The task
(`a-admission-r9`) is to decide the invariant-set admission for the tail: either build an explicit
compact `K` given by rational inequalities,
containing a rational start, with `Phi(K) subset K` decidable and true for all `t >= 0`; or
record that no such finite robust `K` exists.

This leaf **attacks the claim itself and corrects the previous attempt**. The previous attempt
(kept in the workflow record) decided the *robust strict* reading, `Phi(K) subset int K`, and
called that "r9 decided". But the claim is **non-strict**: `Phi(K) subset K`. The robust reading
is a different, easier statement. This leaf proves three things and states the exact obstruction.

1. **Theorem N (robust no-go), now a complete proof modulo one named textbook theorem.** A compact
   `Gamma` with `F(Gamma) subset int Gamma` is impossible. The two bookkeeping steps are the
   program's theorems; the two set facts (J4a, J4b) and **Lemma 3 (noncompact components)** are
   proved by hand here, so K5's join J3 is discharged. The **only** deep input left is
   `J-LIOUVILLE` (the Poincaré map keeps the flux measure), one named `sorry`. Sorries drop
   from three to two.
2. **Lemma T (escalation to the non-strict claim), new.** For the claim as posed,
   `F(K) subset K` with `K` closed forces `F(int K) = int K` and `F(boundary K) subset boundary K`,
   and `boundary K` is nonempty. So the non-strict claim does **not** escape the no-go by being
   weaker: it forces an exactly invariant boundary of positive codimension.
3. **Theorem 2 (dichotomy; the precise obstruction).** A `K` for the claim as posed is of exactly
   one of two kinds: **measure-zero** (`int K = empty`: it must be an exact invariant object, the
   H route), or with an **exactly invariant semialgebraic boundary** (the tight format,
   `b4-a-admission-tight-invariant-admission`, whose existence for the starts of `D` is the open
   H-bd). Flux preservation rules out neither. So the robust impossibility is sharp, and r9 as
   posed is **reduced** to H-bd / the algebraic-invariant-boundary question, not closed.

Strict closure is **not** claimed: `J-LIOUVILLE` is a named external theorem, not re-proved, and
the non-strict branch is open (H). No case is dropped; the H dependency is an interface only.

## What the previous attempt missed (D0)

The previous leaf's sections 3 to 5 decided the statement with `F(Gamma)` inside the **interior**
of `Gamma` (K5 C3, strict). Its own section 4 lists the non-strict case as "not ruled out", but it
then reports the residual decided by impossibility. That conflation is the defect: for the claim
`Phi(K) subset K` (non-strict) the interior argument does not apply, and the object that survives —
an exactly invariant boundary — is exactly where the real work sits. This leaf separates the two
readings and makes the boundary-invariance forced (Lemma T), so the boundary branch is not an
escape hatch but a derivable obligation.

## Joins made by reading, and sources

Named `sorry` in the program (the unshown steps):

* **J-LIOUVILLE.** The Hamiltonian flow keeps the phase volume (Liouville); the first-return map
  `F` of a transversal section keeps the induced flux measure `nu`; `nu` is positive on nonempty
  open sets and finite on compacta; `F` is injective and a local diffeomorphism at an outward
  crossing. Textbook; **not read here**. The one deep input.

* **J-TAIL.** The all-time tail floor is `M0.RADIUS_ALL_TIME` / `S2.FLOOR_TAIL`, the H interface.
  Named, not proved.

Proved by hand here (no program checks them, but they are shown, not assumed):

* **Lemma 3 (noncompact components).** Section 2. This discharges K5's join J3.
* **J4a.** An open subset of `Sigma'` of `nu`-measure zero is empty (`nu` positive on open sets).
  Section 3.
* **J4b.** A nonempty compact open subset of the manifold `Sigma'` is a finite union of compact
  components. Section 3.
* **Lemma T (escalation).** Section 5. Uses only that `F` is an open map (local diffeomorphism),
  `F` injective, and `nu` preserved.

Elementary/structural facts used (stated, from the setting):

* **J-SEC.** `Sigma'` is a smooth manifold (locally connected); `F` is a local diffeomorphism at an
  outward crossing (implicit function theorem), hence an open map. Same join as K5 J4 / c1-c3
  J-SEC.
* **J-ALG.** A set given by rational inequalities is semialgebraic over `Q`; its boundary is
  semialgebraic over `Q` and lower-dimensional, hence `nu`-null. Elementary.

Sources:

| Source | Status |
| --- | --- |
| `LEAF_B.md` (D, Q, B, node A, M0, M1, S1, S2) | read |
| `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | read |
| `r2-g4-ledger-K5-invariant-set-closure-decidable.md` and `.chem.py` | read in full |
| `t1-invariant-set-induction.md` | read in full |
| `CORE-c1-drift.md` | read in full |
| `b4-a-admission-tight-invariant-admission.md` | read in full |
| `c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md` | head read (Theorem C3 items A to E) |
| `c4-t3-s2-l2-finitely-many-invariant-hypersurfaces.md` | head read (status, setting) |
| `c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md` | status read |
| `m0-tail-spin-floor.md`, `b4-a-admission-tail-spin-floor.md`, `b4-a-admission-tail-spin-boundary.md`, `b4-a-admission-invariant-circle.md`, `c1-b5-certified-invariant-circle-encloses-start.md` | header/status read (interfaces only) |
| `B-NONH-AUDIT.md` section 2 (a-admission, r9) | read |
| Liouville, Poincaré return map, invariance of domain | **not read**, textbook, Joins J-LIOUVILLE / J4b |

No float run. No outside paper. Nothing rests on a source only quoted.

## 1. Setting and the claim

Fix masses `m_i` in `Q_{>0}`, `G = 1`, hit distance `d` in `Q_{>0}`, and a rational energy level
`E < 0`. Phase space is `P = { sum m_i q_i = 0, sum m_i v_i = 0 }`; the flow `phi_t` is defined on
the regular part `P_reg = { all pair gaps > 0 }`. `M = M_E = { H = E } ∩ P` is invariant and
codimension one.

For a far-body label `k` let `rho_k(z) = |Y_k(z)| - S`, where `Y_k` is the Jacobi position of the
far body relative to the inner pair and `S > 0` is the launch radius. Let
`Sigma_k = { rho_k = 0 } ∩ { rho_k-dot > 0 }` and `Sigma' = union_k (Sigma_k ∩ M)`. A point of
`Sigma'` is a **launch state**; `Sigma'` is a smooth manifold (J-SEC). `F : Dom F subset Sigma' ->
Sigma'` is the first-return (trip) map, `tau : Dom F -> (0, infinity)` its return time. `F` is
injective and a local diffeomorphism at an outward crossing (J-LIOUVILLE, J-SEC). `nu` is the flux
measure on `Sigma'` (J-LIOUVILLE): smooth, locally finite, positive on nonempty open sets.

**The claim (A) of the task.** A compact `K subset Sigma'`, given by rational inequalities,
containing the rational start `x_0`, with `Phi(K) subset K` **decidable** and true for all
`t >= 0`, where `Phi = F` on `K`.

**The robust reading.** The same, with `F(K) subset int K` (strict), which is what a box
enclosure with positive error produces (K5 C3, strict). Theorem N kills this. The claim does not
ask for it; Lemma T shows the non-strict version still forces structure.

## 2. Lemma 3 (every component of `Sigma'` is noncompact) — proved

This is K5's Lemma N2 / join J3, here shown rather than joined.

Take a launch state `z_0` in `Sigma'`, and let `C` be its component of `Sigma'`. Suppose `z_0` is
in `Sigma_k ∩ M`, so `|Y_k| = S` and `rho_k-dot(z_0) = (Y_k · V_k)/S > 0` there. Fix the far-body
Jacobi position and velocity `(Y_k, V_k)` with `Y_k · V_k > 0`, and fix the pair's centre of mass
position and velocity consistently with `P` (total momentum zero). Then the total energy left for
the inner pair is a constant `H_pair = E - H_far(Y_k, V_k)`, with `H_far` the far-body Jacobi
energy, fixed because `(Y_k, V_k)` is. For each separation `r` in `(0, r_0]`, take the two inner
bodies at separation `r`, centred on the pair centre of mass, with relative speed
`|v_rel(r)| = sqrt( (2/mu) ( H_pair + G m_1 m_2 / r ) )` along the separation (radial), `mu` the
pair reduced mass.

As `r -> 0+`: `H_pair + G m_1 m_2 / r -> +infinity`, so `|v_rel(r)| -> infinity`; the state is a
well-defined point of `P`; the total energy is `E` by construction; `|Y_k| = S` and
`Y_k · V_k > 0` are unchanged, so the state lies in `Sigma_k ∩ M`; the far gaps
`|q_k - q_i| -> |Y_k| = S > 0`; and the inner gap is `r > 0`. So `r -> (state)` is a continuous
path in `Sigma'` with limit `r -> 0+` leaving every compact subset of `Sigma'`: a compact subset of
the open regular part has positive minimum gap (a continuous function attains its minimum on a
compact set, and every gap is `> 0` there), while the inner gap of the path is `r -> 0`. The path
is a continuous image of the connected interval `(0, r_0]`, so it lies in one component, namely
`C`. A connected set that leaves every compact subset is noncompact, so `C` is noncompact. `z_0`
was arbitrary, so every component of `Sigma'` is noncompact. ∎

The only non-elementary step is "a compact subset of the open regular part has a positive gap
floor", which is the extreme-value theorem for a continuous function on a compact set. No K5
appeal, no Moulton count, no list of central configurations.

## 3. The two set facts (J4a, J4b) — proved

**J4a.** Let `W subset Sigma'` be open with `nu(W) = 0`. If `W` were nonempty, it would contain a
nonempty open set, on which `nu > 0` (J-LIOUVILLE), contradicting `nu(W) = 0`. So `W = empty`.

**J4b.** Let `U subset Sigma'` be nonempty, compact and open (`Sigma'` a topological manifold, so
locally connected and hence its components are open). The components of `Sigma'` meeting `U` cover
`U` by open sets; by compactness finitely many do, say `C_1, ..., C_m`. For each `i`, `U ∩ C_i` is
open in `C_i` and equals `C_i ∩ (Sigma' \ U)`'s complement with `Sigma' \ U` closed, so `U ∩ C_i`
is clopen in the connected `C_i`; it is nonempty, so `U ∩ C_i = C_i`. Each `C_i subset U` is closed
(components are closed) in the compact `U`, hence compact. So `U` is a finite union of compact
components of `Sigma'`.

## 4. Theorem N (the robust no-go) — proved modulo J-LIOUVILLE

**Theorem N.** Assume (M1) `nu` is locally finite and positive on nonempty open sets and (M2) `F`
is injective and keeps `nu` (`nu(F(A)) = nu(A)` for Borel `A` in `Dom F`) [J-LIOUVILLE]. Let
`Gamma subset Dom F` be compact and nonempty with `F(Gamma)` inside the interior of `Gamma`
(relative to `Sigma'`). Then there is no such `Gamma`: the assumptions are inconsistent.

*Proof.* `F(Gamma)` is compact (continuous image of a compact set) and lies in `Gamma`.

1. `nu(Gamma) < infinity` (M1, `Gamma` compact). By (M2) and injectivity, `nu(F(Gamma)) = nu(Gamma)`.
2. `int Gamma` is the disjoint union of `F(Gamma)` and the open missed part
   `W = int Gamma \ F(Gamma)`. So `nu(int Gamma) = nu(F(Gamma)) + nu(W)` and
   `nu(int Gamma) <= nu(Gamma)` (monotonicity). Hence `nu(W) <= nu(Gamma) - nu(Gamma) = 0`, and
   with `nu(W) >= 0`, `nu(W) = 0`. The program's theorem
   `the_strict_image_misses_no_open_measure` shows this step.
3. `W` is open in `Sigma'` (`int Gamma` open, `F(Gamma)` closed as a compact subset of the
   Hausdorff `Sigma'`), with `nu(W) = 0`. By J4a, `W = empty`. So `int Gamma = F(Gamma)`.
4. `int Gamma` is nonempty (`F(Gamma)` is) and equals the compact set `F(Gamma)`, so it is compact
   and open, hence clopen. By J4b, `int Gamma` is a finite union of compact components of `Sigma'`.
   The program's theorem `a_compact_open_set_has_no_component_when_none_is_compact` shows the
   count `comp = 0` from `comp = compc` and `compc = 0`; J4b is `comp = compc`, Lemma 3 is
   `compc = 0`.
5. But `int Gamma` is nonempty, so it meets at least one component (`comp >= 1`, the program's
   `a_nonempty_open_set_meets_at_least_one_component`). Contradiction. QED.

**Corollary 1 (Corollary N3, the robust certificate never accepts).** If every box of a
certificate `C` is a returning box, then no robust accept of `C` with `Gamma = I(C)` nonempty is
possible.

*Proof.* Robust accept gives `F(Gamma) subset int Gamma`: for `z` in `Gamma` in box `B_i`, `F(z)`
lies in the ball `B(c_i', r_i)` inside the interior of the union of boxes, and `mu(F(z)) >=
mu(c_i') - L_i r_i > u` strictly, so with `mu` continuous a neighbourhood of `F(z)` in `Sigma'`
lies in `{mu >= u} ∩ (union of boxes) = Gamma`. Also `Gamma` is compact: the boxes are bounded,
the tubes keep every gap `>= d`, and `{mu >= u}` is closed. Theorem N applies. QED.

## 5. Lemma T (the non-strict claim forces an exactly invariant boundary) — proved

This is the new step that the previous attempt lacked. **It uses no new external theorem**: only
`F` open (J-SEC), `F` injective, and `nu` preserved (J-LIOUVILLE).

**Lemma T.** Let `K subset Sigma'` be closed with `K subset Dom F`, `F` continuous and open,
`F(K) subset K`, and let `F` keep `nu` with `nu` finite on compacta (J-LIOUVILLE). Then

1. `F(int K) subset int K`;
2. `F(int K) = int K`;
3. `F(boundary K) subset boundary K`;
4. if `K` is compact and nonempty then `boundary K` is nonempty.

*Proof.* (1) `F(int K)` is open (`F` open, `int K` open) and `F(int K) subset F(K) subset K`; an
open subset of `Sigma'` contained in `K` lies in `int K`.

(2) `int K \ F(int K)` is open (both open) and has `nu`-measure `nu(int K) - nu(F(int K)) = 0`
(finiteness, preservation). By J4a it is empty, so `int K = F(int K)`. (The program's
`the_exactly_invariant_interior_misses_no_open_measure` shows the measure step `wmiss = 0`.)

(3) Let `x` in `boundary K = K \ int K` (as `K` is closed). `F(x)` in `F(K) subset K`. If
`F(x)` in `int K` then `x` in `F^{-1}(int K) = F^{-1}(F(int K)) = int K` (injectivity, (2)), a
contradiction. So `F(x)` in `K \ int K = boundary K`.

(4) If `boundary K = empty` then `K = int K` is open and compact, nonempty, so J4b makes it a
finite union of compact components of `Sigma'`, contradicting Lemma 3. QED.

**Consequence.** The claim's non-strict invariance `F(K) subset K` with `int K` nonempty gives a
nonempty `F`-invariant set `boundary K` of positive codimension, and `int K` exactly invariant. So
the loss in `K \ F(K)` is carried entirely on the boundary (which is `nu`-null, J-ALG), and the
non-strict reading is *not* a weaker hypothesis that dodges the no-go: it relocates the dynamics to
the boundary. This is the same object `c1-c3` Theorem C3(D) reaches ("`F` maps the frontier of `I`
into the frontier"), derived here from openness and measure preservation alone.

## 6. Theorem 2 (dichotomy for the claim as posed; the precise obstruction)

**Theorem 2.** Let `K subset Sigma'` be compact and nonempty, given by rational inequalities, with
`F(K) subset K`. Then exactly one holds:

* **(H, measure-zero)** `int K = empty`: `K` is `nu`-null, `K = boundary K`, and `F(K) subset K`
  is not excluded by flux preservation. `K` must be an exact invariant object (an invariant
  circle, a KAM torus, a stable manifold, an analytic invariant graph). This is the H route.
* **(H-bd, tight boundary)** `int K` nonempty: by Lemma T, `boundary K` is a nonempty compact
  `F`-invariant **semialgebraic** set of dimension between `1` and `dim Sigma' - 1`, and it carries
  all of `K \ F(K)`. Lemma T also gives `F(int K) = int K` (the interior is exactly invariant), but
  it does **not** give `K = closure(int K)`: a compact semialgebraic `K` can carry a thin part (for
  instance a closed disk together with an isolated point, with `F` carrying the point into the disk),
  and then `K \ F(K)` still sits on the boundary. The tight format adds `K = closure(int K)` as its
  own requirement (C-reg), not as a consequence of Lemma T.

In case (H-bd) a decidable membership and a sound invariance check require the boundary to be an
*exactly* invariant object (the tight format of `b4-a-admission-tight-invariant-admission`, its
(C-bnd) with each boundary component a proved invariant variety, torus, stable manifold, or
invariant graph), because a positive-radius enclosure around a boundary point is not inside `K`
unless the boundary is exact. This is the precise obstruction: the robust route is impossible
(Theorem N, Corollary 1), and the surviving route is exactly the existence of an exactly invariant
semialgebraic boundary — or a measure-zero invariant set.

*Proof.* `K` compact and closed (a compact subset of the Hausdorff `Sigma'`); `int K` empty gives
`K = boundary K`, which is `nu`-null by J-ALG (lower-dimensional semialgebraic), so no measure
argument applies and Theorem N needs `int K` nonempty. `int K` nonempty gives Lemma T items 1 to 4,
and `boundary K` is semialgebraic over `Q` (J-ALG) with `F(boundary K) subset boundary K`. The two
cases are complementary and exhaustive. The tight-format equivalence is
`b4-a-admission-tight-invariant-admission` Theorem 3.1 (soundness) with its (C-bnd). QED.

**What Theorem 2 decides, and what it leaves.** It decides the robust impossibility completely
(Corollary 1) and reduces the claim as posed to a clean dichotomy. It leaves open **only**: does a
rational start of `D` lie on an exactly invariant semialgebraic boundary (H-bd), or is it trapped
by a measure-zero invariant object (H)? Both are subtree H's work / the algebraic-invariant-
hypersurface question (`c5-s2tail-C2`, `c4-t3-s2-l2`, `c1-b5`); neither is decided by flux
preservation. So the previous attempt's "decided by impossibility" is corrected: **the impossibility
is in the robust class; the claim as posed is reduced to H.**

## 7. The four defects of `t1-invariant-set-induction`, and the corrected hypotheses

The posed induction (residual r9 also names `the_induction_over_real_states` and
`the_dynamics_of_a_trip_is_the_flow`) is ill-posed in four places (D1 to D4 of `t1`). They are
restated, because the corrected statement must carry all four.

* **(D1) `Phi(x)` is not rational.** States at an event time are transcendental in general (`t1`
  section 5). `K` is a set of **real** states; `chi_K` runs **once**, at the rational start `x_0`.
  Every later state is in `K` by the universal `Phi(K) subset K`, proved once over real states,
  never evaluated on `Phi(x_0)`.
* **(D2) Zeno.** Hypotheses (a)-(c) cover all times only with a least trip time. Need (b2):
  `tau0 > 0` with `tau(y) >= tau0`. The program shows the need with `tau_n = 2^-n`
  (`s + 2h = 2`, `s < 2`), and shows that (b2) repairs it (`T_k >= k tau0`).
* **(D3) Final trips.** A trip can be infinite (a bounded tail with no next launch); `Phi` is
  **partial**, `tau(y)` in `(0, infinity]`. The corrected statement says what (b), (c) give on such
  a trip: the tail clause `M0`/`S2` (J-TAIL).
* **(D4) The O-case is excluded, not covered.** Hypothesis (c) gives one diameter bound, so
  unbounded returns cannot occur; under (a)-(c) the dichotomy has the single branch "uniform". The
  O-branch is a separate claim.

**Corrected `t1` Theorem A (the statement a successful admission must supply).** All of `K` real
launch states; `Phi` the partial trip map; `d > 0` the hit distance.

* **(a) Decidable start.** `chi_K` halts on the rational `x_0` and is correct for the real set `K`;
  `x_0` in `K`.
* **(b) Floor and next launch.** For every `y` in `K`: every pair distance on `[0, tau(y)]` is
  `>= d`; if `tau(y) < infinity` then `phi_{tau(y)}(y) = Phi(y)`.
* **(b2) No Zeno.** A least trip time `tau0 > 0`, `tau(y) >= tau0` for all `y` in `K`.
* **(c) Margin and diameter.** `u0 > 0` and `D : [u0, infinity) -> R` nonincreasing with
  `u(y) >= u0` and `diam(y, [0, tau(y)]) <= D(u(y))` for all `y` in `K`.
* **(d) Invariance.** `Phi` maps its domain into `K` — a universal statement over real states.

By Theorem 2 the invariance (d) cannot be delivered by robust enclosure arithmetic; it is the exact
`Phi(K) subset K` with an exactly invariant boundary (H-bd) or a measure-zero invariant set (H).

## 8. What is open, and the H interface

* **H / H-bd.** Existence of the exactly invariant semialgebraic boundary for the starts of `D`
  (Theorem 2, case H-bd) is the open input. In the polar band it is subtree H (a band between two
  invariant curves, `H1`/`H4`, with the invariant circle of `c1-b5` and its KAM step still a
  `sorry`). The equal-mass isosceles family is the concrete instance
  (`b4-a-admission-invariant-circle`, proved-conditional, a measure-zero object, case H).
* **Tail floor (M0/S2).** The `tau = infinity` clause: `M0.RADIUS_ALL_TIME` / `S2.FLOOR_TAIL`
  (the pair-spin floor on an infinite compact tail). Its own leaves carry it as
  `reduced`/`conditional` and open (`b4-a-admission-tail-spin-floor`, `b4-a-admission-tail-spin-
  boundary`). Named, not proved here (J-TAIL).
* **T3 coverage.** Routing every rejected rational start into a classified branch
  (`b4-a-admission-tight-invariant-admission` section 9).

No node is closed. H is a separate fleet's dependency; this leaf states the interface only.

## 9. Checks run

```
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-invariant-set-k.chem.py
  -> not finished (10 theorems; resting 2 on sorry, 7 on assumptions)

uv run chemlean three_bodies/leaves/b4-a-admission-invariant-set-k.chem.py
  -> (same; 8 theorems shown)

uv run ruff check  <the program>   -> All checks passed
uv run ruff format --check <the>   -> 1 file already formatted
```

`--sorries` lists exactly two steps:

* `the_first_return_map_keeps_the_flux_measure_and_is_injective` (J-LIOUVILLE, the one deep input);
* `the_tail_floor_is_the_open_h_interface` (M0/S2, the H interface).

Shown without `sorry`: the measure step `vmiss = 0`; the interior measure step `wmiss = 0`; the
component count `comp = 0`; the nonempty-open-meets-a-component step; the null-boundary measure
`vK = vKint`; the least trip time of a finite cover; the covering of time (`k tau0 <= T`); and the
Zeno sum (`s + 2h = 2`, `s < 2`). Lemma 3, J4a, J4b and Lemma T are hand proofs above, not
`sorry`. Full checks (ruff over the tree, `pytest`, `--sorries` on `general_theorem.chem.py`)
belong to the final judge and were not run. This leaf writes only its own two files and edits
nothing else. Nothing is committed.
