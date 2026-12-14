# h7-shared-6-h-j-saddle-a3: the saddle value `D0 v* = O(p^3)`, an independent derivation and its exact premise

Shared join **H-J-SADDLE**. Exact statement, as the task gives it and as the consumer uses it:

> At the saddle `phi in pi Z`, `v = 0`, the slow field `phi' = v`, `v' = Lambda X Y1` has a fixed
> point, so the per-circuit drift of the slow variable is `D0 v* = O(p^3)`.

This is the third (a3) independent attempt. It is self-contained: no mathematical step is taken
from another leaf, and the two programs beside the earlier leaves are not imported. Program:
[h7-shared-6-h-j-saddle-a3.chem.py](h7-shared-6-h-j-saddle-a3.chem.py). `uv run chemlean` on it:
`ok (11 theorems; resting 10 on assumptions)`. `--sorries` lists nothing. `uv run ruff check` and
`uv run ruff format --check`: both clean.

**Status: proved-conditional; `strict_closed = false`.** The exact algebraic core is proved in
full: the saddle lies on the fast graph, the slow field vanishes there, and the `p^2` coefficient
of the drift is exactly zero. The implication from the consumer's own row hypothesis `S-ROWS`
(equivalently `S_avg`) to `D0 v* = O(p^3)` is proved in full. What a3 adds is the separation of
what is exact from what is quantitative, together with an exact, machine-checked witness that the
fixed-point property **alone** does not imply `O(p^3)`: a continuous scaled coefficient with a zero
at `p = 0` can give `o(p^2)` without `O(p^3)` (Section A.5). The one quantitative input is
therefore not removable by exact algebra, and [CORE-H-k4-cnew](CORE-H-k4-cnew.md) section 10 names
it the single irreducible open estimate `S_avg` ("no exact algebra, torque identity or multipole
mean can replace it"). No `sorry`, no new read join, and no open reduction is introduced by this
file; the one premise is the consumer's existing `S-ROWS`, and it is open, so the join is not
strictly closed.

The two sibling attempts [a1](h7-shared-6-h-j-saddle-a1.md) and
[a2](h7-shared-6-h-j-saddle-a2.md) reach the same `proved-conditional` verdict on the same
`S-ROWS`. a3 is written independently of both; Section D records the one substantive difference, a
correction of the form of the negative witness, not of the positive implication.

## The exact statement, in two readings

Work on the band `B(d, V)` of [r3-k4-cnew-rows](r3-k4-cnew-rows.md): `0 < p <= p0(d, V)`,
`d <= |A| <= 1 - d`, `|v*| <= V`, with `d > 0`, `V > 0` fixed. Let `(phi, v, u1, u2)` be the slow
coordinates of note 183 (1). The **saddle** is

    phi in pi Z  (phi = k pi, k an integer),   v = 0,   u1 = 0,   u2 = 0.

Its fast coordinates are fixed by the fast graph `u1 = 0`, `u2 = -w Y1/8`, because at `phi in pi Z`
one has `Y1 = |A| sin phi = 0` (A.1).

**(S-EXACT).** At the saddle the slow field vanishes:
`phi' = v = 0` and `v' = Lambda X Y1 = 0`, for every `Lambda`. This is exact algebra.

**(S-ROW).** Assume the consumer's row hypothesis `S-ROWS`:

    (R)   D0 v* = p^2 [ Lambda X Y1 + O(p) ]  on the fast graph,   |O(p)| <= K_r p,

with `X = |A| cos phi`, `Y1 = |A| sin phi`, `Lambda = (15 - 35 nu + w^2)/32`. Then at the saddle

    D0 v* = O(p^3),       |D0 v*| <= K_r p^3,

with the same `K_r = K_r(d, V, ...)` as in `(R)`.

The two readings matter. `(S-EXACT)` does not by itself give `(S-ROW)`'s conclusion: it says the
leading value is zero, not that the remainder is `O(p^3)`. Section A.5 proves that gap with an
exact counterexample, and Section C says which open estimate supplies it. The consumer uses exactly
`(S-ROW)` with `K_r = M`; it does not use `(S-EXACT)` alone.

## Consumer, and how the statement covers its instance

Only one consumer is listed.

* **[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)**,
  section 5 part (iii) (file lines 264 to 277) and the program theorem
  `the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing` (program lines 229 to
  255). The consumer takes the slow point "at the saddle of the slow field (5): `phi in pi Z` (so
  `s = X Y1 = 0`) and `v = 0`", writes "the true slow drift is `D0 v* = O(p^3)` (the row at
  `s = 0`, which is note 183 (5))", and its program passes `-(M p^3) <= d0 + e0 <= M p^3` (and
  the same at the quarter turn) as a `given`. Its named `sorry` `S-ROWS` (program lines 386 to
  395) states `(R)` and records that "the pointwise impossibility uses only the saddle value
  `D0 v* = O(p^3)`".

  **Coverage.** `(S-ROW)` supplies precisely the bound the consumer's program assumes: choose
  `M >= K_r` (the consumer's `M` also bounds its `eps`, so take the larger). The saddle point,
  `v = 0`, the quarter turn, and the "same slow data" comparison are the consumer's own and are
  untouched here. The region statement of the consumer (section 5 part (ii)) needs the full form
  of `(R)`, not the saddle value; this file deliberately does not claim it.

  **One correction of record, not an edit.** The consumer's joins list at program lines 65 to 67
  still says "Only the upper bound `|D0 v*| <= K_r p^2` and (for the region) the form
  `D0 v* = p^2 Lambda s + O(p^3)` are used." That is stale with respect to its own section 5:
  the pointwise both-signs separation needs the `p^3` value, as its own text says ("This is
  sharper than the first attempt, which used the size row `|D0 v*| <= K_r p^2` and so needed a
  condition on `gamma`"). The `given` the program actually carries is `M p^3`, so the theorem
  proved here is the one consumed. No consumer file is edited by this leaf.

## Sources actually read

* [note 183](../notes/183-b-polar-torque.md): **read** the end of section 3 and all of section 4
  (file lines 150 to 245), containing (4) and the slow field (5) `phi' = v`, `v' = Lambda X Y1`,
  `Lambda = (15 - 35 nu + w^2)/32 > 0`, and "At either alignment `phi = 0` or `pi` the derivative
  of `X Y1` in `phi` is `|A|^2`". Sections 1 and 2 (the coordinate definitions and rows (2)) were
  **not** read this session; the meaning of `X, Y1, |A|` is taken from the leaves below, not from
  those sections. Nothing else from note 183 is used.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md): **read** the statement `(K4-rows)`, its `T` formula and
  `T(0, -w Y1/8, X, Y1) = Lambda X Y1`, the identity `D0 v = D0 C/p^2`, the verdict, section 2,
  and the joins `J-S`, `J-row12`, `J-row3` (file lines 1 to 160). This is the source of `(R)`.
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read** the header, the Sources/joins list, section 5 parts (ii) and (iii), and the program's
  `S-ROWS` and saddle theorem (program lines 220 to 290 and 380 to 415). This is the consumer and
  the form of `(R)` used here.
* [h6-shared-join-36-h-j-saddle](h6-shared-join-36-h-j-saddle.md) and its
  [program](h6-shared-join-36-h-j-saddle.chem.py): **read in full**. This is the previous attempt.
  Its implication is correct and its status line concedes it is not strict. a3 re-derives the same
  implication and adds Section A.5, which makes explicit that `(S-EXACT)` alone is not enough.
* [h7-shared-6-h-j-saddle-a1](h7-shared-6-h-j-saddle-a1.md) and
  [a2](h7-shared-6-h-j-saddle-a2.md), with their programs: **read** the status lines, the shared
  statements, the negative-result sections (a1 section 4, a2 section "Adversarial counterexample
  search" and C1), and the theorem lists. Used only for the comparison in Section D; no premise is
  taken from them.
* [CORE-H-k4-cnew](CORE-H-k4-cnew.md) sections 8 to 10 and [H-CLOSURE](H-CLOSURE.md) sections 1,
  3 and 6: **read**. Used for the status of `S_avg`, the strict-closure rule, and the exact
  blocker named in Section C. No mathematical premise is taken from them.
* [h24-lambda-assembly-and-saddle](h24-lambda-assembly-and-saddle.md) sections 2 and 3: **read**
  the fast graph point `u1 = 0`, `u2 = -w Y1/8` and `T = Lambda X Y1` on the graph (join `J1`).
  Used only to confirm that the saddle lies on the fast graph; the proof does not need `J1`
  because `T` vanishes term by term at `X Y1 = 0`, `u2 = 0` (A.3).

## Joins made by reading

There is **one** input, and it is the consumer's existing one, not a new join.

* **S-ROWS.** `(R)`: `D0 v* = p^2 [Lambda X Y1 + O(p)]` on the fast graph, from
  [r3-k4-cnew-rows](r3-k4-cnew-rows.md), which is `reduced`. This is the same hypothesis the
  consumer lists as its `sorry` `S-ROWS`. The present file proves the saddle consequence of it and
  adds no premise. In the core's language it is `S_avg`, the first-order averaging bridge; Section
  C records its status.

Not used as a premise: `J1` (the on-graph identity `T = Lambda X Y1`), the Kepler advance
`J-KEPLER`, the section shift `S-SHIFT`, `Lambda`'s sign, the fast eigenvalues, and the region
estimate. The fixed point is established from the explicit `T` formula, not from `J1`.

## A. The derivation

### A.0 What is given

`(R)` holds on `B(d, V)`, with the `O(p)` bounded by `K_r(d, V) p`. It is the consumer's
statement of the row-4 estimate in the `v*` variable; its source is the row
`D0 C_new = p^4 [T + O(p)]` of r3-k4-cnew-rows, read in `v*` through `D0 v = D0 C/p^2` (the
constant `sigma p` does not change along the flow). This file does not re-derive that
identification; it takes `(R)` in the form the consumer already states. At the saddle `|v| = 0`,
so `(R)` applies with any `V > 0`. The constant `K_r(d, V)` is finite on the compact data
`B(d, V)`; at `v = 0` one may take `V = 1`.

### A.1 The saddle lies on the fast graph

`X = |A| cos phi`, `Y1 = |A| sin phi`. At `phi = k pi`, `sin phi = 0`, so `Y1 = 0`. The fast graph
is `u1 = 0`, `u2 = -w Y1/8`; hence `u2 = 0`. The band has `|A| >= d > 0`, so `phi` is defined and
`X = +-|A| != 0` (`X^2 = |A|^2 > 0`). Thus the saddle `(k pi, 0, 0, 0)` is exactly the graph point
over `(phi, v) = (k pi, 0)`. The program checks `sin(k pi) = 0`, `cos(k pi) = +-1`,
`X^2 = |A|^2 > 0`, `X Y1 = 0`, and `u2 = -w Y1/8 = 0`
(`the_sine_vanishes_at_the_alignments`, `the_cross_term_vanishes_at_the_alignment`,
`the_saddle_has_a_nonzero_X`, `the_fast_graph_coordinate_vanishes_at_the_alignment`).

### A.2 The slow field has a fixed point there

The slow field (5) is `phi' = v`, `v' = Lambda X Y1`. At the saddle `v = 0` and
`X Y1 = |A|^2 sin phi cos phi = 0`, so both components vanish:

    phi' = 0,        v' = Lambda * 0 = 0,

for every value of `Lambda`. This is `(S-EXACT)`. `Lambda`'s positivity is not used; the vanishing
of `v'` is the factor `X Y1`, not the coefficient. The program checks `Lambda * (X Y1) = 0` and
`v = 0` (`the_slow_field_has_a_fixed_point_at_the_saddle`).

### A.3 The `p^2` term of the drift is zero

Write `(R)` as a value plus a remainder:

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
consequence: multiplying `|r| <= K_r p` by the nonnegative `p^2`. The bound is attained by the
worst remainder `r = K_r p`, which gives `D0 v* = K_r p^3` exactly
(`the_order_p3_constant_is_attained_by_the_worst_remainder`), so `O(p^3)` is the right order to
claim from a bracket remainder that is `O(p)`.

The same step written as a statement about the scaled coefficient `g(p) := D0 v*/p^2`: `(R)` says
`g = Lambda X Y1 + O(p)`, and at the saddle the constant term is zero, so `g = O(p)` and
`D0 v* = O(p^3)`. If `g` is `C^1` in `p` with `g(0) = 0`, the mean value theorem gives
`|g(p)| <= C p` with `C = sup |g'|` on `[0, p0]`. The program checks the abstract implication
`d = p^2 g`, `|g| <= C p` implies `|d| <= C p^3`
(`a_lipschitz_scaled_coefficient_gives_order_p3`). This is the precise place where "smoothness in
`p`" enters, and it is the same modulus as the row's `O(p)`, not a weaker or a stronger fact.

### A.5 The fixed-point property alone is not enough

The phrase "has a fixed point, so `D0 v* = O(p^3)`" is true only when the quantitative remainder is
carried. `(S-EXACT)` alone gives the limit `D0 v*/p^2 -> Lambda X Y1 = 0` at the saddle, i.e.
`D0 v* = o(p^2)`, which does **not** imply `O(p^3)`. An exact counterexample:

    p = q^2,   g(p) = sqrt(p) = q,   D0 v* = p^2 g(p) = q^5,   p^3 = q^6.

`g` is continuous on `[0, 1]` with `g(0) = 0`, so the formal fixed point at `p = 0` is respected.
For every `K > 0` choose `q` with `0 < q < 1/K`; then

    q^5 > K q^6,   i.e.   D0 v* > K p^3,

so no constant makes it `O(p^3)`. In ratio form `D0 v*/p^3 = 1/q`, which exceeds any fixed `R`
once `q < 1/R`: the ratio is unbounded as `p -> 0`. The program checks the scalar inequalities
(`the_fixed_point_alone_does_not_force_order_p3`,
`the_counterexample_gap_grows_without_bound`). The missing input is exactly the `O(p)` modulus on
`g`, i.e. the row's remainder; `(S-EXACT)` supplies only `g -> 0`, not `g = O(p)`. A `C^1` (or
Lipschitz-at-`0`) modulus would supply it (A.4), and that modulus is what `(R)` states. This is why
a3 does not claim the join is strict on the strength of the fixed point alone.

### A.6 Conclusion

Combining A.2, A.3, and A.4, at every saddle point `(k pi, 0, 0, 0)` of the band,

    D0 v* = O(p^3),        |D0 v*| <= K_r p^3.

No case is dropped. The integer `k` is arbitrary; `|A|` runs over `[d, 1 - d]` with `d > 0`, so
`phi` and `X` are defined; `v = 0` is inside `|v| <= V`; the two alignments `phi = 0` (even `k`)
and `phi = pi` (odd `k`) are both covered. The quarter turn and the advance belong to the
consumer. The constant is uniform on the compact band and at the saddle depends only on `d`
through `K_r(d, 1)`.

## B. What this file does not claim, and why that is not a weakening

* **The region statement `D0 v* = p^2 Lambda s + O(p^3)`.** That needs the `s`-dependence of the
  remainder and is what the consumer's section 5 (ii) uses. It is not proved here and is not
  needed for the pointwise saddle value.
* **The size row `|D0 v*| <= K_r p^2`.** This is weaker than `(S-ROW)` at the saddle; the
  consumer says the earlier attempt used it and so needed a condition on `gamma`. The saddle value
  `p^3` is sharper because the `p^2` coefficient vanishes exactly.
* **`Lambda > 0`, the hyperbolic split, `J1`, `J-KEPLER`, `S-SHIFT`.** None is used. The saddle
  is a fixed point whether or not it is hyperbolic; the drift's leading term vanishes from
  `X Y1 = 0` alone.
* **An exact zero.** The drift is not claimed to vanish: the row's `O(p)` remainder is generically
  nonzero, so `O(p^3)` is the sharp order (A.4).
* **Uniformity in `d`.** `K_r` depends on `d`; the shrinking-band limit `d = p^s` is not addressed.

## C. The exact blocker to strict closure

`(S-ROW)` is the consumer's `S-ROWS`, and the core records it as irreducible:

* [r3-k4-cnew-rows](r3-k4-cnew-rows.md) is `reduced`; its join `J-S`, `D0 C_new = p^4 [T + O(p)]`,
  rests on the ledger `S1, S2, S3, S7a` and on quoted rows. That is `(R)`'s source.
* [CORE-H-k4-cnew](CORE-H-k4-cnew.md) section 10: "This is the single irreducible open estimate:
  rows 3 and 4, S7a, S2 and S3's flow remainders all reduce to it, and the `C*` row is
  **equivalent** to it, so no exact algebra, torque identity or multipole mean can replace it."
  Section 8 item 3 and [H-CLOSURE](H-CLOSURE.md) section 6 item 3 list `S_avg` as an open
  obligation; H-CLOSURE lists it among "Read joins that no program checks".

So the cluster cannot be closed by this file, and Section A.5 shows that no purely exact argument
can close it: the `O(p)` modulus is a quantitative statement about the true flow's per-circuit
map, not a coincidence of the leading field. Proving `S_avg` (the first-order averaging bridge,
`D0 H = -p^4 [T/rho + O(p)]`) would make this file strictly closed without any change to its
proof. That estimate belongs to the normal-form leaf, not here. No new chemlean rule is needed for
the algebra proved here; only the analytic bridge is open.

## D. Relation to the sibling attempts a1 and a2

All three attempts prove the same implication from the same `S-ROWS`, reach `proved-conditional`,
and name the same blocker. They are not copies of one another; the positive derivations differ in
arrangement (a1 uses two row forms, a2 the assembled on-graph identity, a3 the unrestricted `T`
plus the scaled-coefficient form). The substantive differences of a3 are three.

1. **The negative witness is exact.** a1 states in prose that the limit (5) gives only `o(p^2)`
   and that `p^{5/2}` would fail `O(p^3)`; a3's program proves that failure as exact rational
   arithmetic (`q^5 > K q^6` for `q < 1/K`, ratio `1/q` unbounded).
2. **The counterexample keeps the limit field (5).** a2's C1 proposes `d = p^2 (Lambda s + c)`
   with `c = 1` and `s = 0`. That does drop the row, but it also changes the `p^2` coefficient: on
   the graph the scaled coefficient is `c != 0`, so the field being tested no longer has a fixed
   point at `s = 0`. It shows that a different leading field can give a `p^2` drift, not that
   (5)'s fixed point permits one. a3's witness `g(p) = sqrt(p)` keeps `g -> 0`, so the limiting
   field is exactly (5) and the saddle is its fixed point; the failure is purely the missing
   modulus `g = O(p)`. Both attempts draw the right conclusion — the fixed point alone is
   insufficient — and a3's witness is the one that respects (5) exactly.
3. **The missing input is characterized.** a3 proves the abstract Lipschitz/mean-value form
   (`a_lipschitz_scaled_coefficient_gives_order_p3`) and that the constant in the `p^3` bound is
   attained (`the_order_p3_constant_is_attained_by_the_worst_remainder`). This names exactly which
   property of the scaled coefficient upgrades `o(p^2)` to `O(p^3)`: a `C^1` (or
   Lipschitz-at-`0`) modulus, which is the row's `O(p)` remainder.

One coverage detail a3 records and the siblings do not: the consumer's joins list (program lines
65 to 67) still says only the `|D0 v*| <= K_r p^2` bound is used, while its section 5 and its
`given` use the `p^3` value. The `p^3` value proved here is the one the consumer's program
actually assumes.

## Checks run

```sh
uv run chemlean three_bodies/leaves/h7-shared-6-h-j-saddle-a3.chem.py
#   ok (11 theorems; resting 10 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h7-shared-6-h-j-saddle-a3.chem.py
#   ok (11 theorems; resting 10 on assumptions); no sorry listed
uv run ruff check three_bodies/leaves/h7-shared-6-h-j-saddle-a3.chem.py
#   All checks passed!
uv run ruff format --check three_bodies/leaves/h7-shared-6-h-j-saddle-a3.chem.py
#   1 file already formatted
```

The ten "assumptions" are the `given` case hypotheses of the eleven theorems (an alignment, a
product vanishing, a nonzero `X`, graph coordinates, `T = 0`, a field component vanishing, row
remainders, a Lipschitz modulus, and the two counterexample hypotheses), not gaps. The general
theorem's `--sorries` was not run: this leaf edits no file that program imports.
