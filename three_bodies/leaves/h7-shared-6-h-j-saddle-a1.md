# h7-shared-6-h-j-saddle-a1: the saddle value `D0 v* = O(p^3)`

Shared join **H-J-SADDLE** (an ODE evaluation at a fixed point). Independent attempt 1 of 3. The
exact statement, as the task gives it:

> At the saddle `phi in pi Z`, `v = 0`, the slow field `phi' = v`, `v' = Lambda X Y1` has a fixed
> point, so `D0 v_* = O(p^3)`.

Consumer: [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
section 5 part (iii), and its program theorem
`the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing`. Source named by the task:
note 183, the slow field (5).

Program: [h7-shared-6-h-j-saddle-a1.chem.py](h7-shared-6-h-j-saddle-a1.chem.py).
`uv run chemlean` on it: `ok (8 theorems; resting 7 on assumptions)`, the seven assumptions being
the explicit `given(...)` hypotheses of seven theorems. `uv run chemlean --sorries` prints no sorry
line (exit 0). `uv run ruff check` and `uv run ruff format --check` on the program: clean.

**Status: proved-conditional; `strict_closed = false`.** The implication from the row to the saddle
value is proved in full below, and every case is covered. There is **no `sorry`, no new read join,
and no open reduction introduced by this file**. The one input is the consumer's existing named
hypothesis `S-ROWS`, the row-4 remainder of [r3-k4-cnew-rows](r3-k4-cnew-rows.md) (status
`reduced`); it is the same hypothesis the consumer lists as a `sorry`. This file proves the saddle
consequence of it and adds no premise. Because that row is open, this is not strict closure of the
cluster; the exact blocker is Section 5.

This attempt was written after reading the previous proof
[h6-shared-join-36-h-j-saddle](h6-shared-join-36-h-j-saddle.md) and this file does not repeat its
error. The previous proof is mathematically sound and reaches the same `proved-conditional` verdict
with the same blocker. The one point this attempt adds is a named, explicit **negative** result
(Section 4): the slow-field limit (5) of note 183, taken by itself, gives only `D0 v* = o(p^2)`, not
`O(p^3)`. So the task's phrase "the slow field (5) so `O(p^3)`" is not a route from (5) alone; the
`O(p)` remainder of `S-ROWS` is exactly what upgrades `o(p^2)` to `O(p^3)`.

## 1. The shared statement, exact

Work on the band `B(d, V)` of [r3-k4-cnew-rows](r3-k4-cnew-rows.md): `0 < p <= p0(d, V)`,
`d <= |A| <= 1 - d`, `|v| <= V`, with `d > 0` and `V` fixed. Let `(phi, v, u1, u2)` be the slow
coordinates of note 183 (1), and define the **saddle**

    phi in pi Z  (phi = k pi, k an integer),     v = 0,     u1 = u2 = 0.

Its fast coordinates are pinned by the fast graph `u1 = 0`, `u2 = -w Y1/8`, because at `phi in pi Z`
one has `Y1 = |A| sin phi = 0` (Section 2.1).

**J-SADDLE.** Assume the consumer's row hypothesis `S-ROWS`, in the two-sided form

    (R)   |D0 v* - p^2 Lambda X Y1| <= M_r p^3     on B(d, V),

with `X = |A| cos phi`, `Y1 = |A| sin phi`, `Lambda = (15 - 35 nu + w^2)/32`, and
`M_r = M_r(d, V)` a finite constant (this is `D0 v* = p^2[Lambda X Y1 + O(p)]` with
`|O(p)| <= M_r p`). Then at the saddle

    D0 v* = O(p^3),        |D0 v*| <= M_r p^3.

The statement is exactly the pointwise value the consumer uses. Nothing is weakened: `(R)` is
kept, and the single extra fact used is `X Y1 = 0` at the alignment. Nothing about the sign of
`Lambda`, the advance, the phase `lam_0`, or a neighbourhood of `s = X Y1 = 0` is used.

## 2. Consumer, and how the statement covers its instance

One consumer is listed.

* **[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)**,
  section 5 part (iii). The consumer takes the slow point of section 4 "at the saddle of the slow
  field (5): `phi in pi Z` (so `s = X Y1 = 0`) and `v = 0`", and writes "the true slow drift is
  `D0 v* = O(p^3)` (the row at `s = 0`, which is note 183 (5))". Its program then assumes
  `-(M p^3) <= d0 + e0 <= M p^3` and the same at the quarter turn, where `d0, d1` are the slow
  drift at the two phases and `e0, e1` the residual.

  **Coverage.** J-SADDLE supplies precisely the bound on the `d` term that the consumer's program
  assumes: choose `M >= M_r`. The saddle point, the value `v = 0`, the quarter turn and the "same
  slow data" comparison are the consumer's own and are untouched here. The consumer's region
  statement (section 5 part (ii)) needs the full `s`-dependence of `(R)`, not J-SADDLE; this file
  deliberately does not claim it.

The same arithmetic at `s = 0` is used by two neighbouring leaves, and their `(R)` is the same
hypothesis. This is a cross-check, not a premise taken from them:

* [h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md), section 5, states
  `Hypothesis (R)` exactly as above and derives props D-E from it; at `s = 0` its `(R)` reads
  `|D0 v*| <= M_r p^3`, the present conclusion.
* [h4-k4-cnew-monotonicity-obstruction](h4-k4-cnew-monotonicity-obstruction.md), section 2, uses
  `(R)` and `(R-structure)`; at `s = 0` it likewise bounds `|D0 v*| <= M_r p^3`.

Both leaves carry `(R)` as a named `sorry` (their `R-rows`), so they corroborate the statement and
its provenance but do not close it either. This file isolates that one `s = 0` consequence.

## 3. Sources actually read

* [note 183](../notes/183-b-polar-torque.md), sections 3 and 4 (file lines 180-245): **read**,
  containing equation (4), the three means, and the slow field (5) `phi' = v`, `v' = Lambda X Y1`,
  `Lambda = (15 - 35 nu + w^2)/32 > 0`, with the graph `u1 = 0`, `u2 = -w Y1/8`. Sections 1 and 2
  were **not** read this session; the meaning of `X, Y1, |A|, w, nu` is taken from the leaves below.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md): **read** the Statement `(K4-rows)`, the `T` formula,
  `T(0, -w Y1/8, X, Y1) = Lambda X Y1`, the identity `D0 v = D0 C/p^2`, and the join list `J-S`,
  `J-row12`, `J-row3` (file lines 51-72 and 88-150). This is the source of `(R)`.
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md) and
  [its program](h4-k4-cnew-physical-per-circuit-impossible.chem.py): **read** the header, the
  Sources/joins list, section 5 parts (ii) and (iii), section 12, and the program's `S-ROWS` and
  `the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing` (program lines 228-255 and
  386-395). This is the consumer and the form of `(R)` used here.
* [h6-shared-join-36-h-j-saddle](h6-shared-join-36-h-j-saddle.md) and
  [its program](h6-shared-join-36-h-j-saddle.chem.py): **read in full**. The previous independent
  proof. It is sound and conditional on the same `S-ROWS`; nothing here depends on it as a premise.
* [h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md): **read** its header and
  section 5 (Hypothesis (R) and props D, E). Used only as a cross-check that `(R)` at `s = 0` is
  the present statement; no premise is taken from it.
* [H-CLOSURE](H-CLOSURE.md) and [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md): **read**, the strict
  closure rule and the promotion convention. Used for the verdict only.
* chemlean `docs/specs/language.md`: **read**, the entries for `@theorem`, `unknown`, `given`,
  `show`, `turn`, before writing the program.

No outside paper is quoted. No float run is used as evidence.

## 4. Why the slow-field limit (5) alone is not enough

This is the point a reader (and the previous proof) must not skip, and it is the reason this join
is not strict.

Note 183 (5) says the slower two rows on the fast equilibrium graph, **divided by `p^2`**, *tend to*
`phi' = v`, `v' = Lambda X Y1`. A limit "tends to" gives, at fixed slow data,

    D0 phi / p^2 = v + o(1),        D0 v* / p^2 = Lambda X Y1 + o(1),        (5-lim)

where `o(1) -> 0` as `p -> 0` with no rate stated. At the saddle `v = 0` and `X Y1 = 0`, so
`(5-lim)` yields only

    D0 v* = p^2 * o(1) = o(p^2),

which is **weaker** than `O(p^3)`: `o(p^2)` allows a size such as `p^{5/2}`, and `p^{5/2}/p^3 = p^{-1/2}
-> infinity`. To get `O(p^3)` one needs the rate `o(1) = O(p)`, i.e. the row

    D0 v* = p^2 [ Lambda X Y1 + O(p) ],

which is exactly `S-ROWS`, and it is not a consequence of `(5-lim)` as written. The slow field being
a fixed point at the saddle kills the leading `p^2` term; the `O(p)` remainder is a separate
analytic estimate (the averaging/normal-form remainder). A proof that stopped at "the field is a fixed
point" and then wrote `O(p^3)` would be repeating a known error.

The program records the safe part exactly: a bound of a higher exponent (`p^4` or `p^5`) implies the
`p^3` bound for `p <= 1` (`a_remainder_of_one_higher_order_does_not_follow`). It cannot manufacture
the missing factor, and it does not.

## 5. Joins made by reading, and the exact blocker

There is **one** input, and it is the consumer's existing one, not a new join.

* **`S-ROWS` / `R-rows`.** `(R)`: `D0 v* = p^2[Lambda X Y1 + O(p)]` on the fast graph, from
  [r3-k4-cnew-rows](r3-k4-cnew-rows.md), status `reduced`. This is the same hypothesis the consumer
  lists as its `sorry` `S-ROWS`. The present file proves the saddle consequence of it and adds no
  premise. It is a join made by reading: no program in this tree derives `(R)` unconditionally.

Not used as a premise: `J1` (the on-graph identity `T = Lambda X Y1`), the Kepler advance
`J-KEPLER`, the section shift `S-SHIFT`, `Lambda`'s sign, and the region estimate. The fixed point
is established from the explicit `T` formula, not from `J1`.

**The exact blocker.** The row-4 remainder estimate behind `(R)` is open:

* in [r3-k4-cnew-rows](r3-k4-cnew-rows.md), the joins `J-S` (its sorries `S1, S2, S3, S7a` of
  `r2-g5-source-ledger`), `J-row12` (rows 1 and 2 quoted from note 183), and `J-row3` (the rest `E'`
  of `d(X, Y1)/d theta` having circuit mean `O(p^6)`); the leaf's status is `reduced`;
* equivalently, in [h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md), the sorries
  `J-rows`, `J-integrand`, `J-drift`, `J_old`, which pin the `p^4` coefficient and the `p^5 v` term;
  that leaf's status is `proved-conditional`.

Closing any one of these routes to `D0 C* = p^4[T + O(p)]` with a uniformly bounded `O(p)`
remainder would make this file strictly closed without any change to its proof. No new chemlean rule
is needed: the proof is ordinary algebra and one substitution, all of which chemlean already checks;
the open part is the analytic remainder estimate, which belongs to those leaves.

## 6. The proof

### 6.1 The saddle lies on the fast graph

`X = |A| cos phi`, `Y1 = |A| sin phi`. At `phi = k pi`, `sin phi = 0` by `sin(x + pi) = -sin x` with
`sin 0 = 0` (every integer `k`), so `Y1 = 0`. The fast graph is `u1 = 0`, `u2 = -w Y1/8`; hence
`u2 = 0`. The band has `|A| >= d > 0`, so `X = +-|A| != 0`. Thus the saddle `(k pi, 0, 0, 0)` is
exactly the graph point over `(phi, v) = (k pi, 0)`. The program checks
`the_sine_vanishes_at_every_integer_alignment`, `the_cross_term_vanishes_at_the_alignment`, and
`the_fast_graph_second_coordinate_vanishes`.

### 6.2 The slow field has a fixed point there

The slow field (5) is `phi' = v`, `v' = Lambda X Y1`. At the saddle `v = 0` and
`X Y1 = |A|^2 sin phi cos phi = 0`, so both components vanish:

    phi' = 0,        v' = Lambda * 0 = 0,

for every value of `Lambda`. This is the fixed point. `Lambda`'s positivity is not used: `v'`
vanishes through the factor `X Y1`, not through the coefficient. The program checks
`the_slow_field_has_a_fixed_point_at_the_saddle`.

### 6.3 The `p^2` term of the drift is zero

Write `(R)` as a value plus a remainder:

    D0 v* = p^2 [ Lambda X Y1 + r ],        |r| <= M_r p.

At the saddle `X Y1 = 0`, so `Lambda X Y1 = 0` and `D0 v* = p^2 r`. Equivalently, in the
unrestricted coefficient `T(u1, u2, X, Y1)` of the row-4 statement, at `u1 = 0`, `u2 = 0`,
`X Y1 = 0`,

    T = 5 nu X Y1/16 + 15 (1 - 3 nu) X Y1/32 - w X u2/4 = 0,

term by term, for every `nu`, `w`, `X`. The program checks this product form
(`the_row_coefficient_vanishes_at_the_saddle`), and it also honours the on-graph identity
`T(0, -w Y1/8, X, Y1) = Lambda X Y1`: both sides vanish at `X Y1 = 0`.

### 6.4 The remainder is `O(p^3)`

From `D0 v* = p^2 r` and `|r| <= M_r p`, with `p >= 0`,

    |D0 v*| <= M_r p^3.

The program checks both sides, `-(M_r p^3) <= D0 v* <= M_r p^3`, in two forms: from the two-sided row
`|D0 v* - p^2 Lambda s| <= M_r p^3` with `s = X Y1 = 0`
(`the_two_sided_row_gives_the_p3_bound`), and from the product form `D0 v* = p^2(T + r)`, `T = 0`,
`|r| <= M_r p` (`the_product_row_gives_the_p3_bound`). This is a finite algebraic consequence:
multiplying `|r| <= M_r p` by the nonnegative `p^2`.

### 6.5 Conclusion

Combining 6.2, 6.3 and 6.4, at every saddle point `(k pi, 0, 0, 0)` of the band,

    D0 v* = O(p^3),        |D0 v*| <= M_r p^3.

No case is dropped. The integer `k` is arbitrary; `|A|` runs over `[d, 1-d]` with `d > 0`, so `phi`
and `X` are defined; `v = 0` is inside `|v| <= V`; the two alignments `phi = 0` (even `k`) and
`phi = pi` (odd `k`) are both covered. The quarter turn and the advance belong to the consumer.

## 7. What this file does not claim, and why that is not a weakening

* **The region statement `D0 v* = p^2 Lambda s + O(p^3)` for `s != 0`.** That needs the
  `s`-dependence of the remainder and is what the consumer's section 5 part (ii) uses. It is not
  proved here and is not needed for the pointwise saddle value.
* **A size row `|D0 v*| <= K_r p^2`.** This is strictly weaker than J-SADDLE at the saddle (it
  holds too, being implied by the `p^3` bound); the consumer says the earlier attempt used it and so
  needed a condition on `gamma`. J-SADDLE gives the sharper `p^3` because the `p^2` coefficient
  vanishes at the saddle exactly.
* **`Lambda > 0`, the hyperbolic split, `J1`, `J-KEPLER`, `S-SHIFT`.** None is used. The saddle is a
  fixed point of the slow field whether or not it is hyperbolic; the drift's leading term vanishes
  from `X Y1 = 0` alone.
* **`D0 v_old`.** The consumer adds the per-circuit term `p^2 J` to `D0 v*`. That term is the
  section shift and is not part of this join.

## 8. Relation to the previous attempt

[h6-shared-join-36-h-j-saddle](h6-shared-join-36-h-j-saddle.md) is sound. It proves the same
implication from the same `S-ROWS` hypothesis and reaches `proved-conditional` with the same
blocker. This independent attempt differs in two ways:

1. **It isolates the negative point (Section 4).** The previous file took `(R)` as the given and
   proved the consequence; it did not state that note 183 (5), the source the task names, gives only
   `o(p^2)` and so cannot on its own yield `O(p^3)`. Naming that gap prevents a reader from
   re-deriving the join from "the field is a fixed point" and overclaiming.
2. **It records the independent cross-check (Section 2).** Two other leaves,
   [h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md) section 5 and
   [h4-k4-cnew-monotonicity-obstruction](h4-k4-cnew-monotonicity-obstruction.md) section 2, state
   the same `(R)` and use its `s = 0` consequence. This confirms the statement is the tree's own and
   not a rephrasing introduced here.

No mathematical error was found in the previous proof, and nothing here repeats one. The closure
boundary is the same and is recorded honestly.

## 9. Checks run

```sh
uv run chemlean three_bodies/leaves/h7-shared-6-h-j-saddle-a1.chem.py
#   ok (8 theorems; resting 7 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h7-shared-6-h-j-saddle-a1.chem.py
#   ok (8 theorems; resting 7 on assumptions); no sorry line
uv run ruff check three_bodies/leaves/h7-shared-6-h-j-saddle-a1.chem.py
#   All checks passed!
uv run ruff format --check three_bodies/leaves/h7-shared-6-h-j-saddle-a1.chem.py
#   1 file already formatted
```

The seven "assumptions" are the `given` case hypotheses of the eight theorems: a vanishing sine, a
product vanishing, a graph-coordinate vanishing, `v = 0` with `X Y1 = 0`, `X Y1 = 0` with
`u2 = 0`, a two-sided row bound with `s = 0`, a product-form row bound, and a higher-exponent bound.
Each is an explicit hypothesis of the implication being checked, not a gap. The full-repo
`chemlean --sorries three_bodies/general_theorem.chem.py` check is unchanged by this file (it does
not import it); it still lists only `what_is_left_is_open` at line 328.

## 10. The precise residual to strict closure

The mathematical implication is complete. The residual is two items, neither introduced by this
file's algebra:

1. **`S-ROWS` / `R-rows` is open.** The row `(R)` is a read join from
   [r3-k4-cnew-rows](r3-k4-cnew-rows.md) (status `reduced`), resting on the ledger `S1, S2, S3,
   S7a` and the quoted rows 1-2, `J-row3`. Under [H-CLOSURE](H-CLOSURE.md) a join made by reading
   and an open reduction bar strict closure. Closing that row, with no change to this proof, makes
   this file strictly closed.
2. **Independent check of this attempt is owed.** This is attempt 1 of 3, not yet a second-agent
   check. The tree's strict rule asks a different agent to check the argument; this file can be
   that check of the previous h6 file, but cannot check itself.

No claim is weakened to fit either item. `(R)` is kept in full; the conclusion is the exact `p^3`
bound the consumer uses; every alignment, every `|A|` in the band, and both signs of `Lambda` are
covered.
