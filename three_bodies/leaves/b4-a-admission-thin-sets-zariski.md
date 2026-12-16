# The thin-set claim: the separation criterion, and where the obstruction is (leaf b4, node A)

Serves node A of [LEAF_B.md](../../LEAF_B.md) (initial membership) through the T3 admission
residuals **a-admission-r26** (thin sets) and **a-admission-r27** (the Zariski-dense / Dens gate).
Program: [b4-a-admission-thin-sets-zariski.totum.py](b4-a-admission-thin-sets-zariski.totum.py).

This is the **second pass**. It keeps the corrections of the first pass (the `LEAF_B.md` T3-row
sentence "exceptional sets of zero measure can contain every rational point" is true only off open
pieces; the frame alone does not give coverage) and does the step the group's *decidable-separation
frontier* asks for: it proves the **exact criterion** for rational membership in a closed thin set,
and pins the obstruction to one named type. It supersedes, for these two residuals only, the first
pass of this same file, and the thin-set sections of
[b4-a-admission-rational-thin-floored-points](b4-a-admission-rational-thin-floored-points.md); it
edits neither.

## Status

**proved-conditional.** New, proved here (up to textbook sorries): Theorem S (the separation
criterion), Theorem E (the model escape level is unbounded), Theorem R (no robust verifier on a
perfect null set). Kept from the first pass: Theorem B (the T3-sentence correction), Theorem C (the
model), Theorem D (soft data does not decide). The three-body gate is decomposed into named open
conditions (Section 7, not asserted as a proved iff) and stays open. `strict_closed = false`: the
four open gates `H0(M_c)`, `Her(M_c)`, A1/PB and O_3b are untouched, and Section 6 names the one
remaining model question.

What is genuinely new over the first pass, in one line: the first pass said coverage "reduces to
`H0(M_c)` plus one explicit start". That conflates two different things. **Existence** (is there a
rational start with `V_x = M_c`?) is a `Sigma`-statement that decides whether `H0` bites; but
**deciding** membership in the stratum `Z_all(M_c)` is a separation problem — a finite certificate for
the members (H2), from which the non-member modulus (H1) follows on a decidable cover (Section 3).
Theorem S separates the existence half from the decision half; Theorem E shows the modulus is
pointwise, and Section 7 states the corrected gate.

## Joins made by reading, and sources

Hand joins (no program checks them; the program checks the exact Q(sqrt 2) arithmetic of Sections 4
to 6):

* **J1.** The Galois step (r2-g9 part C): a Q-polynomial `g` with `g(x + s(1,r)) = 0` for all real
  `s` (x rational, `r = sqrt 2`) also satisfies `g(x + s(1,-r)) = 0`; the automorphism `r -> -r` of
  `Q(r)` fixes `Q` and is multiplicative. Named sorry `galois_step_rational_coefficients`.
* **J2.** `sqrt 2` is irrational (named sorry `sqrt_two_is_irrational`); this is what makes the order
  test `q_sign` total, so `in_cover` is a decision procedure at each level.
* **J3.** Textbook measure and topology: a diffeomorphism sends null sets to null sets; a proper
  real algebraic subset of a connected analytic manifold is null; an open set of full measure is
  dense; subadditivity of Lebesgue measure. Standard, by reading.
* **J4.** Hasse-Minkowski and Meyer: a positive-definite rational form in `>= 6` variables represents
  every positive rational; an indefinite rational form in `>= 5` variables has a rational zero.
  **Quoted, not read** (Serre, *A Course in Arithmetic*, ch. IV). Used only to state what the
  energy-level density rests on; the fixed-`L` instance is decided by residue, not by J4.
* **J5.** The finite witness search and the r.e. facts (Post): `Sigma_1 = r.e.`; a set both r.e. and
  co-r.e. is decidable. Quoted; used only in Theorem S.

| Source | Status |
| --- | --- |
| [r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md), parts A to F | **read in full** |
| [c4-t3-s2-l6-generic-rational-start-is-zariski-dense](c4-t3-s2-l6-generic-rational-start-is-zariski-dense.md) | **read** |
| [CORE-c4-t3](CORE-c4-t3.md), sections 1 to 6 | **read** |
| [b4-a-admission-explicit-zariski-rational-start](b4-a-admission-explicit-zariski-rational-start.md) | **read** |
| [b4-a-admission-t3-semidecision](b4-a-admission-t3-semidecision.md) (the sibling separation theorem) | **read** |
| [c4-t3-s2-l2-finitely-many-invariant-hypersurfaces](c4-t3-s2-l2-finitely-many-invariant-hypersurfaces.md), PB | statement read |
| `LEAF_B.md` node A and T3 row; [CONTINUE.md](../../CONTINUE.md); [B-NONH-AUDIT.md](B-NONH-AUDIT.md) §2 | **read** |
| Herman, ICM 1998 | **quoted, not read.** Enters only through `Her(M_c)` |
| Serre, *A Course in Arithmetic* ch. IV | **quoted, not read** (J4) |
| Pila-Wilkie 2006; Gorodetski-Kaloshin 2012; Julliard-Tosel | **quoted, not read.** Nothing rests on them |

A float run is not used for any claim. The program is exact.

## 1. The frame, in one paragraph

`M` is a connected analytic manifold (a collision-free component of the smooth lift of a level).
`Phi_t` is a diffeomorphism. A box-and-variety scheme is a countable family of triples `(t, Y, V)`:
`t` rational, `Y` a closed rational box with **non-empty interior** (axiom OC), `V` a proper real
algebraic invariant `Q`-set or `V = M`; soundness: `T(c) = Phi_t^{-1}(Y ∩ V) ⊆ A_a` for some answer
`a`. `Acc = ⋃_c T(c)`, `X = M ∖ Acc`, and `Acc° = ⋃_{V=M} Phi_t^{-1}(int Y)`. A **rational start**
is a rational tuple; on the lift its `s_ij` are rational (r2-g9 D.1). T3 asks that every rational
start be accepted. Full setting: [r2-g9](r2-g9-t3-rational-points-on-thin-sets.md) part A, read.

## 2. The corrections kept (Theorem B, C, D)

**Theorem B (the T3-sentence correction).** In the frame, if `U ⊆ M` is non-empty open with dense
rational starts and `X` has measure zero in `U`, then `Acc° ∩ U` is open and dense in `U`, so `X`
does **not** contain every rational start of `U`. *Proof:* `Acc ⊆ Acc° ∪ B ∪ N`, `B = ⋃ Phi_t^{-1}(∂Y)`
and `N = ⋃_{V≠M} V` are null (J3), so `|Acc° ∩ U| >= |U| - 0`; an open full-measure subset of `U` is
dense; density meets the dense rational starts. (r2-g9 Theorem B, re-audited.) The T3-row sentence is
therefore true only for a piece that is **not** open — a single orbit, a proper invariant variety, a
countable set.

**Theorem C (the model).** `M = R^2`, `Phi_t(x) = x + t(1,r)`, `r = sqrt 2`, `p(x) = x2 - r x1`,
`C` the base-5 set with digits `{0,4}`, `S = p^{-1}(p(C x C))`. Then `S` is closed, invariant, nowhere
dense, null; `Q^2 ∩ (C x C)` is Zariski dense and lies in `S`; and **no** box-and-variety scheme
accepts any rational point of `S`. (r2-g9 Theorem C: step 1, an accepting `V` through a rational
point of a line of direction `(1,r)` contains the conjugate line `(1,-r)` by J1, so `V = M`; step 2,
`Y` then has interior and must lie in `S` or off it, contradicting empty interior.) The program
checks the arithmetic (Cantor cover, the conjugate direction, conjugation on `Q(r)`).

**Theorem D (soft data does not decide).** Two closed, nowhere-dense, null sets with the same soft
profile (closed, nowhere dense, null, computable indicator) have opposite rational content: `S` holds
a Zariski-dense set of rationals; a Cantor removal holds none. So no invariant that is a function of
this soft profile alone (closed, nowhere dense, null, computable indicator) can decide rational
membership. This is a two-set counterexample about functionals of the stated profile, not a theorem
covering every conceivable invariant. (Proof in the program's truth table and volume sums; J3 for
subadditivity.)

## 3. Theorem S: the exact separation criterion

This is the criterion the "decidable-separation frontier" names. It is stated for one closed thin
set presented by a cover, which is exactly this node's object.

**Setting.** `C` is a set of points. `(D_k)_{k>=0}` is a decreasing sequence of subsets of a common
space with `∩_k D_k = X`, such that for every `k` the predicate `p ∈ D_k` is **decidable** on `C`
(the cover is a computable nested cover). Define the **escape level**
`e(p) = min{k : p ∉ D_k} ∈ N ∪ {∞}`, with `e(p) = ∞` iff `p ∈ X`. Define the **separation modulus**:

> **(H1)** there is a total computable `sigma : C -> N` with `p ∉ D_{sigma(p)}` for every `p ∈ C∖X`.

and the **finite membership certificate**:

> **(H2)** `X ∩ C` is semi-decidable by a finite witness: a decidable `W(p,w)` with
> `p ∈ X ∩ C  <=>  exists w, W(p,w)`.

**Theorem S.** Membership in `X` is decidable on `C` **iff** (H1) and (H2) both hold.

*Proof.* `(<=)` Run two procedures in parallel: (i) enumerate witnesses `w` and test `W(p,w)`,
answering YES at the first hit; (ii) test `k = 0, 1, 2, ...`, answering NO at the first `k` with
`p ∉ D_k`. If `p ∈ X`, (i) halts by (H2). If `p ∈ C∖X`, (ii) halts at `k = sigma(p)` by (H1)
(`p ∉ D_{sigma(p)}`). Each answer is correct, so the parallel procedure decides.

`(=>)` Suppose a decider halts on every `p ∈ C` with the right answer. (H2): let `W(p,w)` be "the
decider halts on `p` and answers YES within `w` steps"; this is decidable (finite simulation), and
`p ∈ X ∩ C` iff some `w` makes `W` true. (H1): define `sigma(p) := 0` if the decider answers YES on
`p`; otherwise `sigma(p) :=` the least `k` with `p ∉ D_k`, found by the search (ii), which halts
because the decider answers NO means `p ∈ C∖X`, so some `k` works. Then `sigma` is total and
computable (it calls the decider), and `p ∉ D_{sigma(p)}` for every `p ∈ C∖X`. QED.

**What Theorem S says, in plain words.** A closed thin set's rational membership is decidable exactly
when (H2) the members themselves are certified by finite data. The cover alone semi-decides
non-membership (`p ∉ X` iff `exists k, p ∉ D_k`, a `Sigma_0^1` predicate) but never certifies
membership (all members satisfy `p ∈ D_k` for every `k`); so without (H2) a member of `X` leaves the
search running for ever, and (H2) cannot be dropped. **(H1) is not a second independent half: on a
decidable cover it follows from (H2).** Non-membership is r.e. from the cover (`p ∉ X` iff
`exists k, p ∉ D_k`, decidable at each `k`) and membership is r.e. by (H2); a set both r.e. and
co-r.e. is decidable (Post), and then `sigma(p) := 0` for `p ∈ X`, else the least escape level, is the
total computable modulus (H1). The `(<=)` proof above indeed does not use (H1): procedure (ii) halts
for every `p ∈ C∖X` directly, since `p ∉ X = ∩_k D_k` gives some `k` with `p ∉ D_k`. So (H1) is a
*necessary* consequence of decidability (the `(=>)` direction), not an independent hypothesis, and the
criterion is really "(H2)". This is the gap the first pass's "one explicit start" was reaching for.
The program checks the **NO-side modulus only** on a finite cover (all its points have a finite
escape level, so the YES certificate is not modelled there): `the_separation_criterion_on_a_finite_cover`
verifies that a cover-reading search halts on every point exactly when its bound reaches the escape
level. The YES-side certificate (H2) and the parallel procedure are the hand proof above. The sibling leaf
[b4-a-admission-t3-semidecision](b4-a-admission-t3-semidecision.md) proves the same shape for the
*kind* question (`decidable iff the kinds are r.e. relative to X`), which is the fate, not membership.

**Which obstruction.** Membership in `X = ∩_k D_k` is `p ∈ X  <=>  for all k, p ∈ D_k`, **one**
universal quantifier over a decidable predicate: it is `Pi_0^1`, **not** `Sigma_2`. So the
`Sigma_2`-hardness obstruction (the sibling's route for the *kinds*) does **not** apply here. The
operative condition is (H2) (membership r.e.); since (H2) implies (H1), the modulus failing is the
stronger case where (H2) fails as well. Sections 4 and 6 give the two faces of it: a pointwise,
non-uniform modulus (Section 4) and the failure of any robust certificate (Section 6).

## 4. Theorem E: the model modulus has no effective threshold

Fix the model. `D = p(C x C) = C - r C` is an attractor of the iterated function system with digits
`A = {4d - 4 r e : d, e ∈ {0,1}} = {0, 4, -4r, 4-4r}` and contraction `1/5`:
`D = ⋃_{a∈A} (a/5 + D/5)`, `D ⊆ D_0 := [-r, 1]`. The level-`k` cover is
`D_k = ⋃_{a_1..a_k} (a_1/5 + ... + a_k/5^k + D_0/5^k)`, a union of `4^k` closed intervals of length
`(1+r)/5^k -> 0`; `D_k ⊇ D_{k+1}` and `∩_k D_k = D`. A point is in `D_k` iff `5v - a ∈ D_{k-1}` for
some digit `a`: a finite exact test in `Q(r)`, decided by the order `q_sign` (J2).

**Theorem E.** For every `m >= 1`, the point `v_m = (5 - r)/(2 · 5^m) = 5^{1-m} v_1` lies in `D_{m-1}`
and **not** in `D_m`. Hence the escape level `e(v_m) = m`, and `e` is **unbounded** on `Q(r)`.

*Proof.* `5^{1-m} D_0` is the all-zero word piece of `D_{m-1}`, so `v_m ∈ D_{m-1}` because
`v_1 = (5-r)/10 ∈ D_0 = [-r,1]`. For `v_m ∉ D_m`, induct on `m`. Base: `5 v_1 = (5-r)/2 ≈ 1.79 > 1`,
and `5v_1 - a` for `a ∈ A∖{0}` is `< -r` or `> 1`, so no `a` has `5v_1 - a ∈ D_0`; thus `v_1 ∉ D_1`.
Step: `v_m ∈ D_m` iff some `a ∈ A` has `5 v_m - a = v_{m-1} - a ∈ D_{m-1}`, and `D_{m-1} ⊆ D_0`:
for `a = 0` this is `v_{m-1} ∈ D_{m-1}`, false by the induction hypothesis; for `a = 4`,
`v_{m-1} - 4 < -r`; for `a = -4r`, `v_{m-1} + 4r > 1`; for `a = 4 - 4r`, `v_{m-1} + 4r - 4 > 1`
(using `v_{m-1} > 0`). So no digit works, and `v_m ∉ D_m`. QED. The program checks `m <= 7` exactly
(`escape_levels_are_unbounded`).

**Corollary E.1 (no effective threshold).** `sigma` in (H1) cannot be a constant, and by Theorem D
its value at `v` is not a function of any soft invariant of `D` (measure, dimension, empty interior,
computability). Any modulus must be computed pointwise from the arithmetic of `v` (the escape level
itself). So the obstruction type at this node is **no effective threshold**, with a concrete
unbounded escape level. The program checks the cover arithmetic on a grid
(`the_recursive_cover_matches_the_explicit_intervals`, `the_escape_predicate_is_a_finite_exact_test`).

## 5. Theorem R: no robust verifier accepts a perfect null set

**Theorem R.** Let `X` be closed in `M` with **empty interior** (so a closed null set, e.g. the model
`S`), and suppose `X` is the answer set `A_a` of one answer. Let a verifier accept `x` only by
exhibiting an open set `U ∋ x` on which a single answer is constant (a **robust**, i.e. open, or
box-and-variety, verifier). Then the verifier accepts **no** point of `X`.

*Proof.* If it accepted `x ∈ X = A_a`, then by openness there is a non-empty open `U ∋ x` with
`U ⊆ A_a = X`, contradicting that `X` has empty interior. QED.

**Corollary R.1 (Theorem C generalised).** In the model, `S` is closed with empty interior, and (by
Theorem C step 1) any accepted point of `S ∩ Q^2` under a box-and-variety verifier produces exactly
such an open `U`. So no box-and-variety verifier accepts a rational point of `S`, and more: no
verifier whose acceptance region has non-empty interior at the accepted point accepts **any** point of
`S`. The program checks the underlying set-theoretic lemma (no open ball lies in a closed
empty-interior set; `no_open_acceptance_region_accepts_a_perfect_null_set`).

**Corollary R.2 (H2 fails robustly).** The only certificates of `v ∈ D` that a robust verifier could
offer are open neighbourhoods, which Theorem R forbids. So the finite membership certificate (H2) must
be **non-robust** — a measure-zero, exact coincidence. In the model, the non-robust certificates are
exactly the **finite-address** points `v = sum_{j<=m} a_j 5^{-j}`, whose address is a finite object.
This is the second named obstruction type: **no robust verifier**.

## 6. The model, decided as far as it goes

By Theorem S the model's membership problem on the class `C = Q(r)` is decidable **iff** (H1) and
(H2) hold on `C`. Theorem E shows (H1)'s modulus is unbounded and not soft-determined. For (H2):

* (H2) **holds** on the subclass `C_fin` of finite-address points: enumerate the finitely many words
  `a_1..a_m` and test `v = sum a_j 5^{-j}` by exact `Q(r)` comparison (decidable).
* (H2) **fails** for any point of `D` with an infinite address, for any finite **cover-based**
  witness: no finite object built from the cover `D_k` singles out such a point, since every `D_k`
  interval through it also contains neighbours.

So the model's rational membership is decidable **iff** every `Q(r)` point of `D` is a finite-address
point. That is a number-system question (the `5`-ary expansion of `v ∈ Q(r)` with digit set
`A ⊆ Z[r]`): is it always finite for `v ∈ Q(r) ∩ D`? It is **open**, and it is the one honest
arithmetic question the model leaves. This is the exact sense in which the first pass's model was
"constant field": it gives the criterion and the two obstruction types, and it localises the residue
to a base-5 digit question in `Z[r]`. Nothing here decides it, so `strict_closed = false`.

## 7. The corrected three-body gate

Let `M_c` be the level of all classical integrals, `D(M_c) = {x rational : V_x = M_c}` the
Zariski-dense stratum, `Z_all(M_c)` its complement (the proper invariant `Q`-varieties), and

> **`H0(M_c)`.** no rational start of the exceptional set `X` has `V_x = M_c`.

**What is unchanged (r2-g9 + CORE-c4-t3 S3-l1).** Given `Her(M_c)` and OC-rel,
`T3-BV(M_c)  <=>  H0(M_c)`: T3-BV on `D(M_c)` fails exactly when some rational `x ∈ X` has
`V_x = M_c` (the first pass checked this truth table). This part of the first pass was right.

**What is corrected.** The first pass wrote the gate as "`H0(M_c)` **plus one explicit start**". By
Theorem S this omits the right object. Two distinct questions:

1. **Existence (non-vacuity).** Is there a rational start with `V_x = M_c` at all? If none, `H0(M_c)`
   is vacuously true and T3-BV on `D(M_c)` says nothing. This is the first pass's "one explicit
   start": a `Sigma`-statement, not a modulus. (Open: the **proposed lemma**
   `c4-t3-s2-l7-an-explicit-zariski-dense-rational-start` of
   [CORE-c4-t3](CORE-c4-t3.md) §6; there is no leaf file for it.)
2. **Deciding the stratum.** To *run* any complete scheme one must decide, for a rational start `x`,
   whether `V_x = M_c` or `x ∈ Z_all(M_c)` — i.e. membership in the thin set `Z_all(M_c)`. By
   Theorem S this needs (H1) a **separation modulus** for `Z_all(M_c)` (equivalently a computable
   degree bound at the rational level, the PB statement of
   [c4-t3-s2-l2](c4-t3-s2-l2-finitely-many-invariant-hypersurfaces.md)) and (H2) a finite certificate
   of `V_x = M_c`. The modulus is exactly the A1/PB object; the existence in (1) does not supply it.

**The corrected gate: a decomposition, not a proved iff.** The round identifies the conditions the
exact statement has to clear. This leaf does **not** prove that together they are sufficient for T3,
and does **not** prove that each is necessary for decidability of T3. The only equivalence below that
is a theorem is item (i) (quoted from CORE-c4-t3). The gate is therefore listed as a conjunction of
open conditions, not asserted as an iff; in particular the `(=>)` reading — that a decider for T3
forces decidability of the stratum `Z_all(M_c)` — is an open reduction, not proved here.

> T3 for rational starts involves
> (i) `H0(M_c)` [coverage: `T3-BV(M_c) <=> H0(M_c)` given `Her(M_c)` and OC-rel, quoted from
>     CORE-c4-t3 S3-l1 Theorem 5], **and**
> (ii) a computable separation modulus for `Z_all(M_c)` [the A1/PB gate, (H1)], **and**
> (iii) a finite certificate of `V_x = M_c` for the Zariski-dense starts [(H2)], **and**
> (iv) the strata recursion over the proper invariant varieties terminates [stratum `Z_all(M_c)`,
>     the O_3b gate of c4-t3-s2-l3].

Item (iv) is the recursion the first pass flagged (Picard VI refutes any general `D`-variety bound;
`O_3b` for the three-body field is open). Item (i) is the first pass's `H0(M_c)`. **Correction to the
decomposition.** Items (ii) and (iii) are *not* independent halves of Theorem S: by the remark in
Section 3, on a decidable cover (H2) implies (H1) (non-membership is r.e. from the cover and
membership r.e. from the certificate, so Post's theorem gives decidability and hence the modulus).
So (ii) and (iii) are equivalent to the single condition "membership in the stratum `Z_all(M_c)` is
decidable", and the gate has three independent items — `H0(M_c)`, decidability of the stratum, and the
strata recursion `O_3b` — not four. The first pass's "one explicit start" is the existence half of
item (i), not a substitute for the stratum decision.

**Which obstruction, at this node.** On the top stratum, the degree-`<= k` stratum `D_k` (the points
on a proper invariant `Q`-variety of degree `<= k`) is a computable nested cover with
`Z_all(M_c) = ∪_k D_k`: "degree `<= k`" is a finite exact linear-algebra test on the orbit ideal (the
`A_deg` of [b4-a-admission-explicit-zariski-rational-start](b4-a-admission-explicit-zariski-rational-start.md)
Section 4; the Lie derivatives at a rational point are rational, c4-t3-s2-l6 Theorem 2). Membership
in `Z_all(M_c)` is `x ∈ Z_all(M_c) iff exists k, x ∈ D_k`, a `Sigma_0^1` (r.e.) predicate; membership
in the Zariski-dense stratum `D(M_c) = {V_x = M_c}` is its complement, `Pi_0^1` (`for all k,
x ∉ D_k`). (The cover is *increasing* here, the mirror of Section 3 where `X = ∩_k D_k` has
`Pi_0^1` membership; an earlier draft of this section transposed the two.) And — as in
Section 3 — a `Sigma_2`-hardness route does **not** apply to membership; the applicable types are
**no effective threshold**
(the degree bound PB, Theorem E's analogue in `M_c`) and **no robust verifier** (Herman's empty
interior, Theorem R's mechanism under `Her(M_c)`). `H0(M_c)` itself is a `Pi_0^1` dynamical statement,
open in both directions, and not decided by any soft property (Theorems C, D). This refines
`CORE-c4-t3` §4.3: the obstruction is real only if `D(M_c)` meets `X ∩ Q^N`, which is exactly
`not H0(M_c)` — the existence gate (1).

## 8. Relation to the two residuals

* **a-admission-r26 (thin sets).** The T3-row sentence is corrected (Theorem B): a null exceptional
  set cannot hold every rational start of an **open** piece, only of a non-open piece. The soft
  underspecification is proved (Theorems C, D). NEW: the exact criterion (Theorem S), the obstruction
  type for membership (**no effective threshold**, Theorem E; **no robust verifier**, Theorem R), and
  the note that membership in a decreasing-intersection presentation (`X = ∩_k D_k`) is `Pi_0^1`
  (while a stratum presented as an increasing union is `Sigma_0^1`, Section 7), so `Sigma_2`-hardness
  is not the route at this node.
* **a-admission-r27 (Zariski-dense start / Dens).** The gate is decomposed (Section 7, not a proved
  iff): `H0(M_c)` ∧ decidability of the stratum `Z_all(M_c)` [= the finite certificate (H2), which
  implies the modulus (H1) on a decidable cover] ∧ strata. The first pass's "`H0` + one explicit
  start" is corrected: the
  explicit start is the **existence** half of `H0`; the **decision** half is one condition, not two,
  since (H2) implies (H1) (Section 3). The per-fibre density at fixed `(E,L)` is false
  (`3u^2 + w^2 + 3z^2 = 8` is anisotropic at 3; the residue is checked, the descent is a named sorry),
  so density is not the route.

## 9. Named sorries

`--sorries` lists exactly these eight:

1. `galois_step_rational_coefficients` (J1, standard Galois theory).
2. `sqrt_two_is_irrational` (J2).
3. `the_ternary_fibre_can_be_empty` (`3u^2 + w^2 + 3z^2 = 8` has no rational point; residue +
   descent).
4. J3 subadditivity of Lebesgue measure (in `soft_data_does_not_separate_...`).
5. `H0(M_c)` — `h0_no_rational_start_of_X_has_a_zariski_dense_orbit_in_its_level`.
6. `Her(M_c)` — `herman_on_the_slice_has_empty_interior` (Herman, quoted).
7. `A1_membership_modulus_for_Z_all` — the (H1) modulus for the thin set `Z_all(M_c)` (PB); NEW name.
8. `O_3b` — the strata recursion terminates.

Items 1 to 4 are textbook. Items 5 to 8 are the open content. The model's residue (Section 6: is every
`Q(r)` point of `D` a finite-address point?) is stated in the text, not as a `sorry`, because it is
not used by any claim here.

## 10. What is proved, exactly

* Program (exact, unconditional except the listed sorries): `q_sign_is_exact_on_a_grid`,
  `the_recursive_cover_matches_the_explicit_intervals`, `the_cover_is_nested_and_has_a_gap`,
  `escape_levels_are_unbounded`, `the_escape_predicate_is_a_finite_exact_test`,
  `no_open_acceptance_region_accepts_a_perfect_null_set`,
  `soft_data_does_not_separate_two_closed_null_nowhere_dense_sets`,
  `the_separation_criterion_on_a_finite_cover`, `two_is_not_a_square_modulo_three`.
* Hand: Theorem S (the criterion, both directions), Theorem E (unbounded escape level), Theorem R (no
  robust verifier), and the decomposition of the gate (Section 7), which is **not** asserted as a
  proved iff. Kept: Theorems B, C, D. On a finite cover the program checks only the NO-side modulus;
  the YES-side certificate (H2) and the parallel procedure are hand work.
* Nothing here decides `H0(M_c)`, `Her(M_c)`, A1/PB, `O_3b`, the existence of a rational start with
  `V_x = M_c`, or the model's number-system residue.

## 11. What is not shown

1. `H0(M_c)`, `Her(M_c)`, A1/PB, `O_3b`: open. No side decided.
2. The corrected gate (Section 7) is a decomposition, not a proved iff; items (i) to (iv) are all
   open, and neither the sufficiency of the four nor the `(=>)` direction is proved.
3. The model residue (Section 6): is every `Q(r)` point of `D` a finite-address point? Open.
4. Theorem E is checked for `m <= 7`; the general step is the hand induction of Section 4.
5. Theorem R is a set-theoretic statement; it is joined to Theorem C (which supplies the open `U`)
   by hand.
6. The frame (part A, axiom OC) is taken as stated by r2-g9 from t2 Theorem 5; not re-audited.

## Checks

Run in the worktree `worktrees/leaf-b-leaves`:

```sh
uv run totum three_bodies/leaves/b4-a-admission-thin-sets-zariski.totum.py
# -> not finished (16 theorems; resting 8 on sorry), exit 0

uv run totum --sorries three_bodies/leaves/b4-a-admission-thin-sets-zariski.totum.py
# -> the 8 named sorries listed in section 9

uv run ruff check three_bodies/leaves/b4-a-admission-thin-sets-zariski.totum.py
# -> All checks passed!

uv run ruff format --check three_bodies/leaves/b4-a-admission-thin-sets-zariski.totum.py
# -> 1 file already formatted
```

The full suite (`pytest`) and `--sorries` on `general_theorem.totum.py` are not run here: this leaf
changes no shared program. No other file is edited.
