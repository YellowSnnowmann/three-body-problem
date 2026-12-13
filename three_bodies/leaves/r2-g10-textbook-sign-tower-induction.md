# r2-g10-textbook-sign-tower-induction: the sign rule for towers, and its induction

Serves `g10-textbook`. Kind: textbook. Status: **reduced**. The table and the whole induction
step are machine-checked, and the step runs on the real method bodies of `Tower`. Two things
are left. The bare induction principle over levels is a named sorry. The invariant that each
stored radicand is positive is read from the code. The lemma's text "each `z_n >= 0`" is
**false** as stated, and section 1 gives the corrected statement and a counterexample.

## Joins made by reading, and sources

- **Hand joins (no program checks them).**
  1. **The bare induction over levels.** If level 0 is right, and level `l` is right whenever
     level `l-1` is right, then every level is right. Termination holds because every recursive
     call drops the level by one. This is the named sorry `the_induction_over_levels`. chemlean
     has no induction over a data structure. `repeats` and `for_each_n` work over numbers and a
     fixed list of unknowns, not over pairs nested `n` deep.
  2. **Level uniformity of the bodies.** In `Tower.sign`, `add`, `neg`, `mul`, `norm` and `zero`,
     the level `l` appears only in calls at level `l-1` and in `self.z[l]`. I read this from the
     source. So running a body with stubs at level `l-1` is the step for that `l`. The program
     runs it for `l = 1..5` and checks that every level gives the same answers.
  3. **Positive radicands.** Each stored `z[l]` has a value `> 0`. `Num.sqrt` appends a level
     only when the sign of the radicand is `+1`. When the sign is `0` it returns the constant 0,
     and when it is negative it raises. That sign is computed at a lower level, so this join uses
     join 1 at that level. `sqrt_of_zero_adds_no_level` checks the zero branch on one case. The
     claim covers towers built only through `Num.sqrt`. Code that appends to `Tower.z` directly
     is outside the claim, and `a_zero_radicand_breaks_the_table` shows why.
  4. `s = sqrt z` is a real number with `s > 0` and `s^2 = z` when `z > 0`. Textbook fact.
  5. Python semantics of `Fraction` comparison at level 0: `(a > 0) - (a < 0)` is the sign.
- **Sources.** `a4-sign-tower.md` sections 1 to 4 and `a4-sign-tower.chem.py`: **read in full**
  by the author of this file. No outside source, nothing quoted.
- No float run is used. Every number in the program is exact or symbolic.

Files: `r2-g10-textbook-sign-tower-induction.chem.py`. It loads `a4-sign-tower.chem.py` with
`use`, so the bodies that it checks are the ones a4 runs, not copies. `uv run chemlean <file>`
passes: 9 theorems, 1 resting on a sorry, 6 on assumptions (their `given` facts). `--sorries`
lists exactly one item, `the_induction_over_levels`. a4's own sorry
(`the_decision_is_correct_for_every_tower`) stays in a4. This file does not remove it. It
reduces it to the sorry here plus joins 2 and 3.

## 1. The statement, corrected

**What is false.** The lemma's text says the induction may assume "each `z_n` is `>= 0`". With
`z = 0` the root is `s = 0` and `u = x`. Row "`x = 0`, `y > 0`" of the table then says `+`,
but the value is 0. Counterexample: `x = 0`, `y = 1`, `z = 0`. The theorem
`a_zero_radicand_breaks_the_table` builds this level by hand, `Tower.z = [None, 0]`, and
`Tower.sign(1, (0, 1))` returns `1` while the value is `0`. The round-1 attempt called the case
`z = 0` "harmless". That is wrong for the rule, though it is right for the code, because the
code never builds such a level.

**Corrected statement.** Every level needs `z_n > 0` (as a real value), and this is what
`Num.sqrt` makes (join 3). With that:

**Lemma (table).** Let `z > 0`, `s > 0`, `s^2 = z`, `u = x + y s`, `N = x^2 - y^2 z`, all real.

| `sg x` | `sg y` | `sg u` |
| --- | --- | --- |
| any | 0 | `sg x` |
| 0 | any | `sg y` |
| `+` | `+` | `+` |
| `-` | `-` | `-` |
| `+` | `-` | `sg N` |
| `-` | `+` | `-sg N` |

**Lemma (tower).** Let `K_0 = Q`. Let `K_n` be the pairs `(x, y)` over `K_{n-1}`, with value
`x + y s_n`, where `s_n = sqrt z_n`, `z_n` is in `K_{n-1}`, and its value is `> 0`. Then
`Tower.sign(n, a)` terminates and returns the sign of the real value of `a`, **including 0**.

**On zero.** The lemma says that the zero test is complete only when `sqrt z_n` is not in
`K_{n-1}`. That is not right. The test `sign == 0` is exact for every pair, whether or not
`z_n` is a square in `K_{n-1}`. The table uses only the signs of `x`, `y`, `N`, and each of
these is a true sign by the induction hypothesis. When `z_n` is a square, all that is lost is
that the pair is no longer unique. a4's `the_zero_test_sees_collapsing_radicals` runs such cases,
for example `sqrt 8 - 2 sqrt 2`.

## 2. What the program shows

All unknowns are real. None are rational-only, so the step holds over any real field
embedded in the reals.

- `the_conjugate_product_is_the_norm`: `(x + y s)(x - y s) = x^2 - y^2 z` given `s^2 = z`.
- `same_signs_or_a_zero_give_that_sign`: rows 1 to 4, including `x = y = 0`.
- `opposite_signs_follow_the_norm`: rows 5 and 6, each with `N > 0`, `N < 0`, `N = 0`.
- **`the_code_of_sign_returns_the_true_sign`** (new). The program builds a subclass of a4's
  `Tower`. Its level `l-1` answers `sign` from a preset table, its `x` and `y` are the strings
  `'x'` and `'y'`, and its `norm` gives `'N'`. Then it calls the **unchanged** body
  `Tower.sign(self, l, ('x', 'y'))`. This runs for all 27 sign triples `(sx, sy, sN)` and for
  `l = 1..5`. For each triple, the program takes the output and proves, over real unknowns,
  that the facts `s > 0`, `s^2 = z`, `sg x = sx`, `sg y = sy` (and `sg N = sN` when the body
  asked for `N`) give `sg(x + y s) = output`. When the body does not ask for `N`, its answer
  does not depend on `sN`, and one value covers the case. Each case names an example point, so
  no case is vacuous. The loop covers every case, not a sample: the signs take only three values.
  This replaces round 1's hand join "`Tower.sign` is the table", which was a reading of the code.
- `the_code_asks_for_n_only_on_opposite_signs`: the body asks for the sign of `N` exactly
  when `sx * sy = -1`.
- **`the_code_of_add_neg_mul_norm_keeps_values`** (new). A second subclass holds real
  unknowns at level `l-1`, with `+`, `-`, `*` as the operations there. It runs the unchanged
  bodies of `add`, `neg`, `mul`, `zero` and `norm` at level `l`, for `l = 1..5`, with
  `z[l] = z`. Given `s^2 = z`, it proves `value(add) = value a + value b`,
  `value(neg) = -value a`, `value(mul) = value a * value b`, `value(zero) = 0`, and
  `norm(x, y) = x^2 - y^2 z` as an element of level `l-1`. This is the step of the
  value induction that round 1 left as hand join 3.
- `a_zero_radicand_breaks_the_table`, `sqrt_of_zero_adds_no_level`: section 1.

**Sensitivity check (evidence about the check, not part of the proof).** I ran a scratch copy
of the program, outside the repo, against a mutant `sign` that returns `sign(N)` in place of
`sx * sign(N)`. chemlean refused it with "cannot show `- x - y s > 0`", on row `-, +`. So the
check reads the code's answer and does not pass whatever the code returns.

## 3. The induction, by hand (the named sorry)

Let `V(n)` say: `add`, `neg`, `mul`, `zero` at level `n` terminate and are right on values.
Let `P(n)` say: `sign(n, a)` terminates and is the true sign of `a` for every `a` in `K_n`.

- `V(0)`, `P(0)`: Fraction arithmetic and comparison (join 5).
- `V(n-1)` gives `V(n)`: this is `the_code_of_add_neg_mul_norm_keeps_values`, with the
  stubs replaced by the real level `n-1` (join 2).
- `V(n-1)` and `P(n-1)` give `P(n)`. The body calls `sign(n-1, x)` and `sign(n-1, y)`, and these
  are true signs by `P(n-1)`. If it asks for `N`, then `norm(n, a)` has the value `x^2 - y^2 z_n`
  by `V(n-1)`, and `sign(n-1, N)` is its true sign by `P(n-1)`. The facts `s_n > 0` and
  `s_n^2 = z_n` hold by join 3 and join 4. So the givens of
  `the_code_of_sign_returns_the_true_sign` hold, and the output is `sg u`.
- Termination: every call goes from level `n` to level `n-1`, and level 0 makes no call.

Only the outer frame is not checked by a program: "these steps for every `n` give the claim for
every `n`". That frame is ordinary induction on a natural number. Every piece of content in it,
the table, the dispatch of the code, and the value rules, is checked by the program.

## 4. What is left, as strictly smaller statements

1. **`the_induction_over_levels` (named sorry).** The natural-number induction above, applied
   to `P` and `V`, together with join 2 (the bodies are uniform in `l`). It contains no algebra.
   To turn it into a program, chemlean needs a recursion-induction rule over a recursive
   function on nested pairs. That would be a new rule in chemlean, with `certificates.py`, tests
   and an ADR, and it is out of scope here.
2. **Positive radicands (join 3).** The invariant that every level a `Num` builds has `z > 0`.
   Its proof is a reading of the code of `Num.sqrt`, plus `P` at the lower level. Section 1
   shows that it is needed.
3. Round 1's hand joins 2 ("sign is the table") and 3 (the value rules for `add`, `neg`, `mul`)
   are no longer hand joins. Each now has a check that runs the real code (section 2).

No counterexample exists to the corrected statement. The rule fails only with `z = 0`, and the
code excludes that case. Status stays **reduced**, because the frame of the induction is by
hand.
