# h6-shared-join-36-h-j-saddle: the saddle value `D0 v* = O(p^3)`, proved once

Shared join **J-SADDLE** (an ODE evaluation at a fixed point). The statement, in the words of the
task and the consumer:

> At the saddle `phi in pi Z`, `v = 0`, the slow field `phi' = v`, `v' = Lambda X Y1` has a fixed
> point, so the per-circuit drift of the slow variable is `D0 v* = O(p^3)`.

Program: [h6-shared-join-36-h-j-saddle.chem.py](h6-shared-join-36-h-j-saddle.chem.py).
`uv run chemlean` on it: `ok (6 theorems; resting 5 on assumptions)`. `--sorries` lists nothing
(the "assumptions" are the `given` case hypotheses of the six theorems, named in the program).
`uv run ruff check` and `uv run ruff format --check` on the program: clean.

**Status: proved-conditional; `strict_closed = false`.** The implication from the row to the
saddle value is proved in full below: the `p^2` term of the drift is the slow field's `v`
component, the saddle is a fixed point so that term is exactly `0`, and the row's remainder is
`O(p^3)`. There is **no new read join**, no `sorry`, and no open reduction introduced by this
file. The one input is the consumer's existing named hypothesis `S-ROWS`, the row-4 remainder of
[r3-k4-cnew-rows](r3-k4-cnew-rows.md); this file does not re-read it as a new premise, it takes
it in the form the consumer already states it. That input is itself open, so the cluster is not
strictly closed; the exact blocker is Section 8.

## The shared statement, exact

Work on the band `B(d, V)` of [r3-k4-cnew-rows](r3-k4-cnew-rows.md): `0 < p <= p0(d, V)`,
`d <= |A| <= 1 - d`, `|v*| <= V`, with `d > 0` and `V` fixed. Let `(phi, v, u1, u2)` be the slow
coordinates of note 183 (1), and let the **saddle** be the point

    phi in pi Z  (phi = k pi, k an integer),     v = 0,     u1 = u2 = 0.

Its second pair of coordinates is fixed by the fast graph `u1 = 0`, `u2 = -w Y1/8`, because at
`phi in pi Z` one has `Y1 = |A| sin phi = 0` (Section 2).

**J-SADDLE.** Assume the consumer's row hypothesis `S-ROWS`:

    (R)  D0 v* = p^2 [ Lambda X Y1 + O(p) ]   on the fast graph,   |O(p)| <= K_r p,

with `X = |A| cos phi`, `Y1 = |A| sin phi`, `Lambda = (15 - 35 nu + w^2)/32`. Then at the saddle

    D0 v* = O(p^3),        |D0 v*| <= K_r p^3,

with the same constant `K_r = K_r(d, V, ...)` as in `(R)`.

The statement is exactly the pointwise value the consumer uses. It is not a weakened form of
`(R)`: `(R)` is kept, and the single extra fact used is `X Y1 = 0` at the alignment. Nothing about
the sign of `Lambda`, the advance, the phase `lam_0`, or the region around `s = X Y1 = 0` is used.

## Consumer, and how the statement covers its instance

Only one consumer is listed.

* **[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)**,
  Section 5 part (iii) (the file lines 262-275), and the program theorem
  `the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing`. The consumer takes the
  slow point "at the saddle of the slow field (5): `phi in pi Z` (so `s = X Y1 = 0`) and `v = 0`",
  and writes "the true slow drift is `D0 v* = O(p^3)` (the row at `s = 0`, which is note 183
  (5))". Its program then passes `-(M p^3) <= d0 + e0 <= M p^3` (and the same at the quarter
  turn) as a `given`, where `d0, d1` are the slow drift at the two phases and `e0, e1` the
  residual. The consumer's named `sorry` `S-ROWS` states `(R)` and records that "the pointwise
  impossibility uses only the saddle value `D0 v* = O(p^3)`".

  **Coverage.** J-SADDLE supplies precisely the bound on the `d` term that the consumer's program
  assumes: choose `M >= K_r` (the consumer's `M` also bounds its `eps`, so take the larger). The
  saddle point, the value `v = 0`, the quarter turn and the "same slow data" comparison are the
  consumer's own and are untouched here. The region statement of the consumer (Section 5 part
  (ii)) needs the full form `(R)`, not J-SADDLE; this file deliberately does not claim it.

## Sources actually read

* [note 183](../notes/183-b-polar-torque.md): **read** the end of Section 3 and all of Section 4
  (file lines 180-245), containing equation (4) and the slow field (5)
  `phi' = v`, `v' = Lambda X Y1`, `Lambda = (15 - 35 nu + w^2)/32 > 0`, and the alignment
  sentence "At either alignment `phi = 0` or `pi` the derivative of `X Y1` in `phi` is `|A|^2`".
  Sections 1 and 2 (the coordinate definitions and rows (2)) were **not** read this session; the
  meaning of `X, Y1, |A|` is taken from the leaves below, not from those sections. Nothing else
  from note 183 is used.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md): **read** the Statement `(K4-rows)`, its `T` formula and
  `T(0, -w Y1/8, X, Y1) = Lambda X Y1`, the identity `D0 v = D0 C/p^2`, and its join list
  `J-S`, `J-row12`, `J-row3` (file lines 51-72 and 88-150). This is the source of `(R)`.
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read** the header, the Sources/joins list, Section 5 parts (ii) and (iii), and the program's
  `S-ROWS` and saddle theorem (program lines 228-255 and 386-395). This is the consumer and the form
  of `(R)` used here.
* [h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md): **read** the verdict and the
  join list `J-integrand`, `J-drift`, `J-rows`, `J_old` (file lines 1-60 and 100-112). Used only to name
  the exact blocker in Section 8; no mathematical premise is taken from it.
* [h24-lambda-assembly-and-saddle](h24-lambda-assembly-and-saddle.md): **read** Sections 2 and 3
  (the fast graph point `u1 = 0, u2 = -w Y1/8` and `T = Lambda X Y1` on the graph, join `J1`).
  Used only to confirm that the saddle lies on the fast graph; the proof does not need `J1`
  because `T` vanishes term by term at `X Y1 = 0, u2 = 0` (Section 3).
* [H-CLOSURE](H-CLOSURE.md) and [H-README](H-README.md): **read** the strict-closure rule and the
  status convention. Used for the verdict only, not as a mathematical premise.

## Joins made by reading

There is **one** input, and it is the consumer's existing one, not a new join.

* **S-ROWS.** `(R)`: `D0 v* = p^2 [Lambda X Y1 + O(p)]` on the fast graph, from
  [r3-k4-cnew-rows](r3-k4-cnew-rows.md), which is `reduced`. This is the same hypothesis the
  consumer lists as its `sorry` `S-ROWS`. The present file proves the saddle consequence of it
  and adds no premise.

Not used as a premise: `J1` (the on-graph identity `T = Lambda X Y1`), the Kepler advance
`J-KEPLER`, the section shift `S-SHIFT`, `Lambda`'s sign, and the region estimate. The fixed point
is established from the explicit `T` formula, not from `J1`.

## A. The proof

### A.0 What is given

`(R)` holds on `B(d, V)`. It is the consumer's statement of the row-4 estimate in the `v*`
variable; its source is the row `D0 C_new = p^4 [T + O(p)]` of r3-k4-cnew-rows, read in `v*`
through `D0 v = D0 C/p^2` (the constant `sigma p` does not change along the flow). This file does
not re-derive that identification; it takes `(R)` in the form the consumer already states. At the
saddle `|v| = 0 <= V`, so `(R)` applies. The constant `K_r = K_r(d, V, ...)` is finite on the
compact data `B(d, V)`; at `v = 0` one may take `V = 1`.

### A.1 The saddle lies on the fast graph

`X = |A| cos phi`, `Y1 = |A| sin phi`. At `phi = k pi`, `sin phi = 0`, so `Y1 = 0`. The fast graph
is `u1 = 0`, `u2 = -w Y1/8`; hence `u2 = 0`. The band has `|A| >= d > 0`, so `phi` is defined and
`X = +-|A| != 0`. Thus the saddle `(k pi, 0, 0, 0)` is exactly the graph point over
`(phi, v) = (k pi, 0)`. The program checks `sin(k pi) = 0`, `cos(k pi) = +-1`, `X Y1 = 0`, and
`u2 = -w Y1/8 = 0` (`the_sine_vanishes_at_the_alignments`,
`the_cross_term_vanishes_at_the_alignment`,
`the_fast_graph_coordinate_vanishes_at_the_alignment`).

### A.2 The slow field has a fixed point there

The slow field (5) is `phi' = v`, `v' = Lambda X Y1`. At the saddle `v = 0` and
`X Y1 = |A|^2 sin phi cos phi = 0`, so both components vanish:

    phi' = 0,        v' = Lambda * 0 = 0,

for every value of `Lambda`. This is the fixed point. `Lambda`'s positivity is not used; the
vanishing of `v'` is the factor `X Y1`, not the coefficient. The program checks
`Lambda * (X Y1) = 0` and `v = 0` (`the_slow_field_has_a_fixed_point_at_the_saddle`).

### A.3 The `p^2` term of the drift is zero

Write the `v*` row `(R)` as a value plus a remainder:

    D0 v* = p^2 [ Lambda X Y1 + r ],        |r| <= K_r p.

At the saddle `X Y1 = 0`, so `Lambda X Y1 = 0` and

    D0 v* = p^2 r.

Equivalently, using the unrestricted coefficient `T(u1, u2, X, Y1)` of the row-4 statement: at
`u1 = 0`, `u2 = 0`, `X Y1 = 0`,

    T = 5 nu X Y1/16 + 15 (1 - 3 nu) X Y1/32 - w X u2/4 = 0,

term by term, for every `nu`, `w`, and `X`. The program checks this product form
(`the_slow_coefficient_vanishes_at_the_saddle`). Either reading gives the same conclusion: the
`p^2` (leading) coefficient of the drift is exactly zero at the saddle.

### A.4 The remainder is `O(p^3)`

From `D0 v* = p^2 r` and `|r| <= K_r p`, with `p >= 0`,

    |D0 v*| <= K_r p^3.

The program checks both sides, `-(K_r p^3) <= D0 v* <= K_r p^3`, from `d = p^2 (T + r)`, `T = 0`,
and `-K_r p <= r <= K_r p` (`the_row_remainder_is_order_p3`). This is a finite algebraic
consequence: multiplying `|r| <= K_r p` by the nonnegative `p^2`.

### A.5 Conclusion

Combining A.2, A.3 and A.4, at every saddle point `(k pi, 0, 0, 0)` of the band,

    D0 v* = O(p^3),        |D0 v*| <= K_r p^3.

No case is dropped. The integer `k` is arbitrary; `|A|` runs over `[d, 1-d]` with `d > 0`, so
`phi` and `X` are defined; `v = 0` is inside `|v| <= V`; the two alignments `phi = 0` (even `k`)
and `phi = pi` (odd `k`) are both covered. The quarter-turn and the advance belong to the
consumer.

## B. What this file does not claim, and why that is not a weakening

* **The region statement `D0 v* = p^2 Lambda s + O(p^3)`.** That needs the `s`-dependence of the
  remainder and is what the consumer's Section 5 (ii) uses. It is not proved here and is not
  needed for the pointwise saddle value.
* **The size row `|D0 v*| <= K_r p^2`.** This is weaker than J-SADDLE at the saddle; the consumer
  says the earlier attempt used it and so needed a condition on `gamma`. J-SADDLE gives the
  sharper `p^3` at the saddle because the `p^2` coefficient vanishes there exactly.
* **`Lambda > 0`, the hyperbolic split, `J1`, `J-KEPLER`, `S-SHIFT`.** None is used. The saddle
  is a fixed point whether or not it is hyperbolic; the drift's leading term vanishes from
  `X Y1 = 0` alone.
* **`D0 v_old`.** The consumer adds the per-circuit term `p^2 J` to `D0 v*`. That term is the
  section shift and is not part of this join.

## C. The exact blocker to strict closure

J-SADDLE is an implication from the consumer's existing row hypothesis `(R)` (its `S-ROWS`).
The file is strict as an implication: no `sorry`, no new read join, no missing case. It is not
strict closure of the cluster because `(R)` is open. The exact blocker is the row-4 remainder
estimate behind `(R)`:

* in [r3-k4-cnew-rows](r3-k4-cnew-rows.md), the joins `J-S` (its sorries `S1, S2, S3, S7a` of
  `r2-g5-source-ledger`), `J-row12` (rows 1 and 2 quoted from note 183), and `J-row3` (the rest
  `E'` of `d(X, Y1)/d theta` having circuit mean `O(p^6)`); the leaf's status is `reduced`;
* equivalently, in [h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md), the sorries
  `J-rows`, `J-integrand`, `J-drift`, `J_old`, which pin the `p^4` coefficient and the `p^5 v`
  term; that leaf's status is `proved-conditional`.

Closing any one of these routes to `D0 C* = p^4 [T + O(p)]` with a uniformly bounded `O(p)`
remainder would make this file strictly closed without any change to its proof. No new chemlean
rule is needed: the proof is ordinary algebra and one substitution, all of which chemlean already
checks; the open part is the analytic remainder estimate, which belongs to those leaves.

## Checks run

```sh
uv run chemlean three_bodies/leaves/h6-shared-join-36-h-j-saddle.chem.py
#   ok (6 theorems; resting 5 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h6-shared-join-36-h-j-saddle.chem.py
#   ok (6 theorems; resting 5 on assumptions); no sorry
uv run ruff check three_bodies/leaves/h6-shared-join-36-h-j-saddle.chem.py
#   All checks passed!
uv run ruff format --check three_bodies/leaves/h6-shared-join-36-h-j-saddle.chem.py
#   1 file already formatted
```

The five "assumptions" are the `given` case hypotheses of the six theorems; each is an explicit
hypothesis of the statement being checked (an alignment, a product vanishing, `T = 0`, a field
component vanishing, or a row remainder bound), not a gap.
