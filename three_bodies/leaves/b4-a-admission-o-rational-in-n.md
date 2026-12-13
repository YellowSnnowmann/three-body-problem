# b4-a-admission-o-rational-in-n: the O-rule admission interface, and the exact decidability criterion

Node A (admission), group `a-admission`, lemma **b4-a-admission-o-rational-in-n**.
Covers the inventory residual **a-admission-r22** ("r2-g8-o rational start in N",
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 2, row r21-r25).
Program: [b4-a-admission-o-rational-in-n.chem.py](b4-a-admission-o-rational-in-n.chem.py).

## Status

**proved-conditional.** `strict_closed = false`. Four parts, all settled in the direction asked.

1. **Nullness** (section 2). For a return rule set `N` obeying `(N1)`-`(N5)` with `lambda > 1`,
   and with `FIN`, `MEAS`, `INJ`, the flux measure is zero: `mu(N) = 0`, so `N` has empty
   interior in the section and the entry set is Lebesgue-null in the shell.
2. **The measure facts** (section 3): `INJ`, `MEAS`, `FIN` and flux preservation are proved for a
   first-return rule from the two standard reads [Flux] and [Reg].
3. **The exact decidability criterion** (sections 4 and 5, **proved this pass**). The entry
   predicate `x in Ent(N)` is `Sigma^0_2`; a set in that class is decidable iff it and its
   complement are both semi-decidable (Post), i.e. iff a computable **positive certificate**
   (modulus) and a computable **negative certificate** (separation) both exist. The class
   arithmetic is machine-checked; the earlier file named only "two sufficient routes" and did not
   assert the equivalence.
4. **The first section point** is decidable by the sign tower; it is exactly the case in which the
   `Sigma^0_2` predicate collapses to `Delta^0_1` because both certificates are available. This
   rests on two named sorries in sibling leaves (a1's `sqrt_independence`, a4's
   `the_decision_is_correct_for_every_tower`), not re-proved here.

**Not proved, kept open as Q_N** (section 10): whether any exact rational start lies in `N` or
enters it. The three obstructions are pinned exactly in section 6. `strict_closed = false` because
[Flux], [Reg] and Post's theorem are standard reads, not proofs inside this file, and Q_N is open.
Nothing here closes node A or O. This leaf supersedes the r22 part of
[b4-a-admission-oscillatory-rational-certificate](b4-a-admission-oscillatory-rational-certificate.md):
it keeps that leaf's Propositions and adds the nullness theorem, the machine-checked class
arithmetic, the proved criterion, and the direction correction of section 9.

**Sharpening of the task's phrasing.** "Any return rule set `N` with FIN, MEAS and INJ is
Lebesgue-null" is false as an implication from **those three alone**: a positive-measure `N`
carrying an injective measure-preserving map with bounded peak has all three and `mu(N) > 0`
(section 2). With `(N3)` (`M(F y) >= lambda M(y)`, `lambda > 1`) included in "return rule set" it
is exactly the theorem below. This corrects the phrasing; it does not weaken it.

## Sources, and whether they were read

"Read" means the file was opened on this branch (here or in the named sibling), not merely named.

| Source | Status |
| --- | --- |
| [r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md) | **read**. Used: FIN/MEAS/INJ, Theorem 1, Corollaries 1.1, 1.2, the `(N2')` first-return correction, section 6 (i)-(iv), section 8. |
| [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) | **read**. Used: the rule `(N1)`-`(N5)`, the peak `M`, Propositions 2 and 3, `N` defined by state-local rational inequalities. |
| [b4-o-oscillatory-c4-flux-null](b4-o-oscillatory-c4-flux-null.md) | **read**. Used: the two primitive reads [Flux] and [Reg], Lemma A, Lemma B, Theorem C, Corollary D, Corollary E. This leaf re-derives the admission reading on top of them. |
| [c3-p2-s2-l1-decidable-iff-computable-separation](c3-p2-s2-l1-decidable-iff-computable-separation.md) | **read**. The exact analogue for the P2 equality: Theorem L1, Corollary C1, the Post join J-a, and section 6 on what the equivalence does not say. Used as the template for sections 5 and 10. |
| [b4-o-oscillatory-c8-pi2-trichotomy](b4-o-oscillatory-c8-pi2-trichotomy.md) | **read** (sections 0-3). Used: the arithmetical class bookkeeping (`level`, `neg`), the two-model silence theorem (Pi-2 does not decide Sigma-1), and the `O in Pi_2` classification that this leaf's `Sigma^0_2` sharpens. |
| [b4-a-admission-m1-hardness](b4-a-admission-m1-hardness.md) | **read** (sections 0-2, 5). The template for a name-based impossibility and for the delimiter "Sigma_2-hardness does not reach rational starts". Used in section 6. |
| [b4-o-oscillatory-cycle-rational-entry](b4-o-oscillatory-cycle-rational-entry.md) | **read**. Used: Lemma L (the level of a rational start), Theorem A (O1-O3 assembly), Proposition N, correction C1. |
| [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md), [o2-visit-peak-time-lower-bound](o2-visit-peak-time-lower-bound.md) | **read** through the leaves above. Used: Claim 1 (`abs(D-R) <= r < a`), the trichotomy `(W)`, the leg/peak language, hypothesis H. |
| [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) | **read**. Used: `Q_data` is countable and nonempty; nullness cannot separate it; the two-line proof is re-given here as Lemma 6.4. |
| [a1-sqrt-independence](a1-sqrt-independence.md), [a4-sign-tower](a4-sign-tower.md) | **read** (statements and a4's proof). Used: distinct square-free radicals are `Q`-independent; the exact sign and zero test. Both facts are carried as named sorries in those leaves, not re-proved here: a1's `sqrt_independence` and a4's `the_decision_is_correct_for_every_tower`. |
| [Note 182](../notes/182-b-small-spin-transition.md) | **read** in full, sections 1-4, this pass. Used in section 9. |
| [Note 143](../notes/143-b-infinite-matches.md) sections 1 and 2 | **not opened this pass.** Reached through [Flux], which reports reading it. |
| Chazy, Sitnikov, Alekseev (oscillatory motions are null), Soare (recursion theory) | **quoted from memory, not read.** Consistency check only; nothing rests on them. Post's theorem is cited as the standard fact it is. |

Hand joins (no program checks them):

* **R1-R6** (as in [b4-o-oscillatory-c4-flux-null](b4-o-oscillatory-c4-flux-null.md) section 5):
  [Flux] = the regular-value/submersion theorem plus Liouville plus finiteness of a smooth top form
  on a relatively compact set plus first-return form preservation; [Reg] = `C^1` dependence of the
  flow on the initial condition, giving continuity of the leg end, the peak and the first-return
  time.
* **J-post.** Post's theorem: a set is decidable iff it and its complement are c.e. (equivalently
  `Delta^0_1 = Sigma^0_1 cap Pi^0_1`). Textbook; the same join `c3-p2-s2-l1` uses (its J-a).
* **J-level.** The repository convention for the arithmetical class bookkeeping: a closed condition
  in a computable state is `Pi^0_1`, an open one is `Sigma^0_1`; the `exists`/`forall` prefixes
  raise the level as in [b4-o-oscillatory-c8-pi2-trichotomy](b4-o-oscillatory-c8-pi2-trichotomy.md)
  section 1. Used in section 4.
* **J-comp** (the flow is computable): on the promise region the flow `(t, x) -> phi_t(x)` and the
  first-return map `G` are computable from a rational start and a rational time. A read of
  `r2-g9-t3-flow-computable` (the same J1 of
  [b4-o-oscillatory-c8-pi2-trichotomy](b4-o-oscillatory-c8-pi2-trichotomy.md)). Used in section 4.
* **J-sign** (a1+a4): a finite sign test over a tower of at most three square roots is decidable.
  It rests on two named sorries in those leaves, neither re-proved here: a1's `sqrt_independence`
  (the `Q`-independence of distinct square-free radicals) and a4's
  `the_decision_is_correct_for_every_tower` (the tower induction).
* **J-182** (note 182 read): the conditional exclusion, its ineffective `delta`, its silence at the
  parabolic circular end.
* **J-local-N:** `N` is defined by finitely many rational polynomial inequalities in the state.

No float run is used. All constants are rational.

## 1. Setting and the rule

Fix masses `m_i > 0`, `G > 0`, a rational gap floor `d > 0`, a rational section radius `S1 >= 1`, a
rational `lambda > 1`, and the level `(E, L)` of the start. The **reduced shell** `S` is the phase
space with the centre of mass fixed, `E` and `L` fixed, and the rotation removed; in the plane
`dim S = 5`. The **section** is `Sigma = {strict nearest pair, all gaps >= d, R = S1, R' > 0}`, a
`C^1` submanifold of dimension 4. The **flux measure** `mu` is the top power of the restricted
symplectic form on `Sigma`.

A **return rule set** is a Borel set `N` in `Sigma` obeying `(N1)`-`(N5)` of the finite-cycle rule:
a leg with peak `M`, a trip `F(y) = phi_tau(y)(y)` with `F(N) subset N` and clearance `d`, growth
`M(F y) >= lambda M(y)` (`(N3)`), a trip-time bound, and entry. A **first-return rule** adds
`(N2')`: `tau(y)` is the first positive return time to `N`.

`FIN: mu(N) < infinity`. `MEAS: N` Borel, `tau`, `M` Borel. `INJ: F` injective on `N`.
`FLUX: mu` nondegenerate and `F`-preserving. All four are proved for a first-return rule in
section 3.

The lemma has two conclusions. **(L1) Exact nullness.** Every return rule set `N` with `(N3)`,
`lambda > 1`, and FIN, MEAS, INJ has `mu(N) = 0`, empty interior in `Sigma`, and a Lebesgue-null
entry set in the shell. **(L2) Admission at the first section point.** If the exact rational start
`x0` lies on `Sigma` (`t* = 0`), then `x0 in N` is decidable by the sign tower (section 7). For a
later crossing the entry predicate is `Sigma^0_2` and no finite sign test decides it (sections 4,
8). Whether any rational start lies in `N` is Q_N (section 10).

## 2. Nullness: `mu(N) = 0`

**Theorem 2.1.** Let `N` be a return rule set with `(N1)`-`(N5)`, `lambda > 1`, and FIN, MEAS, INJ.
Then `mu(N) = 0`.

*Proof.* For `B >= S1` put `V_B = {y in N : M(y) <= B}`, measurable by MEAS, with `N` the
increasing union of the `V_B`. Fix `B`, put `v = mu(V_B)`, suppose `v > 0`.
*Step 1.* By `(N3)` and induction, `M(F^k y) >= (1 + k(lambda-1)) M(y)`; the step is
`lambda(1 + K(lambda-1)) >= 1 + (K+1)(lambda-1)`, whose slack is `K(lambda-1)^2 >= 0`
(program `one_step_of_the_bernoulli_bound`). Choose `K >= 1` with `K(lambda-1) S1 >= B`. Since
`M(w) > S1`, `M(F^k w) >= (1 + k(lambda-1)) M(w) > (1 + K(lambda-1)) S1 >= S1 + B > B` for
`k >= K`, so `F^k w` is not in `V_B` (program `a_grown_peak_clears_the_bound`).
*Step 2.* `A_j = F^{jK}(V_B)`, `j >= 0`, lie in `N` by `(N2)` and are pairwise disjoint: if
`x = F^{jK}(u) = F^{lK}(w)` with `j < l`, injectivity of `F^{jK}` gives `u = F^{(l-j)K}(w)` with
`(l-j)K >= K`, so `M(u) > B`, contradicting `u in V_B`.
*Step 3.* By FLUX `mu(A_j) = v`; the `A_j` are disjoint in `N`, so `n v <= mu(N) < infinity` for all
`n` (FIN). Taking `n` with `n v > mu(N)` contradicts this
(program `too_many_disjoint_copies_overfill_the_set`). Hence `v = 0`. So `mu(V_B) = 0` for all `B`
and `mu(N) = 0`. QED.

This is the Poincare recurrence count with the peak as the escaping quantity. FIN comes from the gap
floor and `E < 0`, not from compactness of the whole shell.

**Corollary 2.2 (empty interior).** `N` has no interior point in `Sigma`. A point of interior has a
neighbourhood on which the volume form `mu` is positive, so that neighbourhood has positive `mu`;
but `mu(N) = 0`. QED.

**Corollary 2.3 (entry set null).** Let `Ent(N)` be the set of states in the shell whose forward
orbit meets `N`. Then `Ent(N)` is Lebesgue-null, hence has empty interior in `S`. `Ent(N)` is the
backward flow image of `N` (the orientation of
[b4-o-oscillatory-c4-flux-null](b4-o-oscillatory-c4-flux-null.md) section 7); its domain is
`mu x dt`-null because `N` is `mu`-null, and the flow is `C^1` there by [Reg], hence locally
Lipschitz, which sends null sets to null sets. QED.

**Why FIN, MEAS, INJ alone do not give nullness.** Take a positive-measure `N` with an injective
measure-preserving `F` (a first-return map, or the identity) and a bounded peak. Then FIN holds
(`mu(N) < infinity`), MEAS holds, INJ holds and `mu(N) > 0`. What is absent is `(N3)`: with
`lambda = 1` the growth factor `1 + K(lambda-1)` equals `1` for every `K` (program
`the_growth_ratio_must_exceed_one`) and no bound is cleared. So `(N3)` with `lambda > 1` is exactly
the dynamical content that forces nullness. This matches
[b4-o-oscillatory-c4-flux-null](b4-o-oscillatory-c4-flux-null.md) section 1.

## 3. The four measure facts (from [Flux] and [Reg])

**INJ.** For `(N2')`, `F` is injective: if `F(y_1) = F(y_2) = z`, `y_1 != y_2`, both lie on the
orbit of `z` before `z`, so `y_2 = phi_s(y_1)`, `0 < s < tau(y_1)`, and `y_2 in N` is reached at the
positive time `s < tau(y_1)`, contradicting first return. For a general `tau` this is the **INJ
hypothesis**; it can fail, and r2-g8-o section 5 gives a bookkeeping `tau` obeying `(N3)` with `F`
not injective.

**MEAS.** [Reg] gives the leg end `sigma`, the peak `M` and the first-return time `tau` continuous
on `N`, hence Borel. (The leg is a single hump by H, so the leg end is a transversal crossing of
`{R = S1}`.)

**FIN.** On `N` every gap is `>= d` `(N2)`, so `U >= -P/d` with `P = G sum m_i m_j`, and with
`E < 0` the kinetic energy `T = E - U <= E + P/d` bounds the speeds. At `R = S1` the nearest gap is
`< a = P/(-E)` (o1 Claim 1) and the third body is at distance `S1` from the pair centre, so `N` is
relatively compact in `Sigma`. [Flux] then bounds `mu(N) <= (sup rho) Leb(N) < infinity`.

**FLUX.** `ker sigma = span(X)` on `S`; at `Sigma`, `dR(X) = R' > 0`, so `ker sigma|T Sigma = {0}`
and the restricted 2-form is nondegenerate on the 4-dimensional `Sigma`; its top power is a volume
form. First-return `F` preserves it because the flow preserves `sigma` and event-time variations add
only flow vectors.

The program checks one exact toy instance of the linear algebra: on a codim-1 subspace `{a . y = 0}`
of a 4-dimensional symplectic space, the flux 3-form `i_X(Omega^2)` is nonzero exactly when
`a . X != 0` (`flux_is_nondegenerate_exactly_when_transverse`,
`flux_vanishes_on_a_tangent_field`). It says nothing about the real flow.

## 4. The entry predicate is `Sigma^0_2` (level arithmetic, machine-checked)

**Definition 4.1.** For a computable start `x` in `S`, `x in Ent(N)` iff there is an `n >= 0` with
`G^n(x) in N`, where `G` is the first-return map to `Sigma` (`G` here is not the gravitational
constant of section 1). This agrees with the shell-set reading of Corollary 2.3 because `N` lies in
`Sigma`: a forward orbit meets `N` exactly when some first return lands in it. Each atomic test
`G^n(x) in N` is a closed condition on a computable state, hence `Pi^0_1` (J-level); the outer
`exists n` gives `Sigma^0_2`. Equivalently, presented as stages `N = cap_k N_k` with `N_k`
decreasing closed outer approximations, the same `exists n, forall k` shape appears (section 8).

**Proposition 4.2.** `Ent(N)` is `Sigma^0_2` relative to the computable presentation of the flow
(J-comp); its complement is `Pi^0_2`. *Proof.* `exists n` over a `Pi^0_1` matrix is `Sigma^0_2`; the
complement `forall n` over a `Sigma^0_1` matrix is `Pi^0_2`. Both levels are machine-checked in the
program (`the_entry_predicate_is_sigma2`, `the_non_entry_predicate_is_pi2`), which re-uses the
`level`/`neg` arithmetic of [b4-o-oscillatory-c8-pi2-trichotomy](b4-o-oscillatory-c8-pi2-trichotomy.md)
and agrees with the `O in Pi_2` classification there and with `Z in Sigma^0_2` in
[CORE-c3-p2.md](CORE-c3-p2.md) section 1.

**Remark 4.3 (this is one level above the P2 equality).** The P2 equality's set
`Z_sec = {Delta = 0}` at a fixed section is `Pi^0_1` (a closed condition on a computable real), so
its complement is `Sigma^0_1` and decidable iff one computable separation exists
([c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md) Theorem L1). The O-rule entry set
is `Sigma^0_2`, so **neither** side is semi-decidable for free: it needs the positive certificate
**and** the separation. This is the precise sense in which the O-rule admission needs strictly more
than the P2 *section* equality: the section equality has one side (`Sigma^0_1`) semi-decidable for
free, the O-rule entry neither. (The P2 *global* equality `Z`, over all crossings, is itself
`Sigma^0_2` per [CORE-c3-p2.md](CORE-c3-p2.md) section 1, the same level as `Ent(N)`; the contrast
drawn here is with the single-crossing equality `Z_sec`.)

## 5. The exact criterion (proved)

**Definition 5.1 (finite certificates).** A **positive certificate** for `Ent(N)` is a computable
relation `C_+(x, c)` (`c` a finite object) with `C_+(x, c) => x in Ent(N)` and, for every
`x in Ent(N)`, some `c`; equivalently, membership is semi-decidable (`Sigma^0_1`), presented as a
c.e. union of basic open conditions (rational balls) whose union is exactly `Ent(N)`. A **computable
separation** (negative certificate) for `Ent(N)` is a computable relation `C_-(x, d)` with
`C_-(x, d) => x not in Ent(N)` and, for every `x not in Ent(N)`, some `d`; equivalently, non-entry
is semi-decidable (`Sigma^0_1`). One may take `d` to be a certified lower bound `g(x) > 0` on the
distance from `x` to the entry set (the "separation" of the strategy).

**Theorem 5.2 (the exact criterion).** For a computable start `x`,

> `x in Ent(N)` is decidable  <=>  both a positive certificate and a computable separation exist.

*Proof.* (`=>`) A decision machine gives both: run it. (`<=`) Dovetail the two semi-decisions; on
`x in Ent(N)` the positive search halts, on `x not in Ent(N)` the separation search halts, and
exactly one halts, so the parallel machine halts on every `x` with the correct answer. This is
Post's theorem (J-post): `Delta^0_1 = Sigma^0_1 cap Pi^0_1`. The dovetail is machine-checked over a
finite model (`two_semi_decisions_give_a_decision`). QED.

**Corollary 5.3.** By Proposition 4.2 the entry predicate is `Sigma^0_2`. Being `Sigma^0_2` gives
neither certificate; the two-model check in the program
(`sigma2_does_not_decide_sigma1`) shows that the class bound is silent: two finite models satisfy
the axioms "`Ent(N)` is `Sigma^0_2`, `x not in Ent(N)` is `Pi^0_2`" while disagreeing on
"`Ent(N)` is `Sigma^0_1`". So no argument from the logical class alone decides membership.

**Corollary 5.4 (certificate schemes).** A sound and complete finite structural certificate scheme
for `Ent(N)` exists iff `Ent(N)` is decidable iff both the positive certificate and the separation
exist. (Sound and complete means exactly that membership is c.e.; the reverse is by definition.)
This mirrors [c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md) Corollary C1.

The criterion is existence: it does not say which side holds, and neither object is built here. The
two missing objects are named in section 6 and section 10.

## 6. The three obstructions, pinned exactly

**6.1 No robust verifier (proved).** `Ent(N)` has empty interior (Corollary 2.3). Hence no verifier
whose accepted set contains a nonempty open ball can be sound for membership: such a ball would be a
nonempty open subset of `Ent(N)`. So the enclosure/box route (the one a7 affords) can never *accept*
a member by an open condition; a sound positive certificate must be a pointwise, closed condition
(exactly as [c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md) section 6 and CORE-c3
section 4.1 say for P2). This is machine-checked in a finite model: with exact rational weights, a
set of measure zero contains no ball (`a_null_set_contains_no_ball`). **Where it fails:** at any
acceptance region with interior, i.e. at every step that reads a finite enclosure.

**6.2 No effective threshold (note 182; section 9).** Note 182 excludes algebraic starts from a
subset `N_ecc` of `N` only conditionally on an eccentricity lower bound `e >= R^(-1/2-delta)`, and
its `delta` is ineffective. It therefore supplies no computable separation on `N_ecc`: the exclusion
cannot be run, and it is silent at the parabolic circular end. **Where it fails:** at the ineffective
`delta` and at the near-circular regime.

**6.3 The `Sigma^0_2`/`Sigma^0_1` collapse is not available (Q_N).** Decidability needs each side in
`Sigma^0_1` (Theorem 5.2). No positive certificate exists for a nonempty `N`: by Definition 5.1 such
a certificate makes membership semi-decidable, i.e. `Ent(N)` is `Sigma^0_1`, a c.e. union of basic
open sets, hence open in the topology of `S`. But `Ent(N)` is null (Corollary 2.3), so every open
subset of it is empty; hence `Ent(N)` would be empty, yet it contains the nonempty `N`
(`N subset Ent(N)` at `t = 0`). So the accepted set of any sound and complete positive semi-decision
is empty. (Soundness alone is not enough: it only says the accepted set lies inside `Ent(N)`;
completeness forces equality.) For `N` empty the empty certificate is valid, but then no start
enters and Q_N is vacuous. The enclosure modulus a7 names (`validated_enclosure_converges`) is
only the open half of the positive side from below. No separation exists: no computable
lower bound on the distance from a non-entering rational start to `Ent(N)` is known. **Where it
fails:** at the `forall k` (unbounded stage) of the positive side and at the absent lower bound of
the negative side. A genuine `Sigma^0_2`-completeness of the *specific* flow predicate is **not**
established:
that would need a halting reduction, which the repository does not have (the `m1`/`t3` hardness
leaves are different families; by [b4-a-admission-m1-hardness](b4-a-admission-m1-hardness.md)
section 5 that hardness does not reach rational starts). So "the class is too high" is pinned as a
structural fence, not as a proved undecidability of the rational-start question.

**6.4 Nullness cannot decide it (proved).** *Lemma.* A countable set with null points is null.
*Proof.* Cover `c_n` by a ball of measure `<= eps/2^n`. QED. So `Q_data` (the rational starts) is
null; and if a class of sets is closed under countable change and contains all null sets, then for
`N` in the class `N union Q_data` is in the class and meets `Q_data = Q_data`, so the class cannot
separate `Q_data` from `N`. Hence none of `mu(N) = 0`, `Ent(N)` null, `N` with empty interior yields
a verdict on any rational start (r7, re-proved here).

## 7. The first section point is decidable: the collapse case

Let `x0` be an exact rational state (rational masses, `G`, positions, velocities), centre of mass at
rest. Its own energy `E(x0)` need not be rational (o7; the entry leaf's Lemma L).

**Lemma 7.1.** Suppose `x0 in Sigma` (`t* = 0`), and `N` is defined by finitely many rational
polynomial inequalities in the state, with the level fixed by the start. Then `x0 in N` is decidable
by exact arithmetic in a multiquadratic field.

*Proof.* The pairwise distances are `r_ij = root(q_ij)` with `q_ij` a positive rational. Remove
square factors and keep the distinct square-free radicals `s_1, s_2, s_3`; distinct ones are
`Q`-independent (a1), so every rational function of the rational coordinates and the distances lies
in `K = Q(root(s_1), root(s_2), root(s_3))`, a tower of at most three quadratic steps, degree at
most `2^3 = 8` (program assertion `2**3 == 8`). In particular `R`, `R'`, `E(x0)` (if the rule's list
includes it) and every defining polynomial evaluated at `x0` lie in `K`. Each defining predicate is
a sign test `p(x0) >= 0`, equality handled as sign zero. By a4 the sign of any element of such a
tower is decided exactly, so every predicate is decided and so is their finite Boolean combination.
QED.

**Remark 7.2 (this is exactly the collapse).** At `t* = 0` the sign tower decides membership
outright, so both certificates of Theorem 5.2 are available and the `Sigma^0_2` predicate collapses
to `Delta^0_1`. If `x0` is not on `Sigma`, the first section point is `phi_{t*}(x0)` with `t* > 0`,
the flow map at a non-explicit time is not presented as a finite radical expression, and the tower
has no input: only the section point that is the start itself is decided.

## 8. A later crossing needs countable quantification

Present the rule as countably many finite stages `N_k`, decreasing, with `N = cap_k N_k`. Then `x0`
enters `N` iff

> there is `n >= 0` with, for every `k >= 0`, `G^n(x0) in N_k`,

with `G^0 = identity` covering `t* = 0`. Each atomic predicate `G^n(x0) in N_k` is decided by a
validated enclosure when the margin is strict (a7). The whole statement is the `exists n, forall k`
alternation of Proposition 4.2: the sign tower, which decides a finite Boolean combination of local
signs, does not decide it. This is the certificate-side form of section 6.4 ("nullness is blind to a
countable set").

## 9. Note 182: exact conditional exclusion, and the direction correction

Note 182 (read in full) improves note 178 away from the pole. It replaces note 178's fixed
eccentricity lower bound `eta` by `R^(-1/2-delta)`, `delta in (0, 1/2)`, ineffective, with the extra
space condition `|Proj e| >= eta`, and bounded outer angular momentum removed in its section 4. The
conclusion is the same: the six-component record at the crossing is farther than `R^(-C)` from every
real algebraic tuple of bounded degree and height.

> **Note 182.** Under an eccentricity **lower bound** `e >= R^(-1/2-delta)` at the crossing (plus the
> stated hypotheses), a bounded-degree, bounded-height algebraic start cannot be the crossing
> record. `delta` is ineffective.

**Consequence, in the right direction.** A rational start is an algebraic tuple of degree 1 and
finite height. If its orbit enters `N` at a later crossing where the limiting binary satisfies
`e >= R^(-1/2-delta)` and note 182's reconstruction hypotheses hold, the record is simultaneously
algebraic and far from every algebraic tuple, a contradiction. Hence, **conditionally**,

> rational starts are excluded from the subset `N_ecc` of `N` on which the peak's limiting binary
> keeps eccentricity `>= R^(-1/2-delta)`.

Note 182 excludes only: it never admits a start, its `delta` is ineffective (so it gives no
computable separation, section 6.2), and `N_ecc` is not effectively checkable.

**Direction correction (do not trust the old headers).** r2-g8-o section 6(iv),
`b4-o-oscillatory-cycle-rational-entry` section 5, and `b4-o-oscillatory-arithmetic-decision`
section 2 label this "the near-circular part of `N`". That is the opposite of the note: note 178/182
**require** the eccentricity bounded below, so the excluded subset is the **non-near-circular** one,
and the near-circular part (`e < R^(-1/2-delta)`) is the regime the note does **not** cover. Note 182
section 3 says the exactly circular parabolic end, where note 41 allows `e` of order `R^(-3/2)`, is
"still not covered"; the program records that for `0 < delta < 1/2` the threshold exponent
`1/2 + delta` lies strictly between `1/2` and `3/2`
(`the_note_182_threshold_lies_inside_the_parabolic_end`), so the parabolic end lies below the
requirement. The negative verdict is unchanged; the subset it touches is the other one.

## 10. The named open question Q_N

> **Q_N (residual a-admission-r22, open half).** Is there an exact rational state `x0`, a rational
> `S1 >= 1`, `d > 0`, `lambda > 1`, and a set `N` in `Sigma` defined by finitely many rational
> polynomial inequalities, with a first-return rule `(N1)`-`(N5)` and `x0 in N` (`t* = 0`), or with
> `x0` entering `N` at a certified `t* > 0`?

Both directions are open.

* **Positive.** No rational start in `N` is known. Constructing one is the open core r44 of the
  entry leaf; note 143 gives real orbits but "does not place a fraction on the infinite orbit" (read
  through the leaves). By Theorem 5.2, a positive instance needs only the decidable membership; a
  construction would supply it (the `t* = 0` sign test is available, section 7).
* **Negative.** No proof that no rational start enters `N` exists. Nullness cannot give one
  (section 6.4). Section 9 excludes at most `N_ecc`, conditionally and ineffectively.

**What a decision would require, in criterion form.** By Theorem 5.2, a decidable admission test on
the rational starts is exactly the conjunction of (i) a computable positive certificate (a finite
entry certificate class, or the a7 modulus `validated_enclosure_converges`) and (ii) a computable
separation (a finite non-entry certificate class, or a computable lower bound on the distance to
`Ent(N)` off it). Both are missing; section 6 pins where. This is the precise form of the strategy's
"membership is decidable iff a computable separation/modulus exists" for this set, and it is now a
theorem (5.2), not a remark. No hardness result for `N` entry is recorded, and (section 6.3) a
halting reduction would be needed to supply one.

## 11. Interfaces to O and to H

* **O1-O3.** `b4-o-oscillatory-cycle-rational-entry` Theorem A (read) shows: given `x0 in N` with a
  first-return rule `(N1)`-`(N5)`, `lambda > 1`, `T0 >= 3/2`, the orbit has infinitely many returns
  with peaks `S1(1+j(lambda-1)) - a -> infinity` and all gaps `>= d`. This leaf supplies the
  admission side (nullness, the criterion, the `t* = 0` test); Q_N is what blocks O1 for a rational
  start. Nothing here proves existence of an oscillatory rational orbit.
* **To H.** `N`, `Sigma`, the flux measure, `F` and `(N1)`-`(N3)` are all outside H. Nothing here
  proves or assumes H1-H7 or H771-H774. If a later assembly needs the all-time diameter bound
  (M1, H), that is a separate interface, not used here.

## 12. What is shown, and what is not

**Shown by hand (given the standard reads R1-R6, J-post, J-sign).**

* Theorem 2.1 (`mu(N) = 0`), Corollaries 2.2 (empty interior), 2.3 (entry set null).
* Section 3: INJ for a first-return rule, MEAS, FIN, FLUX nondegeneracy and preservation.
* Section 4: `Ent(N)` is `Sigma^0_2` (machine-checked level arithmetic).
* Theorem 5.2: decidable iff a positive certificate and a computable separation both exist; and the
  corollaries 5.3, 5.4. Section 6.1 (no robust verifier, machine-checked finite model); 6.4
  (nullness cannot decide).
* Lemma 7.1: the `t* = 0` membership test is decidable by the sign tower.
* Section 9: the exact note-182 conditional exclusion and the direction correction.

**Not shown (open, kept open here).**

* Q_N, in either direction (section 10).
* A computable separation for `Ent(N)`, and a positive certificate for a **nonempty** `N`. For a
  nonempty return rule set `N` under section 2's hypotheses no positive certificate exists (6.3: a
  semi-decidable set is open, `Ent(N)` is null, so such a set is empty, yet `Ent(N)` contains `N`).
  For an empty `N` the empty certificate is
  valid, but then no start enters and Q_N is vacuous. So on the only case Q_N asks about, the
  positive side is impossible and the separation is missing (sections 6, 10).
* Whether a nonempty first-return `N` can satisfy `(N3)` with some `lambda > 1` (r2-g8-o section 8,
  item 2).
* A `Sigma^0_2`-completeness of the specific flow predicate (needs a halting reduction; not
  available).

**Checks run.**

```sh
uv run chemlean        three_bodies/leaves/b4-a-admission-o-rational-in-n.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-o-rational-in-n.chem.py
uv run ruff check      three_bodies/leaves/b4-a-admission-o-rational-in-n.chem.py
uv run ruff format --check three_bodies/leaves/b4-a-admission-o-rational-in-n.chem.py
```

`general_theorem.chem.py` was not touched and its `--sorries` was not run (the final judge's job).
Results: `uv run chemlean` and `--sorries` both print
`ok (6 assertions, 13 theorems; resting 5 on assumptions)` and list **no** `sorry`; ruff reports
`All checks passed!` and `1 file already formatted`. The program machine-checks the recurrence
arithmetic (`a_grown_peak_clears_the_bound`, `one_step_of_the_bernoulli_bound`,
`the_growth_ratio_must_exceed_one`, `too_many_disjoint_copies_overfill_the_set`), the dimension
counts, the flux linear algebra, the note-182 exponents, the level arithmetic
(`the_entry_predicate_is_sigma2`, `the_non_entry_predicate_is_pi2`), the class silence
(`sigma2_does_not_decide_sigma1`), the criterion's algorithmic core
(`two_semi_decisions_give_a_decision`) and the no-robust-verifier fact
(`a_null_set_contains_no_ball`). It reaches no real-flow fact.
No float run is used; all checked constants are exact rationals.

**Status: proved-conditional, `strict_closed = false`.** The measure facts, the nullness theorem, the
class arithmetic, the criterion and the `t* = 0` decision are shown; the reads R1-R6, J-post and
J-sign and the open Q_N keep this leaf out of strict closure, and J-sign itself rests on the two
named dependency sorries a1 `sqrt_independence` and a4 `the_decision_is_correct_for_every_tower`.
No theorem is weakened, no bound is
widened, no case is dropped, and no refutation is treated as closure of a refuted parent.
