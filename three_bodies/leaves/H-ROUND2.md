# Round 2 of subtree H

This file records round 2 of the H leaves. It sits next to the
round 1 index in [H-README.md](H-README.md). The parent is node H of
[LEAF_B.md](../../LEAF_B.md). Each round 2 leaf has a `.md` proof and,
unless noted, a `.chem.py` program with the same stem. Links below
go to the `.md`.

## How to read this file

- Statuses are the leaf's own: **proved**, **proved-conditional** (named `sorry` or read joins), **reduced** (only cut into smaller open items), **refuted**, **gap**.
- A float run is a guess and not a proof. No leaf below uses one as proof. Where a leaf quotes one, it says "evidence".
- Each leaf was re-read by a second checker. The verdicts were "sound", "sound with fixes", or "gap". The fixes are in the files. The checker found no case of a weakened claim.
- **Strict closure** of a gap needs all of these: every leaf checked sound, no `sorry`, no hand join that is only read, no open reduction, and no unread source that something rests on.
- By that rule **no gap is closed in round 2**. Gap G6a comes nearest. Sections below say what blocks each one.
- I did not run `--sorries` on `general_theorem.chem.py`, the full tests, or ruff. No file that it uses was changed.

## Summary table

| Gap | Round 2 leaves | Strictly closed? | Main blocker |
|---|---|---|---|
| G1-H21 | 9 | no | Data D1 to D4, tube N0, reality of generators, `sorry` in the textbook parts |
| G2-H41chart | 9 | no | Five named `sorry` (S4a, NF_slow, NF_freq, KAPPA_o1, REM_C8) |
| G3-cylinder | 10 | no | Shear chart fails for small d as posed. Several joins only read |
| G4-Herman | 10 | no | Herman's theorem is one `sorry`. Constants were misapplied |
| G5-p4-terms | 10 | no | Physical `C` refuted. `C_new` carries the claim. Label covariance is a gap |
| G6a-note89 | 10 | no, nearest | Three calculus `sorry` in the clock lemma. Inner floor only reduced |
| G6b-apsidal | 10 | no | Tie sign undecided. Two refutations. Note 187 needs repair |
| G6c-H6 | 12 | no | Joins read from notes 183 to 185. Constants not extracted |

Counts include the leaves that appear in more than one gap.

## G1-H21: the equivariant normal form

Goal: a normal form up to order n for the energy, with displacement,
inverse, and C^m bounds, all uniform in the small parameter p.

| Leaf | Status | What is left |
|---|---|---|
| [data-exact-weights](r2-g1-h21-data-exact-weights.md) | proved-conditional | Four hand steps (tube geometry, Schwarz, Cauchy, real-p identification) are in one `sorry`. Ellipse bounds have no source. |
| [fixed-parameter-reduction](r2-g1-h21-fixed-parameter-reduction.md) | proved-conditional | The `sorry` is the scaled form of E with psi analytic in p0^2 (N1). |
| [circle-action-complex-tube](r2-g1-h21-circle-action-complex-tube.md) | proved-conditional | Four textbook `sorry` (ODE uniqueness, Weierstrass and Cauchy, uniform radius, symplectic flows). |
| [averaging-primitive-no-small-divisors](r2-g1-h21-averaging-primitive-no-small-divisors.md) | proved-conditional | Properties P1 to P6 of the circle action are joins. Arnold-Kozlov-Neishtadt not read. |
| [lie-step-cauchy-weights](r2-g1-h21-lie-step-cauchy-weights.md) | proved-conditional | Three `sorry` (flow existence, Lie series, J8 recursion for the constants). |
| [induction-and-p-analyticity](r2-g1-h21-induction-and-p-analyticity.md) | proved-conditional | Three `sorry`: shrinking-disc Cauchy, the division lemma, and data D1 to D4. |
| [assembly-displacement-inverse-cm](r2-g1-h21-assembly-displacement-inverse-cm.md) | proved-conditional | Three `sorry` (the inputs I1 to I5, flow theory, polydisc Cauchy). Reality of generators unshown. |
| [c9-remainder-vector-field-kappa5](r2-g1-h21-c9-remainder-vector-field-kappa5.md) | proved-conditional | Two `sorry` (calculus, joins J3 and J4). Join J8 on the clock theta. |
| [h22-r1-displacement-vs-statement](r2-g1-h22-r1-displacement-vs-statement.md) | proved-conditional | One `sorry` for the Lie-series and Cauchy remainders. |

### What round 2 found

- Scaling shows `Psi = p^6 psi(q,Y',p^2)` with `psi` holomorphic. The quadrupole is the leading term, so weight 6 is sharp. Only even weights 6+2k occur. For complex p the bounded object is the continuation at fixed scaled variables, not the physical Psi.
- The round 1 reduction "read off at each orbit" is **not** one canonical map. The glued map `Phi_{p(L)}` is not canonical. The defect is `+P'(L) dL ^ d(K o Phi)`. A toy gives `2 py px dpy^dpx`. The reduction is exact orbit by orbit, which is all the dynamics at fixed L needs.
- **Error in h21 section 4, item 4.** The loss per Lie step is `3 delta`, not `2 delta`. So `delta = sigma/(2n)` is wrong for `n >= 13`. It must be `sigma/(6n)`. The leaf `n >= 13` is not used by the lemma.
- The domain of `g_s` is `{eps<0, L != 0}`, not `{eps<0, q != 0}`. The tube must be the saturated one. `g_s` has a closed form (Lagrange f and g with the Kepler equation in difference form), so `g_{2 pi} = id` holds by algebra with no identity theorem.
- **h22 R1 is right in size and wrong in form.** `v` in `O(p^6 v^3)` is P/R (at most 2), not the chart variable of note 184. The in-plane displacement of b is `O(1)`, not `O(|b|)`: `f0 = (9/4) nu^2 T^-1 + ((3 nz^2 - 1)/2) T + (1/4) conj(nu)^2 T^3`, degree 3 in the mean longitude, never zero. So `b~ - b = Theta(p^6)` and `u~ - u = Theta(p^4)` for `u = b/p^2`. The original `u` has a ripple of size p. The averaged rate passage holds for `u~`, not for `u`.
- The `C^9` remainder field has `kappa = 5` for the slow rows, and `kappa = 6` for the lambda row (upper bound only, via join J8). `kappa` does not depend on n. The final bound in h21 section 7 may cost one more power, which is not shown.

### Is G1 closed?

No. Not one leaf is free of `sorry` or read joins. The honest
position: the induction and its constants are now written down and
checked scalarly, with two errors in round 1 found and fixed. What is
**not** shown:

- data D1 to D4 and the tube domain N0 over the real set;
- reality of the generators;
- the four textbook facts in the circle-action leaf;
- the Cauchy constants (J8).

### Round 1 leaves whose standing changed

- `h21-equivariant-normal-form`: item 4 (`delta = sigma/(2n)`) is wrong and is replaced by `sigma/(6n)`. The "p a Casimir" glue is replaced by the fixed-parameter reduction.
- `h22` rows one and two: the R1 bound is corrected as above. The rows are not the bottleneck.

### What remains in G1, ranked

1. Data D1 to D4 and N0 on a real tube, with the d-free relative
   constants (this also unlocks G2).
2. Reality of generators and the real tube for C^m.
3. The four textbook sorries of the circle action (ODE uniqueness,
   Weierstrass, uniform radius, symplectic flow).
4. J8: closed recursion for the constants `C_s`.
5. Fix the sign in the earlier circle-action lemma text.

## G2-H41chart: the chart and the return map

Goal: charts, secular coefficients, and remainder bounds that depend
on d in an explicit way, so H41 to H43 can use them.

| Leaf | Status | What is left |
|---|---|---|
| [scaled-secular-d-powers](r2-g2-scaled-secular-d-powers.md) | reduced | `sorry`: N185-3, N185-4, opposition section (E3). |
| [p0-ledger-h41-h43](r2-g2-p0-ledger-h41-h43.md) | reduced | Five `sorry`: S-cart, CL-fixed, TWIST-ERR, K-unif, P-free. |
| [corrected-interface-contract](r2-g2-corrected-interface-contract.md) | reduced | Five `sorry`: S4a, NF_slow, NF_freq, KAPPA_o1, REM_C8. |
| [normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md) | proved-conditional | Five `sorry`: N0, N1/N2, N3, Ch, H1. |
| [graph-transform-d-dependent-constants](r2-g2-graph-transform-d-dependent-constants.md) | proved-conditional | JD1 to JD6. Wording on `e(t)` is stale (see below). |
| [arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md) | proved-conditional | CH_strip, CH_rates, CH_p_analytic. |
| [one-frequency-averaging-explicit](r2-g2-one-frequency-averaging-explicit.md) | proved-conditional | Three analytic `sorry`. Source texts not read. |
| [family-constants-s6c](r2-g2-family-constants-s6c.md) | proved-conditional | Rests on the H21 induction and N0. |
| [joint-regime-d-equals-p-to-s](r2-g2-joint-regime-d-equals-p-to-s.md) | reduced | CH, AVG, MOD-est, CMP-k, CHART-centering, NF-ham. |

### What round 2 found

- The twist row of the return map has `B = 3/2`, with no dependence on k. The secular rows have `m = 0`. Reason: the eccentricity `A` is tied to the energy, and note 183's drift obeys an exact identity (Lemma A: first-order energy conservation, checked in chemlean). The first pass's growth `m = 3/2 + n` came from an osculating chart.
- The relative twist error is `O(p^4 + p^2 d)`, following note 185 (5). This is not yet agreed by all leaves: the p0 ledger reads it as either 0 or `p^4/d`, and the H64 leaf says it is "unresolved" (see G6c).
- New obstruction E3: h41's section at `theta = 0` puts the cut at apocentre near `phi = pi`. That gives a `p^5 d^-2` term and a loss of `d^-1/2` per `phi` derivative. The fix is a chart patch with note 185's `theta = pi` section.
- `e(t)` is the outer eccentricity with `e(t)^2 >= 5/12` on the band. The quantity of size d is `1 - e`. The stale graph-transform leaf reads `e(t) >= d`. So `a3 = 0`, `kappa` is mass-only, and no extra threshold `p <= c d^(1/3)` is needed. That leaf was not edited and its JD4 and section 5 are out of date.
- Better charts: `T = t/ell`, `ell = c p^12 d^(5/2)`, makes margins M2, M3 free of d (exponent 0 for the graph transform). A lambda clock (divide by `lambda'`) makes the field `lambda' = 1` and gives `b1 = 0` for the remainder, so `s_max` is unbounded conditionally. Without the module estimate, `s <= 6/5` is covered.
- **Correction:** (D) should read `C_N(d) p^N`, not `C_N d^-B_N p^N`. The Gronwall factor in the scaled chart is `exp(C d^-B')`, not a power. The lambda clock removes this.

### Is G2 closed?

No. All nine leaves are reduced or conditional. Five named `sorry`
remain in the contract leaf alone.

### Round 1 leaves whose standing changed

- `h41-chart-and-return` (A) to (D): (D) becomes `C_N(d) p^N`. The `d^(1/4)` in (B) is not the bottleneck, and in the ell chart it is the largest entry shown.
- `h41-graph-transform-gap`: the leaf's claim about the factor `1 + 300 e` and `2C/kappa` must read `4C/kappa`. `kappa` is d-free. The statement of `p0` is now explicit.
- `h42-area-density` and `h42-exact-reduced-return`: J4 and J2 need the missing constraints.
- `h43` hypothesis table: R1 to R3 get the d-dependence listed in the contract table.

### What remains in G2, ranked

1. S4a with data free of d (relative tube widths, G1 data D1 to D4).
2. NF_slow and NF_freq: C^9 bounds of the slow field and the
   frequency with the stated d-powers.
3. Settle whether the twist error is `O(p^4 + p^2 d)` or `O(p^4/d)`.
4. REM_C8, KAPPA_o1: C^8 remainder and the `o(1)` in the slow
   eigenvalue.
5. E3: the chart patch near apocentre.
6. CHART-centering and NF-ham, then the lambda-clock comparison.
7. Re-edit the stale graph-transform leaf.

## G3-cylinder: the graph map is a homeomorphism of the cylinder

Goal: show the return map on the invariant graph extends to a
homeomorphism of the cylinder that keeps the ends, so a barrier
circle forces the contradiction in h5.

| Leaf | Status | What is left |
|---|---|---|
| [annulus-embedding-extends](r2-g3-annulus-embedding-extends.md) | proved-conditional | Jordan and Schoenflies, invariance of domain, region connectivity. Quoted from memory. |
| [barrier-from-extension](r2-g3-barrier-from-extension.md) | proved-conditional | Two topology `sorry`. Needs the hypothesis S (step bound on the edge circles). |
| [graph-map-embeds-band](r2-g3-graph-map-embeds-band.md) | proved-conditional | Three `sorry` (homotopy invariance, lifting, first return). Joins T, R, S, Z5/Z6, J5. |
| [circle-location-and-graph-form](r2-g3-circle-location-and-graph-form.md) | proved-conditional | One `sorry` (intermediate value). Joins J1 to J5. |
| [shear-chart-c1-small](r2-g3-shear-chart-c1-small.md) | proved-conditional | Restricted range only. Refuted for all d (see below). |
| [first-return-smooth-injective](r2-g3-first-return-smooth-injective.md) | proved-conditional | R3, R4, R6 quoted. Two textbook `sorry`. |
| [averaging-map-symplectic-equivariant](r2-g3-averaging-map-symplectic-equivariant.md) | proved-conditional | Cartan, ODE facts, K2 (`D < e`), K5. |
| [exact-return-on-graph-loops](r2-g3-exact-return-on-graph-loops.md) | proved-conditional | Three `sorry`. h42 join list edit not applied. |
| [slice-not-parallel-to-L-along-segments](r2-g3-slice-not-parallel-to-L-along-segments.md) | proved-conditional | G1 to G5, J-chart, J-hess, J-boot. |
| [exactness-period-join](r2-g4-exactness-period-join.md) | proved-conditional | Shared with G4. See there. |

### What round 2 found

- The barrier needs only five facts: `G~ = G` on the two edge circles, a step bound S (one circuit moves `j` by at most `s`), continuity, bijectivity, and `G~(C) = C`. End preservation is not needed. The sharp condition is `s < 13/10`. The h5 value `1/8` fits.
- The real-valued lift of `Delta` is **not free data**. It exists only if the base map has degree 1 on B. The leaf takes that from note 184 section 4 for fixed d. For d down to `exp(-a/p^3)` it rests on the shear chart leaf, which does not hold as posed.
- **Refuted as posed:** for all `d >= exp(-a/p^3)` the shear chart does not follow from "shear plus `K p^J` in C^5". A model map `omega0 = W0 (7/(2j))^(3/2)`, `e2 = eps sin 2 pi lambda` satisfies every hypothesis and has `|phi|_{C^0} > 1/4`. The proof holds for `d >= p^s`, or if the hypothesis is made relative: `|e2| <= 1/(12 M)`. The chi clock does not help. `J0 = c+1` (C^0 and C^1) and `32 c + 1` (C^4).
- On graph loops, h42's old J3 is a **consequence** of the exact return theorem, not a separate join. The join list of h42 must grow. The area statement is for `|r| <= 3/2`, not 2.
- The first return is unique pointwise if sigma is read as the circle valued angle theta, with `theta' >= H/(4R^2)` of order `p^3`. With a real sigma the lemma is empty.

### Is G3 closed?

No. The shrinking band (`d` down to `exp(-a/p^3)`) is where the
cylinder argument still has a hole. The topology is conditional on
quoted theorems. Several joins (T, R, S, Z5/Z6, J5, J-chart) are
read only.

### Round 1 leaves whose standing changed

- `h5-graph-crossing-contradiction` step 4 ("end preservation") is replaced by the barrier-from-extension leaf. Z4 now depends on S.
- `h42-area-density` J3: replaced by the exact-return-on-graph-loops lemma, but the edit of that file is **not applied**.
- `h42-exact-reduced-return` J6: now stated as a numeric margin.

### What remains in G3, ranked

1. A d-uniform shear chart: either restrict to `d >= p^s` or prove the
   relative drift bound `|e2| <= 1/(12 M)`.
2. Join J2 and join T, R, S for the whole d range.
3. Apply the edit to the h42-area-density join list.
4. Re-read of the four topology theorems from an actual source.
5. K2 (`D < e` in one norm) and K5 for the averaging map.

## G4-Herman: the invariant curve theorem

Goal: apply Herman's theorem to the return map on the cylinder in a
way that is checked against what Herman actually states.

| Leaf | Status | What is left |
|---|---|---|
| [herman-statement-read](r2-g4-herman-statement-read.md) | reduced | `sorry S`: Herman's theorem, proof not read. |
| [herman-second-source](r2-g4-herman-second-source.md) | reduced | Open 0.2 to 0.6 percent gap with Herman's tables. |
| [embedding-injective](r2-g4-embedding-injective.md) (md only) | proved | Hand joins J1 to J3, standard. |
| [threshold-float-sanity](r2-g4-threshold-float-sanity.md) | reduced | One `sorry` J4. Float evidence only. |
| [c4-composition-bound](r2-g4-c4-composition-bound.md) | proved-conditional | Two `sorry` (composition and inverse bounds, hand inductions). |
| [moser-not-needed](r2-g4-moser-not-needed.md) | proved-conditional | One `sorry C` (calculus). |
| [stokes-intersection](r2-g4-stokes-intersection.md) | proved-conditional | Two `sorry` (annulus and Stokes, simple curve winding). |
| [annulus-topology](r2-g4-annulus-topology.md) | reduced | Eight `sorry` (JCT, ARC, COV, IFT, WS, C1M, ST, CL). |
| [density-one-sign](r2-g4-density-one-sign.md) | proved-conditional | D, S and annulus area. |
| [exactness-period-join](r2-g4-exactness-period-join.md) | proved-conditional | J1, J2, J5, (B), (C). |

### What round 2 found

- Herman's statement was read in the extracted text of arXiv 1507.02050 (sec 3.6). It assumes only the essential circle intersection property. No area form. Twist exactly 1. The C^0 norm of `phi` is not in the smallness hypothesis.
- **The constants are wrong for h43.** `c1 = 14`, `C2 = 0.097` is Herman's entry A.1, valid only for `phi` periodic in r. For a general `phi` the table gives `c1 = 5.8`, `C2 = 0.081`. The threshold at `Gamma = 1/4` becomes `29/80`, not `7/8`. The second-source leaf recomputed the chain of Herman Asterisque 144 VII.11.8 and 11.9 in exact arithmetic. It also found that the pair `c = 5.04`, `C2 = 0.153` in 11.3 does not follow from the printed formulas. A replacement `c = 5`, `C2 = 0.154` does. Without the intersection property the threshold is `5/16`. Four misprints in Herman's formula pages were found. The citation "Asterisque 103-104" in LMS is really Asterisque 144 (1986). **Herman's proof was read from page images in the second-source leaf, but the first leaf did not read it.** The two leaves disagree on what was read. Nothing should rest on the constants 14 and 0.097.
- Hand proofs now cover: the rotation lemma (`g(x) - x - rho` has a zero), the embedding constant `1/(12 sqrt 210)` (Euler's sum), and the fact that the invariant graph lies in `|r| <= 0.0182 Gamma`. A constant shift has no invariant graph (the intersection property cannot be dropped).
- A Moser normalisation is **not** needed and does not work. The Stokes route needs `omega = a dlambda^dr` with `a` of one sign. In the chart, `a = 2 pi p^5 (1+eta)/|W_t| > 0`. The coefficient of `dlambda^dr` is positive; `dr^dlambda` negative. The `p^5` factor is a positive constant and does not enter. The proof uses only hypothesis (b), exactness of the flux, and the sign of `a`.
- Flux: if `F*omega = omega`, the flux `c(F;C)` is independent of C. `c(F;C) = -2 pi |l| w(C)`, where w is the winding of the re-rotation angle. So (b) holds iff w = 0 iff the winding join of h42 holds. A toy `F = (lambda+gamma+r, r+eps)` has flux `eps` and no invariant circle, with the derivative-norm condition satisfied. So the intersection property is not implied by derivative smallness.
- Composition bound: `||g o Phi||_{C^k} <= C ||g||_{C^k}`, and `phi` has `C^4` norm `<= C p^(K-3)`. The `p^-3` is paid once. Needs `W` in C^5, `p <= 1`. Mixed derivatives: `d_lambda T` is `O(1)`, not `O(p^3)`.

### Is G4 closed?

No. Herman's theorem is a `sorry` in the leaf that states it, and the
constants in the leaf that applies it were found misapplied. The
topology is only reduced to quoted facts. The flux (b) join is open.

### Round 1 leaves whose standing changed

- `h43-herman-hypotheses-and-separation`: replace "statement read, not studied" by the checklist of the statement-read leaf. The threshold must read `29/80` (with the intersection property) or `5/16` (without). The graph then lies in `|r| < 0.0045`. h43 itself was **not edited**.
- h43 section 4 writes `W_t >= mu` and section 7 writes the density as a positive coefficient of `dr^dlambda`. Both signs differ from the density leaf. Neither file was edited.
- `h43-herman-normal-form`: the two `sorry` there (composition and inverse bounds) are now proved by hand in the C^4 leaf.

### What remains in G4, ranked

1. Herman's theorem itself (sorry S), or a second complete source.
2. Rewrite h43's constants with `c1 = 5.8`, `C2 = 0.081` (or the
   smaller pair) and recheck the margins against `p^K` sizes.
3. Flux zero (b) on the real band, which needs the slice bound and
   G3's joins.
4. The seven quoted topological statements.
5. The open gap of 0.2 to 0.6 percent in Herman's table.

## G5-p4-terms: the `p^4` coefficient of the torque

Goal: show `D0 C = p^4 [T + O(p)]` with `T = Lambda X Y1`, `Lambda > 0`.

| Leaf | Status | What is left |
|---|---|---|
| [multipole-parity-table](r2-g5-multipole-parity-table.md) | proved | Hand joins H1, H2. |
| [torque-weight-rule](r2-g5-torque-weight-rule.md) | proved-conditional | J1, J2, J3 read from note 183. J6 (nu normalisation). |
| [multipole-tail-bound](r2-g5-multipole-tail-bound.md) | proved-conditional | Two `sorry` (J1 and J2 together, J3 parity). |
| [label-covariance](r2-g5-label-covariance.md) | **gap** | Rows 3 and on of system (2) not checked. One `sorry`. |
| [lambda-positive-both-signs](r2-g5-lambda-positive-both-signs.md) | proved | Hypothetical in part (ii). |
| [w-sign-derivation](r2-g5-w-sign-derivation.md) | proved-conditional | J1 (Lie-Poisson secular flow), J2 (time scale). |
| [scale-factors-frozen](r2-g5-scale-factors-frozen.md) | proved-conditional | H1 (flow estimates), H2 (hand Taylor). |
| [xy-drift-remainder](r2-g5-xy-drift-remainder.md) | proved-conditional | S1 to S3 and B1 to B5 from note 183. |
| [second-order-averaging](r2-g5-second-order-averaging.md) | proved-conditional | Q1 to Q7, rate facts, J-shift. Constants not evaluated. |
| [source-ledger](r2-g5-source-ledger.md) | reduced | S1, S2, S3, S7a, R1 (five `sorry`). |

### What round 2 found

- **Parity.** `U_n(-b) = (-1)^n U_n(b)` and `U_n` is analytic in b. Terms `(n,j)` have order `p^(2(n+j-2))`, always a multiple of 4. Only `(2,0)`, `(2,2)`, `(3,1)`, `(4,0)` are at or below `p^4`. Orders `p^1, p^2, p^3, p^5, p^6, p^7` are all empty. The first `n = 5` term is `(5,1)` at `p^8`. The earlier remark that `n >= 5` costs `p^6` is true but not sharp. The leaf closes only the multipole part of the h24 sorry.
- **Weight rule.** The exact identity is `dC = -(rho + C/H) dH`. `Psi` has the opposite sign to the one stated. The Q-power is `(p^2 Q)^-(n-1)`. The orientation of `w` differs from note 183 (`w = 5 kappa/4`, `kappa = -(alpha-beta)`); only `w^2` and `w z` enter. The nu normalisation (J6) is unchecked against note 95.
- **Sign of w.** From the Hamiltonian, rows are `D0 u1 = 2 u2 + w Y1/4`, `D0 u2 = 3 u1` with a plus sign and the same w in the potential. Equilibrium `z = -w Y1/8`. `(k,i,g)` is left-handed.
- **Label covariance.** Only rows one and two were checked. The claim for the whole system (2) and for T rests on unchecked rows, so the status is **gap**. Mass factors `c_2`, `c_4`, nu are fixed and `c_3`, `kappa`, `w` reverse. Only the product `s_row s_pot` enters. Several theorems are near-tautologies.
- **Refutation (source ledger).** In the coordinates of note 183 (1) the exhaustion theorem reduces to four cited conditional items. For the **physical** C the claim is **false**: `D0 C_old - D0 C_new = p^4 J + O(p^5)`, `J = ±(nu K/(4 pi gamma))(1+X)^3 [cos 2 lam_1 - cos 2 lam_0]`, which is nonzero when the inner phase advances a quarter turn mod pi. The sections jump by `C_old - C_new = O(p^7)`, so `O(p^5)` in v. This telescopes, but the physical `v` is not monotone per circuit. **H3 and H4 must use `C_new`.**

### Is G5 closed?

No. The claim is true only for `C_new`. Label covariance is a gap.
Conditional on Q1 to Q7, H1, H2, S1 to S3 and note 183 itself.

### Round 1 leaves whose standing changed

- `h23`, `h24`: the multipole `sorry` is closed by the parity leaf. The rest of h24 (items (a) to (d) of its section 4) stays open.
- `h24` w-sign join: derived from the Hamiltonian (conditional on J1, J2).
- H3, H4 (barrier leaves): their `C` is `C_new`, not the physical `C`.
- Round 1's `D0 C = p^4[T + O(p)]` for the physical `C`: refuted.

### What remains in G5, ranked

1. Say precisely, in H3 and H4, that `C = C_new`, and repair any
   statement that used physical `C`.
2. Label covariance for all rows of system (2).
3. Q1 to Q7, H1, H2 (real flow estimates with constants).
4. The nu normalisation (J6) against note 95 and the sign of w.
5. The tail derivative (J1 and J2 together) and parity beyond `n <= 10`.
6. The `p^5` term of the X, Y1 drift, if `p^6` is needed.

## G6a-note89: the binary clock and periapsis floor

Goal: from note 89, a periapsis floor `a(1-e) >= 1 - O(p^3)` on a safe
prefix, with explicit constants.

| Leaf | Status | What is left |
|---|---|---|
| [kepler-identities](r2-g6a-kepler-identities.md) | proved | Joins J1 to J7 (hand). |
| [tide-bound](r2-g6a-tide-bound.md) | proved | Segment hypothesis; endpoints-only version unsettled. |
| [bootstrap](r2-g6a-bootstrap.md) | proved | Joins J1 to J4 (hand). |
| [constants-rational-check](r2-g6a-constants-rational-check.md) | proved | Joins J1 to J3 (hand). |
| [units-dictionary](r2-g6a-units-dictionary.md) | proved | Vector algebra is a hand join. |
| [clock-lemma](r2-g6a-clock-lemma.md) | proved-conditional | Three calculus `sorry` (Duhamel, integrated twice, integrals over a turn). |
| [hit-test-contrapositive](r2-g6a-hit-test-contrapositive.md) | proved | Waits on four named sibling steps (clock lemma). Status "proved" is the leaf's own. |
| [hypothesis-check](r2-g6a-hypothesis-check.md) | proved-conditional | J1 to J4 read. Only (1) of note 89 shown. |
| [window-geometry](r2-g6a-window-geometry.md) | **refuted** (one claim) | Two named hand steps. |
| [inner-floor-from-periapsis](r2-g6a-inner-floor-from-periapsis.md) | reduced | Waits on hit-test and a hand drift step. |

### What round 2 found

- Every inequality of note 89 sections 2 to 4 holds as written, in exact rationals. Examples: `2/.985 < 2.04`, `7 * 2.016 = 14.112 < 15`, `15 * 2.04 + 2.04^3 = 39.089664 < 39.2`, `4 * 39.2 < 157`, `2 pi (1 + 39.2/1000) < 7`. The factor `2512 = 157 * 16` is correct. A negative control (157 to 156) was rejected.
- The units dictionary (physical to note 89 to note 95) holds. It also checks h12 J1. Corrections: the window claim `7 * 2^(3/2) < 20` is in note 95 time units. Four symbol clashes between notes 89 and 95 (rho, lambda, B, d). Condition (2) needs `a95 >= 2` and the window needs `a95 <= 2`, so they meet only at `a95 = 2`.
- The statement "`tau1` must be 40" is **refuted**. Window geometry and the inner floor leaf show `tau1 = 20` works, and in the end no `tau1` at all: forward windows suffice via a drift step. The claim "(1) with `min(0, w0)` covers the reversed window" is also false; `-7|w0|` is needed. Counterexample is exact: 20.98 > 20.1225 but 13.98 fails.
- **Contrapositive of note 89 (3):** `a(1-e) >= d_phys - 2512 gamma a^4/R^3`. It needs no hypothesis on d. Only the pair gap is used, and `d <= 1/2` is needed only for (2). It needs (1) at `D = R/(2a)` and negative inner energy at the test time.
- **Inner floor (b').** On every safe prefix of any length, `eps >= -1/2 - C' p^2`, via anchors within 19.9 time units, where `eps` drifts by at most `(199/10) K3 p^3`. The eccentricity form `e <= (3/2)(4 C p^2 + theta)` is **false** at every time of a short prefix (an apoapsis start). It holds only where a one-sided window fits.

### Is G6a closed?

No, but it is the nearest. Open under the strict rule:

- three calculus `sorry` in the clock lemma;
- the inner floor leaf is only reduced;
- hypothesis-check is conditional on read joins;
- all hand joins J1 to J7 are read, not re-derived against Goldstein or Murray-Dermott, and no leaf read note 41.

### Round 1 leaves whose standing changed

- `h12` (b'): `tau1` is not needed. The `tau1 = 20` suggestion is replaced by "any length".
- `h14` and `h311`: the constant `2512 = 157 * 16` is confirmed against note 89 (3) as written. Their eccentricity form holds only at times with a one-sided window.
- `h13`: units are now in the dictionary.

### What remains in G6a, ranked

1. The three calculus `sorry` of the clock lemma (hand proofs exist).
2. Finish the inner floor leaf: the hit-test waits on those.
3. Restate the eccentricity form with the window condition.
4. Update stale headers (clock lemma) and J-numbering.
5. Re-derive the hand joins against an outside source, or mark them.

## G6b-apsidal: the apsidal reflection argument

Goal: a contradiction from pole comparison in note 187, including the
degenerate sets `U_a`, `U_b`, `U_c`.

| Leaf | Status | What is left |
|---|---|---|
| [phase-convention-N1-N2](r2-g6b-phase-convention-N1-N2.md) | proved-conditional | Joins to notes 130 sec 2 and 129 eq (4), read from note 187. |
| [h772-disjoint-zero-pole-comparison](r2-g6b-h772-disjoint-zero-pole-comparison.md) | proved-conditional | S1, S2 (clear denominators, degree bound). |
| [near-coincident-minor](r2-g6b-near-coincident-minor.md) | proved-conditional | One `sorry` (rank of minors; sympy only). |
| [sigma-symmetric-set-classification](r2-g6b-sigma-symmetric-set-classification.md) | **gap** | The tie decision (sign) is not established. |
| [order-seven-row](r2-g6b-order-seven-row.md) | reduced | S1 to S4. |
| [ub-seventh-pole-nonvanishing](r2-g6b-ub-seventh-pole-nonvanishing.md) | refuted, conditionally | `V4` (outer bracket rule) and the order-ten row. |
| [cplus-minus-nonzero-A-a-B1](r2-g6b-cplus-minus-nonzero-A-a-B1.md) | refuted | Joins J1 to J6. |
| [merged-limit-kernel](r2-g6b-merged-limit-kernel.md) | reduced | R, S, L open. |
| [uniform-reciprocal-bound-descent](r2-g6b-uniform-reciprocal-bound-descent.md) | reduced | S3 to S5 open. |
| [low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md) | reduced | Five `sorry`. |

### What round 2 found

- **Phase convention.** With `N, P` real in the launch axes, `AD + JC = -nl/2` and `AF - CG = nl u`. The pole numerators at `u = ±i` are `4[(n+il)^2 A + (n-il)^2 C]` and its twin, with determinant `8 i nl (n^2 - l^2)`. Both coefficients vanish only at `A = 0` when `nl (n^2 - l^2) != 0`. The note 187 text about the discriminant is loose; the exact form is `|disc G| = n^2 + l^2`. `F` in join 2 uses `Y(-u)` for the opposite time sign.
- **Merged limit.** The relation `c_- = -c_+` holds only for the normalised scalars. In the raw basis it is `c_F^a = -kappa^a c_G^a` with `kappa = C/A`. The claimed `c_+ + c_- = nl e_1` form holds only if r's G-part is `O(nl)`. There is no second-order resonance at first order: the matrix has full rank `2P+1` for `t^2 != -1`.
- **Polynomial reciprocal.** Rescaling the arc parameter cannot rescue a polynomial `1/q_S`: the product `eps * kappa` is invariant. A toy system shows the abstract principle is false (the tie persists with `q -> 0`). The corrected condition needs no formal tie on Laurent arcs with `ord q <= c + eta`, and `eps * kappa_w < 1`. Whether the physical F meets it is the open degenerate problem itself.
- **Sigma set.** The classification is proved: `l = 0` branch symmetric iff at an apsis and `N2 = 0`. The task's "perpendicular" half is false. The `n = 0` branch is also covered. **The tie decision** (does the symmetric pair double or cancel?) turns on one sign, whether the `sigma` in `-A/(sigma i)` is separate or the same as the chain rule sigma. The two readings give opposite results. The leaf's section 6 mixes two conventions. Not settled; **status gap**.
- **Radial scalar.** Mod a selected prime, `c_+ - c_- = -i c (M_p/p) N_1(t^p)` up to a unit. So: - with `N1 = 0`, the radial term vanishes at every prime, for
    launches that satisfy all of note 187's hypotheses (exact
    example `N = (0, 3/5, 4/5)`); - with `N1 != 0`, it vanishes exactly at Wieferich primes of the
    mass ratio (for `alpha = 1/3`: `p = 1093`). So the claim "nonzero at all sufficiently large selected primes" **cannot be proved in this form**. Note 187 survives because it works one prime at a time. This closes the order-six warning and shows a radial term is first at difference exactly 5 or absent.
- **U_b.** `n^2 = l^2, N2 = 0`. Order seven is empty there (rows R7a by parity and R7b by the Legendre drop), **if** V4 holds, so `Q7 = 0`. The quantitative version fails: `n = l = 3/5`, `N = (4/5, 0, 3/5)` has `P+ = P- = 0` with `|nl| = 9/25`. The replacement is the order-ten single tide: `Q10± = -4 n^4 N1` on `U_b`. The explicit bound is `max(|P±|, |Q10±|) >= min(mu^2/2, 3 mu^3/2)`. Whether it is a real obstruction is one `sorry`. A wrong claim about `L = p+2` was fixed. Exact `U_b` is not a symmetry set. Next obstruction is at difference 8.
- **U_c.** The all-time bound `R <= S^c` under NOHIT is **not proved** and is probably false on part of `U_c` (mid range). `T` must be read as `|Y x V|^2 / S`. The point mass plunge has `r_p = S T/(2K - T)`, `t1 ~ S^(3/2)`. Energy and L do not exclude it. The leaf splits `U_c` into near and mid, with `P0` not computed.

### Is G6b closed?

No. The tie decision is a gap. Two leaves refute claims of note 187
(`c+ - c-` nonzero at all large primes; quantitative `U_b` bound).
`U_c` is open. Floating evidence is labelled as such.

### Round 1 leaves whose standing changed

- Note 187 section 2 and section 4: "`c_+ - c_-` nonzero at all large primes" must be dropped. It must read "at the selected prime, first at difference exactly 5 or absent below `p/l`".
- `h77` A' (`nl -> 0`): the relation `c_- = -c_+ (1 + O(nl))` is not established as worded.
- `h77` U_b: the order-seven pole does not exist; use order ten.
- `h77` U_c: no longer treated as covered by a bound on R.
- `h771`: the `c+ - c-` merge is carried over, still open.

### What remains in G6b, ranked

1. Decide the sign convention of the tie (the gap), by re-deriving the
   note 127 sums.
2. V4 (outer bracket rule) and the order-ten row on `U_b`.
3. The `N1 = 0` launches: another source of poles, or a symmetric
   argument.
4. `U_c`: split, exact rational test, and the kick formula.
5. Whether a `1/|nl|` loss is harmless for the descent.
6. The S4 order-eight rows on the exact degenerate set.
7. Rederive J1, J3, J4 against notes 129 and 130.

## G6c-H6: the shrinking band

Goal: the chain H61 to H66 and the effective constants D1 to D3.

| Leaf | Status | What is left |
|---|---|---|
| [h61-prefix-bounds](r2-g6c-h61-prefix-bounds.md) | proved-conditional | One `sorry`: note 89 (3). NOHIT assumed. |
| [h61-centred-action-identity](r2-g6c-h61-centred-action-identity.md) | proved-conditional | J1, J2, J3, J5 (four `sorry`). |
| [h62-angular-root-to-apocentre](r2-g6c-h62-angular-root-to-apocentre.md) | proved-conditional | HU, IFT/Taylor, rates. `t >= 0` only. |
| [h62-perturbation-rates-xi3](r2-g6c-h62-perturbation-rates-xi3.md) | proved-conditional | H61 prefix bound, J3. |
| [h62-return-rows-uniform-to-zero](r2-g6c-h62-return-rows-uniform-to-zero.md) | proved-conditional | Structure hypothesis S (carries most weight), HU. |
| [h63-long-period-twist](r2-g6c-h63-long-period-twist.md) | proved-conditional | I1 (C^8 relative `p^4`), I2, I3 from note 185. |
| [h63-F-perturbation-C8-bound](r2-g6c-h63-F-perturbation-C8-bound.md) | proved-conditional | P0 to P3, B2 not derived. |
| [h64-width-exponent-choice](r2-g6c-h64-width-exponent-choice.md) | proved-conditional | I1 to I7 read. I2 disputed. |
| [h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md) | reduced | S1 to S5. S4 is the weak one. |
| [h65-turn-radius-diameter-bound](r2-g6c-h65-turn-radius-diameter-bound.md) | proved-conditional | H61 (2) and the H64 exclusion. |
| [h66-thin-interval-sign-arguments](r2-g6c-h66-thin-interval-sign-arguments.md) | proved-conditional | S1 to S4 (H64, remainder, drift). |
| [d1-d3-effective-constants-dynamics](r2-g6c-d1-d3-effective-constants-dynamics.md) | reduced | G1 to G7, seven `sorry`. |

### What round 2 found

- **Prefix bounds.** `R >= c1/p - 2 C1`, then `R >= c p^-2`, `|V| = O(p)` (second pass), `a <= 1 + O(p^2)`, `|b| = O(p^2)`. Needs a prefix with 40 units of safe time **in one direction at each point**. A prefix of length 40 is not enough at the midpoint; length 80 is. Unequal inner masses are not used.
- **Angular root.** The solution `e` near `e = 1` is smooth including `t = 0`, `psi = pi`, for **`t >= 0` only**. For `t < 0` the point `W = 0` lies on the circle and the orbit is hyperbolic. Note 185's "signed neighbourhood" is not proved here. The earlier proof of `W = W0 (1 + p^4 W0^2 h)` was circular and was replaced by a division-free one. A Seeley-Whitney extension is a new hand join.
- **Rates.** A perturbation `M xi^3` gives `O(M xi^3)` for inner elements and `h`, `O(p M xi^3)` for `A`, `O(p M xi^4)` for the extra `N`. Per `chi` the factor is `M xi/p^3` and `M xi/p^2`. One circuit changes `t` by `O(p^-5 exp(-b0/p^3))` for the changed coordinates. The physical-t difference is not bounded (the inverse change is `O(p^6 xi^3)`). `dchi/dtime = H/R^2` is not exact when `Y' = V + dY'`; the relative correction is `M xi^3/p^2`.
- **Twist.** `p^3 omega = (K/I^3)(rho/(2D))^(3/2)(1 + O(p^4))` in C^8, because `W_f >= (1-e^2)/2 >= c d`, and each derivative of `1/W_f` is `O(1/W_f)`. I1, the smooth relative `O(p^4)` error at fixed `psi`, is the weak join: a `1/W` pole in a correction would break it.
- **Width exponent.** The list of required exponents is finite and independent of orbit and length, with an acyclic order of choice (`n_D, b0, B, M_0, J_0, J, a`) if B does not depend on J. An extra hypothesis `J_0 >= k + 6` is needed for the drift. **I2 is unresolved**: the sibling G2 leaf has float evidence (not proof) for a twist error `O(p^4/d)`, which would remove the twist for `d <= p^4`. Note 185 (5) and the scaled-secular leaf say `O(p^4 + p^2 d)`. I do not settle this. A slip in note 184 section 1: `|b| <= C (eta + d) p^2`, not `C d p^2`.
- **No-crossing exclusion.** Not refuted, well posed. The contradiction sequence is only for localising a traverse (LOC). The crossing step is direct. The order of constants is not circular. Condition p `<= beta^4/(48 Cs Cw)` keeps windows inside the buffer. S4 (the graph construction uniform in d down to `exp(-a/p^3)`) is the real dependency.
- **Thin interval.** Upper side: `t >= 5h*` blocks access to `t <= 2h*` by H64. Lower side: `t <= -h*` leads to `e > 1/2`, `psi` reaches `pi` and `D > 0`, a contradiction. Corollary: every radial maximum is `> (c1/5) p^-2 exp(a/p^3)`. Needs recurrence for infinite future `chi` (an argument was added), `a < b0`, and `W > 0` at a real orbit point (not a consequence of (3)). `e` may exceed 1 at periapsis.
- **D1 to D3.** `E_k` is computable from weighted coefficient sums of `J_j` (note 122 drift (4)) with no growth law. This corrects h7 section 6. The closed form `c^k (k!)^alpha` is open (Gevrey growth G1, sketch only). An explicit alignment modulus replaces the compactness proof of h322 Lemma B (rate `~ sqrt(d + p)`). The cutoff exponent is `a = b0/(B + J + 11)`. Herman's `eps_H` is one absolute constant. No obstruction to explicitness was shown. The primitives `b0, B, J, C_i` are not extracted from the notes.

### Is G6c closed?

No. Seven `sorry` in the last leaf alone; all other leaves are
conditional on joins read from notes 183 to 185. The two weakest
links: S4 (graph construction uniform in d) and I2 (the twist error
dispute).

### Round 1 leaves whose standing changed

- `h61` (prefix): needs "40 units in one direction at each point". The midpoint of a length-40 prefix has only 20 each way. Safe future satisfies this automatically.
- `h62`: valid for `t >= 0` only; the `t < 0` side is not proved.
- `h63` and `h64`: the `exp` exponent condition is `a < b0/B`, with `B` fixed by the F-perturbation leaf (`B = 9 m + B2`).
- `h65`: needs 80 for a safe prefix, or the "each point" reading.
- `h7` section 6: "D1 needed for computability" is wrong.

### What remains in G6c, ranked

1. S4 and the d-uniform graph construction (shared with G2).
2. I2: decide `O(p^4)` or `O(p^4/d)` for the twist error.
3. B2 and the P0 to P3 inputs; I1 to I3 of the twist leaf.
4. The primitives `b0, B, J` extracted from notes 52, 89, 100, 183.
5. V4-style hand joins in the rate leaf (J3 Cauchy domain loss).
6. Gevrey growth G1 (only if the closed form is wanted).
7. `t < 0` side of H62, if note 185 needs it.

## Ranked list for the whole of H

Highest value first. Items that unlock several gaps are first.

1. **Data D1 to D4 and the tube N0, with relative d-free constants**
   (G1, G2, G6c). It carries S4a, the whole normal-form chain, and
   S4.
2. **The d-uniform graph and shear chart** (G2, G3, G6c). Needs
   either `d >= p^s` or the relative drift hypothesis. This is where
   the shrinking band is not yet covered.
3. **Settle I2: the twist error `O(p^4 + p^2 d)` or `O(p^4/d)`** (G2,
   G6c). Three leaves disagree in wording.
4. **Move H3 and H4 to `C_new`** (G5). The physical `C` claim is
   refuted.
5. **The tie sign in the sigma-symmetric set, and the `N1 = 0` and
   Wieferich cases of note 187** (G6b). Note 187 needs repair.
6. **Herman's theorem and its constants** (G4). Use `5.8, 0.081`,
   threshold `29/80`.
7. **The clock lemma `sorry` and inner floor** (G6a). Small and
   likely quick.
8. **Label covariance for all rows** (G5).
9. **Hand joins in the topology** (G3, G4): a real source for the
   Jordan and Schoenflies facts.
10. **U_c and U_b order ten** (G6b).

## Unread sources

Leaves say per source whether it was read. Not read, and nothing rests on them without a named join: Arnold-Kozlov-Neishtadt, Neishtadt, Sanders-Verhulst-Murdock, Goldstein, Murray-Dermott, Milankovitch, Tremaine-Touma-Namouni, Hirsch-Pugh-Shub, Fenichel, notes 41, 87, 101, 105, 122, 124, 127, 128. Read: notes 52, 89, 95, 129, 130, 181, 183 to 187 (parts); Herman Asterisque 144 ch. VII (page images, second-source leaf only); arXiv 1507.02050 sec 3.6 (statement only).

## Files edited

Only this file was written by this synthesis. No other file was
edited. The leaves themselves were edited by their authors and
checkers as reported above.
