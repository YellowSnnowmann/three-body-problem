# H-ROUND3.md: round 3 synthesis of subtree H

This is the missing round-3 synthesis. It sits beside the raw table in [ROUND3.md](ROUND3.md) and the round-2 synthesis in
[H-ROUND2.md](H-ROUND2.md). The parent is node H of [LEAF_B.md](../../LEAF_B.md). The nine audits behind this file are the
second-pass reconciliations of cores k1 to k9. They read the leaves, ran their programs and `--sorries`, and checked key steps.
This file uses those audits and spot checks the headers of the named leaves. I did not rerun every program; full checks belong
to the final judge.

**Status words.** *Proved* means the hand proof in the `.md` is complete. It does not mean the `.chem.py` has no `sorry`.
*Proved-conditional* means named `sorry` steps or joins made only by reading. *Reduced* means only cut into smaller open
statements. *Refuted* means the claim is false. *Gap* means a checker found the argument missing.

**Strict closure.** A core is closed only if a second agent checked the whole argument sound, with no `sorry`, no join made
only by reading, no open reduction and no missing case. Conditional progress is not closure. Under this rule **none of k1 to k9
is closed**, and no H node is closed. Every audit reaches this verdict.
## Summary
| Core | Leaves | Honest range | Strictly closed? | Main blocker |
|---|---|---|---|---|
| k1 data, tube, S4a | 10 | 9 conditional, 1 refuted | no | N0 false as written; S1/S2 repair unwritten; constants uncollected |
| k2 graph, shear chart | 9 | 2 hand-proved, 4 conditional, 3 reduced | no | E1 to E3 open; no unconditional statement about the real map |
| k3 twist error | 8 | 4 conditional, 4 reduced | no | possible `1/W` pole asserted away; parents not re-based |
| k4 move to C_new | 10 | 5 conditional (one gap), 5 reduced | no | rows 1 and 2 typed in, not derived; C* vs C_new naming |
| k5 tie sign, note 187 | 10 | 8 conditional (one gap), 1 reduced, 1 conditional refutation unverified | no | tie conditional; note 187 repair not written |
| k6 Herman | 10 | 5 conditional, 5 reduced | no | Herman's proof not read; 29/80 not licensed |
| k7 clock, inner floor | 11 | 9 conditional, 2 reduced | no, nearest | hit test (3*) still a named sorry; continuation reduced |
| k8 topology | 8 | 1 hand-proved, 6 conditional, 1 reduced | no | Banach and d-uniform Lipschitz bound unproved |
| k9 U_b and U_c | 10 | 1 proved, 3 conditional, 5 reduced, 1 refuted/gap | no | U_b order ten not an obstruction; U_c fate open |

The labels are generous. The hand-proved graph-separation, Faa di Bruno, Lucas and V4 leaves still carry program `sorry` or read
joins. No audit found a second-agent check of a whole core, and the k1 audit found none for any k1 leaf. The strict rule is not
met anywhere. The checker gaps are k1 d-free-induction, k3 shift-order, k4 hamilton-rows, k5 exact-finite-model and k9
order-eight-nine.
## k1: data D1 to D4, tube N0 and the d-free constants
| Leaf | Status | What it supplies |
|---|---|---|
| [relative-branch](r3-k1-data-relative-branch.md) | conditional | root bounds 1.09 and 2.1 |
| [schwarz-relative-weight](r3-k1-data-schwarz-relative-weight.md) | conditional | Schwarz weight `M = 2.1 lambda k1 Rq0^2/c^2` |
| [relative-cauchy](r3-k1-data-relative-cauchy.md) | conditional | `|psi| <= M|y|^-3` and first derivatives |
| [real-identification](r3-k1-data-real-identification.md) | conditional | real `p` identification needs `q` bounded |
| [real-set-constants](r3-k1-data-real-set-constants.md) | conditional | `r0 = 1/16`, `Rq0 = 169/100`, `t* = 5/2704` |
| [saturated-tube](r3-k1-data-saturated-tube.md) | conditional | `S_sigma` inside `T_(C sigma)`, `C = exp(2 pi Lambda)`, `Lambda <= 900` |
| [reality-of-generators](r3-k1-data-reality-of-generators.md) | conditional | reality on five read joins |
| [d-free-induction-constants](r3-k1-data-d-free-induction-constants.md) | conditional, gap | constants free of `d` in relative form |
| [s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md) | conditional | `beta0 = 9`, `beta1 = 0`, `b0 = 36` |
| [outer-relative-chart](r3-k1-data-outer-relative-chart.md) | refuted | the d-free outer chart is false as written |

**Conditional content.** D1 is the chain relative-branch to Schwarz to relative-Cauchy: `Psi = p^6 psi`, `|psi| <= M|y|^-3`,
holomorphic in `p`. The tube constants `r0`, `Rq0`, `t*` are exact and d-free. D2 and D3 are exact algebra in the earlier
exact-weights leaf, but their premises are read. D4 is the saturation statement above. S4a gives `||Z||_{C^9} <= C_n d^-9
p^(n-3)` and `||Phi~_n - id||_{C^9} <= C p^6 d^-9`, with `p0` free of `d`. Reality of generators is shown by hand on R-Psi,
R-I, R-g, R-pi and I5, plus the join that real tube points lie in the data domain `U`.

**Corrections and refutations to carry.** The original N0 is **false as written**. Counterexample A: the tau variable has
derivative of order `1/d` near periapsis. B: a real radial orbit with `Y x V = 0` lies in the tube for small `d`, so the chart
is undefined. C: the theta inverse has Jacobian `1/(1-e)`, unbounded at apoapsis. The replacement is a forward statement only
for `sigma <= sigma_F d`, and an inverse statement `(I)` mapping a fixed-width chart tube into a d-free relative Cartesian tube.
`(I)` is what D1 and S4a use. In the absolute Cartesian tube `s = 1` for all variables, not `s = 0`. The consumer
[r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md) is satisfied only through this correction.
The symbol `beta0` has two meanings: the d-free leaf's `beta0 = 0` is only the d-slope of its sup-norm induction constants and
tube; the contract's `C^9` power is `beta0 = 9`, because the tau/theta chart Cauchy radii are of order `d`. Downstream must use
`beta0 = 9`, `beta1 = 0`, `b0 = 36`; the d-free leaf's `0` would wrongly give `b0 = 27`. The p0 ledger needs only `b1 = 0`.
J8 (closed `C_s` recursion) is still a hand join; kappa = 6 is a safe upper bound on the lambda row only, and the claim that the
h21 bound stays `p^(n-29)` rather than `p^(n-30)` is unshown. S4a bypasses the c9 leaf but does not settle it.

**Strict closure: no.** Hypothesis S is not what the saturated-tube leaf proves. S1 asks that the per-coordinate relative
polydisc union `T_tau` be `g_t`-invariant with the same outer centre; S2 asks for nested Cauchy on `T_tau(c)` with radii
`delta a_x(c)`, same centre. The saturated-tube leaf gives only `S_sigma` inside `T_(C sigma)`, with a Hermitian norm and a
possibly different inner centre. The repair is a one-line reverse-time Gronwall (`g_-t = g_(2 pi - t)`), run on the saturated
tube with inner widths `a_q/C`, `a_u/C` and `sigma` starting at `delta0/C`. It keeps constants d-free but is not written out.
D1 has no `V'` width; the induction's `c_m|y|^-1/2` is harmless only because `Psi` has no `V'` dependence, a join. `C_F`,
`C_I`, `sigma_F`, `sigma_I` are named but not collected. The J3 Lambda band on `K` is unproved (only `Lambda >= sqrt(K)/2` on
the arc is read); J1 (chart identity with h21/h41) and J4 (inner chart, `c = k.m`) are reads. Textbook facts (identity theorem,
principal root, polydisc Cauchy) are not read. No k1 leaf has a second-agent check.

**Obligations.** (1) Write the S1/S2 repair with the reverse-time argument and start `delta0/C`. (2) Collect `C_F`, `C_I`,
`sigma_F`, `sigma_I` and state the corrected chart with them. (3) Prove the J3 band on `K`. (4) Re-read J1 and write J4.
(5) Show D1's higher `d_p^m` and mixed `d_p`-with-`q` derivatives, or state why the induction does not need them. (6) Settle J8,
the kappa sharpness and the extra `p` power. (7) Show `K` is nonempty; the exact arc inclusion is Lemma A of the normal-form
leaf, read not checked. (8) Obtain a second-agent check of every k1 leaf.
## k2: the d-uniform graph and the shear chart
| Leaf | Status | What it supplies |
|---|---|---|
| [exp-threshold-arithmetic](r3-k2-graph-exp-threshold-arithmetic.md) | conditional | exponent arithmetic for the floor |
| [shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md) | hand proved | `Psi` a `C^5` diffeomorphism, `|phi| <= 2.1 M N <= 1/4` |
| [twist-size-five-derivatives](r3-k2-graph-twist-size-five-derivatives.md) | conditional | `M_tw <= C p^-3 d^-3/2` given J1 |
| [faa-di-bruno](r3-k2-graph-faa-di-bruno-exponent-improvement.md) | hand proved, 3 sorries | `q = 4`, not 32 |
| [decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md) | reduced | area plus zero flux replaces the relative hypothesis |
| [obstruction-below-exp](r3-k2-graph-obstruction-d-below-exp-threshold.md) | conditional | relative hypothesis fails below `exp(-a/p^3)` |
| [hyperbolic-m-ends](r3-k2-graph-hyperbolic-m-ends-d-range-check.md) | reduced | C^4 case from E1 to E3 if `a < 2c0/29` |
| [exp-small-drift](r3-k2-graph-exp-small-drift-in-nf-chart.md) | reduced | E1, E2, E3 open |
| [nf-chart-bounds](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) | conditional | d-free normal-form bounds on CH-lambda |

**Conditional content.** The old shear chart is refuted as posed. The round-2 section 7 model satisfies shear plus `K p^J` in
`C^5` and has `|phi| > 1/4`. That model is not area preserving: for `e2 = eps sin 2 pi lambda` the `(2,2)` Jacobian entry is 1,
so `det = 1 - 2 pi eps omega0' cos`. In the area-preserving class the refutation is a constant drift with nonzero flux. For
exact, zero-flux maps the relative hypothesis is automatic: `M sup|e2| <= 0.037 < 1/12` under `N <= 1/(60 kappa + 60)` and
`delta <= 1/(25 kappa)`. The replacement is Lemma D: area plus zero flux gives the `C^1` chart from an absolute bound on `N`.
Lemma F and Lemma C are sound; the worst corner is about 0.229. Faa di Bruno with `q = 4` is sound at spot check; the C^4
threshold is `beta > 6a` (or `48a` with the crude 32).

**Corrections.** The round-2 shear leaf's section 7 Jacobian is wrong. The decision leaf's section 8 and docstring still say
`C4 M^32 ||e||_C4` is the only proved route; the Faa leaf proves `q = 4`, so that text is stale. The obstruction leaf's `(L)` is
an unproved, source-less lower bound on the true drift. It gives a conditional necessary threshold `2b0/5` (or `2b0/3` in j
units) for the old relative-hypothesis method only. At `a >= 2b0/5`, `(L)` is incompatible with the flux route's upper bound, so
`2b0/5` must not be read as a bound on the new route. Its `b0` is not identified with the drift leaf's `c0`/`b0`.

**Strict closure: no.** Two conditional routes remain. Route A uses E1, E2, E3 and CH-lambda: the drift rate is
`beta = c0 - 17a/2`, and `a < 2c0/29` makes `beta > 6a`. Route B uses J-area, J-flux and an absolute `N <= 1/420`, with
J-twist for `kappa <= 6`; it does not need exponential smallness for (a) to (c), but J-flux is known only on `|r| <= 3/2`, and
(d)/Herman still needs exponential smallness or the open twist-free `C^4` sublemma. No leaf is unconditional about the real map.

**Obligations.** (1) E1, E2, E3, including the section patch and the `d^-17/2` loss. (2) CH-lambda and the arc-field strip.
(3) J-area and the range of J-flux. (4) J1 with `sigma = 0`, I2, CMP-lambda-row, ORBIT-IN-X. (5) The invariant graph h41/J5,
`N >= max(M+7, J+65)`, d-uniform. (6) Close the twist-free `C^4` bound or use an exponentially small `C^5` error. (7) For H6,
prove S4(EXCL), the d-uniform graph construction for `exp(-a/p^3) <= d <= d0`; this is not proved.
## k3: the twist error, one chart or two
| Leaf | Status | What it supplies |
|---|---|---|
| [chart-split](r3-k3-twist-chart-split.md) | conditional | centred `O(p^4)`; physical `O(p^4/d)` only for `d >= C p^4` |
| [N185-3](r3-k3-twist-N185-3-smooth-slow-flow.md) | conditional | smooth slow flow through `W = 0` |
| [N185-4](r3-k3-twist-N185-4-all-orders.md) | conditional | energy root to all orders |
| [C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md) | reduced | `C^8` return time, four sorries |
| [band-recentering](r3-k3-twist-band-recentering.md) | reduced | chart translation and slope algebra |
| [frame-term](r3-k3-twist-frame-term.md) | reduced | frame and apsidal cancellation |
| [shift-order-p4](r3-k3-twist-shift-order-p4.md) | conditional, gap | exact `p^4` shift; sign conventions open |
| [leaf-edit-list](r3-k3-twist-leaf-edit-list.md) | reduced | line-by-line re-basing list |

**Conditional content.** The round-2 disagreement `O(p^4 + p^2 d)` or `O(p^4/d)` is a chart dichotomy. In the centred chart,
against the exact prefactors, the differentiated error is `O(p^4)`, with constants free of `p` and `d` for every `0 < d <= d0`.
Against `Omega_0(t)` the value error is `O(p^4 + p^2(d + eta))`, and the differentiated error is `O(p^4 + p^2 d)`; the `p^2 d` is
the j-derivative of the exact prefactor. In the physical chart `t_B = D_B = -rho B_phys/p^2`, the shift is `D_B - D(t) = p^4
Theta`, with `Theta = gamma W0^3/(2q0)(1+O(p))` and `Theta >= theta_m > 0` at a periapsis section. Hence `x = p^4 Theta/D` is
comparable to `p^4/d`, the error is `O(p^4/d)`, and it is attained. But this chart is valid only for `d >= C p^4`; below
`d < p^4 theta_m/12` the physical band maps to centred `t < 0`, so the physical chart is not a chart on the H6 band at all.

**Consequences and corrections.** H64 uses the centred `j`, so the `d <= p^4` branch is not taken and the twist survives down
to `exp(-a/p^3)`. The width exponent needs `a(B - 3/2) < b0` in addition to note 185's `a(B + J + 10) < b0`. The physical-chart
statements in h41 (B), the contract C0/REM_C8, the p0 ledger entries (i)/(ii-b), and TWIST-ERR do not reach H6 below `d ~ p^4`.
They must be re-based on the centred `t`, not merely relabelled; labelling leaves `exp(-a/p^3) <= d < C0 p^4` with no p0 ledger.
Also corrected: first-pass claims that the chart is non-monotone below `p^4`, that `t_B <= 0` at `t = d`, that `p^3 d^-1/2` is a
term in `T`, that `delta` is exactly `p^4`, and that the frame error is `O(p^7 xi^2)`. N185-3's `z' = p^3 g_z` is false for the
`v` row.

**Strict closure: no.** The pivot is whether a correction in N185-3, N185-4 or ETA_SMOOTH can carry a `1/W` (`xi^-1`) pole.
Note 185 section 3 asserts there is none, but this is not rederived. If one exists, the centred error becomes `O(p^4/d)` and the
dichotomy changes. Every leaf has named sorries or read-only joins. U-A, CHG, CHART, RATES, KIN, FLOW, FRAME-LON, IFT and G6
are read from hand notes, not rederived. Shift-order's own J-chart gap is superseded by chart-split section 2 only given CHG;
the shift-order leaf is unedited and still lists it open.

**Obligations.** (1) Prove no negative power of `xi` in any correction, or find the pole and redo the split. (2) Prove U-A and
CHG. (3) Finish `C8-centred-return-time`: SLOW, N185-4, ETA_SMOOTH, G6. (4) Finish the frame term: H22-RATES, C-BAND,
UNIFORM-E, NF-FRAME. (5) Re-base the p0 ledger, contract C0/REM_C8, h64 width choice and TWIST-ERR on the centred chart.
(6) Settle the sign conventions of `U` and `e0^2` in shift-order. (7) Write H41-rest. (8) Apply the edit list; the parents
are frozen and still carry the physical-chart forms.
## k4: the barrier object after the physical-C refutation
| Leaf | Status | What it supplies |
|---|---|---|
| [definition](r3-k4-cnew-definition.md) | reduced, 6 sorries | `C*` explicit; task's `C_new = C* + R`, `R` weight 12 |
| [section-shift](r3-k4-cnew-section-shift.md) | conditional, 5 sorries | `C_old - C*` at sections; `C_old` refuted |
| [hamilton-rows](r3-k4-cnew-hamilton-rows.md) | checker gap | covariance exact; rows 1 and 2 not derived |
| [rows](r3-k4-cnew-rows.md) | reduced, 3 sorries | rows 3 and 4; row 4 not uniform in `v` |
| [cov-rows34](r3-k4-cnew-cov-rows34.md) | conditional, 1 sorry | rows 3 and 4 label covariance |
| [cov-p4-table](r3-k4-cnew-cov-p4-table.md) | conditional, 2 sorries | potential p^4 table for all `n >= 2` |
| [per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md) | conditional, 7 assumptions | monotonicity from the rows hypothesis |
| [h3-transfer](r3-k4-cnew-h3-transfer.md) | reduced, 5 sorries | H33 transfer at fixed `d` |
| [h4-pullback](r3-k4-cnew-h4-pullback.md) | reduced, 4 sorries | route B, two-end pullback |
| [audit-uses](r3-k4-cnew-audit-uses.md) | reduced, 3 sorries | class A/B/C reading table |

**Conditional content.** The barrier function is `C* := C(|L|, H)` in the normal-form coordinates of note 183 (1). The task's
`C_new := C_old o Phi - {C,G}` is `C* + R`, where `R = -(rho + C*/H)(t - {H,G}) + t^2 M/(2 rho H^2 (H+t))`, `t = H o Phi - H`,
`M = |L|^2 - 1`; `R` has weight 12 and `||R|| = O(p^12)` given S-H. At sections `C_old - C* = (3 nu sqrt(K)/8) W^3 p^7 cos 2
lambda (1+O(p)) + O(p^8)`, and `O(p^6)` between sections, so `v_old - v* = O(p^5)` at sections and `O(p^4)` between. The claim
`dC/dtheta = O(p^5)` at `y = 0` is **false for the physical `C_old`**; its oscillating part is `(3 nu/4) W p^4 sin 2 lambda`. It
is true only for `C*`/`C_new`. Rows: `D0 u1 = 2u2 + w Y1/4 + O(p)`, `D0 u2 = 3u1 + O(p)`, `D0 phi = p^2 v + O(p^3)`,
`D0 C* = p^4 [T + O(p)]`, with `T = 5 nu X Y1/16 + 15(1 - 3 nu) X Y1/32 - w X u2/4 = Lambda X Y1` on the graph and
`Lambda = (15 - 35 nu + w^2)/32 >= 25/128`. The `O(p)` constant in row 4 depends on `d` and on a bound `V` of `|v|`, through the
computed term `p v Theta`, `Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1`; row 4 is not uniform in `v`. Rows 1 to 4 and `T` are
label-covariant under `(u1,u2,w) -> (-u1,-u2,-w)`, conditionally on the normal form being label-natural. `v* = (C* - sigma p)/p^2`
is strictly per-circuit monotone when `Lambda |X Y1| >= 2 M_r p`; `v_old` is not monotone per circuit. H33 transfers to `C*` with
constants `M1 + eta`, `M2 + eta`; `D0 C_old` costs another term. H4/H5 run in the new coordinates and pull back only the two
traverse ends, so the pullback adds no ceiling on `d = p^s`, conditional on J-xi, J-tide, J-conj and J-far.

**Corrections and bookkeeping.** The leaves use `C_new` in two senses. The reconciliation must adopt `C*` for the coordinate
function and state which object each H3/H4 leaf uses. The rows leaf corrects row 4: the frame factor `kappa = 1 + p v/sigma`
yields the nonzero `p v Theta` term, so row 4 is not uniform over `|c| <= c_bar p`. h3-transfer cites a nonexistent sorry
`S-rem` and uses `K0` for the `R` bound; the definition uses S-H and `K_R`, though only the power `p^12` matters. Definition
section 8's `D0 C_new = p^4[T + pT_1 + ...]` with remainder `O(p^9)` should refer to `D0 R`; the row is `p^4[T + O(p)]`. ROUND3
records hamilton-rows as conditional, but the leaf header and checker say gap. The `r2-g5-label-covariance` sorry is not
independently open: its premise (row 1 = `dU/du2`) follows for `c = 0` from the w-sign derivation given J1, J2, J3. No single
leaf states that composition, so it is conditional, not closed.

**Strict closure: no.** No original k4 obligation is closed. Every dynamical claim rests on a named sorry or read join.
hamilton-rows is a genuine checker gap. The H3 transfer is fixed-`d`, because h332 declines d-uniform constants. The H4
pullback's task test `d >= K'' p^4` is refuted on units: `p^5` against `d p^2` needs `d >= p^3`, and in v-units `p^5 <= d`, i.e.
`s < 5`; h44's tube `2 p^M` with `M > 12` cannot be pulled back.

**Obligations.** (1) S-lie, S-K, S-H, S-p, S-D0, S-ecc. (2) S-torque, S-ripple, S-other, S-spin, S-cross; fix the orientation
`eps = -1`. (3) Derive rows 1 and 2 from the Hamiltonian for general `c`, including the `O(p)` freezing and frame terms.
(4) Prove rows 3 and 4 on `B(d,V)`, with constants depending on `d` and `V`, and exclude cancellation of `p v Theta`. (5) Prove
the normal form is label-natural and check the all-`n` potential table. (6) Prove `(R)` and per-circuit monotonicity. (7) S-avg,
S-rem, S-shift, S-dir, J23. (8) J-xi, J-tide, J-conj, J-far. (9) Apply the audit rewrites to h331, h332, h64, h41 to h44 and h5.
(10) Fix the bookkeeping above.
## k5: the tie sign and the repair of note 187
| Leaf | Status | What it supplies |
|---|---|---|
| [single-convention](r3-k5-tie-single-convention-derivation.md) | conditional | `kappa_-/kappa_+ = (-1)^n q`; rows add on Sigma |
| [reality-parity](r3-k5-tie-reality-parity-principle.md) | conditional | `J_-p = J_p` at a symmetric launch |
| [exact-finite-model](r3-k5-tie-exact-finite-model-check.md) | conditional, gap | `Q(i)` model evidence only |
| [n1-zero](r3-k5-tie-n1-zero-order-six-audit.md) | conditional | order-six term survives `N1 = 0` |
| [wieferich](r3-k5-tie-wieferich-per-prime-audit.md) | conditional | per-prime radial scalar `kappa_p e_1(t^p)` |
| [radial-scalar](r3-k5-tie-radial-scalar-frobenius-join.md) | conditional | Frobenius shape on five read joins |
| [pole-comparison](r3-k5-tie-pole-comparison-on-G-eq-F.md) | conditional | characteristic-0 proof on `G = F` |
| [a-a-b1](r3-k5-tie-a-a-b1-leading-scalars.md) | conditional refutation, check cancelled | `A_a` scalar is 0 mod `p` |
| [ub-excluded](r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten.md) | conditional | `U_b` outside note 187's hypotheses |
| [cancel-branch](r3-k5-tie-cancel-branch-next-order.md) | reduced | no survivor below difference 7 |

**Conditional content.** Two independent derivations agree that the signed-time branches merge with the same sign on Sigma.
The single-convention leaf uses `(-1/(s i))^n = (s i)^n`, so `kappa_-/kappa_+ = (-1)^n q`; on Sigma `q = 1`, and the read count
J3 (`n = k`) makes every row add. The reality-parity leaf avoids the count: the clock is T-even and rotation-invariant, so
`J_-p = J_p o T`; at a symmetric launch `T x0 = g x0`, hence `J_-p = J_p`, and reality makes the pair `2 J_p`. Both rest on
readings and named sorries. The exact `Q(i)` model reproduces "add" for `p` in {5,7,11,13} and `j <= 6`, but it is evidence
only: rows exist only in model B read from note 181, the `G^p R^-2p` prefactor is an addition, H1 is not derived from notes
124/126, and the radial phase is not computed.

For `N1 = 0`, the order-six term is `T = 8 n l A u(1-u^2)/R^5`, with a nonzero fifth-order pole `n l N2/(4i)` at both
`u = +-i`. The order-six contradiction survives for any radial multiple, including zero, and under both relative-sign readings.
The residual steps are J1 (the list of first-order-six functions), S2 (a finite Taylor-derivative functional annihilating the
lower span and not `T`, plus mod-`p` persistence), and `B_1` nonzero (proved in r2, conditional on its join 3). The a-a-b1
result makes the S3 mention of `A_a` stale: the `A_a` scalar is 0 mod `p` for `a >= 1`, so no `A_a` occurs at any difference up
to six. That check was cancelled, so it is unverified.

For Wieferich primes, the radial scalar is exactly `kappa_p e_1(t^p)` at a selected prime. It is present at difference exactly 5,
or absent below `5 + p/l`. One selected prime suffices; no infinitude of non-Wieferich primes is used. The genuine gap is J4:
the order of choosing the arc and the prime (Q-fixed versus Q-circular). J6 (finite equations lift at `p_j`) and the
mean-quadrupole ideal ID are read; ID is the one real gap in the count. Pole comparison on `G = F` is a complete
characteristic-0 hand proof given textbook S1, S2 and the Sigma identity, so a nonzero row-one or row-two scalar makes the tie
impossible. The transfer to `F_p` is read, not proved, and `c1, c2` not both zero is only quoted from note 181.

**Corrections and refutations to carry.** The round-2 false "`c_+ - c_-` nonzero at all large primes" is replaced by the
per-prime dichotomy. The false quantitative `U_b` bound is replaced by: `U_b = {n^2 = l^2, N2 = 0}` has `x = 0` and is outside
note 187's hypotheses; `max(|P+|,|P-|) >= m^4/2` on 187's family; and the order-ten bound `max(|P+-|,|Q10+-|) >=
min(t^2/2, 3t^3/2)` on `|nl| >= t` is algebra only. `Q10` is not shown to be a pole obstruction, so the parent `U_b` case stays
open. In the cancel branch the order-six pole is `16 i A n l = 0` on Sigma; the first survivor is at difference at least 7.
Degenerate launches stay open: `U_a` (`nl -> 0`, with `A'` and `c_- = -c_+(1+O(nl))` missing), `U_c` (low-spin plunge), exact
spin tracking, and the distance floor on the surviving bounded set.

Reporting inconsistencies must not be propagated. ROUND3 line 173 says the order-ten row is an obstruction near `U_b`; the ub
leaf says part (b) is reduced and not shown to be an obstruction. ROUND3 marks a-a-b1 "refuted" although it is a conditional
refutation whose check was cancelled. The ub leaf calls V4 open although the k9 second pass has no sorry. The n1 S3/A_a remark
is stale.

**Strict closure: no.** The tie is conditional. `J_-p = J_p` depends on reads T, K, Id, K2, W and the sorry I (row
independence); the single-convention route depends on the read count J3. No program checks these joins. The radial row doubling
is not reconciled with the exact model's statement that the radial row "cannot be called added" until the phase is rederived.
Note 187 is not repaired. `U_a`, `U_b` order ten, `U_c`, the near-coincident quadratics and a `1/|nl|` descent remain open.

**Obligations.** (1) Prove the row-independence sorry I and the reads behind `J_-p = J_p`, or prove the J3 count. (2) Reconcile
the radial row doubling with the exact model's imaginary scalar. (3) Prove J4, J6 and ID. (4) Transfer pole comparison to
`F_p` and prove `c1, c2` not both zero from note 181. (5) Prove S2 and `B_1`, and verify the cancelled a-a-b1 check.
(6) Prove the order-ten obstruction or record it open. (7) Handle `U_a`, `U_c`, the near-coincident quadratics, exact spin
tracking and the distance floor. (8) Rewrite note 187: radial column `kappa_p e_1(t^p)` and possibly zero; "selected prime
outside B(A)"; order-six radial two-case; no `A_a` below difference 7; radial as a possibly zero multiple of `phi`.
## k6: Herman's theorem and the corrected constants
| Leaf | Status | What it supplies |
|---|---|---|
| [constants-rewrite](r3-k6-herman-constants-rewrite.md) | reduced | pair `(5, 0.154)`, threshold `5/16`; three sorries |
| [theorem-hypothesis](r3-k6-herman-theorem-hypothesis-lambda-mu.md) | reduced | `mu = 0`; `lambda = 1` at the graph only |
| [topology-sources](r3-k6-herman-topology-sources.md) | conditional | seven topology facts, references checked |
| [c4-estimates](r3-k6-herman-c4-estimates-explicit.md) | conditional | four hand inductions |
| [flux-zero-slice](r3-k6-herman-flux-zero-slice.md) | conditional | flux zero from CH (J6) and a unit join |
| [intersection-property](r3-k6-herman-intersection-property-on-band.md) | conditional | six named sorries |
| [d-uniformity](r3-k6-herman-d-uniformity.md) | reduced | seven sorries; window `nu = p^3 d^3/2 <= m/16` |
| [conclusion-transport](r3-k6-herman-conclusion-transport.md) | reduced | four note-184 readings, `O_d` |
| [p-formulas-valid](r3-k6-herman-p-formulas-valid.md) | reduced | formulas match Herman VII 1 to 11.11 |
| [qualitative-suffices](r3-k6-herman-qualitative-suffices.md) | conditional | any threshold suffices qualitatively |

**Conditional content.** The printed proof of Herman 10.3 and the chain 11.8/11.9 was read and rederived for the lambda-free
case. The licensed pair is `(c1, C2) = (5, 0.154)` with threshold `5 Gamma^2 = 5/16` at `Gamma = 1/4`. The requested
`(5.8, 0.081)` with threshold `29/80` is **not licensed**. A.1 and A.2 use formula (15), which requires `lambda = 1` on every
`psi_1` of the Schauder set `K_x`, not only at an invariant graph. For `phi = 0` and non-constant `psi_1`, `lambda(psi_1) < 1`
strictly, so (15) is unavailable off an invariant graph. A continuation/Leray-Schauder repair fails because every `C^2`
neighbourhood of `K_x` reaches the top level. The maximum licensed threshold is `5/16` with `(5, 0.154)`; a posteriori at the
solution the size improves to about `0.0835`. `29/80` is open only if statement L is proved, and L is false as a general claim
about the Schauder map. `mu = 0` follows from the intersection property and `lambda = 1` at the invariant graph, both by hand.
No area form is needed, only the intersection property. COV is proved from path lifting; CL is unnecessary and dropped.

**Corrections.** `h43` still states the refuted `14/0.097` and `7/8`, the graph bound `0.0081`, `delta/Gamma >= 0.123`, and the
wrong source "Asterisque 103-104". It must read threshold `5/16` (`29/80` only with L), pair `(5, 0.154)`, `delta/gamma` with
`gamma` the Markoff constant, and `|r| <= 0.0046` (in fact `<= 0.0023`). Its program theorems carry the same stale values. The
`C^4` estimates need three corrections: the inverse bound is `||Psi^-1 - id|| <= m0 + C'(M)`, not `||Psi^-1|| <= C'(M)`; the
single `p^-3` sits in `phi = r_+ - r`, not in `psi`; and `C^4` of `T` needs `W` in `C^4` only. The four inductions on the order
are hand proofs, not machine-checked. The ratio is `delta/gamma`, not `delta/Gamma`. `lambda` is the inner mean longitude.

**Strict closure: no.** Herman 144 VII.11.3 is licensed only in the lambda-free form. Its existence step still quotes [H,IX]
and [H,II-III] from Herman, Publ. IHES 49 (1979), which no leaf read. The printed 11.3 gives no proof of uniqueness of
`(mu, psi)`. The a posteriori `lambda = 1` argument rests on a reading of 10.6 that one leaf says it read and another says it
did not. Flux zero is not unconditional: Lemma FZ proves it from FZQ and RD5, unproved d-uniform inputs; flux-zero-slice's unit
join J1 is unchecked; Proof 2 needs hypothesis (C), whose proof body was not read. The intersection property carries six named
sorries. d-uniformity is reduced. The transport uses `O_d` constants, so it is not d-uniform. The barrier endpoint is delegated
to k8 and is conditional on H-N2 and H-graph.

**Obligations.** (1) Read Herman's proof, or a second complete source, including [H,IX] and [H,II-III], and prove uniqueness of
`(mu, psi)`. (2) Discharge the a posteriori `lambda = 1` step and `mu = 0`. (3) Prove flux zero: FZQ and RD5, or hypothesis (C).
(4) Prove the intersection property's AP, PER, ANN and J-reg. (5) Extract SUP_lam from note 185(6), with the S4 graph-gap loss,
and settle RD5, FZQ and I2. (6) Prove the four transport readings S, R, E1, E2, with d-free constants. (7) Rewrite h43 and its
program. (8) Read the proofs behind the topology sources. (9) Close H-N2 and H-graph for the barrier endpoint.
## k7: the clock lemma and the inner floor
| Leaf | Status | Program sorries |
|---|---|---|
| [duhamel](r3-k7-clock-duhamel.md) | conditional | 1 named |
| [integrated-twice](r3-k7-clock-integrated-twice.md) | conditional | 2 |
| [turn-integrals](r3-k7-clock-turn-integrals.md) | conditional | 4 |
| [regularised-ode](r3-k7-clock-regularised-ode.md) | conditional | 4 in one group |
| [tide-field-bound](r3-k7-clock-tide-field-bound.md) | conditional | 3 in one group |
| [energy-drift](r3-k7-clock-energy-drift.md) | conditional | 1 |
| [continuation](r3-k7-clock-continuation.md) | reduced | 8 assembly plus imported |
| [anchor-hit-test](r3-k7-clock-anchor-hit-test.md) | reduced | 1 named (hit test 3*) |
| [eccentricity-window](r3-k7-clock-eccentricity-window.md) | conditional | 2 |
| [apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) | conditional refutation | 3 |
| [inner-floor-assembly](r3-k7-clock-inner-floor-assembly.md) | conditional | 0, but A1 and A2 are givens |

**Conditional content.** The calculus leaves have complete hand proofs: Duhamel; the integrated-twice identity and bound; the
turn integrals (i) to (iv); the regularised ODE `r_tautau + r = 1 + f`, with `f = (1-rho)r + rB` and `B = q.T`; the tide bound
`|T| <= 2 gamma r/D^3` under the segment hypothesis; the energy drift `eps' = u.T` and its 19.9-unit bound; and the windowed
eccentricity form. The inner-floor assembly is sorry-free and its three-case cover and constants are program-checked. The
anchor unit conversion is checked: `theta = 157 a lambda`, `2512 = 157 * 16`, `C0 = 321536 gamma/c1^3`, and the energy floor
holds for every `theta >= 0`. The continuation correction is `T* > 2 pi` strictly.

The hit test `(3*)` is still a named sorry, reduced to the clock continuation. The continuation is true but reduced: the four
calculus leaves do not entail it literally. Four further calculus steps are in no leaf: `t(tau) = int_0^tau r` by FTC; the
bound `|int f(z) sin(tau-z) dz| <= M int_0^tau |sin|`; continuity of `f` and `T* > 0`; and `cos^2 + sin^2 = 1`. S3 (the
bootstrap) enters as hypothesis J1 and was not audited. The inner-floor assembly's A1 (anchor periapsis bound) and A2 (drift) are
`given`, not proved there.

**Corrections and a refutation to carry.** The unconditional "`e <= C_e p^2` at every time of a short safe prefix" is **false**
for `0 < b0 < min(eta, lambda/2)`. The apoapsis counterexample has a sequence `p_n -> 0` with h12's data, `R = kappa
theta^2/p_n^2`, `theta -> 1`, `-rho B/p_n^2 = b/theta^2`, `0 < b0 < b < min(eta, lambda/2)`, a safe prefix `[0,4]`, and
`e(0) = 1/2` exactly. Hence h14 and h311 must use the window clause. The window clause cannot be dropped. The round-2
refutations of "`tau1 = 40`" and of "`min(0,w0)` covers the reversed window" stand. The tide bound's endpoints-only version is
unsettled and not needed. Note 89 statement (2), section 3 (small-floor lifted-angle clock) and section 5's general `a`-bound
are untouched by round 3.

**Strict closure: no, but this is the nearest core.** The calculus hand proofs are complete as mathematics, but chemlean has no
integrals or derivatives, so every program carries named sorries. The hit-test and continuation layers are reductions. S3 is
unaudited. A1 and A2 are unproved. By the strict rule this is not closure.

**Obligations.** (1) Prove `(3*)` in axis units, or discharge its reduction to the continuation. (2) Write the four continuation
assembly steps and audit S3. (3) Machine-check the calculus, or record that the hand proofs are the proof and the programs cannot
carry them. (4) Prove A1 and A2. (5) Put the window clause into h14 and h311, and check rates and units. (6) Re-derive note 89
(2), section 3 and section 5 if "close note 89" is read literally. (7) Supply the segment hypothesis for the tide bound.
## k8: topology, Jordan and Schoenflies
| Leaf | Status | What it supplies |
|---|---|---|
| [graph-separation](r3-k8-topology-graph-separation.md) | hand proved, 4 sorries | a graph over the circle separates the cylinder |
| [local-barrier](r3-k8-topology-local-barrier.md) | conditional, 4 joins | local barrier from T1 to T3 |
| [invariance-of-domain](r3-k8-topology-invariance-of-domain-and-bookkeeping.md) | conditional, 1 sorry | invariance of domain, read from memory |
| [essential-jordan](r3-k8-topology-essential-jordan-separates-cylinder.md) | conditional | essential Jordan separates the cylinder |
| [smooth-jordan-mod2](r3-k8-topology-smooth-jordan-mod2.md) | conditional | `C-infinity` smooth Jordan route |
| [audit-global-extension](r3-k8-topology-audit-global-extension.md) | reduced, 5 sorries | no Jordan or Schoenflies on the path |
| [two-curves-three-components](r3-k8-topology-two-curves-three-components.md) | conditional | three-component region fact |
| [schoenflies-source-and-collar](r3-k8-topology-schoenflies-source-and-collar.md) | conditional | Thomassen 2.12 and 3.1 as page images |

**Conditional content.** On the h5/G3 path, the audit replaces the Jordan/Schoenflies/invariance-of-domain extension of the band
map by three steps. First, h41's base map `f = id + b` is a global homeomorphism of the cylinder via Banach. Second, a graph over
the circle separates the cylinder (`T1` to `T3`). Third, the IVT closes the barrier. Bounded T-displacement replaces end
preservation, and the step bound S is not needed for the barrier. On the G4 path, Herman 11.3's translated graph plus Lemma G
(`mu = 0` from exactness on graph loops and a one-sign density) replace the intersection property, smoothing,
region-between-curves and Stokes. Neither route is unconditional. Graph separation is the one genuinely completed topological
argument, modulo `T1` to `T3`.

**Corrections and stale text.** The local-barrier J5 says the graph-separation leaf has no `.md`; it exists. The Schoenflies
leaf and program say Hatcher 2B.3 invariance of domain was "read by" the invariance leaf; that leaf says "From memory, NOT
READ. The number 2B.3 is unchecked." `h43` still uses `c1 = 14`, `C2 = 0.097` and threshold `7/8`, which the second-source leaf
shows is Herman's A.1, valid only for `phi` periodic in `r`; the general case needs `5.8/0.081` with the intersection property,
or `5/0.154` without. `h42-area-density` still lists J3 as a separate join although round 2 said it follows from exactness.
None of the audit's "edits to be made elsewhere" (h5 Z4/F3, h44 C1 and section 5, h43 (e), h42 join lists, ROUND2) is applied.

**Strict closure: no.** Banach existence for `x -> y - b(x)` is a sorry. `Q1/R1`, that `f = G` on the band and `Lip b < 1` on
the whole extended cylinder, is a read join; the twist part `|d_T R| <= C_R p^9` has `C_R` depending on `d`, and
`O(p^4 + p^2 d)` versus `O(p^4/d)` is not uniform down to `exp(-a/p^3)`. Graph separation carries four sorries and `T1` to `T3`
are not proved; the h43 use needs `H-N2`, a read join. Herman 11.3 is a sorry. Exactness on graph loops is conditional on h42
and only on `|r| <= 3/2`. The one-sign density is conditional on note 184 section 4 and reads. Invariance of domain was never
read. Essential Jordan and Mayer-Vietoris are statement-level only. The Schoenflies and smooth Jordan routes are conditional.
The shear-chart route that once supplied the degree-one lift is refuted as posed for all `d >= exp(-a/p^3)`.

**Obligations.** (1) Prove Banach existence. (2) Prove `f = G` on the band and the d-uniform `Lip b < 1` bound. (3) Prove
`T1` to `T3` and close the four graph-separation sorries. (4) Prove or cite-read the essential Jordan, winding,
Mayer-Vietoris and invariance-of-domain facts. (5) Prove `H-N2` and `H-graph` for the barrier endpoint. (6) Read the proofs
behind Thomassen and the smooth Jordan route. (7) Prove exactness on graph loops over the needed range, and the one-sign
density. (8) Apply the audit's edits to the parent leaves. (9) Rewrite h43's constants.
## k9: the degenerate sets U_b and U_c
| Leaf | Status | What it supplies |
|---|---|---|
| [lucas-drop](r3-k9-uc-ub-lucas-drop-J3-proof.md) | proved | `P_l = P_(p-1-l)` mod `p` for every odd prime |
| [V4](r3-k9-uc-ub-v4-outer-bracket-rule.md) | conditional, no sorry, reads R1 to R5 | `b = 0, x = 0, d > 0` rows vanish |
| [order-eight-nine](r3-k9-uc-ub-order-eight-nine-rows.md) | refuted/gap | order eight clean; order nine conditional |
| [order-ten-pole](r3-k9-uc-ub-order-ten-pole-not-in-span.md) | reduced, 4 gaps | top pole not in span not proved |
| [order-ten-row](r3-k9-uc-ub-order-ten-row-J5.md) | reduced, 4 sorries | row derived, not shown to obstruct |
| [near-exact-test](r3-k9-uc-uc-near-exact-test-and-statement.md) | reduced, 5 sorries | HIT1 decided off exceptional sets |
| [escape](r3-k9-uc-uc-escape-open-set-and-refutation.md) | conditional | open escape set given kick lemma H |
| [fall](r3-k9-uc-uc-fall-tracks-kepler.md) | conditional | corrected Kepler fall for `P >= 3e4` |
| [kick](r3-k9-uc-uc-kick-formula-and-sign.md) | reduced, 4 sorries | first-order kick only |
| [P0](r3-k9-uc-uc-p0-threshold-computation.md) | reduced, 3 sorries | no certified `P0`; floats only |

**Conditional content.** V4 is the strongest result: `b = 0`, `x = 0`, `d > 0` implies the row is zero, with no sorry,
conditional on reads R1 to R5 of note 129's series and budget. The Legendre drop with sign `+1` and Lucas for every odd prime
are proved. The order-ten single-tide algebra is correct: `F10`, the scalar `M_(p+4)`, `Q10+- = -4 n^4 N1` on `U_b`, and the
`R^-9` coefficient `105 c M_(p+4) n^4 N1`, given the series reads. At `Delta = 8` no `a = 0` row has a fixed nonzero scalar;
all unknowns zero satisfies the equation. The `U_c` point-mass formulas, the trapping Lemma A and the openness Lemma B are real
results.

**Corrections and refutations to carry.** V4's consequence "(C) at `Delta = 7`, `a = 0` exactly R7a and R7b" is **stale**. The
third pass finds `O7 = (r = 2, L = p-1, loss = 0, x = 0, d = 0)` at `Delta = 7` with pole 5. V1's even-tide assumption omitted
it. V4 survives; "order seven is empty" does not. The order-ten row is derived but is **not an obstruction**: at the same
t-degree its order `N(j)+4` equals `N(j+1)+1`, and the highest equation there is the order-seven equation for `j+1`; the R7c and
O7 scalars must vanish mod `p` one by one before the Q10 equation exists. The order-ten-pole leaf still calls V4 "a tree model
that is itself a sorry"; that is stale relative to the second-pass V4. The `U_c` fixed-`P0` near/mid split is **refuted as
worded**: `P0` is a function `P0(mu, S)` of the inner floor margin and of prograde/retrograde sense. Float evidence gives `P0`
about 11.9 at `S = 200`, 12.1 at 400, 12.3 at 800, between 12 and 13 at 1600, prograde; at most 5 retrograde. The literal
Kepler-fall claim that the osculating outer `B`, `a` and `1-e` stay within relative `O(P^-2)` is false or unproved: the
osculating `B` moves by `O(P^-3)` absolute. "No hit in the window implies S1 or S2" is false as worded: a finite window decides
nothing later, oscillatory motions are neither compact nor escaping, and the state at the horizon is not at an apocentre.
"Polynomial in S" is ill-posed without `log(1/mu)` and input length.

**Strict closure: no.** Exact `U_b` exclusion is open. Order nine is conditional and rests on K4 (arc variations meromorphic,
only an outline), K5 (second-digit lift over all `n`) and J2. Order ten is conditional and not leading. Order eight is clean but
gives no contradiction. Rows with `a > 0` and arc variations are not enumerated or pole-counted; their time integrals may branch
at the zeros of `G` and `F`. The fate of a `U_c` launch after CLEAR/HIT is the open decision problem KM. The kick lower bound is
open. The `U_c` degenerate cases (grazing, tangential section, circular inner pair, `P0(mu) -> infinity`) and `U_a` are open. The
`1/|nl|` descent is not closed.

**Obligations.** (1) Prove `O7` and R7c independent, and show their scalars vanish one by one. (2) Prove the order-ten
obstruction, or record that it is not leading. (3) Close the four order-ten-pole gaps, including `a > 0` rows and arc
variations. (4) Prove K4 and K5 for order nine, or withdraw the refutation. (5) Prove V4's reads R1 to R5. (6) Prove the exact
`U_c` test, the kick remainder with its exact exponent, and a certified `P0` with error bounds. (7) Prove the corrected Kepler
fall and the escape lemma H. (8) Handle the `U_c` degenerate cases and `U_a`. (9) Close the `1/|nl|` descent S3 to S5.
(10) Reconcile the cross-leaf status headers before citing any of them.
## What no core has, and where H6 and H7 stand
No core has a sorry-free chain. The exact arithmetic programs prove identities and order counts, not the analysis or the
dynamics. The hand proofs are often complete as prose, but they rest on joins made by reading: notes 52, 89, 95, 100, 101, 129,
130, 181, 183, 184, 185, 186 and 187 are read in parts; Arnold-Kozlov-Neishtadt, Neishtadt, Sanders-Verhulst-Murdock,
Hirsch-Pugh-Shub, Fenichel, Herman's proof, and the proofs behind the topology facts were not read. The textbook facts used as
sorries (Cauchy-Schwarz, maximum modulus, polydisc Cauchy, ODE existence and uniqueness, the identity theorem, Kepler's third
law, Riemann removable singularity, Banach, invariance of domain) are not rederived. A float run is evidence only. The k7
reduced leaves were not checked, the k5 a-a-b1 check was cancelled, and no k1 leaf has a second-agent check.

**Refutations to carry.** (1) N0 is false as written; use the corrected forward statement and `(I)`, with `s = 1` in the
absolute tube. (2) The old shear chart is false as posed; use area plus zero flux or an exponentially small `C^5` error. (3)
The physical `C_old` claim `dC/dtheta = O(p^5)` is false; use `C*`/`C_new`, and pass to `v_old` only at sections with `O(p^5)`.
(4) The physical `t_B` chart is vacuous for `d < p^4 theta_m/12`; re-base the p0 ledger, contract C0/REM_C8, TWIST-ERR and h64.
(5) The `U_c` fixed-`P0` split is false; `P0` depends on `mu` and on the sense of rotation, and all numbers are float evidence.
(6) The unconditional inner-eccentricity bound is false; h14 and h311 need the window clause. (7) The `A_a` scalar claim is
false, conditionally and unverified; no `A_a` occurs below difference 7. (8) Order seven on `U_b` is not empty; `O7` exists at
`Delta = 7` with pole 5. (9) The order-ten row is not the leading obstruction; the order-seven equation comes first, so the
parent `U_b` case is open. (10) "`c_+ - c_-` nonzero at all large primes" is false; use the per-prime dichotomy. (11) Herman's
`29/80` is not licensed; use `5/16` with `(5, 0.154)`, and `29/80` only if L is proved. (12) "`e <= C p^2` at every time" and
"`R <= S^c` under NOHIT on `U_c-mid`" are false, the second given the kick lemma H.

**Corrections to round-1 and round-2 leaves.** `h21` keeps `delta = sigma/(6n)`. The r2 H21 data and induction leaves are now
conditional on the relative tube and D1 to D4. `r2-g2-normal-form-domain-contains-arc` must use the corrected tube of width order
`d`. The contract S4a is conditional with `beta0 = 9`, `beta1 = 0`, `b0 = 36`. The p0 ledger entries (i)/(ii-b) must be re-based
on the centred chart. The graph-transform exponent 32 is 4, so `B + J > 38` is gone; the relative hypothesis fails below
`exp(-a/p^3)`. `r2-g3-shear-chart-c1-small` section 7's Jacobian is wrong. The topology path no longer needs Jordan or
Schoenflies, but `h43` constants are wrong and the pair priority is reversed. `r2-g5-label-covariance` is conditional on the
w-sign derivation given J1/J2/J3, not independently open. `r2-g6a` is cut into named calculus steps; the inner floor is assembled
on A1/A2. Note 187 is not repaired, `U_b` is outside its hypotheses, the tie is conditional, and the `A_a` claim is refuted and
unverified. I2 is settled only as a chart dichotomy; S4 still needs the d-uniform graph. `h12` needs the window clause. `h331`,
`h332` and h64 S3 already use `C_new` (class A). `h41` (B) uses the centred twist; (D) stays `C_N(d) p^N`. `h44`'s pullback test
is wrong; use route B. The h5, h42 and h43 edits are not applied.

**H6 remains open.** k1 removes the per-Lie-step d-slope (`beta1 = 0`) and supplies the corrected normal-form domain and
remainder side of the p0 ledger. k2 supplies the shear chart and the Faa di Bruno exponent but not E1 to E3 or the d-uniform
invariant graph. k3 settles the twist chart split but not the ledger re-basing. None proves H6's weakest link S4(EXCL): the
uniformity of the graph construction in `d` for `exp(-a/p^3) <= d <= d0`, in
[r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md). The I2 twist dispute is settled as a chart dichotomy,
but the parents are not re-based. B2 and P0 to P3, the primitives `b0, B, J`, and the constants extraction remain open.

**H7 remains open.** k5 handles the tie and `U_b` at the level of note 187, but note 187 is not repaired. `U_a`, `U_b` order
ten, `U_c`, the near-coincident quadratics, exact spin tracking and the distance floor are open. k9 supplies the `U_b` row
algebra and the `U_c` first-order picture, but not exact exclusion, the kick remainder, a certified `P0`, or KM. H7's `h77` is
reduced, `h7` is reduced, and `h772` has no leaf. The thresholds in H6 and H7 are ineffective. H does not supply S, T2 or T3.
## Ranked obligations for the whole of H
1. D1 to D4 and N0 on the corrected outer chart, with the S1/S2 repair, all constants collected and a second-agent check (k1).
2. E1 to E3 and the d-uniform invariant graph, plus S4(EXCL) (k2, H6).
3. Re-base the p0 ledger, contract and h64 on the centred chart, and prove the `1/W` pole absent (k3).
4. Derive rows 1 and 2 from the Hamiltonian; finish rows 3 and 4 and per-circuit monotonicity (k4).
5. Repair note 187, prove the tie joins, the per-prime quantifier and the `U_b` order-ten obstruction (k5, k9).
6. Read Herman's proof, discharge `lambda = 1`, flux zero and the transport (k6).
7. Prove the hit test `(3*)`, the continuation steps, S3 and A1/A2 (k7).
8. Prove Banach, `Lip b < 1` uniformly, graph separation and the barrier endpoint (k8).
9. Prove the `U_c` exact test, kick remainder and certified `P0`; handle the degenerate sets (k9).
10. Apply the stale-text corrections and obtain independent checks; no core is closed before that.
## Files read and checks
This synthesis used the nine audits named in the task. Each audit reports which leaves it read and which programs it ran with
`uv run chemlean` and `--sorries`. I inspected [LEAF_B.md](../../LEAF_B.md) sections H/H6/H7, [H-README.md](H-README.md),
[H-ROUND2.md](H-ROUND2.md), [ROUND3.md](ROUND3.md), and the headers of the key leaves cited above. I did not rerun the full test
suite, `ruff`, or `--sorries` on `general_theorem.chem.py`; those belong to the final judge. A float run is evidence, not
proof. No claim above is unconditional on a paper that was only quoted; every such source is named as a join. Only this file was
written by this synthesis. No other file was edited, and no round-1, round-2 or round-3 leaf was changed.
