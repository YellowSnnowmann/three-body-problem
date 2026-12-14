# m1-extract-b4-s1-excursions-parent-assembly: mechanical micro-ledger

Workflow m1 extract step for the child `b4-s1-excursions-parent-assembly` under parent `S1` of
[`LEAF_B.md`](../../../LEAF_B.md) (row S1: "An admitted exterior launch: Keep all gaps >= d up to
re-entry, or for the entire final leg. A spin value at one endpoint does not suffice."). Read-only:
no existing leaf, program or ledger is edited, and no proof program is written. This file only
splits the child's remaining claim into elementary obligations and names what is ineligible.
Nothing here closes `S1` or the child, and no row is a self-declared strict closure.

## Exact remaining claim of the child

The child [`b4-s1-excursions-parent-assembly`](b4-s1-excursions-parent-assembly.md) assembles the
group's S1 leaves into one parent theorem: for every **admitted outbound launch** it claims items
1-6 of its section 2 (inner gap, far gaps, nearest pair, element persistence, re-entry, final leg),
the complete grazing triage (CLEAR / BAND / NOT ADMITTED), and the P2/P3 equality interface. Its
own status is **proved-conditional**: DR (the one-excursion drift) and TAIL are theorem
hypotheses; the grazing BAND is a named `sorry`; P2/P3 and the uniform S2 launch margin are open.
The remaining claim under the strict rule is therefore the scalar assembly skeleton that survives
once every flow, join, source and sorry is removed. Concretely:

> Given `kappa>0`, `d>0`, `0<=e<1`, `d<=a`, a loss `Loss` and a margin `j_l>0` with
> `J(t)>=j_l-Loss` and `Loss<=j_l/4`, the pericentre `p=a(1-e)` clears `d` by
> `3 j_l/(8 kappa)`; the reverse-triangle gap bounds clear `d`; the pair is nearest when
> `R>=4 a_hi`; the re-entry margin is `3 j_l/4`; the grazing split `j_l>Loss` versus
> `j_l<=Loss` is exhaustive; the final leg has positive clearance when `j_l>Loss`; and the
> equality value `J=0` gives a zero, not a positive, gap.

Every physical reading that turns these scalar inequalities into statements about `r(t)`, the far
gaps, elements or the flow is dropped below with its reason.

## Eligibility rule used

A row is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder that current chemlean can check. No row uses `A06` (FTC2), `A15` (symbolic
trigonometry), wave-integral composition, a cited mathematical source, an unproved read-only join,
external analysis, or numerical evidence. A desired conclusion is never placed among a row's
hypotheses: the drift bounds `da, ds`, the loss bound `Loss*T<=C_L`, and `J(t)>=j_l-Loss` enter
only as scalar hypotheses of the conditional rows. The Kepler facts `r>=p`, `r<=Q`,
`|s|^2=kappa a(1-e^2)` and the Jacobi-gap identification are never assumed; the pure algebra they
would justify is kept, the reading is dropped.

## Notation

`kappa = m1+m2 > 0`; `d>0` the floor; `a>0` the osculating pair semi-axis with
`d <= a_lo <= a <= a_hi`; `e` with `0<=e<1`; `p = a(1-e)`, `Q = a(1+e)`;
`J = kappa a(1-e^2) - 2 kappa d + kappa d^2/a`; `Loss = 2 s_max ds + kappa d^2 da/a_lo^2` with
`s_max = sqrt(kappa a_hi)`; `T = S^{3/2}`; `j_l>0`; `R=|Y|`, `r=|q|`, `r_max=2 a_hi`, `c>=0`.
Status: **CHECKED-P** = a theorem of the child's program already proves the row; **CHECKABLE** =
a substep of a proved theorem, a one-step order fact in the same style.

## Eligible obligations, dependency order

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| PA-01 | none | `kappa>0`, `a>0`; `p=a(1-e)`, `Q=a(1+e)`, `J=kappa a(1-e^2)-2 kappa d+kappa d^2/a` | `J=(kappa/a)(p-d)(Q-d)` | expand `(p-d)(Q-d)=a^2(1-e^2)-2ad+d^2`, multiply by `kappa/a` | CHECKED-P (`J_factorisation`) |
| PA-02 | none | `a>0`, `d>=0`, `d<=a`, `e>=0`; `Q=a(1+e)` | `Q-d>=0` | `Q-d=(a-d)+a e>=a-d>=0` | CHECKED-P (`apo_factor_nonneg_when_d_le_a`) |
| PA-03 | PA-01, PA-02 | `kappa>0`, `a>0`, `d<=a`, `0<=e<1`, `J=(kappa/a)(a(1-e)-d)(a(1+e)-d)`, `J>=0` | `a(1-e)>=d` | `Q-d>=0`; if `Q-d>0` divide `J>=0` by `(kappa/a)(Q-d)>0`; if `Q-d=0` then `e=0,d=a`, so `p-d=0` | CHECKED-P (`pericentre_floor_from_J`) |
| PA-04 | PA-01 | `kappa>0`, `a>0`, `d>=0`, `0<=e<1`, `p=a(1-e)`, `Q=a(1+e)`, `p-d>=0`, `J=(kappa/a)(p-d)(Q-d)` | `J<=2 kappa (p-d)` | `Q-d<=Q=a(1+e)<2a`, so `(kappa/a)(Q-d)<2 kappa`; multiply by `p-d>=0` | CHECKED-P (`pericentre_margin_from_J`) |
| PA-05 | none | `kappa>0`, `a>0`, `d>0`, `d<=a`, `s0^2-2 kappa d+kappa d^2/a>=0` | `s0^2>=kappa d` | `kappa d^2/a<=kappa d` since `d<=a`; rearrange `s0^2>=2 kappa d-kappa d^2/a>=kappa d` | CHECKED-P (`spin_floor_from_J`) |
| PA-06 | none | `kappa>0`, `a>0`, `d>0`, `s0^2=kappa a(1-e^2)`, `s0^2>=kappa d` | `1-e^2>=d/a` | divide `kappa a(1-e^2)=s0^2>=kappa d` by `kappa a>0` | CHECKABLE (first half of `eccentricity_cap_from_spin`) |
| PA-07 | none | `d>0`, `a>0`, `a_hi>0`, `a<=a_hi`, `a>=d` | `d/a>=d/a_hi` | `a<=a_hi` gives `1/a>=1/a_hi`; multiply by `d>0` | CHECKABLE (second half of `eccentricity_cap_from_spin`) |
| PA-08 | none | `s0>=0`, `st>=0`, `s_max>=0`, `ds>=0`, `s0<=s_max`, `st<=s_max`, `st>=s0-ds` | `st^2>=s0^2-2 s_max ds` | if `st>=s0` then LHS `>=0>=-2 s_max ds`; else `(st-s0)(st+s0)>=(-ds)(2 s_max)` | CHECKABLE (substep of `margin_degrade_under_drift`) |
| PA-09 | none | `kappa>0`, `d>0`, `da>=0`, `a_lo>0`, `a0>=a_lo`, `at>=a_lo`, `at<=a0+da` | `kappa d^2/at>=kappa d^2/a0-kappa d^2 da/a_lo^2` | `1/at-1/a0=(a0-at)/(at a0)>=-da/a_lo^2`; multiply by `kappa d^2>0` | CHECKABLE (substep of `margin_degrade_under_drift`) |
| PA-10 | PA-08, PA-09 | as PA-08 and PA-09; `Jt=st^2-2 kappa d+kappa d^2/at`, `J0=s0^2-2 kappa d+kappa d^2/a0`, `Loss=2 s_max ds+kappa d^2 da/a_lo^2` | `Jt>=J0-Loss` | add PA-08 and PA-09; cancel the shared `-2 kappa d` | CHECKED-P (`margin_degrade_under_drift`) |
| PA-11 | none | `C_L>=0`, `j_l>0`, `T>0`, `Loss*T<=C_L`, `T*j_l>=4 C_L` | `Loss<=j_l/4` | `Loss<=C_L/T`; `T*j_l>=4 C_L` gives `C_L/T<=j_l/4`; chain | CHECKED-P (`loss_below_quarter_margin`) |
| PA-12 | none | `j_l>0`, `J0>=j_l`, `Jt>=J0-Loss`, `Loss<=j_l/4` | `Jt>=3 j_l/4` | `Jt>=J0-Loss>=j_l-j_l/4=3 j_l/4` | CHECKED-P (`reentry_margin`) |
| PA-13 | none | `kappa>0`, `j_l>0`, `Jt>=3 j_l/4`, `(p-d)(2 kappa)>=Jt` | `p-d>=3 j_l/(8 kappa)` | divide by `2 kappa>0`; chain `p-d>=Jt/(2 kappa)>=3 j_l/(8 kappa)` | CHECKED-P (`inner_gap_floor_from_margin`) |
| PA-14 | none | `R>=0`, `r>=0`, `c>=0`, `Yq>=-R r` | `R^2+2c Yq+c^2 r^2>=(R-c r)^2` | difference `=2c(Yq+R r)>=0` | CHECKED-P (`reverse_triangle_from_cauchy_schwarz`) |
| PA-15 | none | `c>=0`, `c<1`, `r>=0`, `r<=r_max`, `c r_max+d<=R`, `d>0` | `R-c r>=d` | `c r<=c r_max`; `R-c r>=R-c r_max>=d` | CHECKED-P (`far_gap_bound`) |
| PA-16 | none | `2 a_hi+d<=S`, `R>=S`, `r<=2 a_hi`, `d>0` | `R-r>=d` | `R-r>=S-2 a_hi>=d` | CHECKED-P (`far_gaps_from_section`) |
| PA-17 | none | `2 r_max<=R`, `r<=r_max`, `r_max>=0` | `r<=R/2` | `r<=r_max<=R/2` | CHECKED-P (`nearest_pair_from_section`) |
| PA-18 | none | real `j_l`, `Loss` | `j_l>Loss` or `j_l<=Loss` | total order of the reals: the negation of `j_l>Loss` is `j_l<=Loss` | CHECKED-P (`grazing_trichotomy`) |
| PA-19 | none | `j_l>=0`, `Loss>=0`, `j_l<=Loss` | `j_l-Loss<=0` | subtract `Loss` from `j_l<=Loss` | CHECKED-P (`band_has_no_strict_margin`) |
| PA-20 | none | `kappa>0`, `j_l>0`, `Loss>=0`, `Jt>=j_l-Loss`, `j_l>Loss` | `Jt/(2 kappa)>0` | `Jt>=j_l-Loss>0`; divide by `2 kappa>0` | CHECKED-P (`final_leg_positive_clearance`) |
| PA-21 | none | `kappa>0` | `0/(2 kappa)=0` and not `(0/(2 kappa)>0)` | exact rational arithmetic: numerator `0`, denominator `2 kappa>0` | CHECKED-P (`equality_case_has_no_strict_margin`) |
| PA-22 | none | `j_l>0` | `3 j_l/4>=j_l/2` | `3/4>=1/2`; multiply by `j_l>0` | CHECKABLE (re-admission margin) |
| PA-23 | none | `R>=4 a_hi`, `r<=2 a_hi`, `a_hi>=0` | `r<=R/2` | `r<=2 a_hi<=R/2` (A3 with `r_max=2 a_hi`) | CHECKABLE (nearest-pair instance) |
| PA-24 | PA-01..PA-23 | rows PA-01..PA-23 hold with the same symbols | the conjunction of their conclusions | finite conjunction introduction (the program's `and`) | CHECKED-P (`admitted_launch_assembly`) |

The conditional rows keep `Loss`, `da`, `ds`, `C_L`, `T` as hypotheses. No row asserts DR, the
`C_L = 320 s_max+1` value, or any flow statement.

## Coverage of every case of the child's claim

| Case of the child's claim | Covered by | Status |
| --- | --- | --- |
| item 1, inner gap: `p-d>=J/(2kappa)`, `J>=j_l-Loss`, `Loss<=j_l/4`, floor `3j_l/(8kappa)` | PA-01, PA-03, PA-04, PA-08..PA-13 | eligible scalar skeleton; `r(t)>=p(t)` and the Kepler reading DROPPED (D8) |
| item 2, far gaps: reverse triangle, `R-2a_hi>=d` | PA-14, PA-15, PA-16 | eligible scalar skeleton; Jacobi gaps and `r<=Q` DROPPED (D7, D9) |
| item 3, nearest pair: `r<=r_max`, `R>=4a_hi` | PA-15, PA-17, PA-23 | eligible scalar; identification of the other gaps DROPPED (D9) |
| item 4, element persistence: spin floor, `1-e^2>=d/a` | PA-05, PA-06, PA-07 | eligible spin/eccentricity part; `e<=1-eta/2` needs an extra `eta` relation (D13); `a`-range and `|h|` from DR DROPPED (D1) |
| item 5, re-entry: `J(t1)>=3j_l/4`, margin `>=j_l/2` | PA-12, PA-22 | eligible scalar margin; re-admission A1-A3 and `|h|<=h_max` DROPPED (D13) |
| item 6, final leg: `Jt/(2kappa)>0` when `j_l>Loss` | PA-20 | eligible conditional clearance; TAIL DROPPED (D3); equality DROPPED (D5) |
| grazing triage CLEAR vs BAND | PA-18, PA-19 | eligible exhaustive split; BAND's undecidability and the named sorry DROPPED (D4) |
| NOT ADMITTED (fails A1/A2) | none | definitional branch; ineligible as an obligation (D14) |
| P2/P3 equality: `J=0` gives zero gap | PA-21 | eligible zero-gap arithmetic; the equality case itself DROPPED (D5) |
| S1 + S2 closure, uniform `j_*` at every trip | none | DROPPED (D6) |
| assembly of items 1-6 | PA-24 | eligible conjunction; the physical readings DROPPED (D7-D10) |

Every case of the child's claim appears above. The eligible rows are the exact scalar part of each
case; every other part is in DROPPED with its reason.

## DROPPED (ineligible), with the exact reason

- **D1 -- DR, the one-excursion drift** (`r2-g1-drift-bootstrap-nohit`): the bounds
  `|a(t)-a(t0)|<=da`, `||s|(t)-|s|(t0)|<=ds`, their uniformity in the turn radius `B`, the
  exponent `3/2`, and the first-failure ODE continuation (join J-ode). External analysis and a
  cited conditional theorem; not a scalar implication. Only the conditional consequences PA-08 to
  PA-10 survive, with `da`, `ds` as hypotheses.
- **D2 -- the Beta-type integral `int x^{-5/2}(1-x)^{-1/2}dx<=9x0^{-3/2}`** (`J-int`,
  `b4-s1-excursions-beta-bootstrap`), and the leg-time bound built on it. An integral estimate read
  from another leaf; wave-integral composition is ineligible by the round rule. `A06` (FTC2) and
  `A15` (symbolic trigonometry) are also ineligible and no row imports them.
- **D3 -- TAIL, final-leg integrability** (`T_a`, `T_s` finite and `->0` from the escape-speed
  growth of P1). Open external analysis; `Loss(t)` is not a scalar hypothesis of any eligible row.
- **D4 -- the grazing BAND** `grazing_launch_band_outside_the_spin_margin`. A named `sorry`; its
  undecidability under the one-excursion method is a cited/external statement. Only the exhaustive
  split PA-18 and the sign fact PA-19 are kept.
- **D5 -- P2/P3 equality case** `J_infty=0` at the note-16 critical speed. Owned by node P; open.
  PA-21 checks only that `0/(2kappa)=0` is not positive, not that any departure has `J=0`.
- **D6 -- S2's uniform launch margin** `j_*`, uniform `[a_lo,a_hi]` at every re-entry, and
  `S=S1+S2`. Node S2/M1 obligation, not S1; no row supplies it.
- **D7 -- J-set**: Newton's equations in Jacobi variables and the gap formulas
  `x3-x1=Y+l1 q`, `x3-x2=Y-l2 q`. Unproved read-only join; the scalar bounds are kept, the
  identification is not.
- **D8 -- J-kepler**: the osculating-ellipse facts `r>=p`, `r<=Q`, `|s|^2=kappa a(1-e^2)`, and
  "the position lies on its own osculating ellipse". Cited textbook dynamics, read-only. PA-01,
  PA-03..PA-07 keep only the declared algebra in `p`, `Q`, `J`; the orbit reading is dropped.
- **D9 -- J-vec**: `Y.q>=-R r` and the identification of `|Y+c q|` with the physical far gap.
  Read-only join; PA-14 keeps only the scalar implication from the hypothesis `Yq>=-R r`.
- **D10 -- the instantiation join** between the symbols of separate theorems and the physical
  quantities `s=|s|(t)`, `a=a(t)`, `J=J(t)`. chemlean does not link unknowns across theorems;
  reading them as one state is ineligible.
- **D11 -- `C_L=320 s_max+1` and `Loss<=(320 s_max+1)S^{-3/2}`**
  (`r2-g1-drift-pointwise-from-integrals`). External/cited derivation. PA-11 keeps `C_L` abstract.
- **D12 -- the equivalence `S>=(4C_L/j_l)^{2/3}` iff `S^{3/2}>=4C_L/j_l`**. Needs real-power
  monotonicity beyond a finite polynomial identity; only the `T`-form PA-11 is kept.
- **D13 -- item 4's `e(t)<=1-eta/2` and `|h(t)|<=2h_max`, and item 5's re-admission.** The
  eccentricity cap gives `1-e^2>=d/a_hi>0`, not the quantitative `1-eta/2` without a stated
  relation between `eta` and `d/a_hi`; the angular-momentum bound and the A1-A3 re-check need the
  dropped DR. PA-06, PA-07 and PA-22 keep only the scalar inequalities that do not need DR or an
  extra `eta` hypothesis.
- **D14 -- NOT ADMITTED branch** (fails A1 or A2) and the definitional partition of launches. A
  branch definition, not an implication; no conclusion is proved for it.
- **D15 -- the exact rational `example=` blocks and the "no float" claim.** Instance evidence; they
  decide nothing general. The rows stand without them.
- **D16 -- cited sources** `notes/87`, `notes/89`, `notes/108`, `notes/41`, `notes/16`,
  `notes/103`, and the leaves `s1-escape`, `s1-compact`, `s1-spin`, `r2-g1-*`,
  `b4-s1-excursions-beta-bootstrap`, `b4-s1-excursions-tidal-source-audit`. Cited/read; nothing in
  this ledger rests on them except through a dropped row.
- **D17 -- the radial-clock claim** `dt/R^2=dw/Lambda` with `Lambda>=1-26/S`, and "no term depends
  on the apogee `B` or the trip index". External drift analysis; dropped.
- **D18 -- "the one-excursion floor is uniform and needs no sum over trips"**. A consequence of the
  dropped DR uniformity, not a scalar fact.

## Boundary

This is a mechanical decomposition, not a proof of the child or of `S1`. It does not prove DR,
TAIL, the grazing band, P2/P3, or any S2 margin, and it does not attach the scalar rows to the
flow: those attachments are D7-D10 plus D1. Every eligible row is one exact scalar implication in
the style current chemlean already checks; every piece that needs a cited source, a read-only
join, external analysis, a named `sorry`, numerical evidence, or `A06`/`A15`/wave-integral
composition is named in DROPPED. No node closes; `strict_closed = false`.
