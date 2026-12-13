# b4-m1-margin-a6-robust-enclosure-impossibility: no robust finite enclosure for a forever-returning orbit

Group `m1-margin`. Residual **m1-margin-r28** (K5 robust enclosure) of `B-NONH-AUDIT.md` section 6.
Serves node M1 outside H: why the finite-enclosure route to a per-start M1 certificate fails, and why
that certificate must be non-open (a tight-boundary invariant set) or rest on a tail (C4).
Parent `what_is_left_is_open` through node D. Kind: impossibility. Program
[b4-m1-margin-a6-robust-enclosure-impossibility.chem.py](b4-m1-margin-a6-robust-enclosure-impossibility.chem.py)
(11 theorems; `--sorries` lists **one** named input, Liouville).

**Status: proved-conditional** (rests on Liouville, one classical theorem not read here, and on Lemma
N2, a join whose proof in section 3 is incomplete — Remark 3.2).

This leaf **supersedes** its own previous version, which proved the same impossibility but with four
named `sorry` steps (Liouville, Lemma N2, the robust-accept reading, the topology of compact open
sets) and stated the non-robust escape with an unproved heuristic. Of those four, three are
discharged here (the robust-accept reading is a definition; the compact-open topology is Lemma C,
proved; the non-robust heuristic is replaced by Theorem A) — but **Lemma N2 is not discharged**: the
shrink-path proof given in section 3 is incomplete (Remark 3.2), so N2 remains a join. What is new here:

* **Theorem A (the invariant core), new.** For *any* compact `I` in `U` with `F(I) ⊆ I` — no strict
  image, no interior, not only the robust case — the nested intersection `K = ∩_n F^n(I)` is a
  nonempty compact `F`-invariant set of **full ν-measure** in `I`, and `I \ F(I)` is ν-null. So a
  compact enclosure always carries an *exact compact invariant set*; that is the object a
  certificate needs, and it is the precise shape of the non-robust escape. This strengthens the
  impossibility and needs neither Lemma N2 nor the topology.
* **Lemma C is now proved,** not cited: a manifold whose every component is noncompact has no
  nonempty compact open subset.
* **Correction (Lemma N2 — the previous version's `sorry` is not removed).** Lemma N2's *statement*
  (every component of `Σ'` is noncompact) is standard and is what K5 records as a join (J4), but the
  shrink-path proof in section 3 is **incomplete**: the path is real only where the energy budget
  `Φ(s) ≥ 0`, and for a launch state whose far body is close to a pair body the budget turns negative
  before the pair reaches small separation, so that path is undefined there (Remark 3.2). N2 therefore
  still enters as a **join**, not a hand proof, and the impossibility rests on two analytic inputs:
  Liouville (L, the program's single `sorry`) and the collision-escape of Lemma N2. The program
  already carries N2 as a modelling assumption (B2/B3); only the claim that section 3 proves N2 is
  withdrawn.
* **Proposition S (sharpness), new:** each hypothesis is necessary, by exact models. The impossibility
  fails exactly on a compact section — which is the shape of the H positive instances.
* **Correction.** The previous version's non-robust escape ("`F(∂I) ⊆ ∂I` by invariance of domain")
  is a heuristic; the rigorous consequence is only ν(`I \ F(I)`) = 0 (Theorem A). This leaf does not
  claim the boundary step.

**No M1 node is closed; no rational start is decided; no invariant set is constructed.**

## 0. Sources, and whether they were read

| Source | Status |
| --- | --- |
| [r2-g4-ledger-K5-invariant-set-closure-decidable.md](r2-g4-ledger-K5-invariant-set-closure-decidable.md) | **read in full.** Its Proposition N, Lemma N2, Corollary N3 and "what survives" (section 6). This leaf is its r28 row. |
| [r2-g4-ledger-K5-invariant-set-closure-decidable.chem.py](r2-g4-ledger-K5-invariant-set-closure-decidable.chem.py) | **read in full.** The bookkeeping `volume_preservation_leaves_no_room_for_a_strict_image`. |
| [b4-m1-margin-positive-02-exact-invariant.md](b4-m1-margin-positive-02-exact-invariant.md) | **read in full.** Its "why a robust certificate cannot be it" (section 1) and the OS2 obstruction. |
| [b4-m1-margin-positive-03-tail-pivot.md](b4-m1-margin-positive-03-tail-pivot.md) | **read in full.** The tail/pivot alternative (C4); statement P. |
| [b4-m1-margin-a4-no-open-certificate-on-m1.md](b4-m1-margin-a4-no-open-certificate-on-m1.md) | **read in full.** The `T_d` scaling obstruction and the J-SEC/J-WIN/J-LS+ stable-set obstruction: this leaf's A4 link. |
| [b4-m1-margin-a7-thin-set-rational-membership.md](b4-m1-margin-a7-thin-set-rational-membership.md) | **read in full.** The non-open invariant set (r45): this leaf's A7 link. Its `T_d`/`T_d^exc` split is recalled here only. |
| [CORE-c2-m1.md](CORE-c2-m1.md), [CORE-c1-drift.md](CORE-c1-drift.md), [CORE-c5-s2tail.md](CORE-c5-s2tail.md) | **read in full.** The per-start trichotomy (c2); the no-open-certificate bar (a4); statement P (c5 section 5). |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [leaves/README.md](README.md), [ROUND2.md](ROUND2.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6 | **read.** Node M1; the r28 row ("K5 robust enclosure"); "no node closed". |
| Liouville's theorem; Poincare return map / flux measure; existence, uniqueness, C^1 dependence of a flow | **textbook, not read from a text here.** The single named `sorry` (L). Section 1 states exactly what is used. |
| Point-set topology: a manifold is locally connected and Hausdorff; a compact subset of a Hausdorff space is closed; components are closed; a clopen set is a union of components | **textbook, not read.** Used, proved inline, in Lemma C (section 4). No claim rests on an unstated form. |
| GMPS, Herman, KAM, Fejoz, Zhao | **quoted, not read.** Named for routing only; nothing here rests on any of them. |

**Joins made by reading** (no program checks them): L (Liouville/flux measure), the base point-set
facts of Lemma C, and **N2** — the collision-escape path from an arbitrary launch state, whose
shrink-path proof in section 3 is incomplete (Remark 3.2). Lemma C is this leaf's own proof; Lemma
N2's *statement* is standard but its proof is not completed here. **No float is used in any claim.**
No paper is used as a premise.

## 1. Setting and the two inputs

Phase space `P = R^{6n}` (`n = 3`) or `R^{4n}` (planar), collision-free part `P* = {all gaps > 0}`.
Hamiltonian `H` smooth on `P*`. Fix `G = 1`, rational masses `m_1, m_2, m_3 > 0`, energy `E < 0`, and
a section radius `S`. For a far-body label `k` write `M = m_i + m_j`, `C = (m_i x_i + m_j x_j)/M`,
`q = x_i − x_j`, `Y_k = x_k − C`, `R_k = |Y_k|`. The section function is `ρ_k = R_k − S`. Let
`M_E = {H = E} ∩ P*` (regular on `P*`) and let the **outward section** be

    Σ' = disjoint union over k of  { ρ_k = 0,  R_k' > 0 } ∩ M_E .

On `Σ'` the flow is transverse to the section (`R_k' > 0`), so `Σ'` is a smooth submanifold of `M_E`
of codimension one. For M1 one `k` is used; the disjoint union costs nothing.

**The first-return map.** For `y ∈ Σ'` let `F(y)` be the first point of `Σ'` on the forward orbit
after `y`, `τ(y) > 0` the return time, and `U = Dom(F) ⊆ Σ'` the open set where this exists.

**Input (L) — Liouville, the one named `sorry`.** (i) The Hamiltonian flow of `H` on `P*` exists,
is unique, and is `C^1` in the initial state (Picard–Lindelöf and smooth dependence). (ii) `div X_H
= 0`, so the flow keeps the phase volume `Ω^n`; the first-return map `F` to the transverse section
keeps the induced **flux measure** `ν` on `Σ'`. (iii) `ν` is a smooth measure: **positive on every
nonempty relatively open set** and **finite on every compact set** (its density is `1/|∇H|` times the
section normalisation, and `∇H ≠ 0` on `Σ'` because `∇H = 0` would force `R_k' = 0`). (iv) Hence `F`
is injective on `U` (the previous crossing of an orbit is unique, by reversibility) and `ν(F(A)) =
ν(A)` for every Borel `A ⊆ U`. This is a classical theorem, not read for this leaf. It and Lemma N2
are the two steps below that are not shown in full.

**Input (N) — no compact component.** Every connected component of `Σ'` is noncompact. This is
Lemma N2, whose *statement* is standard and whose intended proof (section 3) is **incomplete** —
the shrink path is undefined for launch states whose far body is close to a pair body (Remark 3.2);
N2 is therefore a join, as it is in K5 J4. It uses Lemma C (section 4, proved here) to give the usable
corollary `Σ' has no nonempty compact open subset`.

## 2. Theorem A: a compact enclosure carries a full-measure compact invariant core

This is the new, stronger half. It uses **neither** the strict image **nor** (N); only (L).

**Theorem A.** Assume (L). Let `I ⊆ U` be nonempty and compact with `F(I) ⊆ I` (a plain enclosure,
images allowed to touch the boundary). Then

1. `ν(F^n(I)) = ν(I)` for every `n ≥ 0`;
2. the nested intersection `K = ∩_{n≥0} F^n(I)` is a nonempty compact set with `F(K) = K` (an exact
   compact invariant set) and `ν(K) = ν(I)`, so `I \ K` is ν-null;
3. in particular `ν(I \ F(I)) = 0`: the part of `I` the image misses has measure zero.

*Proof.*

1. `F^0(I) = I`; if `F^n(I) ⊆ I` then `F^{n+1}(I) = F(F^n(I)) ⊆ F(I) ⊆ I`, so the sets are nested:
   `I ⊇ F(I) ⊇ F^2(I) ⊇ ⋯`. Each `F^n(I)` is compact (continuous image of a compact set), so
   `ν(F^n(I)) < ∞`. Since `F^n(I) ⊆ I ⊆ U`, `F` is injective and ν-preserving on it, giving
   `ν(F^{n+1}(I)) = ν(F(F^n(I))) = ν(F^n(I))`. By induction `ν(F^n(I)) = ν(I)` for all `n`. (Program:
   `A1`, by `repeats`.)
2. The sets `F^n(I)` are nonempty nested compacta, so their intersection `K` is nonempty and compact
   (finite intersection property; a closed subset of the compact `I`). Continuity from above for the
   finite measure `ν` on `I` gives `ν(K) = lim_n ν(F^n(I)) = ν(I)`, so `ν(I \ K) = 0`. For the
   invariance: `F` injective implies `F(A ∩ B) = F(A) ∩ F(B)`, so
   `F(K) = ∩_n F(F^n(I)) = ∩_n F^{n+1}(I) = ∩_{m≥1} F^m(I) = K` (the last step because
   `F^0(I) = I ⊇ F^1(I)`). (Program: `A3`; the continuity-from-above step is hand.)
3. `I = (I \ F(I)) ⊔ F(I)`, so `ν(I \ F(I)) = ν(I) − ν(F(I)) = ν(I) − ν(I) = 0`. (Program: `A2`.)

QED. The clause 2 is the honest content of the earlier heuristic "the missed open part must be
empty": for a *plain* enclosure the missed part need **not** be empty, but it is ν-null, and what
survives inside `I` is a genuine compact `F`-invariant set `K` of full measure. That `K` is the
tight-boundary invariant object A7 asks for; the certificate cannot be closed by enclosure arithmetic
alone because the arithmetic can only ever produce `ν(I \ F(I)) = 0`, never the set identity
`F(I) = I` that the infinite chain needs.

## 3. Lemma N2: every component of the section is noncompact (statement standard; proof here incomplete — see Remark 3.2)

**Lemma N2.** Every connected component of `Σ'` is noncompact.

*Proof.* Centre-of-mass frame with Jacobi coordinates `(q, u, Y, V)`, `q = x_i − x_j`, `u = q̇`,
`Y = x_k − C`, `V = Ẏ`. With `μ = m_i m_j/M` and `μ_k = m_k M/(M + m_k)`, the energy is

    E = (1/2) μ |u|^2 + (1/2) μ_k |V|^2 + U_pair(|q|) + U_int(q, Y),
    U_pair(s) = −G m_i m_j/s,
    U_int(q, Y) = −G m_k m_i / |Y − (m_j/M) q| − G m_k m_j / |Y + (m_i/M) q|.

Let `z_0 = (q_0, u_0, Y_0, V_0) ∈ Σ'`. Keep `(Y_0, V_0)` and the directions `q̂ = q_0/|q_0|`,
`û = u_0/|u_0|` fixed, and for `s ∈ (0, s_0]` (`s_0 = |q_0|`) set `q(s) = s q̂`, `u(s) = |u(s)| û`
with

    |u(s)|^2 = (2/μ) ( E − (1/2) μ_k |V_0|^2 − U_int(q(s), Y_0) + G m_i m_j/s ).

At `s = s_0` this gives `|u(s_0)| = |u_0|`, so `z(s_0) = z_0`. As `s → 0`, `U_pair(s) = −G m_i m_j/s
→ −∞`; `U_int(q(s), Y_0)` stays bounded (the pair bodies coalesce at `C`, so each far-body distance
`|Y_0 ∓ (m_{j,i}/M) q(s)| → |Y_0| > 0`); the rest is fixed. So the bracket `→ +∞` and `|u(s)| → ∞`,
and the square root is real for all small `s > 0`. Take `s_0` small enough that every gap stays
positive on the path (the far gaps are near `|Y_0| > 0`, the inner gap is `s > 0`). The path `z(s)`,
`s ∈ (0, s_0]`, is continuous, contains `z_0`, and for every `s` lies on `Σ'`: it has energy `E` by
construction, `R_k(z(s)) = |Y_0| = S`, and `R_k'(z(s)) = (Y_0 · V_0)/S = R_k'(z_0) > 0` unchanged.
Since `|u(s)| → ∞`, the path leaves every compact subset of `P`, hence of `Σ'`. A set containing a
path that leaves every compact subset is noncompact, and that path lies in the component of `z_0`.
So the component of `z_0` is noncompact; `z_0 ∈ Σ'` was arbitrary. QED.

**Remark 3.1.** The path is not a collision for `s > 0` (inner gap `s > 0`); it only approaches one as
`s → 0`, which is exactly why it exits the collision-free section. The construction works in the
planar and the spatial problem and for unequal inner masses. This is the same lemma as K5's Lemma N2.

**Remark 3.2 (the proof above is incomplete; correction).** The path `z(s)` exists only where the
energy budget `Φ(s) := E − (1/2) μ_k |V_0|^2 + G m_i m_j / s − U_int(q(s), Y_0) ≥ 0`, because
`|u(s)|^2 = (2/μ) Φ(s)` must be a square. `Φ(s_0) = (μ/2)|u_0|^2 ≥ 0`, and `Φ(s) → +∞` as `s → 0`,
so the path is real on `(0, ε)` and at `s_0`; but **`Φ` need not stay nonnegative in between, and it
does not for every launch state**. An exact launch state in `Σ'` where it fails: unit masses,
`G = 1`, `S = 1`, planar centre-of-mass frame, `Y_0 = (−3/5, 4/5)` (so `|Y_0| = 1`),
`q_0 = (119/100, −159/100)`, `u_0 = 0`, `V_0 = Y_0` (so `R_k' = Y_0·V_0/S = 1 > 0`). Every gap is
positive: `|q_0|^2 = 19721/5000`, `|Y_0 − q_0/2|^2 = 79441/20000`, `|Y_0 + q_0/2|^2 = 1/20000`. The
energy is `E = 1/3 + U(q_0, Y_0)` (the `V_0` kinetic term is `(1/2)(2/3)|V_0|^2 = 1/3`), and
`U(q_0, Y_0) < −1/|Y_0 + q_0/2| = −√20000 < −141` (since `|Y_0 + q_0/2|^2 = 1/20000 < 1/141^2`),
so `E < 1/3 − 141 < 0`. At `s' = (9/10) s_0`, i.e. `q' = (9/10) q_0`:
`s'^2 = 1597401/500000 > 1`, `|Y_0 − q'/2|^2 = 7172201/2000000 > 1`,
`|Y_0 + q'/2|^2 = 22601/2000000 > 1/100`; hence `1/s' < 1`, `1/|Y_0 − q'/2| < 1` and
`1/|Y_0 + q'/2| < 10`, and

    Φ(s') = E − (1/2)(2/3)|V_0|^2 + 1/s' + 1/|Y_0 − q'/2| + 1/|Y_0 + q'/2|
          < −141 + 1 + 1 + 10 = −129 < 0.

So `|u(s')|^2 = (2/μ) Φ(s') < 0`, and the path `z(s)` is **not defined** at `s'`: the phrase "take
`s_0` small enough" cannot be met, since `s_0 = |q_0|` is fixed by `z_0`. These are exact rational
comparisons, not a float probe; the program checks them in `N2x`. The bad case is exactly a launch
state whose "far" body is nearly colliding with a pair body (the far distance is `1/√20000 < 1/141`),
so the interaction term `U_int` is huge and negative at `s_0` and relaxes as the pair shrinks,
leaving no budget for the pair speed. This refutes the fixed-`(Y, V)` shrink path; it does not refute
Lemma N2 itself, whose other route (deforming to a `(k,i)`/`(k,j)` collision) is not written. The
merge of the two branches (`|u| → ∞` as `s → 0`, or a path to a far-body collision as `s` grows) is
not written out, and the grow-branch itself needs a realness check; so the statement of N2 is not
established by this argument. A complete proof needs that collision-escape case split. Until then
N2 is a **join** (as in K5 J4), not a hand proof.

## 4. Lemma C: a manifold with all components noncompact has no compact open subset (proved in full)

This replaces the previous version's cited `sorry` S4.

**Lemma C.** Let `M` be a topological manifold, every connected component noncompact. Then `M` has
no nonempty compact open subset.

*Proof.* A manifold is locally connected and Hausdorff. Let `K ⊆ M` be compact and open, `K ≠ ∅`.
Compact in Hausdorff `M` ⇒ `K` is closed, so `K` is clopen; and a clopen set is a union of connected
components: every component of `M` that meets `K` lies in `K` (the separation `M = K ⊔ (M \ K)` keeps
a connected set on one side). So

    K = ⊔ { D : D a connected component of M, D ∩ K ≠ ∅ }.

Each such `D` is open in `M` (components of a locally connected space are open), so these `D` form an
open cover of `K`; compactness gives a finite subcover, and disjointness makes it a finite disjoint
union, so only finitely many `D` meet `K`. Each `D` is closed in `M` (components are closed), hence
`D = K ∩ D` is closed in `K`, hence by `K` compact, `D` is compact. But `D` is a component of `M`, so
`D` is noncompact by hypothesis. A nonempty compact and noncompact set is impossible. Hence no such
`K` exists, i.e. `K = ∅`. QED.

**Corollary C+N.** By Lemma N2 every component of `Σ'` is noncompact, so by Lemma C **`Σ'` has no
nonempty compact open subset.** This is the property Theorem B uses. (Program: `B2` models the
finite-union count, `B3` the component-count arithmetic.)

## 5. Theorem B: the robust enclosure is impossible (this leaf's Lemma)

**Definition (robust enclosure; K5 section 2).** A robust accept of a finite enclosure `I ⊆ U`
(`I` a compact finite union of closed boxes, every point of `I` returning) is the property

    F(I) ⊆ int_{Σ'} I     (the image lies strictly inside the interior of I).

This is a *definition*, taken from K5 section 2 — the previous version carried it as a `sorry`; it is
not a mathematical gap but the reading of "robust".

**Theorem B (the Lemma).** Assume (L) and (N). Then there is **no** nonempty compact `I ⊆ U` with
`F(I) ⊆ int I`. In particular a robust finite enclosure cannot certify an orbit that returns for ever.

*Proof.* Suppose `I` nonempty compact with `F(I) ⊆ int I`.

1. `ν(F(I)) = ν(I)` (L, injectivity and preservation). Since `F(I) ⊆ int I ⊆ I`,
   `ν(int I) ≤ ν(I) = ν(F(I)) ≤ ν(int I)`, so `ν(int I \ F(I)) = ν(int I) − ν(F(I)) = 0`. (Program:
   `B1` shows `μW = ν(int I) − ν(F(I)) ≥ 0` together with `ν(int I) ≤ ν(I) = ν(F(I))` gives
   `μW = 0`.)
2. `W := int I \ F(I)` is open (`int I` open, `F(I)` compact hence closed in the Hausdorff `Σ'`) and
   `ν(W) = 0`. By (L)(iii) `ν` is positive on nonempty open sets, so `W = ∅`, i.e. `int I = F(I)`.
3. `int I = F(I)` is the image of the compact `I`, so it is compact; it is open and nonempty. So `Σ'`
   has a nonempty compact open subset, contradicting Corollary C+N. Hence no such `I` exists. QED.

Theorem B is exactly residual m1-margin-r28. `M` in the program assembles `A1–A3`, `B1–B3` and
`L`; the pure arithmetic of steps 1 and 3 is machine-checked, the dynamical input is (L) and the
topology is Lemmas N2 and C.

**Why "returns for ever" matters.** Theorem B is a statement about `I` alone and does not need the
orbit. "Returns for ever" enters only through the certificate: a robust enclosure's points must all
be in `U` (K5 C1–C3 certify the return on every box), so `I ⊆ U`; the orbit's launches then lie in
`I`. A non-returning orbit can be covered by a certificate with a **tail** (K5 C4), which is escape 2
below — that is why K5's "closes class L and K when the tail is covered" is true: closure comes from
the tail, not the enclosure.

## 6. Proposition S: sharpness (each hypothesis is necessary)

**Proposition S.** Theorem B is sharp.

1. **Without (L) it is false.** On `Σ' = R`, `F(x) = x/2` is injective and continuous, `I = [-1, 1]`
   is compact, and `F(I) = [-1/2, 1/2] ⊆ (-1, 1) = int I` — a strict image with a compact set — yet
   `ν(F(I)) = 1 < 2 = ν(I)`: no measure preservation. So the impossibility genuinely needs (L), not
   only injectivity; a plain contraction gives the robust image. (Program: `S1`, exact.)
2. **Without (N) it is false.** On a **compact** section (a 2-torus) with an area-preserving map,
   `I` = the whole section is compact and open at once, `int I = I`, and `F(I) = I ⊆ int I` with
   equality: a robust enclosure exists trivially. So the impossibility is exactly the failure of (N),
   i.e. the existence of a compact open part. (Program: `S2`, exact.) This is the shape of every known
   positive instance of M1 (the H band), section 7.
3. **Without compactness it is vacuous.** A "finite enclosure" is compact by definition (a finite
   union of closed boxes); dropping compactness is dropping the finite certificate.
4. **The non-robust case is not covered, and Theorem A says why.** A plain enclosure `F(I) ⊆ I`
   with images touching `∂I` survives Theorem B; Theorem A shows it carries a compact `F`-invariant
   core `K` of full measure, with `I \ F(I)` ν-null. So the sharp boundary between "impossible" and
   "possible" is exactly: the certificate must contain a compact invariant set (`K`), which is
   non-open and tight at its boundary, or a tail.

## 7. Consequence for a rational start, and the H interface

**Corollary (per-start).** For an orbit that returns for ever, all its launch states lie in `U`. A
robust enclosure over them is impossible (Theorem B). So a per-start M1 certificate is one of:

* **escape 1 — a tight-boundary (non-open) invariant set.** By Theorem A this is the shape a
  non-robust enclosure takes: a compact set `I` with `F(I) = I` exactly (or `F(I) ⊆ I` with a
  full-measure invariant core `K`). This is the non-open invariant set of A7
  (`b4-m1-margin-positive-02`, `b4-m1-margin-a7`, residual r45). **Honest correction:** the previous
  version claimed such a certificate "needs `F(∂I) ⊆ ∂I` by invariance of domain". That is a
  heuristic, flagged by K5 itself and not proved for a general box union; what is proved here is only
  `ν(I \ F(I)) = 0` and the existence of the invariant core `K`.
* **escape 2 — a tail (K5 C4).** Boxes marked *tail* carry points that never launch again; `F` is
  undefined there, so `I ⊆ U` fails and Theorem B does not apply. The tail part absorbs the measure
  that a returning part cannot. Its soundness is the all-time C4/M0 hypothesis, **not a finite check**.

**H interface (explicit).** The known positive instances of M1 are isosceles / polar-band: subtree H
supplies a **compact invariant set** `T ⊆ Σ'` (an invariant curve/band or torus) with `F(T) = T` and
a turn margin on it. Such a `T` is a *tight* invariant set: it is not open in `Σ'`, so `int_{Σ'} T =
∅` and `F(T) = T ⊄ int T`; it is escape 1, **not** a robust enclosure, and it does not contradict
Theorem B. This leaf does not use H; it states the interface only: **H provides the tight invariant
set `T` (escape 1); it cannot provide a robust enclosure, by Theorem B.** If instead the ambient
return space were itself compact (a section equal to a torus), (N) would fail and `T` would be a
robust enclosure — which is exactly Proposition S, clause 2. That dichotomy is the whole content.

**Where this sits.**

* **A4 / no open certificate** (`b4-m1-margin-a4`, `c2-m1-a4`). A4 rules out *relatively open* sound
  certificates near the GMPS horseshoe `cl(X)` and at the tangency class `T_d`, conditional on GMPS
  statements plus U and LS. Theorem B is H-free and GMPS-free and rules out the compact-enclosure
  *shape* everywhere on the section by measure. The two are complementary: A4 is a local obstruction
  near a special set; Theorem B is a global obstruction for one certificate shape.
* **A7 / non-open invariant set** (`b4-m1-margin-a7`, residual r45). Theorem A is the precise reason
  the certificate must be non-open, and identifies the exact object (`K`, a full-measure compact
  invariant core). A7 remains open: no exact tight `K` is exhibited for any rational start.
* **C7 / per-start B-O-P split** (`b4-m1-margin-positive-10`). The split sorts a start into bounded
  (B), oscillatory (O), escaping (R/P). Theorem B forces the **bounded** branch, if certified at all,
  into the non-open tight class; it says nothing about O or P.
* **Statement P pivot** (`CORE-c5-s2tail` section 5; `b4-m1-margin-positive-03`). Because the finite
  enclosure route fails, a rational start's compact/tail certificate needs either an exact
  non-semialgebraic invariant through a rational point (the OS2 thin-rational problem,
  `b4-m1-margin-positive-02` section 4) or the pivot P. The impossibility is exactly why P is the
  remaining route.

**What this does not do.** It does not construct a tight invariant set, does not decide any rational
start, does not close M1 or class K/L, and does not prove or refute statement P. It removes one
certificate shape (robust enclosure) and locates the two survivors.

## 8. What is shown, what is not, and the checks

**Shown by hand, in full:** Theorem A (section 2); Lemma C (section 4); Theorem B (section 5),
*given* (L) and (N); Proposition S (section 6); the Corollary and the H interface (section 7).

**Not shown, and named:** (L) Liouville (section 1, the program's single `sorry`) and **(N) Lemma
N2** — its statement is standard but the shrink-path proof in section 3 is incomplete (Remark 3.2),
so N2 enters as a join.

**Checked by the program (exact arithmetic, no float):** `A1` the measure kept along the chain
(`repeats`); `A2` the null leftover; `A3` the full-measure core; `B1` the strict image fills the
interior; `B2` the finite-union / flag count; `B3` the component-count arithmetic; `S1`,`S2` the
sharpness models; `N2x` the exact rational comparisons of the Remark 3.2 counterexample (gaps
positive, reciprocal bounds, budget `< −129`); `M` the assembly.

**Named `sorry` (the exact `--sorries` list): exactly one.**

* `L_the_flow_keeps_volume_and_the_return_map_keeps_the_flux_measure` — Liouville (div `X_H` = 0 ⇒
  volume kept; the Poincaré return map keeps the flux measure) plus existence, uniqueness and `C^1`
  dependence of the flow. Classical analysis; **not read from a text for this leaf.**

**What the program does not model (honest caveat).** The flow, the section `Σ'`, its components and
the map `F` are not modelled; `A1–A3`, `B1` carry the measure only as symbolic nonnegative reals, and
`B2`, `B3` carry the component flags as a finite model. So the dynamical input (L) and the two
topological inputs (Lemma N2, Lemma C) enter the program as modelling assumptions: section 4 proves
Lemma C by hand, but section 3 does **not** complete Lemma N2 (Remark 3.2). The program therefore
checks the *arithmetic* of the impossibility, not the flow.

**Not shown (open, not claimed):** existence of any tight invariant set; OS2 (exact rational
membership in an invariant torus); rational membership in the GMPS set `X`; statement P; the all-time
tail floor (C4/M0). `strict_closed = false`: the one named `sorry` (`L`) is still open, Lemma N2 is
a join, and no rational start is decided.

**Source honesty.** No paper is used as a premise. Liouville and the base point-set facts are textbook
and named; I did not read them from a text for this leaf. Lemma C is this leaf's own proof; Lemma N2
is stated as the join K5 J4 records, with its section-3 proof corrected to a join by Remark 3.2. K5
is cited as the origin of the statement and as the source of the robust-accept reading.

### Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
L=three_bodies/leaves/b4-m1-margin-a6-robust-enclosure-impossibility.chem.py
uv run chemlean $L && uv run chemlean --sorries $L && uv run ruff check $L && uv run ruff format --check $L
```

Exact results (see the program header for the printed `@main` line):

* `uv run chemlean $L` — prints the `@main` line and
  `not finished (11 theorems; resting 2 on sorry, 6 on assumptions)`; exit 0.
* `uv run chemlean --sorries $L` — lists exactly one named step,
  `L_the_flow_keeps_volume_and_the_return_map_keeps_the_flux_measure`, waiting for
  `M_no_robust_enclosure_for_a_forever_returning_orbit`; exit 0. ("resting 2" counts `L` plus the
  assembly `M` that uses it.)
* `uv run ruff check $L` — `All checks passed!`; `uv run ruff format --check $L` — `1 file already
  formatted`.

No float is used in any claim. `ruff`/`pytest` on the whole tree and `--sorries` on
`general_theorem.chem.py` are the final judge's; no file there changed. No other file was edited;
nothing was committed.
