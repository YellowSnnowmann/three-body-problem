# m1-extract-s1-escape-and-return-endpoint-hypotheses: mechanical micro-ledger

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`s1-escape-and-return-endpoint-hypotheses` under parent `S1` in [`LEAF_B.md`](../LEAF_B.md).
It is read-only: no existing leaf, program or ledger is edited, and no proof program is written.
It extracts only elementary obligations that current chemlean could check as exact algebra,
order, substitution or quotient/remainder steps. Nothing here closes `S1`, and no row is a
self-declared strict closure.

Read for this step: [`s1-escape-and-return-endpoint-hypotheses.md`](s1-escape-and-return-endpoint-hypotheses.md)
and its chem file `s1-escape-and-return-endpoint-hypotheses.chem.py`, plus the one directly
linked dependency ledger [`s1-far-gaps-and-pair-identity.md`](s1-far-gaps-and-pair-identity.md)
where the `J` quantity and the `d <= a` correction come from.

## The exact remaining claim of child S1

`LEAF_B.md`, row `S1` (read): **"Keep all gaps >= d up to re-entry, or for the entire final
leg. A spin value at one endpoint does not suffice."**

The leaf splits this into: (a) an excursion from launch (`R = S`, outward) to re-entry
(`R = S`, inward), keeping all gaps `>= d` throughout, with the endpoint margin degraded by an
additive `Loss`; (b) a final leg with no return, kept `> d` for all later times. The leaf's own
status is **proved-conditional**: the hand-over follows from one named hypothesis, DR (the
pointwise drift lemma, chem `sorry drift_over_excursion`), which is not in the repo. So the
claim to split is:

> Under the stated scalar hypotheses, the `J`-identity and the `d <= a` pericentre branch give a
> positive pericentre margin `A >= J/(2 kappa)`; the drift losses in `s^2` and in `kappa d^2/a`
> subtract additively, giving `J(t) >= j_l - Loss`; a positive margin forces every gap `> d`;
> and `R >= 2 a_hi + d` with `r <= 2 a_hi` makes both far gaps at least `d`.

The conditional hand-over, the drift lemma DR itself, the exponent, the final-leg tail and the
uniform-margin obligations are not part of the eligible algebra. They are named in DROPPED.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar hypotheses and whose one step is finite algebra, order, substitution, or
quotient/remainder, with no cited source, no unproved read-only join, no external analysis and
no numerical evidence. Desired conclusions are never moved into the hypotheses. Geometric
antecedents (`r >= a(1-e)`, `|s|^2 = kappa a(1-e^2)`) are used only as the exact antecedents of
a scalar implication, never asserted as proved. `A06`, `A15`, wave-integral composition and any
integral or trig atom are excluded: the child's only such need is the DR/tide integral, which is
dropped in D1 and D15.

## Eligible ledger (SH-01 to SH-12, dependency order)

Legend: `J = kappa*a*(1-e^2) - kappa*d*(2 - d/a)`; `A = a*(1-e) - d`; `Loss = 2*smax*ds +
kappa*d^2*da/alo^2`. Every row is one step. No row needs a new proof rule, an integral, a trig
atom, or a cited source.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| SH-01 | scalars `kappa,a,d,e` with `a != 0`; `J = kappa*a*(1-e^2) - kappa*d*(2 - d/a)` | `J*a = kappa*(a*(1-e) - d)*(a*(1+e) - d)` | multiply out `J*a`, use `a*(d/a)=d`, collect to `kappa*((a-d)^2 - a^2 e^2)`, then factor as a difference of squares |
| SH-02 | `kappa>0`, `a>0`, `e>=0`, `d>0`, `d<=a`, `J` as above, `J>=0` | `a*(1-e) >= d` | multiply `J>=0` by `a>0`; SH-01 factors it as `kappa*(a(1-e)-d)*(a(1+e)-d)`; the second factor is `>= a-d >= 0` and `kappa>0`, so the first factor is `>= 0` |
| SH-03 | `kappa>0`, `a>0`, `e>=0`, `e<1`, `d>0`, `A = a*(1-e) - d`, `A>=0`; `J` as above | `2*kappa*A - J = kappa*A*(A+2*d)/a >= 0`, hence `A >= J/(2*kappa)` | substitute `A`; expand `A*(A+2d) = (a-d)^2 - a^2 e^2`; SH-01 gives `J = (kappa/a)*A*(A+2d)`; the right side is `>= 0` because `A>=0`, `d>0`, `a>0`, `kappa>0` |
| SH-04 | `kappa>0`, `a>0`, `e>=0`, `e<1`, `d>0`, `d<=a`, `J` as above, `J>=0` | `a*(1-e) - d >= J/(2*kappa)` | apply SH-02 to obtain `A>=0`, then apply SH-03 |
| SH-05 | `ds>=0`, `s>=ds`, `s<=smax`, `s2>=s-ds` | `s2^2 >= s^2 - 2*smax*ds` | `s-ds>=0` so `s2^2 >= (s-ds)^2`; expand to `s^2 - 2*s*ds + ds^2`; `ds^2>=0` and `s<=smax`, `ds>=0` give `-2*s*ds >= -2*smax*ds` |
| SH-06 | `kappa>0`, `d>0`, `alo>0`, `a>=alo`, `a2>0`, `a2<=a+da`, `da>=0` | `kappa*d^2/a2 >= kappa*d^2/a - kappa*d^2*da/alo^2` | reciprocal monotonicity `1/a2 >= 1/(a+da)`; `1/a - 1/(a+da) = da/(a*(a+da)) <= da/alo^2` since `a>=alo` and `a+da>=alo`; multiply by `kappa*d^2>0` |
| SH-07 | `kappa>0`, `d>0`; `J(t0) = s0^2 - 2*kappa*d + kappa*d^2/a`, `J(t0)>=jl`; `s^2 >= s0^2 - 2*smax*ds`; `kappa*d^2/a2 >= kappa*d^2/a - kappa*d^2*da/alo^2`; `ds,da,smax>=0` | `J(t) = s^2 - 2*kappa*d + kappa*d^2/a2 >= jl - (2*smax*ds + kappa*d^2*da/alo^2)` | substitute the two lower bounds into `J(t)`, add to `J(t0)>=jl`, and collect the two loss terms (the sum step the chem file leaves by reading) |
| SH-08 | `kappa>0`, `d>0`, `a>=d`; `J = s^2 - 2*kappa*d + kappa*d^2/a`, `J>=j` | `s^2 >= kappa*d + j` | `s^2 = J + 2*kappa*d - kappa*d^2/a >= j + kappa*d + kappa*d*(1 - d/a) >= j + kappa*d`, using `a>=d` |
| SH-09 | `kappa>0`, `a>0`, `d>0`, `j>=0`; `s2 = kappa*a*(1-e^2)`, `s2 >= kappa*d + j` | `1 - e^2 >= d/a` | `kappa*a*(1-e^2) >= kappa*d + j >= kappa*d`; divide by `kappa*a>0` |
| SH-10 | `r>=0`, `r<=2*ahi`, `c>=0`, `c<=1`, `R>=2*ahi + d` | `R - c*r >= d` | `c*r <= r <= 2*ahi`; so `R - c*r >= R - 2*ahi >= d` |
| SH-11 | `kappa>0`, `d>0`, `jl>loss`, `loss>=0`, `J>=jl-loss` | `J/(2*kappa) >= (jl-loss)/(2*kappa) > 0` and `d + J/(2*kappa) > d` | divide the order by `2*kappa>0`; `jl-loss>0` gives strict positivity; add `d` to a strictly positive quantity |
| SH-12 | `m>0`, `p>=d+m`, `r>=p` | `r>d` | chain `r >= p >= d+m > d` |

## Coverage of every case of child S1

| case of the S1 claim | eligible rows | what is dropped |
| --- | --- | --- |
| `J` identity and the `d<=a` pericentre branch (the admission threshold) | SH-01, SH-02, SH-03, SH-04 | the osculating-ellipse reading behind `J` (D7) |
| Pericentre margin `A >= J/(2 kappa)` | SH-03, SH-04 | none beyond D7 |
| Spin floor `s^2 >= kappa*d + j` | SH-08 | `s` is a magnitude / vector-to-scalar step (D8) |
| Eccentricity cap `1-e^2 >= d/a` | SH-09 | none beyond D7 |
| Drift loss in `s^2` | SH-05 | the drift premise itself (D1) |
| Drift loss in `kappa*d^2/a` | SH-06 | the drift premise itself (D1) |
| Additive total loss `J(t) >= j_l - Loss` | SH-07 | DR supplies `da, ds` (D1) |
| Degraded hand-over margin | SH-04, SH-07, SH-11 | the assembled `s1_hands_over_margin` needs DR (D11) |
| Inner gap `r > d` during the excursion | SH-12 | `r >= a(1-e)` Kepler join, and the claim that the gap follows from DR without NOHIT (D7, D10) |
| Both far gaps `>= d` | SH-10 | `r <= a(1+e) < 2 a_hi` and `R=S>=2a_hi+d` as physical conditions (D12) |
| Final leg, no return | none | all of it: TAIL, integrability, the infinite-tail clearance (D3, D4) |
| Equality case `J_infty = 0` | none | node P2/P3 (D5) |
| Uniform margin and iteration over trips | none | supplied by S2/R/M1, not this child (D6) |
| DR, its uniformity in the turn radius, and its exponent | none | named `sorry` / external analysis (D1, D2) |

Every part of the child's claim appears either as an eligible row or in DROPPED with its rule.
No eligible row assumes a desired conclusion. SH-05 and SH-06 are the two halves the chem file
checks separately; SH-07 is exactly the "two-line sum" the leaf records as a join, now made an
explicit order step.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D1 | DR, `drift_over_excursion`: `\|a(t)-a(t0)\| <= da`, `\|\|s\|(t)-\|s\|(t0)\| <= ds` with `da,ds <= C*S^-gamma`, uniform in the turn radius `B` | named `sorry`; perturbed-flow drift needs external dynamical/perturbation analysis and the tide-integral estimate (notes 89/108). Not a finite algebra step and not provable in current chemlean |
| D2 | the exponent claim `gamma = 5/2`, and the leaf's own `S^(-3/2)` estimate from `int R^-3 dt` | asymptotic integral estimate, an unaveraged sketch the leaf itself calls "not a proof"; numerical evidence, no exact step |
| D3 | TAIL for the final leg: `T_tail(t) = int_t^infty (\|da/dt\| + \|d\|s\|/dt\|) dt` finite and `-> 0` | improper integral to infinity; integrability of the tide bound under `R ~ t^(2/3)`; external analysis that the leaf places in P1/P3, not S1 |
| D4 | the final-leg positive-clearance conclusion `r(t)-d >= (j_l - Loss(t0))/(2 kappa)` for all `t>=t0` | rests on D3 and D1; the infinite-tail conclusion is not a self-contained algebra step. Only the finite scalar machinery survives (SH-12, SH-11) |
| D5 | the equality case `J_infty = 0` (periapse exactly `d`) | node P2/P3; no `j_l - Loss > 0` argument reaches it because `Loss > 0`; external analysis of the critical value; the leaf explicitly does not claim it |
| D6 | uniform launch margin `j_*`, uniform `a_lo, a_hi`, and non-accumulation of `Loss` over trips | supplied by S2/R/M1, not this child; needs unbounded-return analysis (`W(S)=infinity` in note 108); out of scope and external |
| D7 | Kepler joins `r(t) >= a(1-e)` and `\|s\|^2 = kappa*a*(1-e^2)` (joins 1) | cited textbook Kepler dynamics and unproved read-only joins; the join is dropped, while the scalar implications that take them as exact antecedents are kept (SH-09, SH-12) |
| D8 | the vector-to-scalar step from `\|s\|` to the scalar `s` (join 2), and instantiating generic theorems at `\|s\|(t0), \|s\|(t), a(t0), a(t)` (join 6) | read-only joins; chemlean does not link unknowns across theorems |
| D9 | the convention that the S1 section radius `S` is the same at launch and re-entry (join 4) | read from `LEAF_B.md`; a reading join, not proved here |
| D10 | NOHIT on `[t0,t1]` as the standing hypothesis of DR (join 7), and the section-4 claim that the inner gap follows from DR without assuming NOHIT | the geometric inner-gap consequence rests wholly on D1 and D7; dropped. Only the scalar order step SH-12 is kept |
| D11 | `s1_hands_over_margin` as a whole: re-entry admitted with margin `j_l - Loss` on `a in [a_lo, a_hi]` | composes D1 (DR) with the eligible pieces; its A1 axis-range and endpoint admission need DR's `da, ds`. The DR-free algebra survives as SH-04, SH-07, SH-11 |
| D12 | the physical far-gap conditions `r <= a(1+e) < 2 a_hi` and `R = S >= 2 a_hi + d` (A3) | uses the Kepler join and the reading of the S1 section; only SH-10's scalar implication is kept |
| D13 | the alternate apsidal factorisations and the refuted `d <= 2a` variant (part (b) discussion) | the false variant is a counterexample, not a claim to prove; the alternate forms are the same identity as SH-01 and fold into it |
| D14 | the note 87 / note 89 usage checks and the note-108 section-4 energy-per-ascent lower bound | cited sources read only in part or not re-read; external; note 89's constant `2512` is a quoted number |
| D15 | `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, any integral or trig atom | explicitly ineligible by the round rule; the child's only such need is the DR/tide integral, already D1 |
| D16 | every float, decimal or numeric estimate (`C*S^-5/2`, `S^-3/2`, `2512`, `16 a^2/R^3`) | numerical evidence; decides nothing |

## Boundary

This ledger is a mechanical decomposition, not a proof of S1. It does not prove DR, does not
supply the exponent, does not handle the final-leg tail or the equality case, and does not close
S1. Every eligible row is a single exact implication; every piece that needs a cited source, a
read join, external analysis, `A06`/`A15`/wave-integral composition, or numerical evidence is
named in DROPPED. `--sorries` on `general_theorem.chem.py` is unchanged.
