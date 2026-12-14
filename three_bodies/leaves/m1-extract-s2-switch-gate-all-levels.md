# m1-extract-s2-switch-gate-all-levels: mechanical micro-ledger

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`s2-switch-gate-all-levels` under parent `S2` in [`LEAF_B.md`](../LEAF_B.md). It is read-only:
this file is new, no existing leaf, program or ledger is edited, and no proof program is
written. It extracts only elementary obligations that current chemlean could check as exact
algebra, order, substitution or quotient/remainder steps. Nothing here closes `S2`, `M2`, the
child or any parent, and no row is a self-declared strict closure.

## Read basis and joins

Files read for this extraction:

- `three_bodies/leaves/s2-switch-gate-all-levels.md` and its `.chem.py`: read in full.
  The child's statement, reduction, hand joins H1-H4, named `sorry` and status are taken from here.
- `three_bodies/notes/107-b-handover-gate.md`: read in full. It is cited by the child; it is
  used here only to locate the dropped join H2. Nothing below rests on it.
- [`LEAF_B.md`](../LEAF_B.md): rows `S2` ("Compact encounters and transfers") and `M2` ("A
  change of the nearest binary"), read.
- [`b4-s2-tail-switch-gate-transfers.md`](b4-s2-tail-switch-gate-transfers.md): the directly
  linked dependency ledger, read in full. It names the remaining blockers (R2-a, R2-b, C-orbit,
  C-lyap), the joins J-mono, J2, J3 and J4, and records that the note-107 section-1 mechanics are
  proved in its own program (A0). That program is not this child's program and is not imported.
- [`m2-gate-exact-decision.md`](m2-gate-exact-decision.md): its Lemma 1 and status read. It
  shows where the reverse direction of the endpoint equivalence needs continuity and the
  intermediate-value theorem.
- [`m1-extract-m.md`](m1-extract-m.md): read to keep notation and IDs consistent and to avoid
  duplicating its M2 rows. Its M2-04 to M2-09 are the same algebra as SG-05 to SG-11 below.

Not read: notes 13, 37 and 92, the library files `b_handover_gate.py`, `any_start_map.py`,
`j_monotone_map.py` and `what_could_be_kept_map.py`, and the CSV tables. Nothing below rests on
them.

Joins that no program checks, and that are therefore dropped rather than assumed below: **H2**
(note 107 sections 1-2: condition (1) excludes the band and `eta > 0` gives
`E_jk < -eta W < 0`); **H3/J4** (the outward-rounded `W`, the 195-start list, the draw
correspondence); **H4** (the bisection brackets `t*`; continuity and IVT); **J2** (the Jacobi
energy split and the criterion (C)); **J-mono** (the calculus passage from derivative sign to a
monotone function). Each appears only in DROPPED. The child's H1 is elementary and is brought
into the ledger (SG-05 to SG-17), not dropped.

## The exact remaining claim of the child

Fix positive rational masses `m_i, m_j, m_k`, a middle body `i`, `h in {1, 501/500}`, and real
`W` with `L^2 >= 0`. Put

```
A = m_j m_k,  B = m_i(m_j+m_k),  M = m_i+m_j+m_k,  K = 2 W M L^2,
f(y) = (A/y + B)^2 (A y^2 + B h^2),
n = A/(m_j+m_k),  C(z) = B h^2 + n(M z - m_i z^2),
z(t) = min(t, M/(2 m_i)),  eta(t) = 1 - (A+B)^2 C(z(t)) / K.
```

A **gate for `(i,h)`** exists when some rational `t in (0,1)` has `f(t) < K`, `f(1+h) < K` and
`eta(t) > 0`. That is the definition used in the child and in `b_handover_gate.gate`.

The child's claim is the exact decision of this predicate over all `t in (0,1)`, by the two
endpoint values `f(1)`, `f(1+h)` and the sign of `eta` at the feasible boundary, together with:

- the monotone structure `f` strictly decreasing on `(0,1]` and `eta` nonincreasing in `t`;
- the case split: `K <= 0` (no energy), `f(1+h) >= K` (large-y failure), `f(1) >= K`
  (small-y failure), `eta(t*) <= 0` (eta failure), `eta(t*) > 0` (gate), and the bracket
  "unresolved" case;
- the numerical outcome for the 195 starts (12 levels gated, 183 ungated, at both `h`);
- the note-107 conclusion on gated levels, `E_jk < -eta W < 0` in the band;
- the open transfer beyond the band (the named `sorry`).

The eligible ledger below is the algebraic and order core of the decision. The numerical
outcome, the note-107 mechanics, the continuity/IVT characterisation, the data joins and the
transfer are in DROPPED. The case table after the ledger maps every case of the claim.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or order hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis or
numerical evidence. An explicit hypothesis is never the desired conclusion. Weakening a
conclusion, widening a bound or assuming the conclusion is not done. Where a boundary value
`t*` is used, its existence is not assumed silently: it is an explicit antecedent, and its
existence is listed as dropped (DS-03, DS-04).

Notation in the table: `t, t', lo, hi, t*, a, b, z` are real; `A, B, M, n, K, h` are as above;
`f, g, C, z(t), eta` as above. Every row is one step. "Exact" means a polynomial or rational
identity, checked by expansion and collection.

## Eligible ledger

### Group P: positivity, definitions and the two `h` values

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| SG-01 | `m_i, m_j, m_k > 0`; `A = m_j m_k`; `B = m_i(m_j+m_k)`; `M = m_i+m_j+m_k`; `n = A/(m_j+m_k)` | `A > 0`, `B > 0`, `M > 0`, `n > 0`, `A+B > 0`, `M/(2 m_i) > 0` | products and sums of positive rationals; divide by the positive `m_j+m_k` and `2 m_i` |
| SG-02 | `y > 0`; `f(y) = (A/y+B)^2(Ay^2+Bh^2)`; `g(y) = (A+By)^2(Ay^2+Bh^2)` | `g(y) = y^2 f(y)`, that is `f(y) = g(y)/y^2` | substitute `A/y+B = (A+By)/y`, square, and multiply by `y^2/y^2` |
| SG-03 | `A,B > 0`; `f` as above | `f(1) = (A+B)^2(A+Bh^2)` and `f(1+h) = (A/(1+h)+B)^2(A(1+h)^2+Bh^2)`; at `h = 1` these are `(A+B)^3` and `(A/2+B)^2(4A+B)` | substitute `y = 1`, `y = 1+h`, then `h = 1`, and reduce |
| SG-04 | exact rationals | `501/500 = 1 + 1/500`, `501/500 >= 1`, `1 >= 1`, `(501/500)^2 = 251001/250000` | exact rational arithmetic |

### Group D: the derivative identity and its sign

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| SG-05 | `A,B,h,y` algebraic; `g(y) = (A+By)^2(Ay^2+Bh^2)` | `y g'(y) - 2 g(y) = 2AB(A+By)(y^3 - h^2)` | differentiate `g` (`change`), expand, and collect (the identity checked in the child's chem file) |
| SG-06 | `y > 0`; `g = y^2 f` | `g'(y) = 2y f(y) + y^2 f'(y)`, hence `y g'(y) - 2 g(y) = y^3 f'(y)` | product rule on `g = y^2 f`; the `2y^2 f` terms cancel |
| SG-07 | `0 < y < 1`; `h >= 1` | `y^3 - h^2 < 0` | `y^3 < 1 <= h^2` |
| SG-08 | `A,B > 0`; `0 < y < 1`; `h >= 1`; SG-05, SG-06, SG-07 | `y g'(y) - 2 g(y) < 0` and `f'(y) < 0` | `2AB(A+By) > 0` times `y^3-h^2 < 0` is negative; divide by `y^3 > 0` |

### Group M: strict decrease by exact polynomial comparison (the algebraic form of H1)

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| SG-09 | `A,B,h,a,b` algebraic; `g(y) = (A+By)^2(Ay^2+Bh^2)` | `g(a)b^2 - g(b)a^2 = AB(b-a)[A(h^2(a+b)-2a^2b^2) + Bab(2h^2-ab(a+b))]` | expand both sides and collect in powers of `a`, `b`, `h` |
| SG-10 | `A,B > 0`; `0 < a < b <= 1`; `h >= 1`; SG-09 | `f(a) > f(b)` | in SG-09: `h^2(a+b)-2a^2b^2 >= (a+b)-2a^2b^2 >= 0` because `2ab <= a+b` and `a^2b^2 <= ab`; `2h^2-ab(a+b) >= 2-ab(a+b) >= 0` because `ab <= 1` and `a+b <= 2`; the bracket is not both zero since `a < b`, so it is positive; `AB(b-a) > 0`; divide by `a^2b^2 > 0` |
| SG-11 | `A,B > 0`; `0 < t < t' < 1`; `h >= 1` | `f(t) > f(t')` | SG-10 with `a = t`, `b = t'` |
| SG-12 | `A,B > 0`; `h >= 1`; `0 < t < t' < 1`; `f(t) < K` | `f(t') < K` | SG-11 gives `f(t') < f(t) < K` |

SG-10 is the child's "f is strictly decreasing on `(0,1]`", proved without calculus. It also
gives `f(t) > f(1)` for `0 < t < 1`, which is the small-y test below.

### Group C: `C` and `eta` monotonicity without calculus

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| SG-13 | `n, m_i > 0`; `C(z) = Bh^2 + n(Mz - m_i z^2)`; `z_1 <= z_2` | `C(z_2) - C(z_1) = n(z_2-z_1)[M - m_i(z_1+z_2)]` | substitute and factor `z_2 - z_1` |
| SG-14 | `0 <= z_1 <= z_2 <= M/(2 m_i)`; `n, m_i > 0` | `C(z_1) <= C(z_2)` | SG-13; `z_2-z_1 >= 0` and `M - m_i(z_1+z_2) >= M - 2m_i(M/(2m_i)) = 0`; `n > 0` |
| SG-15 | `z(t) = min(t, M/(2 m_i))`; `0 <= t_1 <= t_2` | `z(t_1) <= z(t_2)` and each `z(t) <= M/(2 m_i)` | `min` is nondecreasing in its first argument; `min(t,cap) <= cap` |
| SG-16 | `0 < t_1 <= t_2`; `C, z` as above; `n, m_i > 0` | `C(z(t_1)) <= C(z(t_2))` | SG-14 applied to `z(t_1), z(t_2)`, using SG-15 |
| SG-17 | `K > 0`; `0 < t_1 <= t_2`; `eta(t) = 1 - (A+B)^2 C(z(t))/K` | `eta(t_1) >= eta(t_2)` (eta is nonincreasing) | `eta(t_1) - eta(t_2) = (A+B)^2[C(z(t_2))-C(z(t_1))]/K >= 0` by SG-16 and `K > 0` |
| SG-18 | `K > 0`; `eta(t) = 1 - (A+B)^2 C(z(t))/K` | `eta(t) > 0` iff `(A+B)^2 C(z(t)) < K`; `eta(t) <= 0` iff `(A+B)^2 C(z(t)) >= K` | multiply the inequality by `K > 0` |

### Group K: the sign of `K` and the no-energy case

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| SG-19 | `M > 0`; `K = 2 W M L^2`; `W <= 0` or `L^2 = 0` | `K <= 0` | product of a nonpositive factor and a nonnegative factor |
| SG-20 | `A,B > 0`; `y > 0`; `h >= 1` | `f(y) > 0` | `A/y+B > 0` and `Ay^2+Bh^2 > 0`; the square is positive |
| SG-21 | `K <= 0`; `A,B > 0`; `h >= 1`; SG-20 | no `t in (0,1)` has `f(t) < K`; no gate for `(i,h)` | SG-20 gives `f(t) > 0 >= K`, so `f(t) < K` is false for every `t` |
| SG-22 | `W > 0`; `L^2 > 0`; `M > 0`; `K = 2 W M L^2` | `K > 0` | product of positive factors |

### Group G: the decision rows

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| SG-23 | `t in Q cap (0,1)`; `f(t) < K`; `f(1+h) < K`; `eta(t) > 0` | a gate for `(i,h)` exists | existential introduction with `t`, by the definition of a gate |
| SG-24 | `A,B > 0`; `h >= 1`; `f(1+h) >= K` | no gate for `(i,h)` | a gate requires `f(1+h) < K`; contradiction |
| SG-25 | `A,B > 0`; `h >= 1`; `f(1) >= K` | no gate for `(i,h)` | every `t in (0,1)` has `f(t) > f(1) >= K` by SG-10 (`a=t`, `b=1`), so `f(t) < K` fails |
| SG-26 | `A,B > 0`; `h >= 1`; `K > 0`; `lo in Q cap (0,1)`; `f(lo) > K`; `eta(lo) <= 0`; SG-17 | no gate for `(i,h)` | if `t <= lo` then SG-10 gives `f(t) >= f(lo) > K`; so any `t` with `f(t) < K` has `t > lo`; SG-17 gives `eta(t) <= eta(lo) <= 0`; a gate needs `eta(t) > 0` |
| SG-27 | `A,B > 0`; `h >= 1`; `t in (0,1)`; `f(t) < K` | `f(1) < K` | SG-10 (`a=t`, `b=1`) gives `f(t) > f(1)`, hence `f(1) < f(t) < K` |
| SG-28 | `A,B > 0`; `h >= 1`; `K > 0`; `t* in (0,1)`; `f(t*) = K`; `eta(t*) <= 0`; SG-17 | no gate for `(i,h)` | a gate's `t` has `f(t) < K = f(t*)`; if `t < t*` then SG-10 gives `f(t) > f(t*)`, and `t = t*` is excluded, so `t > t*`; SG-17 gives `eta(t) <= eta(t*) <= 0`; a gate needs `eta(t) > 0` |
| SG-29 | `lo < hi`; `f(lo) > K`; `f(hi) < K`; `mid = (lo+hi)/2` | `lo < mid < hi`, and either `f(mid) < K` (then `f(lo) > K`, `f(mid) < K`) or `f(mid) >= K` (then `f(mid) >= K`, `f(hi) < K`) | midpoint lies strictly between; split on the order of `f(mid)` and `K` |
| SG-30 | `A,B > 0`; `h >= 1`; `t* < t < 1`; `f(t*) = K` | `f(t) < K` | SG-10 with `a=t*`, `b=t`: `f(t*) > f(t)` |
| SG-31 | `A,B > 0`; `h >= 1`; `0 < t < t*`; `f(t*) = K` | `f(t) > K` | SG-10 with `a=t`, `b=t*`: `f(t) > f(t*)` |
| SG-32 | a gate at `t`; `t* in (0,1)`; `f(t*) = K`; `K > 0`; SG-17 | `eta(t*) > 0` | SG-31 excludes `t < t*` and `t = t*` is excluded by `f(t) < K = f(t*)`, so `t > t*`; SG-17 gives `eta(t) <= eta(t*)`, hence `eta(t*) >= eta(t) > 0` |
| SG-33 | a gate for `(i,h)` exists | `f(1) < K` and `f(1+h) < K` | take a gate witness `t`; SG-27 gives `f(1) < K`; the definition gives `f(1+h) < K` |

SG-30 and SG-31 are the conditional interval statement
`{t in (0,1) : f(t) < K} = (t*,1) cap (0,1)` when `f(t*) = K`. They do not assert that `t*`
exists; that is DS-03. SG-32 is the `"only if"` half of `"gate iff eta(t*) > 0"`; the other half
is DS-03.

## Coverage of every case of the child's claim

| Case of the child's claim | Eligible rows | Status of the case |
| --- | --- | --- |
| `K <= 0` (no energy: `W <= 0` or `L = 0`) | SG-01, SG-19, SG-20, SG-21 | eligible: no gate for every `t` |
| `f(1+h) >= K` (large-y failure) | SG-24 | eligible: no gate for every `t` |
| `f(1+h) < K`, `f(1) >= K` (small-y failure) | SG-03, SG-10, SG-25 | eligible: no gate for every `t` |
| `f(1+h) < K`, `f(1) < K`, bracket lower `f(lo) > K`, `eta(lo) <= 0` | SG-17, SG-26 | eligible: no gate |
| `f(1+h) < K`, `eta(hi) > 0` at an exact rational `hi` | SG-23 | eligible: a gate exists |
| root case `f(t*) = K`, `eta(t*) <= 0` | SG-17, SG-28, SG-30, SG-31 | eligible conditional on `t*` existing (DS-03) |
| root case `f(t*) = K`, `eta(t*) > 0` | SG-32 | only the `"gate => eta(t*) > 0"` direction is eligible; `"eta(t*) > 0 => gate"` is DS-03 |
| bracket "unresolved" (`f(lo)>K`, `f(hi)<K`, `eta(hi)<=0`, `eta(lo)>0`) | none | the decision is not settled by these values; the count "never occurs" is DS-06 |
| endpoint equivalence "some `t` iff `f(1)<K` and `f(1+h)<K`" | SG-27, SG-33 | forward direction eligible; reverse `(b)=>(a)` is DS-03 |
| monotone structure: `f` decreases, `eta` nonincreasing | SG-05 to SG-18 | eligible (H1 is algebraic) |
| feasible set upward closed; interval `(t*,1)` when `t*` exists | SG-12, SG-30, SG-31 | eligible; `t*` existence and open interval are DS-03, DS-04 |
| `h = 1` and `h = 501/500` | SG-03, SG-04, and every `h >= 1` row | eligible: both values are instances of `h >= 1` |
| the 12-level / 26-pair / 183-level table, margins, eta values | none | DS-06 |
| gate implies `E_jk < -eta W < 0` in the band | none | DS-01 (note-107 mechanics and J2) |
| transfer beyond the band; carry the margin across a nearest-binary change | none | DS-08, DS-09, DS-10 |
| condition (2) `l <= G0`; the absolute gap bound | none | DS-11 |
| W outward rounding, the 195-list and draw joins | none | DS-02 |
| grid check against `b_handover_gate.gate`; printed floats | none | DS-07, DS-16 |
| band mechanics `K <= F_h(y)` from the sibling program | none | DS-13 |
| `A06`, `A15`, wave-integral composition | none | DS-14 |

No case of the child's claim is omitted: each has either an eligible row or a DROPPED entry,
and most have both.

## DROPPED (ineligible), with the exact reason

- **DS-01. H2 and the note-107 section-1 and section-2 mechanics.** That condition (1)
  excludes the band `y in [t,1+h]`, and that `eta > 0` gives `E_jk < -eta W < 0` in the band.
  Cited note 107, plus the hand/textbook Jacobi split and Cauchy step (`J2`). The sibling
  `b4-s2-tail-switch-gate-transfers` proves the section-1 algebra in its own program, but that
  chain is outside this child's files and its `E_jk` conclusion still needs `J2`. Ineligible:
  cited source and unproved read-only join. Only the arithmetic of `f`, `C` and `eta` survives
  (SG-01 to SG-18).
- **DS-02. H3 and `J4`: the data and the energy bound.** That `-energy(rows).hi` bounds `W`
  below, that the outward rounding makes the decision at the rounded `W` the decision at the
  true `W`, that `data/what_staying_needs.csv` lists the 195 residual starts, and that
  `any_start_map.draw("litmas", n)` is the exact row of start `n`. Ineligible: unproved
  read-only joins plus numerical/book data.
- **DS-03. H4 and the continuity/IVT characterisation.** Existence of the root `t*` of
  `f(t) = K` in `(0,1)`; continuity of `f` and `eta`; the step `f(1) < K => some t < 1 has
  f(t) < K`; the reverse direction `(b)=>(a)` of the endpoint equivalence; and the direction
  `eta(t*) > 0 => a gate exists`. Ineligible: external analysis (continuity, intermediate-value
  theorem, limits). The eligible forward directions are SG-27, SG-32, SG-33.
- **DS-04. The order-completeness statements.** That `f(y) -> +infinity` as `y -> 0`, that the
  feasible set is the open interval `(t*,1)` with an infimum not attained, and that the maximum
  of `eta` is a supremum at `t -> t*`. Ineligible: external analysis. SG-12 (upward closed) and
  SG-30/SG-31 (conditional interval) are the algebraic part.
- **DS-05. The bisection correctness, convergence and width.** That 50 halvings bracket `t*`,
  that the bracket width is small, and that the brackets agree to `1e-12`. Ineligible:
  numerical and algorithmic evidence. SG-29 keeps only the one-step bracket invariant.
- **DS-06. The numerical sweep and its claims.** All 195 starts, 3 middle bodies, both `h`, the
  1170 cases, the 12 gated levels, the 26 `(level, middle)` pairs, the 183 ungated levels, the
  `7/5/183` pattern, the margins `0.989/0.987/0.986/0.959`, the `t*` and `eta` tables, and the
  claims "unresolved and no-energy never occur", "no level fails only on `eta` or only on
  `f(1)`, every failure is the large-y test", "`h = 1.002` is weaker than `h = 1`", and "the
  twelve levels are the same at both `h`". Ineligible: numerical evidence decides nothing.
- **DS-07. The grid check and the library identification.** `the_exact_decision_agrees_with_the_library_gate_on_a_grid_of_t`
  and the identification of the definition with `b_handover_gate.gate` at `t = k/20` or
  `k/100`. Ineligible: a read-only join plus numerical evidence.
- **DS-08. The named `sorry` and the transfer beyond the band.** `the_gate_does_not_control_a_transfer_beyond_the_band`:
  carrying `E_jk < -eta W < 0` from one band visit to the next, across a change of nearest
  binary, with the new Jacobi variables (node `M2`). Ineligible: open, external dynamics.
- **DS-09. The switch-certificate carry and the orbit-level carry.** Theorem A of
  `s2-switch-certificate-carry`, the state-level carry refutation, and the open orbit-level
  carry, Lyapunov function, reachability R2-a and history bound R2-b named in
  `b4-s2-tail-switch-gate-transfers`. Ineligible: open, external analysis and read joins.
- **DS-10. The transfer conclusions on gated levels.** That on the 7 fully gated levels the
  change is empty, that on the 5 partly gated levels only non-gated body changes remain, and
  that on the 183 the gate says nothing. Ineligible: rests on DS-01, DS-09 and read joins.
- **DS-11. Condition (2), `G0` and the absolute gap bound.** `l <= G0`,
  `G0 = A/(W(1-B^2D/K))`, the denominator positivity, the quadratic minimum and the
  monotonicity of `G0` in `t`. Ineligible: cited note-107 mechanics and, for the monotonicity,
  continuity. Only the `eta` algebra SG-13 to SG-18 survives.
- **DS-12. The physical reading of the large-y test.** That `y = 1+h` is the triangle-inequality
  worst case, that the test measures how little shape information the bound uses, and that a
  sharper shape bound might recover levels. Ineligible: a physical interpretation and a new
  argument, not a scalar implication.
- **DS-13. The band-mechanics chain `K <= F_h(y)`.** The Lagrange inequality, band inertia,
  potential bound, third inequality and their composition, proved in the sibling program A0.
  Proved elsewhere, outside this child's files, and tied to the read geometry and to `J2` for
  the energy conclusion. Not imported; the child's `f`/`C`/`eta` arithmetic does not need it.
- **DS-14. `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition and any
  integral or trigonometric atom.** Explicitly excluded by the round rule. No eligible row
  uses one.
- **DS-15. Cited sources and read library files.** Note 107, notes 13/37/92, `b_handover_gate.py`,
  `any_start_map.py`, `j_monotone_map.py`, `what_could_be_kept_map.py`, the CSV tables and any
  paper. Cited or read; nothing below rests on them.
- **DS-16. Every float, `Decimal`, seeded-random, grid, CSV or printed number.** Numerical
  evidence only; decides nothing. Floats in the child's run only print.
- **DS-17. The "best `t` is the smallest allowed" and "supremum not attained" statements as
  set statements.** The order comparison "smaller `t` gives larger `eta`" is SG-17; attainment
  and limits of the feasible set are external analysis (DS-04).
- **DS-18. The passage from the rational grid to all real `t` by density or continuity.** The
  eligible rows decide by exact rational witnesses (SG-23) or by endpoint inequalities valid
  for every real `t` (SG-24, SG-25), so no density or continuity step is used. Any argument
  that needs density between rationals is ineligible: external analysis.
- **DS-19. The parent `S2` transfer node and the initial compact state.** The admitted inward
  crossing, the compact launch set and the new Jacobi variables. Ineligible: open parent
  context and external dynamics.
- **DS-20. "no-energy never occurs" as an observed absence.** The algebraic implication
  `K <= 0 => no gate` is SG-21; the statement that the table has no such row is numerical
  evidence (DS-06).

## Boundary

This ledger is a mechanical decomposition, not a proof of the child or of `S2`. It decides no
start and no level. It proves no gate, no energy negativity in the band and no transfer. Every
eligible row is one exact implication. The monotone structure used by the decision is proved
by finite polynomial comparison and order (SG-09 to SG-17), not by calculus; the child's H1 is
therefore brought in rather than dropped. What remains outside the ledger is named in DROPPED:
the note-107 mechanics and the energy link (DS-01), the data and `W` joins (DS-02), continuity
and root existence (DS-03, DS-04), the bracket algorithm's convergence (DS-05), the numerical
sweep (DS-06), the grid check (DS-07), and the open transfer and carry (DS-08 to DS-10).
`--sorries` on `general_theorem.chem.py` is unchanged. No strict closure is claimed.
