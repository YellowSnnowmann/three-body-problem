# Extract: mechanical micro-ledger for child `m2-gate-exact-decision` under parent `M2`

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`m2-gate-exact-decision` of parent `M2` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: this
file is new, no leaf or program is edited, and no proof program is written. It extracts only
elementary obligations that current totum can check as exact algebra, order, substitution or
quotient/remainder steps. Nothing here closes `m2-gate-exact-decision`, `M2`, `M`, `B` or `D`,
and no row is a self-declared strict closure.

## The exact remaining claim of this child

Read from [`m2-gate-exact-decision.md`](m2-gate-exact-decision.md) (lines 44-131) and
[`m2-gate-exact-decision.totum.py`](m2-gate-exact-decision.totum.py) (sections 1 and 2). The child
is "proved-conditional": it decides, for every exact rational start and every middle body `i`,
whether the note-107 gate holds and, if so, whether the order is frozen or only gated. It rests
on one named `sorry` (`note_107_mechanics`), on the note-107 section-4 read, on the copied draw,
and on the 195-start table. The arithmetical skeleton that remains, and that this ledger
decomposes, is:

> Let `A = m_j m_k > 0`, `B = m_i(m_j+m_k) > 0`, `M = m_i+m_j+m_k`, `W = -E > 0`,
> `K = 2 W M L^2`, `F_h(y) = (A/y + B)^2 (A y^2 + B h^2)`, `D = B + A t^2`, and
> `G0 = A / (W (1 - B^2 D / K))`. Then, for `h >= 1`: the forward implication
> `(a) => (b)` of Lemma 1 holds (if some `t in (0,1)` has `K > F_h(t)` and `K > F_h(1+h)`, then
> `K > F_h(1)` and `K > F_h(1+h)`); at `h = 1` the two gate ends are
> `(A+B)^3` and `(A/2+B)^2(4A+B)`; the gate makes the gap denominator positive and `G0` defined;
> `G0` rises with `t`; `G0` falls with `W`; the quadratic step behind `l <= G0` is an identity;
> a bracket `t_low <= t_min <= t_high` with `G0` increasing turns the two `G0` values into a
> frozen / not-frozen certificate; and `L = 0` gives `K = 0`, so the gate fails.

Every dynamical, analytic, sourced, numerical or orbit-level piece of the child is in DROPPED.

## Read basis

- [`m2-gate-exact-decision.md`](m2-gate-exact-decision.md): read in full.
- [`m2-gate-exact-decision.totum.py`](m2-gate-exact-decision.totum.py): read in full.
- [`m1-extract-m2.md`](m1-extract-m2.md): the directly linked dependency ledger, read for
  notation and for the parent's gate rows `M2-16` to `M2-27`. Reused, not re-derived.
- Note 107, notes 183/184, GMPS and any paper: **quoted through the child, not read here**.
  Nothing below rests on any of them.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis or
numerical evidence. A join's *conclusion* may appear only as an explicit antecedent of a one-step
implication, and the join itself is listed in DROPPED. An explicit hypothesis is never the
desired conclusion. No bound is widened and no case is dropped.

Conventions. `F_h = f / y^2` with `f = (A+By)^2(Ay^2+Bh^2)`, so `y^3 F_h' = y f' - 2 f`. `top`
is `max((A+B)^3, (A/2+B)^2(4A+B))` at `h = 1`. `z = min(t, M/(2m_i))`, `n = A/m`,
`m = m_j + m_k`, `C = B + n(M z - m_i z^2)`, `eta = 1 - (A+B)^2 C / K`. Every row is one step;
`show` means `unknown(...)` under `given(...): return show(...)`.

## Eligible ledger

### Group Q: positivity and the degenerate `L = 0` case

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2G-01 | `A,B > 0` | `(A+B)^3 > 0` and `(A/2+B)^2(4A+B) > 0`, so `top > 0` | sums and products of positives; `A/2+B > 0`, `4A+B > 0` |
| M2G-02 | `W,M,L^2 > 0` | `K = 2WML^2 > 0` | product of positives |
| M2G-03 | `L^2 = 0`, `W > 0`, `M > 0` | `K = 2WML^2 = 0` | substitute `L^2 = 0` |
| M2G-04 | `A,B > 0`, `K = 0`, `top = max((A+B)^3,(A/2+B)^2(4A+B))` | `not (K > top)` | `top > 0 = K` by M2G-01; zero is not above a positive |

### Group D: the derivative identity and its sign

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2G-05 | `f = (A+By)^2(Ay^2+Bh^2)`, `A,B,y,h` symbols, `F_h = f/y^2` | `y f' - 2 f = 2AB(A+By)(y^3-h^2)`, i.e. `y^3 F_h'` equals it | exact derivative via `change`, then expand |
| M2G-06 | `A,B > 0`, `y > 0`, `h >= 1`, `y^3 < h^2` | `F_h'(y) < 0` | in M2G-05 every factor is positive except `y^3-h^2 < 0`; divide by `y^3 > 0` |
| M2G-07 | `A,B > 0`, `y > 0`, `h >= 1`, `y^3 > h^2` | `F_h'(y) > 0` | same factors, now `y^3-h^2 > 0`; divide by `y^3 > 0` |

### Group E: the gate ends are closed forms (substitution)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2G-08 | `F_h(y) = (A/y+B)^2(Ay^2+Bh^2)` | `F_h(1) = (A+B)^2(A+Bh^2)` | substitute `y = 1` |
| M2G-09 | same | `F_h(1+h) = (A/(1+h)+B)^2(A(1+h)^2+Bh^2)` | substitute `y = 1+h` |
| M2G-10 | `F_h`, `h = 1` | `F_1(1) = (A+B)^3` | M2G-08 at `h = 1`, `y = 1`: `(A+B)^2(A+B)` |
| M2G-11 | `F_h`, `h = 1` | `F_1(2) = (A/2+B)^2(4A+B)` | M2G-09 at `h = 1`, `y = 2` |

### Group L: Lemma 1 forward direction and the max assembly

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2G-12 | `A,B > 0`, `0 < t < 1`, `h >= 1` | `(A+Bt)^2(At^2+Bh^2) - (A+B)^2(A+Bh^2)t^2 > 0`, i.e. `F_h(t) > F_h(1)` | expand the difference, factor `AB(1-t)[(h^2-1)(A(1+t)+2Bt)+(1-t)(A(1+2t)+Bt(2+t))]`; every factor is nonnegative and the bracket is positive |
| M2G-13 | `K > F_h(t)`, `F_h(t) > F_h(1)` | `K > F_h(1)` | transitivity of `<` |
| M2G-14 | `K > F_h(1)`, `K > F_h(1+h)` | `K > max(F_h(1), F_h(1+h))` | the max of two reals is one of them; `K` exceeds both |
| M2G-15 | `K > max(F_h(1), F_h(1+h))` | `K > F_h(1)` and `K > F_h(1+h)` | each end is `<=` the max `< K` |
| M2G-16 | `h = 1`, `K > F_1(1)`, `K > F_1(2)` | `K > max((A+B)^3, (A/2+B)^2(4A+B))` | M2G-14 with M2G-10 and M2G-11 substituted |

### Group G: gap denominator, `G0` defined, and the quadratic step behind `l <= G0`

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2G-17 | `A,B,t > 0` | `(A/t+B)^2 > B^2` | `(A/t+B)^2 - B^2 = A(A+2Bt)/t^2 > 0` |
| M2G-18 | `A,B,t > 0`, `D = At^2+B`, `K > F_1(t)` | `1 - B^2 D/K > 0` | `F_1(t) = (A/t+B)^2 D > B^2 D` by M2G-17 and `D > 0`; so `B^2 D < K`; divide by `K > 0` |
| M2G-19 | `A,W > 0`, `1 - B^2 D/K > 0`, `G0 = A/(W(1-B^2D/K))` | `G0 > 0` | quotient of positives |
| M2G-20 | `K = 2WML^2`, `W,M,L^2 > 0` | `W(1-B^2D/K) = W - B^2 D/(2 M L^2)` | `1-B^2D/K = (K-B^2D)/K`; substitute `K`, divide by `2WML^2 != 0` |
| M2G-21 | `c = M L^2/(2D)` | `4c(Wl^2 - Al - Bly + cy^2) = (2cy-Bl)^2 + (4cW-B^2)l^2 - 4cAl` | expand the right side and collect; the `B^2 l^2` terms cancel |
| M2G-22 | `c,A,l > 0`, `W - B^2/(4c) > 0`, `Wl^2-Al-Bly+cy^2 <= 0` at `y = Bl/(2c)` | `l <= A/(W - B^2/(4c))` | at `y = Bl/(2c)` the square vanishes in M2G-21, leaving `(W-B^2/(4c))l^2 <= Al`; divide by `l > 0` and the positive coefficient |
| M2G-23 | `c = ML^2/(2D)`, `K = 2WML^2`, `G0 = A/(W(1-B^2D/K))` | `A/(W - B^2/(4c)) = G0` | `4c = 2ML^2/D`, so `B^2/(4c) = B^2D/(2ML^2)`; M2G-20 matches the denominator |

### Group M: `G0` rises with `t`, so the smallest feasible `t` is best

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2G-24 | `A > 0`, `t > s > 0` | `(B+At^2) - (B+As^2) > 0` | `A(t-s)(t+s) > 0` |
| M2G-25 | `0 < D_1 < D_2`, `K > B^2 D_2`, `W > 0` | `0 < W(1-B^2D_2/K) < W(1-B^2D_1/K)` | `B^2D_1/K < B^2D_2/K < 1`; subtract from 1; multiply by `W > 0` |
| M2G-26 | `0 < q_2 < q_1`, `A > 0`, `G0(D) = A/q` | `G0(D_2) > G0(D_1) > 0` | reciprocal reverses order; multiply by `A > 0` |

### Group W: `K` rises with `W`; gate status is monotone and endpoint-sound

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2G-27 | `W_1 < W_2`, `M > 0`, `L^2 > 0` | `K(W_1) < K(W_2)`, `K = 2WML^2` | multiply the inequality by `2ML^2 > 0` |
| M2G-28 | `K_1 < K_2`, `top > 0`, `K_1 > top` | `K_2 > top` | `K_2 > K_1 > top` |
| M2G-29 | `K_1 <= K_2`, `K_2 <= top` | `K_1 <= top` | transitivity of `<=` |
| M2G-30 | `W_low <= W <= W_high`, `K_low > top`, `K` increasing in `W` (M2G-27) | `K > top` | `K >= K_low > top` |
| M2G-31 | `W_low <= W <= W_high`, `K_high <= top`, `K` increasing in `W` | `K <= top` | `K <= K_high <= top` |
| M2G-32 | `W_1 < W_2`, `c = B^2D/(2ML^2)`, `W_1 - c > 0`, `A > 0`, `G0(t;W) = A/(W-c)` | `0 < G0(t;W_2) < G0(t;W_1)` | `W_1-c < W_2-c` positive; reciprocal reverses order |

### Group B: the bracket turns the two `G0` values into a frozen / not-frozen certificate

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2G-33 | `t_low <= t_min <= t_high`, `G0` increasing on `[t_low,t_high]` (M2G-24 to M2G-26) | `G0(t_low) <= G0(t_min) <= G0(t_high)` | apply monotone order at the two ends |
| M2G-34 | chain of M2G-33, `G0(t_high) < d` | `G0(t_min) < d` | `G0(t_min) <= G0(t_high) < d` |
| M2G-35 | chain of M2G-33, `G0(t_low) >= d` | `G0(t_min) >= d` | `G0(t_min) >= G0(t_low) >= d` |

### Group Z: the `eta` parabola bound and its positivity condition

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M2G-36 | `m_i > 0`, `M > 0`, `0 <= z <= M/(2m_i)` | `M z - m_i z^2 <= M^2/(4m_i)` | multiply by `4m_i > 0`: `(M - 2m_i z)^2 >= 0` |
| M2G-37 | `z = min(t, M/(2m_i))`, `t > 0`, `M,m_i > 0` | `0 < z <= M/(2m_i)` | the min is `<=` each argument and `> 0` |
| M2G-38 | `K > 0`, `eta = 1 - (A+B)^2 C/K` | `eta > 0` iff `(A+B)^2 C < K` | `1 - X/K > 0` iff `X < K`; multiply by `K > 0` |

## Coverage of every case of the child's claim

| Case of the claim | Eligible rows | Status |
|---|---|---|
| Gate at `h = 1`: `K > max((A+B)^3,(A/2+B)^2(4A+B))` (forward) | M2G-10, M2G-11, M2G-16 | eligible substitution + order |
| Gate at general `h >= 1`: ends `F_h(1)`, `F_h(1+h)` (forward) | M2G-08, M2G-09, M2G-14 | eligible substitution + order |
| `(a) => (b)` of Lemma 1 (forward implication) | M2G-12, M2G-13 | eligible algebra + transitivity |
| `(b) => (a)` (reverse gate, IVT) and max-over-interval | none | DROPPED in full (D-GED-02, D-GED-03) |
| Gate makes the gap denominator positive; `G0` defined | M2G-17, M2G-18, M2G-19 | eligible algebra |
| Quadratic step behind `l <= G0` is an identity; `l <= G0` | M2G-20 to M2G-23 | eligible algebra (conditional on the mechanics antecedent D-GED-01) |
| `G0` rises with `t`; smallest feasible `t` is best | M2G-24, M2G-25, M2G-26 | eligible algebra; root existence DROPPED (D-GED-04) |
| Gate status across the `W` interval (gate / neither) | M2G-27 to M2G-31 | eligible order; `W` bounds numeric DROPPED (D-GED-08) |
| Frozen status across the `W` interval | M2G-32 (fixed `t` only) | composition DROPPED (D-GED-07) |
| Frozen vs gate from the `G0` bracket | M2G-33, M2G-34, M2G-35 | eligible order; the frozen criterion itself DROPPED (D-GED-05, D-GED-06) |
| `L = 0` gives `K = 0` and the gate fails | M2G-03, M2G-04 | eligible substitution + order; the "one-dimensional" census DROPPED (D-GED-15) |
| `eta` algebra | M2G-36, M2G-37, M2G-38 | eligible algebra; `eta > 0` on the 26 cases DROPPED (D-GED-11) |
| The mechanics `sorry`, the copied draw, the 195 table, band transfer | none | DROPPED in full (D-GED-01, D-GED-09, D-GED-10, D-GED-12) |

No case of the child's claim is omitted: each case has either an eligible mechanical part or a
DROPPED entry, and the gate arithmetic has both.

## DROPPED (ineligible), with the exact reason

- **D-GED-01. `note_107_mechanics` (the child's `sorry`).** That inequality (1) excludes the band
  `y in [t,1+h]`, and that `l <= G0` holds there, from `L^2 <= 2TI`, `K <= MIU^2` and the Cauchy
  step. Cited note, read through the leaf only, named `sorry`. Ineligible: cited source and
  unproved read-only join. Its conclusion is allowed only as the antecedent of M2G-22.
- **D-GED-02. The reverse gate direction `(b) => (a)`.** `F_h` continuous and `K > F_h(1)` giving
  some `t < 1` with `K > F_h(t)`. Needs continuity and the intermediate-value theorem.
  Ineligible: external analysis. The forward direction is M2G-12/M2G-13.
- **D-GED-03. `F_h` monotonicity and the max-over-interval statement.** "`F_h` strictly decreases
  on `(0,1]`, then increases, turn at `h^(2/3)`" and "`K > F_h(y)` on all of `[t,1+h]`". The
  derivative sign is eligible (M2G-06/M2G-07); passing from a sign to monotonicity on an
  interval is a mean-value inference. Ineligible: external analysis.
- **D-GED-04. Existence of `t_min`, the root of `F_1(t) = K` in `(0,1)`.** `F_1 -> infinity` at
  `0`, `F_1(1) < K`, the feasible set is the open interval `(t_min,1)`. Limits and the
  intermediate-value theorem. Ineligible: external analysis. Only the arithmetic of `G0` rising
  with `t` (M2G-24 to M2G-26) is eligible.
- **D-GED-05. The strictness equivalence `exists feasible t: G0(t) < d` iff `G0(t_min) < d`.**
  Needs continuity of `G0` and openness of the feasible set. Ineligible: external analysis.
- **D-GED-06. The frozen-order criterion "order frozen at floor `d` iff the gate holds and
  `d > G0(t_min)`".** Note 107 section 4, by reading: a change of order passes a point with
  `r_ij = r_ik`, in the band, where `l <= G0 < d` against a gap of at least `d`. Ineligible:
  unproved read-only join, and it rests on D-GED-01.
- **D-GED-07. Frozen soundness across the `W` interval.** "The answers at `W_low` and `W_high`
  agree, so that is the exact answer for the true `W`", for the frozen branch. Needs
  `G0(t_min(W))` decreasing in `W`, hence the monotone behaviour of `t_min(W)` (D-GED-03,
  D-GED-04). Ineligible: external analysis. The gate-status half is eligible (M2G-30/M2G-31 and
  M2G-32 for fixed `t`).
- **D-GED-08. The rational bounds `W_low <= W <= W_high` (width about `2^-118`) and outward
  rounding of `W = -E` from square roots.** `W` is not rational in general; rounding pair-distance
  roots outward is numerical. Ineligible: numerical evidence. The algebra above takes `W` as an
  exact positive parameter; it does not prove the bounds enclose the true `W`.
- **D-GED-09. The copy of `any_start_map.draw`.** Same random calls, but the equality of rows with
  the original is by reading, and the four starts of note 107 section 3 re-found is a check, not a
  proof. Ineligible: unproved read-only join and a numerical check.
- **D-GED-10. The 195-start table and its census.** The 585 decisions, 0 frozen, 26 gate cases on
  12 starts, 559 neither, 183 ungated starts, the per-cell digits of `K/top`, `eta`, `G0`, the
  bisection to `2^-100`, the by-start grid. Read from `data/any_start_longer.csv`. Ineligible:
  numerical and table evidence.
- **D-GED-11. `eta > 0` in all 26 gate cases and `E_jk < -eta W` on every visit to the band.** A
  table fact plus a note-107 claim read through the leaf. Ineligible: numerical evidence and an
  unproved read-only join. Only the `eta` algebra (M2G-36 to M2G-38) is eligible.
- **D-GED-12. `m2-band-transfer` (`what_is_left_after_the_gate_is_not_shown_here`).** Carrying the
  margin across a change of pair through a `jk`-bound interval. Named open `sorry`. Ineligible:
  unproved join and open analysis.
- **D-GED-13. "The heaviest `i` is not necessary" (mass ranks 12/7/7).** A count over the 26 gate
  cases. Ineligible: table evidence.
- **D-GED-14. The 183 "neither" starts as the open core.** "The test fails" does not prove a
  change of pair occurs, and the test was not run at `h > 1`. Ineligible: open problem and
  numerical evidence.
- **D-GED-15. "A one-dimensional start is always neither; none of the 195 is one-dimensional."**
  The algebra `L = 0 => K = 0 => gate fails` is eligible (M2G-03, M2G-04); the census that no
  start is one-dimensional is table evidence. Ineligible for that part: numerical evidence.
- **D-GED-16. "`W` is not rational in general; exact arithmetic on outward bounds."** An
  algebraic-number claim about `E` with no derivation here, plus the 585 agreement count.
  Ineligible: external analysis and numerical evidence.
- **D-GED-17. The `eta` evaluation at `t_high` and `z = min(t, M/(2m_i))` on the actual starts.**
  The parabola bound is eligible (M2G-36, M2G-37); the numerical `eta` values and `z` choices are
  table evidence. Ineligible for the values: numerical evidence.
- **D-GED-18. `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and any
  integral or trigonometric atom.** Explicitly excluded by the round rule; no eligible row uses
  one.

## Boundary

This ledger is a mechanical decomposition, not a proof of `m2-gate-exact-decision`. It proves no
dynamical fact: no gate mechanics, no frozen order, no band transfer, no change of pair, no
decision on any real start. It decides no rational start and closes no node. Every eligible row is
a single exact implication, conditional on the dropped joins and conclusions named above. The
child's `sorry`s remain: `note_107_mechanics` and `m2-band-transfer`. `--sorries` on
`general_theorem.totum.py` is unchanged. No strict closure is claimed.
