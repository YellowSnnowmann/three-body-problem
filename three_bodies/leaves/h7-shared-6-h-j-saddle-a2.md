# h7-shared-6-h-j-saddle-a2: the saddle value `D0 v_* = O(p^3)`, independent pass a2

Shared join **H-J-SADDLE**, an ODE evaluation at a fixed point. This is independent attempt 2 of 3.
The obligation, in the task's words:

> At the saddle `phi in pi Z`, `v = 0`, the slow field `phi' = v`, `v' = Lambda X Y1` has a fixed
> point, so `D0 v_* = O(p^3)`.

Program: [h7-shared-6-h-j-saddle-a2.chem.py](h7-shared-6-h-j-saddle-a2.chem.py). `uv run chemlean`
on it: `ok (8 theorems; resting 6 on assumptions)`. `--sorries` lists nothing. `uv run ruff check`
and `uv run ruff format --check` on it: clean. The six "assumptions" are the `with given(...)`
antecedents of six implication-shaped theorems; none is a `sorry`.

**Status: proved-conditional; `strict_closed = false`.** The implication from the consumer's row to
the saddle value is proved in full. There is no `sorry`, no new read join, no open reduction and no
missing case introduced by this file. The one input is the consumer's existing hypothesis `S-ROWS`,
which is itself an open reduction; that is the exact blocker (section 7). This pass is a second
independent attempt, not a review of the first pass; the strict rule's second-agent recheck is still
owed by the tree.

## The exact statement

Work on the band `B(d, V)` of [r3-k4-cnew-rows](r3-k4-cnew-rows.md): `0 < p <= p0(d, V)`,
`d <= |A| <= 1 - d`, `|v_new| <= V`, with `d > 0`, `V > 0` fixed. Let `(phi, v, u1, u2)` be the slow
coordinates of note 183 (1), `X = |A| cos phi`, `Y1 = |A| sin phi`, `s := X Y1`, and
`Lambda = (15 - 35 nu + w^2)/32`. Let the **saddle** be the point

    (SS)   phi in pi Z,   v = 0,   u1 = u2 = 0,

meaning `phi = k pi` for an integer `k`, and the fast coordinates at their equilibrium values.

**J-SADDLE.** Assume the consumer's row hypothesis `S-ROWS`:

    (R)  D0 v_* = p^2 [ Lambda X Y1 + r ]   on the fast graph,   |r| <= K_r p,

with `K_r = K_r(d, V, ...)` finite on `B(d, V)`. Then at every point `(SS)` of the band,

    D0 v_* = O(p^3),        |D0 v_*| <= K_r p^3,

with the same constant `K_r` as in `(R)`.

Nothing is weakened: `(R)` is kept, and the only extra fact used is the exact vanishing of `s` at
the alignment. Nothing about the sign or size of `Lambda`, the advance, the phase `lam_0`, or a
region around `s = 0` is used.

## Consumer, and how the statement covers its instance

Only one consumer is listed.

* **[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)**,
  Section 5 part (iii) (file lines 262-277) and the program theorem
  `the_increment_takes_both_signs_at_the_quarter_turn_with_zero_crossing`. The consumer takes the
  slow point "at the saddle of the slow field (5): `phi in pi Z` (so `s = X Y1 = 0`) and `v = 0`",
  writes "the true slow drift is `D0 v_* = O(p^3)` (the row at `s = 0`, which is note 183 (5))",
  and passes `-(M p^3) <= d0 + e0 <= M p^3` as a `given`, where `d0, e0` are the slow drift and
  the residual. Its named `sorry` `S-ROWS` records that "the pointwise impossibility uses only the
  saddle value `D0 v_* = O(p^3)`".

  **Coverage.** J-SADDLE supplies exactly the bound on the `d` term the consumer's program assumes:
  take `M >= K_r` (the consumer's `M` also bounds its `eps`, so take the larger). The saddle point,
  `v = 0`, the quarter turn and the "same slow data" comparison are the consumer's own. The region
  statement of the consumer (Section 5 part (ii)) needs the full form `(R)`, which this file
  deliberately does not claim.

## Sources actually read

* [note 183](../notes/183-b-polar-torque.md), Sections 3 and 4 (file lines 150-238): **read**. The
  fast equations and their zero `u1 = 0, u2 = -w Y1/8`; "Only on that graph do we need the value of
  `T`"; the slow field (5) `phi' = v`, `v' = Lambda X Y1`, `Lambda = (15-35 nu+w^2)/32>0`; the
  sentence "At either alignment `phi = 0` or `pi` the derivative of `X Y1` in `phi` is `|A|^2`".
  Sections 1 and 2 were **not** read this session; the meanings of `X, Y1, |A|` are taken from
  [r3-k4-cnew-rows](r3-k4-cnew-rows.md).
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md): **read in full** (239 lines). The domain `B(d,V)`, the row
  `D0 C_new = p^4[T + O(p)]`, `T(u1,u2,X,Y1) = 5 nu X Y1/16 + 15(1-3 nu) X Y1/32 - w X u2/4`, the
  graph value `T(0,-w Y1/8,X,Y1) = Lambda X Y1`, `D0 v = D0 C/p^2`, and the joins `J-S`,
  `J-row12`, `J-row3`. This is the source of `(R)` and of the assembled coefficient identity.
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full** (500 lines), including the sources, joins, Section 5 (ii)/(iii), Section 12 and
  the checks. This is the consumer.
* [h6-shared-join-36-h-j-saddle](h6-shared-join-36-h-j-saddle.md) and its `.chem.py`: **read in
  full**, as the prior proof and the known-error check. Its conclusion agrees with this file. Its
  route expands the off-graph `T` term by term; this file takes the assembled on-graph route and is
  otherwise independent of it. No step is copied from it.
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule, the analysis-base convention and
  the minimal-obligation list. [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md): **read**, which joins are
  counted independently strict. Neither is a mathematical premise; they fix the verdict.

## Joins made by reading

There is **one** input, and it is the consumer's existing one, not a new join.

* **S-ROWS.** `(R)`: `D0 v_* = p^2[Lambda X Y1 + r]`, `|r| <= K_r p`, on the fast graph, from
  [r3-k4-cnew-rows](r3-k4-cnew-rows.md), whose status is `reduced`. This is the same hypothesis the
  consumer lists as its `sorry` `S-ROWS`. The present file proves the saddle consequence of it and
  adds no premise. Note that `D0` is the per-circuit increment of the true flow; `(R)` is the
  statement that this increment equals `p^2` times the slow field to one order beyond leading.

Not used as a premise: the Keplarian advance `J-KEPLER`, the section shift `S-SHIFT`, the normal
form `J-NFLAM`, `J1` (the on-graph identity, which is exactly the exact algebra this file
re-checks), `Lambda`'s sign, and the region estimate. The fixed point is established from the
explicit `v' = Lambda X Y1`, not from any external dynamical input.

## Adversarial counterexample search

Before proving the claim, I tried to refute it. A float run is evidence only (section A); the proof
in section B does not use it. The exact failures below are rational or symbolic and are rechecked in
the program.

**What a counterexample would be.** Band data with `phi in pi Z`, `v = 0`, `u1 = u2 = 0`, and
`|D0 v_*| / p^3` unbounded as `p -> 0`, within the row's stated remainder bound. Equivalently, a
nonzero `p^2` coefficient of `D0 v_*` at the saddle, or a remainder larger than `K_r p`.

| Attempt | What is varied | Verdict |
|---|---|---|
| C1 | the row is dropped; only "the slow field has a fixed point" is kept | **Counterexample to the literal reading.** Take an abstract drift `d = p^2(Lambda s + c)` with `s = 0` and `c = 1`. The slow field `phi'=v, v'=Lambda s` has its fixed point, yet at `p = 1/2` the drift is `p^2 = 1/4`, of order `p^2`, not `p^3` (program, `a_fixed_point_alone_leaves_a_p2_drift`). So a fixed point of the slow field alone cannot give `O(p^3)`; the row's statement that the `p^2` coefficient is exactly `Lambda s`, with no constant part, is essential. This is the known error not to repeat; the first pass does not make it, because it carries `S-ROWS` explicitly. |
| C2 | the row kept, `s` not assumed zero | **No counterexample to J-SADDLE; the alignment is needed.** Off the aligned directions `s != 0`, and at `X = Y1 = Lambda = 1` the coefficient `Lambda X Y1` is `1 != 0` (program, `the_cross_term_is_not_identically_zero`). There `D0 v_*` is `p^2 Lambda s + O(p^3)`, of order `p^2`. So the conclusion is a property of the saddle, not of every point. |
| C3 | only one parity of `k` | **No counterexample; both are covered.** `phi = 0` (even `k`, `X = +|A|`) and `phi = pi` (odd `k`, `X = -|A|`) both have `Y1 = 0`. The conclusion uses `Y1 = 0` only, so both parities are included. `|A|` ranges over `[d, 1-d]`, so `X` may be either sign. |
| C4 | `Lambda` negative or zero | **No counterexample.** The vanishing `v' = Lambda s = 0` uses the factor `s = 0`, not the coefficient. The program proves `Lambda * s == 0` from `s == 0` for an arbitrary `Lambda`. (In the physical range `Lambda >= 25/128 > 0` from the row's Section 2; positivity is what makes `(SS)` a saddle rather than a centre, and is not used for the drift value.) |
| C5 | the remainder is only `O(1)` instead of `O(p)` | **Counterexample to a weakened row.** If `|r| <= K` (no `p`), then `|D0 v_*| <= K p^2`, which fails `O(p^3)`. So `S-ROWS` must carry its `O(p)` remainder; smoothness alone gives the wrong power. The consumer's row does carry `O(p)`. |
| C6 | `v` is not `0` but `|v| <= V` | **No issue at the saddle; `v = 0` is interior.** `0 <= V`, so `v = 0` is in the band. The constant `K_r` is finite on `B(d,V)`; at `v = 0` one may take `V = 1`. During one circuit the drift is `O(p^3)`, so `v` itself changes by `O(p^3) Delta = O(p^6)` and stays in a fixed ball, consistent with a single `V`. |
| C7 | the saddle is off the fast graph | **No counterexample; it is on the graph.** `Y1 = |A| sin(k pi) = 0` gives `u2 = -w Y1/8 = 0`, so `(SS)` is the graph point over `(phi, v) = (k pi, 0)` with `u1 = u2 = 0`. The row applies there. |
| C8 | `phi = pi/2 mod pi` (also a zero of `s`, off the graph) | **No counterexample; the conclusion actually holds there too.** At `X = 0` the full off-graph coefficient `T` vanishes for arbitrary `Y1, u2`, because every term carries the factor `X` (program, `the_quarter_alignment_vanishes_off_the_graph`). This is a robustness check, not a weakening: the stated locus `phi in pi Z` is contained in the zero set, and no case of it is dropped. |

No counterexample remains under the hypotheses of J-SADDLE. C1, C2 and C5 are the three ways to
misread the obligation; each names a hypothesis that the consumer already supplies.

## A. Float evidence (not proof)

A `/tmp` script (not in the repo) sampled 20,000 random tuples `nu in [0,1/4]`, `w in [-3,3]`,
`|A| in [0.05,0.95]`, `phi in [-10,10]`. The largest `|T(0,-w Y1/8,X,Y1) - Lambda X Y1|` was
`8.3e-17`, the rounding floor. A second loop over 200,000 random `phi` found no `s = 0` farther than
`1e-12` from a quarter turn. It also reproduced C1 (`d = 0.25` at `p = 1/2`) and C2
(`Lambda X Y1 = 0.0625` at `phi = pi/4`). This is evidence only; the proof is exact below.

## B. The different exact proof

This route differs from the first pass: the first pass expanded the off-graph polynomial `T` term by
term at `(X Y1 = 0, u2 = 0)`; here the coefficient is read off in its assembled on-graph form and
the whole `p^2` term is killed by the single factor `s = X Y1`.

### B.1 The saddle lies on the fast graph

`Y1 = |A| sin phi`. At `phi = k pi`, `sin phi = 0`, so `Y1 = 0`. The fast graph of note 183
Section 4 is `u1 = 0`, `u2 = -w Y1/8`; hence `u2 = 0`. The band has `|A| >= d > 0`, so `phi` is
defined and `X = +-|A| != 0`. Thus `(SS)` is exactly the graph point over `(k pi, 0)`, with
`u1 = u2 = 0`. The program checks `cos (k pi/2) sin (k pi/2) = 0` at `k = -8..8` and the resulting
`u2 = 0` (`the_cross_term_vanishes_at_every_quarter_turn`, and the graph substitution in
`the_graph_coefficient_is_the_slow_field`).

### B.2 The slow field has a fixed point there

The slow field (5) is `phi' = v`, `v' = Lambda X Y1`. At `(SS)`, `v = 0` and
`X Y1 = |A|^2 sin phi cos phi = 0`, so

    phi' = 0,        v' = Lambda * 0 = 0,

for every `Lambda`. This is the fixed point. The program checks both components
(`the_slow_field_vanishes_at_the_saddle`). `Lambda`'s positivity is not used: the vanishing of
`v'` is the factor `X Y1`, not the coefficient.

### B.3 The assembled `p^2` coefficient is the slow field, and it vanishes

On the fast graph `u1 = 0`, `u2 = z = -w Y1/8`, the row's coefficient is

    T(0, z, X, Y1) = 5 nu X Y1/16 + 15(1 - 3 nu) X Y1/32 - w X z/4.

Substituting `z = -w Y1/8` and collecting the factor `X Y1`:

    T(0, z, X, Y1) = X Y1 [ 5 nu/16 + 15(1 - 3 nu)/32 + w^2/32 ]
                   = X Y1 (15 - 35 nu + w^2)/32 = Lambda X Y1.

This is one polynomial identity in `nu, w, X, Y1`, checked symbolically by
`the_graph_coefficient_is_the_slow_field` and in the row's Section 2 by its own program. It
assembles the same coefficient the first pass cancelled term by term. At `(SS)`,

    Lambda X Y1 = Lambda * (|A|^2 sin phi cos phi) = 0,

since `sin phi = 0`; the program checks `Lambda X Y1 == 0` from `Y1 == 0` for arbitrary
`Lambda` (`the_saddle_coefficient_is_zero`). So the `p^2` (leading) coefficient is exactly zero at
the saddle.

### B.4 The remainder is `O(p^3)`

Write `(R)` as a value plus a remainder:

    D0 v_* = p^2 [ Lambda X Y1 + r ],        |r| <= K_r p.

At `(SS)`, `Lambda X Y1 = 0`, so `D0 v_* = p^2 r`. With `p >= 0`,

    |D0 v_*| = p^2 |r| <= p^2 (K_r p) = K_r p^3.

The program checks both sides, `-(K_r p^3) <= d <= K_r p^3`, from `d = p^2 r` and
`-K_r p <= r <= K_r p` (`the_row_remainder_is_order_p3`); it is the single multiplication by the
nonnegative `p^2` (the first pass kept `T` in this step; here `T = 0` has already been shown).

### B.5 Conclusion

Combining B.1 to B.4, at every saddle point `(k pi, 0, 0, 0)` of the band,

    D0 v_* = O(p^3),        |D0 v_*| <= K_r p^3.

No case is dropped: `k` is any integer, `|A|` runs over `[d, 1-d]`, both parities of `k` are
included, `v = 0` is inside `|v_new| <= V`, and the two alignments `phi = 0` and `phi = pi` are
covered. The quarter turn and the advance belong to the consumer.

## C. What this file does not claim, and why that is not a weakening

* **The region statement `D0 v_* = p^2 Lambda s + O(p^3)`.** That needs the `s`-dependence of the
  remainder and is what the consumer's Section 5 (ii) uses. It is not proved here and is not needed
  for the pointwise saddle value.
* **The size row `|D0 v_*| <= K_r p^2`.** This is weaker than J-SADDLE at the saddle; the consumer
  says the earlier attempt used it and so needed a condition on `gamma`. J-SADDLE gives the
  sharper `p^3` because the `p^2` coefficient vanishes exactly.
* **`D0 v_old`.** The consumer adds the per-circuit term `p^2 J` to `D0 v_*`. That is the section
  shift and is not part of this join.
* **`Lambda > 0`, the hyperbolic split, `J1`, `J-KEPLER`, `S-SHIFT`, `J-NFLAM`.** None is used. The
  saddle is a fixed point whether or not it is hyperbolic; the leading drift vanishes from
  `X Y1 = 0` alone.

## D. What bars strict closure

J-SADDLE is an implication from the consumer's existing row hypothesis `(R)` (its `S-ROWS`). The
file is strict as an implication: no `sorry`, no new read join, no missing case. It is not strict
closure of the cluster because `(R)` is open. The exact blocker is the row-4 remainder estimate
behind `(R)`:

* in [r3-k4-cnew-rows](r3-k4-cnew-rows.md) (status `reduced`), the joins `J-S` (its sorries
  `S1, S2, S3, S7a` of `r2-g5-source-ledger`), `J-row12` (rows 1 and 2 quoted from note 183) and
  `J-row3` (the rest `E'` of `d(X, Y1)/d theta` having circuit mean `O(p^6)`);
* equivalently, in [h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md) (status
  `proved-conditional`), the sorries `J-rows`, `J-integrand`, `J-drift`, `J_old`, which pin the
  `p^4` coefficient and the `p^5 v` term.

H-CLOSURE Section 6 lists this route as the minimal obligation `S_avg` / `ROWS`. Closing it with a
uniformly bounded `O(p)` remainder would make this file strictly closed with no change to its proof.
No new chemlean rule is needed: every checked step is exact algebra or an exact rational turn.

## Checks run

In `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```sh
uv run chemlean three_bodies/leaves/h7-shared-6-h-j-saddle-a2.chem.py
#   ok (8 theorems; resting 6 on assumptions), exit 0
uv run chemlean --sorries three_bodies/leaves/h7-shared-6-h-j-saddle-a2.chem.py
#   ok (8 theorems; resting 6 on assumptions), exit 0; no sorry listed
uv run ruff check three_bodies/leaves/h7-shared-6-h-j-saddle-a2.chem.py
#   All checks passed!, exit 0
uv run ruff format --check three_bodies/leaves/h7-shared-6-h-j-saddle-a2.chem.py
#   1 file already formatted, exit 0
```

The six "assumptions" are the `given` antecedents of six theorems (a fixed point, a product
vanishing, a polynomial identity, a graph substitution, a row remainder bound, a scalar instance);
none is a `sorry`, and no theorem rests on a sorry.

For the consumer I also ran `uv run chemlean three_bodies/leaves/h4-k4-cnew-physical-per-circuit-impossible.chem.py`:
exit 0, "not finished (24 theorems; resting 3 on sorry, 19 on assumptions)". The consumer's own
saddle theorem passes inside that run; its three sorries are `S-SHIFT`, `S-ROWS` and the collecting
theorem, none of which this file claims to close.

`general_theorem.chem.py --sorries` was not run: this leaf edits no file that program imports.
Only the two owned files were written; no other file was edited, chemlean was not touched, and
nothing was committed.
