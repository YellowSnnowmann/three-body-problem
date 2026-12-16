# Leaf B leaves (all nodes except H)

Index of the leaf lemmas for the open `sorry` `what_is_left_is_open`
in `three_bodies/general_theorem.totum.py`. The tree is in `LEAF_B.md`.
Subtree H (polar band, notes 183 and 184) is owned elsewhere and is
not here.

Each leaf is one `.md` (the hand proof) and, for most, one `.totum.py`.
Every link below is the `.md`; the program has the same stem.

## Status words

* **proved**: the stated claim, or a corrected form that the file says
  it proves, is shown. Hand joins are listed in the file. Textbook
  facts held as a named `sorry` are listed in the file too.
* **conditional**: proved from a named hypothesis or `sorry` that is
  not shown. The review verdict is added when it was `gap`.
* **refuted**: the claim as stated is false. The file proves a
  corrected claim, and says what.
* **reduced**: the claim is cut down to named open pieces.
* **stuck**: none is labelled so. The reduced leaves with an open core
  are ranked at the end.

No float run is used as proof in any leaf. Grid and float checks are
marked as evidence in the files. Sources named in the files are
mostly marked as not read. Nothing rests on an unread source, except
where a `sorry` says so.

## A. Exact input and decidable membership

| Leaf | Status | Note |
| --- | --- | --- |
| [a1-sqrt-independence](a1-sqrt-independence.md) | proved by hand | Full hand proof. The program holds it as the one `sorry` `sqrt_independence`. |
| [a2-radical-sign-sound](a2-radical-sign-sound.md) | conditional | Stop test is sound with no hypothesis. Termination rests on a1. Docstring fix in `b_radical_sign.py` is a proposed patch, not applied. |
| [a3-multiquad-reduction](a3-multiquad-reduction.md) | conditional | On a1 and a2. The 8 monomials span but are a basis only at rank 3. |
| [a4-sign-tower](a4-sign-tower.md) | conditional | Induction over towers is a hand join (`sorry`). No bit-size bound. |
| [a5-kepler-state-table](a5-kepler-state-table.md) | conditional, review gap | Eccentric `eps >= 0` case is hand only. Not shown that it lists everything S, R, M, P read. Critical speed v* is a `sorry`. |
| [a6-parametric-family-qe](a6-parametric-family-qe.md) | conditional | Tarski-Seidenberg is a named `sorry`, unread. |
| [a7-section-propagation](a7-section-propagation.md) | reduced | Reading (a) is not provable. Reading (b) is conditional on validated-enclosure convergence. Boundary starts undecided. |

## S1. Exterior launch

| Leaf | Status | Note |
| --- | --- | --- |
| [s1-far-gaps-and-pair-identity](s1-far-gaps-and-pair-identity.md) | refuted, then proved | Part (a) proved. Part (b) with `d <= 2a` is false. Corrected form proved (`d <= a`). Notes 87 and 89 use only the true direction. |
| [s1-tidal-force-and-potential-bounds-general](s1-tidal-force-and-potential-bounds-general.md) | proved | Explicit constants. The Taylor step is one named `sorry`. |
| [s1-spin-and-energy-drift-whole-excursion](s1-spin-and-energy-drift-whole-excursion.md) | conditional, review gap | Outer integrals and energy drift proved. Spin part needs the note 87 averaging remainder (H3) and Corollary C, two `sorry`s. |
| [s1-averaging-remainder-many-revolutions](s1-averaging-remainder-many-revolutions.md) | conditional | Error `C S^-5/2` for any number of revolutions, under (K),(R),(V),(I). Hyperbolic escape not covered. |
| [s1-escape-and-return-endpoint-hypotheses](s1-escape-and-return-endpoint-hypotheses.md) | conditional | Hand-over proved from the drift lemma DR, which is a `sorry`. Exponent 5/2 not derived (3/2 sketched). |
| [s1-compact-launch-set-interval-validation](s1-compact-launch-set-interval-validation.md) | conditional (statement replaced) | Interval cover not needed. An exact launch test certifies one excursion. The grazing band fails the test and is open. |

## S2. Compact segment, hand-over, switches

| Leaf | Status | Note |
| --- | --- | --- |
| [s2-jacobi-change-map](s2-jacobi-change-map.md) | proved | Program has no `sorry`. Euclidean norm at most the golden ratio. |
| [s2-hysteresis-dwell-time](s2-hysteresis-dwell-time.md) | proved | Needs the exact hysteresis rule (new pair is a global minimum). Part (iii) is claimed for changes at t > 0. |
| [s2-transversal-exit-section](s2-transversal-exit-section.md) | conditional, review gap | Claim A as first written was false (label jumps). Needs a new hypothesis H-jump. A single good S per family fails. |
| [s2-validated-segment-floor](s2-validated-segment-floor.md) | conditional | Cartesian form covers 3D. Gronwall and interval Newton are `sorry`s. No cost bound. |
| [s2-exit-margin-lipschitz](s2-exit-margin-lipschitz.md) | conditional | Explicit Lipschitz constants for one launch. `A(x)` is undefined in the repo. One calculus `sorry`. |
| [s2-compact-spin-bootstrap](s2-compact-spin-bootstrap.md) | conditional | Corrected threshold. Finite time only, short (a fraction d/S1 of a dynamical time). Two `sorry`s. |
| [s2-switch-gate-all-levels](s2-switch-gate-all-levels.md) | conditional | Exact table: 12 of 195 levels gated, 183 not. Carry beyond the band is a `sorry`. |
| [s2-switch-certificate-carry](s2-switch-certificate-carry.md) | conditional | Gate excludes ij to ik changes on gated levels. Claim (i)-(iii) as stated is ill-posed. Additive loss can diverge. |

## M0, M1, M2

| Leaf | Status | Note |
| --- | --- | --- |
| [m0-confinement-bound](m0-confinement-bound.md) | proved | Diameter below S1 + 2P/(-E). Independence of S1 from later history is not checked. |
| [m0-pair-floor-from-spin](m0-pair-floor-from-spin.md) | conditional | Strict form fails at eps = 0 (fixed). Needs eps <= 0 on the interval, not derived. |
| [m0-dichotomy-last-trip](m0-dichotomy-last-trip.md) | conditional | Three-way split by hand. `the_trip_facts` is a `sorry`. It sorts orbits but does not certify the case. |
| [m0-recurrence-excludes-nothing](m0-recurrence-excludes-nothing.md) | conditional | Negative result. A confined and a non-confined nearby rational start is not shown. |
| [m2-turn-margin-formula](m2-turn-margin-formula.md) | conditional | Sandwich (not an iff). Two `sorry`s: Jacobi split and tide bound. |
| [m2-gate-exact-decision](m2-gate-exact-decision.md) | conditional | Same table as s2-switch-gate-all-levels. Rests on note 107 mechanics (`sorry`). Order frozen on no start. |
| [m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md) | reduced | Diameter bound is false in Case II (explicit escaping start). Case II is M1 for a fixed pair, minus escapes. |
| [m2-infinite-switches-time](m2-infinite-switches-time.md) | conditional | Time bound per switch. Density needs the extra hypothesis DENS. Three `sorry`s. |
| [m1o-quadrupole-secular-classification](m1o-quadrupole-secular-classification.md) | conditional | Theta is a first integral, so "monotone" is replaced by circulation. Several joins by reading. |
| [m1o-equal-mass-octupole-vanishing](m1o-equal-mass-octupole-vanishing.md) | conditional | Lemma as stated is false (hexadecapole term survives). Corrected expansion, three `sorry`s. |
| [m1o-reentry-same-pair-gap-floor](m1o-reentry-same-pair-gap-floor.md) | refuted | Loss `C S^-2` is false. Sharp loss is `S^-3/2`. Next-launch map is a `sorry`. |
| [m1o-no-summable-shortcut](m1o-no-summable-shortcut.md) | conditional | Impossibility of closing M1 from the notes 105-109 error classes alone. Relative to an abstract class. |
| [m1o-equal-mass-circular-launch](m1o-equal-mass-circular-launch.md) | conditional, review gap | The key order count (J4) is an unaudited hand sketch. Six `sorry`s. |

## R

| Leaf | Status | Note |
| --- | --- | --- |
| [r1-parabolic-asymptotics](r1-parabolic-asymptotics.md) | proved | Time law, limit binary, `R^-3/2` rate. No `sorry`. Hand joins J1 to J4. |
| [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) | conditional | Checks notes 132, 178, 182 by reading. Spatial equal-mass case rests on note 179, unaudited. |
| [r3-grid-approximation](r3-grid-approximation.md) | conditional | Grid part proved. The use needs (CH), which may fail. |
| [r6-forced-eccentricity](r6-forced-eccentricity.md) | conditional | Order `R^-5/2` and coefficient, three `sorry`s. Spatial case argued, not shown. |
| [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) | conditional | Nullness cannot exclude rational starts. Existence and stable-manifold facts are cited, unread. |

## P

| Leaf | Status | Note |
| --- | --- | --- |
| [p1-zero-speed-iff-gap-zero](p1-zero-speed-iff-gap-zero.md) | conditional | Part (a) proved. Part (b) corrected to (b'), needs hypothesis A. Rests on notes 15 and 16. |
| [p1-certified-prefix](p1-certified-prefix.md) | conditional, review gap | Soundness only. Completeness is a sketch. Four `sorry`s. |
| [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) | conditional | `Delta = 0` is a C^1 hypersurface. Analyticity and the global reading are open. Rests on note 16. |
| [p3-limit-binary-exists](p3-limit-binary-exists.md) | conditional | One `sorry` stands for the hand proof. The `R^-3` claim is unsupported. |
| [p3-strict-limit-clearance](p3-strict-limit-clearance.md) | conditional | Tail arithmetic only. H_conv, H_R and H_prefix are unproved. |

## O

| Leaf | Status | Note |
| --- | --- | --- |
| [o1-rational-peak-obstruction](o1-rational-peak-obstruction.md) | proved | Trichotomy needs Ret(S1). Equivalence of peaks and limsup. |
| [o2-visit-peak-time-lower-bound](o2-visit-peak-time-lower-bound.md) | proved | Takes note 41's R'' bounds as hypothesis. |
| [o3-sitnikov-prototype-model](o3-sitnikov-prototype-model.md) | conditional, review gap | Main theorem quoted from unread sources (`sorry`). |
| [o4-derivative-or-sign-test-checkable](o4-derivative-or-sign-test-checkable.md) | conditional | Certificate shown. Needs explicit constants in note 39 (Lam). Toy data only. |
| [o6-peaks-diverge-along-cycle](o6-peaks-diverge-along-cycle.md) | conditional | `3/4 <= beta M <= 1` rests on two `sorry`s. Gap floor taken from notes 142, 143. |

## F3 (zero energy)

| Leaf | Status | Note |
| --- | --- | --- |
| [f3-lagrange-test-gap](f3-lagrange-test-gap.md) | conditional | Exact. `all_part` fails on the Lagrange homothetic orbit for all masses (ratio at most 3/8). Hand joins J1 to J4. |
| [f3-allpart-fails-at-any-central-config](f3-allpart-fails-at-any-central-config.md) | conditional | Fails for every central configuration (factor 1/2). Near-CP continuity is a hand step. |
| [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md) | conditional | Holds if `a` is a central configuration. The Euler case is a `sorry`. |
| [f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md) | proved | Mod-3 descent kept as a named `sorry`. Hasse claim in the task was false (q = 6). Euler rational E = 0 starts exist. |
| [f3-cp-structure](f3-cp-structure.md) | conditional | Size law and shape proved. The structure of the completely parabolic set rests on cited theorems H1, H3, H4, unread. |
| [f3-never-near-without-negative-pair-energy](f3-never-near-without-negative-pair-energy.md) | conditional | Final inequality has no sign gate. A spin floor for `q > 0` is open. |
| [f3-pair-tail-integrals](f3-pair-tail-integrals.md) | conditional | Energy tail bound closed form. Spin tail diverges for `u > 0`. Added hypothesis H3. |
| [f3-verdict-semantics-cp](f3-verdict-semantics-cp.md) | conditional | The conditional report is true. Clearance at E = 0 is the named `sorry` `f3_clearance_of_parabolic_orbits`. |
| [f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md) | reduced | Kepler step proved. Needs U1 and U2. |

## T

| Leaf | Status | Note |
| --- | --- | --- |
| [t1-sign-and-equality-verifier](t1-sign-and-equality-verifier.md) | conditional | Part A (sign of E) decidable. Part B (equality with v*) is ill-posed, not decidable by this method. |
| [t1-hypothesis-ledger](t1-hypothesis-ledger.md) | reduced | The task's S(V) is not enough (V_BAD refutes it). 40 rows, 15 open under the promise reading, 20 under the total reading. |
| [t1-invariant-set-induction](t1-invariant-set-induction.md) | conditional | Induction proved after four corrections. Leaves must supply invariance and a least trip time. |
| [t2-dovetail-semidecision](t2-dovetail-semidecision.md) | conditional | Needs soundness (H_S) and disjointness (H_X). Runtime depends on more than witness length. |
| [t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md) | reduced | Checking half proved. If two quoted facts hold and L5' fails, no finite witness of the covered kinds exists for kind P. |
| [t3-necessary-semidecidability](t3-necessary-semidecidability.md) | conditional | Decision exists iff B, P, O are each r.e. Upper bounds only. |

## Nodes closed

None. A node closes only if every leaf under it is verified with no
open condition. For each node:

* A, S1, S2, R, M0, M1, M2, P1, P2, P3, O1, O2, O3: each has at
  least one conditional, reduced or refuted leaf, or a missing leaf.
* T1, T2, T3: T1 has a ledger with open rows. T2 and T3 have
  conditional or reduced leaves.
* F3: `f3_clearance_of_parabolic_orbits` is open, and the Euler
  clearance (`a_is_a_central_configuration`) is a `sorry`.

Sub-claims that are proved: a1 (hand), s2-jacobi-change-map,
s1-tidal bounds, m0-confinement-bound, o1, o2, r1, and the exact
tables of s2-switch-gate-all-levels. None of them closes a node.

## Remaining open leaves, most important first

1. **Drift lemma DR and uniform common margin** (S1, M1). Pointwise
   drift of the pair over an excursion, uniform in the turn radius,
   with a true exponent. This feeds s1-escape, s1-spin (H3 and
   Corollary C), and the margin for every trip.
2. **M1 structural closure.** `m1o-no-summable-shortcut` shows that
   error control cannot close it. It needs an invariant, a Lyapunov
   function or a monotone quantity. The same-pair re-entry is
   refuted at `S^-2` and sharp at `S^-3/2`. The circular equal-mass
   launch (J4) is unaudited.
3. **S2 compact tail and switches.** The infinite compact tail. A
   quantitative transversality bound for a family of launches. Carry
   across a switch for the 183 ungated levels, and the loss
   summability. `m1_fixed_pair_diameter` for Case II.
4. **Next-launch admission (L) and one margin for all trips (K)**
   from the t1 ledger. These cover most open rows.
5. **P2 equality.** No exact test is possible by bracketing.
   `GL` (is any later preimage of `Delta = 0` non-empty) and the
   structural proof of speed tending to zero.
6. **R at later crossings.** Condition (CH) in r3 may fail. Spatial
   equal-mass case needs note 179 audited. The circular limit (r6)
   needs its three `sorry`s.
7. **F3 clearance for E = 0.** `f3_clearance_of_parabolic_orbits`,
   Euler central-configuration hypothesis, the spin floor for `q > 0`
   (S-a, S-b), and U1, U2 near Euler.
8. **O side.** A finite rule that forces unbounded peaks on a rational
   start (W). Sitnikov hypotheses in the full problem. The scalar
   `Lam` constants of note 39.
9. **T3.** Existence of a certificate for every input, and the possible
   non-existence of finite witnesses for kind P (t2 L5').
10. **Textbook `sorry`s, lowest risk.** Tarski-Seidenberg, validated
    enclosure convergence, Taylor remainders, the mod-3 descent,
    Bernstein's inequality.

## Not done here

Full tests, ruff, and `--sorries` on `general_theorem.totum.py` were
deferred. `LEAF_B.md` was not edited.
