# r3-k4-cnew-audit-uses

Round 3 leaf, serves k4-cnew. Kind: computation (a classification). Second attempt.
Program: [r3-k4-cnew-audit-uses.chem.py](r3-k4-cnew-audit-uses.chem.py). `uv run chemlean` on it says
"not finished (17 theorems; resting 3 on sorry)". `--sorries` lists NF_SIZES, R1 and CLASSIFICATION, and nothing else.

## Verdict

**reduced.** The classification is made. The expected picture is confirmed, with corrections. It is a reading,
not a proof. Nothing is weakened.

What is new against the first attempt:

1. **R1 is not needed by class A.** The first attempt said class A rests on the sharp section shift
   `C_old - C_new = O(p^7)` (R1). That is true only if one wants C1 for `C_old` circuit by circuit. No
   consumer wants that. The class-A leaves (h331, h332, h64 L4 and S3) are proofs **in the coordinates of
   note 183 (1)**, so they are statements about `C_new` as they stand. Only their conclusions are carried
   to the physical coordinates, and a conclusion is a pointwise bound or a window increment. For that the
   generic shift `C_old - C_new = O(p^6)` (so `O(p^4)` in `v`) is enough, and it follows from the sizes
   that note 183 (1) states. Section 2.
2. **PHI_SHIFT is closed, given the same sizes.** `phi_old - phi_new = O(p^6)` follows from note 183 (1)
   and `|A| >= 1/sqrt 6` (h332 J4). This also settles the open "case 1 or case 2" of join J-E in
   [r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md): `phi` is **not** the same function of the
   physical state in both coordinates (the frame moves), but case 2 holds. Section 3.
3. **CHART_SHIFT_C8 is not needed.** The charts of h41 and r2-g2-family-constants are formulas, read in the
   coordinates of (1). If the physical version were wanted, the `C^9` comparison is already the content of
   [r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md) (error `C p^6 d^(-a)`
   in scaled variables). Section 3.
4. **R1 is needed in one place only:** a physical hit test whose width in `v` lies between `p^5` and `p^4`.
   For width above `p^4` the generic shift closes it. For a tube of radius `p^M`, `M > 12` (h44), no shift
   closes it, and the tube must stay in the coordinates of (1) (route B of
   [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md)).
5. **Class B is a matter of labels, not of proofs.** Every class-B leaf I read derives its rows from the
   inner-averaged potential `<Psi>`, that is, in the coordinates of (1). So its rows are already rows of
   `C_new`. The refutation in ROUND2 G5 hits only the reading "`C` is the physical `C`". The rewrite is one
   sentence per leaf. Section 4.
6. **Corrections to the first table.** h41-averaged-closeness-c8, h41-graph-transform-gap,
   r2-g6c-h64-width-exponent-choice and r2-g2-joint-regime use the gap `kappa p^5`: class B by hypothesis,
   not "none". h64 `N_delta0` is class C but **harmless**: its radius `delta_0` is fixed before `p`. The
   tube of h44-tube-entry-growth is already in the weighted normal coordinates; the class-C use is where
   "the actual orbit" enters (h5-graph-crossing Z1, Z2). h61, h65, h66 were opened: no use of `C` or `v`.

## Joins made by reading, and sources

Status of each source. **Read** means I opened the lines named, this session. **Grep** means I found
the term by search and read the lines around it. **Quoted** means I repeat what another leaf says, and
nothing rests on it beyond what the join says.

- [Note 183](../notes/183-b-polar-torque.md) sections 1 and 2 (lines 20 to 100). **Read.** The sizes of the change
  (1), "all coordinates henceforth refer to (1)", the frame, `A = X f + Y1 g`, `b = p^2(u1 i + u2 g)`, `phi`.
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) sections 1 to 8. **Read.** (3.2), (3.4), (4.1), (5.1), (6.1).
  It is itself conditional on S-torque, S-ripple, S-other, S-spin, S-cross.
- [r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md) verdict, sources, joins J-A to J-E, sections 1 to 3. **Read.**
- [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) verdict and sources. **Read.** Its numbers (`s < 4`, `s < 5`) are quoted.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md), [r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md):
  **head read.** `C_new = C* + O(p^12)` with `C*` the formula `C` in the coordinates of (1) is taken from the first.
- [r2-g5-source-ledger](r2-g5-source-ledger.md) sections 6 and 8: **read in the first attempt, quoted now.**
- [ROUND2](ROUND2.md) G5 refutation: **read in the first attempt.**
- [h332](h332-section-rates.md) J1 to J5 and sections 5 and 6. **Read.** J5: "the outer force is the gradient of the
  inner mean of `Psi`". Section 6: the remainder of (1) is negligible.
- [h331](h331-spin-mismatch-vanishes.md): through h3-transfer section 3, which read it in full. **Quoted.**
- [r2-g6c-h64-no-crossing-exclusion](r2-g6c-h64-no-crossing-exclusion.md) lines 76 to 100, 136 to 150, 214 to 230. **Read.**
- [h41-section-chart-uniform](h41-section-chart-uniform.md) lines 1 to 30, 100 to 125. **Read.**
- [h41-graph-transform-gap](h41-graph-transform-gap.md) lines 60 to 110, 225 to 265; [h41-averaged-closeness-c8](h41-averaged-closeness-c8.md)
  lines 295 to 310. **Read.**
- [h44-tube-entry-growth](h44-tube-entry-growth.md) lines 1 to 65; [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md)
  lines 18 to 32, 205 to 222; [h5-hyperbolic-max-step](h5-hyperbolic-max-step.md) lines 24 to 70. **Read.**
- [r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md) lines 44 to 58, 224 to 232. **Read.**
- [h24-slow-row-correction-terms](h24-slow-row-correction-terms.md) lines 15 to 60; [r2-g6c-h62-return-rows](r2-g6c-h62-return-rows-uniform-to-zero.md)
  lines 55 to 100, 175 to 210. **Grep**, with those lines read.
- [r2-g6c-h64-width-exponent-choice](r2-g6c-h64-width-exponent-choice.md) lines 84 to 88, 192 to 198. **Read.**
- h314 (all hits of `C`, `v`, `kappa`): **grep**, every hit read. r2-g6c-h61 (both), h62-angular-root, h62-perturbation-rates,
  h65, h66, r2-g3 topology leaves (barrier, circle-location, annulus, graph-map, exact-return, averaging-map),
  r2-g2-scaled-secular, one-frequency-averaging, arc-field-bounds, joint-regime: **grep** for the section function,
  `sigma p`, `D0`, `kappa p`, slow rates, `physical`, normal form; hits read.
- Rows of the first attempt not reopened now (h322, h42, r2-g3-slice, r2-g3-first-return, r2-g3-shear, r2-g2-corrected-interface,
  r2-g2-p0-ledger, r2-g2-graph-transform, r2-g6c-d1-d3, r2-g6c-h63 both, h24-lambda-assembly, h44-shadow, h5-two-sided):
  **grep in the first attempt.** Quoted from it.
- Notes 184, 185, 89: **not opened.** No outside paper. No float. The program checks integer powers of `p` only.

Joins that no program checks:

1. **NF_SIZES** (sorry). The change of note 183 (1) is `O(p^6)` in the inner variables and `O(p^7)` in the
   scaled outer variables `p^2 Y, V/p`, with derivatives on a smaller domain, uniformly on the band, and it
   keeps `L` exactly. Read in note 183; a hand proposal there. Every H leaf already rests on it (h332 J1).
2. **R1** (sorry). `C_old - C_new = O(p^7)` at the sections. Used only for item 4 of the verdict.
3. **CLASSIFICATION** (sorry). Each row of section 5, and in particular that each class-A and class-B leaf
   derives its rows in the coordinates of (1).
4. **The size estimates of sections 2 and 3** (that `A`, `m`, `N` are smooth functions of the scaled outer
   variables with bounded derivatives on the band, `R` bounded below there). Read off note 183 and note 95 as
   quoted in h41; not rederived. The program carries only the exponents.

## 1. The three classes

- **(A)** uses only `|D0 C| <= M p^4` and `|D0 phi - (C - sigma p)| <= M' p^3`, or a bound or limit of `v`.
- **(B)** uses the refined row `D0 C = p^4 [Lambda X Y1 + O(p)]`, the slow pair `+-p^2 sqrt(Lambda) e`, or the gap
  `kappa p^5` that comes from it.
- **(C)** uses a pointwise value of `v` (or of the state) as physical data.

Powers of `p`. `Delta = 2 pi a0 p^3`.

| quantity | shift, generic `p^6` in `C` | shift at a section, with R1 | what the consumer needs |
|---|---|---|---|
| `C` | `p^6` | `p^7` | - |
| `v` | `p^4` | `p^5` | C: the slack of the test |
| `D0 C`, one circuit | `p^3` | `p^4` | A as a row of `C_old`: `p^4`. B: `p^5` |
| window increment of `v` | `p^4`, any length | `p^5` | A: `o(1)` |
| `phi` | `p^6` | - | A (C2): `p^6` |
| `u1, u2` | `p^4`; `D0 u`: `p` | - | u rows: `O(p)` |
| C row of h62 over `Delta p^4` | - | `p^0` | B: `O(p)`: fails |
| slow entry `Delta p^2 = p^5` vs `v` shift | - | `p^5`, ratio `p^0` | B: `o(1)`: fails |

Programs: `the_generic_shift_of_C_is_p6`, `the_generic_shift_of_v_is_p4`, `C1_for_C_old_per_circuit_would_need_R1`,
`the_phase_shift_is_p6_from_the_sizes`, `the_u_shift_is_p4_and_its_D0_shift_is_the_u_row_error`,
`class_B_refined_row_of_C_breaks_for_C_old`, `class_B_C_row_divided_by_Delta_p4_is_order_one`,
`class_B_slow_entry_equals_the_v_shift_per_circuit`.

## 2. Why class A needs only the generic shift

**The generic shift (hand, given NF_SIZES and join 4).** `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`. `L` is the same
function in both coordinates (every generator is rotation invariant, note 183 section 1). In scaled outer variables
`p h` is a smooth function, so it moves by `O(p^7)`, and `H = |h|` by `O(p^6)`. `dC/dH = -(|L|^2 - 1)/(2 rho H^2) - rho/2`
is bounded on the band (h41 line 110 gives its sign and size). So `C_old - C_new = O(p^6)` at every point, and
`v_old - v_new = O(p^4)`. This agrees with (3.4) of section-shift (the size `p^6` between sections is attained) and with
the count "`C/p` loses `p^-1`, error `p^5`" of r2-g2-normal-form-domain-contains-arc, section 1, item 2.

**The sections.** `theta` is the angle of `N` in the frame `(f, g)`. `N` is outer (moves `p^7`), the frame moves `p^6`
(next section). So the two sections differ by `Delta theta = O(p^6)`. Near `y = 0` the slope of `C_new` is
`-2 a0 p^3 W x y + O(p^5) = O(p^5)` (S-cross, quoted). Comparing each function at its own section costs `O(p^11)`.

**The class-A leaves are proofs for `C_new` as they stand.** h332 J1 is the normal form (1), and J5 says the force is
the gradient of the inner mean of `Psi`: its C1 and C2 are statements in the coordinates of (1). Note 183 says
"All coordinates henceforth refer to (1)". [r3-k4-cnew-definition](r3-k4-cnew-definition.md) item 2: `C_new` is the
formula `C` in those coordinates up to `O(p^12)`. So C1 and C2 hold for `C_new` with h332's constants plus an
`O(p^9)` term. No transfer is needed for them. (h3-transfer went the other way, from `C_old` to `C_new`, using R1.
Its own section 4 says the honest reading is the one here.)

**What is carried to the physical side is a conclusion.** h331 gives `v_new^2 <= 8 M eps + 2 M c1 lambda p` at each
section of the window. Then `|v_old| <= |v_new| + K p^4`, so `v_old -> 0` uniformly too. This is h3-transfer's (H33old)
with `p^4` in place of `p^5`: no R1. The same holds for h64 L4 and for r2-g6c-d1-d3 item 3.

**Window increments.** An increment over a window is end minus start. Its shift is at most two point shifts,
`2 K p^4` in `v`, whatever the number of circuits (h64 L5 has up to `Cw p^-6`). No growing sum.

**Where R1 would matter for class A.** Only if a leaf stated C1 for the physical `C` circuit by circuit. Then the generic
shift gives `p^3` in `D0 C`, above `p^4`, and R1 is needed. No leaf in the audit does this (h332 line 85 refuses even the
refined row). So the first attempt's correction 1 is true but unused.

## 3. The phase, the `u` variables, and the chart

**Phase (hand, given NF_SIZES and join 4).** `phi = arg(X + i Y1)` with `X = A.f`, `Y1 = A.g`. `A` is the outer
eccentricity vector, a smooth function of the scaled outer variables: it moves by `O(p^7)`. The frame:
`m = h/H` moves by `O(p^7)`; `k = s/|s|` is inner and moves by `O(p^6)`; `l = sqrt(1 - c^2) = 1 + O(p^2)`. So
`f = (k - c m)/l` and `g = m x f` move by `O(p^6)`. Hence `X` and `Y1` move by `O(p^6)`, and with `|A| >= 1/sqrt 6`
(h332 J4) `|phi_old - phi_new| <= K_phi p^6`. Two sections each off by that, divided by `Delta`, give `O(p^3)` in
`D0 phi`, which C2 absorbs. (Sharper: only the `g` component of the move of `k` turns `f` about `m`, and section-shift
(4.1) makes it `O(p^7)` at the section. Not needed.)

So join J-E of h3-transfer holds in its second case, with `Kphi` as above. Its first case is false: `phi` is read in a
frame built from `k`, and `k` is moved by the change.

**`u1, u2`.** `b = p^2 (u1 i + u2 g)` is inner: `b` moves `O(p^6)`, the frame `O(p^6)` times `|b| = O(p^2)`. So `u` moves
`O(p^4)` and `D0 u` by `O(p)`. That is exactly the error `O(p)` of the `u` rows of note 183 (2). They survive with a
new constant and no room. This matters only for the full return map (h24, h62), which is class B anyway.

**The chart.** h41-section-chart builds the slice and inverts `C` for `H` by a formula (h41 lines 108 to 115). A
formula read in the coordinates of (1) is the chart of `C_new`. Every class-A and class-B use of the chart is in those
coordinates. So CHART_SHIFT_C8 of the first attempt is not a join of anything in the table. If a `C^9` comparison
with the physical chart is wanted, it is the claim of r2-g2-normal-form-domain-contains-arc (error `p^5 d^(-a')`
in its clock variable `C/p`; in `v = (C - sigma p)/p^2` that is `p^4 d^(-a')`, derivatives in `(u, v)` carry `p^2` each).

## 4. Class B: what fails and what the rewrite is

For `C_old` the `D0 C` row has the term `p^4 J`, which depends on the inner longitude `lam` through `cos 2 lam`
(section-shift (5.1)). It is the size of the signal `p^4 Lambda X Y1`, and it is not a function on the slow phase
space. A refined row, a slow eigenvalue, a gap `kappa p^5`, a cone, or a sign per circuit does not survive it.

But each class-B source derives its rows from the averaged system:

- h24-slow-row-correction-terms, line 27 to 29: "the circle mean of ... the inner-orbit-averaged potential". So
  `Lambda X Y1` is a coefficient of the `C_new` row.
- r2-g6c-h62-return-rows, lines 60 and 179 to 207: `R_0` is the explicit circle-mean row, with the zero means (M0).
- The kappa leaves (h41-graph-transform A3, h44, h5) take `kappa > 0` as a hypothesis on the return map of
  note 184, which is built in the coordinates of (1).

So the rewrite is a label: "rows, multipliers and gaps are those of the return map in the coordinates of (1), that is,
of `C_new`". No computation changes. The margin `kappa p^5` against the remainders `p^9`, `p^12`
(h41-graph-transform-gap line 97) is a margin in those coordinates.

## 5. The table

Columns: leaf, line of the `.md`, class, one-line rewrite. "none" means the text stands. Lines are where the use
appears; later repeats are not listed.

### H3

| leaf | line | class | rewrite |
|---|---|---|---|
| h331 | 12, 33, 63-69 (J1, slope of `v`) | A | Say `C` is `C_new`. The proof is unchanged. |
| h331 | 42, 129 (`v -> 0` at every section) | A | Add: `v_old = v_new + O(p^4)`, so the physical `v -> 0` too. |
| h331 | 168-171 (definition of `v`) | A | Name `C = C_new`; physical `v` differs by `O(p^4)`, `O(p^5)` at sections under R1. |
| h332 | 69-71 (C1, C2) | A | Say the proof is in the coordinates of (1) (J1, J5), so C1, C2 are for `C_new`. No transfer. |
| h332 | 85 (refined row not claimed) | A | none. Keep the remark. |
| h332 | 123-181 (circle means) | A | none beyond the label: these are the averaged equations. |
| h322 | 62, 211, 265-266 (`c = sigma p + p^2 v + O(p^3)`) | A | none. Only `|c| <= M p` and `D0 c = O(p^2)` are used. |
| h322 | 287 (rows "may be needed for H33") | A | none. |
| h314 | (none; every hit read) | none | `C` there is a constant; `v` is a flow time (line 164). |

### H4

| leaf | line | class | rewrite |
|---|---|---|---|
| h41-section-chart-uniform | 108-121 (`C` as chart coordinate) | A | Say the slice is read in the coordinates of (1). No C8 join needed. |
| h41-averaged-closeness-c8 | 305 (gaps `1 - kappa p^5` of the order-`n` map) | B (hypothesis) | Say the gaps are those of the map in coordinates (1). Body unchanged. |
| h41-graph-transform-gap | 64-65, 96-110, 230-262 (A3, worst rate `1 - kappa p^5`) | B (hypothesis) | Same. The margin `p^5` against `p^9` is in coordinates (1). |
| h42-exact-reduced-return | 53 (J6, `|c| < 1/2`) | A | none. |
| h42-area-density-and-crossing | (none) | none | |
| h43-herman-* | (none) | none | `C` is a curve or a constant. |
| h44-shadow-and-crossing | 33-34, 97, 215 (`kappa p^5`) | B (hypothesis) | Cite `kappa > 0` as a property of the map in coordinates (1). |
| h44-tube-entry-growth | 40-62 (`a = kappa p^5`; tube `p^M`, `M > 12`, weighted norm) | B (hypothesis) | `kappa` as above. The tube is already in normal coordinates: keep it there; it cannot be pulled back (shift `p^4` to `p^7` against `p^M`). |

### H5

| leaf | line | class | rewrite |
|---|---|---|---|
| h5-hyperbolic-max-step | 33, 67 (`gamma = c p^5`, slow rows) | B (hypothesis) | Rows (F) are those of the map in coordinates (1). Proof uses only `gamma > 0`. |
| h5-two-sided-zero-threshold-decay | 13, 65, 161, 180 (`a = kappa1 p^5`) | B (hypothesis) | Same. |
| h5-graph-crossing-contradiction | 20-25 (Z1, "the actual base orbit"), 26-29 (Z2, "the rest is in the `p^M` tube") | C | Say "actual orbit" is the true orbit written in coordinates (1). Never compare physical data with the tube (shift `>= p^7`, tube `p^M`). |
| h5-graph-crossing-contradiction | 211-218 (`a = kappa p^5 > b`) | B (hypothesis) | `kappa` as above. |
| h5-graph-crossing-contradiction | 50-60 (P1 to P5) | none | `R`, `B_ph`, diameter. No `C`. |

### H6 and the round-2 leaves

| leaf | line | class | rewrite |
|---|---|---|---|
| r2-g6c-h62-return-rows | 60, 70, 144-146, 179-207, 246, 297-299 (rows, J-Lambda, slow pair) | B | Label rows "of `C_new`". Add: for `C_old` the `C` row has the order-one `lam` term. |
| r2-g6c-h62-angular-root, h62-perturbation-rates-xi3 | (none) | none | Outer radial variables only. |
| r2-g6c-h63-long-period-twist | Claim B; I3 (`z_*(t)`) | B | Claim A has no `C`: none. Claim B: `z_*` is the zero of the `C_new` rows. |
| r2-g6c-h63-F-perturbation-C8-bound | 24-30 (P1, `C^9` norm of slow rows) | A | State P1 for the system in coordinates (1). |
| r2-g6c-h64-no-crossing-exclusion | 143-146 (L4), 220 (S3) | A | none. h331's conclusion carries to the physical `v` with `O(p^4)`. |
| r2-g6c-h64-no-crossing-exclusion | 80-89 (EXCL, `N_delta0`) | B and C (harmless) | EXCL: label. `N_delta0` has fixed radius: shifts `p^4` (u, v), `p^6` (phi) vanish; LOC holds in both coordinates. |
| r2-g6c-h64-width-exponent-choice | 86, 194 (gap `kappa d^a3 p^5`) | B (hypothesis) | Label the gap. Condition (i) is unchanged. |
| r2-g6c-h61-centred-action, h61-prefix-bounds | 250 (`D(t)` vs physical energy) | none | No `C`. Its own physical/normal-form shift is already counted. |
| r2-g6c-h65-turn-radius | 156 (`xi` vs `xi_ph`, `O(p^7 xi^4)`) | none | No `C`. Shift already counted there. |
| r2-g6c-h66-thin-interval | (none) | none | |
| r2-g6c-d1-d3 | 270, 280 (`v -> 0`, h331) | A | none. |
| r2-g2-corrected-interface-contract | 38-40, 287-302 (`kappa(t)`, slow eigenvalue) | B | Label. |
| r2-g2-p0-ledger-h41-h43 | 51, 85, 163, 299 | B | Label. |
| r2-g2-graph-transform-d-dependent | 199-205, 253 (`e(t)`, slow rate) | B | Label. |
| r2-g2-joint-regime | 70 (`gamma = c p^5`) | B (hypothesis) | Label. |
| r2-g2-family-constants-s6c | 45, 70, 163, 234-242 (chart variable `v`) | A | The chart is in coordinates (1). No C8 join. |
| r2-g2-normal-form-domain-contains-arc | 46-56, 224-232 (physical vs normal form) | C (harmless) | none. Its error `p^5 d^(-a')` in `C/p` is the generic shift; it is the physical comparison itself. |
| r2-g2-scaled-secular, arc-field-bounds, one-frequency-averaging | (none) | none | |
| r2-g3-slice-not-parallel-to-L | 45-50, 85, 347 (`|C - sigma p| <= V p^2`) | A | none. Shift `p^6` absorbed in `V`. |
| r2-g3-first-return-smooth-injective | 64 (`c = sigma p + O(p^2)`) | A | none. |
| r2-g3-shear-chart-c1-small | 265 (cites h314, h332 rates) | A | none. |
| r2-g3 topology leaves | (none) | none | `c` there is a curve (circle-location line 103). |

### Round 1 H2

| leaf | line | class | rewrite |
|---|---|---|---|
| h24-lambda-assembly-and-saddle | verdict, J1, J2, 62-64 (multipliers `1 +- Delta p^2 sqrt(Lambda) e`) | B | Label: multipliers of the map in coordinates (1). |
| h24-slow-row-correction-terms | 27-52 (torque rule, three means) | B | Label. Already computed from the averaged potential. |

## 6. What the table gives

**Untouched in substance:** every leaf. Every derivation in H3 to H6 that I read is in the coordinates of (1).

**One-sentence label** ("`C`, rows and rates are those of the coordinates of note 183 (1), that is, of `C_new`"): h331, h332,
h41-section-chart, r2-g2-family-constants, r2-g6c-h63-F-perturbation (class A); h24 both, r2-g6c-h62-return-rows,
r2-g6c-h63-twist Claim B, r2-g2-corrected-interface, r2-g2-p0-ledger, r2-g2-graph-transform (class B); and the
`kappa` hypothesis of h41-averaged, h41-graph-transform, h44 both, h5 three, h64-width-exponent, r2-g2-joint-regime.

**One sentence of transfer** (`v_old = v_new + O(p^4)`): h331, h64 L4, d1-d3.

**The physical side (class C):** h5-graph-crossing Z1 and Z2 must say the orbit is read in coordinates (1); the
`p^M` tube cannot be pulled back. The hit tests are pulled back by route B of h4-pullback: width above `p^4` in `v`
needs only NF_SIZES; width in `(p^5, p^4]` needs R1; width `p^5` or below is not closed. h64 `N_delta0` is harmless.

**Against the expected picture of the task.** Confirmed: h331, h332, h64 S3 are A; h62-return-rows, h24, h5 slow rates,
h63 twist are B; the hit-test side of h44 and h5 is C. Refinements: class A needs no R1 and no PHI_SHIFT join beyond NF_SIZES;
h63 is B through Claim B only; the h44 tube itself is in normal coordinates and the C use is in h5 Z1, Z2; four more
leaves are B by their `kappa` hypothesis.

## 7. What remains

1. **NF_SIZES.** The sizes of note 183 (1), uniformly on the band. Every H leaf already rests on it.
2. **R1.** Only for hit tests of width in `(p^5, p^4]` in `v`. Reduced in r3-k4-cnew-section-shift.
3. **CLASSIFICATION.** A reading. The leaves marked "quoted from the first attempt" were not reopened. A missed use
   would change a row's label, not the method: every derivation found so far is in coordinates (1).

## Checks

`uv run chemlean three_bodies/leaves/r3-k4-cnew-audit-uses.chem.py`: 17 theorems, 3 `sorry`; `--sorries` lists
NF_SIZES, R1, CLASSIFICATION. Ruff, the test suite and `general_theorem.chem.py --sorries` were not run, as instructed.
This leaf edits no file that program imports.
