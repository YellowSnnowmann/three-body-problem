# b4-o-oscillatory-c4-flux-null

Serves the o-oscillatory group (O1, O2, O3) of [LEAF_B.md](../../LEAF_B.md); residual ID
`o-oscillatory-r14` ("flux measure; o1/o2 hand joins"). Kind: measure bookkeeping (textbook).
Files: this note and [`b4-o-oscillatory-c4-flux-null.chem.py`](b4-o-oscillatory-c4-flux-null.chem.py).

Status: **proved-conditional**, and it stays `proved-conditional` (see section 10 for why this is
forced). The three measure facts that [r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md)
carried as the hypotheses FIN, MEAS, INJ are proved here **for a first-return rule**, and `mu(N)=0`
plus nullness of the entry set follow. **The conclusion is limited to measure**: it gives **no**
rational-membership verdict, and section 9 proves that this is not a defect of the argument but is
forced (nullness cannot separate a countable set of starts). No `sorry`; no float run.
`strict_closed` is **false**.

**What this lemma is not.** It does not prove that any `N` exists, that any rational start lies in
`N` or enters it, or anything about O1 existence. It discharges the three measure sorries of
`r2-g8-o-rational-start-in-N` and nothing else. It closes no node of LEAF_B.md.

## 0. What this pass changed, and what the ceiling is

The previous pass proved the same theorem from six reads R1 to R6 and reached the same status. This
pass does not restate that; it makes four changes and one verdict.

- **Reduction.** The whole theorem is refactored so that the dynamics enter through **two** named
  primitive inputs, [Flux] and [Reg] (section 5). Everything else — the expansion/recurrence core,
  injectivity, the structural corollaries, and the scope limit — is proved in full inside this file
  with no read (sections 3, 4, 8, 9).
- **Scope limit becomes a theorem, not a citation.** The previous pass cited `r7` for "nullness gives
  no rational verdict." Section 9 proves it in-file as a two-line lemma about countable sets, so the
  honest scope is carried by this file, not borrowed.
- **Sources upgraded from quoted to read.** [note 143](../notes/143-b-infinite-matches.md) section
  2 (the flux form) and [note 41](../notes/41-b-matched-limits.md) section 1 (the mean-motion
  bounds) were marked "reached through the siblings, not opened." They are opened this pass; see the
  source table. The load-bearing flux statement is now a read, not a quotation.
- **A time-orientation slip in the entry-set corollary is fixed** (section 7): the entry set is the
  **backward** image of `N`, not the forward image, and the proof is stated for the correct direction.
- **Verdict.** The lemma cannot be strictly closed in this repository. The two primitive inputs are
  theorems of real analysis (a symplectic flux measure on a C^1 manifold; C^1 dependence of an ODE
  flow) and chemlean has no formalization of manifolds, differential forms, or measure
  (`docs/specs/language.md`: it decides exact arithmetic and its own algebra). Section 10 states the
  obstruction exactly and says which side it blocks.

## Sources and joins

| Source | Status |
| --- | --- |
| [r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md) | **read.** The entity being discharged: its three measure sorries and its Theorem 1 / Corollaries 1.1, 1.2. Its joins J-meas, J-fub re-examined here. |
| [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) | **read.** Used: the rule (N1) to (N5), peak growth (N3), Proposition 3. Proofs not rechecked. |
| [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md) | **read.** Used: Claim 1 (`abs(D - R) <= r < a`), the energy bound `-E <= P/g_min`, Theorem A. Not rechecked. |
| [o2-visit-peak-time-lower-bound](o2-visit-peak-time-lower-bound.md) | **read**, statement. Used: hypothesis H (`R'' < 0` on the leg), which makes the leg a single hump and the exit transversal. |
| [o3-sitnikov-prototype-model](o3-sitnikov-prototype-model.md) | **read**, section 5 item 3 only (the dimension count). |
| [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) | **read.** Section 9 re-proves its Lemmas 1, 2 here; its Theorem is the same argument. Nothing here now rests on borrowing it. |
| [note 143](../notes/143-b-infinite-matches.md), sections 1 and 2 | **read this pass.** Section 2 states exactly [Flux]: on a transverse fixed-E section the restricted symplectic form is nondegenerate, and passage maps preserve the section form because event-time variations add only flow vectors. Its construction is by hand in the note (no outside source). |
| [note 41](../notes/41-b-matched-limits.md), section 1 | **read this pass.** Used: the nearest gap is below `a` by energy, the kinetic energy is at most `P/d`, and `-2/R^2 <= v' <= -1/(2R^2)` on a visit. This is hypothesis H. |
| [b4-o-oscillatory-arithmetic-flux](b4-o-oscillatory-arithmetic-flux.md) | **read.** The sibling for the same residual; it reached the same ceiling with the peak read as an implicit-function theorem. This file supersedes it: the peak read is weaker ([Reg] below) and the reads are reduced to two. |
| [b4-a-admission-o-rational-in-n](b4-a-admission-o-rational-in-n.md) | **read.** Re-uses the earlier version of this file (its reads R1-R6 and Theorem 7) for the admission reading; that consumption is unchanged by the refactor here. |
| Alekseev, Sitnikov, Chazy, McGehee, Marchal-Saari | **quoted from memory, not read.** Consistency check only (section 12); nothing rests on them. |

## 1. Corrections to the statement

1. **`mu(N) = 0` needs the growth (N3), not only FIN, MEAS, INJ.** A finite-measure first-return map
   on a bounded region need not be null: take `F` to be any measure-preserving bijection of a
   positive-measure subset, with `tau` the first return. Then FIN, MEAS and INJ all hold and
   `mu(N) > 0`. **Poincare recurrence gives only that almost every point returns; it does not give
   measure zero.** The escape that forces `mu(N) = 0` is the strictly growing peak
   `M(F y) >= lambda M(y)`, `lambda > 1` (N3), used in section 3. So the conclusion is `mu(N) = 0`
   for a first-return rule **that also satisfies (N3) with `lambda > 1`**; naming FIN/MEAS/INJ names
   the three things being discharged, not the whole hypothesis set.
2. **"First return" is a genuine change to the rule** (the clause (N2') of `r2-g8-o` section 5). It
   is not free: if `F` obeys (N3) for some `tau`, the first-return `tau'` can come sooner at a
   smaller peak and (N3) can fail. **Whether any nonempty `N` satisfies (N3) with a first-return
   `tau` is open** (`r2-g8-o` section 8 item 2; kept open here). This file works in the first-return
   universe and states that dependency.
3. **The peak is continuous, not merely measurable.** The task asks for measurability of `M`; section
   5's [Reg] gives `M` and the leg end `sigma` continuous, hence Borel. This is the sharpening the
   sibling `b4-o-oscillatory-arithmetic-flux` did not have.
4. **The entry set is a *backward* flow image.** Section 7 fixes the orientation: `Ent(N)` is the set
   of states that flow **into** `N`, and the proof uses `phi_{-t}`, not `phi_t`.

## 2. Setting and the rule

Fix masses `m_1, m_2, m_3 > 0`, `G > 0`, energy `E < 0`, angular momentum `L`, and a gap floor
`d > 0`, as in o1. Let `P` be the planar phase space with the centre of mass removed, `omega` the
symplectic form, `phi_t` the Hamiltonian flow. `H = T + U` is the energy, `U < 0` on `H = E`.

Write `S` for the **reduced shell**: `P` with the centre of mass fixed, `H = E` and `L = l` fixed,
rotation removed. In the planar case `dim S = 5`. The flow preserves `S`, and on `S` the restricted
2-form `sigma` has one-dimensional kernel spanned by the flow `X` (note 143 section 2, **read**).
Write `R` for the distance from body 3 to the centre of mass of the nearest pair, on the open set
where that pair is strictly nearest and all gaps exceed `d`.

A **rule** `Rl` is as in `r2-g8-o-finite-cycle-rule`: `x_0` exact rational, constants `S_1 >= 1`,
`d > 0`, `lambda > 1`, `T_0 > 0`, a finite list of rational polynomial inequalities defining
`N subset S`, and certificates for (N1) to (N5). We add **(N2')**: `tau(y)` is the **first** positive
time with `phi_tau(y)(y) in N`. The **section** is

    Sigma = { y in S : the nearest pair is strict, all gaps >= d, R(y) = S_1, R'(y) > 0 }.

`N` lies in `Sigma`. In the planar case `dim Sigma = 4` (section 5). On each `y` in `N` the rule gives
a **leg** `[0, sigma(y)]` with `R = S_1` at `t = 0` and `t = sigma(y)`, `R > S_1` on `(0, sigma(y))`
(N1), and hypothesis H (`R'' < 0` on the leg, o2, from note 41 section 1 read). H makes the leg a
single hump, so the leg end is the first positive return of `R` to level `S_1`. The **peak**
`M(y) = max_{0 <= t <= sigma(y)} R(phi_t(y))` is attained on the leg.

## 3. The measure-neutral core (proved; no reads)

The whole of the three-body problem is absent from this lemma. It is a statement about an abstract
expanding set. Proving it once, separately, is what lets sections 5 to 7 name their inputs and stop.

**Lemma A (expansion makes a set null).** Let `(X, mu)` be a measure space. Let `N subset X`,
`mu`-measurable, with `mu(N) < infinity`. Let `F : N -> N` be injective and `mu`-preserving:
`mu(F(A)) = mu(A)` for every measurable `A subseteq N`. Let `M : N -> (0, infinity)` be measurable
and satisfy, for some `lambda > 1` and some `m > 0`,

    M(y) >= m for all y in N,     M(F y) >= lambda M(y) for all y in N.

Then `mu(N) = 0`. In particular `N` has empty interior in any space that `mu` charges on open sets.

*Proof.* For a bound `B >= m` put `V_B = { y in N : M(y) <= B }`. It is measurable and
`N = union_{j >= 0} V_{m + j}`. It is enough that `mu(V_B) = 0` for each `B`. Fix `B`, put
`v = mu(V_B)`, and suppose `v > 0`.

*Step 1 (a number K).* `M(F^k y) >= (1 + k(lambda - 1)) M(y)` for every `y` and `k >= 0`: the step is
`lambda (1 + k (lambda - 1)) >= 1 + (k + 1)(lambda - 1)`, i.e. `k (lambda - 1)^2 >= 0` (program:
`one_step_of_the_bernoulli_bound`). Since `M > m`, choose an integer `K >= 1` with
`K (lambda - 1) m >= B`. For `w in N` and `k >= K`,

    M(F^k w) >= (1 + k (lambda - 1)) M(w) > (1 + K (lambda - 1)) m >= m + B > B,

so `F^k w` is **not** in `V_B` (program: `a_grown_peak_clears_the_bound`).

*Step 2 (disjoint images).* Put `A_j = F^{jK}(V_B)`, `j = 0, 1, 2, ...`, all in `N`. They are
pairwise disjoint: if `x in A_j ∩ A_l` with `j < l`, then `x = F^{jK}(u) = F^{lK}(w)` with
`u, w in V_B`; write `F^{lK} = F^{jK} o F^{(l-j)K}`; injectivity of `F^{jK}` gives
`u = F^{(l-j)K}(w)`; Step 1 with `(l - j) K >= K` gives `M(u) > B`, contradicting `u in V_B`.

*Step 3 (counting).* `F` preserves `mu` and is injective, so `mu(A_j) = v` for every `j`. The `A_j`
are pairwise disjoint subsets of `N`, so `n v = mu(A_0 ∪ ... ∪ A_{n-1}) <= mu(N) < infinity` for every
`n`. Taking `n v > mu(N)` contradicts this (program:
`too_many_disjoint_copies_overfill_the_set`). Hence `v = 0`.

So `mu(V_B) = 0` for all `B` and `mu(N) = mu(union_B V_B) = 0`. A set with an interior point has
positive `mu` wherever `mu` charges open sets, so `N` has none. `square`

Lemma A is a hand theorem, proved in full here. The program checks its three arithmetic steps
(section 3 of the `.chem.py`).

## 4. Injectivity of the first-return map (INJ; proved in full)

**Lemma B (INJ).** If `tau` is the first return time to `N` (N2'), then `F : N -> N`,
`F(y) = phi_{tau(y)}(y)`, is injective.

*Proof.* Suppose `F(y_1) = F(y_2) = z` with `y_1, y_2 in N`, `y_1 != y_2`. Both lie on the orbit of
`z` **before** `z`, hence on one orbit; relabel so that `y_2 = phi_s(y_1)` with `s > 0`, taking `y_2`
the later of the two. Because `phi_{tau(y_1)}(y_1) = z != y_2`, the time from `y_1` to `y_2` is
`s < tau(y_1)`. Then `y_2 in N` is reached at the positive time `s < tau(y_1)`, contradicting that
`tau(y_1)` is the **first** positive time with `phi_{tau(y_1)}(y_1) in N`. Hence `y_1 = y_2`. `square`

Lemma B uses only (N2') and the group law of the flow. It is the only piece needing no external fact.
Without (N2') it fails: `r2-g8-o` section 5 gives a non-injective bookkeeping `tau` obeying (N3)
whose orbit returns to `{M <= 2}` infinitely often, so Lemma A's disjointness step needs INJ.

## 5. The two primitive inputs

Everything in sections 6 and 7 other than Lemma A and Lemma B rests on exactly two facts, both
standard analysis, neither expressible in chemlean.

- **[Flux] (a finite invariant flux measure on the section).** On the reduced shell `S` the
  restricted symplectic form `sigma` has kernel `span(X)`; on the transverse section `Sigma` the
  restriction `omega := sigma|T Sigma` is a nondegenerate 2-form whose top power `mu := omega ^ omega`
  is a volume form; `mu` is finite on relatively compact subsets of `Sigma`; and the first-return map
  `F` preserves `mu`. This bundles the regular-value/submersion theorem (`Sigma` is a C^1
  hypersurface), Liouville's theorem, the fact that a smooth nondegenerate top form has finite total
  variation on a relatively compact set, and the return-map form preservation. Note 143 section 2
  (**read this pass**) states the nondegeneracy and the preservation exactly ("event-time variations
  only add flow vectors"); the rest is textbook.
- **[Reg] (regularity of the leg, peak and return time).** The flow depends C^1 on the initial
  condition on compact time boxes, and `R'' < 0` on the leg (H) makes the leg end a transversal
  crossing of `{R = S_1}`. Hence the leg end `sigma`, the turn time, the peak `M`, and the first
  return time `tau` are continuous on `N`. A C^1 map between manifolds is locally Lipschitz, so it
  carries a null set to a null set; this is used in section 7.

The reduction is exactly this: **sections 6 and 7 use nothing but Lemma A, Lemma B, [Flux] and
[Reg].** The dimension count in `[Flux]` is `12 - 4 - 2 - 1 = 5` for `S` and one less for `Sigma`
(program: `the_section_is_one_dimension_below_the_shell`).

## 6. Theorem: mu(N) = 0

**Theorem C.** Let `N` be a first-return rule set with (N1) to (N5), `lambda > 1`, and let [Flux] and
[Reg] hold. Then `mu(N) = 0`, and `N` has empty interior in `Sigma`.

*Proof.* Apply Lemma A with `X = Sigma`, `F` the first-return map, `M` the peak, `m = S_1`. We have:

- `N` is `mu`-measurable: the rule defines it by a finite list of rational polynomial inequalities,
  hence by Borel conditions in `X`; and the certificate puts `N subset Sigma`. Measurability also
  follows from [Reg] once `M` is shown Borel.
- `mu(N) < infinity`: on `N` every gap is `>= d` (N2), so `U >= -P/d` and `T <= E + P/d`, so all
  velocities are bounded; by o1 Claim 1, at `R = S_1` with the nearest gap `< a`, `D <= S_1 + a`, so
  all positions are bounded. Thus `N` lies in a bounded subset of the level set `{R = S_1}` kept off
  collision by the gap floor, and its closure in phase space is compact. The flux density is a smooth
  function of the phase coordinates, hence bounded on that compact closure (it vanishes on the
  tangent locus `R' = 0`, it does not blow up there), so `mu(N) <= C * vol(N) < infinity`. The bound
  uses the whole level set `{R = S_1}`, not `Sigma = {R = S_1, R' > 0}` alone: `N subset Sigma`, but
  its closure can meet `R' = 0`, an open constraint, so the closure need not lie in `Sigma`. (This is
  FIN of `r2-g8-o`; it comes from the gap floor and `E < 0`, not from compactness of the shell.)
- `F` is injective and `mu`-preserving: Lemma B and [Flux].
- `M` is measurable and `M > S_1`: [Reg] gives `M` continuous; `R` rises from `S_1` at `t = 0`
  because `R'(0) > 0` on `Sigma`, so `M(y) > S_1` on `N`.
- `M(F y) >= lambda M(y)`: (N3).

Lemma A gives `mu(N) = 0` and empty interior. `square`

**Corollary C.1.** For every first-return rule set `N` with `lambda > 1`, given [Flux] and [Reg],
`mu(N) = 0`. This is `r2-g8-o` Corollary 1.1, with FIN, MEAS, INJ now proved from Lemma A, Lemma B,
[Flux] and [Reg].

## 7. The entry set is null (time-orientation fixed)

**Corollary D (entry flux null).** Let `Ent(N)` be the set of states in the shell whose forward orbit
meets `N`. Then `Ent(N)` is `sigma`-null in `S`.

*Proof.* `x in Ent(N)` iff `phi_t(x) in N` for some `t >= 0` with the orbit defined up to `t`, iff
`x = phi_{-t}(y)` for some `y in N`, `t >= 0`, the segment `[-t, 0]` being collision-free. So

    Ent(N) = union_{t >= 0} phi_{-t}(N) = Psi(D),   Psi(y, s) = phi_s(y),
    D = { (y, s) : y in N, s <= 0, the segment [s, 0] is collision-free }.

This is the **backward** flow image of `N` (the earlier file wrote it as a forward image; the
orientation is fixed here). The domain `D` is `mu x dt`-null in `Sigma x R`, because it is a subset of
`N x (-infinity, 0]`, which is null (`N` is `mu`-null by Theorem C, and a product with a null factor
is null). The map `Psi` is C^1 on the open collision-free region: the flow depends C^1 on the initial
condition ([Reg]) and crosses `Sigma` transversally (`R' > 0` there), so `Psi` is a local
diffeomorphism there, hence locally Lipschitz on countably many compact pieces covering that open
region. A locally Lipschitz map sends the null set `D` to a null set. So `Ent(N)` is null in `S`.
`square`

By [Reg] the same holds with `(-infinity, 0]` replaced by `[0, infinity)`; both flow directions are
C^1, which is why the earlier slip did not change the conclusion. It is corrected here so the proof
matches the definition. The scope of Corollary D is the subject of section 9.

## 8. Structural corollaries (proved; no reads)

**Corollary E (no finite trap).** No rule with a **finite** `N` satisfies (N1) to (N5), (N2') and
(N3) with `lambda > 1`.

*Proof.* By Lemma B, `F : N -> N` is injective; an injection of a finite set into itself is a
bijection, so `F` is a permutation of `N` and has finite order `k >= 1`: `F^k = id`. For any `y in N`,
`F^k y = y`, so (N3) iterated gives `M(y) = M(F^k y) >= lambda^k M(y) > M(y)` because `lambda > 1`,
contradiction. `square`

This says nothing about infinite `N`: an infinite invariant set can carry the growth (a countable
`N` on one orbit with `M = lambda^n` does). It rules out the naive "finitely many states" trap, and it
uses no measure at all.

**Corollary F.** `N` has empty interior in `Sigma`, by Theorem C. This excludes an "open trap": no
rule set is a neighbourhood of any of its points.

## 9. The scope limit, proved (nullness cannot decide rational membership)

The task requires the honest scope: nullness says only that a typical start is outside `N`. Section 9
proves that this limit is forced, so it is not a shortcoming of Theorem C.

**Lemma G1 (countable sets are null).** A countable subset of a measure space in which points are
null is null.

*Proof.* Write `C = {c_1, c_2, ...}`. For `eps > 0` cover `c_n` by a ball of measure `<= eps / 2^n`.
The total is `<= eps`. `square`

**Lemma G2 (no countable-change property separates `Q`).** Let `Q` be countable and nonempty, and let
`C` be any class of sets closed under subset and under countable union, containing all null sets. If
`N in C` then there is `N' in C` with `N' ∩ Q = Q`, namely `N' = N ∪ Q`.

*Proof.* `Q` is countable, hence null (G1), hence in `C`; `N ∪ Q in C` by closure under union; and
`(N ∪ Q) ∩ Q = Q != {}`. `square`

**Theorem G.** Let `Q_data` be the countable, nonempty set of rational starts. Then `N in C` (for `C`
the null sets, or any countable-change-closed class) does **not** imply `N ∩ Q_data = {}`: by Lemma
G2, `N ∪ Q_data` has the same property and meets `Q_data` in all of it.

So the two null conclusions available here — `mu(N) = 0` and `Ent(N)` null — are both in the null
class `C`, and by Theorem G **neither can yield a verdict on any given rational start**. The
empty-interior conclusion (`N` has no interior point) cannot either, by the even simpler observation
that `Q_data` itself has empty interior and meets itself in all of it. This is the honest scope. It
is why the rational question routes to the arithmetic leaves
(`r2-g8-o-rational-start-in-N` section 6, `r7`, `r3`, `r4`) and to the B/P alternatives, never to
measure. In particular: a **positive** fact about rational entry would have to be non-measure (e.g.
note 182's conditional arithmetic exclusion of a near-circular part of `N`); and a **negative** result
(no `x_0` enters `N`) would route the input to B/P and make the O coverage vacuous for it. Neither is
proved here, and neither is a measure statement.

## 10. The precise obstruction to strict closure

`strict_closed` is **false**, and it cannot be true for this lemma in this repository. The reason is
structural, not a missing idea.

Theorem C is proved modulo two facts, [Flux] and [Reg] (section 5). Both are theorems of real
analysis:

- [Flux] asserts the existence and properties of a symplectic flux measure on a C^1 manifold: a
  submanifold structure (regular value theorem), Liouville's theorem, and finiteness of a smooth top
  form on a relatively compact set.
- [Reg] asserts C^1 dependence of the solution of a smooth ODE on the initial condition.

chemlean decides exact arithmetic and the algebra of its own primitives (`docs/specs/language.md`); it
has no theory of manifolds, differential forms, or measure. **No program in this repository can check
[Flux] or [Reg]**, so every step that uses them is a join by reading, and the "no read-only join"
clause of strict closure fails. The same ceiling applies to the sibling `b4-o-oscillatory-arithmetic-
flux` and to the parent `r2-g8-o-rational-start-in-N` (which could not prove its own J-meas either).

The obstruction is on the formalization side, not on the mathematical side: Theorem C is a correct
theorem, and its combinatorial core (Lemma A, Lemma B, Corollaries E, F, Theorem G) is proved in full.
Strict closure would need one of

- (a) an in-repo derivation of [Flux] and [Reg] from chemlean's primitives — none exists, and building
  a measure/flow theory in chemlean is a new proof rule, i.e. a separate chemlean PR, out of scope
  here (`CLAUDE.md`); or
- (b) a proof of Theorem C that avoids measures and manifolds entirely, using only exact arithmetic.
  The recurrence argument in Lemma A is measure-theoretic at its heart (a finite invariant measure is
  what forces nullness); no arithmetic surrogate for it is known.

This pass reduces what has to be shown to (a) or (b) to exactly two facts; it does not claim to be
able to show them.

## 11. Interfaces to O1, O2, O3, and to H

- **O1 (infinitely many returns).** This lemma gives only that `N` is null. It does not show that any
  start returns infinitely often, nor that a rational one does. Existence of a returning real start is
  note 143 (read), and it is not rational.
- **O2 (peaks diverge).** Given (N3), `r2-g8-o-finite-cycle-rule` Theorem 1 items 4 and 5 give
  divergence of the peaks along the rule's orbit; this lemma supplies its two measure hypotheses
  (finiteness and preservation) as Theorem C. The `o2` leaf and `o1` supply the equivalence of
  divergent turn radii with `limsup R = infinity` under `Ret(S_1)`.
- **O3 (compact transitions).** Not addressed here. This lemma supplies only the measure layer (the
  flux form and its preservation).

**Exact interface to subtree H.** Nothing here depends on H. The rule (N1) to (N5), the section
`Sigma`, the flux measure and the first-return map are all outside H. If a later assembly needs the
all-time diameter bound (M1, H), that bound is separate and this lemma does not supply it.

## 12. Status and checks

`proved-conditional`. Lemma A, Lemma B, Corollary E, Corollary F and Theorem G are proved in full
here; Theorem C and Corollary D are proved from Lemma A, Lemma B, [Flux] and [Reg]. No `sorry`. No
float run. `strict_closed` is **false**: [Flux] and [Reg] are reads of standard analysis, not proofs
inside this file, and section 10 shows why no reduction within this repository can remove them.

Not shown (open; kept open here):

- **Existence of `N`** for any rational start (`r2-g8-o` section 8 item 4; `r7`).
- **Whether (N3) holds with a first-return `tau`** on any nonempty `N` (section 1 item 2).
- **Any rational-membership verdict** (Theorem G).
- **O1 existence, O3 transitions** (section 11).

Consistency check, not used in the proof: the classical statement that the oscillatory motions have
Lebesgue measure zero (Alekseev, Sitnikov, Chazy). I did **not** read those sources; the argument is
self-contained given Lemma A, Lemma B, [Flux], [Reg] and does not rest on the recollection.

Checks run (exact; see the `.chem.py` header for what each covers):

- `uv run chemlean three_bodies/leaves/b4-o-oscillatory-c4-flux-null.chem.py` -> `ok`.
- `uv run chemlean --sorries ...` -> same line; **no `sorry`**.
- `uv run ruff check` and `uv run ruff format --check` on the program -> clean.
- `general_theorem.chem.py` untouched; its one `sorry` `what_is_left_is_open` is unchanged.
