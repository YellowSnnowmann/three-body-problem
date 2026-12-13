# b4-s2-tail-b4: the analytic / Herman-wall dichotomy on a floored fibre

Leaf `b4-s2-tail-b4-analytic-herman-wall-dichotomy`. Serves node S2 of `LEAF_B.md` (the infinite
compact tail) and the class-K question of strategy C. Program:
`b4-s2-tail-b4-analytic-herman-wall-dichotomy.chem.py` (`uv run chemlean FILE`, then `--sorries`).

Covers residuals **s2-tail-r42** (Q-wall / Herman), **s2-tail-r52** (CK-fat), **s2-tail-r56** (T1').

**Status: reduced, with the dichotomy itself proved.** The lemma asks to *decide* the slice-Herman /
Q-wall statement on each regular planar negative fibre. This leaf does not decide it — the statement
is Herman's open conjecture — and it does not pretend to. What it proves is the exact logical
skeleton: the four objects (fat floored set, wall, Lyapunov-stable set, T1') and the floored set `R`
are related by six unconditional implications, so that

* if `int_M R = ∅` (slice-Herman), then **CK-fat holds**, **no semialgebraic floored wall exists**,
  **no Lyapunov-stable compact invariant set lies in the open floored region**, and **T1' is false**
  — the thin / analytic route is forced;
* if instead `int_M R ≠ ∅` (equivalently a wall exists), then `R` contains **rational starts off the
  classical families** (up to Meyer's theorem), and the same class-K consequence holds.

In both branches, and unconditionally under C3\*, a **non-homographic** rational start has no class-K
certificate: S2(b) needs a certificate class outside the semialgebraic sets. The remaining open
content is exactly Statement P of the c5 core.

No claim is imported from Herman or from Xiang Yu. Both are only named as open questions.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| `three_bodies/leaves/s2-tail-sufficient-invariant.md` | **read in full this run.** Propositions 6, 7; Theorem 2; the remark after it (the "wall" as the frontier of a fat invariant set); section 4 (Q-wall), section 5 (Q-torus). Its J1 (Liouville volume on a regular level) is reused. |
| `three_bodies/leaves/c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md` | **read in full this run.** `R(d,S1)`, the families `Fam`, Theorem A (M(Q) dense in M, up to Meyer), Theorem 4 (dichotomy Int ⟺ Contains), Lemma C / J8 (Lyapunov stable ⇒ interior), T1', the explicit start. |
| `three_bodies/leaves/c5-s2tail-C4-class-K-certificates-force-a-classical-family.md` | **read in full this run.** Class K (K1–K3), C3\*, Theorem 1 (class-K ⇒ homographic under C3\*), Theorem 2 (converse), Proposition 6 (CK ⟺ CK-fat ∧ CK-thin), Corollaries 3, 4. |
| `three_bodies/leaves/c5-s2tail-C3-lower-dimensional-semialgebraic-invariant-sets.md` | **read in full this run.** C3\*, the family dimensions (≤ 4 in M), C3-rot, Lemma RR. |
| `three_bodies/leaves/c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md` | **read in full this run.** Theorem D (no compact open-and-closed piece of the fibre; `f = h + U − c²/2I` strictly subharmonic), Theorem A (fat certificate has a nonempty invariant frontier), Lemma E. |
| `three_bodies/leaves/c5-s2tail-C1-weak-semialgebraic-barriers-are-whole-orbits.md` | **read in full this run.** Lemma T (abstract Liouville step), parts (a)–(d), Theorem 2 (the families carry no trap), C3\* ⇒ N. |
| `three_bodies/leaves/r2-g3-s2-tail-floor-invariant.md` | **read.** Proposition 1 (floor ⟺ precompact), Proposition 5 (barrier certificate), N1. The floor and the spin floor are not this leaf's subject. |
| `three_bodies/leaves/s2-compact-tail-omega-limit.md` | **read.** Theorem R (a robust certificate forces an open floored set), Corollary R2 (whole orbits), Corollary R3 (Herman ⟺ no robust certificate). |
| Herman, ICM 1998, section 7 | **quoted by note 9 and by the C-leaves; NOT read here.** Used only to *name* the open statement H_M. Nothing proved rests on it. |
| Xiang Yu, arXiv 1911.12269 | **abstract and excerpts read in the leaves; NOT read here.** Used only to call T1' open. No stability claim is imported. |
| Meyer's theorem / Hasse–Minkowski (Serre, *A Course in Arithmetic*, ch. IV) | **textbook, from memory, not re-read.** Named `sorry` where used (M(Q) dense in M). |
| Bochnak, Coste, Roy (semialgebraic dimension facts) | **not read.** Named `sorry` (J2 of the C-leaves). |
| Meyer–Schmidt, Roberts (Lagrange variational equations) | **not read.** Named only to mark the thin hypersurface case open. |

Hand joins, no program checks them:

* **J1.** Liouville volume on a regular level `M` is finite on compacts and positive on open sets
  (the `J1` of `s2-tail-sufficient-invariant`).
* **J2.** `gmin` and `diam` are continuous on `M` off collisions; `Fl` is compact.
* **J3.** Lyapunov stability of a compact invariant set `Λ` in `M`: for every neighbourhood `V` of
  `Λ` there is a neighbourhood `U` with `φ_t(U) ⊆ V` for all `t ≥ 0`.
* **J4.** C5, Theorem A: `M(Q)` is dense in `M` (Meyer), and C5, Lemma 3: `Fam ∩ M` is closed in
  `M` with empty interior (dimension ≤ 2 for `L0 ≠ 0`).
* **J5.** C4, Theorem 1: under C3\*, a class-K certificate for an `L0 ≠ 0` start forces the start to
  be homographic; C4, Theorem 2: the converse.

No float run is used. The program is exact rational arithmetic and finite boolean logic.

## 1. Setting and the five objects

Planar, `G = 1`, positive rational masses `m_1, m_2, m_3`, centre of mass at rest. Let
`M = M_{E0,L0} = {E = E0, L = L0}` be a **regular planar negative fibre**: `E0 < 0`, `L0 ≠ 0`, and
`(E0, L0)` a regular value of `(E, L)` (so no relative equilibrium lies on `M`). Then `M` is a
smooth 6-manifold off collisions, and the flow `φ_t` keeps a Liouville volume `μ` on it (J1).
`gmin(x)` is the least mutual distance, `diam(x)` the largest. Fix rational `d > 0`, `S1 > 0`.

    Fl = Fl(d,S1) = {x ∈ M : gmin(x) ≥ d, diam(x) ≤ S1}      (closed, compact; J2)
    O  = O(d,S1)  = {x ∈ M : gmin(x) >  d, diam(x) <  S1}     (open, O ⊂ Fl, cl O = Fl)
    R  = R(d,S1)  = {x ∈ M : φ_t(x) ∈ Fl for all t ≥ 0}       (the floored set)

`R` is closed (intersection over `t` of the closed sets `φ_t^{-1}(Fl)`), forward-invariant, and
compact (`R ⊆ Fl`). `Fam` is the union of the classical families (collinear, mirror-isosceles,
homographic), semialgebraic and explicit.

The five objects of the dichotomy.

* **H_M** (slice-Herman): `int_M R(d, S1) = ∅`.
* **FatFl**: there is a compact forward-invariant `A ⊆ Fl` with `int_M A ≠ ∅`. This is the **wall**
  route: the frontier `∂A` of such an `A` is the invariant hypersurface of
  `s2-tail-sufficient-invariant` section 4 (a wall bounds the fat region).
* **CK-fat**: no such `A` that is **semialgebraic** in `(q, v, 1/r)` exists. (Leaf C4.)
* **Lyap**: there is a compact forward-invariant `Λ ⊆ O` that is Lyapunov stable in `M` (J3).
* **T1'**: the circle `Λ_Lag` of rotations of the Lagrange equilateral relative equilibrium is
  Lyapunov stable in its level `M` (for some rational Routh-stable masses).

Class K is that of leaf C4 (K1–K3): a closed semialgebraic `A ⊆ Fl`, forward-invariant, reached by
the validated flow of `x0`. A class-K certificate of `x0` is exactly a point of `R`, proved.

## 2. The exact equivalences (unconditional)

**Lemma 2.1 (`int R` is forward-invariant).** `W := int_M R` is open and `φ_t(W) ⊆ W` for `t ≥ 0`.

*Proof.* `W` is open. Let `x ∈ W`. `R` is compact and collision-free, so `φ_t` is a diffeomorphism
of a neighbourhood of `R` onto its image. `φ_t(W)` is open and `φ_t(W) ⊆ φ_t(R) ⊆ R`, since `R` is
forward-invariant. An open subset of `R` lies in `int R = W`. So `φ_t(W) ⊆ W`. ∎

**Lemma 2.2 (FatFl ⟺ ¬H_M).** `FatFl` holds iff `int_M R ≠ ∅`.

*Proof.* (⇒) `A ⊆ Fl` forward-invariant, so `A ⊆ R`; hence `int A ⊆ int R ≠ ∅`.
(⇐) Take `A = R`: compact, forward-invariant, `int R ≠ ∅`. ∎

**Corollary 2.3 (Q-wall ⟺ ¬H_M).** The wall route exists iff `int_M R ≠ ∅`. Indeed, if `FatFl`
holds then `A' = cl(int A)` is compact, forward-invariant (Lemma 2.1 with `A`) and inside `Fl`, with
`int A' = int A ≠ ∅`, and its frontier `∂A'` is a nonempty invariant hypersurface of `M` (C1, part
(b); dimension `5 = dim M − 1`). Conversely a wall (an invariant hypersurface bounding a fat floored
region) gives `FatFl`. So **Q-wall is exactly the negation of slice-Herman**, not merely related to
it.

**Lemma 2.4 (Lyap ⇒ ¬H_M).** If a compact forward-invariant `Λ ⊆ O` is Lyapunov stable in `M`, then
`int_M R ≠ ∅`.

*Proof.* `O` is open and `Λ ⊆ O` is compact, so `ε := dist(Λ, M \ O) > 0` and the `ε`-neighbourhood
`N_ε(Λ) ⊆ O`. By J3 there is `δ > 0` with `φ_t(N_δ(Λ)) ⊆ N_ε(Λ) ⊆ O ⊆ Fl` for all `t ≥ 0`. So
`N_δ(Λ) ⊆ R`; it is open and nonempty, so `int R ≠ ∅`. ∎

**Lemma 2.5 (T1' ⇒ Lyap).** If `Λ_Lag` is Lyapunov stable in `M` and `Λ_Lag ⊆ O`, then `Lyap`
holds, hence `int_M R ≠ ∅`.

*Proof.* `Λ_Lag` is compact (a circle of relative equilibria) and forward-invariant. Apply Lemma 2.4
with `Λ = Λ_Lag`. ∎

The exact arithmetic of the T1' witness is in the program: masses `(1, 1/100, 1/1000)`,
`β = σ/M² = 3670/340707 < 1/27`, off the six resonances; the equilateral side `a = M = 1011/1000`,
with `d = 1`, `S1 = 2`, so `Λ_Lag ⊆ O` with clearance `ε = min(a − d, S1 − a) = 11/1000 > 0`. The
Lagrange level is rational (`L = σ`, `E = −σ/(2M)`). This is the constant the "once" of Lemma 2.4
uses.

**Lemma 2.6 (H_M ⇒ CK-fat).** If `int_M R = ∅` then no compact forward-invariant `A ⊆ Fl` —
semialgebraic or not — has `int_M A ≠ ∅`. In particular CK-fat holds.

*Proof.* Such an `A` would satisfy `int A ⊆ A ⊆ R`, so `int A ⊆ int R = ∅`, contradiction. ∎

This is C4's "CK-fat follows from Herman for the slice", with the observation that semialgebraicity
is not used: the implication is unconditional and trivial. (The half that needs C3\* is the
converse, that no semialgebraic fat set exists even when `int R ≠ ∅`.)

## 3. Branch I: H_M. The thin / analytic route is forced

**Theorem 3.1.** Assume `H_M` (`int_M R = ∅`). Then

1. `¬FatFl` (Lemma 2.2): no compact forward-invariant floored set has interior — no wall;
2. **CK-fat** (Lemma 2.6): no compact forward-invariant **semialgebraic** floored set has interior;
3. `¬Lyap` (Lemma 2.4): no compact forward-invariant set in `O` is Lyapunov stable in `M`;
4. **`¬T1'`** (Lemma 2.5): the Lagrange circle is **not** Lyapunov stable in its level.

*Proof.* Immediate from the lemmas. `¬FatFl` and `¬Lyap` are contrapositives; `¬T1'` follows because
T1' plus `Λ_Lag ⊆ O` would give `Lyap`, hence `int R ≠ ∅`, against `H_M`. ∎

Part 4 is the negative decision of T1' that the task asks for, made **relative to H_M** (which is
open). Part 2 is residual r52.

**What "forces the thin / analytic route" means precisely.** Under `H_M`, `R` has empty interior, but
it is still a nonempty closed set (the start is in it). Two certificate types remain.

* **Thin semialgebraic.** A measure-zero semialgebraic invariant `A ⊆ Fl` (a periodic orbit, an
  invariant hypersurface of dimension ≤ 5). This is CK-thin / C3\*, open, and C4 §6 shows its curve
  case is "a periodic orbit with semialgebraic phase curve is homographic", still open. `H_M` does
  **not** rule it out: an invariant hypersurface inside `Fl` has empty interior and is compatible
  with `int R = ∅`. So the dichotomy "wall vs torus" is **not exhaustive** — the thin hypersurface
  case sits between them. (This is the same non-exhaustiveness the earlier leaves flagged.)
* **Non-semialgebraic (analytic).** A KAM torus through `x0`, or any non-semialgebraic invariant
  set. This is the Q-torus route of `s2-tail-sufficient-invariant` §5, needing an a posteriori KAM
  theorem in three degrees of freedom and a rational point on the torus; both open.

## 4. Branch II: ¬H_M. Rational starts appear

**Theorem 4.1.** Assume `¬H_M` (equivalently `FatFl`, equivalently a wall exists). Then
`R(Q) \ Fam ≠ ∅`: there is a rational start whose forward orbit keeps `gmin ≥ d` and `diam ≤ S1`,
and which is not on a classical family.

*Proof.* `¬H_M` gives `int_M R ≠ ∅`. By J2, `int R` is open and nonempty and `Fam` is closed with
empty interior (C5, Lemma 3: for `L0 ≠ 0`, `Fam ∩ M` has dimension ≤ 2), so `int R \ Fam` is open
and nonempty. By C5, Theorem A — `M(Q)` is dense in `M`, which rests on Meyer's theorem (`sorry`) —
`int R \ Fam` contains a rational point `x0`. This `x0 ∈ R` is floored for all time and off `Fam`.
∎

**Corollary 4.2 (T1' positive branch).** If `T1'` holds (with `Λ_Lag ⊆ O`, which the program
verifies for the masses `(1, 1/100, 1/1000)` at `d = 1`, `S1 = 2`), then `int_M R ≠ ∅` (Lemma 2.5)
and Theorem 4.1 applies: rational floored starts off `Fam` exist. They lie in the `ε`-neighbourhood
of `Λ_Lag` (`ε = 11/1000`), not on `Λ_Lag` itself: an equilateral triangle has no rational vertex
set, so no rational point lies on the Lagrange circle (program `sorry`, the J6 of C5).

**Remark (the wall is not the thing class K needs).** Under `¬H_M` the wall exists as the set `R`
(or `cl(int R)`), but `R` is in general **not** semialgebraic: it is a closed set built from KAM
tori and their closures, Cantor-like in the parameters. So `¬H_M` does not produce a class-K
certificate. This is not a defect of the argument: C4, Step B, shows that under C3\* **no**
semialgebraic fat floored set exists, so the fat set is non-semialgebraic even when it exists.

## 5. The three-way structure, and C3\*

Collecting the honest relations, with `H := H_M`:

| Statement | Relation | Status |
| --- | --- | --- |
| `FatFl` (wall) | `⟺ ¬H` | proved (Lemma 2.2) |
| `Lyap` | `⇒ ¬H` | proved (Lemma 2.4) |
| `T1'` (+ `Λ_Lag ⊆ O`) | `⇒ Lyap ⇒ ¬H` | proved (Lemma 2.5) |
| `CK-fat` | `⇐ H` | proved, unconditional (Lemma 2.6) |
| `CK-fat` | `⇐ C3*` | C4, Step B (conditional) |
| `CK-fat` | `⇐ Herman-slice` | = the row above (C4, Prop. 6) |

So `CK-fat` is **intermediate**: `¬H` is compatible with `CK-fat` (the program checks this
assignment). The intermediate case — `int R ≠ ∅` but no semialgebraic fat certificate — is exactly
what C3\* produces, since C3\* + J3 (Step B of C4) kills every semialgebraic fat floored set
regardless of `H`. The three regions of the fibre are therefore:

1. `H` holds: no fat floored set of any kind. Class K fails; thin/analytic route only.
2. `¬H` with `CK-fat`: a fat floored set exists but is non-semialgebraic. Class K still fails; an
   analytic certificate is needed.
3. `¬CK-fat`: a semialgebraic fat floored certificate exists. Under C3\* this region is **empty**.

The task's dichotomy ("empty int R" vs "wall or Lyapunov-stable set") is regions 1 vs 2 ∪ 3. It is
exhaustive for the *fat* question, and it decides T1' negatively in region 1. It is silent on the
thin semialgebraic hypersurfaces (CK-thin), which is why it is a reduction and not a decision.

## 6. The parent consequence for class K and S2

**Theorem 6.1 (class-K completeness).** Assume C3\*. Then for a start with `L0 ≠ 0`:

* a class-K certificate exists **iff** the start is homographic (C4, Theorems 1 and 2);
* hence a **non-homographic** rational start has **no class-K certificate**, whether or not `H_M`
  holds (Theorem 6.1 is independent of the branch; by §5, C3\* gives `CK-fat` in both).

*Proof.* C4, Theorem 1 (under C3\*, a class-K certificate forces homographic) and Theorem 2 (every
homographic bound spinning start has one, with `T = 0`). The branch-independence is §5. ∎

**Consequence for S2(b).** S2 must return a finite certificate of `NB(d, S1)(y)` (no later launch,
all gaps `≥ d` for `t ≥ t0`) for every rational `y` of that fate (T2/T3). Theorem 6.1 says the
semialgebraic class K cannot supply it for a non-homographic `y`. So:

* in **region 1** (`H_M`), the certificate must be non-semialgebraic and non-robust — an analytic
  invariant torus through `y`, or the orbit's own (non-finitely-given) closure;
* in **region 2** (`¬H_M`, `CK-fat`), a fat floored set exists but is non-semialgebraic; again the
  certificate is analytic;
* only the homographic starts (Euler with a rational ratio, per C4, Corollary 3) are covered by K,
  and for many rational masses (e.g. `(1, 2, 3)`) there are none at all.

Either way, **S2(b) for S2 needs a certificate class beyond the semialgebraic sets.** The exact
residual is Statement P of the c5 core: *is every rational start with an all-time gap floor
homographic?* If yes, class K plus a finite search decides S2(b) (C4, Corollary 4). If no, T2/T3
must admit an analytic certificate class, and no such class is currently proved for any non-homographic
rational start.

This leaf does not close S2. It removes the fat/semialgebraic half from the interface (Lemma 2.6 and
C4, Step B) and leaves the master statement H_M, its negation, and the thin case.

## 7. Sub-lemmas (program names; exact or logic)

Checked exactly by `chemlean`:

1. `the_lagrange_level_of_these_masses_is_rational` — `ω² a³ = M`, `L = σ`, `E = −σ/(2M)`.
2. `the_lagrange_masses_are_routh_stable_and_off_the_resonances` — `β = 3670/340707 < 1/27`, off
   the six resonances.
3. `the_lagrange_circle_sits_inside_the_open_floored_region` — `d < a < S1`, `ε = 11/1000`.
4. `the_mass_laplacian_of_one_over_inertia_vanishes_in_the_plane` — `Lap_m(1/I) = 0`, `Lap_m I = 8`.
5. `the_dichotomy_is_exhaustive_and_decides_the_branch_consequences` — the finite logic of §5,
   over all 32 assignments, checking `H ⇒ CK ∧ ¬Fat ∧ ¬Ly ∧ ¬T1`.
6. `the_other_branch_gives_interior_and_is_not_vacuous` — `¬H ∧ CK-fat` is consistent.

Named `sorry`:

7. `no_rational_point_lies_on_the_equilateral_circle` — `3` is not a rational square; the shoelace
   area of an equilateral triangle (C5, J6).
8. `the_mass_laplacian_of_the_potential_is_positive_in_the_plane` — `Lap_m U = Σ (m_a + m_b) r_ab^{−3}`
   (C2, §4.4).
9. `nonhomographic_rational_starts_need_a_certificate_beyond_class_K` — C4, Theorems 1, 2 and
   Corollaries 3, 4, composed by hand (§6).

The model-level lemmas 2.1–2.6, Corollary 2.3, Theorems 3.1, 4.1, 6.1 are proved by hand above
(with J1–J5) and are not program facts; the program checks only the arithmetic and the truth-table.

## 8. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-b4-analytic-herman-wall-dichotomy.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-b4-analytic-herman-wall-dichotomy.chem.py
```

The first prints the witness line and reports "not finished (10 theorems; resting 4 on sorry)". The
second lists the three `sorry`s of §7 (items 7, 8, 9). The full test suite, ruff, and `--sorries` on
`general_theorem.chem.py` were not run (as instructed). No other file was edited; nothing committed.
Subtree H was not touched.
