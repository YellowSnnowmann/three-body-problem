# m1-extract-m0-confinement-bound: mechanical micro-ledger for child m0-confinement-bound

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for the child
leaf [`m0-confinement-bound.md`](m0-confinement-bound.md) under parent `M0` of [`LEAF_B.md`](../LEAF_B.md).
It is read-only: this file is new, no existing leaf, program or ledger is edited, and no proof
program is written. It extracts only elementary obligations that current totum could check as
exact algebra, order, substitution, or quotient/remainder steps. Nothing here closes
`m0-confinement-bound`, `M0`, `M1`, `M2`, `B`, `H` or `D`, and no row is a self-declared strict
closure.

## The exact remaining claim of the child

Read from [`m0-confinement-bound.md`](m0-confinement-bound.md), "Setting" and "Statement".

> `G = 1`. Masses `m_1, m_2, m_3 > 0`. Total energy `E < 0`, and `e = -E > 0`.
> `P = m_1m_2 + m_1m_3 + m_2m_3`. The gaps are `r_12, r_13, r_23`, and `g = min(r_12, r_13, r_23)`
> is the smallest gap, so the chosen nearest pair has gap `g`.
>
> **(a)** For any `a` with `a > P/e`: at every time, `g < a`.
>
> **(b)** Let `S1 > 0` be fixed. Suppose that from a time `t0` on, `R <= S1` at all times for the
> chosen nearest pair, where `R` is the distance of the third body from the centre of that pair.
> Then for all `t >= t0` the diameter of the three bodies is less than `S1 + a`.
>
> **(X0)** `X0 = { gaps >= d, diameter < S1 + a }` on the level of energy `E`. With `a = 2P/e` this
> is `diameter < S1 + 2P/(-E)`.

The program [`m0-confinement-bound.totum.py`](m0-confinement-bound.totum.py) checks three theorems:
the per-term potential bound, `g e <= P` and `g < a` from the scalar givens, and the three
distances below `S1 + a` from the geometric givens. It does not prove the joins its own header
lists; those joins are the blockers named in DROPPED below.

## Read basis

- [`m0-confinement-bound.md`](m0-confinement-bound.md) and
  [`m0-confinement-bound.totum.py`](m0-confinement-bound.totum.py): the child claim and its program.
- [`c5-s2tail-B1-gap-bound-from-energy.md`](c5-s2tail-B1-gap-bound-from-energy.md): the directly
  linked companion. It restates the same energy-to-gap chain and names the same joins J1 to J5
  (energy split, segment fact, definition of `R`, positivity of `g`, per-term gap bound). Read to
  confirm that the scalar chain here is the same one and that its joins are not proved.
- [`notes/41-b-matched-limits.md`](../notes/41-b-matched-limits.md), section 1: read. It chooses
  `a > P/(-E)` and states "the nearest gap is always below a by energy". This leaf proves that one
  line; the rest of note 41 is not used.
- [`fact_what_is_left.totum.py`](fact_what_is_left.totum.py): grep only, for the `S1` provenance note.
  No value from it is used.
- [`the_end_state.totum.py`](the_end_state.totum.py): named by the child only to record that matching
  `X0` to its `J` is **not** done. Not read here.

No outside paper was read. Nothing below rests on a quoted-only source.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis, or
numerical evidence. An explicit hypothesis is never the desired conclusion. A join's *conclusion*
may appear only as an antecedent of a one-step implication, and the join itself is listed in
DROPPED. No conclusion is weakened and no bound is widened.

Conventions. `p_ab = m_a m_b` for a pair. `U` is the potential sum `p_12/r_12 + p_13/r_13 +
p_23/r_23` in the centre frame. `e = -E` is the energy magnitude; it is not an eccentricity.
`d_ab` is the distance between bodies `a` and `b`; `d_ij = r_ij`. `c` is the pair centre of the
chosen nearest pair, `R = |x_k - c|`, and `D = diam` is the largest of the three distances.

## Eligible ledger

### Group P: positivity of the named quantities

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| CB-01 | `m_1,m_2,m_3 > 0`, `P = m_1m_2 + m_1m_3 + m_2m_3` | `P > 0` | each product of positives is positive; `P` is a sum of three positives |
| CB-02 | `E = -e`, `E < 0` | `e > 0` | substitute `E = -e` into `E < 0`; multiply by `-1` |
| CB-03 | `r_12,r_13,r_23 > 0`, `g = min(r_12,r_13,r_23)` | `g > 0` | finite case split: `g` equals one of the three, each positive |

### Group Q: potential bound `U <= P/g`

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| CB-04 | `m_a,m_b > 0`, `r_ab >= g > 0` | `m_a m_b / r_ab <= m_a m_b / g` | `r_ab >= g > 0` gives `1/r_ab <= 1/g`; multiply by `m_a m_b > 0` |
| CB-05 | for each pair `ab`: `p_ab/r_ab <= p_ab/g` (CB-04 with `p_ab = m_a m_b`); `U = p_12/r_12 + p_13/r_13 + p_23/r_23`; `P = p_12 + p_13 + p_23` | `U <= P/g` | add the three inequalities; the right side is `(p_12+p_13+p_23)/g = P/g` |

### Group A: part (a), `g < a` at every time

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| CB-06 | `T >= 0`, `U = T + e` | `e <= U` | add `e` to `T >= 0`: `e <= T + e = U` |
| CB-07 | `e <= U`, `U <= P/g` | `e <= P/g` | transitivity of `<=` |
| CB-08 | `e <= P/g`, `g > 0` | `g e <= P` | multiply by `g > 0`: `g e <= g(P/g) = P` |
| CB-09 | `a > P/e`, `e > 0` | `a e > P` | multiply `a > P/e` by `e > 0` |
| CB-10 | `g e <= P`, `a e > P`, `e > 0` | `g < a` | `g e <= P < a e`, so `g e < a e`; divide by `e > 0` |
| CB-11 | `g e <= P`, `e > 0` | `g <= P/e` (sharper, non-strict form) | divide `g e <= P` by `e > 0` |

### Group C: the stated instances of the choice of `a`

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| CB-12 | `a = 2P/e`, `P > 0`, `e > 0` | `a > P/e` | `P/e > 0`, so `2(P/e) > P/e`; substitute `a` |
| CB-13 | `a = P/e + 1`, `e > 0` | `a > P/e` | add `1 > 0` to `P/e` |

### Group B: part (b), the conditional diameter bound

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| CB-14 | `g = min(r_12,r_13,r_23)` | some pair `{i,j}` has `r_ij = g` (so `d_ij = g` for the chosen pair) | a finite minimum of three values is attained by one of them |
| CB-15 | `\|x_i-c\| <= g`, `\|x_j-c\| <= g`, `\|x_k-c\| = R`, `d_ik <= \|x_i-c\| + \|x_k-c\|`, `d_jk <= \|x_j-c\| + \|x_k-c\|` | `d_ik <= g + R` and `d_jk <= g + R` | substitute the endpoint bounds and add; same computation for each pair |
| CB-16 | `d_ik <= g + R`, `d_jk <= g + R`, `R <= S1` | `d_ik <= g + S1` and `d_jk <= g + S1` | `R <= S1` gives `g + R <= g + S1`; substitute |
| CB-17 | `g < a`, `S1 > 0` | `S1 + g < S1 + a` | add `S1` to both sides of `g < a`; commutativity of `+` |
| CB-18 | `d_ik <= S1 + g`, `d_jk <= S1 + g`, `S1 + g < S1 + a` | `d_ik < S1 + a` and `d_jk < S1 + a` | transitivity of `<=` then `<` |
| CB-19 | `d_ij = g`, `g < a`, `S1 > 0` | `d_ij < S1 + a` | `g < a < a + S1 = S1 + a` |
| CB-20 | `D = max(d_ij,d_ik,d_jk)`, `d_ij < S1 + a`, `d_ik < S1 + a`, `d_jk < S1 + a` | `D < S1 + a` | a maximum of finitely many numbers each `< X` is `< X` |

### Group V: the extra velocity remark, scalar part only

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| CB-21 | `U <= P/d` (potential bound at the floor `d`, i.e. CB-04/CB-05 with `g := d`), `U = T + e`, `e > 0` | `T <= P/d` | `T = U - e < U <= P/d` |

## Coverage of every case of the child

| Case of the child | Eligible rows | Status of the case |
|---|---|---|
| Part (a): `g < a` at every time | CB-01 to CB-11 | eligible in full; `T >= 0` and the energy split enter only as antecedents (D-CB-01) |
| The instances `a = 2P/e` and `a = P/e + 1` | CB-12, CB-13 | eligible; rationality of `a` is not used by any row |
| Part (b): `diameter < S1 + a` under `R <= S1` | CB-14 to CB-20 | eligible conditional on the geometric antecedents (D-CB-02, D-CB-03, D-CB-04) and on the M0 case hypothesis `R <= S1` (D-CB-06) |
| `X0` and the explicit bound `S1 + 2P/(-E)` | CB-12, CB-19, CB-20 | eligible arithmetic; matching `X0` to `J` is DROPPED (D-CB-07) |
| Ties: some nearest pair attains `g` | CB-14 | eligible; the universal-across-choices reading and the tie-limit argument are DROPPED (D-CB-05) |
| Time-independence of (a) | none | meta remark; no obligation, since no row refers to time |
| Extra velocity bound and compactness of `X0` | CB-21 | the scalar `T <= P/d` is eligible; the square-root speeds and compactness are DROPPED (D-CB-09, D-CB-10) |
| `R <= S1` from `t0`, `S1` provenance, matching to `J` | none | DROPPED in full (D-CB-06, D-CB-07, D-CB-08) |

No case of the child is omitted: each case has either an eligible mechanical part or a DROPPED
entry, and most have both.

## DROPPED (ineligible), with the exact reason

- **D-CB-01. The energy split `E = T - U`, with `T >= 0`.** A read join and a physics definition,
  not a totum derivation. It appears only as the antecedent `U = T + e`, `T >= 0` of CB-06 and
  CB-21. Ineligible: unproved read-only join.
- **D-CB-02. The pair centre `c` lies on the segment `x_i x_j`, hence `|x_i - c| <= g` and
  `|x_j - c| <= g`.** A hand geometric join. It appears only as the antecedents of CB-15.
  Ineligible as a fact to prove: unproved read-only join.
- **D-CB-03. The triangle inequality `d_ik <= |x_i-c| + |x_k-c|` and `d_jk <= |x_j-c| + |x_k-c|`.**
  A metric fact taken as `given` in the program. It appears only as the antecedents of CB-15.
  Ineligible as a derived fact: unproved read-only join.
- **D-CB-04. `diameter = max(d_ij,d_ik,d_jk)`.** The definition of the diameter as the largest of
  the three distances. It appears only as the antecedent `D` of CB-20. Ineligible: definitional
  read join; no program proves the maximum.
- **D-CB-05. Tie handling, "the proof holds for whichever nearest pair is chosen", and the claim
  that positions at a tie time are limits of positions at other times when ties are isolated.** The
  universal-across-choices claim is a schema-level statement, not an instance. The tie-limit
  statement needs continuity and isolatedness, which are not shown. Ineligible: meta/logical claim
  and external analysis. Only the finite attainment CB-14 is eligible.
- **D-CB-06. `R <= S1` for all `t >= t0`, and any dynamical confinement or "no more distant
  excursions".** This is the case hypothesis of `M0`, and proving it is `M0`'s own dynamical
  content. It enters part (b) only as an antecedent. Ineligible: external analysis, open.
- **D-CB-07. Matching `X0` to `J` of `the_end_state.totum.py`.** The child records that this is not
  done and not re-read. The set correspondence is a read join. Ineligible: unproved read-only join.
- **D-CB-08. Whether `S1 = max(8 rho, 2C/K)` of `fact_what_is_left.totum.py` is fixed in advance or
  depends on the orbit's later history.** Unchecked and unread. The rows here need only a fixed
  `S1`; its provenance is not established. Ineligible: external/unread check.
- **D-CB-09. Compactness of `X0` in the centre frame (closed and bounded gives compact).** A
  topology argument, not finite algebra. Ineligible: external analysis.
- **D-CB-10. The speed bounds `sqrt(2(P/d)/min m_i)` and "the speed of body `i` about the centre
  of mass is at most `sqrt(2T/m_i)`".** A hand join with square roots and kinetic-energy physics,
  not finite algebra. Only the scalar `T <= P/d` is eligible (CB-21). Ineligible: unproved join
  and external analysis.
- **D-CB-11. The cited Lagrange-Jacobi / textbook energy bound.** Marked cited-only and not read in
  any text. Nothing here rests on it, since the chain is derived from scratch. Ineligible: cited
  mathematical source.
- **D-CB-12. Any numerical or float check ("the program checks the arithmetic only, on numbers,
  not on vectors").** Numerical evidence; it decides nothing, and the vector facts are the
  antecedents of CB-15. Ineligible: numerical evidence.
- **D-CB-13. `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and any
  integral or trigonometric atom.** Explicitly excluded by the round rule. No eligible row above
  uses one.

## Boundary

This ledger is a mechanical decomposition, not a proof of `m0-confinement-bound`. It proves no
dynamical fact: no energy identity, no segment geometry, no triangle inequality, no compactness,
no confinement. Part (b) stays conditional on the M0 hypothesis `R <= S1`. The rows are single
exact implications, each resting on the dropped joins or the case hypothesis named above. `--sorries`
on `general_theorem.totum.py` is unchanged. No strict closure is claimed.
