# b4-o-oscillatory-c8-pi2-trichotomy

Group **o-oscillatory**, lemma **b4-o-oscillatory-c8-pi2-trichotomy**. Serves node **O**
of [LEAF_B.md](../../LEAF_B.md), residual ids **o-oscillatory-r46** (O is Pi-2 and the FH
trichotomy), **o-oscillatory-r47** (Chazy partition totality and the shape of P), and
**o-oscillatory-r48** (the non-wandering corollary and the premise (Z)). Kind: impossibility /
structural (strategy C). Program:
[b4-o-oscillatory-c8-pi2-trichotomy.chem.py](b4-o-oscillatory-c8-pi2-trichotomy.chem.py).

This is the second pass. It does not repeat the first pass's reduction. Four things change:
the trichotomy is **sharpened to (B) or (C)** (the disjunct (A) is redundant) and **decided to
(C)** under Herman; the second conjunct of the task's lemma is **pinned to a single arithmetic
statement** (a rational oscillatory start with a Zariski-dense orbit); the two textbook steps
**J3a and J3b are discharged** (J3b is machine-checked as a polynomial identity, J3a gets a
complete hand proof); and the non-wandering corollary is given its **correct unconditional form**
(the mu-support of R_d, not X_d). What remains open is stated exactly.

## Status

**reduced, sharpened.** The lemma is a conjunction of four clauses. Clauses 1 (O is Pi-2),
3 (Chazy totality and the shape of P) and 4 (the non-wandering corollary) are proved, each
conditional only on explicit named steps. Clause 2, "O admits no Sigma-1-complete certificate",
is **not provable from anything in the frame** and is **pinned** (Section 3) to a concrete open
statement. The trichotomy itself is **decided**: (B) or (C) exhaustively, and (C) under Herman.
No rational start is decided; no positive O1-O3 certificate is produced.

* **Clause 1 (r46, Section 1).** O is Pi-2 relative to X. Rests on J1 and J2. The program
  checks the exact level arithmetic. J2 is load bearing: without it O is only Sigma_3.
* **Clause 2a (r46, Section 2).** `O in Pi_2` does **not** entail `O not in Sigma_1`: two models
  of the class-bounds axioms disagree on `O in Sigma_1` (program-checked). So the inference
  "Pi-2, hence no Sigma-1 certificate" is refuted.
* **Clause 2b (r46, Section 3).** Under FH and completeness, the scheme forces **(B) or (C)**
  (Theorem D', sharpened: (A) "Z empty" is subsumed by (C)). Under the Lemma NL plus Herman
  (HND), **(B) is false**, so **(C) holds**: every accepted witness is thin. This is the decision
  of the trichotomy. It uses LIO, the Lemma, F1 and HND only; it does **not** use (Z).
* **Clause 2c (r46, Section 3.3).** Under FH + HND + R3 the second conjunct is *sandwiched*:
  ZD (some rational O start has a Zariski-dense orbit) **implies** "O admits no Sigma-1-complete
  certificate", and the two are equivalent modulo the S2/A1 exact-structure route. So the task's
  clause 2 is a single, named, open arithmetic statement, not an independent mystery.
* **Clause 3 (r47, Section 4).** X = B (union) P (union) O is the tautological (limsup, liminf)
  case split, **proved with no sorry**. The pair is fixed by connectedness (**J3a, complete hand
  proof**) and the energy splits by Jacobi (**J3b, machine-checked polynomial identity**).
* **Clause 4 (r48, Section 5).** With (Z) the corrected corollary holds (on LIO, BAI, BAIR,
  HND, Z). Without (Z) the un-premised version is **refuted**, and the correct unconditional
  statement is: the mu-support of R_d in X_d has empty interior.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| J1 flow computability on X | `r2-g9-t3-flow-computable.md` (**read**: header, sections 0, 1, 4, 7, and the two prover identities). Named sorry. |
| J2 two-quantifier escape test, constants `a = P/e`, `b = 4a + 10 h2/M` | `r2-g9-t3-escape-two-quantifier.md` (**read**, whole). Named sorry. |
| J3a connected half line has one close pair | **Hand proof below**, resting on "an interval is connected" (textbook, not read). *Discharged.* |
| J3b Jacobi split `E = E_pair + h - c` | **Machine-checked** below (`the_jacobi_kinetic_energy_split`); potential part definitional. *Discharged.* |
| Chazy totality and the shape of P | `r2-g9-t3-chazy-partition.md` (**read**, whole). |
| J4 witness-search = semidecision; sigma-1 = one kind of T3 | `r2-g9-t3-coverage-reduction.md` (**read**, whole). |
| J5 class table, necessity of three sigma-1 sets | `t3-necessary-semidecidability.md` (**read**, whole). |
| FH, TS, HS, KOL, INV, R3 (format and the known regimes) | `r2-g9-t3-oscillatory-sigma1.md` (**read**, whole). |
| NL the non-wandering Lemma for R_d (sharp form, = Lemma' of `c4-t3-s1-l2`), and (Z) | `c4-t3-s1-l2-oscillatory-interior-is-nonwandering.md` (**read**, whole); consolidated in `b4-o-oscillatory-arithmetic-nonwandering.md` (**read**, header and section 0). |
| The M1 / H interface (turn identity, spread of M1) | `b4-o-oscillatory-c9-m1-interface.md` (**read**, sections 0, 1). |
| Herman (HND), Kolmogorov (KOL), Chazy 1922, Alekseev, Marchal-Saari 1976, Moeckel 2007, GMPS 2022, Lojasiewicz (TS), Liouville, Baire | **Quoted, not read.** They name hypotheses or the state of the art; only HND, LIO, BAI, Z, TS are load bearing, and each is a named hypothesis / named sorry, not a proved fact. |
| source bodies note 41, note 143, Alekseev, BFM, GMPS | pinned to interfaces in the sibling leaves `b4-o-oscillatory-cycle-calculus.md`, `b4-o-oscillatory-real-notes143.md`, `b4-o-oscillatory-c9-m1-interface.md` (**read**: headers). Nothing here is re-proved from them. |

A float run is a guess; none is used. The program is exact.

## 0. Setting

`X` is the promise set: rational starts (rational masses, positions, velocities, gravity, hit
distance `d > 0`) with `E < 0`, no hit for all `t >= 0` (NOHIT(d)), and no escape with positive
limit speed. `size(x,t)` is the largest mutual distance at time `t`; it is continuous in `t`.
Relative to `X`:

* **B** = `{x in X : limsup_t size(x,t) < inf}` (bounded);
* **P** = `{x in X : liminf_t size(x,t) = inf}` (parabolic escape);
* **O** = `{x in X : limsup_t size = inf and liminf_t size < inf}` (oscillatory).

`Z` is the set of rational oscillatory starts. **Reading of `O` and `Z` (two readings, kept
distinct).** For the class bounds of Sections 1-2, `O = X \ (B ∪ P)` is read as a set of *rational*
starts (the reading of `r2-g9-t3-coverage-reduction`), so `Z = O`. For the trichotomy of Section 3,
`O` is the flow-invariant *oscillatory set* and `Z = O ∩ Q^N` is its rational part (the reading of
`r2-g9-t3-oscillatory-sigma1`, which needs flow-invariance and nonempty interior). Then (B) of
Theorem D' is a statement about the invariant set `O`, while (C), the completeness hypothesis and
the certificate question are about the rational starts `Z`. (This is the project-wide reading of a
"start": the fixed rational data, with the orbit real.) A certificate
scheme for O is a decidable relation `V_O(x,w)`; its accepted set is `A_O = {x : exists w
V_O(x,w)}`. It is *complete on X* if every `x in O` is accepted, *sound on X* if every accepted
`x in X` lies in O. `O` is **Sigma_1 relative to X** iff such a scheme exists (J4). The **format
hypothesis FH** (J5, t2 Theorem 5 read as a format): every accepted O-witness is a rational time
`t_w`, a closed rational box `Y_w`, and `V_w` either `M` (the energy level) or a flow-invariant
real algebraic Q-set, with `Phi_{t_w}(x) in Y_w cap V_w` and every point of the box∩set of kind O.

## 1. O is Pi-2 relative to X (r46, Clause 1)

For fixed rational `t` and `R`, `size(x,t) <= R` is closed and `size(x,t) > R` is open; by J1 the
first is Pi_1 and the second Sigma_1 uniformly in `x`, and `forall t` absorbs into the Pi_1.

* **B is Sigma_2**: `B = exists R forall t [size <= R]`.
* **P is Sigma_2** using J2: `x` escapes iff there is a pair `{i,j}` and a rational `T` with
  `r_ij(t) <= a` and `R(t) >= b` for all `t >= T`, matrix closed. Without J2, P is only Pi_3
  (`forall R exists T forall t [size >= R]`).
* **O is Pi_2**: `O = X \ (B ∪ P)`, the complement in X of a Sigma_2 set.

The program checks the level arithmetic (`the_pi2_bound_of_O`). Without J2 the direct bound is
weaker: `O = {limsup = inf} ∩ {liminf < inf}` is a Pi_2 set meet a Sigma_3 set, hence Sigma_3.
J2 is what lowers O to Pi_2. This is the best available bound; no lower bound on O is known for
rational starts (J5, section 3).

## 2. Pi-2 does not decide Sigma-1 (r46, Clause 2a)

The task's phrase is a conjunction: "O is Pi-2 **and** admits no Sigma-1-complete certificate".
The first conjunct is Section 1. The second does **not** follow from it, so it must be attacked
directly (Sections 3 and 3.3); here we record that the class bound is silent.

**Theorem (separation).** The class-bounds axioms

> (Ax) `u = B ⊔ P ⊔ O`; `Sigma_1 ⊆ Sigma_2` are classes of subsets of `u`; `B, P in Sigma_2`;
> `O in Pi_2 := co-Sigma_2`,

hold in a frame with `O in Sigma_1` and in a frame with `O not in Sigma_1`.

*Proof.* `u = {0,1,2}`, `B={0}`, `P={1}`, `O={2}`. **Model A** (`Sigma_1 = Sigma_2 =` all
subsets): (Ax) holds and `O in Sigma_1`. **Model B** (`Sigma_1 = {∅,{0},{1},{0,1}}`,
`Sigma_2 =` all subsets): (Ax) holds and `O not in Sigma_1` (its complement `{0,1}` is in
`Sigma_2` but `O` is not in `Sigma_1`). [] (Program-checked:
`class_bounds_do_not_decide_the_sigma1_status_of_O`.)

**The classical witness.** The halting set `H` is Sigma_1-complete, `H^c` is Pi_1-complete hence
not Sigma_1, and `Pi_1 ⊆ Pi_2`; so `H^c` is a Pi_2 set that is not Sigma_1. Thus Pi_2 forbids
nothing. **Consequence.** The inference "O is Pi-2, hence O is not Sigma_1, hence no complete
certificate exists" is refuted. By J4 the second conjunct is exactly T3-O, the open
arithmetic-dynamical question. What the Pi-2 bound does give is a *fence*: it cannot be used to
close O, and any closure must be arithmetic (Section 3.3).

## 3. The FH trichotomy, sharpened and decided (r46, Clauses 2b, 2c)

Restates `r2-g9-t3-oscillatory-sigma1` sections 3-7, with two sharpenings.

Witness types for an accepted `w` of a start `x in Z`: **(1) robust** `V_w = M` and
`int_M(Y_w) ∩ U_{t_w}` nonempty; **(2) variety** `V_w ∩ M` invariant, real algebraic over Q, with
empty interior in M; **(3) degenerate** `V_w = M` and `int_M(Y_w) ∩ U_{t_w}` empty. Types 2 and 3
are **thin** (their `T_w ∩ U` has empty interior in M).

### 3.1 Theorem D' (sharpened: (B) or (C), not (A)/(B)/(C))

*Assume FH and completeness for O on Z (every `x in Z` has an accepted witness). Then*

* **(B)** `O` has nonempty interior in `M` (so positive Liouville measure on M); **or**
* **(C)** every accepted witness of every `x in Z` is thin, so `Z` lies in a countable union of
  sets `S_w = Phi_{-t_w}(T_w ∩ U_{t_w})` of empty interior in M.

*Proof.* If some accepted witness of some `x in Z` is type 1, then `V = int_M(Y_w) ∩ U_{t_w}` is
open nonempty, every point of `T_w` has kind O (FH), and kind is invariant under `Phi_{t_w}`, so
`Phi_{t_w}^{-1}(V)` is a nonempty open subset of O: that is (B) (Prop C of the r2 leaf). Otherwise
no accepted witness of any `x in Z` is type 1; the types are exhaustive, so every accepted witness
of every `x in Z` is type 2 or 3, which is (C). [] (Skeleton program-checked:
`the_complete_scheme_forces_B_or_C_not_A`.)

**The first pass's disjunct (A) is redundant.** (A) was "`Z` empty". If `Z` is empty then (C)
holds vacuously: there is no `x in Z` to accept. So (A) ⊆ (C), and the exhaustive sharp form is
**(B) or (C)** (program-checked: `A_empty_start_set_satisfies_C_vacuously`). This is strictly
sharper than the first pass's `(A) or (B) or (C)`, which left (A) as a live open branch when it is
not a branch at all.

### 3.2 Under Herman the trichotomy is decided: (C)

**Theorem.** *Assume FH, completeness, the Lemma NL (an open set inside `R_d = B_d ∪ O_d` is
non-wandering; rests on LIO), and Herman HND (`int(Omega) = empty`). Then (B) is false, and by
Theorem D' (C) holds.*

*Proof.* (B) says `U := int_M(O)` is nonempty. Since `O ⊆ X ⊆ X_d` (the promise states are
NOHIT(d) with no positive-speed escape), `U ⊆ X_d` and `U ⊆ O ⊆ R_d`. Let `x in U` and `W` a
neighbourhood of `x`; then `W ∩ U` is open nonempty, so `mu(W ∩ U) > 0` (F1, positive density),
and `W ∩ U ⊆ U ∩ R_d ⊆ R_d`, so `mu(W ∩ R_d) > 0`. By Lemma' (NL) `x in Omega`. Hence
`U ⊆ Omega`, so `int(Omega) != empty`, contradicting HND. So `U = empty`, (B) is false, and
Theorem D' gives (C). [] (Skeleton program-checked: `under_HND_the_valid_disjunct_is_C`.)

This **decides** the trichotomy under HND: the valid disjunct is (C). Only LIO, F1, NL and HND
are used; **(Z) is not used here**. The first pass only said (A)/(C) both remain open under HND;
here (C) is forced and (A) is absorbed by (C).

### 3.3 The fence: the second conjunct is a Zariski-density statement

Restate (C) dynamically. Write the **tail** of a start `x` at time `s` as `{Phi_t(x) : t >= s}`
(kind is shift-invariant, so the tail of `x` is in O iff `x` is). Let

> **ZD** := "some rational O start has a tail whose Zariski closure is all of `M`."

**Necessary direction.** *Assume FH, HND (with NL, LIO) and R3. If T3-O holds, then ZD is false.*
*Proof.* T3-O gives a complete and sound FH scheme, so Theorem D' and Section 3.2 give (C): every
`x in Z` has a thin accepted witness `w`. If `w` is type 2, then `V_w` is a proper invariant real
algebraic Q-set and `Phi_{t_w}(x) in V_w`; invariance puts the tail from `t_w` inside `V_w`, so its
Zariski closure `W_x` is algebraic over Q, forward-invariant, and contained in `V_w ⊊ M`, hence
proper. If `w` is type 3, R3 converts it to type 2 and the same holds. So no `x in Z` has
`W_x = M`: ZD is false. [] (Contrapositive: **ZD ⟹ O admits no Sigma-1-complete FH certificate** —
a rigorous conditional impossibility.)

**Sufficient direction (the S2/A1 route).** *Conversely, if every rational O start `x` has an
invariant real-algebraic Q-set `V_x ⊆ O` containing its tail, given by an effectively enumerable
family with decidable membership, then T3-O holds.* *Proof.* The family is complete (covers every
`x in Z`), sound on X (each `V_x ⊆ O` has kind O throughout, by FH), and in the FH format (take
`t_w = 0`, `Y_w = M`, `V_w = V_x`). [] (This is the exact-structure route of `CORE-c4-t3.md`
section 6.)

**Consequence.** Under FH + HND + R3 the second conjunct of the task's lemma is *sandwiched*:
`ZD ⟹ ¬T3-O`, and `T3-O ⟹ ¬ZD`; the two meet modulo the `V_x ⊆ O` strengthening of the sufficient
direction. So the task's clause 2 is not a corollary of the Pi-2 bound (Section 2) and not an
independent mystery: it is the single named open statement ZD (a rational oscillatory start with
Zariski-dense tail) — the C3/H0 of `CORE-c4-t3.md`. In particular, under FH + HND there is **no
robust (type-1) FH certificate for O**: a certificate must route every rational O start through a
proper invariant algebraic structure. This is the precise obstruction asked for.

## 4. Chazy totality and the shape of P (r47, Clause 3)

### 4.1 Totality is the tautological case split (no sorry)

`limsup size` and `liminf size` are each finite or infinite, with `liminf <= limsup`; so the pair
`(finite, infinite)` never occurs. The three remaining pairs are exactly B (limsup finite), O
(limsup infinite, liminf finite), P (liminf infinite). This uses only that `size` is continuous,
hence its limsup and liminf lie in `[0, inf]`. So `X = B ⊔ P ⊔ O`: **totality is proved with no
sorry** (program: `the_cover_of_X_by_B_P_O_is_a_case_split`). Chazy's classification is not used.

### 4.2 J3a: the close pair is fixed (complete hand proof, discharged)

**Claim.** Let `H = [T, inf)`. Let `C_1, C_2, C_3 ⊆ H` be closed, pairwise disjoint, with
`C_1 ∪ C_2 ∪ C_3 = H`. Then at most one `C_k` is nonempty.

*Proof.* `H` is an interval in R, hence connected (textbook: every interval is connected). A
connected space is not the union of two disjoint nonempty closed subsets. Suppose `C_1` and `C_2`
are nonempty. Then `C_1` and `C_2 ∪ C_3` are closed (finite unions of closed are closed); they are
disjoint, since `C_1 ∩ (C_2 ∪ C_3) = (C_1∩C_2) ∪ (C_1∩C_3) = empty` by pairwise disjointness;
they are nonempty, since `C_1 != empty` and `C_2 ∪ C_3 ⊇ C_2 != empty`; and their union is `H`.
That is a separation of the connected `H`, a contradiction. So at most one `C_k` is nonempty;
since `H != empty` and the union is `H`, exactly one is nonempty. []

**Use.** In P (or in escape, size `-> inf`), choose `T` with `size > 2a` on `H`; by Steps 1-2 of
`r2-g9-t3-chazy-partition` (some pair is always within `a`; two pairs within `a` forces
`size <= 2a`) the sets `C_ij = {t in H : r_ij(t) <= a}` are closed (continuity of `r_ij`),
pairwise disjoint, and cover `H`. So one fixed pair `{i,j}` has `r_ij <= a` on all of `H`, and
`r_ik, r_jk -> inf`. The step rests on two textbook facts of topology, **not read** ("an interval
is connected"; "a connected space has no separation"). *Discharged*: the first pass held this as
the sorry `a_connected_half_line_has_one_close_pair`.

### 4.3 J3b: the Jacobi split of the energy (machine-checked, discharged)

Write `rho = x_0 - x_1` (one pair) and `R = x_2 - (m_0 x_0 + m_1 x_1)/(m_0+m_1)` (the third body
relative to the pair's centre of mass), in the centre-of-mass frame `m_0 v_0 + m_1 v_1 + m_2 v_2 = 0`.
Then

> `T = (mu/2)|rho'|^2 + (nu/2)|R'|^2`, with `mu = m_0 m_1/(m_0+m_1)`, `nu = m_2(m_0+m_1)/M`, `M = m_0+m_1+m_2`,

identically in the velocities and masses. This is the polynomial identity
`the_jacobi_kinetic_energy_split`, **checked by the prover** (eliminating `v_0` with
`v_0 = -(m_1 v_1 + m_2 v_2)/m_0`; the only assumption is `m_0, m_1, m_2 > 0`). The potential splits
by definition, `U = G m_0 m_1/r_01 + c`, `c = G m_2(m_0/r_02 + m_1/r_12) >= 0`. Hence

> `E = T - U = E_pair + h - c`, `E_pair = (mu/2)|rho'|^2 - G m_0 m_1/r_01`, `h = (nu/2)|R'|^2 >= 0`, `c >= 0`,

with `h >= 0` checked as a sum of squares (`the_outer_kinetic_energy_is_nonnegative`). The program
also checks the consequence used by J2: with `E < 0`, `c <= |E|/2`, `h >= 0` one gets
`E_pair <= E/2 < 0` (`the_pair_is_bound_once_the_far_body_is_far`). *Discharged*: the first pass
held this as the sorry `the_jacobi_split_of_the_energy`. With J3a and J3b shown, the shape of P
(the fixed bound pair with pair energy `<= E/2 < 0`) is supplied on this leaf, and the remaining
Step 5 (the leaver's speed tends to 0) is the sibling leaf's, untouched here.

## 5. The non-wandering corollary, with and without (Z) (r48, Clause 4)

Setting of `c4-t3-s1-l2` / `b4-o-oscillatory-arithmetic-nonwandering`: `N` is the energy level,
`mu` Liouville measure, `d > 0`, `X_d` the promise states, `R_d = B_d ∪ O_d`, `P_d` the parabolic
class, `Omega` the non-wandering set.

**Lemma NL (named, sharp form = Lemma' of `c4-t3-s1-l2`).** *Fix `d`. Let `x in N` be such that
every neighbourhood `W` of `x` has `mu(W ∩ R_d) > 0`. Then `x in Omega`.* (The weaker form "`U`
open in `N` with `U ⊆ R_d` lies in `Omega`" follows, since `W ⊆ U` gives `mu(W ∩ R_d) = mu(W) > 0`.)
Proved in `c4-t3-s1-l2` by the counting argument (wandering bounds the overlap multiplicity of
`T^n W` by `T_0+1`; `R_d` visits the compact `K(R,d)` infinitely often; Borel-Cantelli); rests on
**LIO** only. `limsup size = inf` is not used. **Section 5.1 needs this sharp form**: there `U` is
inside `X_d = R_d ∪ P_d`, not inside `R_d`, so the weak form does not apply.

### 5.1 The corrected corollary, with (Z)

**Corollary (conditional).** *Assume LIO, BAIR (the promise set is Baire), HND, and the premise*

> **(Z)** `mu(P_d) = 0` *for every `d` (the parabolic class is null on the level),*

*then `X_d` has empty interior, and by BAI `X` has empty interior.* *Proof.* Let `U` open,
`U ⊆ X_d`. Then `U = (U ∩ R_d) ∪ (U ∩ P_d)`; by (Z), `mu(U ∩ R_d) = mu(U) - mu(U ∩ P_d) = mu(U)`,
and `mu(U) > 0` since `U` is open nonempty (F1). So every neighbourhood of every point of `U`
meets `R_d` in positive measure, so `U ⊆ Omega` by NL (the sharp form), contradicting HND. [] (Program:
`with_Z_the_wandering_obstruction_forbids_open_O_certificates`.)

### 5.2 The un-premised version is refuted; the correct unconditional form

Without (Z), reading `P_d` as *all* NOHIT(d) states with `size -> inf`, there are open sets of
hyperbolic escapes (positive limit speed): a slab of states with speed floor `v > 0` on a box of
positive measure lies in `P_d`, so `mu(P_d) > 0` and the un-premised corollary is **false** (the
slab-in-`P_d` containment is a hand join, as in `c4-t3-s1-l2`; the program
`scattering_states_give_positive_measure_unpremised` checks only the sign arithmetic `v > 0`,
`|box| > 0`). The correct statement, which
needs no (Z), is:

> **Corollary (unconditional in (Z)).** *Under LIO, HND, NL, the `mu`-support of `R_d` in `X_d`
> has empty interior.*

*Proof.* Let `S` be the set of `x` every neighbourhood of which meets `R_d` in positive measure
(the support of `mu` restricted to `R_d`, a closed set). By Lemma' (NL), `S ⊆ Omega`. If `S` had
interior, so would `Omega`, contradicting HND. [] (Program:
`without_Z_only_the_R_d_support_is_constrained`.) With (Z) the support of `mu|R_d` equals that of
`mu|X_d`, and Section 5.1 follows; without (Z) all the mass of `U` may sit on `P_d` and nothing is
forced about `U`. This gives the honest content of r48: **the un-premised claim is false; the
corrected claim holds with (Z); and without (Z) the true conclusion is the weaker support
statement.**

## 6. Interfaces

**To node O (O1, O2, O3).** This leaf fences the certificate format and produces no positive
O-certificate for any rational start. O2's condition (`limsup size = inf`) is the first clause of
O (Section 1); O1/O3 are the existence and transition obligations, unchanged and open (siblings
`b4-o-oscillatory-arithmetic-decision.md`, `b4-o-oscillatory-cycle-calculus.md`).

**Cross-node M1 / H interface (stated, left to the H fleet).** At a far turn `n` with radius
`R_n` and margin `u_n`, the turn identity (`c2-m1-a1`, sound-with-fixes, read via
`b4-o-oscillatory-c9-m1-interface.md`) gives a fixed `B > 0` with `R_n u_n <= B`, so **M1 holds
for one orbit exactly when `sup_n R_n < inf`**. The bounded case (P) is the obligation of subtree
H (H1-H7, H771-H774) and is the H fleet's; the oscillatory case (N) is the GMPS existence route
(r49/r50, the c9 leaf). This leaf edits no H file and asserts no H result. The premise (Z) and the
oscillatory classification of Section 4 are the O-side objects the interface consumes.

**Cross-node S2 / Case II interface (stated, not touched).** `c5-s2tail` Case II asks for a spin
floor on an infinite compact tail; its gate is the GMPS object U pinned in the c9 leaf. The
parabolic/oscillatory split of Section 4 is orthogonal to that gate; nothing here changes Case I
or Case II, and no dependency on H is introduced.

## 7. Verdict, sorries and checks

* **Proved (conditional on the named steps):** Clause 1 (O is Pi-2, on J1, J2); Clause 3 (Chazy
  totality with no sorry; J3a by hand; J3b machine-checked); Clause 4 (the corollary with (Z), on
  LIO, BAI, BAIR, HND, Z; and the unconditional support form, on LIO, HND, NL).
* **Decided (conditional on the named steps):** the FH trichotomy: (B) or (C) exhaustively
  (Theorem D', (A) redundant), and (C) under HND (Section 3.2).
* **Refuted:** the inference "O is Pi-2, hence O is not Sigma-1" (Section 2); the un-premised
  non-wandering corollary (Section 5.2).
* **Pinned / open, not decided:** the second conjunct "O admits no Sigma-1-complete certificate"
  is, under FH + HND + R3, implied by ZD and equivalent to it modulo the S2/A1 strengthening
  (Section 3.3), so it is the single named statement ZD (a rational O start with Zariski-dense
  tail = the C3/H0 of `CORE-c4-t3.md`). Also open: T3-O, R3, (Z), KOL, BAIR, every rational start
  (r46/r48 remain reduced in this direction).

Named sorries (`uv run chemlean --sorries`), **12**: `flow_computable_on_X` (J1),
`escape_two_quantifiers` (J2), `format_hypothesis_FH` (FH),
`proper_algebraic_subsets_are_null_and_nowhere_dense` (TS), `liouville_on_the_level` (LIO),
`the_nonwandering_lemma_for_R_d` (NL, sharp form), `baire_category_theorem` (BAI),
`the_promise_set_is_baire_measurable` (BAIR), `premise_Z_the_parabolic_set_is_null` (Z),
`herman_the_nonwandering_set_has_empty_interior` (HND),
`R3_a_degenerate_box_reduces_to_a_variety` (R3),
`moeckel_and_gmps_regimes_are_nowhere_dense_cantor_sets` (HS, context only). The first pass's
sorries `a_connected_half_line_has_one_close_pair` and `the_jacobi_split_of_the_energy` are
**discharged** (Sections 4.2, 4.3).

**Strict closure: no.** Status **reduced, sharpened**. No second-agent sound check has been run.

**Second-agent check (adversarial).** Three defects were found and fixed in this leaf, none of
which changes a claim: (i) the named sorry `the_nonwandering_lemma_for_R_d` was stated as the weak
form ("open `U ⊆ R_d` is non-wandering") but Section 5.1 applies it to `U ⊆ X_d` with `mu(U ∩ R_d) =
mu(U)`; it is now stated as the sharp form `Lemma'` that the source actually proves; (ii) the
identification `Z = O` (Section 0) was inconsistent with the flow-invariance and interior used in
Section 3; the two readings of `O` and `Z` are now explicit; (iii) the refutation program
`scattering_states_give_positive_measure_unpremised` checks only sign arithmetic, not the
slab-in-`P_d` containment, which is a hand join — corrected. The Jacobi identity
`the_jacobi_kinetic_energy_split` was re-checked against a deliberately false variant, which the
prover rejects with a counterexample, so it is a genuine machine check. Clause 2 (no Sigma-1
certificate) remains open and is the ZD/C3 pinning only; strict closure still no.

```
uv run chemlean three_bodies/leaves/b4-o-oscillatory-c8-pi2-trichotomy.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-c8-pi2-trichotomy.chem.py
uv run ruff check three_bodies/leaves/b4-o-oscillatory-c8-pi2-trichotomy.chem.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-c8-pi2-trichotomy.chem.py
```

`chemlean`: `not finished (7 assertions, 25 theorems; resting 12 on sorry, 4 on assumptions)`.
`--sorries` lists exactly the 12 names above. `ruff check`: all checks passed. `ruff format
--check`: already formatted. No change to `general_theorem.chem.py`; no repository `sorry` is
discharged; no H file edited.
