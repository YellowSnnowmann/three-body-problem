# Subtree H, broken into leaf lemmas

This is the index of the leaf lemmas under node H of
[LEAF_B.md](../../LEAF_B.md). Each leaf has a `.md` proof and a
`.totum.py` program. The programs check scalar algebra and order
counts. The analytic estimates and the dynamical joins are by hand
or read from notes 183 to 187.

Sources: notes
[183](../notes/183-b-polar-torque.md),
[184](../notes/184-b-polar-band.md),
[185](../notes/185-b-shrinking-band.md),
[186](../notes/186-b-rational-returns.md),
[187](../notes/187-b-apsidal-reflection.md),
and the older notes 52, 89, 95, 100, 101 that they quote. Where a
leaf only quotes a note, the leaf says so, and nothing rests on it
beyond the named join.

## How to read the status

- **proved**: every step is shown, up to the hand joins the leaf lists.
- **proved-conditional**: shown given named joins or named `sorry`
  steps that are read, not derived.
- **reduced**: only reduced to smaller open statements. Not proved.
- A float run is evidence, not proof. No leaf uses one as proof.
- Each leaf was re-checked by a second reader. Every leaf came back
  "sound" or "sound with fixes". The fixes are already in the files.
  No false claim was found. That is not the same as "closed".

## Strict closure rule

A node is **closed** only if all its leaves are verified sound and
none has an unresolved condition: no `sorry`, no hand join that is
only read, no open reduction. No hand join was re-derived against an
outside source in this pass.

**Result: no H node is closed under this rule.** See the last section.
Two hundred fifteen strict H leaves are totum-checked in this pre-K7 accounting; this does not
close their parents. The exact 192-row mechanical H subset is in
[M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md). Four formerly listed hand proofs are now reviewed,
not strict; see [STRICT-COUNT-AUDIT](STRICT-COUNT-AUDIT.md).

## Strictly closed leaves

These 215 exact obligations passed an independent check
with `strict_closed=true`, and then a fresh main-session run of both
`uv run totum` and `uv run totum --sorries`. The listed hypotheses
are part of the exact obligations, not unnamed gaps.

| Leaf | Exact checked obligation | Hypotheses |
|---|---|---|
| [k3-k7 majorant expansion](h5-mech-k3-k7-maj-exp.md) | Polynomial identity (K3) for the sharp turn majorant. | None. |
| [k3-k7 radial rate](h5-mech-k3-k7-r-rate.md) | `r' = (q.u)/r` in the plane and in space. | Declared component rates and `r > 0`. |
| [k4 cn-01](h5-mech-k4-cn-01.md) | Both gradients of the exact Kepler mean `Psi2`. | None. |
| [k4 cn-02](h5-mech-k4-cn-02.md) | Multipole coefficients and their reversed-`q` parity. | Given coefficient formula. |
| [k4 sa-02](h5-mech-k4-sa-02.md) | Weight recursion implies `w_k >= 6k` for every `k`. | `w_1 >= 6` and increments at least 6. |
| [k4 ss-01](h5-mech-k4-ss-01.md) | Symbolic squared section-amplitude identity. | `x^2 + y^2 = 1`. |
| [k7 d07b](h5-mech-k7-d07b.md) | The radial-acceleration step `R'' >= -|Y''|`. | Stated sign, norm and radial hypotheses. |
| [k3 f2 lower](h5-mech-k3-f2-lower.md) | Squared inner-distance lower bound. | Stated Cauchy and squared-distance inputs. |
| [k3 f2 unsquared](h5-mech-k3-f2-unsquared.md) | Both unsquared distance bounds `R-r <= d <= R+r`. | Exact norm characterisation, Cauchy and sign hypotheses. |
| [k3-k7 d09 remainder](h5-mech-k3-k7-d09-rem.md) | D09 numerator and remainder algebra on the circle. | Stated trigonometric hypotheses. |
| [k3-k7 n08 linear](h5-mech-k3-k7-n08-linear.md) | Linear rate algebra for the N08 step. | Stated component identities. |
| [k3-k7 spin rate](h5-mech-k3-k7-spin-rate.md) | Exact spin and frame derivative identities. | Declared rate hypotheses. |
| [k4 ss-02](h5-mech-k4-ss-02.md) | Between-section ripple-amplitude bound. | Stated section and circle hypotheses. |
| [k3-k7 reciprocal rate rewrite](h6-rewrite-k3-k7-return-inv.md) | The exact pointwise reciprocal bound in `r` and `u` forms, including the clock derivative. | The parent's `[0,7]` bounds, remainder bound, rate identity and positive-root definitions. |
| [shared physical energy lower bound](h6-shared-join-17-h-physical-energy-lower-bound.md) | `B_phys >= -K/R` and its weighted exterior-chart form. | Positive chart scales and the chart/energy definitions. |
| [shared monotonicity of g](h6-shared-join-20-h-monotonicity-g.md) | Exact monotonicity and `3/4 <= g <= 5/4` on the whole square. | The stated closed square. |
| [shared xi-fourth correction](h6-shared-join-21-h-xi4-le-xi3-correction.md) | The `xi^4` term carries the fixed factor `X`, or the literal constant under `p^3 X <= 1`. | `0 < p <= 1`, `0 < xi <= X`, nonnegative row constant. |
| [shared start energy band](h6-shared-join-24-h-start-energy-band.md) | The initial fixed band gives the consumer's weighted lower and upper bounds. | The exact initial fixed-band hypothesis. |
| [shared ripple telescoping](h6-shared-join-38-h-j-telescope.md) | Consecutive ripple increments telescope for every finite circuit count. | The per-step consecutive-section identity. |
| [shared chart coefficients](h6-shared-join-39-h-j-coeff.md) | Sigma, normal-form coefficient, static difference and `D0` identities. | Positive chart constants and fixed `sigma p`. |
| [shared Lambda bounds](h6-shared-join-40-h-j-lambda-bounds.md) | Exact two-sided Lambda bounds and positivity on positive mass ratios. | `alpha,beta > 0`, `alpha+beta=1`. |
| [pointwise vector tide](h9-i-vector-tide.md) | Full 3D estimate `|Psi| <= 18 alpha beta lambda r/R^2`, including Cauchy, denominator and reciprocal steps. | Component/norm definitions, positive masses, `r <= R/2`, exact `Psi` definition. |
| [scalar action package](h9-i-scalar-action-package.md) | Exact common `p0` and all six scalar bounds for each of Iphys, I, and Iinf. | Positive actions, nonnegative constants, `0<p<=p0`, and all three explicit reciprocal-bound packages. |
| [lambda-row exponent at N = 8](m2-g2911.md) | `p^41 / p^6 / p^27 = p^8`. | `0 < p <= 1`. |
| [interface exponent budget](m2-g3036.md) | Both power identities at `M = 10,20`. | `p > 0`. |
| [section 7 whole-number order](m2-g3037.md) | `10+7+6+24+12=59` and `20+7+6+24+12=69`. | None. |
| [Lemma A entry at k = 8](m2-g3528.md) | `p^31 p^-3 = p^28` and `p^28 <= 1`. | `0 < p <= 1`. |
| [Lemma A entry at N = 4](m2-g3979.md) | `p^(4+27) p^-24 = p^7` and `p^7 <= 1`. | `0 < p <= 1`. |
| [g0243](m2-g0243.md) | `max(abs(x+y), abs(x-y)) = abs(x) + abs(y)`. | Real `x,y`. |
| [g0343](m2-g0343.md) | `(n^2-l^2)^2+(2nl)^2=(n^2+l^2)^2`. | Real `n,l`. |
| [g0456](m2-g0456.md) | Reciprocal-square-root identity `1/S=x^2`. | `S>0`, `x=S^(-1/2)`. |
| [g0696](m2-g0696.md) | `A F-C G=0`. | Exact stated coefficient definitions. |
| [g0792](m2-g0792.md) | Return difference `r2-r1=p^-3(W2-W1)`. | `p>0` and stated scaled-rate definitions. |
| [g0798](m2-g0798.md) | `T' >= mu/2`. | `mu>0`, `T>=mu`, `1/2<=c<=2`, `T'=cT`. |
| [g0910](m2-g0910.md) | `q abs(q gamma-a)=q^2 u`. | `q>0`, stated `u`. |
| [g0916](m2-g0916.md) | Signed-pole rows coincide under `nl=0`. | Exact stated `P+`, `P-` definitions. |
| [g1142](m2-g1142.md) | `A-C=(A-B)+(B-C)`. | None. |
| [g1454](m2-g1454.md) | `K D >= rho K T/2`. | Positive constants, `T<=K`, exact stated product. |
| [g1455](m2-g1455.md) | `T=2K`. | Positive constants and exact zero-product hypothesis. |
| [g1708](m2-g1708.md) | `abs(drdt)>=(m/2)p^-3`. | `p,m>0`, `abs(Wt)>=m/2`, stated rate. |
| [g1709](m2-g1709.md) | Reciprocal clock identity and bound. | `p,mu>0`, `Wt>=mu`, stated clock. |
| [g1728](m2-g1728.md) | `p^9/p^3=p^6<=p`. | `0<p<=1`. |
| [g1950](m2-g1950.md) | Positive return gain gives `rend>=29/10`. | Exact stated gain and launch bounds. |
| [g1951](m2-g1951.md) | Negative return gain gives `rend<=-29/10`. | Exact stated gain and launch bounds. |
| [g2089](m2-g2089.md) | `N1^2+N2^2>0`. | Stated circle identity and `l!=0`. |
| [g2223](m2-g2223.md) | `q^2 u>=1/4`. | `q>=1`, positive `u,v`, `v<=u+3`, `uvq^2>=1`. |
| [g2323](m2-g2323.md) | `p^18/p^15=p^3<=1`. | `0<p<=1`. |
| [g2350](m2-g2350.md) | Two-sided band for `a1+bt`. | `w>0` and two stated absolute-error bounds. |
| [g2351](m2-g2351.md) | `0<=r0<1`. | Exact floor/remainder hypotheses; proof covers all real `n`. |
| [g2511](m2-g2511.md) | `abs(rstar)<=11/10`. | `0<=r0<1`, `abs(rstar-r0)<=1/10`. |
| [g2640](m2-g2640.md) | `T=z1^2+z2^2+z3^2`. | Exact stated `T` and `w=0`. |
| [g2732](m2-g2732.md) | Difference of return rows is `w2-w1`. | None. |
| [g2926](m2-g2926.md) | Negative band and absolute lower bound. | `w>0` and two stated absolute-error bounds. |
| [g3161](m2-g3161.md) | Both signed rows force separate zero coefficients. | Exact `L+ = L- = 0` hypotheses. |
| [g3162](m2-g3162.md) | `A F-C G=nl u`. | Exact stated coefficient definitions. |
| [g3646](m2-g3646.md) | `(a+b1)-(a+b2)=b1-b2`. | None. |
| [g3669](m2-g3669.md) | Return-coordinate shift is `lam+g+r`. | Real variables; integrality of `n` is unnecessary. |
| [g3747](m2-g3747.md) | `4p^3/mu<=d/2` and the two endpoint sums. | `p,mu,d>0`, `p^3<=mu d/8`. |

**Pre-K7 strict H-leaf count: 215. Strict H-node count: 0.** Four older hand-proof entries were
removed by the totum-only audit. Other "sound" verdicts that still list a sorry, an open reduction
or a hand join are not counted. See `STRICT-COUNT-AUDIT.md`.

## H1. Trap the nearest pair, find a compact band

| Leaf | Status | What is left |
|---|---|---|
| [h11 diameter from spin](h11-diameter-from-spin.md) ([prog](h11-diameter-from-spin.totum.py)) | proved | J1 (Jacobi form) is checked since 2026-12-17; J3 (tie argument) rests on validated-tracking's J5 (intermediate value); J2 (centre bound) is a hand join. |
| [h312 closest-pair trap](h312-closest-pair-trap.md) ([prog](h312-closest-pair-trap.totum.py)) | proved | No `sorry` of its own since 2026-12-17: J1a is h11's checked J1, and J3 rests on validated-tracking's J5 (intermediate value). |
| [h12 nearest pair trapped](h12-nearest-pair-trapped.md) ([prog](h12-nearest-pair-trapped.totum.py)) | proved-conditional | No `sorry` of its own since 2026-12-17: the inner energy lower bound is h311's J1 (note 89 (3), only quoted), and part (b) is checked. |
| [h13 slow binding rate](h13-slow-binding-rate.md) ([prog](h13-slow-binding-rate.totum.py)) | proved-conditional | Joins J1 to J5. Rate is for the osculating binding, not the averaged one. |
| [h14 inner eccentricity band](h14-inner-eccentricity-band.md) ([prog](h14-inner-eccentricity-band.totum.py)) | proved-conditional | J2 and J4 are checked since 2026-12-17; J1 is h311's J1 (note 89 (3), not re-derived). |
| [h311 floor and small eccentricity](h311-floor-small-eccentricity.md) ([prog](h311-floor-small-eccentricity.totum.py)) | proved-conditional | J2, J3 (T > 40) and J4 are checked since 2026-12-17; J1 (note 89 (3), quoted) is the one `sorry`, shared with h14; J3 rests on validated-tracking's J5. |
| [h15 traverse selection](h15-traverse-selection.md) ([prog](h15-traverse-selection.totum.py)) | proved-conditional | Joins J1 to J6. Its intermediate value step is h5-graph's Claim T since 2026-12-17. |
| [h313 traverse extraction](h313-traverse-extraction.md) ([prog](h313-traverse-extraction.totum.py)) | proved-conditional | Its intermediate value step is h5-graph's Claim T since 2026-12-17. Joins on persistence of the floor. |
| [h16 action coordinate identity](h16-action-coordinate-identity.md) ([prog](h16-action-coordinate-identity.totum.py)) | proved-conditional | Joins J1 to J6; rests on the theorems of the two H21 leaves since 2026-12-17. Drift bound is per revolution only. |

Corrections found: the diameter lemma needs a tie argument for the
nearest pair. The band for h16 is `[d/4, 24d]` with `d < rho K/48`.
The note 184 rate `O(p^7)` is for the scaled binding, not for `B`.

## H2. One revolution in the band

| Leaf | Status | What is left |
|---|---|---|
| [h21 equivariant normal form](h21-equivariant-normal-form.md) ([prog](h21-equivariant-normal-form.totum.py)) | proved-conditional | Cauchy estimates (J4), analyticity in `p` (J6), shape of the real system (J2, J3). Three `sorry`. |
| [h21 return map differentiated](h21-return-map-differentiated.md) ([prog](h21-return-map-differentiated.totum.py)) | proved-conditional | Two `sorry`: N1 (smooth in `p` through 0) and N2 (C^9 remainder). |
| [h22 inner averaged rates](h22-inner-averaged-rates.md) ([prog](h22-inner-averaged-rates.totum.py)) | proved-conditional | One `sorry`: the `O(p)` remainders R1 to R5. |
| [h22 spin rate and frame lock](h22-spin-rate-and-frame-lock.md) ([prog](h22-spin-rate-and-frame-lock.totum.py)) | proved-conditional | Three `sorry` J3, J4, J5 (J2 checked since 2026-12-17; J1 calls the H21 leaves since 2026-12-18), plus J6 (uniform near `|A| = 1`). |
| [h23 outer eccentricity drift](h23-outer-eccentricity-drift.md) ([prog](h23-outer-eccentricity-drift.totum.py)) | proved-conditional | One `sorry`: J5 (scale factors frozen to relative `p^4`); J3 calls h22-spin's J1, J3, J5 and is checked otherwise (2026-12-18). |
| [h23 torque integration by parts](h23-torque-integration-by-parts.md) ([prog](h23-torque-integration-by-parts.totum.py)) | proved-conditional | Two `sorry`: R4 (hand order count) and R1 narrowed to `|s|` along a circuit; the rest of R1, R2 is called or checked (2026-12-18). |
| [h24 slow-row correction terms](h24-slow-row-correction-terms.md) ([prog](h24-slow-row-correction-terms.totum.py)) | proved-conditional | One `sorry`: no other relative `p^4` term enters. Sign of `w` is a read join. |
| [h24 lambda assembly and saddle](h24-lambda-assembly-and-saddle.md) ([prog](h24-lambda-assembly-and-saddle.totum.py)) | proved-conditional | One `sorry` J2, plus the Lipschitz join J6; J1 calls h24-slow and h23's (4), J4 calls H21's N1, N2 and checked steps (2026-12-18). |

Corrections found: the bare `O(p^5)` remainder in `dC/dtheta` is too
weak; the circuit-frozen scale factors (J5 of h23) are needed. The
octupole, hexadecapole and `b` corrections enter `dC/dtheta` at the
order of the torque itself. Note 183 section 3 has `O(p^5)` where
`O(p^6)` holds for the in-plane rate.

## H3. Force a long crossing into the neighborhood

| Leaf | Status | What is left |
|---|---|---|
| [h314 slow drift per revolution](h314-slow-drift-per-revolution.md) ([prog](h314-slow-drift-per-revolution.totum.py)) | proved-conditional | Seven named gaps (J2 to J9). Needs note 52 one-step estimate. |
| [h321 secular alignment algebra](h321-secular-alignment-algebra.md) ([prog](h321-secular-alignment-algebra.totum.py)) | proved | Frozen-model join to the real orbit is unwritten. Needs `A` orthogonal to `m`, `A` nonzero. |
| [h322 limit secular equations](h322-limit-secular-equations.md) ([prog](h322-limit-secular-equations.totum.py)) | proved-conditional | Joins J1, J2, plus hand steps H1 and H3 (H2 checked since 2026-12-17; J3 is leaf h311's lemma since 2026-12-18). Needs `delta != 0`. |
| [h323 diagonal neighborhood](h323-diagonal-neighborhood.md) ([prog](h323-diagonal-neighborhood.totum.py)) | proved-conditional | Nine hand joins J1 to J9. One `sorry` (sine chord, proved by hand). |
| [h331 spin mismatch vanishes](h331-spin-mismatch-vanishes.md) ([prog](h331-spin-mismatch-vanishes.totum.py)) | proved-conditional | Joins J1 to J3. Window must have length one in `p^2 tau`. |
| [h332 section rates](h332-section-rates.md) ([prog](h332-section-rates.totum.py)) | proved-conditional | Two `sorry` J2, J3; J1, J4, J5 rest on four H21 sorries, J3 and checked steps (2026-12-18). Constants depend on `eps(d)`, not uniform in `d`. |

## H4. Invariant surface and comparison

| Leaf | Status | What is left |
|---|---|---|
| [h41 section chart uniform](h41-section-chart-uniform.md) ([prog](h41-section-chart-uniform.totum.py)) | **reduced** | Statement was false as posed (not uniform in `d`). Open: S4a (normal form on the whole arc), S6c. |
| [h41 averaged closeness C^8](h41-averaged-closeness-c8.md) ([prog](h41-averaged-closeness-c8.totum.py)) | proved-conditional | Premises R1 to R5 from H21, three `sorry`. |
| [h41 graph transform gap](h41-graph-transform-gap.md) ([prog](h41-graph-transform-gap.totum.py)) | proved-conditional | Five `sorry` (J1-J4, J6) and h43's Banach step; J5 checked since 2026-12-17. Hand joins on the chart. Needs `N >= max(M+7, J+65)`. |
| [h42 exact reduced return](h42-exact-reduced-return.md) ([prog](h42-exact-reduced-return.totum.py)) | proved-conditional | No `sorry` since 2026-12-17: Cartan, path lifting and period invariance are checked in the cases used (K1, K2, L1-L4, H1-H5). Joins J2, J5, J6, J7. |
| [h42 area density and crossing](h42-area-density-and-crossing.md) ([prog](h42-area-density-and-crossing.totum.py)) | proved-conditional | Four `sorry`. Joins J1 to J8. The constraint list in J4 is short by two. |
| [h43 Herman normal form](h43-herman-normal-form.md) ([prog](h43-herman-normal-form.totum.py)) | proved-conditional | Three `sorry`. Herman's theorem not read. |
| [h43 Herman hypotheses and separation](h43-herman-hypotheses-and-separation.md) ([prog](h43-herman-hypotheses-and-separation.totum.py)) | proved-conditional | Herman's theorem as a `sorry` (statement read from arXiv:1507.02050 sec 3.6, proof not read). Smoothing, annulus and Stokes are h42's sorries (W1, W2); the contraction step is split, and its onto half (Banach) is a `sorry`. Joins N1 to N4, A, E, T. |
| [h44 tube entry growth](h44-tube-entry-growth.md) ([prog](h44-tube-entry-growth.totum.py)) | proved-conditional | No `sorry` of its own: J1 and J2 are h5's (2026-12-17, 2026-12-18); J3 checked. Fast/slow coupling product condition not shown. |
| [h44 shadow and crossing](h44-shadow-and-crossing.md) ([prog](h44-shadow-and-crossing.totum.py)) | proved-conditional | Hypotheses S1 to S5, R, C1, C2. Two `sorry`, and h5-graph's separation step (V5). |

## H5. Exclude a crossing, convert to a radius bound

| Leaf | Status | What is left |
|---|---|---|
| [h5 hyperbolic max step](h5-hyperbolic-max-step.md) ([prog](h5-hyperbolic-max-step.totum.py)) | proved-conditional | Two `sorry`, J1 and J2 (joins; also h44-tube's J2, J1); J3 and the Step 4 induction checked. Verdict "sound". |
| [h5 two-sided zero-threshold decay](h5-two-sided-zero-threshold-decay.md) ([prog](h5-two-sided-zero-threshold-decay.totum.py)) | proved-conditional | Joins J1 to J6. Lipschitz bound holds only in slow base coordinates. |
| [h5 graph crossing contradiction](h5-graph-crossing-contradiction.md) ([prog](h5-graph-crossing-contradiction.totum.py)) | proved-conditional | Two `sorry`, joins Z1 to Z6, P1 to P5. Weakest: Z4 (extension to a whole-cylinder homeomorphism). |

## H7. Rational launches

| Leaf | Status | What is left |
|---|---|---|
| [h771 pole order table](h771-pole-order-table.md) ([prog](h771-pole-order-table.totum.py)) | proved | Join 1 (normalisation) and the real-to-complex step by hand. Sign of the F row is convention-dependent. CAS script not kept in the repo. |
| [h773 fifth pole determinant](h773-fifth-pole-determinant-independence.md) ([prog](h773-fifth-pole-determinant-independence.totum.py)) | proved-conditional | One `sorry` (Taylor and mod-`p` step). Five joins; form of `F6` from note 129, not read. |
| [h774 apsidal angle contradiction](h774-apsidal-angle-contradiction.md) ([prog](h774-apsidal-angle-contradiction.totum.py)) | proved-conditional | J1 (note 100 alignment at the launch) and J5 (launch reaches the window). |
| [h77 degenerate apsidal cases](h77-degenerate-apsidal-cases.md) ([prog](h77-degenerate-apsidal-cases.totum.py)) | **reduced** | Open residues U_b, the near-coincident quadratics (A'), and the low-spin plunge U_c. |
| [h7 effective threshold](h7-effective-threshold-or-impossibility.md) ([prog](h7-effective-threshold-or-impossibility.totum.py)) | **reduced** | New hand argument EA (not checked) and open D1 to D3. Neither "effective" nor "impossible" is shown. |

## Nodes with no leaf yet

H61 to H66 (shrinking band: centred action, limiting apocentre, long
period, loss of powers in H3/H4, physical maximum to radius, thin
interval) are covered only by note 185 and the H5 conversion step.
H71 to H73 and H75, H76 are covered only by note 186. H772 (poles at
distinct quadratic zeros) is covered only by the h771 table. The A_a
and B_1 families of note 187 section 4 and the check that `c+ - c-` is
nonzero have no leaf.

## Open leaves, ranked by importance

1. **H21 normal form with C^m bounds** (h21 both, h41 averaged
   closeness). Everything in H2 to H4 reads its remainder estimates
   from here. The estimates N1, N2, and analyticity in `p` (J6) are
   unshown. Most H leaves rest on this one gap.
2. **H41 chart, S4a and S6c.** The only leaf that is a failed
   statement: uniformity in `d` is false. H42 and H43 must be stated
   in the `chi` clock or with powers of `1/d`. This is a repair of the
   interface, not a detail.
3. **Whole-cylinder extension of the invariant circle (Z4, h5 graph
   crossing) and exactness of the return map (J3 of h42).** The
   barrier argument uses the extension. Without it H5 does not close.
4. **Herman's theorem and the C^4 smallness it needs** (h43). The
   theorem was read as a statement only. Whether `phi` small in C^4 is
   enough is not checked. The area form also is not constant after the
   change to `r`.
5. **Completeness of the relative `p^4` terms** (h23 J5, h24 `sorry`)
   and the **sign of `w`**. If another term enters, `Lambda` changes
   and the saddle count may fail.
6. **Dynamical joins in H3** (h322 J1 to J3, h323 J1 to J9, h314 J2
   to J9). The notes' contradiction argument is read, not rederived.
7. **Note 100 alignment at the launch (h774 J1) and recurrence (J5).**
   Needs note 95 (5), (6) and note 89 (3), unread.
8. **Note 89 (3)** (h12, h14, h311). It is used for the inner energy
   floor and eccentricity bounds and was only quoted.
9. **Degenerate apsidal cases** (h77): `nl -> 0`, `n^2 = l^2` with
   `N2 = 0`, and the low-spin plunge. These are real gaps for D, not
   technicalities.
10. **H6 leaves** with no proof, and **effectivity** (h7): the
    thresholds are ineffective as written.

Items 1 to 3 block the route to D through H. The rest sharpen it.

## Which H nodes are closed

Under the strict rule: **none**.

| Node | Verdict | Why |
|---|---|---|
| H1 | not closed | h11, h312 are "proved" but carry hand joins; h12, h13, h14, h311, h15, h313, h16 are conditional. |
| H2 | not closed | All leaves conditional. Normal-form estimates are unshown. |
| H3 | not closed | h321 proved but its join to the real orbit is unwritten. Others conditional. |
| H4 | not closed | h41 chart is reduced and false as stated. Herman not read. |
| H5 | not closed | Z4 and the tube-entry joins unproved. |
| H6 | not closed | No leaves beyond notes. |
| H771 | nearest to closed | The pole table is proved and CAS-checked, but join 1 is by hand and `c+ - c-` is open. |
| H772 | not closed | No leaf. |
| H773 | not closed | One `sorry` and five joins. |
| H774 | not closed | J1 and J5 open. |
| H77 | not closed | Reduced only. |
| H7 | not closed | Reduced only. |
| H | not closed | Depends on all above. H also does not supply S, T2 or T3. |

Leaves that are fully shown inside their own statement but still rest
on joins: h11, h312, h321, h771.

## Checks

Each program was run with `uv run totum`, and `--sorries` was run
on most. The full test suite, ruff and `--sorries` on
`general_theorem.totum.py` were not run in this pass. Run them before
a pull request.
