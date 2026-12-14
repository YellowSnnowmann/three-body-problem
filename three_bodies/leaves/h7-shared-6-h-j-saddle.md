# h7-shared-6-h-j-saddle: the saddle value `D0 v* = O(p^3)`, synthesized

Shared join **H-J-SADDLE**, an ODE evaluation at a fixed point. This file synthesizes the three
independent attempts [a1](h7-shared-6-h-j-saddle-a1.md), [a2](h7-shared-6-h-j-saddle-a2.md),
[a3](h7-shared-6-h-j-saddle-a3.md) and the earlier proof
[h6-shared-join-36-h-j-saddle](h6-shared-join-36-h-j-saddle.md). The exact statement, as the task
gives it and as the consumer uses it:

> At the saddle `phi in pi Z`, `v = 0`, the slow field `phi' = v`, `v' = Lambda X Y1` has a fixed
> point, so the per-circuit drift of the slow variable is `D0 v_* = O(p^3)`.

Program: [h7-shared-6-h-j-saddle.chem.py](h7-shared-6-h-j-saddle.chem.py). `uv run chemlean` on it:
`ok (13 theorems; resting 11 on assumptions)`. Two theorems (the sine spot checks and the assembled
polynomial identity) rest on no assumption at all; the eleven "assumptions" are the `with given(...)`
antecedents of implication-shaped theorems, not gaps. `--sorries` lists nothing. `uv run ruff check`
and `uv run ruff format --check` on the program: clean.

**Status: proved-conditional; `strict_closed = false`.** The implication from the consumer's own
row hypothesis `S-ROWS` (equivalently `S_avg`) to the saddle value is proved in full below. The
exact algebraic core is proved: the saddle lies on the fast graph, the slow field vanishes there,
and the `p^2` coefficient of the drift is exactly zero. There is **no `sorry`, no new read join and
no open reduction introduced by this file**; the single premise is the consumer's existing
`S-ROWS`, and it is open, so the cluster is not strictly closed. The exact blocker is Section 8.
Section 6 proves exactly why this gap cannot be closed by algebra: the fixed-point property alone
gives only `o(p^2)`, not `O(p^3)`.

**Joins that no program checks** (the header this file is required to carry): `S-ROWS` / `S_avg`,
`D0 v* = p^2 [Lambda X Y1 + O(p)]` on the fast graph, from
[r3-k4-cnew-rows](r3-k4-cnew-rows.md) (status `reduced`). This is the consumer's own named sorry
and is the sole input; no other read join is used. See Section 8.

## 1. The exact statement, in two readings

Work on the band `B(d, V)` of [r3-k4-cnew-rows](r3-k4-cnew-rows.md): `0 < p <= p0(d, V)`,
`d <= |A| <= 1 - d`, `|v*| <= V`, with `d > 0`, `V > 0` fixed. Let `(phi, v, u1, u2)` be the slow
coordinates of note 183 (1), `X = |A| cos phi`, `Y1 = |A| sin phi`, `s := X Y1`, and
`Lambda = (15 - 35 nu + w^2)/32`. The **saddle** is

    (SS)   phi in pi Z  (phi = k pi, k an integer),   v = 0,   u1 = 0,   u2 = 0.

Its fast coordinates are fixed by the fast graph `u1 = 0`, `u2 = -w Y1/8`, because at `phi in pi Z`
one has `Y1 = |A| sin phi = 0` (Section 5.1).

**(S-EXACT).** At the saddle the slow field vanishes: `phi' = v = 0` and
`v' = Lambda X Y1 = 0`, for every `Lambda`. This is exact algebra, machine-checked.

**(S-ROW).** Assume the consumer's row hypothesis `S-ROWS`:

    (R)   D0 v* = p^2 [ Lambda X Y1 + O(p) ]  on the fast graph,   |O(p)| <= K_r p,

with `K_r = K_r(d, V, ...)` finite on `B(d, V)`. Then at every saddle point of the band,

    D0 v* = O(p^3),        |D0 v*| <= K_r p^3,

with the same constant `K_r` as in `(R)`.

The two readings matter, and the whole honesty of this file rests on keeping them apart.
`(S-EXACT)` is not enough for the conclusion; `(S-ROW)` is the consumer's actual premise and is the
statement proved here. Nothing is weakened: `(R)` is kept in full, and the only extra fact used is
the exact vanishing of `s = X Y1` at the alignment. Nothing about the sign or size of `Lambda`, the
Kepler advance, the phase `lam_0`, or a neighbourhood of `s = 0` is used.

## 2. Consumer, and how the statement covers its instance

Only one consumer is listed.

* **[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)**,
  section 5 part (iii) (file lines 262-277) and the program theorem
  `the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing` (program lines 229-255).
  The consumer takes the slow point "at the saddle of the slow field (5): `phi in pi Z` (so
  `s = X Y1 = 0`) and `v = 0`", writes "the true slow drift is `D0 v_* = O(p^3)` (the row at
  `s = 0`, which is note 183 (5))", and passes `-(M p^3) <= d0 + e0 <= M p^3` (and the same at the
  quarter turn) as a `given`, where `d0, e0` are the slow drift and the residual. Its named `sorry`
  `S-ROWS` records that "the pointwise impossibility uses only the saddle value `D0 v_* = O(p^3)`".

  **Coverage.** `(S-ROW)` supplies precisely the bound the consumer's program assumes: choose
  `M >= K_r` (the consumer's `M` also bounds its `eps`, so take the larger). The saddle point,
  `v = 0`, the quarter turn and the "same slow data" comparison are the consumer's own and are
  untouched here. The region statement of the consumer (section 5 part (ii)) needs the full form
  `(R)`, not the saddle value; this file deliberately does not claim it.

  **One correction of record, not an edit.** The consumer's joins list at program lines 65-67
  still says "Only the upper bound `|D0 v*| <= K_r p^2` and (for the region) the form
  `D0 v* = p^2 Lambda s + O(p^3)` are used." That is stale with respect to its own section 5: the
  pointwise both-signs separation uses the `p^3` value, and the `given` the program actually
  carries is `M p^3`. The theorem proved here is the one consumed. No consumer file is edited.

## 3. Sources actually read

* [note 183](../notes/183-b-polar-torque.md): **read** the end of section 3 and all of section 4
  (file lines 150-245), containing equation (4), the three means, and the slow field (5)
  `phi' = v`, `v' = Lambda X Y1`, `Lambda = (15 - 35 nu + w^2)/32 > 0`, with the graph `u1 = 0`,
  `u2 = -w Y1/8`. Sections 1 and 2 were **not** read this session; the meaning of `X, Y1, |A|` is
  taken from the leaves below. Nothing else from note 183 is used.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md): **read** the statement `(K4-rows)`, the `T` formula,
  `T(0, -w Y1/8, X, Y1) = Lambda X Y1`, the identity `D0 v = D0 C/p^2`, the domain `B(d, V)`, the
  verdict, and the joins `J-S`, `J-row12`, `J-row3`, `J-kappa`. This is the source of `(R)`.
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md) and
  [its program](h4-k4-cnew-physical-per-circuit-impossible.chem.py): **read** the header, the
  Sources/joins list, section 5 parts (ii) and (iii), and the program's `S-ROWS` and saddle
  theorem. This is the consumer and the form of `(R)` used here.
* [h6-shared-join-36-h-j-saddle](h6-shared-join-36-h-j-saddle.md) and its program: **read in
  full**. The earlier proof. It is sound and reaches the same `proved-conditional` verdict on the
  same `S-ROWS`; nothing here depends on it as a premise.
* [h7-shared-6-h-j-saddle-a1](h7-shared-6-h-j-saddle-a1.md),
  [a2](h7-shared-6-h-j-saddle-a2.md), [a3](h7-shared-6-h-j-saddle-a3.md), with their programs:
  **read in full**. Their positive derivations are independent; this synthesis takes the strongest
  exact core from each and corrects the one weak negative witness, as recorded in Section 9.
* [CORE-H-k4-cnew](CORE-H-k4-cnew.md) sections 8-10, [H-CLOSURE](H-CLOSURE.md) sections 1, 3 and 6,
  and [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md): **read**, for the status of `S_avg` and the
  strict-closure rule. Used for the verdict only, not as a mathematical premise.
* [h4-k4-cnew-covariance-and-sign](h4-k4-cnew-covariance-and-sign.md) section 5: **read**, as a
  cross-check that its `Hypothesis (R)` at `s = 0` is the present conclusion. No premise is taken.
* chemlean `docs/specs/language.md`: **read**, the entries for `@theorem`, `unknown`, `given`,
  `show`, `turn`, before writing the program.

No outside paper is quoted. No float run is used as evidence.

## 4. What is joined by reading

There is **one** input, and it is the consumer's existing one, not a new join.

* **`S-ROWS` / `S_avg`.** `(R)`: `D0 v* = p^2 [Lambda X Y1 + O(p)]` on the fast graph, from
  [r3-k4-cnew-rows](r3-k4-cnew-rows.md), status `reduced`. This is the same hypothesis the consumer
  lists as its `sorry` `S-ROWS`. The present file proves the saddle consequence of it and adds no
  premise. `D0` is the per-circuit increment of the true flow; `(R)` says this increment equals
  `p^2` times the slow field to one order beyond leading.

Not used as a premise: `J1` (the on-graph identity `T = Lambda X Y1`, which this file re-checks as
exact algebra rather than assumes), the Kepler advance `J-KEPLER`, the section shift `S-SHIFT`, the
normal form `J-NFLAM`, `Lambda`'s sign, the fast eigenvalues, and the region estimate. The fixed
point is established from the explicit `v' = Lambda X Y1`, not from any external dynamical input.

## 5. The proof

### 5.1 The saddle lies on the fast graph

`X = |A| cos phi`, `Y1 = |A| sin phi`. At `phi = k pi`, `sin phi = 0` for every integer `k`
(`sin(x + pi) = -sin x` with `sin 0 = 0`), so `Y1 = 0`. The fast graph is `u1 = 0`,
`u2 = -w Y1/8`; hence `u2 = 0`. The band has `|A| >= d > 0`, so `phi` is defined and
`X = +-|A| != 0` (`X^2 = |A|^2 > 0`). Thus the saddle `(k pi, 0, 0, 0)` is exactly the graph point
over `(phi, v) = (k pi, 0)`. The program checks `sin(k pi) = 0`, `cos(k pi) = +-1`,
`X^2 = |A|^2 > 0`, `X Y1 = 0`, and `u2 = -w Y1/8 = 0`
(`the_sine_vanishes_at_the_alignments`, `the_cross_term_vanishes_at_the_alignment`,
`the_saddle_has_a_nonzero_X`, `the_fast_graph_coordinate_vanishes_at_the_alignment`).

### 5.2 The slow field has a fixed point there

The slow field (5) is `phi' = v`, `v' = Lambda X Y1`. At the saddle `v = 0` and
`X Y1 = |A|^2 sin phi cos phi = 0`, so both components vanish:

    phi' = 0,        v' = Lambda * 0 = 0,

for every value of `Lambda`. This is `(S-EXACT)`. `Lambda`'s positivity is not used; the vanishing
of `v'` is the factor `X Y1`, not the coefficient. The program checks `Lambda * (X Y1) = 0` and
`v = 0` (`the_slow_field_has_a_fixed_point_at_the_saddle`).

### 5.3 The `p^2` term of the drift is zero

Write `(R)` as a value plus a remainder:

    D0 v* = p^2 [ Lambda X Y1 + r ],        |r| <= K_r p.

At the saddle `X Y1 = 0`, so `Lambda X Y1 = 0` and `D0 v* = p^2 r`.

There are two equivalent readings, both checked. Term by term, the unrestricted coefficient
`T(u1, u2, X, Y1)` of the row-4 statement at `u1 = 0`, `u2 = 0`, `X Y1 = 0` is

    T = 5 nu X Y1/16 + 15 (1 - 3 nu) X Y1/32 - w X u2/4 = 0

for every `nu, w, X` (`the_slow_coefficient_vanishes_at_the_saddle`). Assembled on the graph, with
`z = -w Y1/8`,

    T(0, z, X, Y1) = X Y1 [ 5 nu/16 + 15(1 - 3 nu)/32 + w^2/32 ] = Lambda X Y1,

one polynomial identity in `nu, w, X, Y1` (`the_graph_coefficient_is_the_slow_field`). Either
reading gives the same conclusion: the `p^2` (leading) coefficient of the drift is exactly zero at
the saddle.

### 5.4 The remainder is `O(p^3)`

From `D0 v* = p^2 r` and `|r| <= K_r p`, with `p >= 0`,

    |D0 v*| <= K_r p^3.

The program checks both sides, `-(K_r p^3) <= D0 v* <= K_r p^3`, from `d = p^2 (T + r)`, `T = 0`
and `-K_r p <= r <= K_r p` (`the_row_remainder_is_order_p3`), and the same step read directly in
the row's two-sided form `|d - p^2 * 0| <= M p^3` (`the_two_sided_row_gives_the_p3_bound`). This is
a finite algebraic consequence: multiplying `|r| <= K_r p` by the nonnegative `p^2`. The bound is
attained by the worst remainder `r = K_r p`, which gives `D0 v* = K_r p^3` exactly
(`the_order_p3_constant_is_attained_by_the_worst_remainder`), so `O(p^3)` is the right order to
claim from a bracket remainder that is `O(p)`.

Written as a statement about the scaled coefficient `g(p) := D0 v*/p^2`: `(R)` says
`g = Lambda X Y1 + O(p)`, and at the saddle the constant term is zero, so `g = O(p)` and
`D0 v* = O(p^3)`. If `g` is `C^1` in `p` with `g(0) = 0`, the mean value theorem gives
`|g(p)| <= C p` with `C = sup |g'|` on `[0, p0]`. The program checks the abstract implication
`d = p^2 g`, `|g| <= C p` implies `|d| <= C p^3`
(`a_lipschitz_scaled_coefficient_gives_order_p3`). This is the precise place where smoothness in
`p` enters; it is the same modulus as the row's `O(p)` remainder, not a weaker or a stronger fact.

### 5.5 Conclusion

Combining 5.2, 5.3 and 5.4, at every saddle point `(k pi, 0, 0, 0)` of the band,

    D0 v* = O(p^3),        |D0 v*| <= K_r p^3.

No case is dropped. The integer `k` is arbitrary; `|A|` runs over `[d, 1 - d]` with `d > 0`, so
`phi` and `X` are defined; `v = 0` is inside `|v*| <= V`; the two alignments `phi = 0` (even `k`)
and `phi = pi` (odd `k`) are both covered; and `Lambda` may have either sign. The quarter turn and
the advance belong to the consumer.

## 6. Why the fixed point alone is not enough

This is the point that separates a sound proof from a known error, and it is why the join is not
strict on the strength of the fixed point alone.

Note 183 (5) says the slower two rows on the fast graph, **divided by `p^2`**, *tend to*
`phi' = v`, `v' = Lambda X Y1`. A limit "tends to" gives, at fixed slow data,

    D0 phi / p^2 = v + o(1),        D0 v* / p^2 = Lambda X Y1 + o(1),

with `o(1) -> 0` as `p -> 0` and no rate stated. At the saddle both limits are zero, so this yields
only `D0 v* = o(p^2)`, which does **not** imply `O(p^3)`.

An exact witness, machine-checked, that keeps the limit field (5) exactly: take a continuous scaled
coefficient `g(p) = sqrt(p)` with `g(0) = 0`, so the formal fixed point at `p = 0` is respected;
put `p = q^2`, so `g = q` and the drift is `d = p^2 g = q^5`. Every claimed bound `K p^3` is
`K q^6`, and for every `K > 0` there is `q` with `0 < q < 1/K`, where `q^5 > K q^6`. In ratio form
`d/p^3 = 1/q`, unbounded as `p -> 0`. So no constant makes it `O(p^3)`
(`the_fixed_point_alone_does_not_force_order_p3`, `the_counterexample_gap_grows_without_bound`).

The missing input is exactly the `O(p)` modulus `|g| <= C p`, i.e. the row's remainder. `(S-EXACT)`
supplies only `g -> 0`, not `g = O(p)`; a `C^1` (or Lipschitz-at-`0`) modulus supplies it
(Section 5.4), and that modulus is what `(R)` states. This is why neither this file nor any of its
siblings can claim strict closure from the fixed point alone.

## 7. What this file does not claim, and why that is not a weakening

* **The region statement `D0 v* = p^2 Lambda s + O(p^3)`.** That needs the `s`-dependence of the
  remainder and is what the consumer's section 5 (ii) uses. It is not proved here and is not needed
  for the pointwise saddle value.
* **The size row `|D0 v*| <= K_r p^2`.** This is weaker than `(S-ROW)` at the saddle; the consumer
  says the earlier attempt used it and so needed a condition on `gamma`. The `p^3` value is sharper
  because the `p^2` coefficient vanishes exactly.
* **An exact zero.** The drift is not claimed to vanish; the row's `O(p)` remainder is generically
  nonzero, so `O(p^3)` is the sharp order (5.4).
* **`Lambda > 0`, the hyperbolic split, `J1`, `J-KEPLER`, `S-SHIFT`, `J-NFLAM`.** None is used. The
  saddle is a fixed point whether or not it is hyperbolic; the drift's leading term vanishes from
  `X Y1 = 0` alone.
* **`D0 v_old`.** The consumer adds the per-circuit term `p^2 J` to `D0 v*`. That is the section
  shift and is not part of this join.
* **Uniformity in `d`.** `K_r` depends on `d`; the shrinking-band limit `d = p^s` is not addressed.

## 8. The exact blocker to strict closure

`(S-ROW)` is the consumer's `S-ROWS`, and it is open. The precise chain:

* [r3-k4-cnew-rows](r3-k4-cnew-rows.md) is `reduced`; its join `J-S`,
  `D0 C_new = p^4 [T + O(p)]`, rests on the ledger estimates `S1, S2, S3, S7a`, on rows 1-2 of note
  183 quoted through `J-row12`, on `J-row3` (the rest `E'` of `d(X, Y1)/d theta` having circuit mean
  `O(p^6)`), and on `J-kappa`. That is `(R)`'s source.
* equivalently, in [h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md) (status
  `proved-conditional`), the sorries `J-rows`, `J-integrand`, `J-drift`, `J_old`, which pin the
  `p^4` coefficient and the `p^5 v` term.
* [CORE-H-k4-cnew](CORE-H-k4-cnew.md) section 10 names it the single irreducible open estimate:
  rows 3 and 4, `S7a`, `S2` and `S3`'s flow remainders all reduce to it, and the `C*` row is
  equivalent to it, "so no exact algebra, torque identity or multipole mean can replace it".
  [H-CLOSURE](H-CLOSURE.md) section 6 item 3 lists it as an open obligation, among the read joins
  that no program checks.

Section 6 shows that this is not an accident of the proof: exact algebra and the fixed point supply
only `o(p^2)`, and the `O(p)` modulus is a quantitative fact about the true flow's per-circuit map.
Closing `S_avg` (the first-order averaging bridge) would make this file strictly closed with no
change to its proof. Because it is open, the exact shared statement cannot be proved for the
consumer with no read join or open reduction, and this file reports `strict_closed = false` rather
than weakening the claim to `o(p^2)` or asserting an unproved bridge.

## 9. Relation to the sibling attempts

All four earlier attempts prove the same implication from the same `S-ROWS`, reach
`proved-conditional`, and name the same blocker. They are not copies: a1 uses two row forms and
isolates the `o(p^2)`-vs-`O(p^3)` gap; a2 takes the assembled on-graph identity and runs an
adversarial search; a3 separates exact from quantitative and proves the exact counterexample. This
synthesis takes the strongest exact core from each: a1's term-by-term cancellation, a2's assembled
polynomial identity and adversarial cases, a3's exact Lipschitz and `sqrt(p)` witnesses. Three
points of record:

1. **The negative witness is a3's, not a2's C1.** a2's C1 proposes `d = p^2 (Lambda s + c)` with
   `c = 1` and `s = 0`. That drops the row, but it also changes the `p^2` coefficient, so the
   leading field no longer has a fixed point at `s = 0`. a3's `g(p) = sqrt(p)` keeps `g -> 0`, so
   the limit field is exactly (5) and the saddle is its fixed point; the failure is purely the
   missing modulus. Both draw the right conclusion; a3's witness is the one that respects (5).
2. **a2's C8 robustness check is kept out of the proof.** At `X = 0` (`phi = pi/2 mod pi`) the full
   off-graph coefficient `T` vanishes, since every term carries a factor `X`. That is a robustness
   observation, not a case of `(SS)`: the stated locus `phi in pi Z` has `X != 0`.
3. **The consumer's stale joins line is recorded, not edited** (Section 2).

No mathematical error was found in any sibling or in the earlier h6 proof. The closure boundary is
the same and is recorded honestly.

## 10. Checks run

In `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```sh
uv run chemlean three_bodies/leaves/h7-shared-6-h-j-saddle.chem.py
#   ok (13 theorems; resting 11 on assumptions), exit 0
uv run chemlean --sorries three_bodies/leaves/h7-shared-6-h-j-saddle.chem.py
#   ok (13 theorems; resting 11 on assumptions), exit 0; no sorry listed
uv run ruff check three_bodies/leaves/h7-shared-6-h-j-saddle.chem.py
#   All checks passed!, exit 0
uv run ruff format --check three_bodies/leaves/h7-shared-6-h-j-saddle.chem.py
#   1 file already formatted, exit 0
uv run chemlean --sorries three_bodies/general_theorem.chem.py
#   not finished (10 theorems; resting 1 on sorry, 9 on assumptions), exit 0;
#   lists only what_is_left_is_open at line 328, unchanged
uv run pytest -q
#   852 passed, exit 0
```

The eleven "assumptions" are the `with given(...)` antecedents of implication-shaped theorems (an
alignment, a product vanishing, a nonzero `X`, graph coordinates, `T = 0`, a field component
vanishing, two row-remainder forms, a Lipschitz modulus, and the two counterexample hypotheses);
none is a `sorry`, and no theorem rests on a sorry. Only the two owned files were written; no other
file was edited, chemlean was not touched, and nothing was committed.

The repository-wide `uv run ruff check .` is not clean in this worktree, but every error is in
untracked `scratch-hj/`, `scratch-h4/` and batch-generated `three_bodies/leaves/` files produced by
other agents; none is in this leaf. The two owned files pass `ruff check` and
`ruff format --check` individually, as shown above.
