# m1-extract-m2-infinite-switches-time: mechanical micro-ledger for child m2-infinite-switches-time under parent M2

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for the child
`m2-infinite-switches-time` (leaf [`m2-infinite-switches-time`](m2-infinite-switches-time.md)
and program [`m2-infinite-switches-time.chem.py`](m2-infinite-switches-time.chem.py)) under
parent `M2` of [`LEAF_B.md`](../../LEAF_B.md). It is read-only: this file is new, no existing
leaf, program or ledger is edited, and no proof program is written. It splits the child's
remaining claim into one-step obligations, keeps only self-contained elementary implications
that current chemlean can check, and lists every excluded piece with its reason. Nothing here
closes `M2`, the child, `B` or `D`, and no row is a self-declared strict closure. The child
stays non-strict.

## Read basis, and what is joined by reading

Read in full for this extract:

- [`m2-infinite-switches-time.md`](m2-infinite-switches-time.md) (275 lines) and
  [`m2-infinite-switches-time.chem.py`](m2-infinite-switches-time.chem.py) (100 lines). The
  program has three named `sorry`s (`jacobi_split`, `note_107_gate`,
  `switches_versus_turns_beyond_S1`) and six proved arithmetic theorems.
- [`LEAF_B.md`](../../LEAF_B.md): the tree line for `M2` and the `M2` row ("carry the same
  margin across every change, or rule the changes out").
- [`m1-micro-inventory.md`](m1-micro-inventory.md): the row naming this child (`M2 leaf;
  non-strict`) and the five-child M2 list.
- [`m1-extract-m2.md`](m1-extract-m2.md): the directly linked parent ledger. It already carries
  this child's arithmetic as `M2-28` to `M2-33` and drops the infinite-case analysis as
  `D-M2-13`, `D-M2-15`, `D-M2-16`. This ledger refines those rows and does not contradict them.
- [`m2-band-transfer.md`](m2-band-transfer.md): header only. It names the orbit-level margin
  carry that this child explicitly leaves open; it is a receiver, not a dependency of a row here.

Not read, and nothing below rests on them: note 107, note 41, `the_end_state.chem.py`, and every
outer paper. The child reports note 107 sections 1 to 3 read in full; this extract does not
re-read it. Its gate enters only as an explicit scalar antecedent (D-MI-01). No float run is used.

Joins by reading, checked by no program:

- **JE-1.** That the child's remaining claim is exactly (R1) to (R5) in section 1, with the
  corrections there. Read from the child's sections 2, 3, 5 and 6.
- **JE-2.** That each eligible row is a mechanical part of a named proof step, and that the rows
  cover the algebra of those steps. The mapping is by reading; chemlean checks each row, not it.
- **JE-3.** That `S = A + B` is the sum of the three mass products, that `mu_min` is the least of
  `mu_ij, mu_ik`, and that `V^2 = 2S/(d mu_min)` is the child's speed constant. Read from section
  1. The radical form `c = (h-1)d^{3/2}sqrt(mu_min)/sqrt(2S)` is not used; no row needs it.
- **JE-4.** That the child's `Band(h) = {max(r_ij,r_ik) <= h p}` is the same set as
  `{|D| <= (h-1) p}`. The algebra `max = p + |D|` is checked by MI-08/MI-09; that this is the
  child's band is by reading.

## 1. The exact remaining claim

The child is `proved-conditional` on GATE. Setting: `G = 1`, masses `m_i, m_j, m_k > 0`, centre
of mass at rest, `E = -W < 0`, `W > 0`; a solution safe on `[0, infinity)` with floor `d > 0`
(all three gaps at least `d`); `A = m_j m_k`, `B = m_i(m_j+m_k)`, `S = A + B`;
`p = min(r_ij, r_ik)`, `l = r_jk`, `y = l/p`, `D = r_ij - r_ik`;
`mu_ab = m_a m_b/(m_a+m_b)`, `mu_min = min(mu_ij, mu_ik)`, `V^2 = 2S/(d mu_min)`;
`c = (h-1)d/V`; GATE at some `h > 1` and `t_gate` in `(0,1)` gives `eta > 0`, `y < t_gate` and
`E_jk < -eta W` on the whole band; `B(T) = { t in [0,T] : E_jk(t) < -eta W }`; and `N(T)` is the
largest number of outside-band times with alternating sign of `D`. The exact remaining claim is:

- **(R1) Theorem 1.** For every `T`, `|B(T)| >= N(T) c`, hence `N(T) <= T/c`
  `= V T / ((h-1)d)`.
- **(R2) Theorem 2.** If `N(T) -> infinity`, there are pairwise disjoint closed intervals
  `J_1, J_2, ...` in `[0, infinity)`, each of length at least `c`, on which
  `y < t_gate`, `E_jk < -eta W`, `r_jk < A/(eta W)`, `min(r_ij,r_ik) > r_jk/t_gate`, and
  `max(r_ij,r_ik) <= h min(r_ij,r_ik)`; moreover `inf J_k -> infinity` and
  `|B(infinity)| = infinity`.
- **(R3) Theorem 3.** The upper density of `B` is at least
  `c * limsup_{T->infinity} N(T)/T`; under DENS (`limsup N(T)/T > 0`) this is positive.
- **(R4) Theorem 4.** Around each zero of `D` the interval `(s-tau, s+tau)`, `tau = c/2`, lies in
  the band with `E_jk < -eta W`; zeros are either all of `[0,infinity)` or isolated; and
  `|B(T)| >= c M(T)`, where `M(T)` counts separated zeros. A density statement again needs a
  limsup hypothesis. If the orbit is in the band for all large `t`, then `jk` is compact forever.
- **(R5) Section 6.** The interval data of (a), the DENS consequence (b), the always-true count
  (c), and the bounded-`N` reduction to `m2-frozen-reduces-to-M1` (d). Section 7's claim about
  turns beyond `S1` is not proved (the named `sorry`).

The mechanical residue is R1, the interval count and section-4 geometry of R2, the pointwise
division of R3, and the `tau` arithmetic of R4. Everything dynamical, analytic, sourced or
numerical is in section 6.

## 2. Case coverage

Every case of the claim is either assigned eligible rows or entered in the dropped list.

| case | exact case | rows | disposition |
| --- | --- | --- | --- |
| C1 | finite `T`, finitely many switches | MI-20, MI-21, MI-36 | count arithmetic kept; the interval selection is dropped (D-MI-04, D-MI-05) |
| C2 | `N = 0` or `N = 1` | MI-20, MI-21 | vacuous/order; no separate obligation |
| C3 | `N(T) -> infinity` | MI-20 to MI-25, MI-36 | per-window count kept; the infinite sequence, `inf J_k -> infinity` and `|B| = infinity` are dropped (D-MI-07) |
| C4 | outside-band switches with alternating sign | MI-14 to MI-19, MI-24 | transit and separation arithmetic kept; continuity and IVT selection dropped (D-MI-04) |
| C5 | band-internal zero crossings of `D` | MI-26, MI-27 | interval arithmetic kept; analytic zero theory dropped (D-MI-09) |
| C6 | `D == 0` on all of `[0,infinity)` | none | definitional/dynamical: no order change; dropped (D-MI-09) |
| C7 | DENS holds | MI-23 | pointwise density inequality kept; limsup is dropped (D-MI-08) |
| C8 | DENS fails, switches sparse (`N(T) ~ log T`) | MI-20, MI-21 | per-window count kept; the "only `|B| = infinity`" conclusion is dropped (D-MI-07, D-MI-08) |
| C9 | tail in the band forever | none | dynamical consequence "`jk` compact forever, no switch"; dropped (D-MI-09) |
| C10 | every `t` in a `J_k` (section 4 geometry) | MI-28 to MI-35 | distances and energy-gap arithmetic kept; GATE itself dropped (D-MI-01) |
| C11 | section 6(a) assembled interval data | MI-28 to MI-36 | the geometry is kept; the orbit-level reading and margin carry are dropped (D-MI-13) |
| C12 | section 6(b) under DENS | MI-23 | pointwise part kept; limsup dropped (D-MI-08) |
| C13 | section 6(c) always | MI-22 | count kept |
| C14 | section 6(d) `N` bounded reduces to M1 | none | read dependency on `m2-frozen-reduces-to-M1`; dropped (D-MI-12) |
| C15 | section 7, turns beyond `S1` | MI-31 only | only `p > l/t` is eligible; the turn claim is the named `sorry`; dropped (D-MI-11) |
| C16 | any `h > 1` | MI-05, MI-06, MI-15 to MI-19 | all rows use only `h-1 > 0` |
| C17 | arbitrary positive masses | MI-01 to MI-03 | rows are symbolic in the masses; no mass case split |
| C18 | pair labels `{i,j,k}` permuted | MI-08, MI-09, MI-28 to MI-35 | rows use the fixed labels of the child; no extra case |

No case of the claim is omitted: each has either an eligible row or a DROPPED entry, and most
have both.

## 3. Eligibility rule used

A row is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. No row uses `A06`, `A15`, wave-integral composition, a cited mathematical
source, an unproved read-only join, external analysis, or numerical evidence. A desired
conclusion is never placed among a row's hypotheses: the GATE outputs `y < t_gate` and
`E_jk < -eta W`, the chain-rule bound `|r_ab'| <= |v_ab|`, the transit endpoints, the interval
selection, and the total length appear only as explicit antecedents of arithmetic rows, and every
one of those inputs is in DROPPED. No bound is widened and no case is dropped.

Notation. `A, B, S, d, W, eta, h, V, c, tau, mu_ab, mu_min` as in section 1, with `tau = c/2`.
`p = min(r_ij,r_ik)`, `l = r_jk`, `D = r_ij - r_ik`, `E_jk = T_jk - A/l` with `T_jk >= 0`,
`g = eta W`, `q = A/l`. Rows are in dependency order. "Route" names an existing chemlean
construct or the child's existing theorem; no new or lax rule is proposed. Each row is one step;
`show` means `unknown(...)` with `given(...): return show(...)`.

## 4. Eligible obligations

### Group P: positivity of the named constants

| ID | Exact hypotheses | Exact conclusion | The one proof step | Route |
|---|---|---|---|---|
| MI-01 | `m_i,m_j,m_k > 0`, `A = m_j m_k`, `B = m_i(m_j+m_k)`, `S = A+B` | `A > 0`, `B > 0`, `S > 0` | products of positives; `m_j+m_k > 0`; sum of positives | `show`; order |
| MI-02 | `m_a, m_b > 0`, `mu_ab = m_a m_b/(m_a+m_b)` | `mu_ab > 0` | quotient of positives | `show` |
| MI-03 | `mu_ij, mu_ik > 0`, `mu_min = min(mu_ij, mu_ik)` | `mu_min > 0` | two cases, one per minimum | finite two-case check; no symbolic `min` rule |
| MI-04 | `S > 0`, `d > 0`, `mu_min > 0`, `V^2 = 2S/(d mu_min)`, `V > 0` | `V^2 > 0` | positive quotient; the sign of the chosen root is the definition | `show` |
| MI-05 | `h > 1`, `d > 0`, `V > 0`, `c = (h-1)d/V` | `c > 0` | `h-1 > 0`; quotient of positives | `show`; order/quotient |
| MI-06 | `h > 1`, `d > 0`, `V > 0`, `tau = (h-1)d/(2V)`, `c = (h-1)d/V` | `c = 2 tau` and `tau > 0` | substitute both definitions; `2(h-1)d/(2V) = (h-1)d/V` | `show`; field arithmetic |
| MI-07 | `eta > 0`, `W > 0`, `g = eta W` | `g > 0` | product of positives | `show` |

### Group B: the band is `|D| <= (h-1)p`

| ID | Exact hypotheses | Exact conclusion | The one proof step | Route |
|---|---|---|---|---|
| MI-08 | `r_ij, r_ik > 0`, `p = min(r_ij,r_ik)`, `D = r_ij - r_ik` | `max(r_ij,r_ik) = p + abs(D)` | two cases `D >= 0` and `D <= 0`; in each the max is one gap, the min the other, and the difference is `abs(D)` | `show` with `max`/`min`; finite two-case |
| MI-09 | `p > 0`, `h > 1`, `max(r_ij,r_ik) = p + abs(D)` | `max(r_ij,r_ik) <= h p` iff `abs(D) <= (h-1)p` | subtract `p`; divide by `p > 0` | `show`; order/quotient |

### Group V: the speed bound `V`

| ID | Exact hypotheses | Exact conclusion | The one proof step | Route |
|---|---|---|---|---|
| MI-10 | `r_12,r_13,r_23 >= d > 0`, `m_a m_b > 0`, `U = m_1m_2/r_12 + m_1m_3/r_13 + m_2m_3/r_23`, `S = m_1m_2 + m_1m_3 + m_2m_3` | `U <= S/d` | each `1/r_ab <= 1/d` (positive denominators); multiply by `m_a m_b > 0` and add the three | `show`; order/quotient |
| MI-11 | `mu > 0`, `d > 0`, `W > 0`, `mu v^2 <= 2T`, `T = U - W`, `U d <= S` | `mu v^2 d <= 2S` | `mu v^2 <= 2T < 2U`; multiply by `d > 0`; `U d <= S` | `show`; existing `a_pair_speed_squared_is_bounded_by_the_total_pair_over_d` |
| MI-12 | `mu_ab >= mu_min > 0`, `S > 0`, `d > 0`, `v_ab^2 <= 2S/(d mu_ab)`, `V^2 = 2S/(d mu_min)` | `v_ab^2 <= V^2` | `1/mu_ab <= 1/mu_min`; multiply by `2S/d > 0`; substitute `V^2` | `show`; order/quotient |
| MI-13 | `x >= 0`, `V > 0`, `x^2 <= V^2` | `x <= V` | `(V-x)(V+x) = V^2 - x^2 >= 0`; divide by `V+x > 0` | `show`; difference of squares |
| MI-14 | `abs(r_ij') <= abs(v_ij) <= V`, `abs(r_ik') <= abs(v_ik) <= V`, `D' = r_ij' - r_ik'` | `abs(D') <= 2V` | `abs(a-b) <= abs(a)+abs(b)`; add the two bounds | `show`; triangle inequality |

### Group T: transit arithmetic

| ID | Exact hypotheses | Exact conclusion | The one proof step | Route |
|---|---|---|---|---|
| MI-15 | `abs(D(t)) <= 2V abs(t-s)`, `abs(t-s) < (h-1)d/(2V)`, `V > 0` | `abs(D(t)) < (h-1)d` | multiply the strict bound by `2V > 0`; cancel | `show`; order |
| MI-16 | `abs(D(t)) < (h-1)d`, `p >= d`, `h > 1` | `abs(D(t)) < (h-1)p` | `(h-1)d <= (h-1)p`; transitivity | `show`; order |
| MI-17 | `D(a) = (h-1)p_a`, `D(b) = -(h-1)p_b`, `p_a,p_b > 0`, `h > 1`, `abs(D(b)-D(a)) <= 2V(b-a)` | `2V(b-a) >= (h-1)(p_a+p_b)` | `D(b)-D(a) = -(h-1)(p_a+p_b)`; take `abs` | `show`; substitution |
| MI-18 | `p_a >= d`, `p_b >= d`, `h > 1` | `(h-1)(p_a+p_b) >= 2(h-1)d` | add `p_a+p_b >= 2d`; multiply by `h-1 > 0` | `show`; order |
| MI-19 | `2V(b-a) >= (h-1)(p_a+p_b)`, `(h-1)(p_a+p_b) >= 2(h-1)d`, `V > 0`, `c = (h-1)d/V` | `b - a >= c` | divide `2V(b-a) >= 2(h-1)d` by `2V > 0`; substitute `c` | `show`; existing `a_transit_between_the_band_edges_takes_at_least_h_minus_one_d_over_V` |

### Group C: count and density arithmetic

| ID | Exact hypotheses | Exact conclusion | The one proof step | Route |
|---|---|---|---|---|
| MI-20 | `N >= 0`, `c > 0`, `m >= N c`, `T >= m` | `N c <= T` | transitivity of `<=` | `show` |
| MI-21 | `N c <= T`, `c > 0` | `N <= T/c` | divide by `c > 0` | `show`; existing `bound_time_grows_at_least_linearly_in_the_switch_count` |
| MI-22 | `N <= T/c`, `c = (h-1)d/V`, `h > 1`, `d > 0`, `V > 0` | `N <= V T/((h-1)d)` | substitute `c`; `1/c = V/((h-1)d)` for positive quantities | `show`; quotient |
| MI-23 | `abs(B(T)) >= c N(T)`, `T > 0`, `c > 0` | `abs(B(T))/T >= c N(T)/T` | divide the inequality by `T > 0` | `show`; quotient |
| MI-24 | integers `N >= 1`, reals `0 <= a_1 <= ... <= a_N <= T`, `a_{k+1}-a_k >= c > 0` | `(N-1)c <= T` | telescoping: `a_N >= a_1 + (N-1)c >= (N-1)c`, and `a_N <= T` | `repeats` + `show` |
| MI-25 | `(N-1)c <= T`, `c > 0` | `N <= 1 + T/c` | divide by `c > 0`; add `1` | `show`; order/quotient |

### Group Z: zero-crossing interval arithmetic

| ID | Exact hypotheses | Exact conclusion | The one proof step | Route |
|---|---|---|---|---|
| MI-26 | `z_{k+1} - z_k >= c`, `tau > 0`, `c = 2 tau` | `z_{k+1} - tau >= z_k + tau` | substitute `c = 2 tau`; rearrange | `show`; order |
| MI-27 | intervals `I_k`, `k=1..M`, pairwise disjoint, `abs(I_k) = c`, `sum_{k=1}^M abs(I_k) <= abs(B(T))` | `abs(B(T)) >= c M` | `sum abs(I_k) = c M`; transitivity | `show`; order |

### Group S: the band geometry at a switch (section 4)

| ID | Exact hypotheses | Exact conclusion | The one proof step | Route |
|---|---|---|---|---|
| MI-28 | `y p = l`, `p > 0`, `0 < y < t` | `l < t p` | multiply `y < t` by `p > 0`; substitute `y p = l` | `show`; existing `the_far_body_is_farther_than_the_pair_gap_over_t` |
| MI-29 | `0 < t < 1`, `p > 0` | `t p < p` | multiply `t < 1` by `p > 0` | `show` |
| MI-30 | `l < t p`, `t p < p` | `l < p` | transitivity of `<` | `show` |
| MI-31 | `y p = l`, `p > 0`, `0 < y < t`, `t > 0` | `p > l/t` | from MI-28, `l < t p`; divide by `t > 0` | `show`; quotient |
| MI-32 | `E = T1 - q`, `q l = A`, `T1 >= 0`, `E < -g`, `g > 0` | `q > g` | `T1 - q < -g` gives `q > T1 + g >= g` | `show`; order |
| MI-33 | `q l = A`, `q > g > 0`, `l > 0` | `g l < A` | multiply `q > g` by `l > 0`; substitute `q l = A` | `show`; existing `a_negative_pair_energy_confines_the_pair_to_a_small_gap` |
| MI-34 | `g l < A`, `g > 0`, `g = eta W`, `l > 0` | `l < A/(eta W)` | divide by `g > 0`; substitute `g` | `show`; quotient |
| MI-35 | `max(r_ij,r_ik) = p + abs(D)`, `max(r_ij,r_ik) <= h p`, `p = min(r_ij,r_ik) > 0` | `max(r_ij,r_ik) <= h min(r_ij,r_ik)` | substitute `max` and `min` | `show`; substitution |
| MI-36 | `J_k`, `k=1..N`, pairwise disjoint intervals in `B(T)`, `abs(J_k) >= c > 0`, `sum_{k=1}^N abs(J_k) <= abs(B(T))` | `abs(B(T)) >= N c` | each term `>= c`; sum the `N` bounds; transitivity | `show`; order |

## 5. What the rows give, and what they do not

- **R1 / section 6(c).** MI-10 to MI-14 give the speed bound as a squared inequality and the
  derivative bound `|D'| <= 2V`; MI-15 to MI-19 give the transit length; MI-20, MI-21, MI-36 give
  `|B(T)| >= N c` and `N <= T/c`; MI-22 gives the corollary `N <= V T/((h-1)d)`. The rows do not
  construct `J_k` and do not prove that `J_k` lies in `B(T)`; those inputs are dropped (D-MI-01,
  D-MI-04, D-MI-05, D-MI-06).
- **R2.** The per-window count (MI-20 to MI-25) and the section-4 geometry (MI-28 to MI-35) are
  kept. The passage to an infinite sequence, `inf J_k -> infinity` and `|B(infinity)| = infinity`
  is dropped (D-MI-07).
- **R3.** MI-23 is the pointwise division. The limsup, the upper density and DENS are dropped
  (D-MI-08).
- **R4.** MI-06 and MI-26 give `2 tau = c` and the disjointness of the zero intervals; MI-27 gives
  the conditional `|B(T)| >= c M(T)`. Analyticity, isolated zeros and the `M(T)` definition are
  dropped (D-MI-09).
- **R5.** Only MI-31 (`p > l/t`) survives from section 7. The turns claim is the named `sorry`
  and is dropped (D-MI-11); the bounded-`N` reduction is dropped (D-MI-12).

The desired conclusions are never hypotheses: MI-21 assumes `N c <= T`, not the count bound;
MI-36 assumes the total length bound, not `|B(T)| >= N c`; MI-27 assumes the containment length
bound, not `|B(T)| >= c M`; MI-16 assumes `p >= d`, not the transit length. No row weakens a
bound or widens a hypothesis.

## 6. DROPPED (ineligible), with the exact reason

- **D-MI-01. GATE (note 107 sections 1 and 2; child's J1, `sorry note_107_gate`).** That the
  inequality (1) of note 107 gives, at every time in the band, `y < t_gate` and
  `E_jk < -eta W/(1-y) < -eta W`, with `eta = 1 - (A+B)^2 C/K > 0`. Ineligible: a cited source and
  an unproved read-only join. Its two conclusions appear only as explicit antecedents of MI-28 to
  MI-36.
- **D-MI-02. The Jacobi split of the kinetic energy (child's J3, `sorry jacobi_split`).** That in
  the centre frame `T = mu_ab|v_ab|^2/2 + m_c(m_a+m_b)|w|^2/(2M)`, so `mu_ab|v_ab|^2 <= 2T`.
  Ineligible: a textbook coordinate identity and an unproved read-only join. Used only as an
  antecedent of MI-11.
- **D-MI-03. The chain rule and differentiability of the gaps (child's J2).** That `r_ab` is
  differentiable on the safe prefix and `|d r_ab/dt| <= |v_ab|` almost everywhere, with the
  derivative of a norm. Ineligible: external analysis. Used only as an antecedent of MI-14.
- **D-MI-04. Lemma 1 and Lemma 2 selection (child's section 2).** Continuity of `D - (h-1)p`,
  the `sup`/`inf` definitions of `a` and `b`, the intermediate-value equalities
  `D(a) = (h-1)p(a)` and `D(b) = -(h-1)p(b)`, strictness, and the interval `[a,b]` inside the
  band. Ineligible: continuity and the intermediate value theorem, external analysis. Only the
  arithmetic MI-15 to MI-19 is kept.
- **D-MI-05. The disjoint-interval selection (child's section 3).** That applying Lemma 2 to
  consecutive outside-band switch times gives `J_k` inside `[s_{k-1},s_k]`, that parent intervals
  meet only at `s_k`, that `s_k` is outside the band, and hence that the `J_k` are pairwise
  disjoint. Ineligible: external analysis and a read join on the switch sequence. Only the count
  arithmetic MI-20, MI-21, MI-36 is kept.
- **D-MI-06. Finite additivity and monotonicity of interval length.** That the sum of the lengths
  of finitely many pairwise disjoint intervals is the length of their union, that a union contained
  in `B(T)` has length at most `|B(T)|`, and that `[0,T]` has length `T`. Ineligible: a measure
  fact, not one of the allowed algebra/order/substitution steps. Rows MI-20, MI-27, MI-36 take
  the resulting scalar inequalities (`m <= T`, `sum abs(I_k) <= abs(B(T))`) as explicit
  hypotheses; the fact itself is not proved here.
- **D-MI-07. The infinite tail (child's Theorem 2 passage and Theorem 4 tail).** That
  `N(T) -> infinity` gives an infinite alternating sequence of outside-band times, that a bounded
  set meets finitely many disjoint intervals of length `c`, that `inf J_k -> infinity`, and that
  `|B(infinity)| = infinity`. Ineligible: external analysis (choice, sequence and compactness
  arguments, the Archimedean property). Only the finite-window count MI-24, MI-25 is kept.
- **D-MI-08. DENS, limsup and the density conclusion.** `DENS: limsup_{T->infinity} N(T)/T > 0`,
  the upper-density statement `upper density of B >= c limsup N(T)/T`, and its positive-density
  corollary. Ineligible: limsup/lower-upper density, external analysis. Only the pointwise
  division MI-23 is kept. The child itself shows the argument gives only `|B| = infinity` without
  DENS.
- **D-MI-09. Analytic zero theory (child's Theorem 4).** That `D` is real analytic on the safe
  orbit, that its zeros are isolated and finite in every `[0,T]` unless `D == 0`, that order
  changes pass through zeros, the definition of `M(T)`, and the dynamical conclusion "in the band
  for all large `t` implies `jk` compact forever and no switch". Ineligible: external analysis
  (real analyticity, isolated zeros, dynamical reading). Only MI-06, MI-26, MI-27 are kept.
- **D-MI-10. Note 107 section 3 numbers and the sampled levels.** The four levels at which GATE
  holds at `h = 1.002`, the quoted `t` between `0.16` and `0.42`, and any statement that a level
  satisfies GATE. Ineligible: a cited source and numerical evidence; the child quotes, not
  recomputes, them. Nothing in the ledger rests on them.
- **D-MI-11. Turns beyond `S1` (child's section 7, `sorry switches_versus_turns_beyond_S1`).**
  "The switch intervals cannot all coincide with turns beyond `S1`", the definition of a turn as
  `R' = 0` beyond `S1`, and "if `p < S1` on `J_k` then `J_k` contains no turn beyond `S1`".
  Ineligible: an ill-posed/definitional statement, a cited end-state notion, and a named `sorry`.
  Only `p > l/t` (MI-31) is eligible, and it decides no turn.
- **D-MI-12. Section 6(d), the bounded-`N` reduction to M1.** "If `N(T)` stays bounded, `M2`
  reduces to finitely many switches, hence to M1 with the final pair fixed." Ineligible: a read
  dependency on `m2-frozen-reduces-to-M1` and on the M1 assembly; nothing here proves it.
- **D-MI-13. The margin carry across `J_k` and the use of the geometric data.** "For `M2` one
  must carry the margin across each `J_k`", the quadrupole error, the "not a limit ratio" reading,
  and the transfer to `m2-band-transfer`. Ineligible: an open dependency (orbit-level margin
  carry) and a read-only join to another child. This child gives only the geometry and duration.
- **D-MI-14. `A06`, `A15`, wave-integral composition, and any integral or trigonometric atom.**
  Explicitly ineligible by the round rule. No eligible row uses a definite integral, an
  antiderivative, a trigonometric parametrisation or a wave/averaged integral.
- **D-MI-15. Every float, `Decimal`, grid or numerical run.** The child uses none; any sampled
  check of a transit length or a density is evidence only. Ineligible: numerical evidence.
- **D-MI-16. The unproved read-only model joins of the child.** J1 (GATE), J2 (chain rule and
  interval choice), J3 (Jacobi split), J4 (that the program's arithmetic is the arithmetic of
  sections 2 to 4), J5 (that any sampled level of note 13 satisfies GATE), and the orbit-level
  switch-sequence model. Each appears only as an explicit antecedent where a row states it.
  Ineligible: unproved read-only joins.

## 7. Boundary

This ledger is a mechanical decomposition, not a proof of the child. It proves no dynamical fact:
no gate, no transit-time selection, no interval construction, no infinite tail, no zero
isolation, no DENS, no density statement, no margin carry, and no turn claim. Its eligible rows
are exactly the finite algebra and order that any future proof must contain: positivity of the
constants, the band identity `max = p + |D|`, the speed-bound arithmetic, the transit length,
the count and density arithmetic, the zero-interval arithmetic, and the section-4 geometry. The
blocking pieces are D-MI-01 (GATE), D-MI-04/D-MI-05 (transit and interval selection), D-MI-07
(infinite tail), D-MI-08 (limsup/DENS), D-MI-09 (analytic zeros), and D-MI-13 (margin carry).
No strict closure is claimed, and `--sorries` on `general_theorem.chem.py` is unchanged.
