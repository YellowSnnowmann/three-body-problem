# m1-extract-h44-shadow-and-crossing: mechanical micro-ledger

Read-only extraction for child `h44-shadow-and-crossing` under parent **H4**. This file writes no
proof program and edits no existing file. It breaks the child's exact remaining claim into
elementary obligations with one proof step each, covers every case of that claim, and names every
piece that is not eligible and why. It claims no strict closure. Nothing here closes `H44`, `H4`,
`H`, `M1` or `D`.

## Read basis

- [`h44-shadow-and-crossing.md`](h44-shadow-and-crossing.md), the whole child (status:
  **proved-conditional**; rests on the interface hypotheses S1 to S5, R, C1, C2 and the four named
  sorries in its program).
- [`h44-shadow-and-crossing.totum.py`](h44-shadow-and-crossing.totum.py), the whole program. It
  checks scalar steps only; every row below names the leaf theorem that already states it.
- [`r2-g2-p0-ledger-h41-h43.md`](r2-g2-p0-ledger-h41-h43.md), the directly linked dependency
  ledger for the H41 to H43 blockers the child borrows through S1 to S5 and C1. I read the answer
  table (section 1) and the exponent `1/4` entry only; the child's `p0(d) = c d^(1/4)` is not
  rederived here.
- The child's own quotations of notes 184 and 185 and of leaf h43. I did **not** reopen those
  notes or h43; the child marks what was read and what was quoted, and every such fact used here is
  in DROPPED.

No outside paper was read. The child uses no float run; every program number is an exact integer or
fraction. Sources not read are marked in DROPPED.

## The exact remaining claim of the child

The child's theorem (its section 5, with `LEAF_B.md` row `H44` read: "Compare a finite crossing to
one orbit on that surface"): assume S1 to S5, R, C1 and C2. Then for `p` small enough (depending on
`d, kappa, c, sigma`) there is no segment as in S5 and C2, whatever `n` is. In the child's terms:

- `m_j = |w_j|_inf`, `w_j = y_j - h(x_j)`, `u_j` and `s_j` the largest unstable and stable entries,
  `m_j = max(u_j, s_j)`, `a = kappa p^5`, `b = c' p^9`, `g = a - b`, with `0 < b < a < 1`.
- The rows `u_{j+1} >= (1+a)u_j - b m_j` and `s_{j+1} <= (1-a)s_j + b m_j`, with `m_0, m_n <= theta`.
- The shadow `delta_j = |x_j - g_j|` of one graph orbit, ending in `delta_j <= p^4`.
- The two ends of the segment lie on opposite sides of the invariant circle `C` of C1, in `A+` and
  `A-`, and the map that keeps `C` cannot move one end to the other.

The eligible rows are the finite algebra, order, exponent and set-logic core of these four parts.
Every analytic, dynamical, sourced, topological or numerical piece is in DROPPED.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution,
quotient/remainder or set logic. It must not need `A06` (FTC2 / any definite integral), `A15`
(symbolic trigonometry), wave-integral composition, a cited mathematical source, an unproved
read-only join, external analysis, or numerical evidence. A hypothesis is never the desired
conclusion; a join's conclusion appears only as an antecedent of a one-step implication, and the
join itself is in DROPPED. No conclusion is weakened and no bound is widened.

Conventions. `p` is small and positive, `d > 0`, `rho, K, kappa, c, sigma > 0` are mass constants,
`a = kappa p^5`, `b = c' p^9`, `g = a - b`, `theta = 2 p^M`. A row marked **CHECKED** has its exact
statement already in the named leaf theorem; **EXPRESSIBLE** means the same constructs (`show`,
`exact`, `using`, `change`, `repeats`) can state it, but no program for that row was written in this
pass.

## Coverage of every case of the child's claim

| case | exact case | disposition |
|---|---|---|
| N1 | s.1 notation: `0 < b < a < 1`, `g = a - b` | H44S-01 |
| A1 | s.2 type U: dominance persists forward, `m` grows | H44S-02 |
| A2 | s.2 type S: dominance persists backward | H44S-05 |
| A3 | s.2 type S: decays forward | H44S-03 |
| A4 | s.2 the zero dominated size | H44S-04 |
| A5 | s.2 before `j*`: `m_j <= (1-g)^j m_0` | H44S-06, H44S-07 |
| A6 | s.2 from `j*` on: `m_j <= theta(1+g)^-(n-j)` | H44S-08 |
| A7 | s.2 combine by `min(j,n-j)` | H44S-09 |
| A8 | s.2 edge `j = 0` (`min = 0`) | H44S-09 with `m_0 <= theta` |
| A9 | s.2 edge `j = n` (`min = 0`) | H44S-09 with `m_n <= theta` |
| A10 | s.2 no node of type U (`j* = n+1`) | H44S-07 at every `j` |
| A11 | s.2 a zero node inside the interval | H44S-04 then the type partition |
| B1 | s.3 unstable row from the `C^1` graph map | H44S-10 |
| B2 | s.3 stable row from the `C^1` graph map | H44S-11 |
| B3 | s.3 `b = c' p^9` from the derivative bounds | H44S-12 |
| B4 | s.3 base injection `e_j <= c p^9 m_j` | H44S-13; derivation D-H44-10 |
| B5 | s.3 Lipschitz constants `1+2cp^9`, `1+4cp^9` | H44S-14; derivation D-H44-11 |
| B6 | s.3 `bb < g` and `g - bb >= kappa p^5/2` | H44S-15, H44S-16 |
| C1 | s.4 forward recursion `delta_{j+1} <= (1+bb)delta_j + e_j` | H44S-17 |
| C2 | s.4 normalise by the envelope | H44S-18 |
| C3 | s.4 `q < 1` | H44S-19 |
| C4 | s.4 forward induction `(1-q)nu <= beta/(1+g)` | H44S-20 |
| C5 | s.4 `(g-bb)nu <= beta` | H44S-21, H44S-22 |
| C6 | s.4 forward size `delta <= (2c/kappa)p^4 theta` | H44S-23 |
| C7 | s.4 `delta <= p^4` forward | H44S-24 |
| C8 | s.4 backward recursion and normalisation | H44S-25 |
| C9 | s.4 backward end error and factor 2 | H44S-26, H44S-27 |
| C10 | s.4 case split `j >= m0` vs `j < m0` | H44S-28, H44S-29 |
| C11 | s.4 bound independent of `n` | H44S-20 to H44S-24 (no `n` in the constants) |
| D1 | s.5 ends far from the strip, `|dR| > 4` | H44S-30 |
| D2 | s.5 lower end `R(x_0) <= -3` | H44S-31 |
| D3 | s.5 upper end `R(x_n) >= 3` | H44S-32 |
| D4 | s.5 graph end side, scaled `p^4` reading | H44S-33 |
| D5 | s.5 graph end side, `t` reading | H44S-34 |
| D6 | s.5 graph ends `R(g_0) < -2`, `R(g_n) > 2` | H44S-35, H44S-36, H44S-37 |
| D7 | s.5 `g_0 in A-`, `g_n in A+` | H44S-38 |
| D8 | s.5 the three-case split of `g_{m0}` | H44S-39 |
| D9 | s.5 case `g_{m0} in A+` component | H44S-40 |
| D10 | s.5 case `g_{m0} in A-` component | H44S-41 |
| D11 | s.5 case `g_{m0} in C` | H44S-42 |
| D12 | s.5 orientation reversed (`R` increasing) | same rows with `R -> -R`; symmetry note |
| D13 | s.5 the final no-segment assembly | DROPPED D-H44-15 |

No case of the child is omitted: each of the four parts has an eligible scalar part and a DROPPED
analytic or topological part, and every case of the contradiction is a row.

## Eligible obligations

### Group N. Notation and order (section 1)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H44S-01 | `a > b`, `b >= 0`, `0 < a < 1`, `g = a - b` | `0 < g < a` and `0 < 1 - a < 1` | subtract `b`: `g = a-b > 0` and `g < a` since `b > 0`; `0 < 1-a < 1` since `0 < a < 1` | EXPRESSIBLE |

### Group A. Claim A, the decay law (section 2)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H44S-02 | `a > b`, `b >= 0`, `a < 1`, `u >= s >= 0`, `u2 >= (1+a)u - b u`, `s2 <= (1-a)s + b u` | `u2 >= (1+a-b)u` and `s2 <= u2` | `u2 >= (1+a-b)u`; `s2 <= (1-a+b)u <= (1+a-b)u` since `b < a` | CHECKED `unstable_dominance_persists_one_step` |
| H44S-03 | `a > b`, `b >= 0`, `a < 1`, `s >= u >= 0`, `s2 <= (1-a)s + b s`, `s2 >= 0`, `c = a-b` | `s2 <= (1-c)s` and `(1+c)s2 <= s` | collect `1-a+b = 1-c`; multiply by `(1+c)` and use `(1+c)(1-c) = 1 - c^2 <= 1` | CHECKED `stable_dominance_persists_backward_and_decays` |
| H44S-04 | `u >= s`, `s >= 0`, `u <= 0` | `s <= 0` | chain `0 <= s <= u <= 0` | CHECKED `a_vanishing_vector_stays_vanishing_in_both_types` |
| H44S-05 | at every `k`: `(u_k >= s_k)` implies `(u_{k+1} >= s_{k+1})`; at node `j+1`, `s_{j+1} > u_{j+1}` | at node `j`: `s_j > u_j` | contraposition: `not (u_j >= s_j)` gives `s_j > u_j`, and `u_j >= s_j` would force `u_{j+1} >= s_{j+1}` | EXPRESSIBLE |
| H44S-06 | `0 <= g <= 1` | `(1-g)(1+g) <= 1` and `1-g >= 0` | expand `(1-g)(1+g) = 1 - g^2 <= 1`; `g <= 1` | EXPRESSIBLE |
| H44S-07 | `0 <= g <= 1`, `theta >= 0`, `m_0 <= theta`, `m_j <= (1-g)^j m_0`, `(1-g)^j <= (1+g)^(-j)` | `m_j <= theta (1+g)^(-j)` | chain `m_j <= (1-g)^j m_0 <= (1-g)^j theta <= (1+g)^(-j) theta` | EXPRESSIBLE |
| H44S-08 | `g >= 0`, `theta >= 0`, `j <= n`, `m_n <= theta`, `(1+g)^(n-j) m_j <= m_n` | `m_j <= theta (1+g)^(-(n-j))` | divide by `(1+g)^(n-j) > 0`: `m_j <= m_n (1+g)^(-(n-j)) <= theta (1+g)^(-(n-j))` | EXPRESSIBLE |
| H44S-09 | `theta >= 0`, `g > 0`, `m_j <= theta (1+g)^(-j)`, `m_j <= theta (1+g)^(-(n-j))` | `m_j <= theta (1+g)^(-min(j,n-j))` | `min(j,n-j) <= j` and `<= n-j`; `1+g > 1` reverses the exponent order, so `theta (1+g)^(-min)` is the larger bound | EXPRESSIBLE |

### Group B. The map for `w` and the base injection (section 3)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H44S-10 | `b >= 0`, `w' = (D+E)w` with `D` diagonal; for the unstable entry `i`, `abs(D_ii) >= 1+a`, `abs((Ew)_i) <= b m_j`, `u_j = abs(w_i) <= m_j`, `u_{j+1} >= abs(w'_{j+1,i})` | `u_{j+1} >= (1+a)u_j - b m_j` | reverse triangle: `abs(w'_{i}) = abs(D_ii w_i + (Ew)_i) >= abs(D_ii)abs(w_i) - abs((Ew)_i) >= (1+a)u_j - b m_j`; then `u_{j+1} >= abs(w'_{i})` | EXPRESSIBLE |
| H44S-11 | `a <= 1`, `b >= 0`, `w' = (D+E)w` with `D` diagonal; for every stable `i`, `abs(D_ii) <= 1-a`, `abs((Ew)_i) <= b m_j`, `s_j = max_i abs(w_i)`, `s_{j+1} = max_i abs(w'_{i})` | `s_{j+1} <= (1-a)s_j + b m_j` | triangle upper `abs(w'_{i}) <= (1-a)abs(w_i) + b m_j`; take the max over the finite stable set and use `s_j = max abs(w_i)` | EXPRESSIBLE |
| H44S-12 | `p > 0`, `p <= 1`, `M >= 0`, `c >= 0`, `c' = 2c`, `b = c p^12 + c p^M p^9` | `b <= c' p^9` | `p^12 <= p^9` (`p <= 1`); `p^M <= 1` (`p <= 1`, `M >= 0`) so `c p^M p^9 <= c p^9`; add, `b <= 2c p^9` | EXPRESSIBLE |
| H44S-13 | `c >= 0`, `p >= 0`, `abs(x_{j+1} - f(x_j)) <= c p^9 abs(w_j)`, `abs(w_j) <= m_j`, `e_j = abs(x_{j+1} - f(x_j))` | `e_j <= c p^9 m_j` | multiply `abs(w_j) <= m_j` by `c p^9 >= 0`; chain | EXPRESSIBLE |
| H44S-14 | `t = 2c p^9 >= 0`, `t <= 1/2` | `1/(1-t) <= 1 + 4c p^9` and `1 + 2c p^9 = 1+t` | `1/(1-t) <= 1+2t` iff `0 <= t(1-2t)`, true for `t <= 1/2`; `4c p^9 = 2t` | EXPRESSIBLE |
| H44S-15 | `p > 0`, `c >= 0`, `kappa > 0`, `g >= kappa p^5/2`, `bb = 4c p^9`, `4c p^4 <= kappa/2` | `bb <= g` | `4c p^9 = (4c p^4) p^5 <= (kappa/2) p^5 <= g` | EXPRESSIBLE |
| H44S-16 | `p > 0`, `kappa > 0`, `K = c' + 4c`, `g - bb >= kappa p^5 - K p^9`, `K p^4 <= kappa/2` | `g - bb >= kappa p^5/2` | `K p^9 = (K p^4) p^5 <= (kappa/2) p^5`; subtract from `kappa p^5` | EXPRESSIBLE |

### Group C. The shadow recursion (section 4)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H44S-17 | `e_j = abs(x_{j+1} - f(x_j))`, `g_{j+1} = f(g_j)`, `abs(f(A) - f(B)) <= (1+bb)abs(A-B)`, `delta_j = abs(x_j - g_j)`, `e_j >= 0` | `delta_{j+1} <= (1+bb)delta_j + e_j` | `delta_{j+1} <= abs(x_{j+1} - f(x_j)) + abs(f(x_j) - f(g_j)) <= e_j + (1+bb)delta_j` | EXPRESSIBLE |
| H44S-18 | `a > bb`, `bb >= 0`, `beta >= 0`, `d >= 0`, `E > 0`, `R > 0`, `R E (1+a) = 1`, `d2 <= (1+bb)d + beta R` | `d2 E <= q (d E (1+a)) + beta/(1+a)`, `q = (1+bb)/(1+a)` | multiply by `E`; use `R E = 1/(1+a)` | CHECKED `error_recurrence_normalised_by_the_envelope` |
| H44S-19 | `0 <= bb`, `bb < g`, `q = (1+bb)/(1+g)` | `0 <= q < 1` | cross-multiply by `1+g > 0`: `1+bb < 1+g` | EXPRESSIBLE |
| H44S-20 | `q >= 0`, `q < 1`, `b >= 0` | recurrence `e_after <= q e + b`, `e_0 = 0`, keeps `(1-q)e <= b` | induction (`repeats`); `e <= q e + b` gives `(1-q)e <= b` | CHECKED `the_normalised_error_stays_below_the_geometric_bound` |
| H44S-21 | `a > bb`, `bb >= 0`, `beta >= 0`, `nu >= 0`, `Q > 0`, `Q(1+a) = 1`, `(1 - (1+bb)Q) nu <= beta Q` | `(a-bb)nu <= beta` | multiply by `1+a`; `(1+a) - (1+bb) = a-bb` | CHECKED `the_end_error_is_beta_over_the_gap` |
| H44S-22 | `(g-bb)nu <= beta`, `g-bb > 0`, `beta >= 0`, `nu >= 0`, `delta_j <= nu` | `delta_j <= beta/(g-bb)` | divide by `g-bb > 0`; `delta_j <= nu <= beta/(g-bb)` | EXPRESSIBLE |
| H44S-23 | `p > 0`, `k > 0`, `c >= 0`, `C >= 0`, `nu >= 0`, `g >= k p^5/2`, `g nu <= c p^9 C` | `k p^5 nu <= 2c p^9 C` and `k nu <= 2c p^4 C` | `k p^5 nu <= 2g nu <= 2c p^9 C`; divide by `p^5` | CHECKED `error_size_in_powers_of_p` |
| H44S-24 | `p > 0`, `c >= 0`, `kappa > 0`, `theta > 0`, `delta_j <= (2c/kappa)p^4 theta`, `(2c/kappa)theta <= 1` | `delta_j <= p^4` | `delta_j <= p^4 ((2c/kappa)theta) <= p^4` | EXPRESSIBLE |
| H44S-25 | `bb >= 0`, `beta >= 0`, `g > 0`, `delta_j <= (1+bb)delta_{j+1} + (1+bb)beta(1+g)^(-j)`, `nu_j = delta_j(1+g)^j`, `q = (1+bb)/(1+g)` | `nu_j <= q nu_{j+1} + (1+bb)beta` | multiply by `(1+g)^j > 0`; `(1+bb)(1+g)^j = q (1+g)^(j+1)` | EXPRESSIBLE |
| H44S-26 | `q = (1+bb)/(1+g)`, `(1-q)nu_j <= (1+bb)beta`, `g-bb > 0`, `beta >= 0`, `delta_j <= nu_j` | `delta_j <= (1+g)(1+bb)beta/(g-bb)` | `1-q = (g-bb)/(1+g)`; `nu_j <= (1+g)(1+bb)beta/(g-bb)`; `delta_j <= nu_j` | EXPRESSIBLE |
| H44S-27 | `p > 0`, `c >= 0`, `kappa > 0`, `theta > 0`, `delta_j <= 2(2c/kappa)p^4 theta`, `(4c/kappa)theta <= 1` | `delta_j <= p^4` | `delta_j <= p^4 ((4c/kappa)theta) <= p^4` | EXPRESSIBLE |
| H44S-28 | `n >= 0`, `0 <= j <= n`, `2j >= n` | `min(j, n-j) = n-j` | `n-j <= j`; the minimum of two integers is the smaller | EXPRESSIBLE |
| H44S-29 | `n >= 0`, `0 <= j <= n`, `2j <= n` | `min(j, n-j) = j` | `j <= n-j`; the minimum is the smaller | EXPRESSIBLE |

### Group D. The crossing (section 5)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H44S-30 | `p > 0`, `sigma > 0`, `D > 0`, `rate >= sigma`, `dr p^3 >= rate D`, `p^3 < sigma D/4` | `dr > 4` | `dr >= rate D/p^3 >= sigma D/p^3 > 4` | CHECKED `the_strip_and_the_ends_are_far_apart_in_r` |
| H44S-31 | `R(x_0) <= R(mid) - 4`, `R(mid) <= 1` | `R(x_0) <= -3` | substitute `R(mid) <= 1`: `R(x_0) <= 1 - 4 = -3` | EXPRESSIBLE |
| H44S-32 | `R(x_n) >= R(mid) + 4`, `R(mid) >= -1` | `R(x_n) >= 3` | substitute `R(mid) >= -1`: `R(x_n) >= -1 + 4 = 3` | EXPRESSIBLE |
| H44S-33 | `p > 0`, `p <= 1`, `C_R > 0`, `C_R p < 1`, `abs(R(g_0) - R(x_0)) <= p^4(1/4 + C_R p^9)` | `abs(R(g_0) - R(x_0)) < 1` | `p^4 <= 1` and `C_R p^9 <= C_R p < 1`; bracket `<= 5/4`; product `< 1` when `p` is small | EXPRESSIBLE |
| H44S-34 | `p > 0`, `C_R > 0`, `abs(R(g_0) - R(x_0)) <= p^4 C_R p^-3`, `C_R p < 1` | `abs(R(g_0) - R(x_0)) < 1` | `p^4 p^-3 = p`; `abs(...) <= C_R p < 1` | EXPRESSIBLE |
| H44S-35 | `R(x_0) <= -3`, `abs(R(g_0) - R(x_0)) < 1` | `R(g_0) < -2` | `R(g_0) < R(x_0) + 1 <= -2` | EXPRESSIBLE |
| H44S-36 | `R(x_n) >= 3`, `abs(R(g_n) - R(x_n)) < 1` | `R(g_n) > 2` | `R(g_n) > R(x_n) - 1 >= 2` | EXPRESSIBLE |
| H44S-37 | `p > 0`, `p < 1`, `e >= 0`, `e <= p^4`, `D1 >= 1`, `p^3 < 1/4` | `D1 - e >= 1/2` and `p^4 < p^3` | `e <= p^4 < p^3 < 1/2`; `D1 >= 1`, so `D1 - e >= 1/2` | CHECKED `a_t_error_of_p4_does_not_change_the_side` |
| H44S-38 | `R(g_0) < -2`, `R(g_n) > 2`, `A- = {R < -1}`, `A+ = {R > 1}` | `g_0 in A-` and `g_n in A+` | `-2 < -1`, so `R(g_0) < -1`; `2 > 1`, so `R(g_n) > 1` | EXPRESSIBLE |
| H44S-39 | the cylinder is `C union comp+ union comp-`, the three sets pairwise disjoint, `g_{m0}` in the cylinder | `g_{m0} in C`, or `in comp+`, or `in comp-`, exactly one | a three-way partition: membership in the union gives at least one; pairwise disjointness gives at most one | EXPRESSIBLE |
| H44S-40 | `f(comp+) = comp+` and `f^-1(comp+) = comp+`; `g_j = f^(j-m0)(g_{m0})` for all `j`; `g_0 in comp-`; `comp+ ∩ comp- = empty`; `g_{m0} in comp+` | contradiction (`false`) | `g_0 = f^-m0(g_{m0})` stays in `comp+`; it cannot also lie in the disjoint `comp-` | EXPRESSIBLE |
| H44S-41 | `f(comp-) = comp-` and `f^-1(comp-) = comp-`; `g_j = f^(j-m0)(g_{m0})`; `g_{m0} in comp-`; `g_n in comp+`; `comp- ∩ comp+ = empty` | contradiction (`false`) | `g_n = f^(n-m0)(g_{m0})` stays in `comp-`; it cannot also lie in the disjoint `comp+` | EXPRESSIBLE |
| H44S-42 | `f(C) = C`; `g_0 = f^-m0(g_{m0})`; `g_{m0} in C`; `C subset {abs(R) <= 1}`; `R(g_0) < -2` | contradiction (`false`) | `g_0 in C` gives `abs(R(g_0)) <= 1`, contradicting `R(g_0) < -2` | EXPRESSIBLE |

## What the rows give and do not give

- They give the finite skeleton of the child: the type partition and the two-sided decay of Claim A
  (H44S-01 to H44S-09), the unstable/stable row extraction and the error and Lipschitz arithmetic
  (H44S-10 to H44S-16), the forward and backward shadow recursions, their end errors and the `p^4`
  size (H44S-17 to H44S-29), and the crossing signs, side preservation and three contradiction
  cases (H44S-30 to H44S-42).
- They do **not** prove the child. Every dynamical, analytic and topological input is dropped: S1 to
  S5, R, C1, C2, the mean-value form of the `w` map, the lift and the two Lipschitz constants, the
  Jordan separation of the cylinder, and every cited source. No eligible row produces the return
  map, the graph, the tube, the twist coordinate or the invariant circle; each row is a single
  scalar, order or set-logic implication conditional on the dropped joins.
- The bound is independent of `n`: no constant in H44S-20 to H44S-24 contains `n`; only the
  exponent `-(n-j)` or `-j` does.
- The orientation-reversed case (R increasing in `t`) is the same argument with `R -> -R` and the
  labels `A+`, `A-`, `x_0`, `x_n` swapped; H44S-31, H44S-32 and H44S-38 already cover both signs.
- **No strict closure.** `strict_closed` is not asserted. The child's `proved-conditional` verdict
  stands, resting on S1 to S5, R, C1, C2 and the four named sorries. The `--sorries` check on
  `general_theorem.totum.py` is unchanged.

## DROPPED (ineligible, with reason)

- **D-H44-01. S1, the form of the return map.** `x' = F(x,y)`, `y' = D(T)y + r(x,y)` on `|y| <= 1`,
  `D` diagonal with stable eigenvalues `<= 1 - kappa p^5` and unstable `>= 1/(1 - kappa p^5)`.
  Quoted from note 184 section 3. Ineligible: unproved read-only join and cited source. H44S-10 and
  H44S-11 take only the diagonal and error bounds as antecedents.
- **D-H44-02. S2, the small coupling.** `|D_x F - I| + |d_y F| <= c p^9`, `|D r| <= c p^12`, and the
  `T`-part of `F` moving `T` by at most `c p^N`. Quoted, not rechecked. Ineligible: read-only join.
- **D-H44-03. S3, the invariant graph.** A `C^1` map `h` with `|Dh| <= p^M` and the exact identity
  `D(T)h(x) + r(x,h(x)) = h(F(x,h(x)))`. The fixed point of the note 184 iteration. Ineligible:
  read-only join and cited source.
- **D-H44-04. S4, the base map.** `f(x) = F(x,h(x))` a homeomorphism of the cylinder moving `T` by
  at most `1` on the lift. Quoted. Ineligible: read-only join.
- **D-H44-05. S5, the tube.** `|y_j - h(x_j)| <= theta = 2 p^M` for all `j` and the trimming of
  `O(p^-5 log(1/p))` nodes at both ends, with the units of the two `M` chosen so the tube lies in
  `|y| <= 1`. Ineligible: read-only join and unchecked bookkeeping.
- **D-H44-06. R, the monotone twist coordinate.** `R(lambda,t) = omega(t,h) - n0 - gamma0` strictly
  monotone in `t`, `|d_t R| >= sigma/p^3` and `<= C_R/p^3`, `|d_lambda R| <= 1/4`,
  `|R(lambda,t_mid)| <= 1`, constant beyond the band. Quoted from notes 184 and 185. Ineligible:
  read-only join and cited source. H44S-30 to H44S-34 use its conclusions only as antecedents.
- **D-H44-07. C1, the invariant circle.** A simple closed essential curve `C` in `{|R| <= 1}` with
  `f(C) = C`, from leaf h43. Ineligible: unproved read-only join and Herman's theorem as a cited
  source (not read). H44S-39 to H44S-42 take `C` and its invariance as antecedents.
- **D-H44-08. C2, the traverse.** `t_0 >= 4.9 d` and `t_n <= 2.1 d` (or the reverse). The traverse
  hypothesis. Ineligible: read-only join / problem definition, not an implication.
- **D-H44-09. The mean-value form of the `w` map.** `w_{j+1} = (integral over s of dPsi(s w)) w` by
  the fundamental theorem of calculus on the segment, with `|dPsi(v) - D(T)| <= b`. Named sorry
  `mean_value_form_of_the_w_map`. Ineligible: `A06` (FTC on a segment) and external analysis. Only
  the algebraic row extraction H44S-10, H44S-11 is eligible.
- **D-H44-10. The base injection derivation.** `e_j = |x_{j+1} - f(x_j)| <= c p^9 m_j` from S2 and
  the mean value inequality on `F(x,h+w) - F(x,h)`. Ineligible: the mean value inequality
  (external analysis). H44S-13 gives only the substitution once the derivative bound is assumed.
- **D-H44-11. The lift and the two Lipschitz constants.** That `f_h` is a homeomorphism of the
  cylinder with `|Df - I| <= 2 c p^9` and Lipschitz constants `1+2cp^9` and `1/(1-2cp^9)`. Named
  sorry `the_graph_orbit_and_the_cylinder_lift`. Ineligible: external analysis and read join. H44S-14
  gives only the arithmetic `1/(1-t) <= 1+2t`.
- **D-H44-12. The separation by an invariant circle.** A homeomorphism of the cylinder that keeps
  an essential simple closed curve `C` and both ends maps each component of the complement onto
  itself. Named sorry `an_invariant_essential_circle_in_the_strip_separates_the_ends`. Ineligible:
  cited topology (Jordan separation). H44S-40 to H44S-42 take the preservation as antecedent.
- **D-H44-13. Global iterates of the graph orbit.** That `f^(j-m0)` and `f^-(m0)` exist for every
  `j` in `0..n`, using S4 (a homeomorphism). Ineligible: read-only join.
- **D-H44-14. The change of `R` under the `p^4` error.** `|R(g_0) - R(x_0)| <= p^4(1/4 + C_R p^9)`
  in the scaled reading, or `C_R p` in the `t` reading, from the derivative bounds of R and the
  `delta` bound. Ineligible: join R and external analysis. H44S-33 and H44S-34 give only the scalar
  order.
- **D-H44-15. The final no-segment assembly.** "S1 to S5, R, C1, C2 forbid a segment." It composes
  all the joins, Claim A, the shadow, the crossing signs and the three contradictions. Ineligible:
  it is the assembly of unproved read-only joins and external topology, not one elementary step.
  H44S-39 to H44S-42 give the logical case core, not the theorem.
- **D-H44-16. The "extension of note 184 sec 3 is not used" claim.** That the whole graph orbit stays
  in the working band and the extension is not needed. Ineligible: read-only join and external
  analysis.
- **D-H44-17. `A06` (FTC2 / any definite integral).** The integral form of the `w` map, any energy or
  drift obtained by integration, and every evaluated integral. Excluded by the round rule; no
  eligible row uses one.
- **D-H44-18. `A15` (symbolic trigonometry).** Exact trig derivatives, quadrature and moments in
  `omega`, `Omega0` and `R`. Excluded by the round rule; no eligible row uses one. The Lagrange and
  order rows here are algebraic.
- **D-H44-19. Wave-integral composition.** The normal-form coefficients and averaging remainder of
  notes 183, 184 and 185, the Fourier remainder, and every "same estimate at any finite order"
  statement. Excluded by the round rule. Only the exponent bookkeeping H44S-12 survives as algebra.
- **D-H44-20. Cited sources.** Notes 184 (sections 3 to 5) and 185, leaf h43, Herman and
  Lazzarini-Marco-Sauzin (arXiv:1507.02050 section 3.6), the mean value inequality, and Jordan
  separation. Not read or not derived here. Ineligible.
- **D-H44-21. Numerical evidence.** The child uses no float run; every program number is an exact
  integer or fraction. A table, grid or finite run would be ineligible, and none is used.
- **D-H44-22. Statement repairs, not obligations.** The two repairs (the graph needs only `C^1`, no
  second derivative; the margin is of order `d`, not `p^4`) and the two smaller repairs (the
  backward increment is not needed in the growth argument; the envelope is
  `theta (1+c)^(-min(j,n-j))` with the tube size `theta`). They are wording fixes, and no row
  states them.
- **D-H44-23. The "if some `m_j` is zero all is trivial" shortcut.** A proof remark, not an
  implication. A zero node has `u = s = 0` and is type U by H44S-04; the type partition of H44S-02,
  H44S-07 and H44S-08 then covers its interval, so no separate row is needed and the shortcut is
  not used as a hypothesis.
- **D-H44-24. Any weakening or circular step.** No row weakens a conclusion or widens a bound, and
  no row uses a desired conclusion (for example "no crossing" or "`R(g_0) < -2`") as a hypothesis.
  A piece that would extract the shadow or the crossing from its own conclusion is dropped under
  D-H44-09, D-H44-11 or D-H44-15.

## Boundary

This ledger is a mechanical decomposition, not a proof of `h44-shadow-and-crossing`. It proves no
dynamical fact: no return map, no invariant graph, no tube, no twist coordinate, no invariant
circle, no shadowing and no crossing exclusion. It closes no node and decides no orbit. Every
eligible row is a single exact scalar, order or set-logic implication conditional on the dropped
joins and the four named sorries. No strict closure is claimed.
