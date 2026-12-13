# b4-a-admission-invariant-set-k

Serves node A (residual `a-admission-r9`, invariant-set admission K5/t1) of `LEAF_B.md`.
Kind: impossibility, with the corrected statement. Program:
`b4-a-admission-invariant-set-k.chem.py` (11 theorems: 9 shown, 2 on `sorry`; `--sorries`
lists the pair).

**Status: reduced** (the robust no-go is *proved conditional* on the named textbook theorem
`J-LIOUVILLE` and on the named open join `J-N2`, "every component of the section is noncompact";
the claim **as posed** is reduced to the H/H-bd boundary question). The task
(`a-admission-r9`) is to decide the invariant-set admission for the tail: either build an explicit
compact `K` given by rational inequalities,
containing a rational start, with `Phi(K) subset K` decidable and true for all `t >= 0`; or
record that no such finite robust `K` exists.

This leaf **attacks the claim itself and corrects the previous attempt**. The previous attempt
(kept in the workflow record) decided the *robust strict* reading, `Phi(K) subset int K`, and
called that "r9 decided". But the claim is **non-strict**: `Phi(K) subset K`. The robust reading
is a different, easier statement. This leaf proves three things (the first conditional on two named
inputs) and states the exact obstruction.

1. **Theorem N (robust no-go), proved modulo two named inputs.** A compact
   `Gamma` with `F(Gamma) subset int Gamma` is impossible. The two bookkeeping steps are the
   program's theorems; the two set facts J4a and J4b are proved by hand here. Two inputs are
   **not** proved here: `J-LIOUVILLE` (the Poincaré map keeps the flux measure; a textbook theorem,
   one named `sorry`) and `J-N2` (K5's Lemma N2: every component of `Sigma'` is noncompact).
   **This round corrects the previous one:** the previous version claimed to discharge K5's
   "no compact component" join by a shrink-pair path. That path is real only where the energy
   budget is nonnegative, and the budget does turn negative on an interval for explicit launch
   states (exact rational example, section 2). So `J-N2` remains an **open join**, not a proof.
   The program's `sorry` count stays at two; `J-N2` is a hand join, not a program `sorry`.
2. **Lemma T (escalation to the non-strict claim), new.** For the claim as posed,
   `F(K) subset K` with `K` compact forces `F(int K) = int K` and `F(boundary K) subset boundary K`.
   So the non-strict claim does **not** escape the no-go by being
   weaker: it forces an exactly invariant boundary of positive codimension. That `boundary K` is
   nonempty uses `J-N2` (section 5).
3. **Theorem 2 (dichotomy; the precise obstruction).** A `K` for the claim as posed is of exactly
   one of two kinds: **measure-zero** (`int K = empty`: it must be an exact invariant object, the
   H route), or with an **exactly invariant semialgebraic boundary** (the tight format,
   `b4-a-admission-tight-invariant-admission`, whose existence for the starts of `D` is the open
   H-bd); assuming `J-N2` that boundary is nonempty. Flux preservation rules out neither. So the
   robust impossibility is sharp, and r9 as
   posed is **reduced** to H-bd / the algebraic-invariant-boundary question, not closed.

Strict closure is **not** claimed: `J-LIOUVILLE` is a named external theorem, not re-proved,
`J-N2` is an open join, and the non-strict branch is open (H). No case is dropped; the H dependency
is an interface only.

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
  crossing. Textbook; **not read here**. The one deep *external* input.

* **J-TAIL.** The all-time tail floor is `M0.RADIUS_ALL_TIME` / `S2.FLOOR_TAIL`, the H interface.
  Named, not proved.

Open hand joins (no program checks them; **not** proved here):

* **J-N2 (K5's Lemma N2).** Every connected component of `Sigma'` is noncompact. The statement is
  standard and true, but the shrink-pair proof is **incomplete**: the path is real only where the
  energy budget is nonnegative, and the budget turns negative on an interval for explicit launch
  states (section 2). So `J-N2` is a join, exactly as K5 records it (J4) and as
  `b4-m1-margin-a6-robust-enclosure-impossibility` Remark 3.2 records it. Used by Theorem N,
  Corollary 1 and Lemma T item (4).

* **J-SEC.** Each `Sigma_k ∩ M` is a smooth submanifold (K5 section 2); `F` is a local
  diffeomorphism at an outward crossing (implicit function theorem), hence an open map. `Sigma'` is
  the finite **disjoint** union of these pieces over the far-body labels (K5 section 2), hence a
  smooth manifold, in particular locally connected and Hausdorff. Same join as K5 J4 / c1-c3
  J-SEC.

* **J-ALG.** A set given by rational inequalities is semialgebraic over `Q`; its boundary is
  semialgebraic over `Q` and lower-dimensional, hence `nu`-null. Elementary.

Proved by hand here (no program checks them, but they are shown, not assumed):

* **J4a.** An open subset of `Sigma'` of `nu`-measure zero is empty (`nu` positive on open sets).
  Section 3.
* **J4b.** A nonempty compact open subset of `Sigma'` is a finite union of compact components.
  Section 3.
* **Lemma T (escalation), items 1 to 3.** Section 5. Uses that `F` is an open map (J-SEC),
  `F` injective, and `nu` preserved and finite on compacta (J-LIOUVILLE). Item (4) is conditional
  on `J-N2`.

Sources:

| Source | Status |
| --- | --- |
| `LEAF_B.md` (D, Q, B, node A, M0, M1, S1, S2) | read |
| `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | read |
| `r2-g4-ledger-K5-invariant-set-closure-decidable.md` and `.chem.py` | read in full |
| `t1-invariant-set-induction.md` | read in full |
| `CORE-c1-drift.md` | read in full |
| `b4-a-admission-tight-invariant-admission.md` | read in full (Theorem 3.1, (C-bnd), (C-reg)) |
| `b4-m1-margin-a6-robust-enclosure-impossibility.md` | read (section 3, Lemma N2, Remark 3.2) |
| `c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md` | head read (Theorem C3 items A to E) |
| `c4-t3-s2-l2-finitely-many-invariant-hypersurfaces.md` | head read (status, setting) |
| `c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md` | status read |
| `m0-tail-spin-floor.md`, `b4-a-admission-tail-spin-floor.md`, `b4-a-admission-tail-spin-boundary.md`, `b4-a-admission-invariant-circle.md`, `c1-b5-certified-invariant-circle-encloses-start.md` | header/status read (interfaces only) |
| `B-NONH-AUDIT.md` section 2 (a-admission, r9) | read |
| Liouville, Poincaré return map, invariance of domain | **not read**, textbook, Joins J-LIOUVILLE / J4b |

The failure example in section 2 is exact rational arithmetic, not a float run. No outside paper.
Nothing rests on a source only quoted.

## 1. Setting and the claim

Fix masses `m_i` in `Q_{>0}`, `G = 1`, hit distance `d` in `Q_{>0}`, and a rational energy level
`E < 0`. Phase space is `P = { sum m_i q_i = 0, sum m_i v_i = 0 }`; the flow `phi_t` is defined on
the regular part `P_reg = { all pair gaps > 0 }`. `M = M_E = { H = E } ∩ P` is invariant and
codimension one.

For a far-body label `k` let `rho_k(z) = |Y_k(z)| - S`, where `Y_k` is the Jacobi position of the
far body relative to the inner pair and `S > 0` is the launch radius. Let
`Sigma_k = { rho_k = 0 } ∩ { rho_k-dot > 0 }` and let `Sigma'` be the **disjoint union** over the
finitely many far-body labels `k` of `Sigma_k ∩ M` (K5 section 2; a point of `Sigma'` carries its
label). A point of `Sigma'` is a **launch state**. Each piece is a smooth submanifold (J-SEC), and
`Sigma'`, a finite disjoint union of smooth manifolds of one dimension, is a smooth manifold; in
particular it is locally connected and Hausdorff. The disjoint union, not the set union, is what
keeps a physical state that is an outward crossing for two labels from creating a corner; the
return label is read from the certificate (K5 C2/C3). `F : Dom F subset Sigma' ->
Sigma'` is the first-return (trip) map, `tau : Dom F -> (0, infinity)` its return time. `F` is
injective and a local diffeomorphism at an outward crossing (J-LIOUVILLE, J-SEC). `nu` is the flux
measure on `Sigma'` (J-LIOUVILLE): smooth, locally finite, positive on nonempty open sets.

**The claim (A) of the task.** A compact `K subset Sigma'`, given by rational inequalities,
containing the rational start `x_0`, with `Phi(K) subset K` **decidable** and true for all
`t >= 0`, where `Phi = F` on `K`.

**The robust reading.** The same, with `F(K) subset int K` (strict), which is what a box
enclosure with positive error produces (K5 C3, strict). Theorem N kills this. The claim does not
ask for it; Lemma T shows the non-strict version still forces structure.

## 2. Lemma 3 (every component of `Sigma'` is noncompact) — open join, not proved

This is K5's Lemma N2; K5 records the "no compact component" statement as part of its textbook join
J4 ("the energy section has no compact component. All textbook, none read"), and
`b4-m1-margin-a6-robust-enclosure-impossibility` treats it the same way (its input (N), Remark 3.2).
**This round withdraws the previous version's claim to have discharged it.**

The intended shrink-pair construction is this. Work in Jacobi coordinates
`q = x_i - x_j`, `u = q-dot`, `Y = Y_k = x_k - C` with `C` the inner-pair centre of mass, `V = Y-dot`,
`M = m_i + m_j`, `mu = m_i m_j/M`, `mu_k = m_k M/(M+m_k)`. The energy is

```
E = (1/2) mu |u|^2 + (1/2) mu_k |V|^2 + U_pair(|q|) + U_int(q,Y),
U_pair(s) = -G m_i m_j / s,
U_int(q,Y) = -G m_k m_i / |Y - (m_j/M) q| - G m_k m_j / |Y + (m_i/M) q|.
```

Take a launch state `z_0` with `|Y_0| = S`, `Y_0 · V_0 > 0`, `s_0 = |q_0| > 0`. Fix `(Y_0, V_0)`,
the pair centre of mass, the unit direction `q-hat = q_0/s_0`, and the unit direction
`u-hat = u_0/|u_0|` when `u_0 != 0` (any unit vector when `u_0 = 0`), and set
`q(s) = s q-hat`, `u(s) = |u(s)| u-hat` with

```
Phi(s) = E - (1/2) mu_k |V_0|^2 - U_pair(s) - U_int(q(s), Y_0),
|u(s)|^2 = (2/mu) Phi(s).
```

At `s = s_0` this is `z_0` (`Phi(s_0) = (mu/2)|u_0|^2 >= 0`), and as `s -> 0+` the far gaps stay
near `|Y_0| = S > 0` while `U_pair(s) -> -infinity`, so `Phi(s) -> +infinity` and the family is
real on some `(0, eps)`. The previous version asserted that it is real for **all** `s` in
`(0, s_0]`, i.e. that `Phi >= 0` throughout. That is false.

**Exact counterexample (rational data, no float).** Unit masses, `G = S = 1`,
`Y_0 = (3/5, 4/5)`, `V_0 = (1,1)`, `q_0 = (-24/25, -32/25)`, `u_0 = 0`,
`q-hat = (-3/5, -4/5) = -Y_0`. Then `s_0 = 8/5`, `Y_0 · V_0 = 7/5 > 0`, the gaps at `z_0` are
`8/5, 1/5, 9/5` (all positive), and
`E = (1/2)(2/3)|V_0|^2 - 5/8 - 5 - 5/9 = -397/72 < 0`. For `q(s) = -s Y_0` the distances are
`|Y_0 + q(s)/2| = |1 - s/2|` and `|Y_0 - q(s)/2| = 1 + s/2`, so

```
Phi(s) = -445/72 + 1/s + 1/(1 - s/2) + 1/(1 + s/2).
```

`Phi(8/5) = 0 = (mu/2)|u_0|^2`, but `Phi(1) = -445/72 + 1 + 2 + 2/3 = -181/72 < 0`. So the
required `|u(1)|^2` is negative: there is **no state** at `s = 1` on this fixed-direction family,
and, by continuity, none on a neighbourhood of `s = 1`. The interval `(0, s_0]` therefore splits
into at least two real pieces separated by that gap; the piece containing `s_0` cannot reach
`s -> 0`. The construction gives no path from `z_0` to the collision.

This is not a counterexample to the statement of Lemma N2 — it is a counterexample to the proof.
The bad case is a launch state whose far body is nearly colliding with an inner body; the budget
is spent on that close approach and is released as the pair shrinks, so a complete proof needs a
**collision-escape case split**: where the inner shrink is real, use it; where it is not, connect
inside the same energy well to a `(k,i)` or `(k,j)` collision, which is also noncompact escape.
That split is not written out here (nor in K5), so `J-N2` remains a join, exactly as
`b4-m1-margin-a6-robust-enclosure-impossibility` Remark 3.2 states. Theorem N, Corollary 1 and
Lemma T item (4) are conditional on it.

What the construction does prove: for any launch state whose budget satisfies `Phi(s) >= 0` on its
whole interval `(0, s_0]`, the fixed-direction path is a genuine path in the component of `z_0`
that leaves every compact set (the inner gap tends to `0` and the relative speed to infinity), so
that component is noncompact. No K5 appeal, no Moulton count, no list of central configurations.

## 3. The two set facts (J4a, J4b) — proved

**J4a.** Let `W subset Sigma'` be open with `nu(W) = 0`. If `W` were nonempty, it would contain a
nonempty open set, on which `nu > 0` (J-LIOUVILLE), contradicting `nu(W) = 0`. So `W = empty`.

**J4b.** Let `U subset Sigma'` be nonempty, compact and open (`Sigma'` is a smooth manifold by
J-SEC, so locally connected and its components are open). The components of `Sigma'` meeting `U` cover
`U` by open sets; by compactness finitely many do, say `C_1, ..., C_m`. For each `i`, `U ∩ C_i` is
open in `C_i` and equals `C_i ∩ (Sigma' \ U)`'s complement with `Sigma' \ U` closed, so `U ∩ C_i`
is clopen in the connected `C_i`; it is nonempty, so `U ∩ C_i = C_i`. Each `C_i subset U` is closed
(components are closed) in the compact `U`, hence compact. So `U` is a finite union of compact
components of `Sigma'`. With `J-N2` this gives: no nonempty compact open subset of `Sigma'`
(the same conclusion as `b4-m1-margin-a6-robust-enclosure-impossibility` Lemma C).

## 4. Theorem N (the robust no-go) — proved modulo J-LIOUVILLE and J-N2

**Theorem N.** Assume (M1) `nu` is locally finite and positive on nonempty open sets, (M2) `F`
is injective and keeps `nu` (`nu(F(A)) = nu(A)` for Borel `A` in `Dom F`) [J-LIOUVILLE], and
(M3) every connected component of `Sigma'` is noncompact [J-N2]. Let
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
   count `comp = 0` from `comp = compc` and `compc = 0`; J4b is `comp = compc`, `J-N2` is
   `compc = 0`.
5. But `int Gamma` is nonempty, so it meets at least one component (`comp >= 1`, the program's
   `a_nonempty_open_set_meets_at_least_one_component`). Contradiction. QED.

The only inputs not proved here are `J-LIOUVILLE` (steps 1 and 2) and `J-N2` (step 4).

**Corollary 1 (Corollary N3, the robust certificate never accepts).** If every box of a
certificate `C` is a returning box, then no robust accept of `C` with `Gamma = I(C)` nonempty is
possible.

*Proof.* Robust accept gives `F(Gamma) subset int Gamma`: for `z` in `Gamma` in box `B_i`, `F(z)`
lies in the ball `B(c_i', r_i)` inside the interior of the union of boxes, and `mu(F(z)) >=
mu(c_i') - L_i r_i > u` strictly, so with `mu` continuous a neighbourhood of `F(z)` in `Sigma'`
lies in `{mu >= u} ∩ (union of boxes) = Gamma`. Also `Gamma` is compact: the boxes are bounded,
the tubes keep every gap `>= d`, and `{mu >= u}` is closed. Theorem N applies (hence conditional
on J-LIOUVILLE and J-N2). QED.

## 5. Lemma T (the non-strict claim forces an exactly invariant boundary) — items 1 to 3 proved

This is the new step that the previous attempt lacked. It uses **no new external theorem**: only
`F` open (J-SEC), `F` injective, and `nu` preserved and finite on compacta (J-LIOUVILLE). Item 4
uses the open join `J-N2`.

**Lemma T.** Let `K subset Sigma'` be compact and nonempty with `K subset Dom F`, `F` continuous
and open, `F(K) subset K`, and let `F` keep `nu` with `nu` finite on compacta (J-LIOUVILLE). Then

1. `F(int K) subset int K`;
2. `F(int K) = int K`;
3. `F(boundary K) subset boundary K`;
4. assuming `J-N2`, `boundary K` is nonempty.

Compactness of `K` is not decoration: it is what makes `nu(int K) <= nu(K) < infinity`, without
which the subtraction in item (2) is not defined. On a noncompact closed set of infinite
`nu`-measure the analogue is false: on `R` with Lebesgue measure, `K = [0, infinity)` and
`F(x) = x + 1` satisfy `F(K) subset K` and preserve the measure, yet `F(int K) = [1, infinity)` is
a proper subset of `int K = K`. The `K` of Theorem 2 is compact, so no case used here is lost.

*Proof.* (1) `F(int K)` is open (`F` open, `int K` open) and `F(int K) subset F(K) subset K`; an
open subset of `Sigma'` contained in `K` lies in `int K`.

(2) `int K \ F(int K)` is open (both open) and has `nu`-measure `nu(int K) - nu(F(int K)) = 0`
(the first term is finite because `int K subset K` is compact and `nu` is finite on compacta;
preservation). By J4a it is empty, so `int K = F(int K)`. (The program's
`the_exactly_invariant_interior_misses_no_open_measure` shows the measure step `wmiss = 0`.)

(3) Let `x` in `boundary K = K \ int K` (as `K` is compact and `Sigma'` Hausdorff, `K` is closed).
`F(x)` in `F(K) subset K`. If `F(x)` in `int K` then `x` in `F^{-1}(int K) = F^{-1}(F(int K)) =
int K` (injectivity, (2)), a contradiction. So `F(x)` in `K \ int K = boundary K`.

(4) If `boundary K = empty` then `K = int K` is open; it is compact and nonempty, so J4b makes it
a finite union of compact components of `Sigma'`, contradicting `J-N2`. QED.

**Consequence.** Under `J-N2`, the claim's non-strict invariance `F(K) subset K` with `int K`
nonempty gives a nonempty `F`-invariant set `boundary K` of positive codimension, and `int K`
exactly invariant. So
the loss in `K \ F(K)` is carried entirely on the boundary (which is `nu`-null, J-ALG), and the
non-strict reading is *not* a weaker hypothesis that dodges the no-go: it relocates the dynamics to
the boundary. This is the same object `c1-c3` Theorem C3(D) reaches ("`F` maps the frontier of `I`
into the frontier"), derived here from openness and measure preservation alone.

## 6. Theorem 2 (dichotomy for the claim as posed; the precise obstruction)

**Theorem 2.** Let `K subset Sigma'` be compact and nonempty, given by rational inequalities, with
`F(K) subset K`. Then exactly one of the following holds (the second with `boundary K` nonempty
when `J-N2` holds):

* **(H, measure-zero)** `int K = empty`: `K` is `nu`-null, `K = boundary K`, and `F(K) subset K`
  is not excluded by flux preservation. `K` must be an exact invariant object (an invariant
  circle, a KAM torus, a stable manifold, an analytic invariant graph). This is the H route.
* **(H-bd, tight boundary)** `int K` nonempty: by Lemma T items 1 to 3, `F(int K) = int K` and
  `boundary K` is `F`-invariant, and it carries all of `K \ F(K)`. Assuming `J-N2`, `boundary K`
  is also nonempty, compact and **semialgebraic**, of dimension between `1` and `dim Sigma' - 1`.
  Lemma T does **not** give `K = closure(int K)`: an abstract map satisfying its hypotheses can
  have `K` a closed disk `D` together with an isolated point `p` outside `D`, with `F` the identity
  on `K` (injective, open, `nu`-preserving, `F(K) subset K`), and then `K != closure(int K) = D`.
  The tight format adds `K = closure(int K)` as its own requirement (C-reg), not as a consequence
  of Lemma T.

In case (H-bd) a decidable membership and a sound invariance check require the boundary to be an
*exactly* invariant object (the tight format of `b4-a-admission-tight-invariant-admission`, its
(C-bnd) with each boundary component a proved invariant variety, torus, stable manifold, or
invariant graph), because a positive-radius enclosure around a boundary point is not inside `K`
unless the boundary is exact. This is the precise obstruction: the robust route is impossible
(Theorem N, Corollary 1, conditional on J-LIOUVILLE and J-N2), and the surviving route is exactly
the existence of an exactly invariant semialgebraic boundary — or a measure-zero invariant set.

*Proof.* `K` compact and closed (a compact subset of the Hausdorff `Sigma'`); `int K` empty gives
`K = boundary K`, which is `nu`-null by J-ALG (lower-dimensional semialgebraic), so no measure
argument applies and Theorem N needs `int K` nonempty. `int K` nonempty gives Lemma T items 1 to 3
and, under J-N2, item 4; `boundary K` is semialgebraic over `Q` (J-ALG) with
`F(boundary K) subset boundary K`. The two
cases are complementary and exhaustive. The tight-format equivalence is
`b4-a-admission-tight-invariant-admission` Theorem 3.1 (soundness) with its (C-bnd). QED.

**What Theorem 2 decides, and what it leaves.** It decides the robust impossibility conditional on
`J-LIOUVILLE` and `J-N2` (Corollary 1) and reduces the claim as posed to a clean dichotomy. It
leaves open **only**: does a
rational start of `D` lie on an exactly invariant semialgebraic boundary (H-bd), or is it trapped
by a measure-zero invariant object (H)? Both are subtree H's work / the algebraic-invariant-
hypersurface question (`c5-s2tail-C2`, `c4-t3-s2-l2`, `c1-b5`); neither is decided by flux
preservation. So the previous attempt's "decided by impossibility" is corrected: **the impossibility
is in the robust class, conditional on J-LIOUVILLE and J-N2; the claim as posed is reduced to H.**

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

* **J-N2 (open).** Every component of `Sigma'` is noncompact, K5's Lemma N2. The shrink-pair proof
  is not valid in general (section 2); a complete proof needs the collision-escape case split.
  Theorem N, Corollary 1 and Lemma T item (4) rest on it. It is load-bearing, not a technicality:
  if `J-N2` failed, J4b would allow `K = int K` to be a finite union of compact components, and
  Lemma T would make it an exactly invariant compact open semialgebraic set — a **positive**
  instance of the claim, not an obstruction.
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
  -> not finished (11 theorems; resting 2 on sorry, 7 on assumptions)

uv run chemlean three_bodies/leaves/b4-a-admission-invariant-set-k.chem.py
  -> (same; 9 theorems shown)

uv run ruff check  <the program>   -> All checks passed
uv run ruff format --check <the>   -> 1 file already formatted
```

`--sorries` lists exactly two steps:

* `the_first_return_map_keeps_the_flux_measure_and_is_injective` (J-LIOUVILLE, the deep external
  input);
* `the_tail_floor_is_the_open_h_interface` (M0/S2, the H interface).

Shown without `sorry`: the measure step `vmiss = 0`; the interior measure step `wmiss = 0`; the
component count `comp = 0`; the nonempty-open-meets-a-component step; the null-boundary measure
`vK = vKint`; the least trip time of a finite cover; the covering of time (`k tau0 <= T`); the
Zeno sum (`s + 2h = 2`, `s < 2`); and the exact budget arithmetic of the section 2 counterexample
(`Phi(8/5) = 0`, `Phi(1) = -181/72 < 0`). J4a, J4b and Lemma T items 1 to 3 are hand proofs
above, not `sorry`; Lemma N2 is the open join J-N2, not a proof. Full checks (ruff over the tree,
`pytest`, `--sorries` on `general_theorem.chem.py`)
belong to the final judge and were not run. This leaf writes only its own two files and edits
nothing else. Nothing is committed.
