# b4-x-integration-source-fejoz-zhao: read Fejoz 2002 and Zhao, and note 179

Serves the x-integration group (inventory residual **r90**: "note 179 / Fejoz"). Kind: source
discharge. Program: `b4-x-integration-source-fejoz-zhao.chem.py`
(`uv run chemlean`: 14 theorems, no error; `--sorries`: 8 theorems rest on a named `sorry`, 7 on
`given` assumptions).

**Status: proved-conditional. This is a source-read and restatement leaf; it proves no new dynamical
theorem.** It reads the two literature inputs of `c5-s2tail-A3` and `c5-s2tail-A4` (Zhao and Fejoz) in
full, puts them into firm statements, and settles the measure-space question the task raises. It does
not close A3 or A4: both still rest on the quoted KAM theorems, whose proofs are read but not rechecked,
and on the still-open rational-start question.

## 1. What the task asks, and what the sources say

The task, the A4 leaf's adversarial check, and `CORE-c5-s2tail.md` refutation 8 all say the same thing:

> A4's positive measure is in mass-times-phase space, so "for some rational masses" does not follow.

Read against the actual papers, that claim is **half right and half wrong**. The two halves matter, so
they are separated here.

* **The statement of Fejoz 2002 Theorem 3.3 is in `P x M`.** Definition 2.1 puts the perturbing region
  `Pi^k_eps` in `P x M` (`P` the restricted planar phase space, `M ~ R^3` the masses), and the abstract
  says the region is defined "in the direct product of the phase and parameter spaces". Theorem 3.3
  reads "inside the perturbing region `Pi^{k+n(tau+4)}_eps`: a positive measure of ... tori ...
  survive". So the **bare statement** places the positive measure in `P x M`. Read alone it gives a
  positive-measure set of masses (program: `positive_product_measure_does_not_give_a_nonempty_fibre`),
  which can miss every rational mass. **This half of the task's claim is right.**
* **The conclusion "so 'for some rational masses' does not follow" is wrong.** Fejoz proves Theorem 3.3
  from **Theorem 3.2** applied with the parameter `h = (a1, a2, c)` at fixed masses, and Theorem 3.2 is
  **uniform in `h`**: for every `h` in a ball whose shifted frequency is Diophantine, an invariant torus
  exists. The set of such `h` has positive measure, and `h = (a1, a2, c)` are phase coordinates at fixed
  masses. By Part B the mass fibre of the perturbing region is nonempty at **every** mass. So at every
  fixed mass there is a positive-measure set of surviving tori; hence for **every** rational mass triple
  a positive-measure set of starts survives, and **"for some rational masses" DOES follow.** The engine
  is `the_per_fixed_mass_reading_follows_from_theorem_3_2`; the repair of the naive reading is
  `uniformity_in_the_parameter_gives_every_fibre`.

**Correction to the earlier version of this leaf.** That version said "the sources do not say that [the
measure lives in `P x M`]". On re-reading the text that is too strong: the *statement* does place the
measure in `P x M`. What rescues the fixed-mass reading is not the statement but the **proof** (Theorem
3.2's uniformity). The earlier version's conclusion ("for some rational masses" follows) stands; its
reason is corrected here. This also reconciles with the sibling leaf
`b4-x-integration-return-tail-sources`, which reaches the same conclusion by the same mechanism
(section 6).

Note 179 is also asked for, in all sections; it is a node R source with no link to Fejoz or Zhao, and is
reported in section 7.

## 2. Sources and read status

| Source | Read |
| --- | --- |
| J. Fejoz, *Quasiperiodic motions in the planar three-body problem*, JDE 183 (2002) 303-341 | **read**: abstract; §1; §2.1 Definition 2.1 and 2.2 (perturbing and asynchronous regions) and the lunar/planetary sub-regions; §2.2 Prop 2.1; §3.1 Theorem 3.1 and **Theorem 3.2 in full** (statement and proof outline); §3.2 **Theorem 3.3 and its proof paragraph**; §3.3 Theorem 3.4, **Theorem 3.5 and its proof**, Lemma 3.2. Appendices A, B, C **not read**. The PDF is the author's own copy at ceremade.dauphine.fr. |
| J. Fejoz, *Averaging the planar three-body problem in the neighborhood of double inner collisions*, JDE 175 (2001) 175-187 | **read**: abstract; Theorem 3.1; **Theorem 4.1 verbatim** and its four-step proof outline, and the last paragraph naming reference [5] (the 2002 paper) as the complete proof. |
| L. Zhao, *Quasi-periodic almost-collision orbits in the spatial three-body problem*, CPAM 68 (2015) / arXiv:1308.2484v1 | **read**: abstract; §1.1, §1.2; §2.1, §2.2; §3.2; **§4.2 (the region `P*` and the mass hypothesis)**; §6.1 Theorem 6.1, Cor 6.1; §6.2; §7 conclusion and Lemma 7.4. Appendix B and the detailed proof of Proposition 4.1 **not read**. |
| Note 179, `three_bodies/notes/179-b-axis-trace.md`, sections 1 to 5 | **read in full** (269 lines). Its own three audits are `r2-g6-r-note179-sec1-2`, `-sec3-4`, `-sec5`, all proved-conditional. |
| Sutherland 18.783 thm 8.3, 18.786 cor 22.2, 18.785 thm 28.9 (inside note 179) | statements read, **proofs unread**. Still quoted only. |

No float run is used. Every number in the program is exact algebra.

## 3. The statements, firm

### 3.1 Zhao (spatial), Theorem 1.1

> In the spatial three-body problem, there exists a set of positive measure of quasi-periodic
> almost-collision orbits **on each negative energy surface**. It follows that the set of such orbits
> has positive measure in the phase space.

Firm reading. §4.2 opens "the masses `m0, m1, m2` are **(arbitrarily) fixed**", so the theorem is per
fixed mass directly, for every mass triple. The region is `P* ⊂ T^7 x R^7`, with fixed eccentricity and
semi-axis bounds and

    alpha = a1/a2 < alpha^ := min{ (1-e2^)/80, (1-e2^)/(2 sigma0), (1-e2^)/(2 sigma1) }.

Since `sigma0 + sigma1 = 1` and each `sigma_i < 1`, the first entry is the least for every mass (program:
`the_alpha_cap_is_the_eighty_branch_for_every_mass`), so `alpha < alpha^` is exactly `80 alpha < 1-e2^`.
Inside the proof of Lemma A.2 the ratio `|Q1|/|Q2| <= 4 alpha/(1-e2^)` holds in `P*`, hence
`|Q1| < |Q2|/20`; the third body sits at `|Q2 +- sigma Q1|` with `0 < sigma < 1`, so those two gaps are
`>= (1-sigma)|Q2| > 19/20 |Q2| > 0` (program: `the_hierarchical_ratio_keeps_the_far_gaps_open`). Thus
only the inner gap can shrink. The useful content for S2: for every fixed mass triple and every `E < 0`,
a positive-measure set of starts whose orbit is bounded, collisionless, and has `liminf gmin = 0`.

### 3.2 Fejoz (planar), punctured tori

> **JDE 175 (2001), Theorem 4.1** (verbatim). In the planar three-body problem, **for any given set of
> masses**, there exists a transversally Cantor set of positive Liouville measure which consists of
> diophantine quasiperiodic punctured tori, such that along its trajectories the two inner bodies get
> arbitrarily close to one another an infinite number of times.

> **JDE 183 (2002), Theorem 3.5.** If `k` is large enough and `eps > 0` small enough, there is a
> transversally Cantor set **in the extended asynchronous region `EA^k_eps`**, which has positive
> Liouville measure and consists of diophantine quasiperiodic punctured tori of `F`, such that along its
> trajectories the two inner bodies get arbitrarily close to one another an infinite number of times
> without ever colliding.

The 2002 paper is the "forthcoming paper [5]" that 2001 promises as the proof of Theorem 4.1 (2001, last
paragraph). "For any given set of masses" is the per-fixed-mass form. Note the tension the task is about:
Theorem 3.5's **statement** puts the Cantor set in `EA^k_eps ⊂ P x M`, while its **per-fixed-mass content**
is what 2001 Theorem 4.1 asserts. Its proof reads "Using the semi major axes, the angular momentum and
the masses of the bodies to adjust the frequency vector and the energy, it is possible to get a positive
measure of such perturbed tori on each regularized energy manifold" — i.e. the tori are on each energy
manifold, and the parameters used are `(a1, a2, c)` (and, at the reader's option, the masses). So A3's
planar per-fixed-mass claim rests on the **stated** Theorem 4.1, not on the measure-theoretic content of
Theorem 3.5's statement alone; that reconciliation is join **J1**.

### 3.3 Fejoz (planar), persistent tori: Theorems 3.2 and 3.3

> **Theorem 3.2.** Let `Nh, Rh, Ph` be `C^inf` Hamiltonians on `T^p x B^{p+2q}_delta` depending smoothly
> on a parameter `h in B^t_eps`, `t = p + q`, with `Nh` integrable and quasiperiodic on `T^p_0`, the
> frequency map `h -> (a0(h), b0(h))` a **local diffeomorphism** whose image contains a `t`-ball, the
> perturbation `||Ph||_k <= Cst eps^{1+n}`. Then there is `eps > 0` and a `C^k` map `h -> (a1(h),
> b1(h))` `C^k`-close to `(a0, b0)` such that **whenever `(a1(h), b1(h))` is Diophantine**, `F_h = Nh +
> Rh + Ph` has an invariant isotropic `p`-torus.

> **Theorem 3.3.** There are integers `k >= 1`, `n >= 1` and `eps > 0` such that **inside the perturbing
> region `Pi^{k+n(tau+4)}_eps`**: a positive measure of normally elliptic quasiperiodic isotropic tori of
> `F^n_pi` (inner or outer ellipses almost circular), **and** a positive measure of quasiperiodic
> Lagrangian tori of `F^n_pi`, **survive** in the dynamics of the planar three-body problem.

Theorem 3.3's proof: "The first part of the theorem is a straightforward consequence of proposition 2.1,
lemma 3.1 and theorem 3.2 with `p = 2` and `q = 1` and with `F_h = F∘φ_n, Nh = F^n_int, Rh = F^n_res,
Ph = F∘φ_n − F^n_pi` at any non degenerate secular-invariant 2-torus of parameters `h = (a1, a2, c)`."
And: "it is easy to check that, except for a set of parameters of finite measure, the frequency map is a
local diffeomorphism when the frequency vector ... is seen ... as a function of the semi major axes `aj`
and of the angular momentum `c`. **Rather than adjusting the semi major axes, it would be possible to
adjust the masses of the bodies.**" The perturbing region `Pi^k_eps` is defined by one inequality
combining a phase factor (`a1/a2`, `Delta`) and a mass factor `mu1 sqrt(M2)/M1`; with `e2` bounded below
1, Fejoz gives the sufficient condition `(mu1 + m2) M2 / M1^2 * (a1/a2) < eps`.

## 4. The measure-space question, decided

The question is: what measure space does Theorem 3.3 assert positive measure in, and does it give
positive measure at each **fixed** mass? The answer is: the statement is in `P x M`; the **engine** is
per fixed mass. Three facts from the read text settle it.

1. **The engine is uniform in `h`.** Theorem 3.2 quantifies over a parameter `h` and concludes a torus
   **whenever** the shifted frequency `(a1(h), b1(h))` is Diophantine. The Diophantine vectors are full
   measure, so the `h` with a torus form a positive-measure set. This is the uniformity the sibling leaf
   `b4-x-integration-return-tail-sources` names as (*S-fixed*).
2. **`h` is a phase coordinate at fixed masses.** Theorem 3.3 applies Theorem 3.2 with `h = (a1, a2, c)`
   — two semi-major axes and the angular momentum — the masses entering `F` only as fixed coefficients.
   The frequencies are `nu_j = sqrt(M_j)/a_j^{3/2}`, so `nu_j^2 = M_j/a_j^3` is strictly decreasing in its
   own axis: the `(a1, a2)`-block of the frequency Jacobian is diagonal with nonzero entries (program:
   `the_frequency_map_is_monotone_in_the_axes`), and Fejoz asserts the full map is a local diffeomorphism
   off a finite-measure set of parameters. So the positive-measure set of `h` is a positive-measure set
   of **phase points at fixed mass**.
3. **The mass fibre is nonempty at every mass.** With `e2` bounded below 1, taking `a1/a2` small meets the
   perturbing inequality for **any** positive masses (program:
   `the_lunar_inequality_is_satisfiable_at_every_fixed_mass`). So "per fixed mass" has content at every
   mass, not just a.e.

Putting these together: at every fixed mass there is a positive-measure set of surviving tori, hence (for
A4) a positive-measure set of starts whose orbit is bounded, collision-free and keeps a floor. Since the
mass is arbitrary, **"for some rational masses" follows, and in fact "for every rational mass triple"**.
Zhao gives the same spatially and directly (§4.2, masses arbitrarily fixed).

**The quantifier, in exact finite form (program, Part C).** On a finite `X x Y` (`X` phase, `Y` mass),
a surviving set `E` with `|E| > 0` need not have a nonempty fibre: `E = {(0,0)}` in `2 x 2` has
`|E| = 1 > 0` and an empty fibre at `y = 1`. That is the true half of the task's claim. Uniformity in the
parameter is the other direction: if `E = X x Z` then `|E_y| = |X|` for `y in Z`. Theorem 3.2's form is
the second, not the first.

## 5. What follows, and the one thing that does not

* **Follows (per fixed masses).** For every rational mass triple: (spatial, Zhao) a positive-measure set
  of bounded, collisionless starts with `liminf gmin = 0`; (planar, Fejoz) a positive-measure Cantor set
  of punctured tori with the same inner-approach property, and (2002 Thm 3.3) a positive-measure set of
  persistent Lagrangian tori. So A4's requirement "for some rational masses, a positive-measure set of
  levels" is met by the source as read. Programme: `zhao_theorem_1_1_per_fixed_masses`,
  `fejoz_2001_theorem_4_1_per_fixed_masses`, `the_per_fixed_mass_reading_follows_from_theorem_3_2`.
* **Does not follow (the real residual).** Positive measure is not a rational **start**. The surviving
  set is a Cantor-like union of tori; the rationals are countable and can miss it. Both A3 and A4 name
  this (`c5-s2tail-A3` statement R; A4's A4-rational). It is open; programme
  `a_rational_start_on_a_torus_is_still_open`.
* **Also open.** Whether the S2 tail of the end state is in the hierarchical regime (`S|E|` large) — A3
  section 4 leaves this undecided; the explicit `d0, S0`, level and mass of A4d; the explicit N1 points
  on bounded collision-free orbits (A3 §4, outside `P*`).

## 6. Reconciliation with the sibling leaf

`b4-x-integration-return-tail-sources` is the integration leaf for r90. It reaches the same conclusion as
this one, by the same mechanism, and it states the mechanism more carefully: Theorem 3.3's **statement**
is in `P x M` and is insufficient alone; the fixed-mass reading needs Theorem 3.2's **uniformity in `h`**
(its (*S-fixed*)). This leaf confirms that reading and supplies the exact source text: the statement
(§3.3), the proof's `h = (a1, a2, c)`, the "rather than adjusting the semi major axes" sentence, and the
per-fixed-mass engine. The two leaves agree; neither overrides the other. The earlier version of this leaf
said the sources do not place the measure in `P x M`; that is corrected in section 1: the statement does,
and the proof repairs it.

## 7. Note 179, sections 1 to 5

Read in full here. It has no link to Fejoz or Zhao: it is the node R arithmetic (the trace of the elliptic
curve `v^2 = u(u-1)(u-xi^2)` at degree-one primes, with equal inner masses), while Fejoz/Zhao are node S2
KAM sources. The residual `r90` bundles them; both are reported.

| Section | Content | Status here |
| --- | --- | --- |
| 1 | `S(xi)` and `S'(xi)` cannot both be fixed at all large degree-one primes. Hasse + Chebotarev on `l`-torsion. | correct as stated, given the three quoted Sutherland theorems, whose proofs are unread. Audited by `r2-g6-r-note179-sec1-2`. |
| 2 | The constant point is radial (`d0 = 0`); equal inner masses, the isotropic case at zero. | correct given notes 128 §4-5 (read). Same leaf. |
| 3 | The constant point forces `m S(xi) = 3K xi^2`; excludes `xi = 0, +/-1`. | re-derived in `r2-g6-r-note179-sec3-4`; no division by `m1 - m2`. |
| 4 | Separation of the powers; the arc is excluded. | re-derived there; the six-germ determinant `2^18 3^7 5^3 7 . 19 . 29` is nonzero mod every `p > 29`. |
| 5 | The descent and the transfer to note 178. | `proved-conditional` in `r2-g6-r-note179-sec5`, on FL-eq, SP, G131 and note 123 (unread). |

The unproved inputs of note 179, carried as named steps: the three Sutherland theorems (proofs unread);
the join that the reduction holds at **every** degree-one prime, not only infinitely many (not stated in
note 124); and, for the transfer, FL-eq, SP, G131 and note 123. Section 5 does not control the next close
encounter, by its own last sentence.

## 8. How this changes the A3 and A4 leaves

* A3 and A4's source inputs move from "read in excerpts/abstracts" to **read**, so nothing in them rests
  on a paper only quoted. A3's Zhao input and A4's Fejoz 2002 input are now per-fixed-mass; A3's planar
  Fejoz input is the **stated** Theorem 4.1, per-fixed-mass by its own wording (join J1).
* `CORE-c5-s2tail.md` refutation 8 and A4's adversarial check should be **split**: the "measure in
  `P x M`" half is right (and the theorem's statement alone is insufficient), the "so 'for some rational
  masses' does not follow" half is **struck** (Theorem 3.2's uniformity supplies the fixed-mass reading).
* The A3/A4 status does **not** change: both remain `proved-conditional` (KAM proofs not rechecked) with
  the rational-start question open.

## 9. Joins made by reading, and named sorries

Joins that no program checks:

* **J1.** Fejoz 2001 Thm 4.1 = Fejoz 2002 Thm 3.5; "for any given set of masses" is the per-fixed-mass
  form of the planar positive measure, and 2001 names 2002 as its proof. Thm 3.5's statement is in
  `EA ⊂ P x M`, so this join is what carries the per-fixed-mass reading.
* **J2.** Fejoz 2002 Thm 3.3 applies Thm 3.2 with `h = (a1, a2, c)`; the masses are fixed coefficients.
  The abstract's "phase and parameter space" names the domain of the perturbing region.
* **J3.** Zhao §4.2 fixes the masses; Thm 1.1 is per-fixed-mass.
* **J4.** The persistence step (Fejoz Thm 3.1/3.2; Zhao Thm 6.1) and Lemma 7.4 are quoted, not
  re-derived.
* **J5.** Planar-to-S2 and spatial-to-S2 reductions, the far-gap step, and the boundedness of a torus
  are taken from A3/A4 and the `r2-g3-s2` leaves; not re-shown here.

Named sorries (unshown steps), each a `sorry` in the program: `fejoz_theorem_3_2_uniformity_in_the_parameter`,
`zhao_theorem_1_1_per_fixed_masses`, `fejoz_2001_theorem_4_1_per_fixed_masses`,
`fejoz_2002_theorem_3_3_statement_lives_in_P_times_M`, `a_rational_start_on_a_torus_is_still_open`,
`note_179_residual`.

## 10. Verdict

* **Sources discharged.** Fejoz 2001 Thm 4.1, Fejoz 2002 Thm 3.2/3.3/3.5, Zhao Thm 1.1 are read and
  stated firmly. Zhao and Fejoz 2001 are per fixed mass by their own wording; Fejoz 2002 Thm 3.3 is per
  fixed mass **through Theorem 3.2's uniformity in `h`**, and the mass fibre is nonempty at every mass.
  So they are available for every rational mass triple.
* **Record corrected, precisely.** The task's claim is half right: the statement of Thm 3.3 is in
  `P x M`, and the bare statement is insufficient. The conclusion "for some rational masses does not
  follow" is wrong: Theorem 3.2's uniformity repairs it. The genuine residual is a rational **start** on
  a torus, not rational masses.
* **Not closed.** The KAM theorems' proofs are read but not rechecked; a rational start on a torus is
  open; the cited Sutherland theorems in note 179 are unread. Strict closure not reached.

## 11. Checks

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-x-integration-source-fejoz-zhao.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-source-fejoz-zhao.chem.py
```

Recorded exactly: `uv run chemlean <file>` -> "not finished (14 theorems; resting 8 on sorry, 7 on
assumptions)"; no error lines. `--sorries` lists the six named theorems above (the other two resting on
sorry are `the_per_fixed_mass_reading_follows_from_theorem_3_2` and `the_leaf`, which use them). No float
literals; all arithmetic exact. Every theorem checked true (the non-sorry theorems plus the arithmetic
conjuncts of the sorry theorems). ruff was not run as a gate: full checks belong to the final judge, and
existing leaves also fail ruff. Wrote only the two assigned files; did not edit old leaves, chemlean, the
main checkout or other worktrees; did not commit.
