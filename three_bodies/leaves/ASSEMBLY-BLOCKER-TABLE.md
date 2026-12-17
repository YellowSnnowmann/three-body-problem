# Nearest-parent assembly blockers

Date: 2026-12-14. This table consolidates the eleven S/F/H5/T assembly attempts and their
independent reviews. It does not close a child or parent. All eleven remain
`strict_closed = false`. No consumer program was written where the exact child could not be
proved.

The label is the binding reason that existing strict results do not compose into the whole
canonical child:

- `totum-feature`: no open mathematical core is identified; checked statements must still be
  connected by named proof-language features.
- `source-read`: the remaining mathematical input is attributed to a source whose exact statement
  and hypotheses still have to be read and matched. A source citation is not a proof.
- `math-open`: an unproved, false-as-written, or open decision statement remains even if the named
  language features are supplied. Secondary feature and source needs do not remove this label.

All rows have independent reviews. S1's review corrects stale details in its assembly report but
confirms its verdict. F1's review confirms the label and corrects the report's claim about
cross-file composition: totum `use(name)` imports public theorems and propagates unfinished
steps, but no importable strict theorem states F1's missing conclusions.

| Parent | Canonical child | Binding label | Exact remaining step | Feature track / source boundary | Evidence |
|---|---|---|---|---|---|
| S | S1, exterior excursions and the gap floor | `math-open` | Prove the admitted-launch gap floor for every excursion, including compact-launch, grazing-band, degenerate/high-eccentricity and final-leg cases. The strict DR hand proof is conditional on Newton/vector, Kepler, Taylor, FTC/Beta and continuation joins; it does not supply the whole child. | `vectors`, `taylor-mvt`, `integrals-ext`, `series`; the grazing/tangency and P2/P3 equality remain mathematical. The newer certified S1 assembly assigns admission and P2/P3 elsewhere but is also non-strict. | [assembly](s1-strict-assembly.md), [review](s1-strict-assembly.review.md) |
| S | S2, compact encounters and transfers | `math-open` | Prove the spin floor/`NB(d,S1)`, `Q_II`, the pivot and pair identity; carry the gate across all switches; repair and prove the transversal exit statement; decide the compact tail. | `program-formula`, `taylor-mvt`, `integers`, `finite-sets`, `events-happen`, `vectors`, `ode-flow`, `series`, `integrals-ext` are insufficient. Note 107 and KAM/Herman inputs are quoted, not derived here. | [assembly](s2-strict-assembly.md), [review](s2-strict-assembly.review.md) |
| F | F1, exact sign and finite tracking | `math-open` | Decide the rational three-radical energy sign; prove validated-flow enclosure convergence and horizon totality; decide the rational transcendental-image boundary clause `Z_Q`. | `integers`/rational field theory, `ode-flow`, `taylor-mvt`, `events-happen`, `program-formula`; Picard–Lindelöf, interval analysis and regularisation are quoted, not read. The boundary decision remains open. | [assembly](f1-strict-assembly.md), [review](f1-strict-assembly.review.md) |
| F | F2, hit or positive-speed escape | `totum-feature` | Certify that the executed HIT/ESC search is the checked formula and returns the checked witness; prove first-event reachability and general integer/floor arithmetic. | **`program-formula`, `events-happen`, `integers`**; also `ode-flow` for event reachability and `vectors` for code naming. No open mathematical core was found by review. | [assembly](f2-strict-assembly.md), [review](f2-strict-assembly.review.md) |
| F | F3, clearance on the remaining rational zero-energy starts | `math-open` | Supply a finite whole-future certificate for strict clearance (`CLEAR_CERT`) and decide attained ties `m(x)=d` (`TIE`) for every rational start in scope. | Real compactness/infimum support and `program-formula` would only formalise surrounding clauses. No source or language rule supplies the per-start decision. | [assembly](f3-strict-assembly.md), [review](f3-strict-assembly.review.md) |
| H5 | `h5-hyperbolic-max-step` | `totum-feature` | Package the strict scalar row estimates into the finite-row induction and no-reversal argument; state the two-sided symbolic-power envelope and logarithmic length bound; connect the exact return map to hypotheses `(F)` and `(N)`. | **`exp-log`, `ode-flow`, symbolic integer exponents, `finite-sets`**. Note 184 supplies J1/J2 by reading; those hypotheses still require source matching and derivation, not a new mathematical decision. | [assembly](h5-hyperbolic-max-step-strict-assembly.md), [review](h5-hyperbolic-max-step-strict-assembly.review.md) |
| H5 | `h5-two-sided-zero-threshold-decay` | `totum-feature` | State and prove the pointwise envelope `M_j <= C(1+a)^(-min(j,n-j)) <= C exp(-kappa min(j,n-j))`, then join Parts A/B/C over every index without assuming their conclusions. | Since 2026-12-17 the pointwise envelope at each node is shown (`the_pointwise_envelope_over_every_index`); the glue over every index is the one sorry `the_glue_over_every_index_and_the_fixed_band_antecedents` (pointwise finite families). J3's former smoothing-extension gap is now closed mathematically by the independently reviewed `h5-extended-cylinder-lipschitz` hand proof, which is not strict. J1/J2 and J3's explicit fixed-band (D1)/(G1) antecedents remain source joins; the whole child remains non-strict. | [assembly](h5-two-sided-zero-threshold-decay-strict-assembly.md), [review](h5-two-sided-zero-threshold-decay-strict-assembly.review.md), [J3 proof](h5-extended-cylinder-lipschitz.md) |
| H5 | `h5-graph-crossing-contradiction` | `math-open` | Construct the whole-cylinder invariant-graph separation; prove tube entry, shadow and circuit estimates; derive the outer conversion and quadrupole remainder; close Claim T and the reverse crossing. | `events-happen`, `ode-flow`, `exp-log`, `series`, `taylor-mvt`, `vectors`, topology primitives. Notes 184/185 and the Herman theorem are quoted, not read; Z4's strip-to-cylinder extension is unconstructed. | [assembly](h5-graph-crossing-contradiction-strict-assembly.md), [review](h5-graph-crossing-contradiction-strict-assembly.review.md) |
| T | T1, accepted certificates imply their answers | `math-open` | Prove format soundness `sigma(V_j)` for all three real verifiers and replace the osculating `S1.TRUE_ORBIT` floor by a validated enclosure; the present floor makes the claimed soundness false. | `program-formula` binds components to the model but cannot repair the false floor. T2's Taylor, Picard–Lindelöf and interval-analysis inputs remain unproved. | [assembly](t1-strict-assembly.md), [review](t1-strict-assembly.review.md) |
| T | T2, finite checking and non-blocking dovetail | `math-open` | Prove totality, an explicit operation bound and soundness for each concrete format verifier. This requires radical separation/bit-size bounds, the analytic soundness substrate and a uniform modulus; the finite schedule leaves do not supply them. | `program-formula`, `series`, algebraic-radical arithmetic; recursion theory, interval analysis and height/separation sources are quoted, not read. `H_S` and the missing bit bound remain mathematical. | [assembly](t2-strict-assembly.md), [review](t2-strict-assembly.review.md) |
| T | T3, coverage of every remaining rational input | `math-open` | Construct decidable presentations complete and sound for B/P/O on the promise set; decide the `H0(M_c)` alternative and the no-certificate or dynamics-preserving universal-embedding alternatives. | `ode-flow`, `program-formula`; Chazy, Herman, Julliard–Tosel, Pila–Wilkie/Bruns and GMPS are quoted, not read. The coverage core `D4` is open. | [assembly](t3-strict-assembly.md), [review](t3-strict-assembly.review.md) |

## Consequence for the tree

Only F2 and the two discrete H5 children have a feature-led route identified by this pass. F2's
next track is exactly `program-formula` + `events-happen` + `integers`. The other eight children
retain open mathematics after language support. A strict micro-lemma count does not change any row
until a real consumer proves the entire canonical statement and passes independent review.
