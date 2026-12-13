# h4-k4-cnew-classification-closure

Round 4 leaf, serves core k4-cnew (node H4/H5 of [LEAF_B.md](../../LEAF_B.md); the k4 row of
[H-ROUND3.md](H-ROUND3.md) and [ROUND3.md](ROUND3.md): move the H3/H4 barrier from the physical
`C_old` to the normal-form function, after the ROUND2-G5 refutation of `C_old`). Kind:
**reduction** — the final assembly of Strategy 3: classify every use of the section function `C`
(and of `v`) in H3 to H6, and give the size input the classification shares.

Program: [h4-k4-cnew-classification-closure.chem.py](h4-k4-cnew-classification-closure.chem.py).
`uv run chemlean` on it: "not finished (26 theorems; resting 4 on sorry, 15 on assumptions)".
`--sorries` lists exactly `CLASSIFICATION_is_a_reading`, `SLIE_SH_maps_and_increment` and
`J_weights_generator_sizes`, and nothing else. The fourth theorem resting on `sorry` is the
assembled `h4_k4_cnew_classification_closure`, which waits on those three. The 15 "on assumptions"
are the `given` hypotheses of the transfer inequalities.

This is the third pass on the same-named leaf. It does not repeat the earlier reduction. Its three
results are set out in the Verdict; the first is new mathematics, the second a sharpening of the
audit, the third the reason strict closure is out of reach.

## Verdict

**reduced. `strict_closed = false`**, with a **type obstruction** (not a missing estimate; its
strength rests on a reading, see Section 4). Three results, in order of weight:

1. **The v-conclusion carry is direction-free — most of class A needs no reading.** (Section 2.)
   Every consumer whose class-A conclusion is a **bound, a limit, or a window increment of `v`**
   (`h331`, `h64` L4/S3, `d1-d3`) carries it *whichever* object — `v*` or `v_old` — it is stated
   for: the pair differs by `O(p^4)` in `v`, the triangle inequality is symmetric, and the barrier
   consumes a `v`-bound only through a constant that grows by `O(p^5)` on the enlarged band (the
   `p v Theta` term), below the `p^4` signal. The **coarse `D0`-row** class-A items carry too, when
   their `D0`-shift is at most their bound: `D0 phi` shifts `p^3` with bound `p^3` (`h332` C2,
   `h323` J6), and `D0 c` shifts `p^3` with bound `p^2` (`h322`). The class-A item the direction
   analysis cannot carry is `h332`'s coarse bound `C1` `|D0 C| <= M1 p^4`: its `D0 C` shift is
   `p^3`, which for `p < 1` is *above* `p^4`, so `C1` must be stated for `C*` (or need `R1`). The
   audit finds no consumer stating `C1` for `C_old`. In addition, the direct chart/`P1` uses
   (`h41-section-chart-uniform`, `r2-g2-family-constants`, `r2-g6c-h63-F-perturbation`) are not
   `v`-conclusions or coarse `D0`-row bounds and so need the convention (CONV). Hence the reading,
   which the earlier pass let cover **all** of class A, now covers class B, class C, `C1`, and those
   three chart/`P1` uses.
2. **The classification is one convention plus one grep, not forty readings.** (Section 4.) The
   whole tree reasons about the system (1) of note 183 ("All coordinates henceforth refer to (1)")
   — a *definition*. The only question is whether any consumer's positive use switches to a physical
   `C`; the grep answers it: **no consumer leaf contains `C_old` or `v_old`** (Section 4 records the
   exact command and its empty consumer result). So `CLASSIFICATION` is (CONV) the note-183 convention
   plus (GREP) one grep.
3. **The reading is a type obstruction, and that is why strict closure is impossible.** (Section 3.)
   `CLASSIFICATION` says that *named lines of other files* derive their rows in the coordinates of
   (1). The chemlean language has quantities and their inequalities; its terms are numbers, and it
   has no term for a file or a line (`chemlean/docs/specs/language.md`). Therefore **no program can
   state the classification**, and it can never be a chemlean theorem, however the sizes are proved.
   This is a *type* obstruction: not a missing estimate, but a statement outside the language. It is
   why the lemma as posed cannot be strictly closed, and the honest status is `reduced`.

The residual is the classification itself (Section 3, a type obstruction) and the two size statements
**S-LIE / S-H** and **J-WEIGHTS** (Section 7), each *cited* from a named sibling that proves it
(`h4-k4-cnew-cstar-sh-remainder`, `h4-k4-cnew-scalar-h-normal-form`, `h4-k4-cnew-mean-tide-bound`);
the markdown gives the `use(...)` lines that would import them. **R1 is retired** (Section 6): no
positive consumer needs the sharp `O(p^7)` section value. `status = reduced`, `strict_closed = false`.

## Result of the reconciliation

**No consumer of `C` or `v` in H3 to H6 is stated in the physical coordinates.** Every class-A and
class-B consumer derives its rows from the inner-orbit-averaged potential, i.e. in the coordinates
of note 183 (1); the only class-C consumers read the *true orbit written in those coordinates*
(`h5-graph-crossing` `Z1`, `Z2`), plus the harmless physical comparison in
`r2-g2-normal-form-domain-contains-arc`. Moreover a class-A consumer with a `v`-conclusion or a
coarse `D0 phi`/`D0 c` bound would be harmless even if it were physical, by result 1. This holds by
reading plus the grep; the table is the record.

## Sources, with read status

**Read** means I opened the named lines this session. **Quoted** means I repeat another leaf and
nothing beyond the named join rests on it.

- [Note 183](../notes/183-b-polar-torque.md) sections 1 to 4. **Read in full.** The normal form
  (1) and "All coordinates henceforth refer to (1)"; the sizes (inner `O(p^6)`, scaled outer
  `O(p^7)`, bracket factor `p/rho`); rotation invariance of every generator (`L o Phi = L`); the
  frame; `C = (|L|^2-1-rho^2H^2)/(2rho H)`, `v = (C-sigma p)/p^2`; the rows (2); `dC = -(rho+C/H)dH`.
- [Note 184](../notes/184-b-polar-band.md) sections 1 to 5. **Read.** Section 3 uses the section
  `theta = 0` of note 183 and its coordinates `(lambda, t, z)`; its row (2) is in those coordinates;
  section 4 uses "the averaged canonical variables"; section 5 is the `p^M` tube. So the graph map,
  the invariant surface and the tube are objects of the map in (1).
- [r3-k4-cnew-audit-uses](r3-k4-cnew-audit-uses.md) sections 1 to 7 and the whole table. **Read.**
  Its `NF_SIZES`, `R1`, `CLASSIFICATION` are the three joins this leaf reduces.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md), all. **Read.** `C*`, `C_new = C*+R`,
  `||R|| <= K_R p^12` (4.2), the exact identity (4.1), the quadrupole bound `K0` (section 5),
  `L o Phi = L`, `dC* = -(rho+C*/H)dH` exact.
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) sections 3 to 7. **Read.** (3.2)/(3.3)/(3.4)
  the section ripple and the between-sections bound, (5.1), (6.1); (b) refuted for `C_old`.
- [r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 7, [r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md)
  sections 1 to 4, [r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md) section 8,
  [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) sections 1 to 6. **Read.** Row 4 not uniform
  in `v`; `v_old` not per-circuit monotone; H33old needs only `o(p^3)` at sections; route B.
- Sibling size leaves, verdicts and named sections **read**:
  [h4-k4-cnew-cstar-sh-remainder](h4-k4-cnew-cstar-sh-remainder.md) (proves S-H in full, section 4;
  conditional on T-Taylor, T-Leibniz, T-flows, J-chart, J-multipole, S-nf, S-H),
  [h4-k4-cnew-scalar-h-normal-form](h4-k4-cnew-scalar-h-normal-form.md) (discharges S-lie, S-H,
  S-K, S-p, J-xi at the scalar level; conditional on T-flow, T-Cauchy, L-N185),
  [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md) (multipole tail, proved-conditional on
  G-geom, G-series, H-mean), [h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md),
  [h4-k4-cnew-monotonicity-obstruction](h4-k4-cnew-monotonicity-obstruction.md),
  [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
  [h4-k4-cnew-summed-lipschitz-transfer](h4-k4-cnew-summed-lipschitz-transfer.md),
  [h4-k4-cnew-cstar-section-increment](h4-k4-cnew-cstar-section-increment.md),
  [h4-k4-cnew-exact-section-ripple](h4-k4-cnew-exact-section-ripple.md).
- Newest consumers and the section-only route, **read** (headers and verdicts):
  [map-h33-transfer](h4-k4-cnew-map-h33-transfer.md), [map-circuit-rows](h4-k4-cnew-map-circuit-rows.md),
  [map-covariance-sign](h4-k4-cnew-map-covariance-sign.md), [map-h4-two-ends](h4-k4-cnew-map-h4-two-ends.md),
  [section-cohomology](h4-k4-cnew-section-cohomology.md), [exact-poincare-skew-map](h4-k4-cnew-exact-poincare-skew-map.md),
  [exhaustive-circuit-rows](h4-k4-cnew-exhaustive-circuit-rows.md), [covariance-and-sign](h4-k4-cnew-covariance-and-sign.md).
- Class-A consumers, **read** the cited lines: [h331](h331-spin-mismatch-vanishes.md) (12, 33, 52-63,
  168), [h332](h332-section-rates.md) (61, 69-71, 85, 93, 160-281), [h322](h322-limit-secular-equations.md)
  (62, 265, 287), **[h323](h323-diagonal-neighborhood.md) (66-67)**, [h64 L4/S3](r2-g6c-h64-no-crossing-exclusion.md)
  (145, 220), [h41-section-chart-uniform](h41-section-chart-uniform.md) (108-121, 144),
  [r2-g6c-h63-F-perturbation](r2-g6c-h63-F-perturbation-C8-bound.md) (24-30),
  [r2-g2-family-constants-s6c](r2-g2-family-constants-s6c.md) (45, 70, 234-242),
  [r2-g3-slice-not-parallel-to-L](r2-g3-slice-not-parallel-to-L-along-segments.md) (26, 45, 58),
  [r2-g3-first-return](r2-g3-first-return-smooth-injective.md) (64),
  [r2-g3-shear-chart](r2-g3-shear-chart-c1-small.md) (265), [h42](h42-exact-reduced-return.md) (53).
  Class-B, **read**: [h41-graph-transform-gap](h41-graph-transform-gap.md) (64-65, 97-110),
  [h41-averaged-closeness](h41-averaged-closeness-c8.md) (295-310), [h44-shadow](h44-shadow-and-crossing.md),
  [h44-tube-entry](h44-tube-entry-growth.md), [h5-hyperbolic-max-step](h5-hyperbolic-max-step.md),
  [h5-two-sided](h5-two-sided-zero-threshold-decay.md), [h5-graph-crossing](h5-graph-crossing-contradiction.md)
  (211), [h24-slow-row](h24-slow-row-correction-terms.md), [h24-lambda](h24-lambda-assembly-and-saddle.md),
  [r2-g6c-h62-return-rows](r2-g6c-h62-return-rows-uniform-to-zero.md), [r2-g6c-h63-twist](r2-g6c-h63-long-period-twist.md),
  [r2-g6c-h64-width](r2-g6c-h64-width-exponent-choice.md), [r2-g2-corrected-interface](r2-g2-corrected-interface-contract.md),
  [r2-g2-p0-ledger](r2-g2-p0-ledger-h41-h43.md), [r2-g2-graph-transform-d-dependent](r2-g2-graph-transform-d-dependent-constants.md),
  [r2-g2-joint-regime](r2-g2-joint-regime-d-equals-p-to-s.md), [r2-g2-scaled-secular](r2-g2-scaled-secular-d-powers.md).
  Class-C, **read**: [h5-graph-crossing](h5-graph-crossing-contradiction.md) Z1 (21), Z2 (29), tube (134);
  [r2-g2-normal-form-domain](r2-g2-normal-form-domain-contains-arc.md) (44-58, 224-232).
- **No outside paper** is used. **No float run.** The program checks integer powers of `p` and
  exact rationals only. (The `grep` commands of Section 4 are the only shell steps.)

## Joins made by reading (no program checks these)

1. **CLASSIFICATION** (sorry, and the leaf's own residual). The reading of Section 4: the note-183
   convention (CONV) plus the grep (GREP). Section 3 shows this *cannot* be a theorem.
2. **S-LIE / S-H** (sorry, cited). Proved-conditional in
   [h4-k4-cnew-cstar-sh-remainder](h4-k4-cnew-cstar-sh-remainder.md) and
   [h4-k4-cnew-scalar-h-normal-form](h4-k4-cnew-scalar-h-normal-form.md). The classification uses
   only `t = O(p^6)` and `L o Phi = L`.
3. **J-WEIGHTS** (sorry, cited). `||G_I||_{C^{k+1}} <= C_k p^6`, `G_II` weight 9, later maps weight
   12. Leading part: the definition leaf's `K0` (proved). Tail: the mean-tide multipole bound
   ([h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md), proved-conditional on `G-geom`,
   `G-series`, `H-mean`). It is the sibling's `(H-W)`; not assembled here.
4. **The `dC/dH` bound.** `dC*/dH = -(|L|^2-1)/(2rho H^2) - rho/2 <= -rho/2` on `|L| >= 1`
   ([h41-section-chart-uniform](h41-section-chart-uniform.md) line 112, proved
   `dC_dH_is_negative_and_at_least_half_rho`). Used to bound the linear term of (1.1).

Joins that are **proved**, not sorries: the displacement lemma (Section 1, complete hand proof); the
two shift sizes (1.2)/(2.1); the direction-free class carry (Section 2, hand proof plus the program's
arithmetic); the `dC/dH` bound (cited, proved); the quadrupole `K0` (cited, proved); the multipole
tail (cited, proved-conditional).

## 1. The object, the exact identity, and the two shift sizes

`C* := C(|L|, H) = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` read in the coordinates of (1); `v* :=
(C* - sigma p)/p^2`. Let `Phi` be the normal-form change of note 183 (1), `t = H o Phi - H`,
`h1 = {H,G}`, `M = |L|^2 - 1`. The definition leaf's exact identity (4.1) is
`R := C_new - C* = -(rho + C*/H)(t - h1) + t^2 M/(2 rho H^2 (H + t))`.

**The exact identity the transfer uses.** At fixed `|L|`,
`C_old o Phi - C* = C(H + t) - C(H)`. Its exact expansion is

    C(H+t) - C(H) = -(rho + C*/H) t + t^2 M / (2 rho H^2 (H + t)).                    (1.1)

**Why (1.1) uses only the scalar `H` and `t`.** `L o Phi = L` (S-LIE), so `|L|` is the same in both
coordinates, and `H o Phi = H + t` by definition; that is the whole input on the geometry of the
change. `rho + C*/H = rho(1 + O(p^2))` is bounded (join 4); `t = O(p^6)` (S-H); `M/(2 rho H^2 (H+t))
= p * (bounded)` (the note's `H = sqrt(K)/p + O(1)`, `rho = O(1)`); hence the quadratic term is
`O(p^13)`. The program checks the exponents. So

    C_old o Phi - C* = O(p^6)  pointwise, in C^k,   and   v_old - v* = O(p^4).         (1.2)

**Lemma D (displacement).** Let `G` be smooth with `||G||_{C^{k+1}} <= C p^6`, `Phi = exp(X_G)` its
time-one map on `U'` with `Phi^t(U') subset U`, `0 <= t <= 1`. Then `||Phi - id||_{C^k(U')} <=
C_k p^6`. *Proof.* `X_G` is the symplectic gradient of `G`; on the compact domain the symplectic
form has a bounded inverse, so `||X_G||_{C^k} <= C' ||G||_{C^{k+1}} <= C' C p^6`. The fundamental
theorem of calculus gives `Phi(z) - z = int_0^1 X_G(Phi^t z) dt`, so `|Phi(z) - z| <= sup_U |X_G|
<= C' C p^6`. Differentiating under the integral, `D(Phi - id) = int_0^1 DX_G(Phi^t z) DPhi^t(z) dt`;
`DPhi^t` solves the variational equation with `DPhi^0 = I`, so Gronwall gives `|DPhi^t| <=
exp(C'' C p^6) <= 2` for small `p`, and `|D(Phi - id)| <= 2 C'' C p^6`. Higher derivatives:
differentiate the variational equation `k-1` times; each derivative of `X_G` costs a factor
`||G||_{C^{k+1}} <= C p^6` and each flow derivative is bounded by the same Gronwall on `[0,1]`. So
`||Phi - id||_{C^k(U')} <= C_k p^6`. For the scaled outer coordinates `p^2 Y, V/p` the bracket
carries the factor `p/rho`, so the same generator moves the outer entries by `O(p^7)`. QED.

**NF_SIZES.** With `G = G_I + G_II` and J-WEIGHTS, Lemma D gives the change of (1) is `O(p^6)` inner,
`O(p^7)` scaled outer, in `C^k`, and `L o Phi = L` exactly (S-LIE). This is the full `NF_SIZES`. The
classification uses only (1.2) — the scalar `t`, not the full change.

**The sharp section value (R1).** ([r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md)
(3.3)/(5.1), (6.1))

    C_old - C* = (3 nu sqrt K / 8) W^3 p^7 cos 2lam (1 + O(p)) + O(p^8)   at theta = 0,
    v_old - v* = O(p^5)   at the sections (equivalently O(p^4) between sections).       (2.1)

The section value is **smaller** than the generic one (`p^7 < p^6`, `p^5 < p^4` for `p < 1`); it is a
sharpening, and both hold at sections. In `D0` (divide by `Delta = 2 pi a0 p^3`) the generic shift
gives `D0(C_old - C*) = O(p^3)`, the sharp one `O(p^4)`; the program checks `6-3 = 3`, `7-3 = 4`.

## 2. Class A: which items carry direction-free

A class-A conclusion is a **bound**, a **limit**, or a **window increment**, proved in the
coordinates of (1). It is *direction-free* when it carries to the barrier **whichever** of the pair
`C_old`/`C*` it is stated for. Two kinds are direction-free; one is not.

**(i) The `v`-conclusions.** Suppose a consumer gives `|w| <= B` for `w` equal to either `v*` or
`v_old`. Since `v_old = v* + O(p^4)` by (1.2), the triangle inequality in *either* order gives
`|the other| <= B + K p^4` with the same `K`. The barrier consumes such a conclusion in one of two
forms: a band `|v| <= V`, or a limit `v -> 0` (for which `B(p) + K p^4 -> 0`). The enlarged band does
not break row 4: the `v`-dependence of `D0 C*` enters at `p^5 Theta v`, with `Theta = (2 gamma/sqrt K)(3X/8 -
1/4) Y1` nonzero ([h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md)); on `|v| <= V = O(1)`
this is `O(p^5)`, and growing `V` by `K p^4` changes it by at most `O(p^5 * K p^4) = O(K p^9)`, below
the `p^4` leading term. Hence a `v`-conclusion carries whichever
object it is stated for. This covers **h331, h64 L4/S3, d1-d3**. The triangle inequality itself is the
hand step above; the program restates this carry (`the_v_conclusion_carry_is_direction_independent`),
checks the band-cost arithmetic (`the_class_A_band_cost_is_below_the_row4_reserve`), and states the three
carries (`a_class_A_bound_carries_to_the_physical_v`, `a_class_A_limit_carries_to_the_physical_v`,
`class_A_window_is_two_endpoint_shifts`).

**(ii) The coarse `D0`-row bounds whose shift is at most the bound.** A coarse bound `|D0 X| <= M p^b`
carries direction-free when the `D0`-shift `s` satisfies `s <= b`: the shift is absorbed by the
constant. Here

- `D0 phi` shifts by `p^3` (an inner `O(p^6)` entry divided by `Delta = p^3`) and its bound is `p^3`;
  so `h332`'s C2 and `h323`'s J6 carry, with a larger constant;
- `D0 c` shifts by `p^3` (`c = k·m`, an `O(p^6)` frame entry divided by `Delta`) and its bound is
  `p^2`; so `h322`'s `c`-row carries.

The program checks `p^3 <= p^3` and `p^3 <= p^2`
(`the_coarse_row_bounds_carry_when_the_shift_is_at_most_the_bound`).

**(iii) The one class-A item that is not direction-free.** `h332`'s coarse bound `C1` `|D0 C| <= M1
p^4` has `D0`-shift `p^3`, and `p^3 > p^4` for `p < 1`; so `C1` for the *other* object would read
`|D0 C| <= K p^3`, a *weaker* bound (`p^3 > p^4`) that the H33 traverse would not accept. `C1` must
therefore be stated for `C*` (equivalently, `C1` for `C_old` would need the sharp `R1`, whose section
shift in `D0 C` is `p^4`). The program checks `p^4 < p^3`
(`the_coarse_D0C_bound_is_the_one_class_A_item_that_needs_the_reading`). The audit finds no consumer
stating `C1` for `C_old`; `h332` line 85 refuses even the refined row. `C1` is the only class-A item
the direction analysis cannot carry. The chart/`P1` uses below are not carried by (i) or (ii) either
and need the convention (CONV).

**Why this is new.** The earlier pass carried each class-A conclusion *from* `v*` *to* `v_old` and so
its reading had to cover **all** of class A. Here the `v`-conclusions and the coarse `D0 phi`/`D0 c`
bounds are direction-free, so the reading no longer has to cover them. What remains in class A is
`C1` plus the chart/`P1` uses (`h41-section-chart-uniform`, `r2-g2-family-constants`,
`r2-g6c-h63-F-perturbation`), which need only (CONV). So the class-A part of the reading shrinks from
"every class-A consumer" to `C1` and those three chart/`P1` uses.

**The class-A consumers, reopened** (lines verified this session, with the direction-free verdict):

- **h331** — J1 (line 12) is the rate law `D0 C = O(p^4)`, `D0 phi = C - sigma p + O(p^3)` of note
  183 (2), in coordinates (1). Conclusion `v^2 <= 8M eps + 2M c1 lambda p` is a `v`-bound; carried by
  (i). Class A, direction-free.
- **h332** — C1 (69) `|D0 C| <= M1 p^4` is the **one** class-A item that needs the reading (iii);
  C2 (70) `|D0 phi - (C - sigma p)| <= M2 p^3` is direction-free by (ii). Line 85 declines the
  refined row.
- **h322** — line 62 `c = sigma p + O(p^2)`, line 287 "rows may still be needed for H33". `c` and
  `D0 c = O(p^2)` are direction-free by (ii).
- **h323** — lines 66-67: J6 `D0 phi = C - sigma p + O(p^3)`, `C - sigma p = p^2 v`. Direction-free
  by (ii); found by the earlier pass (missed by the audit table).
- **h64 L4/S3** — L4 (145) uses h331; S3 (220) reads `D0 C = O(p^4)`, `D0 phi = C - sigma p +
  O(p^3)`. The `v`-part is direction-free by (i).
- **d1-d3** — section 5 item 3 `v -> 0` from h331. Direction-free by (i).
- **h41-section-chart-uniform** (108-121, 144), **r2-g6c-h63-F-perturbation** (24-30),
  **r2-g2-family-constants** (45, 70, 234-242), **r2-g3-*** (26, 45, 58, 64, 265), **h42** (53) —
  charts, `P1`, and rates read in (1); rate items are coarse bounds, direction-free by (ii). Class A.

## 3. The classification is a type obstruction

Why does `CLASSIFICATION` fail to be a theorem? Not because a size is missing, but because of its
*type*: every class-B and class-C consumer, and `h332`'s coarse `D0 C` bound `C1`, derives its rows
in the coordinates of note 183 (1). This is a claim about the **content of named lines of other
files**. The chemlean language (`chemlean/docs/specs/language.md`) has terms that are numbers and
relations between them; `unknown`, `given`, `show` range over quantities, with **no term for a file
or a line**. No well-formed chemlean proposition *is* the classification, so no program can prove it,
whatever the sizes. The `sorry` states the reading because the step is not in the language.

Two consequences, both carried through:

- **The lemma as posed cannot be strictly closed.** Strict closure needs every input shown and no
  read-only join; the classification is such a join and nothing can remove it, so `strict_closed =
  false` is forced by the type. The honest status is `reduced`.
- **The risk the reading carries is bounded and small.** A missed use would change *which object* a
  consumer is stated for. For the `v`-conclusions and the coarse `D0 phi`/`D0 c` bounds that does not
  matter at all (Section 2); in class A only the coarse `D0 C` bound `C1` and the chart/`P1` uses are
  exposed. For class B and class C it changes a label, not the method: every derivation found is in
  (1), and Section 4's grep shows no positive consumer mentions `C_old`.

## 4. The classification is one convention plus one grep

The tree's leaves are all about the system (1) of note 183 — the sentence "All coordinates
henceforth refer to (1)" fixes the object every H3-H6 leaf reasons about. So:

- **(CONV) the convention.** Note 183 (1) is the coordinate system of the tree. This is a *definition*,
  the same kind of datum as "`v = (C - sigma p)/p^2`"; it is not an inference and carries no risk.
- **(GREP) the grep.** The only question is whether any consumer's *positive* use switches to a
  physical `C`. The command (in `three_bodies/leaves/`, this session):

  ```sh
  grep -l 'C_old' h331*.md h332*.md h322*.md h323*.md h41-*.md h44-*.md h5-*.md \
       h24-*.md h42-*.md h43-*.md r2-g2-*.md r2-g3-*.md r2-g6c-*.md
  ```

  returns **nothing**: no consumer leaf contains `C_old` (or `v_old`, or `C_{old}`, or `v_{old}`).
  The only leaves naming `C_old` are the source/refutation leaves (`r2-g5-second-order-averaging`,
  `r2-g5-source-ledger`, the `r3-k4-cnew-*` reconciliation leaves) and the round-4 reconciliation
  siblings. So no positive consumer is stated in the physical coordinates.

  **The grep's strength, stated honestly.** It rules out only the literal strings `C_old`/`v_old`; it
  cannot exclude a consumer reasoning in physical coordinates while naming its variable `C` (the
  pre-ROUND2 convention). The fallback is a reading of prose: h3-transfer section 2 shows h332's
  (3.1) is false for `C_old`, which forces h332 into (1), but that is itself proved-conditional on
  S-avg/S-torque. So (GREP) is evidence for the reading, not a proof of it.

By Section 2, the `v`-conclusions and the coarse `D0 phi`/`D0 c` bounds do not even need (GREP): a
mislabelled one is harmless. So the reading is confined to class B, class C, `C1`, and the chart/`P1`
uses, with content (CONV) plus (GREP). The earlier pass instead listed roughly forty separate
line-readings covering all of class A.

**One bookkeeping correction to the earlier pass.** It wrote that
[r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md)'s "own `N0` is
false as written". The leaf's own verdict says the opposite: `N0` (the normal form is defined on the
tube of `K`) is a **gap** — a demand on `h21` that nothing in the repo settles — not a false
statement. Corrected here; it does not change a class (the leaf is class C: the physical comparison
itself, its error `C p^5 d^(-a')` being the generic shift).

## 5. The table, and the newest leaves

The classes: **(A)** a bound/limit/window of `v`, or a coarse `D0`-row bound — the `v`-conclusions
and the `D0 phi`/`D0 c` bounds need no reading (Section 2); among class A the coarse `D0 C` bound `C1`
and the direct chart/`P1` uses are exposed; **(B)** a refined row `D0 C = p^4 [Lambda X Y1 + O(p)]`, the slow pair `+-p^2 sqrt Lambda e`,
or the gap `kappa p^5` that comes from it — the label is load-bearing; **(C)** a pointwise value of the
state (the orbit in the `p^M` tube) — the label is load-bearing, handled by route B.

| leaf | line | class | what the reopened read found |
|---|---|---|---|
| h331 | 12, 33, 52-63, 168 | A | rate law (1); bound of `v`; add `O(p^4)` |
| h332 | 61, 69-71, 85, 93, 160-281 | A | C2 in (1); **C1 the one exposed class-A item**; line 85 declines the refined row |
| h322 | 62, 265, 287 | A | `c = sigma p + O(p^2)`; rows for H33 |
| h323 | 66-67 | A | J6 `D0 phi = C - sigma p + O(p^3)` — missed by the audit table |
| h64 L4/S3 | 145, 220 | A | h331's conclusion; note 183 (2) |
| d1-d3 | 5.3 item 3 | A | `v -> 0` from h331 |
| h41-section-chart-uniform | 108-121, 144 | A | `C` as chart coordinate in (1); no `C^8` join |
| r2-g6c-h63-F-perturbation | 24-30 | A | P1 for the system in (1) |
| r2-g2-family-constants-s6c | 45, 70, 234-242 | A | chart variable `v` of (1) |
| r2-g3-slice / first-return / shear | 26, 45, 58, 64, 265 | A | `c = sigma p + O(p^2)` in the averaged chart |
| h42-exact-reduced-return | 53 | A/none | `c = sigma p + p^2 v`; no `C` row |
| h41-graph-transform-gap | 64-65, 97-110 | B | rate `1 - kappa p^5`; margin `p^4` |
| h41-averaged-closeness-c8 | 305 | B | gaps of the order-`n` map |
| h44-shadow / h44-tube-entry | 33-34, 40-62, 97, 215 | B | gap `kappa p^5`; tube `p^M` |
| h5-hyperbolic-max-step | 55-70 | B | `gamma = c p^5`; only `gamma > 0` used |
| h5-two-sided | 43-70, 172, 180 | B | rate `1 +- kappa p^5` |
| h5-graph-crossing | 211 | B | `a = kappa p^5 > b` |
| h24-slow-row / h24-lambda | 12, 34, 51, 107 | B | torque from the averaged potential; slow pair |
| r2-g6c-h62-return-rows | 60, 70, 144, 297 | B | `R_0` the explicit circle-mean row |
| r2-g6c-h63-twist | 47, 149 | B | `z_*` the zero of the `C*` rows |
| r2-g6c-h64-width-exponent | 86, 194 | B | gap `kappa d^a3 p^5` |
| r2-g2-corrected-interface / p0-ledger / joint-regime / graph-transform-d-dependent / scaled-secular | see header | B | slow eigenvalue, rate `kappa p^5`, `e(t)^2 = 1 - 2t/(rho K)` |
| h5-graph-crossing | 21, 29, 134 | C | `Z1`, `Z2`, tube: the actual orbit in (1) |
| r2-g2-normal-form-domain | 44-58, 224-232 | C/harmless | the physical comparison itself; `N0` a gap |

**The newest leaves, now listed.** The earlier table predates the round-4 batch. These are the
reconciliation leaves (they build the object in (1) themselves), not consumers needing a
classification; they are listed so the audit is exhaustive: [map-h33-transfer](h4-k4-cnew-map-h33-transfer.md)
(H33 lifted to the section map `v_P`; joins `J-L`, `J-G`, `J-A`), [section-cohomology](h4-k4-cnew-section-cohomology.md)
(the section change `Chi_P`, `C_P = C*`), [map-circuit-rows](h4-k4-cnew-map-circuit-rows.md) (the four rows on the
first-return map), [map-covariance-sign](h4-k4-cnew-map-covariance-sign.md) and
[covariance-and-sign](h4-k4-cnew-covariance-and-sign.md) (label covariance; R1 ripple),
[exact-poincare-skew-map](h4-k4-cnew-exact-poincare-skew-map.md) and
[map-h4-two-ends](h4-k4-cnew-map-h4-two-ends.md) (the exact section map; the two-end pullback),
[exhaustive-circuit-rows](h4-k4-cnew-exhaustive-circuit-rows.md) (the circuit torque), and
[scalar-h-normal-form](h4-k4-cnew-scalar-h-normal-form.md) (the scalar `H` normal form; supplies
S-lie/S-H). None needs a reading: each builds its object on the section or in (1).

Leaves with **no** use of `C`/`v` (grep, every hit read): h311, h313, h314, h321, h42-area-density-and-crossing,
h43-*, r2-g6c-h61-*, h62-angular-root, h62-perturbation-rates-xi3, r2-g6c-h65, r2-g6c-h66, the r2-g3 topology
leaves, r2-g3-exact-return-on-graph-loops, r2-g2-arc-field-bounds, r2-g2-one-frequency-averaging.

**Result.** Every class-A and class-B consumer derives its rows in the coordinates of note 183 (1);
the only class-C consumers are `h5-graph-crossing` `Z1`, `Z2` (and harmlessly
`r2-g2-normal-form-domain-contains-arc`). By Section 2 the `v`-conclusions and the coarse
`D0 phi`/`D0 c` bounds carry even if mislabelled, so in class A only `C1` and the chart/`P1` uses are
exposed. This is the reconciliation the task asks for; it holds by (CONV) and the grep.

## 6. R1 is retired: no positive consumer needs the sharp section bound

`R1` = `C_old - C* = O(p^7)` at sections (equivalently `O(p^5)` in `v`), the sharpening of the generic
`O(p^6)` (1.2). No positive consumer needs it:

- **Class A / H33old.** [r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md) section 8, item 3:
  "(H33old) needs only `|C_old - C_new| = o(p^3)` at sections; the named `p^7` is far more." Indeed
  `O(p^6) = o(p^3)`. The transfer adds `2 b0 |v_old - v*| <= 2 b0 K p^4`, absorbed into
  `2 M' eta lambda p` for small `p`.
- **The summed transfer.** [h4-k4-cnew-summed-lipschitz-transfer](h4-k4-cnew-summed-lipschitz-transfer.md)
  section 7, item 3: "Only `|v_old - v_new| = O(p^5)` at sections is used; `o(1)` in `v` would do."
  `O(p^4) = o(1)`. The telescoping identity holds with `p^4`.
- **H4 route B.** [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) and
  [h4-k4-cnew-transfer-two-ends](h4-k4-cnew-transfer-two-ends.md): the physical orbit enters H4/H5
  at the two traverse ends only, through the exact energy identity; no `v`-shift is used.
- **Class B, C** are in the coordinates of (1); no physical shift.

**What `R1` is used for.** Only **negative** statements: (a) the refutation that `C_old` has the
`p^4 J` term in `D0 C` (section-shift subset (b), (6.2)); (b) the per-circuit non-monotonicity of
`v_old` (per-circuit-monotone Part B). Neither is a premise of the positive barrier: using `C*` is
valid whether or not `C_old`'s row fails. The program checks the arithmetic (`p^6 <= p^3` for
`p <= 1`; `O(p^4)` in `v` is `o(p)`).

## 7. The two cited size inputs

- **S-LIE / S-H.** `L o Phi = L` exactly, the maps canonical and smooth on the shrunk chain, and
  `||t||_{k,D_k} <= K_t p^6`, `||t - {H,G}||_{k,D_k} <= K_H p^12`. **Proved-conditional** in
  [h4-k4-cnew-cstar-sh-remainder](h4-k4-cnew-cstar-sh-remainder.md) (S-H in full, its section 4,
  conditional on the seven named steps T-Taylor, T-Leibniz, T-flows, J-chart, J-multipole, S-nf,
  S-H) and in
  [h4-k4-cnew-scalar-h-normal-form](h4-k4-cnew-scalar-h-normal-form.md) (S-lie, S-H, S-K, S-p, J-xi
  at the scalar level, given T-flow, T-Cauchy, L-N185). The classification uses only the two facts
  `t = O(p^6)` and `L o Phi = L`.
- **J-WEIGHTS.** `||G_I||_{C^{k+1}} <= C_k p^6`, `G_II` weight 9, later maps weight 12. Leading
  quadrupole part: the definition leaf's `K0` (proved, and re-derived in
  [h4-k4-cnew-scalar-h-normal-form](h4-k4-cnew-scalar-h-normal-form.md) section 7). Tail: the
  multipole bound `|<Psi>| <= C_Psi p^6 xi^3`
  ([h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md), proved-conditional on `G-geom`,
  `G-series`, `H-mean`). This is the sibling's `(H-W)`, not a new statement. It is **strictly
  smaller** than the audit leaf's `NF_SIZES`.

**Importable, once the siblings stabilise.** Chemlean can *import* a sibling's theorems
(`use("name")`). The recommended assembly step, which turns these two citations into program-level
dependencies, is

```python
sh = use("h4-k4-cnew-cstar-sh-remainder")        # sh.S_H_the_Lie_remainder_of_the_one_function_H()
sc = use("h4-k4-cnew-scalar-h-normal-form")      # sc.S_H_..., sc supplies S-lie/S-K/S-p
```

This was verified to run this session (the sibling loads in about 20 s); it is left out only because
the siblings are round-4 files that other agents may still be editing, so a leaf depending on one can
fail spuriously. The prose citation carries the same content.

## 8. The rigorous alternative: the section-only route

The classification is an artifact of **route 1**, which builds the barrier from the *flow* normal form
of note 183 (1) and so must ask "is a consumer in (1) or in the physical chart?". There is a **route
2** that does not face the question: build the exact symplectic **first-return map `P_p`** on the
fixed-energy, fixed-`L`, rotation-quotient section `Sigma`, and normalise **that map**. On `Sigma`
there is no change of variables to reconcile: the barrier's ingredients are constructed as functions
on `Sigma`, and "the physical orbit" is the orbit of `P_p`. The round-4 leaves carrying this route are
[h4-k4-cnew-exact-poincare-skew-map](h4-k4-cnew-exact-poincare-skew-map.md) (`P_p` exists, is
symplectic on `Sigma`, has the skew split),
[h4-k4-cnew-section-cohomology](h4-k4-cnew-section-cohomology.md) (the section change `Chi_P` and the
identification `C_P = C*`, with **no** small divisor),
[h4-k4-cnew-map-circuit-rows](h4-k4-cnew-map-circuit-rows.md) (the four rows on `P_p`),
[h4-k4-cnew-map-covariance-sign](h4-k4-cnew-map-covariance-sign.md),
[h4-k4-cnew-map-h33-transfer](h4-k4-cnew-map-h33-transfer.md) (H33 transfers word for word, using only
the map's coarse rates `J-L`, `J-G`, `J-A`), and
[h4-k4-cnew-map-h4-two-ends](h4-k4-cnew-map-h4-two-ends.md) (the two-end pullback).

**Why this removes the classification.** In route 2, `C_P = C(|L|, H_P)` is *defined on `Sigma`* and
identified with `C*` by the section cohomology, not by a flow change. A consumer stated on `P_p` is a
statement about `Sigma`; with no second chart to compare, "which coordinates is it in?" has a
constructional answer, not a reading.

**Status of route 2 (honest).** It is not closed, and its inputs are not this leaf's: `S-return`,
`S-assemble`, `S-xi`, `J-flow`, `J-uniqueness` (section-cohomology); `M-sec`, `M-tail`, `M-2nd`,
`M-scale`, `J-row12`, `J-row3` (map-circuit-rows); `S-sec`, `S-nat`, `S-rows`, `S-phys`
(map-covariance-sign). It is an *alternative assembly*, not a closure: it shows the classification is
**not forced**, a route-1 artifact, and exhibits a reconciliation that does not need it.

## 9. What remains, and why strict closure fails

1. **CLASSIFICATION** — the reading (CONV)+(GREP). Section 3 shows this is a **type obstruction**: it is
   a claim about the content of named lines of other files, and no chemlean term names a line. It
   therefore cannot be a theorem, and this is exactly why `strict_closed = true` is unreachable for
   the lemma as posed. Most of class A does not need it (Section 2); in class A the coarse `D0 C`
   bound `C1` and the chart/`P1` uses do.
2. **S-LIE / S-H** — cited from [h4-k4-cnew-cstar-sh-remainder](h4-k4-cnew-cstar-sh-remainder.md)
   and [h4-k4-cnew-scalar-h-normal-form](h4-k4-cnew-scalar-h-normal-form.md) (proved-conditional).
3. **J-WEIGHTS** — cited from the definition leaf's `K0`, [h4-k4-cnew-scalar-h-normal-form](h4-k4-cnew-scalar-h-normal-form.md),
   and [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md) (proved-conditional).
4. **R1** — retired; a true sharpening used only in the negative statements.

Nothing here closes. `status = reduced`; `strict_closed = false`. The residual inputs are the two
*cited* size statements (proved-conditional in named siblings) and the *read* classification (a type
obstruction). The new content of this pass: the `v`-conclusion and coarse-`D0`-row carries are
direction-free (Section 2), so the reading's class-A part shrinks to `C1` and the three chart/`P1`
uses; the classification is one convention plus one grep (Section 4); and the section-only route is
exhibited as an assembly that does not need the classification at all (Section 8).

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-classification-closure.chem.py`: "not finished (26
theorems; resting 4 on sorry, 15 on assumptions)". `uv run chemlean --sorries` on the same file lists
exactly `CLASSIFICATION_is_a_reading`, `SLIE_SH_maps_and_increment` and `J_weights_generator_sizes`,
each "waiting for it: theorem 'h4_k4_cnew_classification_closure'"; the fourth theorem resting on
`sorry` is the assembled theorem. `uv run ruff check` and `uv run ruff format --check` on this leaf
pass. No float run. The full test suite and `--sorries` on `general_theorem.chem.py` were **not** run
(they belong to the final judge). This leaf imports nothing and edits no other file; no other
worktree, chemlean, or round-1/2/3 leaf was touched; nothing was committed. The only shell steps are
the `grep`s of Section 4.
