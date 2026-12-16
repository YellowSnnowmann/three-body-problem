# Leaf B leaves, round 2

Round 2 works the ten gaps that round 1 left (see [README](README.md))
and the 21 lemmas that round 1 set aside. It adds 120 leaf lemmas.
The tree is in `LEAF_B.md`. Subtree H is not here.

Each leaf is one `.md` (the hand proof) and one `.totum.py`. Every
link below is the `.md`. The program has the same stem.

## Result in one table

| Status | Count |
| --- | --- |
| proved | 4 |
| proved-conditional | 51 |
| refuted | 12 |
| reduced | 53 |
| Total | 120 |

Review verdicts, where a review ran: 17 sound, 49 sound with fixes,
1 gap. The 53 reduced leaves had no review verdict. Twelve leaves got
an Opus retry. The retry of
`r2-g10-textbook-taylor-remainder-force` was cancelled, so its status
is the Sonnet result.

**No node is closed.** The rule is strict. A node closes only if
every leaf under it is checked and sound, has no `sorry`, and has no
step joined only by reading. Not one of the 120 leaves meets it:

* The four proved leaves still carry joins by reading or named
  textbook `sorry`s. See "The four proved leaves" below.
* Every other leaf is conditional, reduced or refuted.
* The round-1 leaves they sit beside are still conditional or reduced.

No float run is used as proof in any leaf. Float and grid checks are
marked as evidence in the files. Sources are named in the files.
Most are marked as not read. Nothing rests on an unread source,
except where a `sorry` says so.

## Status words

Same as the [README](README.md), with one change. A status of
"proved" here means the file shows its claim, or the corrected claim
the file states, by hand and by program. It does not mean no join by
reading. Those joins are listed in each file.

## The four proved leaves

| Leaf | What stays unshown |
| --- | --- |
| [r2-g6-r-circular-sorryB-parabolic-outer-orbit](r2-g6-r-circular-sorryB-parabolic-outer-orbit.md) | No `sorry`. Hand joins N2, N3 and all of r1's joins J1, J2, J4 are inherited. |
| [r2-g10-textbook-interval-newton-crossing](r2-g10-textbook-interval-newton-crossing.md) | Mean value and intermediate value theorems are two named `sorry`s. Rounding is a hand join. |
| [r2-g10-textbook-tarski-seidenberg-fragment](r2-g10-textbook-tarski-seidenberg-fragment.md) | Only the a6 toy formula is proved. General Tarski-Seidenberg stays a named `sorry`. |
| [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md) | Two textbook `sorry`s (connected half line, Jacobi split of the energy). Hand joins J-A, J-D, J-F. |

## g1-drift. Drift lemma DR and uniform margin

Round 1 left DR as a `sorry` in the S1 leaves. Round 2 proves it by
hand for one excursion. All eight leaves are conditional. All eight
reviews are sound or sound with fixes.

| Leaf | Status | Note |
| --- | --- | --- |
| [r2-g1-drift-averaging-remainder-h3](r2-g1-drift-averaging-remainder-h3.md) | proved-conditional | H3 shown for one excursion, any launch speed, bound, parabolic or hyperbolic. Error `C S^-5/2`. |
| [r2-g1-drift-pointwise-from-integrals](r2-g1-drift-pointwise-from-integrals.md) | proved-conditional | DR pointwise on all of the interval, no averaging. Rests on three inputs from the spin leaf (named `sorry`s). |
| [r2-g1-drift-true-exponent-sharp](r2-g1-drift-true-exponent-sharp.md) | proved-conditional | Exponent 3/2 is sharp for a radial launch. Rests on Theorem B of the spin leaf, so on H3. |
| [r2-g1-drift-hyperbolic-and-no-return](r2-g1-drift-hyperbolic-and-no-return.md) | proved-conditional | Clock integrals `I_4 <= K S^-5/2`, `I_3 <= K S^-3/2`, uniform in speed, spin and outer energy. Covers hyperbolic and zero-energy legs. |
| [r2-g1-drift-h-and-outer-bound-uniform](r2-g1-drift-h-and-outer-bound-uniform.md) | proved-conditional | `|h| <= h_max` at every launch, from conservation of L. Max over the three far bodies. |
| [r2-g1-drift-bootstrap-nohit](r2-g1-drift-bootstrap-nohit.md) | proved-conditional | Explicit `S*`, independent of turn radius, of `R'(t0)` and of the outer energy sign. First-failure bootstrap. |
| [r2-g1-drift-uniform-S-star](r2-g1-drift-uniform-S-star.md) | proved-conditional | One trip: loss at most `j*/4`, so re-entry margin at least `3j*/4`. Needs DR with exponent 3/2. |
| [r2-g1-drift-scaling-general-range](r2-g1-drift-scaling-general-range.md) | proved-conditional | Kepler scaling is exact for any inner semi-axis in a range. Spin constant `7950` replaces the leaf's `10^5`. |

**Node closed: no.** DR is now shown for a single excursion, but the
chain still ends in named `sorry`s and hand joins. It is one trip.
Nothing here gives a margin that survives infinitely many trips.
That is the hard core "drift and margin uniformity".

## g2-m1. Structural argument for M1

Five leaves are refuted. This gap has the most refutations.

| Leaf | Status | Note |
| --- | --- | --- |
| [r2-g2-m1-planar-slow-reduction](r2-g2-m1-planar-slow-reduction.md) | refuted | Section is 4-dimensional, not a 2D annulus. The hypothesis `u >= u_min` is empty. The return map runs through the compact phase. Corrected excursion-map reduction proved up to named joins. |
| [r2-g2-m1-energy-adiabatic-defect](r2-g2-m1-energy-adiabatic-defect.md) | refuted | Sign was wrong: `I - g`, not `I + <W2>`, is nearly conserved. Corrected Theorem 1: `|Ibar(E) - Ibar(L)| <= C S^-9/2` on one leg. |
| [r2-g2-m1-leg-is-secular-flow](r2-g2-m1-leg-is-secular-flow.md) | refuted | Three reasons: no full-state C^1, planar level sets unbounded (polar plane), error is `S^-5/2` for unequal masses. First-order content proved. |
| [r2-g2-m1-moser-trapping-planar](r2-g2-m1-moser-trapping-planar.md) | refuted | Exact counterexample: kick-then-shear maps, each `O(S^-3)` from a twist, drift out in about `S^3` steps. Moser or Herman cannot give a time-uniform trap. |
| [r2-g2-m1-circular-launch-j4-order-audit](r2-g2-m1-circular-launch-j4-order-audit.md) | refuted | J4 (rule B) is false: first poles at 26, 29, 32 for p = 7, not 34, 37, 40. Range (iii) open. |
| [r2-g2-m1-circular-launch-j5-j6-joins](r2-g2-m1-circular-launch-j5-j6-joins.md) | proved-conditional | J5 and J6 by hand, on three reading joins R1 to R3. Note 125 not read. |
| [r2-g2-m1-secular-level-set-floor](r2-g2-m1-secular-level-set-floor.md) | proved-conditional | Floor on secular level sets. `Theta = 0` is the polar plane, not the planar case. Two `sorry`s (J1, J4). |
| [r2-g2-m1-twist-nondegeneracy](r2-g2-m1-twist-nondegeneracy.md) | proved-conditional | Spatial twist at fixed h proved, no exceptional set. The planar half was ill-posed and is replaced, resting on another leaf. |
| [r2-g2-m1-assembly-with-s2-interface](r2-g2-m1-assembly-with-s2-interface.md) | reduced | A1 to A5 do not imply the claim. Corrected assembly stated. Lemma NS by hand. Five `sorry`s. |
| [r2-g2-m1-reversibility-sign-cancellation](r2-g2-m1-reversibility-sign-cancellation.md) | reduced | Part (a) ill-typed, part (b) false. A cancellation exists in a model, from angular momentum, not reversibility. |
| [r2-g2-m1-spatial-obstruction](r2-g2-m1-spatial-obstruction.md) | reduced | Planar KAM trapping does not carry to space. The slow space is 4D. |

**Node closed: no.** M1 has no invariant, no Lyapunov function and
no monotone quantity. Three of the routes to one (frozen-axis flow,
planar normal form with KAM, adiabatic invariant over a leg) are
refuted or reduced. This is the hard core "a structural argument for
M1".

## g3-s2. Compact segment, switches, tail

| Leaf | Status | Note |
| --- | --- | --- |
| [r2-g3-s2-finite-segment-switch-budget](r2-g3-s2-finite-segment-switch-budget.md) | proved-conditional | `N <= 1 + 2V tau/((h-1)d)`. Margin survives if `tau < tau*` and `e > c`. The uniform per-switch loss `c` is a named `sorry`. |
| [r2-g3-s2-finite-cover-good-S](r2-g3-s2-finite-cover-good-S.md) | proved-conditional | On a fixed window the bad `S` set of one orbit is finite (critical values), not just countable. |
| [r2-g3-s2-inertia-section](r2-g3-s2-inertia-section.md) | proved-conditional | Parts (a) to (c) shown. Part (d) holds for the two-sided comparison only. One side claim corrected. |
| [r2-g3-s2-box-transversality-certificate](r2-g3-s2-box-transversality-certificate.md) | proved-conditional | Seven corrections. Cell test gives an analytic upward crossing with explicit Lipschitz constants. One `sorry` (Picard, Gronwall). |
| [r2-g3-s2-switch-state-margin-decision](r2-g3-s2-switch-state-margin-decision.md) | proved-conditional | On all 183 ungated levels an exact state has `u_Q < 0`. So no margin that is a function of the switch state exists. Exact certificates for all 183. |
| [r2-g3-s2-caseII-restated-trichotomy](r2-g3-s2-caseII-restated-trichotomy.md) | reduced | Open core `Q_II`: is kind O empty in Case II? Theorem T: B or O, and a common margin holds iff B. |
| [r2-g3-s2-margin-as-state-function](r2-g3-s2-margin-as-state-function.md) | reduced | The margin is an exact state function `u = U - T`, so no loss to estimate. The iff is empty or half true. |
| [r2-g3-s2-caseII-trip-energy-exchange](r2-g3-s2-caseII-trip-energy-exchange.md) | reduced | The identity is trivial (E is conserved). The twist-map candidate is refuted as stated. |
| [r2-g3-s2-tail-floor-invariant](r2-g3-s2-tail-floor-invariant.md) | reduced | Open core: a spin floor for the closest pair for all time. |

**Node closed: no.** The infinite compact tail has no floor. The
switch loss is shown to be a state function, which kills a summable
loss argument for 183 levels.

## g4-ledger. Hypothesis ledger (K rows, L rows)

| Leaf | Status | Note |
| --- | --- | --- |
| [r2-g4-ledger-K1-per-trip-margin-loss-true-flow](r2-g4-ledger-K1-per-trip-margin-loss-true-flow.md) | refuted | Loss is `C S^-3` (energy) and `C S^-3/2` (eccentricity), set by `S`, not by the apocentre. No per-trip lower bound `c R^-p`: a collinear apocentre state has zero net drift. The headline was overstated in three places and the review fixed it. |
| [r2-g4-ledger-K3-margin-from-diameter-bound](r2-g4-ledger-K3-margin-from-diameter-bound.md) | proved-conditional | Both directions. The pair floor is not an input. The energy gap is the margin. |
| [r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member](r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.md) | proved-conditional | Turn sandwich `0.484 B/R <= u <= (345/343) B/R`. No true far apocentre sequence has `u_n <= 0`. Three textbook `sorry`s and J-val. Opus retry. |
| [r2-g4-ledger-L1-validated-return-enclosure](r2-g4-ledger-L1-validated-return-enclosure.md) | proved-conditional | Ill-posed as given. Soundness and termination proved. Completeness is a named `sorry`. |
| [r2-g4-ledger-L2-launch-admission-from-enclosure](r2-g4-ledger-L2-launch-admission-from-enclosure.md) | proved-conditional | True but weak. Real case is an enclosure at a nearby time, using transversality. |
| [r2-g4-ledger-L3-p1-launch-finite-chain](r2-g4-ledger-L3-p1-launch-finite-chain.md) | proved-conditional | P1 launch reduces to a finite chain of L1 and L2 steps. L1 and L2 are hypotheses. Soundness only. |
| [r2-g4-ledger-L4-reentry-pair-identity-handoff](r2-g4-ledger-L4-reentry-pair-identity-handoff.md) | reduced | The next launch is after the compact phase, so the pair at that launch is the named `sorry` `next_launch_pair_is_the_s2_conclusion`. Opus retry. |
| [r2-g4-ledger-K2-sign-coupling-monotone-trip-map](r2-g4-ledger-K2-sign-coupling-monotone-trip-map.md) | reduced | A uniform margin from sign coupling is ill-posed and vacuous. A weaker lemma proved. |
| [r2-g4-ledger-K4-finite-pair-changes-or-summable-loss](r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md) | reduced | No computable bound on pair changes from E, NOHIT and masses. The figure-eight orbit changes its pair 6 times per period. |
| [r2-g4-ledger-K5-invariant-set-closure-decidable](r2-g4-ledger-K5-invariant-set-closure-decidable.md) | reduced | A finite certificate cannot pass for an orbit that returns for ever. |

**Node closed: no.** The L rows are now soundness statements with
named hypotheses. The K rows show the margin loss does not decay in
`n`, so a sum over trips diverges.

## g5-p2. Exact equality at the escape threshold

| Leaf | Status | Note |
| --- | --- | --- |
| [r2-g5-p2-no-open-certificate-for-equality](r2-g5-p2-no-open-certificate-for-equality.md) | proved-conditional | `Sigma` has empty interior in the section. So no open certificate can show equality. On H16 and Theorem A of the stable-manifold leaf. |
| [r2-g5-p2-open-searches-halt-off-sigma](r2-g5-p2-open-searches-halt-off-sigma.md) | proved-conditional | Searches for TURN and FAST halt for every start off `Sigma`. Three named `sorry`s. |
| [r2-g5-p2-equality-as-exact-energy-integral](r2-g5-p2-equality-as-exact-energy-integral.md) | proved-conditional | Corrected form. `F -> 0` only on `Delta = 0`. Explicit tail `32 sqrt2 K a^2 R^-3`. Needs the clause "orbit stays in `R >= S`". |
| [r2-g5-p2-ivt-criterion-for-later-preimages](r2-g5-p2-ivt-criterion-for-later-preimages.md) | reduced | GL is false at a graze. Graze walls are not a real obstruction (Prop. G_k). Opus retry. |
| [r2-g5-p2-no-extra-integral-for-structural-equality](r2-g5-p2-no-extra-integral-for-structural-equality.md) | reduced | In the planar problem at `E < 0` every proper symmetry slice has `Sigma` empty. |
| [r2-g5-p2-first-return-defect-all-orders](r2-g5-p2-first-return-defect-all-orders.md) | reduced | Ill-posed. Exact identity for the defect, conditional on J-E. No support for a claim about `S`. |
| [r2-g5-p2-return-both-signs-witness](r2-g5-p2-return-both-signs-witness.md) | reduced | No witness path produced. Opposite-sign enclosures would give a preimage with no equality test. |
| [r2-g5-p2-effective-dichotomy-at-fixed-S](r2-g5-p2-effective-dichotomy-at-fixed-S.md) | reduced | Explicit family (masses 1, 3, 2). Part (a) by hand. The task's speed range was in K = 1 units. |
| [r2-g5-p2-rational-points-on-sigma](r2-g5-p2-rational-points-on-sigma.md) | reduced | Neither existence nor non-existence of a rational point of `Sigma`. Regularity and bracketing cannot decide it. |

**Node closed: no.** The result is negative for method: equality
cannot be certified by an open test. Whether a rational start has
exact equality is open. Hard core "exact equality in P2".

## g6-r. Last outward leg and the grid route

| Leaf | Status | Note |
| --- | --- | --- |
| [r2-g6-r-spin-slack-one-sided-leg](r2-g6-r-spin-slack-one-sided-leg.md) | proved-conditional | No compactness argument. Direct effective bound replaces note 132 section 1 on a one-sided leg. On r1 joins J1, J2. |
| [r2-g6-r-circular-sorryB-parabolic-outer-orbit](r2-g6-r-circular-sorryB-parabolic-outer-orbit.md) | proved | Sorry B of r6, in a stronger form. See the proved table. |
| [r2-g6-r-circular-sorryA-averaging-remainder](r2-g6-r-circular-sorryA-averaging-remainder.md) | proved-conditional | Sorry A in the plane, corrected. `theta = theta_inf + O(R^-1/2)` says nothing about `theta'`. |
| [r2-g6-r-circular-sorryC-equal-mass-all-orders](r2-g6-r-circular-sorryC-equal-mass-all-orders.md) | reduced | Sharp constant proved. Sorry C cut to two named `sorry`s, N1 and N2. |
| [r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md) | reduced | The circular limit is below note 182's floor but inside note 130's ceiling. Neither side decided. |
| [r2-g6-r-note179-sec1-2-two-residues](r2-g6-r-note179-sec1-2-two-residues.md) | proved-conditional | Sections 1 and 2 hold with two repairs to section 1. One join in section 2 no note proves. |
| [r2-g6-r-note179-sec3-4-constant-point-powers](r2-g6-r-note179-sec3-4-constant-point-powers.md) | proved-conditional | Sections 3 and 4 hold for equal inner masses, plane and space. Five unproved inputs. |
| [r2-g6-r-note179-sec5-descent-and-transfer-to-178](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md) | proved-conditional | Transfer from note 179's first-leg test to note 178 at every integer crossing. Three hypotheses. |
| [r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md) | refuted | Slope of `C(H)` is at least 2: `C > 2H+5` (plane), `> 2H+6` (space). (CH) of r3 fails for any `C` the notes 125, 131, 132 chain can give. No affine upper bound is extractable. |
| [r2-g6-r-ch-alpha-below-one-or-refute](r2-g6-r-ch-alpha-below-one-or-refute.md) | refuted | The r3 grid route cannot close R. For `C < H`, (H132) is equivalent to node R itself, so it is circular. Opus retry. |
| [r2-g6-r-ch-use-of-degree-and-height-tradeoff](r2-g6-r-ch-use-of-degree-and-height-tradeoff.md) | refuted | `X(R)` is not a power series in `R^-1/2`. It is a fast phase on a limit orbit. An expansion route has slope at most 1, below what is needed. Claim (W) stays open. |

**Node closed: no.** The grid route (r3, r4) is dead. R at later
crossings now rests on the note 178 to 182 route, with note 179
checked in parts.

## g7-f3. Zero energy

| Leaf | Status | Note |
| --- | --- | --- |
| [r2-g7-f3-euler-cc-existence](r2-g7-f3-euler-cc-existence.md) | proved-conditional | Moulton's quintic derived, not quoted. A configuration is central exactly when `Q = 0`. |
| [r2-g7-f3-euler-cc-equation-exact](r2-g7-f3-euler-cc-equation-exact.md) | proved-conditional | Every algebraic step by program, `ok (14 theorems)`. Joins by reading remain. |
| [r2-g7-f3-rational-euler-homothetic-starts](r2-g7-f3-rational-euler-homothetic-starts.md) | proved-conditional | A rational expanding `E = 0` Euler start exists iff the quintic has a rational positive root, for some middle body. Two ODE `sorry`s. |
| [r2-g7-f3-U1-hessian-index-euler](r2-g7-f3-U1-hessian-index-euler.md) | proved-conditional | Morse index 1 at a collinear central configuration. |
| [r2-g7-f3-U1-stable-set-nowhere-dense](r2-g7-f3-U1-stable-set-nowhere-dense.md) | proved-conditional | Reduced flow derived from scratch. U1 true as stated. |
| [r2-g7-f3-gate-holds-at-E0-escape](r2-g7-f3-gate-holds-at-E0-escape.md) | proved-conditional | (a) true and stronger than asked. "Spin floor not needed" is only half true. Corrected. |
| [r2-g7-f3-U2-small-spin-tidal-transfer](r2-g7-f3-U2-small-spin-tidal-transfer.md) | proved-conditional | Pair reaches `R <= d` within an explicit window. Five conditions on L1. |
| [r2-g7-f3-U2-unstable-branch-near-binary](r2-g7-f3-U2-unstable-branch-near-binary.md) | proved-conditional | "For any such y" is false for large `V`. Corrected statement proved. |
| [r2-g7-f3-pair-pericentre-knife-edge](r2-g7-f3-pair-pericentre-knife-edge.md) | reduced | Parts (a), (b) proved. (c) replaced by a no-open-certificate theorem. "Undecidable" not shown. |
| [r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md) | reduced | Eight steps rest on `sorry`. Core open. |

**Node closed: no.** The Euler branch is now much firmer. The F3
clearance `f3_clearance_of_parabolic_orbits` is not in this round and
stays open. Non-homothetic rational central configurations are open.

## g8-o. Peaks and returns

| Leaf | Status | Note |
| --- | --- | --- |
| [r2-g8-o-validated-flow](r2-g8-o-validated-flow.md) | proved-conditional | Seven changes of form, none weakens it. Any analytic field. Five quoted textbook facts. |
| [r2-g8-o-lam-boxes](r2-g8-o-lam-boxes.md) | proved-conditional | LAMBOX sound under H-C. Its input leaf was not in the tree when it ran. |
| [r2-g8-o-n39-explicit-const](r2-g8-o-n39-explicit-const.md) | proved-conditional | A computable `C` exists. Eight named `sorry`s. The size (`2^171`) shows computability, not use. |
| [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) | proved-conditional | Soundness of rule R, with certificates for (N1) to (N5). Conditional on the checker. |
| [r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md) | proved-conditional | Answer (b): `N` has measure zero, so empty interior, under FIN, MEAS, INJ. A rational start in `N` is not excluded. |
| [r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md) | proved-conditional | Review verdict **gap**. Section 7: the justification that HN2 is satisfiable is wrong. Five named `sorry`s. |
| [r2-g8-o-sitnikov-statement](r2-g8-o-sitnikov-statement.md) | reduced | Two primary sources read as text (Alekseev 1969, Sitnikov). Opus retry. |
| [r2-g8-o-parabolic-manifolds-3body](r2-g8-o-parabolic-manifolds-3body.md) | reduced | `N` is a 3-manifold of periodic orbits, not fixed points. Theorem M on H16. |
| [r2-g8-o-transversality-m3pos](r2-g8-o-transversality-m3pos.md) | reduced | One open existence statement and one finite check. Melnikov route ill-posed at fixed positive masses. |
| [r2-g8-o-autonomous-shift](r2-g8-o-autonomous-shift.md) | reduced | A return map is injective and the one-sided shift is not, so no conjugacy. Right form is a semiconjugacy. |

**Node closed: no.** O has a sound finite rule, but no rational
start is shown to lie in `N`, and the full-problem Sitnikov
hypotheses are not shown.

## g9-t3. Coverage and certificates

| Leaf | Status | Note |
| --- | --- | --- |
| [r2-g9-t3-coverage-reduction](r2-g9-t3-coverage-reduction.md) | proved-conditional | Coverage reduces to the trichotomy hypothesis J3 plus textbook recursion theory. Two `sorry`s. |
| [r2-g9-t3-flow-computable](r2-g9-t3-flow-computable.md) | proved-conditional | One program returns the size within `2^-n`. J1 of t3 discharged on six named `sorry`s. |
| [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md) | proved | B, O, P partition by limsup and liminf of the size. No use of Chazy. See the proved table. |
| [r2-g9-t3-escape-two-quantifier](r2-g9-t3-escape-two-quantifier.md) | proved-conditional | Equivalence both ways, modulo textbook joins. |
| [r2-g9-t3-effective-thresholds](r2-g9-t3-effective-thresholds.md) | reduced | Thresholds must be effective on the soundness side only. Corrects round 2's own marking. Opus retry. |
| [r2-g9-t3-parabolic-sigma1-via-limit-binary](r2-g9-t3-parabolic-sigma1-via-limit-binary.md) | reduced | `{R >= b, R' >= 0}` is not forward invariant (false). The trap is `C*_b`. |
| [r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md) | reduced | Corrects `LEAF_B.md`: a zero-measure exceptional set can hold every rational point only if it is not open. |
| [r2-g9-t3-hardness-or-collapse](r2-g9-t3-hardness-or-collapse.md) | reduced | Neither hardness nor collapse proved. A decision method makes B, P, O each decidable relative to X. |
| [r2-g9-t3-oscillatory-sigma1](r2-g9-t3-oscillatory-sigma1.md) | reduced | Under a format hypothesis FH, three statements open. |
| [r2-g9-t3-bounded-certificate-boundary](r2-g9-t3-bounded-certificate-boundary.md) | reduced | Ill-posed in two places. The interior is relative to an invariant variety. |
| [r2-g9-t3-parabolic-witness-L5prime](r2-g9-t3-parabolic-witness-L5prime.md) | reduced | L5' neither proved nor refuted. No witness shown to exist for every rational in P. |

**Node closed: no.** T3 is reduced to existence statements. Coverage
and existence of certificates are not shown.

## g10-textbook. Textbook `sorry`s

| Leaf | Status | Note |
| --- | --- | --- |
| [r2-g10-textbook-floor-half](r2-g10-textbook-floor-half.md) | proved-conditional | Rounding `|y - p| <= 1/2`. No `sorry`. Joins by reading. |
| [r2-g10-textbook-legendre-bernstein-gradient](r2-g10-textbook-legendre-bernstein-gradient.md) | proved-conditional | `|d/dg P_l(cos g)| <= l`, by the Laplace integral. |
| [r2-g10-textbook-sqrt-independence-induction](r2-g10-textbook-sqrt-independence-induction.md) | proved-conditional | a1's induction checked line by line. No error. |
| [r2-g10-textbook-interval-newton-crossing](r2-g10-textbook-interval-newton-crossing.md) | proved | Corrected: `N(X)` need not map into `X`, only `N(X) cap X` contracts. See the proved table. |
| [r2-g10-textbook-tarski-seidenberg-fragment](r2-g10-textbook-tarski-seidenberg-fragment.md) | proved | a6 toy only. See the proved table. |
| [r2-g10-textbook-validated-enclosure-width](r2-g10-textbook-validated-enclosure-width.md) | refuted | The literal bound `w_N <= exp(LT)(delta + N eps + C h^p T)` is false. Exact counterexample. Corrected Theorem 4 proved. Opus retry. |
| [r2-g10-textbook-mod3-descent](r2-g10-textbook-mod3-descent.md) | reduced | Needs `c > 0` (zero is a solution). Reduction sharper than round 1. Opus retry. |
| [r2-g10-textbook-sign-tower-induction](r2-g10-textbook-sign-tower-induction.md) | reduced | Induction step checked against a4's own code. Only the outer induction frame stays. Opus retry. |
| [r2-g10-textbook-taylor-remainder-force](r2-g10-textbook-taylor-remainder-force.md) | reduced | Constants 2, 6, 24 are true and sharp. Opus retry cancelled, so this is the Sonnet result. |
| [r2-g10-textbook-weil-height-facts](r2-g10-textbook-weil-height-facts.md) | reduced | True as written. The rational case does not cover r3 (degree up to `16 d_F`). |

**Node closed: no.** Textbook items are lowest risk. Three are
shown (a1 induction, Bernstein, rounding). The rest hold a `sorry`.

## Lemmas set aside in round 1

Twenty-one leaves. Two are refuted, two are proved-conditional and
seventeen are reduced. None is closed.

| Leaf | Status | Note |
| --- | --- | --- |
| [t3-negative-energy-zero-measure-exceptional-set](t3-negative-energy-zero-measure-exceptional-set.md) | refuted | Measure zero is neither necessary nor sufficient for coverage. KAM exceptional sets are not countable unions of subvarieties. |
| [r4-exponent-comparison](r4-exponent-comparison.md) | refuted | For `C < H` the exclusion fails everywhere (rational grid). Equivalent to node R itself. `C > 2H+5`. |
| [p1-effective-section](p1-effective-section.md) | proved-conditional | Corrected statement with explicit `S0`. Seven named `sorry`s. |
| [p3-limit-periapse-equality](p3-limit-periapse-equality.md) | proved-conditional | Decomposition and sign rule when the leading coefficient is nonzero. Degenerate case open. |
| [o5-symmetric-self-return-edge](o5-symmetric-self-return-edge.md) | reduced | Reduces to condition (E*). Two candidate sources refuted. |
| [o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md) | reduced | Energy of a rational start is usually irrational. Cut to three open statements. |
| [o8-long-gap-and-tangent-histories](o8-long-gap-and-tangent-histories.md) | reduced | Part refuted. No `sorry`; two reading joins are `given`. |
| [s1-degenerate-torque-and-high-eccentricity](s1-degenerate-torque-and-high-eccentricity.md) | reduced | No finite order closes the grazing band. Right output is three-valued: clear, hit, undecided. |
| [s2-compact-tail-omega-limit](s2-compact-tail-omega-limit.md) | reduced | Part (b) refuted as written. Omega is nonempty, compact, invariant when `inf g > 0`. |
| [s2-tail-sufficient-invariant](s2-tail-sufficient-invariant.md) | reduced | Without a defined finite check, "there is a K" equals the floor itself. |
| [m0-tail-spin-floor](m0-tail-spin-floor.md) | reduced | An invariant `J` with gaps `>= d` is equivalent to NOHIT(d). |
| [m1o-outside-band-lyapunov](m1o-outside-band-lyapunov.md) | reduced | The eta clause is false. The `K*` clause is M1 itself. |
| [m1o-trip-net-signed-invariant](m1o-trip-net-signed-invariant.md) | reduced | In a circular model at first order. Osculating `sqrt(a)` is not invariant. |
| [m1o-trip-map-normal-form](m1o-trip-map-normal-form.md) | reduced | Ill-posed and the exponent was wrong. Far-leg normal form `N_k` open in general. |
| [m2-band-transfer](m2-band-transfer.md) | reduced | Exact counterexample state. Orbit-level it is as strong as node B. |
| [p2-no-algebraic-certificate](p2-no-algebraic-certificate.md) | reduced | N1: no enclosure rule can certify `Delta = 0`. Needs H16. |
| [p2-rational-start-diophantine](p2-rational-start-diophantine.md) | reduced | `Delta = 0` forces only `|F| <= C/S^2`. "F != 0 for every rational start" is false. |
| [p3-limit-binary-rational-condition](p3-limit-binary-rational-condition.md) | reduced | The route "algebraic data contradicts note 132" is invalid. Equality neither excluded nor shown. |
| [r5-circular-limit](r5-circular-limit.md) | reduced | Four named `sorry`s, one of them new mathematics. |
| [t3-rational-halting-reduction](t3-rational-halting-reduction.md) | reduced | Three consequences by hand. Six `sorry`s. Notes 23 to 26 not read. |
| [t3-bounded-class-coverage-obstruction](t3-bounded-class-coverage-obstruction.md) | reduced | Needs the promise set X. Halting is the wrong target. |

## Every refutation and what it corrected

Twelve leaves are refuted. Each was reviewed: ten sound, two sound
with fixes at the headline (K1 and the planar slow reduction).

1. **r2-g2-m1-planar-slow-reduction.** The return section is
   4-dimensional, not a 2D annulus. `u >= u_min` is empty for large
   `S`. Twist and KAM apply to excursion half-maps only.
2. **r2-g2-m1-energy-adiabatic-defect.** Sign error. The near
   invariant is `I - g`, not `I + <W2>`. First-order drift is
   `g_E - g_L`.
3. **r2-g2-m1-leg-is-secular-flow.** Frozen-axis planar flow is the
   polar slice. Error is `S^-5/2` for unequal masses, `S^-3` only for
   equal masses.
4. **r2-g2-m1-moser-trapping-planar.** A family of exact symplectic
   near-twist maps drifts out in about `S^3` steps. No common
   conserved quantity to any order.
5. **r2-g2-m1-circular-launch-j4-order-audit.** J4 is false. First
   poles at 26, 29, 32, not 34, 37, 40.
6. **r2-g4-ledger-K1-per-trip-margin-loss-true-flow.** Loss is set by
   `S`, not `R_n`. No per-trip lower bound exists.
7. **r2-g6-r-ch-exponent-chain.** `C(H) > 2H+5`, so (CH) never holds.
8. **r2-g6-r-ch-alpha-below-one-or-refute.** The grid route to R is
   circular.
9. **r2-g6-r-ch-use-of-degree-and-height-tradeoff.** Expansion in
   `R^-1/2` is false. Slope at most 1.
10. **r2-g10-textbook-validated-enclosure-width.** The literal width
    bound fails (flow `(x cosh t + r sinh t, y)` box counterexample).
11. **t3-negative-energy-zero-measure-exceptional-set** (round 1
    set aside). Measure zero is irrelevant to coverage.
12. **r4-exponent-comparison** (round 1 set aside). Same grid
    argument as 7 and 8, from the other side.

## What changed for round-1 leaves

* **m1o-equal-mass-circular-launch.** J4, the key order count, is
  false (refutation 5). J5 and J6 are now shown on reading joins.
  The leaf stays conditional, with a worse picture than before.
* **m1o-no-summable-shortcut.** Its join "taken per trip" fails
  (K1): note 109 bounds oscillation in a window, not net change over
  a trip. The theorem survives, since dropping the lower bound only
  enlarges its class. The Moser leaf gives an exact divergent
  member. K6 argues a real orbit ties `u_n` to `R_n`, which the
  abstract class does not.
* **m1o-reentry-same-pair-gap-floor.** Its loss `S^-3/2` is now the
  set value in K1 and the drift leaves. The energy bookkeeping
  needs the corrected `Ibar` (refutation 2).
* **m1o-quadrupole-secular-classification, m1o-equal-mass-octupole-vanishing.**
  The frozen-axis flow is not usable as a model of a leg
  (refutation 3).
* **r3-grid-approximation.** Hypothesis (CH) fails for the whole
  chain of notes 125, 131, 132. The grid route is closed as a route
  to R (refutations 7, 8, 12).
* **r6-forced-eccentricity.** Sorry B is proved; sorry A is proved
  in the plane in a corrected form; sorry C is cut to two `sorry`s.
* **s1 leaves (tidal, spin, averaging, escape).** H3 is proved for
  one excursion. DR is proved pointwise. The spin leaf's Theorem B
  now rests on shown results. The 5/2 exponent is derived, and 3/2
  is the sharp drift exponent.
* **s1-tidal-force-and-potential-bounds-general.** The Taylor
  `sorry` is stated sharply (constants 2, 6, 24), not yet shown.
* **s2-switch-gate-all-levels, s2-switch-certificate-carry.** No
  state-function margin exists at a switch on the 183 ungated levels.
* **s2-transversal-exit-section, s2-validated-segment-floor.** A box
  transversality certificate exists. The Gronwall and interval
  Newton steps are corrected (the contraction is of `N(X) cap X`).
* **m2-turn-margin-formula.** The join `R >= 2h^2/GM` is replaced by
  Theorem S (K6).
* **p2-equality-is-stable-manifold, p1-effective-section.** No open
  test certifies equality. The effective section is corrected.
* **f3-exact-homothetic-clearance, f3-no-rational-lagrange-cp.**
  Euler existence is proved. The mod-3 descent is cut further.
* **o-leaves, a-leaves.** a1's induction is checked. a4's step is
  checked against its own code. A computable `Lam` constant exists
  (`2^171`).
* **t-leaves.** `LEAF_B.md` says zero-measure exceptional sets can
  hold every rational point. That is false for open pieces and true
  only for non-open sets (r2-g9-t3-rational-points-on-thin-sets).

## What remains, ranked

Items marked **HARD CORE** are the five open problems that the
leaves reduce to and do not move.

1. **HARD CORE. Drift and margin uniformity (S1, M1).** DR holds for
   one excursion. A margin that holds for every trip is not shown.
   K1 shows the loss per trip is `S^-3/2`, constant in `n`, and the
   sum diverges.
2. **HARD CORE. A structural argument for M1.** An invariant, a
   Lyapunov function or a monotone quantity. Error control cannot
   close it. The frozen-axis flow, the Moser trap and the adiabatic
   invariant are refuted. The circular equal-mass J4 is false.
3. **HARD CORE. Exact equality in P2.** No open test certifies
   `Delta = 0`. `Sigma` has empty interior. Rational points on
   `Sigma` are neither shown nor excluded. GL (later preimages) is
   reduced, not settled.
4. **HARD CORE. T3 coverage and existence of certificates.** Needs
   a certificate for every input. L5' (a parabolic witness for every
   rational in P), effective thresholds, the oscillatory case and
   hardness or collapse are open.
5. **HARD CORE. S2 compact tail.** A spin floor for the closest pair
   for all time. Case II (`Q_II`, is kind O empty). The 183 ungated
   levels have no state-function margin.
6. **R at later crossings.** The grid route is dead. Note 179
   sections 1 to 5 are checked in parts. Sorry C (two `sorry`s) and
   the sub-threshold circular limit are open. Claim (W).
7. **L rows of the ledger.** Next-launch admission and the pair
   identity after the compact phase (`next_launch_pair_is_the_s2_conclusion`).
   Completeness of the return enclosure.
8. **O side.** A rational start inside `N`. Sitnikov hypotheses in
   the full problem. The close-encounter passage (review gap, HN2).
   Autonomous shift as a semiconjugacy.
9. **F3 clearance at `E = 0`.** `f3_clearance_of_parabolic_orbits`.
   Non-homothetic rational central configurations. Spin floor for
   `q > 0`.
10. **Textbook `sorry`s, lowest risk.** Tarski-Seidenberg, Taylor
    remainder, mod-3 descent, MVT and IVT, validated enclosure
    convergence, Weil height facts, Picard and Gronwall.

## Not done here

Full tests, ruff, and `--sorries` on `general_theorem.totum.py` were
not run for this file. `LEAF_B.md` and the README were not edited.
