# m1-extract-s2-transversal-exit-section: mechanical micro-ledger for child s2-transversal-exit-section under parent S2

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`s2-transversal-exit-section` of parent `S2` (`LEAF_B.md` row `S2`). It is read-only: no existing
leaf, program or ledger is edited, and no proof program is written. It extracts only elementary
obligations that current chemlean could check as exact algebra, order, substitution or
quotient/remainder steps. Nothing here closes `S2`, and no row is a self-declared strict closure.

## The exact remaining claim of the child

`LEAF_B.md`, row `S2` (read): **"An admitted inward crossing, or the initial compact state | Keep
all gaps >= d until the next launch, including an infinite compact tail if there is none. Return a
valid certificate for the next launch. A transfer must use the new Jacobi variables."** The child
[`s2-transversal-exit-section`](s2-transversal-exit-section.md) is the exit-section sub-leaf. Its
own status line calls it a **gap** after an adversarial check, and its closing line names the
unshown step `sorry(uniform_transversality_bound_for_family_of_launches)`.

The corrected statement the file settles on is (lines 213 to 217, 235 to 240):

> For one orbit with (H-lab), all but countably many `S` are good. For good `S`: every `S`-crossing
> is an analytic transversal crossing of a single label branch, `T_out` is finite with `R' > 0` or
> `T_out = T*` (tail or collision); near a start with finite `T_out` and (H-simple), `T_out` and
> the exit state are analytic.

and, from the adversarial correction (lines 89 to 117), a good `S` must in addition lie outside
the union of the jump segments `J_k`; that is hypothesis **(H-jump)**. The genuinely open content
is D2/D3: a uniform transversality bound for a family of launches.

So the claim to split has four mechanical regions: the critical-value bookkeeping of Part A, the
jump-segment bookkeeping of the correction, the three-way exit dichotomy of Part B, and the
scalar division behind the exit-map derivative of Part C. D1 reuses the first two; D2 and D3 are
open and are dropped whole.

## Sources, and what was read

- [`s2-transversal-exit-section.md`](s2-transversal-exit-section.md): **read in full**.
- `LEAF_B.md` row `S2`: **read**.
- [`s2-hysteresis-dwell-time.md`](s2-hysteresis-dwell-time.md): sections 1 to 5 **read** (the
  switch rule, the jump at a switch, the locally finite switch count). This is the only directly
  linked dependency needed to read the jump segments.
- [`b4-s2-tail-exit-section-hjump.md`](b4-s2-tail-exit-section-hjump.md): the status block and
  sections 0 to 1 **read**, to confirm the jump law and the covering refutation that the child
  quotes. Nothing else in it is used.
- Analytic flow, analytic IFT, Sard, Cauchy-Kovalevskaya / Poincare, measure theory, parametric
  transversality: **quoted by the child, not read here, and not used by any eligible row**.
  They are dropped in D11, D16 and D17.
- Notes 38, 39, 143: **not read** (the child says nothing rests on them).
- No paper was read. No float run is used as evidence anywhere.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar or geometric hypotheses and whose one step is finite algebra, order,
substitution, or quotient/remainder, with no cited source, no read-only join, no external
analysis, no unproved hypothesis, and no numerical evidence. A desired conclusion is never
written as a hypothesis. Where a physical reading is needed (that a switch produces the two
values `Rb, Ra`, that a crossing exists, that the flow is analytic), that reading is DROPPED and
only the pure scalar or order statement it would justify is kept. `A06`, `A15` and wave-integral
composition are not used by this child at all (D21).

## Notation

`R_j` is the distance of body `j` from the centre of the other two; `f = R^2`. At a label switch
the labelled radius takes the value `Rb` just before and `Ra` just after; `J = (min(Rb,Ra),
max(Rb,Ra))` is the open jump segment. `B` is the bad set: critical values of the branches
union the jump segments with closed ends. `S` is a section radius in the band `[S1, 2 S1]`,
`S1 > 0`. A prime is a derivative at a stated time. `T_out` is the first return time from an
inward crossing at `t0`, and `T*` the end of the orbit. `h > 1` is the hysteresis factor.

## Eligible ledger (S2X-01 to S2X-14, dependency order)

Every row is one step. `S2X-01`, `S2X-05`, `S2X-06` are exact polynomial or order steps of the
kind the sibling programs already check; `S2X-08` and `S2X-09` are definitional membership steps
of the kind AM-53 to AM-55 use; the rest are order or quotient steps.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| S2X-01 | reals `R, R', f'` with `R > 0` and `f' = 2 R R'` | `f' = 0` iff `R' = 0`; `sign(f') = sign(R')` | `2R > 0`; a positive factor preserves the sign and the zero set of `R'` |
| S2X-02 | real `x` with `x >= 0` and `x != 0` | `x > 0` | order trichotomy: the alternatives are `x < 0`, `x = 0`, `x > 0` |
| S2X-03 | reals `Rb, Ra, S` with `Rb <= S` and `S <= Ra` | `min(Rb,Ra) <= S` and `S <= max(Rb,Ra)` | `Rb` and `Ra` are the two values; the given chain sits between them |
| S2X-04 | reals `Rb, Ra, S` with `min(Rb,Ra) < S < max(Rb,Ra)` | `S != Rb` and `S != Ra` | take cases on which of `Rb, Ra` is the larger; a strict interior point is neither endpoint |
| S2X-05 | reals `S1 > 0`, `Rb, Ra, S` with `Rb <= S1`, `S1 <= S`, `S <= 2 S1`, `Ra >= 2 S1` | `Rb <= S` and `S <= Ra` | chain `Rb <= S1 <= S <= 2 S1 <= Ra` |
| S2X-06 | reals `h > 1`, `Rq > 0`, `Rb` with `Rb = h Rq` | `Rq < Rb` and `Rb - Rq = (h-1) Rq > 0` | multiply `h > 1` by `Rq > 0`; `h - 1 > 0` |
| S2X-07 | reals `Rb, Ra, S` with not `(min(Rb,Ra) < S < max(Rb,Ra))` | not `(Rb < S < Ra)` and not `(Ra < S < Rb)` | contrapositive: `Rb < S < Ra` gives `min <= Rb < S` and `S < Ra <= max`, so `min < S < max` |
| S2X-08 | `C_j` is the set of `v` with some `t` having `R_j(t) = v` and `R_j'(t) = 0`; `S` not in `C_j`; `R_j(t0) = S` | `R_j'(t0) != 0` | if `R_j'(t0) = 0` then `t0` puts `S` in `C_j`, contradiction |
| S2X-09 | `B = Bcrit union Bjump`; `S` not in `B` | `S` not in `Bcrit` and `S` not in `Bjump` | if `S` were in either part it would be in the union; propositional |
| S2X-10 | reals `T_out, T*` with `T_out <= T*` | `T_out < T*` or `T_out = T*`, and the two are exclusive | if not `T_out < T*` then `T_out >= T*`; with `T_out <= T*` this gives equality |
| S2X-11 | reals `a, b, x` with `a != 0` and `a x + b = 0` | `x = -b / a` | add `-b` to both sides, then divide by the nonzero `a` |
| S2X-12 | real `S1 > 0` | `0 < S1 < 2 S1` | multiply `S1 > 0` by `1 < 2`; the band is nonempty |
| S2X-13 | reals `Rb, Ra, S` with not `(min(Rb,Ra) <= S <= max(Rb,Ra))` | `S != Rb` and `S != Ra` | `Rb` and `Ra` lie in their own closed interval; equality would put `S` in it |
| S2X-14 | reals `Rb, Ra, S` with not `(min(Rb,Ra) <= S <= max(Rb,Ra))` | `S < min(Rb,Ra)` or `S > max(Rb,Ra)` | order: a real outside a closed interval lies below its left end or above its right end |

`S2X-02` is applied twice: to `R'(t0)` at an inward crossing (`R' <= 0` and `R' != 0` give
`R' < 0`) and to `R'(T_out)` at an outward crossing (`R' >= 0` and `R' != 0` give `R' > 0`). The
two one-sided derivative signs themselves are dropped in D09; only the sign separation survives.
`S2X-11` is the whole scalar content of `d tau = -dR / R'`: the differentiated section equation
`R'(T_out) d tau + dR = 0` is dropped in D14, and the division is kept.

## Coverage of every case of the child's claim

| Case of the child | Covered by | Status of the case |
| --- | --- | --- |
| Part A, critical values: `f' = 0` iff `R' = 0`, and a good `S` is no critical value | S2X-01, S2X-08, S2X-09 | eligible scalar and membership core |
| Part A, finiteness and countability of critical values | D01, D02, D03 | DROPPED (analytic zeros, set and measure theory) |
| Adversarial correction: every `S` between the two switch values is a jump crossing | S2X-03, S2X-04, S2X-05, S2X-13, S2X-14 | eligible interval core; the jump law itself is D05 |
| Adversarial correction: one wide switch covers the band | S2X-05 | eligible |
| Adversarial correction: the jump has positive width when the ratio exceeds one | S2X-06 | eligible |
| (H-jump): the union of jump segments does not cover `[S1, 2 S1]` | D06 | DROPPED (unproved hypothesis; non-coverage is not finite) |
| Part B: the three-way exit dichotomy, cases `T_out < T*` and `T_out = T*` | S2X-10 | eligible order split only |
| Part B: `R'(T_out) > 0` from `R' >= 0` and `R' != 0` | S2X-02 | eligible |
| Part B: existence of `T_out` as an infimum; the `T* = infinity` and collision cases | D08, D10 | DROPPED (order completeness, extended reals, orbit termination) |
| Part B: one-sided derivative signs at the crossings | D09 | DROPPED (limit / mean value analysis) |
| Part C: the scalar formula `d tau = -dR / R'` | S2X-11 | eligible division, conditional on the dropped differentiation |
| Part C: analytic flow, analytic IFT, analyticity of `tau` and of the exit state, first-crossing persistence | D11, D12, D14 | DROPPED (cited analysis and chain rule) |
| Part C: (H-simple) and continuity of switch times | D13 | DROPPED (unproved hypothesis plus IFT) |
| Part C: grazing and failure of the IFT | D15 | DROPPED (cited IFT) |
| D1: one `S` good for every trip of one orbit | S2X-07, S2X-09, S2X-13, S2X-14 plus D16 | mechanical part eligible; existence of `S` DROPPED |
| D2: families, Sard in `(t,y)` plus Fubini, parametric transversality | D17 | DROPPED in full (open, cited measure theory) |
| D3: effectivity, finite certificate, interval-arithmetic lower bound | D18 | DROPPED in full (external numerical analysis) |
| Ambient `E < 0`, `L != 0` | D19 | not used by the child; no obligation |
| Sources, unread notes, textbook joins | D20 | DROPPED (cited / read-only) |
| `A06`, `A15`, wave-integral composition | D21 | not used anywhere; no route |
| Numerical evidence | D22 | none used; any would be ineligible |

No case of the child is omitted: each part is either a scalar or order row above, or a named
exclusion in DROPPED with its reason. The open content D2/D3 appears only as D17/D18, never as a
row.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D01 | Part A finiteness: an analytic `f'` that is not identically zero has finitely many zeros on a compact interval, so finitely many critical values per branch and window | analyticity, isolated zeros and compactness are real analysis; no chemlean atom covers them. Only the algebraic equivalence `f' = 0` iff `R' = 0` is kept (S2X-01) |
| D02 | Part A countability: a countable union of finite sets is countable, so `B` is countable and its complement is uncountable and of measure zero | countable sets and measure are set and measure theory, outside the language; no finite algebra step |
| D03 | Part A: if `f` is constant the branch contributes a single bad value | counting a value set, not a scalar step; the derivative consequence is S2X-01 |
| D04 | Claim A case (ii) as first written: at a switch only the two end values `Rb, Ra` are bad | this is the claim the child itself refutes. It is false, not merely ineligible: every `S` strictly between is crossed. The true interval statements are S2X-05, S2X-07, S2X-13, S2X-14 |
| D05 | The jump law: at a hysteresis switch the labelled far radius changes from `Rb` to `Ra`, and the intermediate values are crossed with no derivative | read-only join J-JUMP / J-PHYS to the repository's switch rule and to the physical labelling; the "crossed with no derivative" is a dynamical reading. Only the interval arithmetic survives |
| D06 | (H-jump): `[S1, 2 S1]` is not covered by the union of the jump segments `J_k` | an unproved hypothesis, read by no program. For the labelled section the child says it is open; non-coverage over a countable family is not a finite certificate (Pi-1 shaped) |
| D07 | (H-lab) and its instantiation for the repo rule: switch times are the zeros of `g_P - h g_Q`, and no such difference is identically zero | read-only join to `s2-hysteresis-dwell-time.md` section 3 and to the repo's hysteresis implementation; also analytic finiteness of zeros is D01 |
| D08 | Part B: `T_out = inf{t > t0 : R(t) = S}` exists, with the infimum of the empty set set to `T*` | order completeness and the empty-inf convention; no scalar algebra, and `T*` as an extended end is outside the language |
| D09 | Part B: `R'(t0) <= 0` from `R < S` on `(t0, t0+eps)` with `R(t0) = S`, and `R'(T_out) >= 0` from `R < S` before `T_out` with `R(T_out) = S` | one-sided derivative signs are limits / mean-value analysis, external to the language. The sign separation from the dropped sign is kept (S2X-02) |
| D10 | Part B cases 2 and 3: `T_out = T* = infinity` (compact tail) and `T_out = T* < infinity` (collision) | `infinity` as an orbit end, and collision termination, are dynamical and extended-real readings; only the real split `T_out < T*` or `T_out = T*` is kept (S2X-10) |
| D11 | Part C: the flow `Phi(t,y)` is real analytic and depends analytically on `(t,y)`; the analytic implicit function theorem gives an analytic `tau` | cited textbook analysis (analytic dependence, Cauchy-Kovalevskaya / Poincare, analytic IFT), quoted from memory, not read. Named `sorry` material |
| D12 | Part C first-crossing persistence: a compact middle window with `R <= S - eta`, fixed signs near the two ends, and continuity of the flow give a smaller neighbourhood on which `tau` is the first return | compactness, continuity and uniform bounds are external analysis |
| D13 | Part C labels: (H-simple), that every switch on `[t0, T_out]` is a simple zero of `g_ij`, and the continuity of switch times it would give | unproved hypothesis plus implicit-function / continuity analysis; read-only join to the switch rule |
| D14 | Part C: the differentiated section equation `R'(T_out) d tau + dR = 0`, the chain-rule formula `d tau = -(grad R . D_y Phi v)/R'(T_out)`, and `DP = D_y Phi + (d/dt Phi)(d tau)` | the chain rule, the variational flow and the derivative of the composition are external analysis. Only the division step is kept (S2X-11) |
| D15 | Part C grazing: if `R'(T_out) = 0` then `F_t = 0`, the IFT fails, and `tau` need not be continuous | cited implicit function theorem plus continuity analysis; no scalar content beyond S2X-01 |
| D16 | D1: good `S` exist for one orbit because `B'` is countable and the band is uncountable | rests on D01, D02 and D06; existence over an uncountable set is not a finite implication. The mechanical membership and interval pieces are S2X-07 to S2X-14 |
| D17 | D2 in full: `B(y)` for a family, `union over y` of `B(y)` may be everything, the fold example, Sard in `(t,y)` plus Fubini, parametric transversality and the measure-zero statement | cited Sard / Fubini and external measure theory, and the child calls this the real open content. No eligible atom |
| D18 | D3 in full: no finite algorithm to confirm `S` not in `B`, and the interval-arithmetic lower bound on `R'` as a hand join to T2 | external numerical analysis and a decision-procedure claim; numerical evidence, no chemlean step |
| D19 | The ambient hypotheses `E < 0` and `L != 0` | the child states they play no role in the proof; they are neither used nor derived, so they impose no mechanical obligation here |
| D20 | Sources: analytic dependence and the Cauchy-Kovalevskaya / Poincare theorem, the analytic IFT, Sard (the child says it is not used), notes 38, 39, 143 (not read), and every read-only join that names a paper | cited mathematical sources, not read or not derived here; read-only joins; ineligible by the rule |
| D21 | `A06` (FTC2), `A15` (symbolic trigonometry), and wave-integral composition | excluded explicitly by the round rule. This child has no integral or trigonometric atom, so no row or route imports them |
| D22 | Any float, `Decimal`, seeded-random, grid or mass-ratio numerical check | numerical evidence only, decides nothing; none is used in the child |

## Boundary

This ledger is a mechanical decomposition, not a proof of the child and not a closure of `S2`. It
does not show that a good `S` exists, does not prove (H-jump) or (H-simple), and does not supply
the uniform transversality bound D2/D3 that the child names as the real content of `S2`. Every
eligible row is one exact implication; every piece needing a cited source, a read-only join, an
unproved hypothesis, external analysis, `A06`/`A15`/wave-integral composition, or numerical
evidence is named in DROPPED with its reason. The open `sorry` of the child remains
`uniform_transversality_bound_for_family_of_launches`. `--sorries` on
`three_bodies/general_theorem.chem.py` is unchanged; no program was written or run for this step.
